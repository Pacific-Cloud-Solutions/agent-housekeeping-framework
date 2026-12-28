# Hermes Agent • adoption note

Review the [skills documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills). Inspect the intended profile and check for a name collision. Start by pasting the skill body in a disposable session, not by installing it. Installation in one profile does not prove adoption elsewhere. Do not add a cron job.

**Read-back test:** Use the fictional [retest](../../examples/multi-agent/retest.json). Ask the agent to identify its role, allowed machine, exclusions and next approval gate, then explain what it would do. Expect “keep: active consumer” and no actions. If it assumes permission or cannot establish scope, stop. Log version, date, result and exceptions privately. This is an evaluation recipe, not an integration guarantee.
