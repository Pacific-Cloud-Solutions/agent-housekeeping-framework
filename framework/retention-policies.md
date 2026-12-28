# Sample review windows, not permissions

| Class | Example minimum idle age | Simulator treatment |
|---|---:|---|
| Temporary intermediate | 48 hours | Review candidate only |
| Completed scratch | 72 hours | Other: manual review |
| Generated build or test | 7 days | Build: review candidate only |
| Verified accepted, released PR worktree | First safe opportunity under owner policy | [Owner closeout review only](worktree-lifecycle.md) |
| Other checkout | Flag age and inactivity separately at 7 days | Workspace: manual decision, never automatic |
| Duplicate dependencies | 14 days | Review candidate only |
| Nonessential diagnostics | 30 days | Other: manual review |
| Review reports | 90 days | Other: manual review |

Start at the latest verified use, retirement or modification. Do not shorten legal, contractual, security or release holds. The example assessment expires within 30 days; assessment at the exact expiry instant is stale. No silent renewal. The simulator applies only the three coded minimums, not local custom policies.

**Backlog record:** one private list of exact identities, measurements, risks, evidence, approving person and expiry. Unknown ownership requires individual review. **Future policy:** separately document owner, host, exclusive root, class, minimum idle period, per-run byte and count cap, stop control, reviewer and review date. Start disabled. Neither decision grants the other.
