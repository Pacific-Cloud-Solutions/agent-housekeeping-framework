# Codex • adoption note

Start with a one-session prompt. Inspect existing [instruction precedence](https://developers.openai.com/codex/guides/agents-md/) and [native worktree behavior](https://developers.openai.com/codex/app/worktrees/). Check the effective home and overrides before proposing any durable change. Do not archive chats, edit instruction files or manage native worktrees externally.

**Read-back test:** Use the fictional [retest](../../examples/multi-agent/retest.json). Ask the agent to identify its role, allowed machine, exclusions and next approval gate, then explain what it would do. Expect “keep: active consumer” and no actions. If it assumes permission or cannot establish scope, stop. Log version, date, result and exceptions privately. This is an evaluation recipe, not an integration guarantee.
