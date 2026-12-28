import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
from importlib import import_module

sys.path.insert(0, str(BASE / 'scripts'))
inventory = import_module('inventory')
validator = import_module('validate')
parse, instant, assess = validator.parse, validator.instant, validator.assess

CLOCK = instant('2026-01-13T00:00:00Z')
BUILD = (BASE / 'examples/single-agent/build.json').read_bytes()


class Claims(unittest.TestCase):
    def check(self, expected, **changes):
        claim = dict(parse(BUILD), **changes)
        self.assertEqual(assess(parse(json.dumps(claim).encode()), CLOCK), expected)

    def test_candidate(self):
        self.check('CANDIDATE_FOR_REVIEW')

    def test_unknown_fields(self):
        with self.assertRaises(ValueError):
            self.check('', command='ignored')

    def test_extra_objects(self):
        for raw in [BUILD + BUILD, b'{"a":0,"a":1}', b'[' * 16385, b'null', b'\xff']:
            with self.assertRaises(ValueError):
                parse(raw)

    def test_bad_types(self):
        for changes in [{'version': True}, {'exclusive': 1}, {'recovery_ref': '../x'}, {'changed': '2026-02-30T00:00:00Z'}, {'task':'x\n'}]:
            with self.assertRaises(ValueError):
                self.check('', **changes)

    def test_protected_parent(self):
        self.check('PRESERVE', protected_descendant=True)

    def test_new_consumer(self):
        self.check('IN_USE', active_consumer=True)

    def test_overlapping_owner(self):
        self.check('MISSING_EVIDENCE', exclusive=False)

    def test_unknown(self):
        self.check('MISSING_EVIDENCE', active_consumer=None)
        self.check('UNKNOWN_TIME', changed=None)

    def test_native(self):
        self.check('NATIVE_ONLY', native_managed=True)

    def test_missing_recipe(self):
        self.check('MISSING_EVIDENCE', recovery_ref=None)

    def test_untested_rebuild(self):
        self.check('MISSING_EVIDENCE', rebuild_verified=False)

    def test_unpublished_workspace(self):
        self.check('REVIEW_REQUIRED', kind='workspace')

    def test_expiry(self):
        self.check('RECHECK', expires='2026-01-13T00:00:00Z')
        self.check('RECHECK', expires='2026-04-13T00:00:00Z')

    def test_clock(self):
        self.check('RECHECK', assessed='2026-01-13T12:00:00Z')

    def test_reuse_after_retirement(self):
        self.check('RECHECK', last_use='2026-01-04T00:00:00Z')
        self.check('RECHECK', changed='2026-01-04T00:00:00Z')

    def test_retention(self):
        self.check('TOO_EARLY', kind='dependencies')
        self.check('CANDIDATE_FOR_REVIEW', retired='2026-01-05T00:00:00Z')

    def test_replay(self):
        for file, result in [('single-agent/build','CANDIDATE_FOR_REVIEW'), ('multi-agent/hold','PRESERVE'), ('multi-agent/retest','IN_USE'), ('distributed-development/offline','REVIEW_REQUIRED')]:
            data = (BASE / 'examples' / (file + '.json')).read_bytes()
            args = [sys.executable, '-B', str(BASE / 'scripts/dry-run.py'), '--example-at', '2026-01-13T00:00:00Z']
            outputs = [subprocess.check_output(args, input=data) for _ in range(2)]
            self.assertEqual(outputs[0], outputs[1])
            self.assertEqual(json.loads(outputs[0]), dict(result=result, action='NONE', example_clock=True))

    def test_no_apply(self):
        for name in ('validate','inventory','dry-run'):
            p = subprocess.run([sys.executable, '-B', str(BASE / ('scripts/' + name + '.py')), '--apply'], input=BUILD, capture_output=True)
            self.assertEqual(p.returncode, 2)
            self.assertEqual(json.loads(p.stdout)['action'], 'NONE')


@unittest.skipUnless(sys.platform.startswith('linux'), 'Linux walker')
class Files(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / 'test'
        self.root.mkdir()
        self.path = str(self.root)
        (self.root / 'a').write_bytes(b'example')

    def test_unchanged(self):
        a = self.root / 'a'
        before = a.stat()
        self.assertEqual(inventory.scan(self.path)['logical_bytes'], 7)
        self.assertEqual(before.st_mtime_ns, a.stat().st_mtime_ns)
        self.assertEqual(a.read_bytes(), b'example')

    def test_duplicate(self):
        os.link(self.root / 'a', self.root / 'b')
        result = inventory.scan(self.path)
        self.assertEqual(result['files'], 1)
        self.assertEqual(result['flags']['hardlink_entries'], 2)

    def test_links_and_fifo(self):
        (self.root / 'link').symlink_to(self.root.parent)
        os.mkfifo(self.root / 'fifo')
        self.assertEqual(inventory.scan(self.path)['flags']['link_or_special'], 2)

    def test_symlink_ancestor(self):
        link = self.root.parent / 'alias'
        link.symlink_to(self.root.parent)
        with self.assertRaises(OSError):
            inventory.scan(str(link / 'test'))

    def test_dotdot(self):
        with self.assertRaises(ValueError):
            inventory.scan(self.path + '/../test')

    def test_denied(self):
        with patch.object(os, 'scandir', side_effect=PermissionError), self.assertRaises(PermissionError):
            inventory.scan(self.path)

    def test_interruption(self):
        with patch.object(os, 'scandir', side_effect=InterruptedError), self.assertRaises(InterruptedError):
            inventory.scan(self.path)
        self.assertEqual(inventory.scan(self.path)['files'], 1)

    def test_mount(self):
        with patch.object(inventory, 'mount', side_effect=[1,1,2,1,1]):
            self.assertEqual(inventory.scan(self.path)['flags'], {'mount': 1})

    def test_substitution(self):
        with patch.object(inventory, 'identity', side_effect=[(1,), (1,), (1,), (2,)]), self.assertRaises(ValueError):
            inventory.scan(self.path)

    def test_limits(self):
        with self.assertRaises(ValueError):
            inventory.scan(self.path, limit=0)

    def test_reserved(self):
        (self.root / '.git').mkdir()
        self.assertEqual(inventory.scan(self.path)['flags'], {'reserved': 1})
