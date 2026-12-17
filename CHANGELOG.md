# Changelog

All notable changes to this repository are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.15.3] - 2026-12-17

### Added
- `skills/agent-self-improvement`: Added the **3-Way Skill-Diagnostic Gate (Ablation Rubric)** in Step 4 and frontmatter description to distinguish unopened-skill trigger fixes (YAML description only) from opened-skill instruction/verifier fixes and 30+-day unused skill retirement.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.15.2] - 2026-12-17

### Changed
- `skills/ui-ux-craft`: Expanded the Desktop-Only (`>= 960px` floor) viewport exemption across `SKILL.md`, `templates/ui_ux_universal_defaults.md`, `references/critique-and-audit-checklist.md`, and `references/motion-and-desktop-ux.md` to cover declared data-dense engineering web workbenches alongside native desktop apps (verifying `>= 24x24px` SC 2.5.8 desktop targets and `0` overflow across `960x900` + `1280x900`/`1440x900` + `1920x1080` with a non-blocking `< 960px` browser fallback, while keeping public web apps and shared link viewers on full `390x844` + `44x44px` touch gates).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.15.1] - 2026-12-16

### Changed
- `notebooks-first-research`: Added an explicit no-silent-fallback guardrail requiring agents to flag missing, `not-found`, or erroring notebook tools upfront before falling back to live web search or marking any claim `UNVERIFIED`.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.15.0] - 2026-12-16

### Added
- `skills/ui-ux-craft`: Added the **3-Layer Dual-Audience Architecture** across `SKILL.md`, `references/motion-and-desktop-ux.md`, `references/critique-and-audit-checklist.md`, and `templates/ui_ux_universal_defaults.md` — combining (1) Novice First-5-Second Path (`Paradox of the Active User` + `Mental Model`, safe pre-loaded defaults/sample state, inline format examples), (2) System-Absorbed Complexity & Forgiving Input (`Tesler's Law` + `Postel's Law`, auto-trim, flexible paste normalization for paths/IDs/hex/URLs, non-blocking keystrokes), and (3) Power-User Accelerator & Batch-Action Lane (`Jakob's Law`, `Cmd/Ctrl+K` or `/` entry, shortcut tooltips, `Shift+Click` range selection + sticky bulk-action bar, optional compact density toggle, `Serial Position` start/end anchoring, and `Peak-End` verified completion summary with 1-click copy/open/undo).
- `skills/ui-ux-craft`: Added the explicit **Desktop-Only Native App Viewport Exemption** (`MIN_WINDOW_WIDTH >= 960px` / half-screen snap + `1280x900+`, skipping `390x844` mobile and `@media (pointer: coarse)` touch gates on desktop-only native binaries) and an explicit `## Invariants (Do Not Break)` contract.

### Changed
- `skills/ui-ux-craft/templates/ui_ux_universal_defaults.md` & `README.md`: Upgraded the portable `always_on` rule template from 6 gates to 7 gates (adding Gate 7 Multi-Page Pagination Ergonomics, 3-Layer Dual-Audience Architecture, and userscript host-page CSS/flex-row injection safety).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.14.1] - 2026-12-16

### Added
- `skills/agent-self-improvement`: Added the `quarantined` ledger state and Provenance-Key & Contradiction-Quarantine Gate in Step 3 so unverified or conflicting updates are isolated for ledger-grounded repair instead of silently overwriting verified rules.
- `skills/agent-self-improvement`: Added Quality-Gated Token Efficiency Pruning in Step 4 to prioritize cutting repeated examples and verbose checker outputs first while rejecting any token-saving edit that degrades accuracy.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.14.0] - 2026-12-16

### Added
- **`ui-ux-craft` Gate 7 (Multi-Page Pagination Ergonomics Gate):** Added mandatory pagination bar verification to `SKILL.md` and `references/critique-and-audit-checklist.md` (top and bottom bars, `Showing A-B of N` and `Page X of Y`, `First`/`Prev`/`Next`/`Last`, editable page-jump form with unique IDs, and `<640px` mobile pill hiding with zero `390x844` overflow).
- **`agent-self-improvement` Coding-Agent Spec-Deviation Harvest:** Added automatic harvesting of `## Spec Deviations & Friction Log` tables from coding-agent run logs into quote-verified skill, notebook, and rule diffs.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.13.1] - 2026-12-15

### Changed
- `skills/agent-self-improvement`: Extended Step 3 Cluster-Trace Repair to explicitly catch and purge user-retracted or out-of-scope fact leakage across all four context layers.
- `skills/agent-self-improvement`: Updated Step 5 weekly rubric telemetry to count missed failures (false negatives) separately from false alarms and passes kept to avoid high-agreement base-rate traps.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.13.0] - 2026-12-15

### Added
- `skills/epistemic-discipline`: Added four-layer context compaction defense across `SKILL.md` (Rules 13-14: Post-Compaction Cold-Start Gate & Resume Pointers, Phase-Gated Clean-Room Handoff Trigger, and `Compaction summaries create false continuity` gotcha), `templates/epistemic_discipline_rule.md` (Rules 12-13), and new portable companion `templates/compaction_hooks_and_handoff.md` (5-line `Resume Pointers` header, `[CLEAN-ROOM HANDOFF]` fenced card template, cross-platform Python `.hooks/compaction_guard.py`, and `hooks.json` / `settings.json` wiring).
- `skills/agent-self-improvement`: Added Post-Compaction Amnesia & False-Continuity Drift (`post_compaction_drift`) signal detection to Step 2.

### Changed
- `README.md`: Documented `compaction_hooks_and_handoff.md` and the four-layer context compaction defense (`v2.13.0`).
- Updated remaining historical repository slugs to `RealFearTheReaper/`.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.12.2] - 2026-12-15

### Changed
- `skills/agent-self-improvement`: Switched the confirm-first audit Priority Table in Step 6 to a compact 4-column layout (`# | Target | Sync | Summary`) with full metadata (`Full ID`, `Layer`, `Signal`, `Source Session`, and target paths) placed on a dedicated line above each diff to prevent horizontal scrolling in agent chat UIs.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.12.1] - 2026-12-14

### Added
- `epistemic-discipline`: Added Fresh-Read-Before-Write (Anti-Clobber Gate) across `SKILL.md` (frontmatter, `When to Use`, Rule 12, and `Gotchas`) and `templates/epistemic_discipline_rule.md` (Rule 11).
- `agent-self-improvement`: Added Fresh-Read Before Snapshot & Patch gate in `Applying Approved Skill Patches` and `Invariants` to prevent patching from stale cached reads.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.12.0] - 2026-12-14

### Changed
- `notebooks-first-research`: Added the Deferred-Tool Expansion Gate (expand and invoke deferred notebook tools before generic web search) and Pre-`UNVERIFIED` Gate (query matching curated notebooks before tagging any technical detail `UNVERIFIED`).
- `epistemic-discipline`: Updated Rules 2 and 5 with the Pre-`UNVERIFIED` Gate and Pre-Search Gate (including deferred notebook tool expansion), and added `Deferred-tool gravity` under `Gotchas` across `SKILL.md` and `templates/epistemic_discipline_rule.md`.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.11.1] - 2026-12-14

### Changed
- `ui-ux-craft`: Clarified Turn-1 trigger scope so userscripts, browser extensions, bookmarklets, and any script injecting or modifying visible DOM elements, badges, tooltips, or CSS always load `ui-ux-craft` before writing code.
- `ui-ux-craft`: Added host-page CSS and flex-row injection safety guardrails (isolated `<div>` flex-column blocks, `width: auto !important; flex-shrink: 0 !important` in shared action rows, clean sibling hiding, and excluding containers with `<button>`/`<svg>` controls from full-container replacement).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.11.0] - 2026-12-13

### Added
- `skills/ui-ux-craft`: Added Two-Layer Plain-English & Scope Preservation standard (Layer 1 plain-English entry `<= 22` words/sentence average with max 2-word noun stacks, Layer 2 full technical depth in tables/specs, and Scope Preservation banning false-exclusivity narrowing) across `SKILL.md` (Step 1 & Gate 6) and `templates/ui_ux_universal_defaults.md`.
- `skills/github-repo-publishing`: Enforced Two-Layer Plain-English README intros and `<= 160`-char, zero-backtick, Scope-Preserving GitHub About descriptions in `SKILL.md`.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.10.0] - 2026-12-13

### Added
- `skills/airun-terminal-logger`: Added write-first PowerShell 7 and Bash/Zsh write-first terminal command logger skill (`SKILL.md`, `references/cli-reference-and-bootstrap.md`) and portable `templates/airun_terminal_logger_rule.md` global rule, flushing `[AIRUN_INPUT]` / `[AIRUN_CMD]` to disk before parameter binding or execution and linking with standalone repository `RealFearTheReaper/airun`.

### Fixed
- `CHANGELOG.md` & `README.md`: Removed duplicate `v2.0.0` changelog blocks and updated `ui-ux-craft` gate count to 6.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.9.0] - 2026-12-13

### Added
- `skills/agent-self-improvement`: Added Fail-to-Pass Promotion Gate in Step 4 (requiring a verified fail-to-pass trace before promoting code, script, or harness fixes to permanent workflow memory or shared skills, while keeping voice/style preferences exempt) and a weekly Asset Retirement & Consolidation Pass in Step 5 to archive or merge unused 30+-day verified rules.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.8.0] - 2026-12-12

### Added
- `skills/ui-ux-craft`: Added **Gate 6 (Adversarial Attention-Span & Visual Momentum Audit)** and `references/attention-and-visual-momentum.md` grounded in NN/g eye-tracking, Dual-Coding Theory, Information Scent, and Goal-Gradient vs. Zeigarnik momentum (capping hero setup prose at `<= 60` words before visual proof, flagging visual dead zones `> 1,350px` / `1.5` screens, pairing `65ch` prose with Dual-Coding visuals/stat rails, enforcing interactive SVG charts, and replacing `<= 7`-option `<select>` menus with 1-tap filter pills + counts).
- `skills/ui-ux-craft/templates/ui_ux_universal_defaults.md`: Upgraded the `always_on` global rule template with Anti-Wall-of-Text Visual Momentum defaults, Gate 6 pre-ship enforcement, and Platform-Scoped Viewport Defaults (carving out desktop-only native apps from `390x844` mobile/touch checks in favor of `MIN_WINDOW_WIDTH`).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.7.0] - 2026-12-11

### Added
- `skills/agent-self-improvement`: Added Cluster-Trace Repair on Alarm in Step 3 so stale facts, retired paths, and rolled-back rules are traced and repaired across all linked memories, skills, local config snapshots, and reference digests in one diff with `non_target_checks` validation.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.6.0] - 2026-12-09

### Added
- `skills/agent-self-improvement`: Added two-stage trace pre-filtering (cheap metadata/anomaly screening before targeted transcript reads), hybrid event-derived projection hygiene (pairing append-only `evolution_ledger.json` with ground-truth state snapshots), and weekly code-blind longitudinal drift checks linked to dated ledger entries and snapshots.
## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [2.5.0] - 2026-12-08

### Added
- `skills/epistemic-discipline`: Added Engineering Pushback & Anti-Sycophancy rules (pre-flight pushback, anti-overfitting gate, direct disagreement without cushioning or fake balance, facts vs. judgment separation, and two-tier disagree-and-commit) in both `SKILL.md` and `templates/epistemic_discipline_rule.md`.
- `skills/agent-self-improvement`: Added Sycophancy & Over-Fitting Regressions as a third audit signal class, including contrarian false-positive checks under `non_target_checks`.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.4.0] - 2026-12-07

### Added
- `skills/agent-self-improvement`: Added `non_target_checks` collateral-regression guards during 3-run monitoring and `failure_lesson` rollback distillation in `evolution_ledger.json`.

### Fixed
- `CHANGELOG.md`: Removed duplicate `v2.3.0` entries.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.3.0] - 2026-12-06

### Changed
- Renamed `skills/self-evolution-auditor` to `skills/agent-self-improvement` (Agent Self-Improvement) and left a redirect `README.md` at the previous path to prevent 404 links.
- Upgraded `README.md` with 1-command `npx skills add`, PowerShell 7, Bash, and Gemini Web Quick Install instructions.
## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.2.0] - 2026-12-06

### Added
- `skills/github-repo-publishing`: Added Cold-Start Stranger portability rules and 1-tap GitHub Actions `workflow_dispatch` skill publisher template (`templates/publish-skill.yml`).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.1.0] - 2026-12-06

### Added
- `skills/epistemic-discipline`: Strict epistemic discipline skill (`SKILL.md` and portable `templates/epistemic_discipline_rule.md` global rule).
 
## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.0.0] - 2026-12-06

### Added
- `skills/ui-ux-craft`: Full UI/UX craft and interaction engineering suite (`SKILL.md`, 4 reference guides, and portable `templates/ui_ux_universal_defaults.md` global rule).

### Changed
- Focused `Shared_AI_Skills` exclusively on general-purpose AI, developer workflow, and UI/UX skills.

### Removed
- Migrated `skills/starfield-xedit-reference` to dedicated repository `RealFearTheReaper/Starfield-AI-Skills`.
## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v1.3.1] - 2026-12-04

### Changed
- `starfield-xedit-reference`: Added Starfield ground-truth rules forbidding `.esp` uploads to Bethesda Creations (frequent `.esp`-to-`.esm` auto-conversion failure; always publish as `.esm`) and clarifying that `blueprintships-shatteredspace.esm` is a community Creation rather than an official Bethesda master.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v1.3.0] - 2026-12-01

### Changed
- `starfield-xedit-reference`: Added Starfield `TES4` flag reassignment rules (`0x0100` Small Master vs `0x0200` Update/Overlay), `-quickedit:<Plugin.esm>` CLI flag, zero-`RFCT` `Starfield.esm` note, sort-safe `VMAD` `Properties` (`dfSorted`) handle-direct population pattern, and `PapyrusCompiler.exe` (`4.7.0.5`) `$env:TEMP` working-directory isolation.
- `github-repo-publishing`: Added chat URL post-processor safety guards, GitHub Pages repository rename `HTTP 404` caveat, `--homepage` metadata guidance, and `Verify-End-State` live URL terminal summary rule.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v1.2.0] - 2026-11-28

### Added
- `self-evolution-auditor` skill (v2.0 sleep-time reflection audit with `evolution_ledger.json` tracking, 4-layer deduplication, falsifiable 3-run predictions, weekly precision checks, and rollback-safe backups).
- `github-repo-publishing` skill (public-repo hygiene, Keep a Changelog + SemVer release checklist, GitHub About metadata, PowerShell 7 `git`/`gh` CLI guards, and `Invariants` anchor).
- `starfield-xedit-reference` multi-file skill (`xEdit 4.1.5s` / Creation Engine 2 master and subrecord rules, `JvInterpreter` Pascal crash guards, `BSArch v1.1 x64` reference, and bundled `4.0`-`4.1.5s` `references/` changelogs).

### Changed
- `local-file-drive-collector`: Added PowerShell 7.6 `AutomationNull` and `-NoProfile` guards, pure 7-bit ASCII `.ps1` rules, scanner-safe credential redaction wording, SHA-256 manifest support, raw `_Gemini_Drop` Move-Then-Write delivery, and `Invariants` section.

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v1.1.0] - 2026-11-27

### Added
- `notebooks-first-research` skill (checks curated Gemini Notebooks before falling back to generic web search).

## [2.15.4] - 2026-12-17
- **agent-self-improvement:** Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v1.0.0] - 2026-11-27

### Added
- `local-file-drive-collector` skill (PowerShell 7 local-to-Drive collector with secret redaction, Drive Mirror/Stream auto-detection, and manifest output).
- `universal-discord-output` skill (Discord-safe Markdown, embed-free links, character-limit tracking, and copy-ready formatting).
- Repository baseline: `README.md`, `CHANGELOG.md`, MIT `LICENSE`, and `.gitignore`.
