# Compaction Hooks & Clean-Room Handoff Templates

Portable companion templates for **Rules 13-14** of `epistemic-discipline`: survive long-session context compaction without *false continuity* and transition cleanly from research/audit turns into fresh build or release sessions.

## 1. Five-Line `Resume Pointers` Header (`task.md` / `.handoff/ACTIVE_TASK.md`)

Pin this compact 5-line header at the top of your active workspace checklist on any multi-step task (`8+` turns) so a compacted or resumed session knows exactly which full files to reload before acting:

```markdown
## Resume Pointers
- **Active Task:** <1-line goal and current step>
- **Governing Skills & Rules:** <exact skill/rule file paths to re-read in full on resume>
- **Target Files / Artifacts:** <exact repo, spec, or output paths>
- **Required Contracts:** <exact schema, header, encoding, or CLI flags>
- **Next Verification Gate:** <exact command, linter, or browser test to run next>
```

## 2. Zero-Install `[CLEAN-ROOM HANDOFF]` Fenced Card Template

When transitioning out of a deep (`12+`-turn) research/audit thread or after context compaction, stage detailed specs to disk (if available) and emit a single fenced `text` code block starting on line 1 with `[CLEAN-ROOM HANDOFF]`:

```text
[CLEAN-ROOM HANDOFF]
1. Objective: <1-2 concise sentences stating the target deliverable and release milestone>
2. Verified State & Decisions: <exact version numbers, SHAs, schemas, and settled choices not to re-litigate>
3. Active Files / Artifacts: <exact file paths, staged specs, or URLs>
4. Governing Rules to Load: <exact skills, rules, or memories to re-read in full on Turn 1>
5. Immediate Next Action: <exact first step and verification gate>
```

Pair the fenced card with a fresh-session launch prompt:
- In web chat UIs: `[Open Fresh Gemini Chat](https://gemini.google.com/app)` (or click **Handoff Ready** in Gemini Full Session Exporter `v1.5.0+` to launch and pre-fill automatically).
- In local IDEs: `"Open a fresh IDE agent session and paste the [CLEAN-ROOM HANDOFF] block above."`

## 3. Cross-Platform Deterministic Hook Script (`.hooks/compaction_guard.py`)

Zero-dependency Python 3.10+ hook script that runs outside the LLM loop:
- `pre-compact`: snapshots the current Git branch/status and any `Resume Pointers` header from `task.md` or `.handoff/ACTIVE_TASK.md` into `.handoff/LATEST_HANDOFF.md` (UTF-8 without BOM).
- `session-start`: reads `.handoff/LATEST_HANDOFF.md` (and optional `.handoff/CRITICAL_INVARIANTS.md`) and prints a `< 15`-line Critical Invariants Card to stdout so the harness re-injects exact pointers after compaction or session restart.

```python
#!/usr/bin/env python3
"""Deterministic PreCompact & SessionStart guard for AI coding harnesses."""

from __future__ import annotations

import argparse
import datetime
import pathlib
import subprocess
import sys


def run_git(repo: pathlib.Path, args: list[str]) -> str:
    try:
        res = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        return res.stdout.strip() if res.returncode == 0 else ""
    except Exception:
        return ""


def extract_resume_pointers(repo: pathlib.Path) -> list[str]:
    for candidate in (
        repo / ".handoff" / "ACTIVE_TASK.md",
        repo / "task.md",
        repo / "HANDOFF.md",
    ):
        if not candidate.is_file():
            continue
        lines = candidate.read_text(encoding="utf-8", errors="replace").splitlines()
        out: list[str] = []
        in_block = False
        for line in lines:
            if line.strip().lower().startswith("## resume pointers"):
                in_block = True
                continue
            if in_block:
                if line.startswith("## "):
                    break
                if line.strip():
                    out.append(line.rstrip())
                if len(out) >= 6:
                    break
        if out:
            return out
    return []


def cmd_pre_compact(repo: pathlib.Path) -> int:
    handoff_dir = repo / ".handoff"
    handoff_dir.mkdir(parents=True, exist_ok=True)
    branch = run_git(repo, ["rev-parse", "--abbrev-ref", "HEAD"]) or "no-git"
    head = run_git(repo, ["log", "-1", "--oneline"]) or "none"
    dirty = [ln for ln in run_git(repo, ["status", "--short"]).splitlines() if ln.strip()]
    pointers = extract_resume_pointers(repo)

    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    card = [
        "# Latest Compaction Snapshot",
        f"- Timestamp: {now}",
        f"- Branch: {branch} | HEAD: {head}",
        f"- Dirty Files ({len(dirty)}): {', '.join(dirty[:5]) if dirty else 'clean'}",
        "- Cold-Start Gate: Re-read full governing skills/rules before mutating files or emitting handoffs.",
    ]
    if pointers:
        card.extend(pointers[:5])

    out_path = handoff_dir / "LATEST_HANDOFF.md"
    out_path.write_bytes(("\n".join(card[:12]) + "\n").encode("utf-8"))
    return 0


def cmd_session_start(repo: pathlib.Path) -> int:
    handoff = repo / ".handoff" / "LATEST_HANDOFF.md"
    invariants = repo / ".handoff" / "CRITICAL_INVARIANTS.md"
    lines: list[str] = ["[CRITICAL INVARIANTS CARD - POST-COMPACTION COLD-START GATE]"]
    if handoff.is_file():
        for ln in handoff.read_text(encoding="utf-8", errors="replace").splitlines():
            if ln.strip() and not ln.startswith("# "):
                lines.append(ln.rstrip())
    if invariants.is_file():
        for ln in invariants.read_text(encoding="utf-8", errors="replace").splitlines():
            if ln.strip() and not ln.startswith("# "):
                lines.append(ln.rstrip())
    if len(lines) == 1:
        return 0
    print("\n".join(lines[:14]))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="PreCompact / SessionStart compaction guard.")
    parser.add_argument("mode", choices=["pre-compact", "session-start"])
    parser.add_argument("--repo", type=pathlib.Path, default=pathlib.Path.cwd())
    ns = parser.parse_args()
    if ns.mode == "pre-compact":
        return cmd_pre_compact(ns.repo.resolve())
    if ns.mode == "session-start":
        return cmd_session_start(ns.repo.resolve())
    sys.stderr.write(f"[FAIL] compaction_guard.py: unknown mode {ns.mode!r}\n")
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit:
        raise
    except Exception as exc:
        sys.stderr.write(f"[FAIL] compaction_guard.py ({type(exc).__name__}): {exc}\n")
        sys.exit(1)
```

## 4. Harness Wiring Examples

### Claude Code (`.claude/settings.json`)

```json
{
  "hooks": {
    "PreCompact": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 .hooks/compaction_guard.py pre-compact --repo ."
          }
        ]
      }
    ],
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 .hooks/compaction_guard.py session-start --repo ."
          }
        ]
      }
    ]
  }
}
```

### Cursor / Antigravity / CLI Harnesses (`hooks.json`)

```json
{
  "preCompact": "python3 .hooks/compaction_guard.py pre-compact --repo .",
  "sessionStart": "python3 .hooks/compaction_guard.py session-start --repo ."
}
```
