"""Bounded Linux metadata inventory. No contents, target names or paths in output."""
import json
import os
import stat
import sys
from collections import Counter
from contextlib import contextmanager


def mount(fd):
    with open(f'/proc/self/fdinfo/{fd}', encoding='ascii') as info:
        for line in info:
            if line.startswith('mnt_id:'):
                return int(line.split()[1])
    raise ValueError('cannot attest mount')


@contextmanager
def pin(path):
    if not sys.platform.startswith('linux') or not path.startswith('/'):
        raise ValueError('requires Linux and an absolute directory')
    parts = path[1:].split('/')
    if len(parts) < 2 or any(x in ('', '.', '..') for x in parts):
        raise ValueError('use a narrow canonical directory')
    fd = os.open('/', os.O_PATH | os.O_DIRECTORY)
    try:
        for part in parts:
            new = os.open(part, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_PATH, dir_fd=fd)
            os.close(fd)
            fd = new
        yield fd
    finally:
        os.close(fd)


def identity(fd):
    s = os.fstat(fd)
    return mount(fd), s.st_dev, s.st_ino, s.st_ctime_ns


def scan(path, limit=100000):
    totals = Counter(files=0, logical_bytes=0, allocated_file_bytes=0, entries=0)
    seen = set()
    issues = Counter()

    def walk(fd, depth):
        if depth > 48:
            raise ValueError('depth limit')
        before = identity(fd)
        listing = os.open('.', os.O_RDONLY | os.O_DIRECTORY, dir_fd=fd)
        try:
            with os.scandir(listing) as entries:
                for entry in entries:
                    if totals['entries'] >= limit:
                        raise ValueError('entry limit')
                    totals['entries'] += 1
                    if entry.name in ('.git', '.ssh', '.gnupg', '.aws', '.env', '.kube', '.config', '.secrets'):
                        issues['reserved'] += 1
                        continue
                    item = os.open(entry.name, os.O_PATH | os.O_NOFOLLOW, dir_fd=fd)
                    try:
                        s = os.fstat(item)
                        if mount(item) != before[0]:
                            issues['mount'] += 1
                        elif stat.S_ISDIR(s.st_mode):
                            walk(item, depth + 1)
                        elif stat.S_ISREG(s.st_mode):
                            key = s.st_dev, s.st_ino
                            if s.st_nlink > 1:
                                issues['hardlink_entries'] += 1
                            if key not in seen:
                                seen.add(key)
                                totals.update(files=1, logical_bytes=s.st_size, allocated_file_bytes=s.st_blocks * 512)
                        else:
                            issues['link_or_special'] += 1
                    finally:
                        os.close(item)
        finally:
            os.close(listing)
        if identity(fd) != before:
            raise ValueError('directory changed')

    with pin(path) as root:
        start = identity(root)
        walk(root, 0)
        with pin(path) as current:
            if identity(current) != start:
                raise ValueError('target changed')
    return dict(totals, flags=dict(issues), result='REVIEW_REQUIRED', action='NONE')


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('expected one scope')
        report = scan(sys.argv[1])
    except (ValueError, OSError, OverflowError):
        print(json.dumps(dict(result='INCOMPLETE', action='NONE')))
        sys.exit(2)
    print(json.dumps(report, sort_keys=True))
    sys.exit(1 if report['flags'] else 0)
