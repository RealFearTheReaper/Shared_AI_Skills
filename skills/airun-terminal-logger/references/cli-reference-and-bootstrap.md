# airun CLI Reference & Self-Contained Bootstrap

Companion reference for `airun` ([RealFearTheReaper/airun](https://github.com/RealFearTheReaper/airun)). Use these install commands or self-contained reference implementations whenever setting up write-first terminal logging on a new machine.

## 1. 1-Command Install from `RealFearTheReaper/airun`

### PowerShell 7 (Windows, macOS, Linux)

```powershell
git clone --depth 1 https://github.com/RealFearTheReaper/airun.git "$env:TEMP\airun"
& "$env:TEMP\airun\Install-AiRun.ps1" -NoPause
```

With a custom cloud-synced log folder and optional `grun` alias:

```powershell
& "$env:TEMP\airun\Install-AiRun.ps1" -LogDir "$HOME\CloudSync\Run_Logs" -ExtraAliases @('grun') -NoPause
```

### Bash or Zsh (macOS, Linux, WSL)

```bash
mkdir -p ~/.airun/bin
curl -fsSL https://raw.githubusercontent.com/RealFearTheReaper/airun/main/airun.sh -o ~/.airun/bin/airun.sh
chmod +x ~/.airun/bin/airun.sh
echo 'source "$HOME/.airun/bin/airun.sh"' >> ~/.bashrc
source ~/.airun/bin/airun.sh
```

## 2. Log File Contract (`Run_Logs` / `.airun/logs`)

Every `airun` invocation writes four structured artifacts:

1. **Per-run immutable log (`<YYYYMMDD_HHmmss>_airun_<Slug>_pid<PID>.log`)**:
   - Flushes `[AIRUN_INPUT]` (local + UTC ISO-8601 timestamps, PID, slug), `[AIRUN_CWD]`, and secret-redacted `[AIRUN_CMD]` **before** parameter binding or command execution.
   - Streams stdout, stderr, warnings, and `Write-Host` records live while redacting common credential patterns (personal access tokens, cloud API keys, bearer headers, and `api_key`/`token`/`secret`/`password` assignments).
   - Appends `[AIRUN_EXIT]` (`STATUS=PASS|FAIL|INTERRUPTED`, `EXIT_CODE`, `DURATION_MS`, `UTC`) inside `finally`.
2. **Global latest pointer (`LATEST_AIRUN.log`)**: Atomic copy of the latest `airun` run.
3. **Per-slug latest pointer (`LATEST_AIRUN_<Slug>.log`)**: Atomic per-script/per-tool pointer preventing concurrent tasks from clobbering each other (plus automatic backfill of `LATEST_PWSH_<Slug>.log` if a child PowerShell script fails pre-entry parameter binding).
4. **Append-only JSONL ledger (`AIRUN_HISTORY.jsonl`)**: Records `"event":"input"` before execution and `"event":"exit"` on completion.
