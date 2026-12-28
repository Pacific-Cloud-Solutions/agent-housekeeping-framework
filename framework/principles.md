# Six principles

1. **Ownership.** The producer accounts for its jobs and delegated work. A path name is not evidence of ownership.
2. **Lifecycle.** Mark active before use. Retire the smallest useful unit; never inherit a parent’s disposition. For [Git worktrees](worktree-lifecycle.md), aim for zero completed development trees still present, not a cap on active work.
3. **Separation.** The producer supplies context, the machine coordinator checks local conditions, and the human sets risk limits. A hold from any consumer is sufficient to stop.
4. **Recoverability.** Rebuild in a new approved sandbox, compare outputs and check behavior while keeping the original. Time it. Reproducible does not mean cheap.
5. **Prevention.** Plan what to reuse, isolate, retain and review before starting a job. Close the loop at handoff.
6. **Observability.** Track growth by owner and class, exceptions, actual capacity change and rebuild delay. A skipped item needs an explanation, not an optimistic savings estimate.

**Acceptance test:** Give two reviewers the same folder and conflicting use records. Both should preserve it and identify who can resolve the conflict.
