---
name: airun-terminal-logger
description: Wraps user-executed PowerShell 7 and Bash/Zsh terminal commands in the write-first airun (or grun) logger so exact command inputs, pre-entry parameter-binding errors, live outputs, exit codes, and Ctrl+C interruptions sync automatically to Run_Logs without manual copy-pasting. Use whenever giving the user a terminal command or script to run, checking command outcomes after the user says done or reports an error, or setting up zero-blind-spot terminal logging.
---
# Write-First Terminal Command Logger (airun)

Ensure every user-executed terminal command records its exact input string to disk before parameter binding or execution, and read the resulting run log directly instead of asking the user to copy and paste terminal output.

## When to Use

- Providing any PowerShell 7 (`pwsh`) or Bash/Zsh command for the user to run in their terminal.
- Verifying what happened after the user says "done", "ran it", "it failed", or "check the log".
- Setting up or troubleshooting `Invoke-AiRun.ps1` (`airun` / `grun`) or `airun.sh` in a new environment.

## Core Workflow

1. **Verify target script parameters before emitting any command.**
   - Read the target `.ps1` (`param(...)` block) or CLI `--help` / source file first whenever accessible in the workspace or synced cloud folder.
   - Never guess or carry over unverified flag names from earlier conversation turns.

2. **Prefix user-facing terminal commands with `airun` (or the user's configured alias such as `grun`).**
   - Because internal script loggers never run when shell parameter binding (`ParameterBindingException`), path lookup, or syntax validation fails before line 1, prefixing with `airun` flushes `[AIRUN_INPUT]` and `[AIRUN_CMD]` to disk *before* execution starts.
   - For single scripts or CLI commands:

     ```powershell
     airun "$HOME\path\to\Script.ps1" -NoPause -CommitMessage 'Ship v1.2.0'
     ```

   - For multi-step PowerShell 7 one-liners, pass a scriptblock on a single `;`-joined line (omitting `-NoProfile` so the user's profile and `airun` function stay loaded):

     ```powershell
     airun { git -C C:\Repos\App status; gh release list --repo owner/repo --limit 5 }
     ```

   - If the user has configured a custom alias in their profile (such as `grun`), prefer their alias in user-facing snippets.

3. **Read synced logs first on follow-up turns.**
   - When a cloud-synced or local log directory is accessible (such as `_Gemini_Drop\Run_Logs` or `.airun/logs`), inspect `LATEST_AIRUN_<Slug>.log` (or `LATEST_AIRUN.log` / `AIRUN_HISTORY.jsonl`) first before asking the user for terminal output.
   - Verify three fields in every log check:
     - `[AIRUN_INPUT]` timestamp matches the current turn (never trust a stale log from an earlier run).
     - `[AIRUN_CMD]` matches the intended command and flags.
     - `[AIRUN_EXIT]` reports `STATUS=PASS` and `EXIT_CODE=0` (or inspect `[AIRUN_EXCEPTION]` / `[ERROR]` if `STATUS=FAIL` or `INTERRUPTED`).

4. **Graceful bootstrap when `airun` is not yet installed.**
   - If `airun` is not yet installed on the user's machine (or if synced log access is unavailable), offer the 1-step setup in `references/cli-reference-and-bootstrap.md` (from `RealFearTheReaper/airun`), or fall back to an inline `try / catch` wrapper without stalling the user's primary task.

## Companion Global Rule Template

For harnesses supporting global rules (such as `~/.gemini/config/rules/`), copy `templates/airun_terminal_logger_rule.md` into your global rules folder to keep write-first terminal logging active across every session.

## Gotchas

- Never pass `-NoProfile` when launching interactive PowerShell 7 commands that rely on `airun` or `grun`, because `-NoProfile` skips loading the user's `$PROFILE` where the function and aliases are registered.
- Never log unrelated private shell commands automatically via global prompt hooks; keep `airun` explicit and opt-in so the user stays in full control of which commands sync to shared log folders.
- Always keep inline credential redaction active (`[REDACTED_TOKEN]`, `[REDACTED_KEY]`, `[REDACTED]`) before writing `[AIRUN_CMD]` or command output to disk.
