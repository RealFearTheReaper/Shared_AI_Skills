---
name: local-file-drive-collector
license: MIT
description: Generates a defensive, user-run PowerShell 7 (.ps1) workspace diagnostic snapshot script with automatic redaction and a manifest so multi-file project reviews work cleanly through synced _Gemini_Drop folders. Use whenever an audit or debugging review needs 2 or more local project files, diagnostics, or logs staged into a synced folder instead of manual one-by-one file selection, or whenever the user asks for a PowerShell snapshot script.
---
# Local File Drive Collector

Generate a ready-to-run PowerShell 7 (`.ps1`) diagnostic snapshot script that stages requested project files into `_Gemini_Drop` (under the user's synced Google Drive root) with automatic sensitive-field redaction and a manifest, so an AI assistant with Drive access can inspect the full set without manual file-by-file uploads.

## When to Use

- An audit, debugging pass, or architecture review needs 2 or more local Windows project files (such as workspace rules, skill files, tool manifests, diagnostic logs, INI/TOML settings, or repo `AGENTS.md` metadata).
- Requested project files span multiple directories (for example, local development repositories or user-specified tool workspaces) where a single user-run snapshot script is faster than manual file picking.
- The user asks for a PowerShell 7 script to stage local diagnostic files into their synced Drive folder for review.
- Skip for a single small file the user already has open and can share faster than running a script.

## Steps

1. **Choose a descriptive script and snapshot folder name.**
   - Name the script `Collect-<Topic>.ps1` (for example, `Collect-AntigravityConfig.ps1` or `Collect-AppLogs.ps1`).
   - Auto-detect the user's Google Drive root across Mirror mode (`Join-Path $HOME 'My Drive'`) first, falling back to mounted fixed/stream drives (`[System.IO.DriveInfo]::GetDrives()` joined via `[System.IO.Path]::Combine`) only when Mirror mode is absent, while supporting an explicit `-OutputRoot` override.
   - Default the snapshot destination to `<My Drive>\_Gemini_Drop\<Topic>_Audit\snapshot_<yyyy-MM-dd_HHmm>` (or a dedicated `latest` mirror folder when building a recurring scheduled snapshot) so repeated runs avoid sync-lock collisions.

2. **Target PowerShell 7 (`pwsh`) with strict defensive guards.**
   - Start with `#Requires -Version 7.0`, `[CmdletBinding()]`, `$ErrorActionPreference = 'Stop'`, `$PSNativeCommandUseErrorActionPreference = $false`, and `[switch]$NoPause`.
   - Decorate mandatory collection parameters with `[AllowEmptyCollection()]`, never call `.Trim()`, `.Split()`, or `.ToLower()` directly on native command output (`AutomationNull` guard), never embed unescaped Markdown backticks inside double-quoted `"..."` strings, and never pass `-NoProfile` in user-facing PowerShell 7 launch commands unless the user explicitly asks for it.
   - Verify the resolved Google Drive root exists with `Test-Path -LiteralPath` and run `Set-Location -LiteralPath` before doing work so the script never runs from an unintended working directory.
   - Use `-LiteralPath` on all file operations, keep `.ps1` source pure 7-bit ASCII, and write generated text/JSON/Markdown files as UTF-8 without BOM (`[System.Text.UTF8Encoding]::new($false)`).
   - Wrap top-level execution in `try / catch / finally` with `if (-not $NoPause) { Read-Host 'Press Enter to close' | Out-Null }`.

3. **Sanitize sensitive fields automatically on structured config and log files.**
   - Before writing any structured JSON, INI, TOML, YAML, or environment/settings file into the synced snapshot folder, automatically mask sensitive authentication keys, credentials, session values, and provider prefixes with `<REDACTED>`.
   - Preserve all non-sensitive structure, paths, tool names, and settings so the diagnostic review remains complete while safe for cloud sync.

4. **Include `MANIFEST.md` (or `MANIFEST.json`) and `ENVIRONMENT.md` in every snapshot.**
   - `ENVIRONMENT.md`: collection timestamp (24-hour time), Windows OS caption and build number, PowerShell version, relevant tool paths/versions, total files collected, and count of redacted files.
   - `MANIFEST.md` / `MANIFEST.json`: list of every collected file (relative path, byte size, SHA-256 hash when needed for diffing, whether redacted, original source path) plus checked paths that were not present on disk.

5. **Respect workspace boundaries and skip heavy build noise.**
   - Skip large compiled caches, `.git` internals, `node_modules`, `target`, `dist`, and `build` directories unless specifically requested.
   - Respect any user-defined private folder exclusions recorded in the user's preferences or prompt.

6. **Deliver raw to `_Gemini_Drop` (or standalone `.ps1` when Drive write is unavailable).**
   - When Google Drive write access is available, stage the `.ps1` script directly as a raw UTF-8 file into `_Gemini_Drop` (archiving or using staged-filename swap via `_Superseded` so Drive Mirror never creates `(1)` duplicates). Otherwise deliver the standalone `.ps1` file directly (`text/plain`). Never bundle `.ps1` scripts inside a downloadable `.zip` archive (browser and chat filters often strip `.ps1` files from archives).
   - Include a concise PowerShell 7 (`pwsh`) launch snippet (`Unblock-File -LiteralPath` + process-scoped `-ExecutionPolicy Bypass` + `& $script`, without `-NoProfile`).

## Gotchas

- Never target legacy Windows PowerShell 5.1, `Set-Content -Encoding UTF8` (which writes a BOM in older hosts), or mounted drive-letter fallbacks when Mirror mode (`Join-Path $HOME 'My Drive'`) is active.
- Never skip automatic redaction on structured settings, MCP configuration, or environment files before writing a snapshot folder.
- Remind the user to wait a few seconds for Google Drive to finish syncing before asking the assistant to read the collected snapshot folder.

## Invariants (Do Not Break)

- **Zero-Zip Raw Script Delivery:** Stage `.ps1` collector scripts as raw files into `_Gemini_Drop` via Move-Then-Write / staged swap (`_Superseded`) when Drive write is available (or deliver standalone `.ps1`), never inside a `.zip` archive.
- **Mandatory Secret Redaction:** Always mask sensitive authentication fields and provider values to `<REDACTED>` before writing structured config or log files into the synced snapshot folder.
- **PowerShell 7.6 Safety:** Enforce pure 7-bit ASCII `.ps1` files, UTF-8 without BOM outputs, `-LiteralPath` everywhere, `[AllowEmptyCollection()]` on mandatory collections, single-quoted Markdown strings, zero `AutomationNull` instance-method traps, and zero unrequested `-NoProfile` flags.
