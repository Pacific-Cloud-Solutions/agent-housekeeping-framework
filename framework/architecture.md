# Decisions on a shared machine

```text
 Producer A ── purpose, source, retirement ──┐
 Producer B ── ongoing use, holds ───────────┼── Machine coordinator
 Human owner ─ scope, exclusions, limits ────┘       │
                                        evidence reconciliation
                                           ┌────────┴────────┐
                                     preserve / defer   candidate review
                                           └────────┬────────┘
                                               private report
```

The report is the end of this implementation. A separate process would need explicit authority, live verification and bounded recovery tests before making any change.

## Two machines, one project

A remote job asks a laptop to compile an app. The producer records which task needs that exact build. The laptop coordinator checks local build activity and release holds. Offline means unknown. On reconnect, confirm the machine and artifact identity, then collect current evidence. A successful server job does not retire the laptop copy. A stale laptop report cannot release a server hold.

Keep mappings of opaque IDs to paths in a separate private register. Do not let an agent redirect the coordinator by editing a claim. Reconcile overlapping roots, snapshots, independent claims and native retention before reviewing a candidate. A private workstation may have one operator wearing all three hats; write down each check anyway.
