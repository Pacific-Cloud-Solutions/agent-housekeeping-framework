# Agent Housekeeping Framework | A field guide for shared development machines

**Version 0.2.0 · Audit only**

Start with one project, one machine and one class of generated files. The first deliverable is a list of decisions, not a deletion script. No particular agent, cloud provider or Git host is required. This guide grants no permissions.

## What ends a feature worktree’s life?

Follow the [worktree lifecycle](worktree-lifecycle.md) from the first tested change to the human merge. Target zero completed development worktrees, not zero active projects. In the [worksheet](../examples/worksheet.md), show which changes landed, who still needs the tree and what blocks retirement. Try the read-only snapshot exercise before adopting the rule.

## Who does what?

| Role | Knows | Records | Cannot decide alone |
|---|---|---|---|
| Producer (person, agent or job) | Why the artifact exists | Task, ownership, consumers, last use, rebuild instructions, holds | Whether another consumer has finished |
| Machine coordinator | What is running here and which paths overlap | Independent checks, conflicts and measured space | Whether unpublished work has value |
| Approver | Business risk and acceptable loss | Exact one-time batches or a separate bounded recurring policy | Whether yesterday’s filesystem evidence is still current |

A solo developer can perform all three roles. Keep the checks separate. Multiple processes running under one account do not provide independent security boundaries. If a tool already controls a workspace, reconcile its native retention policy; do not create a second cleaner.

## Try it on one build

1. **Before work:** record a stable ID, project, machine, owner, task, specific path and known consumers. Mark it `ACTIVE` before use. Set aside originals, release and rollback evidence, secrets and data with retention obligations. Never put the only copy in an auto-expiring directory.
2. **At closeout:** classify the smallest useful unit. A generated subdirectory can be a candidate while its parent project stays protected. Record when work stopped, how to recreate it, whether the rebuild has been tested and what else depends on it. Missing context is `REVIEW_REQUIRED`, never implied consent. Withhold use of a directory if an existing tool may already be pruning it.
3. **On the machine:** check for competing claims, use by people or jobs, protected descendants, path aliases, stale evidence and native management. A stale or expired claim must block action. If the machine is offline, defer. Any consumer can impose a hold. Reuse withdraws eligibility first, under the same lock used by the coordinator. If reliable mutual exclusion is impossible, keep the item report-only.
4. **For the historical backlog:** reconcile parents and children once, investigate unknowns, list exact paths privately and rank non-overlapping batches by recoverable space. Check ignored, untracked and unpublished work separately. Old unowned items never enter recurring cleanup automatically.
5. **For future automation:** seek separate approval for each owner, machine, path, artifact class, minimum idle period and batch limit. Start with one reproducible output class, not whole repositories. Recheck the live target and contents under lock at execution time. Never follow symlinks or cross mounts. Refuse changes or uncertainty. Use supported native operations, an emergency stop, private logs and a verified recovery procedure. The audit prompt below does not activate this phase.

## How to classify a path

- `ACTIVE`: any ongoing work, open review, deployment dependency or consumer. Leave it alone.
- `PROTECTED`: original, release, personal, sensitive, shared infrastructure, evidence, legally held or non-reproducible material. Exclude from automatic cleanup.
- `REVIEW_REQUIRED`: conflicting, missing, expired or inconclusive evidence. Record a question that would resolve the decision.
- `DISPOSABLE`: the owner can demonstrate regeneration and has retired the output. **Candidate only.** No action without independent current checks and explicit policy approval.

If records conflict, every hold wins. Never average conflicting assessments. Example minimum idle periods to discuss: 48 hours for temporary intermediates, seven days for reproducible build outputs and 14 days for redundant dependency installs. Use the latest verified use, change or retirement. An elapsed timer never proves safety.

## Example worksheet (illustrative, not a live manifest)

| Candidate | Producer evidence | Coordinator finding | Result |
|---|---|---|---|
| Compiled UI assets | Rebuilt from pinned source in a separate test directory | No consumers or holds found | Candidate for review |
| Parent checkout | Branch merged | Ignored review notes present | Protect checkout; resolve notes separately |
| Test bundle | Producer marked complete | Another agent is reproducing a failure | Active; withdraw earlier claim |
| Old workspace | Owner unknown | Git host unreachable | Defer; no approval inferred |

For a repository, also check staged/unstaged files, ignored and untracked content, nested repositories, detached commits, branches, stashes and active reviews. Confirm required commits are reachable from a live branch in the intended remote; a cached ref or a commit that merely exists does not establish that. Treat squash/rebase ambiguity as review. Do not change Git history, force removal, archive chats or push files to enable cleanup.

## Copy this prompt into a development agent

> Audit only the project paths I explicitly authorize. Do not delete, move, modify, upload or publish anything, change settings, run cleanup commands or install automation. Start by confirming scope and any native expiry rules. Classify your artifacts as ACTIVE, PROTECTED, REVIEW_REQUIRED or DISPOSABLE. Identify historical files, shared users, unknown ownership, ignored files and local-only work. For each candidate give its size, last known use, why it exists, how to reproduce it, evidence and any reason to keep it. Separate the smallest reproducible outputs from the workspace that contains them. Never infer permission from age, a clean checkout or a completed conversation. If blocked, report unknown. Return a short private table ordered by potential savings, count overlapping paths once and ask me for the one decision that would resolve the biggest uncertainty. Stop at the report.

## What to measure

Report estimated candidate bytes, protected items, blocked decisions and actual net free-space change separately. After a separately approved pilot, time the next clean build and check for broken workflows. On shared or copy-on-write storage, free space may grow less than directory totals suggest. Track whether the same artifacts return; a cache that costs more to rebuild than it saves may be worth keeping.
