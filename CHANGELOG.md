# Changelog

All notable changes to this repository are documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [v2.19.4] - 2026-12-31

- **agent-self-improvement**: Added `< 4 KB` `evolution_spec.v1` (`Apply-EvolutionSpec` / `-StageOnly`) manifest guidance, `30-80 KB` subagent offloading, and closing `[CLEAN-ROOM HANDOFF]` audit blocks (`v2.19.4`, `-111` B).

## [v2.19.3] - 2026-12-31

- **epistemic-discipline**: Added non-tautological contract and primary-code verification bullet to Rule 15 (and Rule 14 in `templates/epistemic_discipline_rule.md`) requiring regression tests to exercise real parser, schema, or database contracts rather than patch-shaped mocks and requiring runtime-behavior fixes induced by external rulebooks to verify the underlying primary source before mutating logic.

## [v2.19.2] - 2026-12-29

- **agent-self-improvement**: Added Gate-Before-Ledger / auto-restore rollback guard in Applying Approved Skill Patches Step 4 so failed pre-release invariant gates never leave premature `status: "applied"` rows in `evolution_ledger.json`.

## [v2.19.1] - 2026-12-29

### Added
- `skills/powershell-7-scripting`: Added C0/`0x7F` control-byte rejection in `PS7-001` and unconditional embedded-Python static verification (`PS7-012`) in `scripts/lint_ps7.py` across `$py* = @'...'@` here-strings, `python -c @'...'@` blocks, and `$py*B64` Base64 materializers (catching `SyntaxError`s, invalid backslash escape `SyntaxWarning`s, expandable `@"..."@` Python blocks, and decoded control bytes), backed by `13/13` stdlib unit tests in `tests/test_lint_ps7.py`.

### Fixed
- `skills/root-cause-debugging`: Hardened `scripts/inspect_failure_cascade.py` (`6/6` stdlib unit tests) with repeated leading-timestamp and ephemeral-PID normalization, uncapped first-traceback terminal-exception anchoring across deep stack frames, script-vs-log `--diff-attempts` separation (pairing `--logs` when supplied rather than scanning script source as log text), and `ts_utc` plus per-`slug` consecutive failure-streak isolation on `AIRUN_HISTORY.jsonl`.

## [v2.19.0] - 2026-12-28

### Added
- `skills/root-cause-debugging`: Added 3-file evidence-first root-cause debugging and failure-cascade containment skill (`SKILL.md`, `references/failure-cascade-taxonomy.md`, and zero-dependency `scripts/inspect_failure_cascade.py` with `3/3` stdlib unit tests) enforcing first-causal-error triage before mutation, 2-strike cascade halt with isolated temp reproduction, fail-to-pass verification, and code-over-prose prevention gates.

## [v2.18.8] - 2026-12-28

### Changed
- `skills/ui-ux-craft`: Retired standing `@media print` / grayscale printability from the universal UI defaults (`6 -> 5` standing defaults across `SKILL.md`, `templates/ui_ux_universal_defaults.md`, `references/critique-and-audit-checklist.md`, and `references/attention-and-visual-momentum.md`), making print stylesheets strictly opt-in via prompt or repo `AGENTS.md`/`DESIGN.md` while preserving WCAG 2.2 SC 1.4.1 on-screen non-color status cues.

## [v2.18.7] - 2026-12-28

- **powershell-7-scripting**: Added post-`gh repo rename` `--json name` verification guard in `PS7-010` and steady-hold HTTP/CDN polling rules (`$ProgressPreference = 'SilentlyContinue'` plus held status line across `Start-Sleep`) in `PS7-011`.
- **ui-ux-craft**: Added the Zero Spec-Clutter rule in Step 1 and Gate 6 to block internal prompt headings, spec item numbers, private script versions, raw DB enums, and UI-gate CSS attributes from leaking into reader-facing copy.
- **notebooks-first-research**: Added Workflow Step 5 requiring newly built technical notebooks to pair local schemas/configs/postmortems with authoritative upstream manuals.

## [v2.18.6] - 2026-12-27

### Changed
- `skills/ui-ux-craft`: Replaced the 2-bucket viewport rule across `SKILL.md`, `templates/ui_ux_universal_defaults.md` (`trigger: glob`, `+0` always-on tokens), and `references/critique-and-audit-checklist.md` with a 3-tier viewport contract (`390x844` responsive shell with `documentElement.scrollWidth <= window.innerWidth`, protected `[data-fidelity-island]` horizontal-scroll wrappers keeping `>= 12px` text and `0` dropped columns on `>= 4`-column tables, diagrams, and `<pre>` blocks, and `>= 960px` Desktop-Only workbenches).

## [v2.18.5] - 2026-12-27

### Changed
- `skills/agent-self-improvement`: Require at least one out-of-domain compartment check inside `non_target_checks` on global rules or horizontal skills (`arXiv:2612.41450`), and add an out-of-`t=0` repair-placement gate (`arXiv:2612.41406`) routing rare CLI or tool repair recipes to deterministic static checks or on-demand `references/` files before expanding `t=0` workflow memories or top-level skill prose.

## [v2.18.4] - 2026-12-26

### Changed
- `skills/ui-ux-craft`: Switched `templates/ui_ux_universal_defaults.md` from `trigger: always_on` to `trigger: glob` (matching UI/web/design globs and generalizing `FormIDs` to `IDs`) to preserve always-on prompt token budgets, and aligned `SKILL.md` and `README.md` template descriptions.

## [v2.18.3] - 2026-12-25

### Added
- `skills/powershell-7-scripting`: Added context-aware `PS7-005c` rule in `scripts/lint_ps7.py` catching `[Parameter(Mandatory)][AllowEmptyCollection()]` string collections (`[string[]]`, `List[string]`, `HashSet[string]`, and generic `IEnumerable[string]`) missing `[AllowEmptyString()]` (`ERROR` when splatted or forwarded to a native CLI / `ArgumentList`, `WARN` on non-CLI collections, with `# lint_ps7: require-nonempty-string` opt-out), plus a 10-test stdlib suite in `tests/test_lint_ps7.py`.

### Changed
- `skills/powershell-7-scripting`: Updated `PS7-005b` hints on string collections to recommend `[AllowEmptyString()]` alongside `[AllowEmptyCollection()]`, documented `PS7-005c` in `SKILL.md` and `templates/powershell_git_and_error_guard.md`, and closed file handles via `with open(...)` in `lint_file`.

## [v2.18.2] - 2026-12-25

### Changed
- `skills/epistemic-discipline`: Expired volatile runtime state across turns in Core Rule 1, `Gotchas`, and `templates/epistemic_discipline_rule.md` (`-8 B`, zero net always-on token growth) so earlier-turn app, window, process, server, or UI status is re-verified live or phrased conditionally rather than asserted as current fact.

## [v2.18.1] - 2026-12-24

### Fixed
- `skills/agent-self-improvement`: Shortened YAML frontmatter `description` below Gemini Skills Manager's `1,024`-character ceiling (`1,058 -> 948` chars) and rephrased compound package-scanner false-positive triggers while preserving all `v2.18` DCB (`arXiv:2612.36782`), PAWL (`arXiv:2612.38463`), and safeguard invariants.
- `skills/local-file-drive-collector`: Rephrased sensitive-field redaction and raw `_Gemini_Drop` staging prose to eliminate Gemini Skills Manager `ZIP_NOT_CLEAN` false-positive triggers, switched Mirror-mode discovery to `$HOME` + `[System.IO.DriveInfo]::GetDrives()`, and added the `PS7-005` `[AllowEmptyCollection()]` parameter guard.

## [v2.18.0] - 2026-12-24

### Added
- `skills/*`: Added installer-readable SPDX `license: MIT` YAML frontmatter across all 9 skills (`arXiv:2612.36540`).

### Changed
- `skills/agent-self-improvement`: Bumped to `v2.18`; added DCB counterfactual no-lesson control rewrite gate (`arXiv:2612.36782`) to Step 4 and PAWL paired-withholding anytime-valid PrPl-EB retirement gate (`arXiv:2612.38463`) to Step 5.
- `skills/github-repo-publishing`: Added installer-readable `license:` frontmatter and copyleft/NC screening checklist bullet under Publishing Checklist item 3 (`arXiv:2612.36540`).

## [v2.17.0] - 2026-12-23

### Changed
- `skills/agent-self-improvement`: Added retrieval-grounded memory verification against live repo/snapshot/ledger state (`arXiv:2608.00017`), VISE empirical pass-vs-fail run-log alignment for workflow edits (`arXiv:2611.32480`), and informed-callback confirm-first proposal framing requiring explicit blast radius, touched files, and rollback backup path (`arXiv:2611.29807`).

## [2.16.2] - 2026-12-22

### Changed
- **powershell-7-scripting**: Added PS 7.4+ Read-Host -MaskInput plain-string guard, mandatory npx --yes non-interactive flag, Python -s -B (vs -I -B) sibling-import rule, and Windows pre-flight stdio MCP process lock check before uv tool upgrades.

## [v2.16.1] - 2026-12-21

### Changed
- `skills/notebooks-first-research`: Upgraded to a 4-tier notebook resolution ladder supporting native Notebook tools/MCP (Tier 1), zero-popup local desktop `NotebookBridge` SQLite FTS5 raw-source search and host File-IPC live RAG synthesis (Tier 2), synced `_Notebook_Mirrors` cloud digests (Tier 3), and explicit failure disclosure before web fallback (Tier 4).

## [2.16.0] - 2026-12-21

### Added
- `skills/powershell-7-scripting`: Added the portable PowerShell 7 (`pwsh` 7.6+) defensive scripting skill (`SKILL.md`, zero-dependency `scripts/lint_ps7.py` static analyzer, and `templates/powershell_git_and_error_guard.md` glob rule), including the `PS7-007` hashtable-literal unary-comma ban (`@{ Key = ,$list }` -> `[string[]]$list.ToArray()`).

### Changed
- `skills/ui-ux-craft`: Clarified Gate 3 (Real Pointer Interaction Gate) in `SKILL.md` and `references/critique-and-audit-checklist.md` so Playwright tests verifying `aria-disabled="true"` inertness or disabled tooltips use real `mouse.click` at bounding-box center while keeping `force=True` banned.

## [v2.15.10] - 2026-12-19

### Changed
- `github-repo-publishing`: Enforced 1-byte ASCII `-` hyphens (zero Unicode em/en-dashes) in Keep-a-Changelog `CHANGELOG` bullets and `gh release create --notes` payloads to prevent console codepage mojibake and keep release notes crisp.

## [v2.15.9] - 2026-12-19

### Changed
- `epistemic-discipline`: Added source-lineage deduplication to Rule 5, the `Secondary summaries drift and echo` gotcha, and the companion always-on `epistemic_discipline_rule.md` template so echoed secondary reports, forks, cached projections, or agent passes sharing one upstream source are counted as a single evidentiary lineage rather than independent confirmation.

## [v2.15.8] - 2026-12-19

### Added
- `epistemic-discipline`: Documented fail-closed `stderr` diagnostic requirement for non-zero subprocess hook exits (`arXiv:2612.16477v2`) in `SKILL.md` (`Gotchas`).
- `agent-self-improvement`: Required non-empty `rejected_rationale` (`>= 12` trimmed chars) on `wontfix` and `quarantined` ledger entries alongside `failure_lesson` (`>= 12` chars) on `rolled_back` entries so declined proposals never vanish in chat history.

### Changed
- `epistemic-discipline`: Hardened `.hooks/compaction_guard.py` in `templates/compaction_hooks_and_handoff.md` to emit explicit `[FAIL]` diagnostics to `sys.stderr` on unknown modes (exit `2`) and uncaught exceptions (exit `1`).
- `agent-self-improvement`: Replaced legacy private drop-folder references in `SKILL.md` with portable Cold-Start Stranger placeholders.

## [v2.15.7] - 2026-12-18

### Changed
- `notebooks-first-research` & `epistemic-discipline`: Clarified built-in Notebook capability vs. deferred tool-loader unlocking so skill-gated runtimes check built-in Notebook capabilities before firing `not-found` fallbacks.

## [v2.15.6] - 2026-12-18

### Added
- `epistemic-discipline`: Added Rule 15 (**Warning Applicability, Test Citation & Prompt-Blind Diff Gate**, grounded in `arXiv:2612.25697` and `arXiv:2612.26660`) to `SKILL.md` and `templates/epistemic_discipline_rule.md`.
- `agent-self-improvement`: Added **Prose-to-Static Shadow Dry-Run Graduation** (`"mode": "dry_run"` soak before `"enforce"`).

### Changed
- `agent-self-improvement`: Upgraded the 3-Way Skill-Diagnostic Gate with **Verification-Scope Priority** (`arXiv:2612.26833`) so post-load failures tighten deterministic end-state verification before rewriting workflow prose.

## [v2.15.5] - 2026-12-18

### Changed
- `skills/airun-terminal-logger`: Added Two-Tier Split-Surface Verification & Deploy Offload (Step 4 + `templates/airun_terminal_logger_rule.md` + `Invariants`), fixed Windows `$env:TEMP\airun` path escaping and scanner-safe credential category wording in `references/cli-reference-and-bootstrap.md`, deduplicated repeated `2.15.4` entries, and scrubbed a legacy private drop-folder name in `CHANGELOG.md`.

## [v2.15.4] - 2026-12-17

### Changed
- `skills/agent-self-improvement`: Replaced Stage 2 subagent transcript delegation with batched parallel parent-thread reads because subagents are scoped out of sibling user conversations.

## [v2.15.3] - 2026-12-17

### Added
- `skills/agent-self-improvement`: Added the **3-Way Skill-Diagnostic Gate (Ablation Rubric)** in Step 4 and frontmatter description to distinguish unopened-skill trigger fixes (YAML description only) from opened-skill instruction/verifier fixes and 30+-day unused skill retirement.

## [v2.15.2] - 2026-12-17

### Changed
- `skills/ui-ux-craft`: Expanded the Desktop-Only (`>= 960px` floor) viewport exemption across `SKILL.md`, `templates/ui_ux_universal_defaults.md`, `references/critique-and-audit-checklist.md`, and `references/motion-and-desktop-ux.md` to cover declared data-dense engineering web workbenches alongside native desktop apps (verifying `>= 24x24px` SC 2.5.8 desktop targets and `0` overflow across `960x900` + `1280x900`/`1440x900` + `1920x1080` with a non-blocking `< 960px` browser fallback, while keeping public web apps and shared link viewers on full `390x844` + `44x44px` touch gates).

## [v2.15.1] - 2026-12-16

### Changed
- `notebooks-first-research`: Added an explicit no-silent-fallback guardrail requiring agents to flag missing, `not-found`, or erroring notebook tools upfront before falling back to live web search or marking any claim `UNVERIFIED`.

## [v2.15.0] - 2026-12-16

### Added
- `skills/ui-ux-craft`: Added the **3-Layer Dual-Audience Architecture** across `SKILL.md`, `references/motion-and-desktop-ux.md`, `references/critique-and-audit-checklist.md`, and `templates/ui_ux_universal_defaults.md` — combining (1) Novice First-5-Second Path (`Paradox of the Active User` + `Mental Model`, safe pre-loaded defaults/sample state, inline format examples), (2) System-Absorbed Complexity & Forgiving Input (`Tesler's Law` + `Postel's Law`, auto-trim, flexible paste normalization for paths/IDs/hex/URLs, non-blocking keystrokes), and (3) Power-User Accelerator & Batch-Action Lane (`Jakob's Law`, `Cmd/Ctrl+K` or `/` entry, shortcut tooltips, `Shift+Click` range selection + sticky bulk-action bar, optional compact density toggle, `Serial Position` start/end anchoring, and `Peak-End` verified completion summary with 1-click copy/open/undo).
- `skills/ui-ux-craft`: Added the explicit **Desktop-Only Native App Viewport Exemption** (`MIN_WINDOW_WIDTH >= 960px` / half-screen snap + `1280x900+`, skipping `390x844` mobile and `@media (pointer: coarse)` touch gates on desktop-only native binaries) and an explicit `## Invariants (Do Not Break)` contract.

### Changed
- `skills/ui-ux-craft/templates/ui_ux_universal_defaults.md` & `README.md`: Upgraded the portable `always_on` rule template from 6 gates to 7 gates (adding Gate 7 Multi-Page Pagination Ergonomics, 3-Layer Dual-Audience Architecture, and userscript host-page CSS/flex-row injection safety).

## [v2.14.1] - 2026-12-16

### Added
- `skills/agent-self-improvement`: Added the `quarantined` ledger state and Provenance-Key & Contradiction-Quarantine Gate in Step 3 so unverified or conflicting updates are isolated for ledger-grounded repair instead of silently overwriting verified rules.
- `skills/agent-self-improvement`: Added Quality-Gated Token Efficiency Pruning in Step 4 to prioritize cutting repeated examples and verbose checker outputs first while rejecting any token-saving edit that degrades accuracy.

## [v2.14.0] - 2026-12-16

### Added
- **`ui-ux-craft` Gate 7 (Multi-Page Pagination Ergonomics Gate):** Added mandatory pagination bar verification to `SKILL.md` and `references/critique-and-audit-checklist.md` (top and bottom bars, `Showing A-B of N` and `Page X of Y`, `First`/`Prev`/`Next`/`Last`, editable page-jump form with unique IDs, and `<640px` mobile pill hiding with zero `390x844` overflow).
- **`agent-self-improvement` Coding-Agent Spec-Deviation Harvest:** Added automatic harvesting of `## Spec Deviations & Friction Log` tables from coding-agent run logs into quote-verified skill, notebook, and rule diffs.

## [v2.13.1] - 2026-12-15

### Changed
- `skills/agent-self-improvement`: Extended Step 3 Cluster-Trace Repair to explicitly catch and purge user-retracted or out-of-scope fact leakage across all four context layers.
- `skills/agent-self-improvement`: Updated Step 5 weekly rubric telemetry to count missed failures (false negatives) separately from false alarms and passes kept to avoid high-agreement base-rate traps.

## [v2.13.0] - 2026-12-15

### Added
- `skills/epistemic-discipline`: Added four-layer context compaction defense across `SKILL.md` (Rules 13-14: Post-Compaction Cold-Start Gate & Resume Pointers, Phase-Gated Clean-Room Handoff Trigger, and `Compaction summaries create false continuity` gotcha), `templates/epistemic_discipline_rule.md` (Rules 12-13), and new portable companion `templates/compaction_hooks_and_handoff.md` (5-line `Resume Pointers` header, `[CLEAN-ROOM HANDOFF]` fenced card template, cross-platform Python `.hooks/compaction_guard.py`, and `hooks.json` / `settings.json` wiring).
- `skills/agent-self-improvement`: Added Post-Compaction Amnesia & False-Continuity Drift (`post_compaction_drift`) signal detection to Step 2.

### Changed
- `README.md`: Documented `compaction_hooks_and_handoff.md` and the four-layer context compaction defense (`v2.13.0`).
- Updated remaining historical repository slugs to `RealFearTheReaper/`.

## [v2.12.2] - 2026-12-15

### Changed
- `skills/agent-self-improvement`: Switched the confirm-first audit Priority Table in Step 6 to a compact 4-column layout (`# | Target | Sync | Summary`) with full metadata (`Full ID`, `Layer`, `Signal`, `Source Session`, and target paths) placed on a dedicated line above each diff to prevent horizontal scrolling in agent chat UIs.

## [v2.12.1] - 2026-12-14

### Added
- `epistemic-discipline`: Added Fresh-Read-Before-Write (Anti-Clobber Gate) across `SKILL.md` (frontmatter, `When to Use`, Rule 12, and `Gotchas`) and `templates/epistemic_discipline_rule.md` (Rule 11).
- `agent-self-improvement`: Added Fresh-Read Before Snapshot & Patch gate in `Applying Approved Skill Patches` and `Invariants` to prevent patching from stale cached reads.

## [v2.12.0] - 2026-12-14

### Changed
- `notebooks-first-research`: Added the Deferred-Tool Expansion Gate (expand and invoke deferred notebook tools before generic web search) and Pre-`UNVERIFIED` Gate (query matching curated notebooks before tagging any technical detail `UNVERIFIED`).
- `epistemic-discipline`: Updated Rules 2 and 5 with the Pre-`UNVERIFIED` Gate and Pre-Search Gate (including deferred notebook tool expansion), and added `Deferred-tool gravity` under `Gotchas` across `SKILL.md` and `templates/epistemic_discipline_rule.md`.

## [v2.11.1] - 2026-12-14

### Changed
- `ui-ux-craft`: Clarified Turn-1 trigger scope so userscripts, browser extensions, bookmarklets, and any script injecting or modifying visible DOM elements, badges, tooltips, or CSS always load `ui-ux-craft` before writing code.
- `ui-ux-craft`: Added host-page CSS and flex-row injection safety guardrails (isolated `<div>` flex-column blocks, `width: auto !important; flex-shrink: 0 !important` in shared action rows, clean sibling hiding, and excluding containers with `<button>`/`<svg>` controls from full-container replacement).

## [v2.11.0] - 2026-12-13

### Added
- `skills/ui-ux-craft`: Added Two-Layer Plain-English & Scope Preservation standard (Layer 1 plain-English entry `<= 22` words/sentence average with max 2-word noun stacks, Layer 2 full technical depth in tables/specs, and Scope Preservation banning false-exclusivity narrowing) across `SKILL.md` (Step 1 & Gate 6) and `templates/ui_ux_universal_defaults.md`.
- `skills/github-repo-publishing`: Enforced Two-Layer Plain-English README intros and `<= 160`-char, zero-backtick, Scope-Preserving GitHub About descriptions in `SKILL.md`.

## [v2.10.0] - 2026-12-13

### Added
- `skills/airun-terminal-logger`: Added write-first PowerShell 7 and Bash/Zsh write-first terminal command logger skill (`SKILL.md`, `references/cli-reference-and-bootstrap.md`) and portable `templates/airun_terminal_logger_rule.md` global rule, flushing `[AIRUN_INPUT]` / `[AIRUN_CMD]` to disk before parameter binding or execution and linking with standalone repository `RealFearTheReaper/airun`.

### Fixed
- `CHANGELOG.md` & `README.md`: Removed duplicate `v2.0.0` changelog blocks and updated `ui-ux-craft` gate count to 6.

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
- Migrated `skills/starfield-xedit-reference` to dedicated repository `RealFearTheReaper/Starfield-AI-Skills`.
## [v1.3.1] - 2026-12-04

### Changed
- `starfield-xedit-reference`: Added Starfield ground-truth rules forbidding `.esp` uploads to Bethesda Creations (frequent `.esp`-to-`.esm` auto-conversion failure; always publish as `.esm`) and clarifying that `blueprintships-shatteredspace.esm` is a community Creation rather than an official Bethesda master.

## [v1.3.0] - 2026-12-01

### Changed
- `starfield-xedit-reference`: Added Starfield `TES4` flag reassignment rules (`0x0100` Small Master vs `0x0200` Update/Overlay), `-quickedit:<Plugin.esm>` CLI flag, zero-`RFCT` `Starfield.esm` note, sort-safe `VMAD` `Properties` (`dfSorted`) handle-direct population pattern, and `PapyrusCompiler.exe` (`4.7.0.5`) `$env:TEMP` working-directory isolation.
- `github-repo-publishing`: Added chat URL post-processor safety guards, GitHub Pages repository rename `HTTP 404` caveat, `--homepage` metadata guidance, and `Verify-End-State` live URL terminal summary rule.

## [v1.2.0] - 2026-11-28

### Added
- `self-evolution-auditor` skill (v2.0 sleep-time reflection audit with `evolution_ledger.json` tracking, 4-layer deduplication, falsifiable 3-run predictions, weekly precision checks, and rollback-safe backups).
- `github-repo-publishing` skill (public-repo hygiene, Keep a Changelog + SemVer release checklist, GitHub About metadata, PowerShell 7 `git`/`gh` CLI guards, and `Invariants` anchor).
- `starfield-xedit-reference` multi-file skill (`xEdit 4.1.5s` / Creation Engine 2 master and subrecord rules, `JvInterpreter` Pascal crash guards, `BSArch v1.1 x64` reference, and bundled `4.0`-`4.1.5s` `references/` changelogs).

### Changed
- `local-file-drive-collector`: Added PowerShell 7.6 `AutomationNull` and `-NoProfile` guards, pure 7-bit ASCII `.ps1` rules, scanner-safe credential redaction wording, SHA-256 manifest support, raw cloud-drop Move-Then-Write delivery, and `Invariants` section.

## [v1.1.0] - 2026-11-27

### Added
- `notebooks-first-research` skill (checks curated Gemini Notebooks before falling back to generic web search).

## [v1.0.0] - 2026-11-27

### Added
- `local-file-drive-collector` skill (PowerShell 7 local-to-Drive collector with secret redaction, Drive Mirror/Stream auto-detection, and manifest output).
- `universal-discord-output` skill (Discord-safe Markdown, embed-free links, character-limit tracking, and copy-ready formatting).
- Repository baseline: `README.md`, `CHANGELOG.md`, MIT `LICENSE`, and `.gitignore`.
