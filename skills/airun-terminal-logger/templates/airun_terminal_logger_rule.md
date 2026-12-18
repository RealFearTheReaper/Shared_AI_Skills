---
trigger: always_on
description: "Write-first terminal command logging (airun / grun), pre-invocation parameter verification, and two-tier coding-agent verification offload."
---

# Write-First Terminal Command & Quota-Offload Discipline (airun)

- **Verify Parameters First**: Before giving the user any `.ps1` or CLI command to run, inspect the target script's `param()` block or CLI flags directly rather than carrying over unverified flags from prior turns.
- **Use `airun` (or `grun`) Prefix**: Prefix user-facing PowerShell 7 and Bash/Zsh terminal commands with `airun` (or `grun` when aliased in the user's profile), formatted as a single `;`-joined line without `-NoProfile` and without a bare `&` after `airun`/`grun`, so `[AIRUN_INPUT]` and `[AIRUN_CMD]` flush to `Run_Logs` *before* parameter binding or execution.
- **Two-Tier Heavy-Suite & Deploy Offload**: Keep iterative coding-agent turns on fast syntax checks + the single targeted test file; offload multi-minute cloud deploys/packaging to `airun` by default (`0` agent tokens), and when coding-agent weekly quota is `<= 25%` (or `Stop-After-Compile` is requested), stop after compile/syntax checks and emit one `airun` command for full test/browser suites.
- **Check Logs First**: When `Run_Logs` (or `.airun/logs`) is accessible and the user reports completion or an error, read `LATEST_AIRUN_<Slug>.log` / `AIRUN_HISTORY.jsonl` first and verify the timestamp, `[AIRUN_CMD]`, and `[AIRUN_EXIT]` verdict instead of asking the user to copy-paste terminal text.
