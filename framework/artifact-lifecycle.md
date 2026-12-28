# A claim, not a command

Apply the [worktree lifecycle](worktree-lifecycle.md) to Git development. Record human acceptance, consumer release and verified retirement as separate events. A worktree is never a disposable build output.

A claim names a stable machine, project, owner, task and artifact using opaque IDs. Keep the exact path, file identity, evidence, dependencies, timestamps and recovery recipe in a restricted worksheet. No credentials. A recovery reference identifies evidence; it is never executable text.

| Producer state | Meaning | What changes it? |
|---|---|---|
| ACTIVE | Needed now | Explicit retirement after the last consumer signs off |
| PROTECTED | Irreplaceable, held or excluded | Documented release of the hold by its owner, then review |
| REVIEW_REQUIRED | Missing or conflicting evidence | Resolve each open question or keep the item |
| DISPOSABLE | Owner nominates a reproducible output | Reuse, change, expiry or conflict withdraws the claim |

The simulator checks one snapshot at a time. It does not merge claims. If the same artifact is nominated by one owner and held by another, keep it. For example, compare the single-agent build with the multi-agent retest and hold examples. The positive claim cannot cancel either hold. A null fact is unknown. No implicit consent.

Timestamps use `YYYY-MM-DDTHH:MM:SSZ`. Retirement follows or equals both last use and change; assessment follows the minimum interval after retirement. A candidate requires all five timestamps, a positive exclusive claim, tested rebuild, a recovery reference, three explicit negative risk flags and a live window. Re-assess from scratch after reuse. This tests assertions, not their truth.
