<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ecosystem-dark.svg">
  <img alt="Shared_AI_Skills portable installation and 8-skill ecosystem diagram" src="assets/ecosystem-light.svg" width="100%">
</picture>

# Shared AI Skills

Portable, self-contained `SKILL.md` playbooks for Gemini, Google Antigravity, Claude Code, Cursor, Windsurf, and any compatible AI assistant. Install the full library or pick one skill in a single command—no custom agent framework or private setup required.

## Included Skills (`v2.19.0`)

| Skill | What It Adds |
| :--- | :--- |
| `skills/ui-ux-craft` | Calm dark-first OKLCH design, 3-Layer Dual-Audience novice + power-user architecture, 3-tier platform-scoped viewport defaults (`390x844` responsive shell, `>= 12px` horizontal-scroll fidelity islands, `>= 960px` desktop workbenches), Two-Layer Plain-English & Scope Preservation copy rules, opt-in printability, WCAG 2.2 AA tooltips, 7 automated verification gates, and a portable `trigger: glob` rule template. |
| `skills/epistemic-discipline` | Primary-source verification, explicit `UNVERIFIED` labeling, direct premise correction, anti-sycophancy engineering pushback, fresh-read-before-write anti-clobber gating, four-layer context compaction defense (`Resume Pointers`, `[CLEAN-ROOM HANDOFF]`, `PreCompact`/`SessionStart` hooks), and a portable `always_on` rule template. |
| `skills/root-cause-debugging` | Evidence-first root-cause debugging, first-causal-error triage, 2-strike failure-cascade containment, isolated reproduction before mutation, and zero-dependency `scripts/inspect_failure_cascade.py` log/JSONL streak & paired-attempt diff analyzer. |
| `skills/powershell-7-scripting` | Zero-runtime-error PowerShell 7 (`pwsh` 7.6+) defensive scripting invariants, Thin-PowerShell + Python-Core split, zero-dependency `scripts/lint_ps7.py` static analyzer, and a portable `trigger: glob` rule template. |
| `skills/airun-terminal-logger` | Write-first PowerShell 7 and Bash/Zsh terminal logging (`airun` / `grun`), pre-entry error & `Ctrl+C` capture, two-tier coding-agent verification/deploy quota offloading, and a portable `always_on` rule template. |
| `skills/github-repo-publishing` | Public-only repo hygiene, installer-readable SPDX `license:` frontmatter and copyleft screening, Two-Layer Plain-English READMEs, `<= 160`-char zero-backtick About descriptions, SemVer releases, and a 1-tap GitHub Actions skill publisher. |
| `skills/agent-self-improvement` | Offline reflection audits, `post_compaction_drift` detection, `evolution_ledger.json` drift tracking, retrieval-grounded memory checks, VISE trace-aligned workflow diffs, PAWL anytime-valid retirement and DCB counterfactual control gates, informed-callback confirm-first framing, Fail-to-Pass promotion gates, and backup-safe skill patching. |
| `skills/notebooks-first-research` | 4-tier grounding-first research workflow across native Notebook tools, IDE Notebook MCP servers, local desktop `NotebookBridge` SQLite FTS5 + File-IPC mirrors, and synced `_Notebook_Mirrors` cloud digests before open web search. |
| `skills/local-file-drive-collector` | PowerShell 7 snapshot collector with automatic credential redaction and SHA-256 manifests. |
| `skills/universal-discord-output` | Clean, character-capped Markdown formatting for Discord announcements, release notes, and changelogs. |

## Quick Install

### Option 1: 1-Command CLI (Antigravity, Claude Code, Cursor, Windsurf, Codex)

```bash
# Interactive skill picker
npx skills add RealFearTheReaper/Shared_AI_Skills

# Or install a single skill directly
npx skills add RealFearTheReaper/Shared_AI_Skills --skill ui-ux-craft
npx skills add RealFearTheReaper/Shared_AI_Skills --skill epistemic-discipline
npx skills add RealFearTheReaper/Shared_AI_Skills --skill airun-terminal-logger
```

### Option 2: PowerShell 7 or Bash (No Node.js Required)

```powershell
git clone --depth 1 https://github.com/RealFearTheReaper/Shared_AI_Skills.git "$env:TEMP\Shared_AI_Skills"
Get-ChildItem -LiteralPath "$env:TEMP\Shared_AI_Skills\skills" -Directory | Copy-Item -Destination "$env:USERPROFILE\.gemini\skills" -Recurse -Force
```

```bash
git clone --depth 1 https://github.com/RealFearTheReaper/Shared_AI_Skills.git /tmp/Shared_AI_Skills
mkdir -p ~/.gemini/skills && cp -r /tmp/Shared_AI_Skills/skills/* ~/.gemini/skills/
```

### Option 3: Gemini Web (Skills Manager)

Download the [latest release ZIP](https://github.com/RealFearTheReaper/Shared_AI_Skills/releases/latest) and upload any `skills/<skill-name>/` folder inside **Skills Manager**.

### Optional Global Rules, Compaction Hooks & 1-Tap Publishing

- Copy `skills/ui-ux-craft/templates/ui_ux_universal_defaults.md`, `skills/epistemic-discipline/templates/epistemic_discipline_rule.md`, or `skills/airun-terminal-logger/templates/airun_terminal_logger_rule.md` into `~/.gemini/config/rules/` to apply those defaults across every session.
- Use `skills/epistemic-discipline/templates/compaction_hooks_and_handoff.md` for the 5-line `Resume Pointers` checklist header, zero-install `[CLEAN-ROOM HANDOFF]` fenced card, and cross-platform Python `.hooks/compaction_guard.py` (`PreCompact` + `SessionStart`) hook recipe.
- Copy `skills/github-repo-publishing/templates/publish-skill.yml` into `.github/workflows/publish-skill.yml` to publish skill updates from any phone or laptop via GitHub Actions.

## Starfield Modding Skills

Starfield Creation Engine 2 and xEdit / SF1Edit modding skills live in their own dedicated repo: [RealFearTheReaper/Starfield-AI-Skills](https://github.com/RealFearTheReaper/Starfield-AI-Skills).

## License

MIT License. See [LICENSE](LICENSE).
