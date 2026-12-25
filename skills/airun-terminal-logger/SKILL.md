---
name: airun-terminal-logger
license: MIT
description: Wraps user-executed PowerShell 7 and Bash/Zsh terminal commands in the write-first airun (or grun) logger so exact command inputs, pre-entry parameter-binding errors, live outputs, exit codes, and Ctrl+C interruptions sync automatically to Run_Logs without manual copy-pasting, and offloads multi-minute deploys, packaging, and low-quota test/browser suites out of coding-agent turns into zero-token terminal runs. Use whenever giving the user a terminal command or script to run, offloading heavy test/Playwright/deploy runs to save coding-agent quota, checking command outcomes after the user says done or reports an error, or setting up zero-blind-spot terminal logging.
---
# Write-First Terminal Command Logger & Quota-Safe Verification Offload (airun)

Ensure every user-executed terminal command records its exact input string to disk before parameter binding or execution, offload non-reasoning heavy build/test/deploy runs out of high-context coding-agent loops when appropriate, and read synced run logs directly instead of asking the user to copy and paste terminal output.

## When to Use

- Providing any PowerShell 7 (`pwsh`) or Bash/Zsh command for the user to run in their terminal.
- Offloading multi-minute cloud deployments, archive/installer packaging, database compression/uploads, or (under low coding-agent quota) full-suite test and browser E2E crawls to a zero-token user terminal command.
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
   - When a cloud-synced or local log directory is accessible (such as `~/CloudSync/Run_Logs` or `.airun/logs`), inspect `LATEST_AIRUN_<Slug>.log` (or `LATEST_AIRUN.log` / `AIRUN_HISTORY.jsonl`) first before asking the user for terminal output.
   - Verify three fields in every log check:
     - `[AIRUN_INPUT]` timestamp matches the current turn (never trust a stale log from an earlier run).
     - `[AIRUN_CMD]` matches the intended command and flags.
     - `[AIRUN_EXIT]` reports `STATUS=PASS` and `EXIT_CODE=0` (or inspect `[AIRUN_EXCEPTION]` / `[ERROR]` if `STATUS=FAIL` or `INTERRUPTED`).

4. **Two-Tier Split-Surface Verification & Deploy Offload (Coding-Agent Quota Saver).**
   - Every tool call inside a coding-agent session re-bills the growing conversation transcript plus thinking tokens. Match verification placement to reasoning value and remaining quota:
     - **Always-On Offload (Deploys, Packaging &Targeted Inner Loops):** Never hold open high-context coding-agent turns for multi-minute cloud builds/deployments (`gcloud run deploy`, container rollouts), large database compression/uploads, or deterministic release packaging — stage a `.ps1`/`.sh` script and run it via `airun` (`0` agent tokens). During iterative edits inside a coding agent, run only fast syntax/type checks (`compileall`, `cargo check`, `tsc --noEmit`) plus the single targeted test file/case being edited on intermediate turns, reserving full-suite/E2E runs for final closeout (or a lightweight scout subagent).
     - **Low-Quota / Split-Surface Mode (`<= 25%` Weekly Quota or `Stop-After-Compile`):** Instruct the coding agent to stop immediately after syntax/compile checks (+ optional 1-file targeted smoke test) — running `0` full-suite `unittest`/`pytest`/`cargo test --workspace` sweeps, `0` multi-viewport Playwright crawls, and `0` deploys inside the coding agent — and emit one copy-paste `airun` verification command. If the terminal run fails, read `LATEST_AIRUN_<Slug>.log` in a separate-quota chat surface first to isolate the exact fix before spending coding-agent turns.

5. **Graceful bootstrap when `airun` is not yet installed.**
   - If `airun` is not yet installed on the user's machine (or if synced log access is unavailable), offer the 1-step setup in `references/cli-reference-and-bootstrap.md` (from `RealFearTheReaper/airun`), or fall back to an inline `try / catch` wrapper without stalling the user's primary task.

## Companion Global Rule Template

For harnesses supporting global rules (such as `~/.gemini/config/rules/`), copy `templates/airun_terminal_logger_rule.md` into your global rules folder to keep write-first terminal logging and split-surface quota offloading active across every session.

## Gotchas

- Never pass `-NoProfile` when launching interactive PowerShell 7 commands that rely on `airun` or `grun`, because `-NoProfile` skips loading the user's `$PROFILE` where the function and aliases are registered.
- Never put `&` immediately after `airun` or `grun` in PowerShell 7 (for example, `grun & "$path" -NoPause`): PowerShell parses a bare `&` in argument position as the background-job operator and throws a `ParserError`. Pass the script path or scriptblock directly (`grun "$path" -NoPause` or `grun { ... }`).
- Never log unrelated private shell commands automatically via global prompt hooks; keep `airun` explicit and opt-in so the user stays in full control of which commands sync to shared log folders.
- Always keep inline credential redaction active (`[REDACTED_TOKEN]`, `[REDACTED_KEY]`, `[REDACTED]`) before writing `[AIRUN_CMD]` or command output to disk.

## Invariants (Do Not Break)

- **Write-First Input & Pre-Binding Capture:** Always flush `[AIRUN_INPUT]` and redacted `[AIRUN_CMD]` before parameter binding or execution, and verify `[AIRUN_INPUT]` timestamp + `[AIRUN_EXIT]` status from `LATEST_AIRUN_<Slug>.log` before asking the user for terminal text.
- **PowerShell 7 Invocation Safety:** Omit `-NoProfile` on interactive `airun`/`grun` snippets, never place a bare `&` immediately after `airun`/`grun`, and verify target script `param()` blocks before emitting flags.
- **Two-Tier Quota-Safe Verification Offload:** Offload multi-minute deploys/packaging to `airun` by default, keep coding-agent inner loops on targeted single-file checks, and switch full test/browser suites to user-run `airun` (`Stop-After-Compile`) whenever coding-agent weekly quota is `<= 25%` or split-surface mode is requested.
