# Agent Housekeeping Framework (AHF)

**A practical framework for sustainable, autonomous AI operations.** Developed by Pacific Cloud Solutions. Version 0.2.0 • audit only • no cleanup mode.

One agent says the build is finished. Another needs it to reproduce a bug. Which one is right? Both. AHF gives teams a way to record both answers without letting one process discard the other’s work.

## Zero completed development worktrees

Follow [one idea from draft PR to verified closeout](framework/worktree-lifecycle.md). Reuse one branch and worktree per affected repository. A designated human accepts the change. Age prompts a question, not deletion. Try the daily report on four synthetic trees:

```sh
python3 -B scripts/worktree-review.py < examples/worktrees.json
```

Expect one closeout review and one stale decision. This reads an offline snapshot, never a live repository.

## Start with a single decision

Pick one generated directory that you are allowed to inspect. Ask who created it, who still needs it and what it would take to reproduce it. Try the [field guide](framework/field-guide.md) or paste the [universal prompt](prompts/universal-agent.md) into an approved local workflow. Do not give a hosted tool private paths or customer data without permission.

## Five-minute exercise

From a trusted, reviewed copy of this directory, with Python 3.11+ and no elevated privileges:

```sh
python3 -B scripts/validate.py < examples/single-agent/build.json
python3 -B scripts/dry-run.py --example-at 2026-01-13T00:00:00Z < examples/single-agent/build.json
python3 -B scripts/dry-run.py --example-at 2026-01-13T00:00:00Z < examples/multi-agent/retest.json
python3 -B scripts/dry-run.py < examples/distributed-development/offline.json
python3 -B -m unittest discover -s tests -v
```

Expect shape valid, candidate for review, in use, and review required. Every decision returns `action: NONE`. The example clock is only for replay. Omit it for a current UTC check. Each invocation reads one UTF-8 JSON object, up to 16 KiB; malformed claims return exit 2. A valid shape or code 0 is **not approval**. Treat the entire reviewed kit (including its local schema and imports) as code. No runtime packages, remote API, shell evaluation or installation required.

On Linux with procfs and a trusted local filesystem you can also inventory the included example tree:

```sh
python3 -B scripts/inventory.py "$PWD/examples"
```

Output includes logical and allocated regular-file bytes, counts and flags, not paths or file contents. Exit 0 means traversal finished without flags, 1 means review the flags, 2 means incomplete. Inventory never infers ownership or savings. Read [limits](framework/safety-requirements.md) first. On other systems use the [worksheet](examples/worksheet.md). Tests create temporary synthetic files only.

## Use it with a team

- [Principles](framework/principles.md) • [Decision flow](framework/architecture.md) • [Lifecycle](framework/artifact-lifecycle.md) • [Retention](framework/retention-policies.md)
- [Coordinator](prompts/housekeeping-coordinator.md) • [Development](prompts/development-agent.md) • [Creative](prompts/creative-agent.md) • [Backlog](prompts/historical-cleanup.md)
- [Reusable skill](skills/agent-housekeeping/SKILL.md) • [Generic](integrations/generic/README.md) • [Hermes](integrations/hermes/README.md) • [Codex](integrations/codex/README.md) • [Claude Code](integrations/claude-code/README.md)
- [Schema](schemas/manifest.schema.json) • [Security](SECURITY.md) • [Contributing](CONTRIBUTING.md)

Integration notes describe handoffs, not certified integrations. The kit is licensed under the [Apache License, Version 2.0](LICENSE).

Need an independent review of a shared build? [Talk to Pacific Cloud Solutions](https://pacificcloudsolutions.com/contact) about one workflow. No credentials or file listings needed.
