---
trigger: always_on
description: "Write-first terminal command logging (airun / grun) and pre-invocation parameter verification."
---

# Write-First Terminal Command Discipline (airun)

- **Verify Parameters First**: Before giving the user any `.ps1` or CLI command to run, inspect the target script's `param()` block or CLI flags directly rather than carrying over unverified flags from prior turns.
- **Use `airun` (or `grun`) Prefix**: Prefix user-facing PowerShell 7 and Bash/Zsh terminal commands with `airun` (or `grun` when aliased in the user's profile), formatted as a single `;`-joined line without `-NoProfile`, so `[AIRUN_INPUT]` and `[AIRUN_CMD]` are flushed to `Run_Logs` *before* parameter binding or execution.
- **Check Logs First**: When `Run_Logs` (or `.airun/logs`) is accessible and the user reports completion or an error, read `LATEST_AIRUN_<Slug>.log` / `AIRUN_HISTORY.jsonl` first and verify the timestamp, `[AIRUN_CMD]`, and `[AIRUN_EXIT]` verdict instead of asking the user to copy-paste terminal text.
