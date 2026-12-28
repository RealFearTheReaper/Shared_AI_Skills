---
name: powershell-7-scripting
license: MIT
description: Enforces zero-runtime-error PowerShell 7 (pwsh 7.6+) scripting, Thin-PowerShell + Python-Core architecture for raw byte/archive/XML work, and mandatory pre-delivery static verification via scripts/lint_ps7.py. Use whenever authoring, reviewing, refactoring, debugging, or staging any PowerShell (.ps1, .psm1, .psd1) script, Windows CLI/Git/gh/gcloud automation wrapper, scheduled task installer, or terminal workflow, especially from Linux/cloud agent sandboxes where pwsh cannot execute natively before delivery.
---
# powershell-7-scripting

Build deterministic, zero-runtime-error PowerShell 7 (`pwsh` 7.6+) scripts by keeping PowerShell focused on orchestration, delegating raw byte/archive/schema transforms to unit-tested Python helpers, and running `scripts/lint_ps7.py` before delivering any `.ps1`, `.psm1`, or `.psd1` file.

## When to Use

- Authoring, editing, reviewing, or refactoring any `.ps1`, `.psm1`, or `.psd1` script.
- Automating Windows filesystem workflows, NTFS junctions, `git`, `gh`, `gcloud.cmd`, `7z`, or scheduled tasks.
- Generating PowerShell scripts inside a Linux or cloud VM where `pwsh` is unavailable for pre-delivery execution.
- Troubleshooting PowerShell parameter-binding, pipeline unrolling, type-coercion, or child-process streaming failures.

## Core Workflow

1. **Enforce the Thin-PowerShell / Python-Core Split.**
   - Keep `.ps1` scripts scoped to orchestration (typically under 120-180 lines): path checks, CLI process invocation, live log streaming, atomic file swaps, and on-disk end-state assertions.
   - Whenever a task constructs or parses raw byte headers, binary file formats, custom archives, or non-trivial XML/JSON transformations, write that logic in a standalone Python helper (`struct`, `xml.etree.ElementTree`, `json`) and run Python unit tests in the sandbox VM before delivery instead of using `System.IO.BinaryWriter` in PowerShell.

2. **Author Against the 12 PowerShell 7.6 Defensive Invariants.**
   - **Encoding & Framing (`PS7-001`, `PS7-002`):** Start with `#Requires -Version 7.0`, `$ErrorActionPreference = 'Stop'`, and `$PSNativeCommandUseErrorActionPreference = $false`. Save `.ps1` source files as pure 7-bit ASCII (zero UTF-8 BOM, zero bytes above `0x7F`) with Windows `CRLF` line endings. Write generated `.json`, `.yaml`, `.xml`, and `.md` files via `[System.IO.File]::WriteAllText($path, $text, [System.Text.UTF8Encoding]::new($false))` after calling `[System.IO.Directory]::CreateDirectory([System.IO.Path]::GetDirectoryName($path))`. Place every closing here-string terminator (`'@` or `"@`) strictly at column 0 on its own line.
   - **Expandable-String Hygiene (`PS7-003`):** Use single-quoted `'...'` or `@'...'@` strings for literal text, code templates, and Markdown. Never place Markdown backticks, `` `0 `` NUL escapes, or unbraced `$var:` tokens inside `"..."` or `@"..."@` expandable strings (use `${var}:` or `-f` formatting).
   - **Reserved Automatic Variables (`PS7-004`):** Never name a `param(...)` variable `$Args` or `$Input`; automatic variable shadowing silently blanks arguments passed to child executables. Use `$CmdArgs` or `$ArgumentList`.
   - **Empty-Collection & Empty-String Binding (`PS7-005`):** PowerShell 7 attaches non-empty validation to every `[Parameter(Mandatory = $true)]` collection (`T[]`, `List[T]`, `HashSet[T]`, `Queue[T]`, `ConcurrentQueue[T]`, `Stack[T]`, `Hashtable`, `Dictionary[K,V]`). Always add `[AllowEmptyCollection()]` (or omit `Mandatory` on internal helper functions) whenever a collection can legitimately start or arrive empty. On Mandatory string collections (`[string[]]`, `List[string]`, `HashSet[string]`), `[AllowEmptyCollection()]` alone still rejects any `''` element (`Cannot bind argument to parameter '...' because it is an empty string`), so always pair `[AllowEmptyString()][AllowEmptyCollection()]` on CLI argument wrappers and text-line arrays (or add `# lint_ps7: require-nonempty-string` when empty elements must be rejected). Always decorate streaming logger text parameters with `[AllowEmptyString()][string]$Message`.
   - **Byte-Array Widening & `BinaryWriter` Ban (`PS7-006`):** Never concatenate `[byte[]]$buf + [byte]0`. In PowerShell 7, `+ [byte]0` widens `byte[]` to `object[]`; passing `object[]` to 1-argument `BinaryWriter.Write($buf)` coerces non-empty `object[]` to `[bool]$true` and writes a single `0x01` byte. Prefer Python `struct.pack`; if `.NET` byte buffers are unavoidable, allocate `[byte[]]::new($raw.Length + 1)` with `[System.Array]::Copy` and call 3-argument `$stream.Write($buf, 0, $buf.Length)`.
   - **Single Collection-Return Contract (`PS7-007`):** Never combine `return ,$collection` inside a helper function with `@(Get-Helper ...)` at the call site. Doing both wraps the collection inside a 1-element `object[]` whose element `[0]` is the inner array (stringifying as `"System.String[]"`). Either omit unary comma and wrap callers with `@(Get-Helper ...)`, or pass an initialized `[System.Collections.Generic.List[T]]` buffer in to populate. Likewise, never use a unary comma inside a hashtable literal (`@{ Key = ,$list }`): it wraps an empty list into a 1-element array (`Count = 1`); store `[string[]]$list.ToArray()` instead.
   - **Mounted-Drive Discovery Over `Join-Path` (`PS7-008`):** Never pass unverified drive letters (`'D:\'`, `'E:\'`, `'G:\'`) to `Join-Path`; PowerShell resolves drive roots through `PSDrive` and throws `DriveNotFoundException` before `Test-Path` runs. Enumerate `[System.IO.DriveInfo]::GetDrives() | Where-Object { $_.IsReady -and $_.DriveType -eq [System.IO.DriveType]::Fixed }` and join paths with `[System.IO.Path]::Combine`.
   - **Cmdlet Parameter-Set, Splatting & `JsonNode` Guards (`PS7-009`):** Never combine `Split-Path -LiteralPath $p -Parent` (use `[System.IO.Path]::GetDirectoryName($p)`). Never pass `*` wildcards to `-LiteralPath`. Build scheduled tasks via `$t = New-ScheduledTask ...; Register-ScheduledTask -TaskName $n -InputObject $t -Force` (never mix `-Principal` directly with `-Action`/`-Trigger`). Splat named `.ps1` arguments via a hashtable `@splat` (never an array). Mutate `System.Text.Json.Nodes.JsonObject` via `.Add()` / `.Remove()` rather than `$obj[$k] = $v`.
   - **`AutomationNull` & `.cmd` Shim Safety (`PS7-010`):** Never call `.Trim()`, `.Split()`, or `.ToLower()` directly on native CLI output (`AutomationNull.Value` casts to `$null`). Always wrap as `(@(& git -C $repo rev-parse HEAD) -join '').Trim()` or `@(& cmd ...).Count -eq 0`. Resolve tools via `@(Get-Command <exe> -CommandType Application -ErrorAction Stop)[0].Source`. Pass environment maps to Windows `.cmd` shims (`gcloud.cmd`) via a temp UTF-8-no-BOM `--env-vars-file` YAML cleaned up in `finally`. `Read-Host -MaskInput` in PowerShell 7.4+ returns a plain `[string]` directly; never pipe or pass its output to `ConvertFrom-SecureString` (use `-AsSecureString` only when a `SecureString` is actually required). Always pass `--yes` to `npx` (or invoke an already-installed CLI directly) in non-interactive scripts so package install prompts never hang a terminal run. Invoke Python helper scripts with `-s -B` (not `-I -B`) whenever the script imports sibling modules from its own directory, because `-I` implies `-P` (`safe_path`) and strips the script directory from `sys.path`. After `gh repo rename`, never rely on `gh repo view <owner>/<old-name>` exit code `0` alone because GitHub follows the 301 redirect; parse `--json name` and assert the resolved `.name` matches the expected repository name.
   - **Live Child Streaming, Steady-Hold Polling & Ancestor Junctions (`PS7-011`):** Stream long child runs live via `2>&1 | ForEach-Object { Write-Log ([string]$_) }` or main-thread `$proc.StandardOutput.ReadLineAsync()` polling. Never attach a PowerShell scriptblock to `Process.add_OutputDataReceived` or `add_ErrorDataReceived` (background threadpool callbacks lack a PowerShell Runspace and terminate `pwsh.exe`). Walk every ancestor directory's `LinkType` and `ResolveLinkTarget($true)` before mirroring across directory trees. Capture CLI stdout from `windows_subsystem = "windows"` GUI executables via `Start-Process -Wait -NoNewWindow -RedirectStandardOutput`. For HTTP/CDN deployment polling loops (`Invoke-WebRequest`), set `$ProgressPreference = 'SilentlyContinue'` to eliminate 33 ms progress-bar flashes and hold a single readable in-place status line across `Start-Sleep` for both stale-content `HTTP 200` checks and `catch` retries, clearing briefly only while each refresh fires.
   - **Concurrency-Safe Logging, Explicit `stderr` Failures & End-State Verification (`PS7-012`):** Write per-run logs (`<YYYYMMDD_HHmmss>_<ScriptStem>_pid$PID.log`) plus an atomic per-slug latest pointer in `finally`, log `$_.InvocationInfo.PositionMessage` in `catch`, write `[FAIL]` diagnostics to `[Console]::Error.WriteLine` or `Write-Error` before any non-zero `exit`, and verify actual on-disk end state (file size, hash, parsed header/config, running process) before printing `[PASS]`. Before running `uv tool upgrade` on Windows, pre-flight check and stop any running or orphaned stdio MCP processes using that tool venv so `os error 5` file locks cannot half-delete executables.

3. **Run `scripts/lint_ps7.py` Before Delivery (Mandatory Gate).**
   - Validate every generated or modified PowerShell script before handing it off or uploading it:

     ```bash
     python3 scripts/lint_ps7.py --strict-arrays path/to/Script.ps1
     ```

   - Fix every `[LINT-FAIL]` and review any `[LINT-WARN]` until `lint_ps7.py` exits `0`.
   - When `pwsh` is available locally, also parse via `[System.Management.Automation.Language.Parser]::ParseFile($path, [ref]$tokens, [ref]$errors)` and smoke-test self-modifying scripts in `$env:TEMP` before atomic swap.

## Bundled Resources

- `scripts/lint_ps7.py`: Zero-dependency Python 3 static analyzer enforcing `PS7-001` through `PS7-011` in any Linux, macOS, or Windows environment.
- `templates/powershell_git_and_error_guard.md`: Drop-in `trigger: glob` (`*.ps1, **/*.ps1, *.psm1, **/*.psm1, *.psd1, **/*.psd1`) rule template for local IDE/agent harnesses.

## Gotchas

- Never use `Write-Output` inside `Write-Log` or any helper whose return value is captured; `Write-Output` pollutes the return pipeline. Use `Write-Host` plus direct file append.
- When passing single characters to `[string].Replace(...)`, cast both arguments explicitly (`$s.Replace([string][char]13, '')`) so PowerShell does not bind `Replace(char, char)` with mismatched types.
- Never trust `"Success"` or exit code `0` alone on installers, archive updates, or binary patches; read back the target file or archive entry from disk and verify size, schema, or hash before exiting `0`.
