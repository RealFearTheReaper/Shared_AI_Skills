---
name: agent-self-improvement
description: Audits recent agent conversations (default past 24 hours), silent tool or formatting retries, sycophancy and over-fitting regressions, active memories, user skills, and synced IDE/CLI agent configuration snapshots using quote-verified gap analysis, append-only evolution_ledger.json tracking, provenance-key and contradiction-quarantine gating, 3-way skill-ablation diagnostics with verification-scope priority, shadow dry-run static graduation, quality-gated token pruning, hybrid event-derived projection hygiene, cluster-trace repair on alarm, fail-to-pass promotion gating, falsifiable 3-run predictions, collateral-regression checks, rollback failure distillation, and weekly longitudinal rubric and asset retirement reviews. Use whenever running a self-evolution audit, checking for skill, memory, or cross-surface rule drift, reviewing recent mistakes, or applying approved patches with pre-patch backups.
---
# Agent Self-Improvement

Runs a lightweight, quote-verified sleep-time reflection audit (default `24-hour` window) across recent conversations, active workflow memories, user skills, and synced local IDE/CLI agent configurations (`<your-audit-folder>/Antigravity_Config_Audit/latest`, when present), keeping every edit surgical, confirm-first, and rollback-safe.

## When to Use

- Running a daily scheduled sleep-time reflection audit (`24-hour` default window).
- Running a manual or dry-run audit over recent conversations or synced local agent rule snapshots.
- Reviewing `evolution_ledger.json` monitoring items or running a weekly longitudinal rubric check.
- Applying user-approved skill or memory patches with pre-patch backups.

## Audit Workflow

1. **Read `evolution_ledger.json` First:**
   - Read `evolution_ledger.json` in `<your-backups-folder>/_Skill_Backups` (or initialize one if running for the first time).
   - Check any `applied` entries currently in `monitoring` status against sessions from the lookback window: increment `runs_observed`, check both the target symptom and any listed `non_target_checks` for collateral regressions, flag any repeat failure or collateral break for rollback, and mark `verified` once 3 relevant sessions pass cleanly.
   - Respect all `wontfix` / `quarantined` entries (requiring a non-empty `rejected_rationale` of `>= 12` trimmed chars), `failure_lesson` notes (`>= 12` trimmed chars) on `rolled_back` entries, and `banned_regression_tokens` so declined proposals and failed fix patterns are never re-suggested and retired paths, flags, or tool names are never re-introduced.

2. **Scope Recent Conversations & Silent Friction (Default Past 24 Hours):**
   - **Stage 1 (Cheap Statistical Pre-Filter):** List conversations from the lookback window and screen summaries/metadata first. Skip smooth Q&A or trivia threads with zero friction, and flag sessions showing workflow activity or anomaly indicators (repeated tool retries, recursive meta-summaries, stalled loops, or multi-turn friction).
   - **Stage 2 (Targeted Deep Read):** Read full transcripts only for Stage 1 flagged sessions using batched parallel parent-thread transcript reads (do not delegate top-level user transcript reads to subagents, because subagents are scoped out of sibling user conversations).
   - Extract five classes of verifiable signal:
     - **Explicit User Corrections:** Verbatim user corrections, pushbacks, retries, or newly stated workflow rules and invariants.
     - **Silent Trajectory Friction:** Repeated tool retries, token spikes, recursive meta-summaries, stalled retry loops, parser/schema errors, or chat link/formatting mangling caused by the assistant even when the user did not complain.
     - **Sycophancy & Over-Fitting Regressions:** Quote-verified instances of (a) uncritical rule proliferation (proposing or saving a new permanent rule or memory for a one-off incident without checking overlap or pruning), (b) hedged or delayed pushback (validating a flawed premise or executing a suboptimal plan until the user hit friction), or (c) contrarian false positives (nitpicking pure style/taste or re-litigating a reversible decision after the user committed; also track as a `non_target_checks` collateral-regression guard).
     - **Post-Compaction Amnesia & False-Continuity Drift (`post_compaction_drift`):** Inspect the 1-2 assistant turns immediately after any `# Resuming from a compaction` (or summary-injection) boundary for skipped `lookup_skills` / `memory_view` / direct file reloads, drifted handoff headers or schemas, or immediate user corrections caused by acting on a compressed summary instead of full governing rules; tag confirmed findings as `post_compaction_drift`.
     - **Coding-Agent Spec-Deviation Harvest:** Scan recent coding-agent run logs modified within the lookback window for non-empty `## Spec Deviations & Friction Log` tables. Promote rows tagged for a skill, reference notebook, or harness rule (plus any `Next Spec` pattern repeating across 2+ runs) directly into quote-verified candidate diffs.

3. **Deduplicate Across All Four Context Layers & Enforce Projection Hygiene:**
   - **Hybrid Event-Derived Projection Hygiene:** Pair the append-only `evolution_ledger.json` event log (`applied`, `quarantined`, `rolled_back`, `wontfix`, `superseded_by`) with ground-truth local config snapshots (`Antigravity_Config_Audit\latest`, when present). Treat summary inventories (such as harness inventory memories and scheduled reference notebook digests) as derived projections reconciled from those two canonical sources rather than hand-patched piecemeal. Because missing events are riskier than noisy logs, never rely on pure event replay alone: when a state snapshot disagrees with a summary, surface the diff for confirmation instead of silently overwriting, keep raw run logs as short-lived evidence for distilling events (they do not need to be spotless on write), and keep pure behavioral preferences directly updated in workflow memories when stated in chat.
   - **Provenance-Key & Contradiction-Quarantine Gate:** Before overwriting any verified rule or memory entry, require an explicit provenance key (exact run log, commit hash, or verbatim user quote). If a candidate update lacks verifiable provenance or contradicts an active verified rule without an explicit user override, record it as `quarantined` in `evolution_ledger.json` for ledger-grounded repair rather than silently overwriting the existing rule.
   - **Atomic Workflow Memories:** Inspect active workflow memories and keep each domain-scoped file concise (`<= 2,500` tokens) so updates never trigger monolithic overwrite loss (Context Collapse).
   - **User Skills:** Enforce one canonical home per rule - keep detailed domain checklists inside the matching skill and brief 1-line routing pointers in always-on memories or schedules.
   - **Synced Local Agent Snapshot:** Inspect `<your-audit-folder>/Antigravity_Config_Audit/latest` (`MANIFEST.json`, global rules/skills, and project `AGENTS.md` files, when present) for cross-surface contradictions against cloud memories and skills.
   - **Cluster-Trace Repair on Alarm & Memory-Control Check:** Whenever a stale fact, retired path, rolled-back rule, or user-retracted/out-of-scope fact triggers an alarm in any layer, trace all linked copies, fragments, and derived summaries across active memories, user skills, local config snapshots (when present), and reference notebook digests (if available) and repair or purge the full cluster together in one diff (validating minimal benign loss via `non_target_checks`) rather than patching only the flagged entry.
   - **Reference Notebooks:** Flag upstream external documentation changes for curated reference notebooks (if available) rather than pasting bulky third-party docs into skills.

4. **Check Invariants, Pruning & Falsifiable Predictions:**
   - Verify every candidate edit against the target skill's `Invariants (Do Not Break)` section and `banned_regression_tokens`.
   - **3-Way Skill-Diagnostic Gate (Ablation Rubric):** Whenever a task governed by a skill fails or shows friction, inspect the trajectory before proposing a diff: (a) if the task failed and the agent never opened the skill, patch only the YAML frontmatter description trigger terms rather than adding body prose; (b) if the task failed after opening the skill, fix the ambiguous body instruction (or graduate it into an automated verifier check, when available); (c) if tasks in that domain consistently pass for 30+ days without loading the skill, route the skill to the weekly Asset Retirement Pass.
   - **Fail-to-Pass Promotion Gate (Tooling & Code Fixes):** Before promoting any script, code, CLI, or harness fix into permanent workflow memory or a shared skill repository, require at least one verified fail-to-pass trace (from run logs or an automated verifier, when available) confirming the fix resolved the failure; pure voice, style, or behavioral preferences remain exempt.
   - **Quality-Gated Token Efficiency Pruning:** When trimming skills, rules, or memories to reduce token load, target repeated examples/demonstrations and verbose checker outputs first, and reject any token-cutting revision that degrades accuracy or fails `non_target_checks` or the Fail-to-Pass Promotion Gate.
   - Pair every proposed addition with deduplication of any superseded lines, a 1-sentence falsifiable 3-run prediction, 1 or 2 adjacent untouched workflows or sibling rules as a `non_target_checks` collateral-regression guard, and a public-repo sync flag (`Yes - sanitize paths` or `No - private`) when a shared skill is affected.

5. **Weekly Rubric Telemetry & Longitudinal Drift Check:**
   - Once per week (for example, on Sunday runs), compute proposal precision (`applied / (applied + wontfix)`) and rollback rate (`rolled_back / applied`) across recent `evolution_ledger.json` entries, and count missed failures (false negatives where user corrections or regressions escaped detection) separately from false alarms / passes kept to avoid high-agreement base-rate traps. If precision drops below `70%` or any missed failure escaped detection, include a confirm-first diff to tighten the audit rubric.
   - **Code-Blind Longitudinal Audit:** Grade the past 7 days of multi-day behavior directly against the user's written guidelines (without justifying outcomes by citing internal implementation details), comparing `evolution_ledger.json` timeline entries and local config snapshots (when present) to spot recurring multi-day drift and linking every finding to a specific dated ledger entry or snapshot.
   - **Prose-to-Static Shadow Dry-Run Graduation:** Flag `verified` prose guardrails that can graduate into deterministic static verifier checks or `banned_regression_tokens`. Enter new static tokens with `"mode": "dry_run"` first (logging `[DRY-RUN]` shadow verdicts while exiting `0`) and promote to `"mode": "enforce"` (pruning the redundant prose) once 3 sessions pass with zero false alarms.
   - **Asset Retirement & Consolidation Pass:** Review `verified` rules and workflow bullets that have zero triggers or citations over 30+ days (or overlap newer rules) and propose confirm-first archival or consolidation in `evolution_ledger.json` so prompt and memory size stay flat instead of growing monotonically.

6. **Present a Confirm-First Report:**
   - Never modify skills or memories automatically during an audit.
   - Output a compact 4-column priority table (`# | Target | Sync | Summary`) with short 1-line summaries and zero multi-sentence prose or long unbroken code paths inside cells so it renders with zero horizontal scrolling in agent chat UIs.
   - Put full item metadata (`Full ID`, `Layer`, `Signal`, `Source Session`, and full file/rule paths) on a single compact metadata line directly above each quote-verified before/after diff section below, citing both verbatim session evidence and exact target lines, then wait for explicit user approval.

## Applying Approved Skill Patches (Rollback-Safe)

1. **Fresh-Read Before Snapshot & Patch (Anti-Clobber Gate):** Re-read the live target skill (including all sibling resource files under `references/`, `scripts/`, `templates/`, or `assets/`), rule, or memory in the exact same turn immediately before snapshotting and patching - never patch from an earlier turn's cached read.
2. **Snapshot First:** Before updating any skill or memory, save a raw UTF-8 without BOM backup (`YYYY-MM-DD_<name>_SKILL.md` or `_MEMORY.md`) into `<your-backups-folder>/_Skill_Backups`.
3. **Apply Surgical Edits:** Modify only the affected lines (typically 2 to 8 lines) rather than rewriting the entire file from scratch.
4. **Preserve Multi-File Skills:** For multi-file skills containing bundled `references/`, `scripts/`, or `assets/` directories, fetch all bundled resources into a local directory first and update via `skill_dir` so bundled files are never wiped.
5. **Update `evolution_ledger.json`:** Append new events rather than silently erasing history, move the prior `evolution_ledger.json` to an archive folder such as `_Superseded` (when using mirrored cloud folders), and write the updated `evolution_ledger.json` recording `applied` (`monitoring`) with `non_target_checks`, a non-empty `rejected_rationale` (`>= 12` trimmed chars) on every `wontfix` or `quarantined` entry, and a 1-line `failure_lesson` (`>= 12` trimmed chars) on any `rolled_back` entry so declined proposals and failed fix patterns never vanish in chat history.

## Gotchas

- Never silently edit a skill or memory during a scheduled or dry-run audit; always wait for explicit user confirmation.
- Never re-propose an item marked `wontfix` or repeat a pattern recorded in a `failure_lesson` inside `evolution_ledger.json` unless explicitly asked to revisit it.
- Never include literal credential token prefixes inside `SKILL.md` prose where platform security scanners may flag them as leaked secrets.
- When running on a recurring schedule with zero genuine open drift or friction found, stay silent (or follow the user's configured quiet-on-clean rule) rather than sending noisy all-clear messages.

## Invariants (Do Not Break)

- **Confirm-First Approval Gate:** Never apply skill, rule, or memory mutations automatically during an audit; always show surgical before/after diffs and wait for approval.
- **Pre-Patch Backups, Fresh-Read & Multi-File Safety:** Always re-read the live target skill (and sibling resource files) or memory in the exact same turn immediately before snapshotting and patching, write a raw UTF-8 backup to `_Skill_Backups` before patching, and always update multi-file skills via `skill_dir` with all bundled `references/` preserved.
- **Ledger, Collateral-Check & `wontfix` Continuity:** Always read `evolution_ledger.json` first so `non_target_checks`, non-empty `rejected_rationale` (`>= 12` chars) on `wontfix`/`quarantined` items, `failure_lesson` anti-patterns (`>= 12` chars) on `rolled_back` items, and `banned_regression_tokens` persist across sessions.
