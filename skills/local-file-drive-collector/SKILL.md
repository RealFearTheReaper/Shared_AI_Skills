---
name: local-file-drive-collector
license: MIT
description: Generates a PowerShell 7 (.ps1) collector script that gathers local Windows files, app configs, logs, or workspace folders into Google Drive (_Gemini_Drop) with automatic secret redaction and a manifest so Gemini can read them directly from Drive. Use whenever Gemini needs access to multiple local Windows files (2 or more files, nested directories, app configs, logs, diagnostics, or cross-folder audits) instead of asking the user to manually locate and upload files one by one, or whenever the user asks for a script to gather local files into Drive.
---
# Local File Drive Collector

Generate a ready-to-run PowerShell 7 (`.ps1`) collector script that snapshots local Windows files into the user's Google Drive (`My Drive\_Gemini_Drop`) with automatic secret redaction, so an AI agent with Drive access can inspect the full set without manual file-by-file uploads.

## When to Use

- The assistant needs 2 or more local Windows files (such as app configurations, rules, skills, MCP configs, logs, INI/TOML files, or repo `AGENTS.md` metadata) to perform an audit, debug an issue, or review a setup.
- Requested files are scattered across multiple directories (for example, `%USERPROFILE%`, `%APPDATA%`, local development folders, or synced workspaces).
- The user asks for a script to collect or stage local files into Google Drive for inspection.
- Skip for a single small file the user already has open and can share faster than running a script.

## Steps

1. **Choose a descriptive script and snapshot folder name.**
   - Name the script `Collect-<Topic>.ps1` (for example, `Collect-AntigravityConfig.ps1` or `Collect-AppLogs.ps1`).
   - Auto-detect the user's Google Drive root across Mirror mode (`Join-Path $env:USERPROFILE 'My Drive'`) first, falling back to mounted Stream-mode drive letters (`D:` through `Z:` for `<Drive>:\My Drive`, checking `G:\My Drive` first) only when Mirror mode is absent, while supporting an explicit `-OutputRoot` override.
   - Default the snapshot destination to `<My Drive>\_Gemini_Drop\<Topic>_Audit\snapshot_<yyyy-MM-dd_HHmm>` (or a dedicated `latest` mirror folder when building a recurring scheduled snapshot) so repeated runs avoid sync-lock collisions.

2. **Target PowerShell 7 (`pwsh`) with strict defensive guards.**
   - Start with `#Requires -Version 7.0`, `[CmdletBinding()]`, `$ErrorActionPreference = 'Stop'`, `$PSNativeCommandUseErrorActionPreference = $false`, and `[switch]$NoPause`.
   - Never call `.Trim()`, `.Split()`, or `.ToLower()` directly on native command output (`AutomationNull` guard), never embed unescaped Markdown backticks inside double-quoted `"..."` strings, and never pass `-NoProfile` in user-facing PowerShell 7 launch commands unless the user explicitly asks for it.
   - Verify the resolved Google Drive root exists with `Test-Path -LiteralPath` and run `Set-Location -LiteralPath` before doing work so the script never runs blindly from `%USERPROFILE%` or `System32`.
   - Use `-LiteralPath` on all file operations, keep `.ps1` source pure 7-bit ASCII, and write generated text/JSON/Markdown files as UTF-8 without BOM (`[System.Text.UTF8Encoding]::new($false)`).
   - Wrap top-level execution in `try / catch / finally` with `if (-not $NoPause) { Read-Host 'Press Enter to close' | Out-Null }`.

3. **Sanitize secrets automatically on config and log files.**
   - Before writing any JSON, INI, TOML, ENV, YAML, or settings file into Drive, redact common credential key names (`api_key`, `apikey`, `token`, `access_token`, `refresh_token`, `client_secret`, `secret`, `password`, `passwd`, `authorization`, `x-api-key`, `cookie`, `bearer`, `private_key`) as well as recognizable Google API/OAuth credentials, OpenAI service keys, GitHub personal access tokens, and Authorization Bearer header values with `<REDACTED>`.
   - Preserve all non-secret structure, paths, tool names, and settings so the audit remains complete while safe for cloud sync.

4. **Include `MANIFEST.md` (or `MANIFEST.json`) and `ENVIRONMENT.md` in every snapshot.**
   - `ENVIRONMENT.md`: collection timestamp (24-hour time), Windows OS caption and build number, PowerShell version, relevant tool paths/versions, total files collected, and count of redacted files.
   - `MANIFEST.md` / `MANIFEST.json`: list of every collected file (relative path, byte size, SHA-256 hash when needed for diffing, whether redacted, original source path) plus checked paths that were not present on disk.

5. **Respect workspace boundaries and skip heavy build noise.**
   - Skip large compiled caches, `.git` internals, `node_modules`, `target`, `dist`, and `build` directories unless specifically requested.
   - Respect any user-defined private folder exclusions recorded in the user's preferences or prompt.

6. **Deliver raw to `My Drive\_Gemini_Drop` (or standalone `.ps1` when Drive write is unavailable).**
   - When Google Drive write access is available, upload the `.ps1` script directly as a raw file (`mime_type: "application/octet-stream"`) into `My Drive\_Gemini_Drop`, moving any existing file with the same name into `_Gemini_Drop\_Superseded` first so Drive Mirror never creates `(1)` duplicates. Otherwise deliver the standalone `.ps1` file directly (`text/plain`). Never bundle `.ps1` scripts inside a downloadable `.zip` archive (browser/chat filters often strip `.ps1` files from archives).
   - Include a concise PowerShell 7 (`pwsh`) launch snippet (`Unblock-File -LiteralPath` + process-scoped `-ExecutionPolicy Bypass` + `& $script`, without `-NoProfile`).

## Gotchas

- Never target legacy Windows PowerShell 5.1 or `Set-Content -Encoding UTF8` (which writes a BOM in older hosts); always use `[System.Text.UTF8Encoding]::new($false)`.
- Never skip secret redaction when copying `mcp_config.json`, `app_storage.json`, `settings.json`, or `.env` files into Google Drive.
- Remind the user to wait a few seconds for Google Drive to finish syncing before asking the assistant to read the collected snapshot folder.

## Invariants (Do Not Break)

- **Zero-Zip Raw Script Delivery:** Upload `.ps1` collector scripts raw (`application/octet-stream`) to `_Gemini_Drop` via Move-Then-Write (`_Superseded`) when Drive write is available (or deliver standalone `.ps1`), never inside a `.zip` archive.
- **Mandatory Secret Redaction:** Always redact credential keys and provider tokens to `<REDACTED>` before writing config or log files into Google Drive.
- **PowerShell 7.6 Safety:** Enforce pure 7-bit ASCII `.ps1` files, UTF-8 without BOM outputs, `-LiteralPath` everywhere, single-quoted Markdown strings, zero `AutomationNull` instance-method traps, and zero unrequested `-NoProfile` flags.
