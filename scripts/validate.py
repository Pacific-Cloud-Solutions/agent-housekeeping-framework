"""Parse one bounded JSON object from stdin. Never open a manifest-supplied path."""
from datetime import datetime, timedelta, timezone
import json
import re
import sys
from pathlib import Path

SCHEMA = json.loads((Path(__file__).resolve().parents[1] / 'schemas/manifest.schema.json').read_text())


def instant(value):
    if not isinstance(value, str) or not re.fullmatch(SCHEMA['properties']['assessed']['pattern'], value):
        raise ValueError('timestamp')
    return datetime.strptime(value, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate')
    return result


def parse(raw):
    if len(raw) > 16384:
        raise ValueError('size')
    doc = json.loads(raw.decode('utf-8'), object_pairs_hook=unique)
    if type(doc) is not dict or set(doc) != set(SCHEMA['required']):
        raise ValueError('fields')
    for field, rule in SCHEMA['properties'].items():
        x = doc[field]
        if x is None and 'null' in rule.get('type', []):
            continue
        if 'enum' in rule:
            ok = x in rule['enum']
        elif 'const' in rule:
            ok = type(x) is int and x == rule['const']
        elif 'pattern' in rule:
            ok = type(x) is str and re.fullmatch(rule['pattern'], x)
            if ok and 'format' in rule:
                instant(x)
        else:
            ok = type(x) is bool
        if not ok:
            raise ValueError('format')
    return doc


def assess(c, now):
    if c['state'] == 'PROTECTED' or c['protected_descendant'] or c['kind'] == 'original':
        return 'PRESERVE'
    if c['state'] == 'ACTIVE' or c['active_consumer']:
        return 'IN_USE'
    if c['native_managed']:
        return 'NATIVE_ONLY'
    if c['state'] != 'DISPOSABLE' or c['kind'] not in ('build', 'temporary', 'dependencies'):
        return 'REVIEW_REQUIRED'
    if not (c['recovery_ref'] and c['exclusive'] and c['rebuild_verified'] and
            all(c[k] is False for k in ('native_managed', 'active_consumer', 'protected_descendant'))):
        return 'MISSING_EVIDENCE'
    keys = ('last_use', 'changed', 'retired', 'assessed', 'expires')
    if not all(c[k] for k in keys):
        return 'UNKNOWN_TIME'
    use, change, retire, checked, expiry = (instant(c[k]) for k in keys)
    if not max(use, change) <= retire <= checked <= now < expiry or expiry - checked > timedelta(days=30):
        return 'RECHECK'
    minimum = {'build': 7, 'temporary': 2, 'dependencies': 14}[c['kind']]
    if checked - retire < timedelta(days=minimum):
        return 'TOO_EARLY'
    return 'CANDIDATE_FOR_REVIEW'


def main(simulate=False):
    try:
        now = datetime.now(timezone.utc)
        if simulate and len(sys.argv) == 3 and sys.argv[1] == '--example-at':
            now = instant(sys.argv[2])
        elif len(sys.argv) != 1:
            raise ValueError('arguments')
        claim = parse(sys.stdin.buffer.read(16385))
        result = assess(claim, now) if simulate else 'VALID_SHAPE_ONLY'
    except (ValueError, OSError, RecursionError, OverflowError):
        print(json.dumps(dict(result='INVALID', action='NONE')))
        return 2
    print(json.dumps(dict(result=result, action='NONE', example_clock=len(sys.argv) > 1)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
