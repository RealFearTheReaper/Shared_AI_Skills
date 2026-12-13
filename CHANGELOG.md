# Changelog

All notable changes to this repository are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [v2.9.0] - 2026-12-13

### Added
- `skills/agent-self-improvement`: Added Fail-to-Pass Promotion Gate in Step 4 (requiring a verified fail-to-pass trace before promoting code, script, or harness fixes to permanent workflow memory or shared skills, while keeping voice/style preferences exempt) and a weekly Asset Retirement & Consolidation Pass in Step 5 to archive or merge unused 30+-day verified rules.

## [v2.8.0] - 2026-12-12

### Added
- `skills/ui-ux-craft`: Added **Gate 6 (Adversarial Attention-Span & Visual Momentum Audit)** and `references/attention-and-visual-momentum.md` grounded in NN/g eye-tracking, Dual-Coding Theory, Information Scent, and Goal-Gradient vs. Zeigarnik momentum (capping hero setup prose at `<= 60` words before visual proof, flagging visual dead zones `> 1,350px` / `1.5` screens, pairing `65ch` prose with Dual-Coding visuals/stat rails, enforcing interactive SVG charts, and replacing `<= 7`-option `<select>` menus with 1-tap filter pills + counts).
- `skills/ui-ux-craft/templates/ui_ux_universal_defaults.md`: Upgraded the `always_on` global rule template with Anti-Wall-of-Text Visual Momentum defaults, Gate 6 pre-ship enforcement, and Platform-Scoped Viewport Defaults (carving out desktop-only native apps from `390x844` mobile/touch checks in favor of `MIN_WINDOW_WIDTH`).

## [v2.7.0] - 2026-12-11

### Added
- `skills/agent-self-improvement`: Added Cluster-Trace Repair on Alarm in Step 3 so stale facts, retired paths, and rolled-back rules are traced and repaired across all linked memories, skills, local config snapshots, and reference digests in one diff with `non_target_checks` validation.

## [v2.6.0] - 2026-12-09

### Added
- `skills/agent-self-improvement`: Added two-stage trace pre-filtering (cheap metadata/anomaly screening before targeted transcript reads), hybrid event-derived projection hygiene (pairing append-only `evolution_ledger.json` with ground-truth state snapshots), and weekly code-blind longitudinal drift checks linked to dated ledger entries and snapshots.
## [2.5.0] - 2026-12-08

### Added
- `skills/epistemic-discipline`: Added Engineering Pushback & Anti-Sycophancy rules (pre-flight pushback, anti-overfitting gate, direct disagreement without cushioning or fake balance, facts vs. judgment separation, and two-tier disagree-and-commit) in both `SKILL.md` and `templates/epistemic_discipline_rule.md`.
- `skills/agent-self-improvement`: Added Sycophancy & Over-Fitting Regressions as a third audit signal class, including contrarian false-positive checks under `non_target_checks`.

## [v2.4.0] - 2026-12-07

### Added
- `skills/agent-self-improvement`: Added `non_target_checks` collateral-regression guards during 3-run monitoring and `failure_lesson` rollback distillation in `evolution_ledger.json`.

### Fixed
- `CHANGELOG.md`: Removed duplicate `v2.3.0` entries.

## [v2.3.0] - 2026-12-06

### Changed
- Renamed `skills/self-evolution-auditor` to `skills/agent-self-improvement` (Agent Self-Improvement) and left a redirect `README.md` at the previous path to prevent 404 links.
- Upgraded `README.md` with 1-command `npx skills add`, PowerShell 7, Bash, and Gemini Web Quick Install instructions.
## [v2.2.0] - 2026-12-06

### Added
- `skills/github-repo-publishing`: Added Cold-Start Stranger portability rules and 1-tap GitHub Actions `workflow_dispatch` skill publisher template (`templates/publish-skill.yml`).

## [v2.1.0] - 2026-12-06

### Added
- `skills/epistemic-discipline`: Strict epistemic discipline skill (`SKILL.md` and portable `templates/epistemic_discipline_rule.md` global rule).
 
## [v2.0.0] - 2026-12-06

### Added
- `skills/ui-ux-craft`: Full UI/UX craft and interaction engineering suite (`SKILL.md`, 4 reference guides, and portable `templates/ui_ux_universal_defaults.md` global rule).

### Changed
- Focused `Shared_AI_Skills` exclusively on general-purpose AI, developer workflow, and UI/UX skills.

### Removed
- Migrated `skills/starfield-xedit-reference` to dedicated repository `kalgsto/Starfield-AI-Skills`.
## [v1.3.1] - 2026-12-04

### Changed
- `starfield-xedit-reference`: Added Starfield ground-truth rules forbidding `.esp` uploads to Bethesda Creations (frequent `.esp`-to-`.esm` auto-conversion failure; always publish as `.esm`) and clarifying that `blueprintships-shatteredspace.esm` is a community Creation rather than an official Bethesda master.

## [v2.0.0] - 2026-12-06

### Added
- `skills/ui-ux-craft`: Full UI/UX craft and interaction engineering suite (`SKILL.md`, 4 reference guides, and portable `templates/ui_ux_universal_defaults.md` global rule).

### Changed
- Focused `Shared_AI_Skills` exclusively on general-purpose AI, developer workflow, and UI/UX skills.

### Removed
- Migrated `skills/starfield-xedit-reference` to dedicated repository `kalgsto/Starfield-AI-Skills`.
## [v1.3.0] - 2026-12-01

### Changed
- `starfield-xedit-reference`: Added Starfield `TES4` flag reassignment rules (`0x0100` Small Master vs `0x0200` Update/Overlay), `-quickedit:<Plugin.esm>` CLI flag, zero-`RFCT` `Starfield.esm` note, sort-safe `VMAD` `Properties` (`dfSorted`) handle-direct population pattern, and `PapyrusCompiler.exe` (`4.7.0.5`) `$env:TEMP` working-directory isolation.
- `github-repo-publishing`: Added chat URL post-processor safety guards, GitHub Pages repository rename `HTTP 404` caveat, `--homepage` metadata guidance, and `Verify-End-State` live URL terminal summary rule.

## [v2.0.0] - 2026-12-06

### Added
- `skills/ui-ux-craft`: Full UI/UX craft and interaction engineering suite (`SKILL.md`, 4 reference guides, and portable `templates/ui_ux_universal_defaults.md` global rule).

### Changed
- Focused `Shared_AI_Skills` exclusively on general-purpose AI, developer workflow, and UI/UX skills.

### Removed
- Migrated `skills/starfield-xedit-reference` to dedicated repository `kalgsto/Starfield-AI-Skills`.
## [v1.2.0] - 2026-11-28

### Added
- `self-evolution-auditor` skill (v2.0 sleep-time reflection audit with `evolution_ledger.json` tracking, 4-layer deduplication, falsifiable 3-run predictions, weekly precision checks, and rollback-safe backups).
- `github-repo-publishing` skill (public-repo hygiene, Keep a Changelog + SemVer release checklist, GitHub About metadata, PowerShell 7 `git`/`gh` CLI guards, and `Invariants` anchor).
- `starfield-xedit-reference` multi-file skill (`xEdit 4.1.5s` / Creation Engine 2 master and subrecord rules, `JvInterpreter` Pascal crash guards, `BSArch v1.1 x64` reference, and bundled `4.0`-`4.1.5s` `references/` changelogs).

### Changed
- `local-file-drive-collector`: Added PowerShell 7.6 `AutomationNull` and `-NoProfile` guards, pure 7-bit ASCII `.ps1` rules, scanner-safe credential redaction wording, SHA-256 manifest support, raw `_Gemini_Drop` Move-Then-Write delivery, and `Invariants` section.

## [v2.0.0] - 2026-12-06

### Added
- `skills/ui-ux-craft`: Full UI/UX craft and interaction engineering suite (`SKILL.md`, 4 reference guides, and portable `templates/ui_ux_universal_defaults.md` global rule).

### Changed
- Focused `Shared_AI_Skills` exclusively on general-purpose AI, developer workflow, and UI/UX skills.

### Removed
- Migrated `skills/starfield-xedit-reference` to dedicated repository `kalgsto/Starfield-AI-Skills`.
## [v1.1.0] - 2026-11-27

### Added
- `notebooks-first-research` skill (checks curated Gemini Notebooks before falling back to generic web search).

## [v2.0.0] - 2026-12-06

### Added
- `skills/ui-ux-craft`: Full UI/UX craft and interaction engineering suite (`SKILL.md`, 4 reference guides, and portable `templates/ui_ux_universal_defaults.md` global rule).

### Changed
- Focused `Shared_AI_Skills` exclusively on general-purpose AI, developer workflow, and UI/UX skills.

### Removed
- Migrated `skills/starfield-xedit-reference` to dedicated repository `kalgsto/Starfield-AI-Skills`.
## [v1.0.0] - 2026-11-27

### Added
- `local-file-drive-collector` skill (PowerShell 7 local-to-Drive collector with secret redaction, Drive Mirror/Stream auto-detection, and manifest output).
- `universal-discord-output` skill (Discord-safe Markdown, embed-free links, character-limit tracking, and copy-ready formatting).
- Repository baseline: `README.md`, `CHANGELOG.md`, MIT `LICENSE`, and `.gitignore`.
