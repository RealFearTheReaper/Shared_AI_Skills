# Shared AI Skills

Public reusable Agent Skills for Gemini, Google Antigravity, and compatible AI agent harnesses covering UI/UX engineering, agent self-evolution, research workflows, GitHub publishing, Discord formatting, and local file collection.

## Included Skills

| Skill | Focus |
| :--- | :--- |
| `skills/ui-ux-craft` | Dark-first low-density (`60-68ch`) UI/UX craft, grayscale-safe printability, `390x844` mobile responsiveness, WCAG 2.2 AA tooltips, OKLCH color systems, 6 automated browser verification gates, and a portable `always_on` rule template. |
| `skills/epistemic-discipline` | Strict epistemic discipline, primary-source verification, explicit `UNVERIFIED` labeling, premise correction, engineering pushback & anti-sycophancy rules, exact UI click-path steps, and a portable `always_on` rule template. |
| `skills/agent-self-improvement` | Structured reflection audits, `evolution_ledger.json` drift tracking, sycophancy/over-fitting regression checks, falsifiable predictions, collateral-regression checks, rollback failure distillation, and backup-safe skill patching. |
| `skills/notebooks-first-research` | Grounding-first research workflow prioritizing curated reference notebooks before open-web search. |
| `skills/github-repo-publishing` | Public-ready GitHub repository hygiene, Keep a Changelog + SemVer releases, About metadata, and hardened PowerShell 7 Git/gh workflows. |
| `skills/airun-terminal-logger` | Write-first PowerShell 7 & Bash/Zsh terminal command logger (`airun` / `grun`) capturing exact command inputs, pre-entry parameter errors, secret-redacted live streams, and `Ctrl+C` states for cloud-synced AI agents, plus an `always_on` rule template. |
| `skills/local-file-drive-collector` | PowerShell 7 local file collector with secret redaction and SHA-256 manifests for cloud-drive handoff. |
| `skills/universal-discord-output` | Clean, character-capped Markdown formatting for Discord announcements, release notes, and changelogs. |

## Quick Install

### Option 1: 1-Command CLI (Recommended for Antigravity, Claude Code, Cursor, Windsurf, Codex)
```bash
# Interactive skill picker
npx skills add kalgsto/Shared_AI_Skills

# Or install a specific skill directly
npx skills add kalgsto/Shared_AI_Skills --skill ui-ux-craft
npx skills add kalgsto/Shared_AI_Skills --skill epistemic-discipline
npx skills add kalgsto/Shared_AI_Skills --skill airun-terminal-logger
```

### Option 2: PowerShell 7 or Bash (Zero Node.js Required)
```powershell
git clone --depth 1 https://github.com/kalgsto/Shared_AI_Skills.git "$env:TEMP\Shared_AI_Skills"
Get-ChildItem -LiteralPath "$env:TEMP\Shared_AI_Skills\skills" -Directory | Copy-Item -Destination "$env:USERPROFILE\.gemini\skills" -Recurse -Force
```

```bash
git clone --depth 1 https://github.com/kalgsto/Shared_AI_Skills.git /tmp/Shared_AI_Skills
mkdir -p ~/.gemini/skills && cp -r /tmp/Shared_AI_Skills/skills/* ~/.gemini/skills/
```

### Option 3: Gemini Web (Skills Manager UI)
Download the [latest release ZIP](https://github.com/kalgsto/Shared_AI_Skills/releases/latest) and upload any `skills/<skill-name>/` folder directly in Gemini's **Skills Manager**.

### Optional Companion Global Rules & 1-Tap Publishing
- Drop `skills/ui-ux-craft/templates/ui_ux_universal_defaults.md` or `skills/epistemic-discipline/templates/epistemic_discipline_rule.md` into `~/.gemini/config/rules/` to apply those defaults across every session.
- Drop `skills/github-repo-publishing/templates/publish-skill.yml` into `.github/workflows/publish-skill.yml` in your own skills repo to enable 1-tap `workflow_dispatch` publishing from any phone or laptop.

## Starfield Modding Skills

Starfield Creation Engine 2 and xEdit / SF1Edit modding skills (previously hosted here) now live in their own dedicated repository: [kalgsto/Starfield-AI-Skills](https://github.com/kalgsto/Starfield-AI-Skills).

## License

MIT License. See [LICENSE](LICENSE).
