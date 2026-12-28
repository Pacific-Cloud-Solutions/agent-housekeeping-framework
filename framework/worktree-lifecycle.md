# Zero completed development worktrees

A team can have many active changes. The target is **zero completed development worktrees left on disk**, not a limit on active pull requests (PRs). A worktree is a working directory for a repository. Linked worktrees share Git history, but builds and installed dependencies may occupy space in each directory.

## One idea, one worktree per affected repository

| Stage | Owner practice |
|---|---|
| Start | Register the idea, owner, repository, branch and one dedicated worktree before use. No extra capacity sign-off for a normal PR-linked change. Keep existing access and resource limits. |
| First tested change | Open a draft PR at the first meaningful tested commit when publication is authorized. Bind the PR, intended base and tested revision to the record. Without a remote, retain the branch for explicit review. |
| Review and app testing | Reuse the same PR and worktree for fixes, tests and revisions. Record reviewers, builds and other consumers. Keep it available during human evaluation. |
| Acceptance | The designated human merges. The agent never merges its own PR. Verify the actor, repository, base, head and actual change on the intended branch. For squash or rebase, verify landed content rather than assuming commit IDs match. Acceptance is not permission to deploy. |
| Closeout | Confirm all consumers released the exact generation. Check staged, unstaged, ignored and untracked material, unique history, stashes, locks, nested repos, credentials, holds and release or rollback evidence. Preserve anything unique or uncertain. |
| Outcome | Under a separate authorized owner procedure, retire the verified, released feature worktree at the first safe opportunity. No arbitrary seven-day wait. Never force, prune broadly, delete branches or disturb shared stores. Verify absence from disk and Git registration. Record protected items and measured free-space change separately. |

This is an operating policy, **not a deletion mechanism**. The starter kit reads supplied observations only. Nothing in it runs Git, contacts a forge, schedules work or changes a checkout. Native-managed trees stay under native controls. Historical and abandoned work needs a human keep, preserve or discard decision. A closed but unmerged PR is not acceptance.

## Daily exception report

Use an existing storage check to reconcile physical checkouts against Git registrations and the owner roster. Deduplicate by verified identity. Separate primary repositories, native worktrees, recovery stores and tools from linked development worktrees. Report gaps, never a false zero. For each linked development tree, record creation time and latest observed activity (commits, edits, actual testing and PR updates; exclude audit reads). Flag age and inactivity separately after seven days, including old work still being tested. Age never authorizes removal. Group changed exceptions by owner instead of running a new agent review per tree.

Track distinct trees, verified completed trees still present, accepted but held, stale, and unknown. Counts can overlap: a stale accepted tree is one tree. Give exceptions an owner and next check. Do not equate matches, estimated sizes or missing entries with recovered space.

## Replay the example

From the kit root:

```sh
python3 -B scripts/worktree-review.py < examples/worktrees.json
```

This optional offline exercise uses a separate snapshot, not an artifact manifest or live queue. `as_of` is the supplied observation time. Use UTC seconds and opaque unique IDs, never paths. `pr` is `open`, `draft`, `merged`, `closed`, `abandoned`, `none` or `unknown`. `human_merge` and `landed` mean independently verified identity and exact change. `released` covers all consumers. `clear` requires independent confirmation of ownership, registration, clean state and no protections or locks. `managed` means a native tool controls the tree. Use null for missing facts, not false confidence. `coverage` must be `complete` or `partial`; partial totals are lower bounds. Keep unresolved PRs and unavailable evidence for review. Invalid snapshots fail with exit 2.

The example has a newly completed tree, an older tree still in testing, a stale abandoned idea and a merged tree with an unresolved hold. Only the first is ready for owner closeout review. Every result has `action: NONE`. The tool cannot authenticate evidence or grant authority.
