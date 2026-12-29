# Failure-Cascade Taxonomy & Root-Cause Postmortem Playbook

Use this reference when diagnosing multi-attempt (`v1 -> vN`) failure cascades, classifying root causes vs proximate triggers, or writing blameless engineering postmortems.

## 1. Six-Axis Failure-Cascade Taxonomy (`C1`..`C6`)

Most multi-attempt failure cascades (`3+` consecutive failed runs or patches) stem from an initial defect compounded by one or more cascade amplifiers:

| Code | Cascade Axis | Mechanism | Deterministic Breaker |
| :--- | :--- | :--- | :--- |
| `C1` | **Untested Generator or Speculative Patching** | Emitting generated code, escaped strings, embedded scripts, or regex replacements directly to a live target without round-trip AST/syntax compilation or unit tests. | Extract generated payloads in a temp directory and run native syntax/AST compile + unit tests before delivery. |
| `C2` | **Narrow or Synthetic Verification Scope** | Testing only happy-path synthetic inputs while omitting real target state (historical files, untracked `.git/info/exclude` entries, empty arrays, BOM/CRLF byte framing, or strict hook flags). | Build dry-run fixtures from real repository/ledger snapshots and run the exact downstream verifier gates prior to shipping. |
| `C3` | **Downstream Symptom Chasing (`Last-Line Bias`)** | Reading only the final exception or `finally`-block cleanup error instead of the chronologically first causal fault (`First@L<line>`). | Run `scripts/inspect_failure_cascade.py --logs ...` to pin the first causal error line and suppress cascade tail noise. |
| `C4` | **Shared Mutable State, Locks & Write-Exec Races** | Running test/build commands concurrently with file edits, copying live WAL databases via raw file copy, leaving file/SQLite handles open on Windows NTFS (`WinError 32`), or mutating half-applied state from `v1`. | Enforce write-before-exec turn barriers, atomic temp-then-replace writes, online `sqlite3.Connection.backup()`, and explicit `contextlib.closing()`. |
| `C5` | **Stale Context, Compaction Amnesia & Schema Guessing** | Carrying over unverified CLI flags, SQL column names, or earlier-turn process assumptions across context compaction or long sessions without re-reading live files. | Re-read governing files, `param()` / `argparse` definitions, and `PRAGMA table_info` schemas live in the active turn before mutating. |
| `C6` | **Blind Retry Amplification (`>2` Strikes Without Isolation)** | Retrying opaque commands or shipping `v2`, `v3`, `v4` patches directly against production/user folders without isolating a minimal reproduction harness. | Enforce the **2-Strike Halt**: after `v2` fails, freeze live writes, diff `v1..v2` (`--diff-attempts`), and prove fail-to-pass locally first. |

## 2. Chronological `v1 -> vN` Cascade Mapping Table

When auditing a failure cascade, reconstruct the exact causal chain across attempts rather than summarizing errors out of order:

| Attempt | Artifact / Run | First Causal Error (`File:Line`) | Attempted Change | Cascade Classification (`C1`..`C6`) & Why It Failed | Gate That Catches It Pre-Delivery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `v1` | Initial script or patch | Exact first exception / exit code | Initial implementation | Primary root cause (e.g., `C1` uncompiled generated syntax or `C5` guessed schema column) | Round-trip AST compile / schema check |
| `v2` | First hotfix | Exact first error in `v2` | Patch applied to `v1` | Proximate fix or `fix_induced_shift` (e.g., fixed syntax but hit `C2` untracked-file or path-scope bug) | Real-snapshot dry-run fixture |
| `v3` | Second hotfix | Exact first error in `v3` | Patch applied to `v2` | Secondary invariant collision (e.g., downstream hook/verifier contract missed in `v2`) | Full downstream verifier execution in dry-run |
| `vN` | Clean pass | `EXIT_CODE=0` (`0` errors) | Verified minimal fix | Root-cause closure + verified end-state assertions | Automated regression test / static lint |

### Detecting `fix_induced_shift`

A step exhibits `fix_induced_shift` when:

1. Attempt `v(k)` eliminates the exact `first_error_kind` / `first_error_line` seen in `v(k-1)`, **and**
2. Attempt `v(k)` fails at a *new* fault location introduced either by the edit hunk itself (observable via `--diff-attempts`) or by advancing execution into an previously unexercised stage that lacked pre-flight dry-run coverage.

Separating **newly introduced edit bugs** (regression in edited lines) from **newly uncovered downstream stage gates** (pipeline depth advancement) prevents misattributing deep-stage contract failures to earlier syntax fixes.

## 3. Cross-Stack Primary Diagnostic Probes (Read-Only First)

Always run non-destructive read-only probes before mutating files:

- **Python 3 (`3.11+`):**
  - Syntax & byte-compilation gate: `python3 -m py_compile script.py`
  - Crash / deadlock C-level stack dump: `python3 -X faulthandler script.py` (or `PYTHONFAULTHANDLER=1`)
  - Chained post-mortem inspection (`__cause__` / `__context__`): `python3 -m pdb -c "exceptions" script.py`
  - Allocation leak diffing: `tracemalloc.start(25)` + `snapshot2.compare_to(snapshot1, 'lineno')`
- **PowerShell 7 (`pwsh 7.4+`):**
  - Structured error inspection on last failure: `Get-Error -Newest 1` (inspects `.Exception`, `.InnerException`, `.InvocationInfo.PositionMessage`, and `.ScriptStackTrace`)
  - Native AST parser gate without execution: `[System.Management.Automation.Language.Parser]::ParseFile($path, [ref]$tokens, [ref]$errors)`
  - Strict uninitialized-variable & property guard: `Set-StrictMode -Version 3.0`
- **Git & Working-Tree Hygiene:**
  - Automated binary search for regression commit: `git bisect start <bad> <good> && git bisect run <cmd>`
  - Inspect tracked vs untracked/excluded files accurately: `git ls-files --cached -z` vs `git status --porcelain=v1 --ignored`
- **SQLite 3 & FTS5:**
  - Schema truth before querying: `PRAGMA table_info(<table_name>);` and `SELECT type, name, sql FROM sqlite_master;`
  - Physical + FTS5 index consistency: `PRAGMA quick_check;` and `INSERT INTO <fts_table>(<fts_table>) VALUES('integrity-check');` (always `rollback()` implicit transactions before calling `conn.backup()`)
- **Windows / Win32 / Sysinternals:**
  - Open file-handle owner (`WinError 32` / `ERROR_SHARING_VIOLATION`): `handle64.exe -nobanner <path_fragment>`
  - First/second-chance crash minidump: `procdump64.exe -accepteula -e -ma <process_or_pid>`
  - File/Registry/DLL path trace: `Procmon64.exe` filtered by `Process Name` and `Result != SUCCESS`
- **Playwright & Chromium DevTools:**
  - Post-mortem trace replay (DOM snapshots, network HAR, console errors): `npx --yes playwright show-trace trace.zip`
  - Unhandled page and network failures: attach listeners to `page.on("pageerror", ...)` and `page.on("requestfailed", ...)`

## 4. Blameless Postmortem & Prevention Gate Selector

Every postmortem closes with four concise sections (`<= 1` page):

1. **Incident Summary & Impact:** Exact window, affected workflow/component, number of failed attempts (`v1..vN`), and user/token/time cost.
2. **Chronological Timeline & First Causal Error:** Timestamped `v1 -> vN` table distinguishing the *root cause* (why `v1` failed and why pre-delivery checks missed it) from *cascade amplifiers* (why `v2..v(N-1)` did not close it in one pass).
3. **What Worked vs What Failed:** Signals that accurately localized the fault vs blind spots that delayed recovery.
4. **Prevention Action (Pick Exactly the Lowest-Cost Effective Tier):**

   - **Tier 1 - Zero-Token Code, Test, or Pre-Flight Verifier (`Preferred Default`):** Add an AST/lint rule, unit test (`def test_*`), or real-fixture dry-run assertion when the defect is mechanically checkable (`+0` prompt tokens).
   - **Tier 2 - On-Demand Skill or Scoped `trigger: glob` Rule:** Update a domain skill or file-pattern rule only when the failure reflects a recurring judgment pattern across multiple tasks that static code cannot decide alone.
   - **Tier 3 - No Permanent Rule (`One-Off Incident`):** Record the fix in commit/release notes without adding standing prompt prose when an existing rule already covers it or the fault is non-recurring.
