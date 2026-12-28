"""Summarize one bounded, offline worktree snapshot. No Git, paths or network."""
import json
import re
import sys
from datetime import timedelta
from validate import instant, unique

FIELDS = {'id','created','activity','pr','human_merge','landed','released','clear','managed'}
WINDOW = timedelta(days=7)

def review(raw):
    if len(raw) > 65536:
        raise ValueError()
    doc = json.loads(raw.decode('utf-8'), object_pairs_hook=unique)
    if type(doc) is not dict or set(doc) != {'as_of','coverage','trees'}:
        raise ValueError()
    clock = instant(doc['as_of'])
    trees = doc['trees']
    if doc['coverage'] not in ('complete','partial') or type(trees) is not list or len(trees)>256:
        raise ValueError()
    rows = {}
    for x in trees:
        if type(x) is not dict or set(x)!=FIELDS:
            raise ValueError()
        key = x['id']
        if type(key) is not str or not re.fullmatch('[a-z][a-z0-9_-]{0,47}',key) or key in rows:
            raise ValueError()
        if x['pr'] not in ('open','draft','merged','closed','abandoned','none','unknown'):
            raise ValueError()
        for k in ('managed','human_merge','landed','released','clear'):
            if x[k] is not None and type(x[k]) is not bool:
                raise ValueError()
        created, activity = (instant(x[k]) if x[k] is not None else None for k in ('created','activity'))
        if any(t and t>clock for t in (created,activity)) or (created and activity and created>activity):
            raise ValueError()
        flags = []
        if created and clock-created>=WINDOW: flags.append('OLD')
        if activity and clock-activity>=WINDOW: flags.append('STALE')
        if not created or not activity: flags.append('UNKNOWN_TIME')
        accepted = x['pr']=='merged' and x['human_merge'] is True and x['landed'] is True
        if x['managed'] is True: state = 'NATIVE_ONLY'
        elif x['pr'] in ('closed','abandoned'): state = 'HUMAN_DECISION'
        elif x['managed'] is None or x['pr']=='unknown' or 'UNKNOWN_TIME' in flags: state = 'UNKNOWN'
        elif accepted:
            state = 'CLOSEOUT_REVIEW' if x['released'] and x['clear'] and doc['coverage']=='complete' else 'ACCEPTED_HELD'
        elif x['pr']=='merged' or x['human_merge'] or x['landed']: state = 'VERIFY_MERGE'
        elif x['pr'] in ('draft','open') or x['released'] is False: state = 'IN_USE'
        else: state = 'HUMAN_DECISION'
        rows[key] = dict(state=state, flags=flags, action='NONE')
    return dict(action='NONE',coverage=doc['coverage'],distinct=len(rows),
                closeout_review=sum(r['state']=='CLOSEOUT_REVIEW' for r in rows.values()),
                stale=sum('STALE' in r['flags'] for r in rows.values()),rows=rows)

if __name__=='__main__':
    try:
        print(json.dumps(review(sys.stdin.buffer.read(65537)),indent=2))
    except (ValueError,TypeError,RecursionError,OverflowError):
        print('{"action":"NONE","error":"invalid snapshot"}')
        sys.exit(2)
