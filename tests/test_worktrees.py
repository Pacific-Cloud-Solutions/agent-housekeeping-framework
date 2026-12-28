import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = (ROOT/'examples/worktrees.json').read_bytes()

class Worktrees(unittest.TestCase):
    def check(self, body, code=0):
        r = subprocess.run([sys.executable,'-B',str(ROOT/'scripts/worktree-review.py')],input=body,capture_output=True,timeout=5)
        self.assertEqual(r.returncode,code,r.stderr)
        out = json.loads(r.stdout)
        self.assertEqual(out['action'],'NONE')
        for row in out.get('rows',{}).values(): self.assertEqual(row['action'],'NONE')
        return out

    def change(self, code=0, **fields):
        doc = json.loads(SAMPLE)
        doc['trees'][0].update(fields)
        return self.check(json.dumps(doc).encode(),code).get('rows',{}).get('form-fix',{})

    def test_example(self):
        result = self.check(SAMPLE)
        self.assertEqual((result['distinct'],result['closeout_review'],result['stale']),(4,1,1))
        rows=result['rows']
        self.assertEqual(rows['form-fix']['state'],'CLOSEOUT_REVIEW')
        self.assertEqual(rows['testing']['flags'],['OLD'])
        self.assertEqual(rows['testing']['state'],'IN_USE')
        self.assertEqual(rows['experiment']['flags'],['OLD','STALE'])
        self.assertEqual(rows['experiment']['state'],'HUMAN_DECISION')
        self.assertEqual(rows['release-proof']['state'],'ACCEPTED_HELD')

    def test_holds(self):
        for k in ('human_merge','landed','released','clear'):
            for v in (False,None): self.assertNotEqual(self.change(**{k:v})['state'],'CLOSEOUT_REVIEW')
        for v in (True,None): self.assertNotEqual(self.change(managed=v)['state'],'CLOSEOUT_REVIEW')
        self.assertEqual(self.change(pr='closed')['state'],'HUMAN_DECISION')
        self.assertEqual(self.change(activity=None)['state'],'UNKNOWN')
        self.assertEqual(self.check(SAMPLE.replace(b'complete',b'partial'))['closeout_review'],0)

    def test_invalid(self):
        for change in [dict(id='testing'),dict(id='../data'),dict(pr='accept'),dict(clear=1),dict(command='echo'),dict(created='2026-01-16T00:00:00Z'),dict(activity='2025-01-01T00:00:00Z')]:
            self.change(2,**change)
        self.check(SAMPLE.replace(b'"trees":',b'"trees":[],"trees":'),2)
        self.check(b' '*65537,2)
