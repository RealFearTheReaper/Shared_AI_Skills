---
name: root-cause-debugging
license: MIT
description: Enforces evidence-first root-cause debugging, failure-cascade containment, and deterministic reproduction before mutating code, scripts, databases, or configs. Use whenever diagnosing runtime errors, test or verifier regressions, multi-attempt v1-to-vN failure cascades, intermittent or concurrency bugs, subprocess or CLI failures, schema or parser drift, or incident postmortems across software, agent workflows, and automation pipelines.
---
# Root-Cause Debugging

Diagnose software, automation, and agent workflow failures from primary evidence, halt multi-attempt `v1 -> vN` failure cascades early, and verify minimal root-cause fixes against realistic target state before mutating live artifacts.

## When to Use

- Diagnosing runtime exceptions, non-zero CLI exits, compiler/linter errors, or test and verifier regressions.
- Auditing or breaking out of a multi-attempt `v1 -> v2 -> vN` failure cascade where consecutive fixes shifted or multiplied errors.
- Investigating intermittent failures, file-lock/race conditions, encoding or line-ending corruption, or schema/contract drift.
- Writing a blameless technical postmortem and selecting the right prevention gate after an incident.

## Core Workflow

1. **Freeze Mutation and Isolate the First Causal Error (`2-Strike Cascade Stop`).**

   - Stop mutating live code, configs, or deployment targets when an unexpected failure occurs; downstream stack frames and later log lines are frequently secondary cascade symptoms of an earlier fault.
   - Extract the chronologically first causal error (`First@L<line>`), exit status, and cascade tail using `scripts/inspect_failure_cascade.py`:

     ```bash
     python3 scripts/inspect_failure_cascade.py --logs attempt_v1.log attempt_v2.log --json
     python3 scripts/inspect_failure_cascade.py --jsonl run_history.jsonl --logs attempt_v1.log attempt_v2.log --diff-attempts patch_v1.py patch_v2.py --max-events 20
     ```

   - **Two-Strike Halt:** After `2` consecutive failed mutations or retries on the same target (`v1 -> v2`), halt all live writes immediately. Diff the attempts (`--diff-attempts`) and build an isolated local or temporary-directory reproduction fixture matching real target state before authoring `v3`.

2. **Ground Every Claim in Primary Telemetry, Schemas, and Reference Manuals.**

   - Check curated troubleshooting, schema, or platform reference notebooks first if available; otherwise inspect official upstream documentation, live schemas (`PRAGMA table_info`, `--help`, AST parsers), and raw source files directly.
   - Separate observed facts (exact error text, line number, input SHA-256, exit code, process state) from hypotheses. Label any unconfirmed assumption `UNVERIFIED` alongside the exact probe required to confirm it.

3. **Test Mutually Exclusive Hypotheses (`Test and Treat`).**

   - List the top candidate root causes ranked by likelihood and blast radius, then run one minimal read-only diagnostic probe that rules one hypothesis family in while ruling competing families out.
   - Control for observer and state confounds: leftover partial writes from `v1`, cached processes, unclosed database handles, or verbose debug flags can mask or alter concurrency and environment bugs.

4. **Classify Multi-Attempt Cascades With the 6-Axis Taxonomy.**

   - Read `references/failure-cascade-taxonomy.md` whenever diagnosing a back-to-back failure streak (`v1 -> vN`), recurring workflow friction, or incident postmortem.
   - Map every attempt chronologically (`Attempt`, `Trigger`, `First Causal Error`, `Attempted Fix`, `Why It Failed or Shifted the Fault`, and `Pre-Flight Gate That Catches v1`). Explicitly flag `fix_induced_shift` whenever a hasty patch traded the original fault for a brand-new defect class.

5. **Prove Fail-to-Pass Reproduction and Non-Target Safety.**

   - Reproduce the failure deterministically in a temporary directory or test harness first (fail-to-pass proof), including realistic edge state (untracked workspace files, dirty indexes, empty collections, non-ASCII inputs, or read-only locks).
   - Apply the smallest root-cause fix and run both targeted verification and adjacent non-target checks (including `python3 scripts/inspect_failure_cascade.py --self-test` when auditing cascade tooling), citing the exact commands and outputs.

6. **Select a Proportionate Prevention Gate (`Code Over Prose`).**

   - Prefer a deterministic `0`-token unit test, static linter check, or pre-flight dry-run assertion whenever a failure class is mechanically detectable.
   - Add a workflow or skill instruction only when the root cause is a recurring cross-project judgment error that static code cannot check, and add zero permanent rules for one-off incidents so harness complexity stays flat.

## Bundled Resources

- `scripts/inspect_failure_cascade.py`: Zero-dependency Python 3 CLI for extracting first causal errors and uncapped first-traceback terminal exceptions from log suites (`--logs`), identifying per-slug back-to-back failure streaks in run ledgers (`--jsonl`), diffing `v1..vN` attempt scripts or paired logs (`--diff-attempts`), and running built-in verification (`--self-test`).
- `references/failure-cascade-taxonomy.md`: Six-axis failure-cascade rubric (`C1`..`C6`), chronological `v1 -> vN` postmortem table template, cross-language diagnostic probes, and prevention-tier decision matrix.

## Gotchas

- **Patching the last error line instead of the first causal fault:** Cleanup blocks (`finally`), broken pipes, and Cascading `ImportError` / `DatabaseError` messages appear at the bottom of logs while the real fault occurred dozens of lines earlier. Always anchor on `first_error_line`.
- **Testing against synthetic clean fixtures instead of real workspace state:** Dry-runs that omit historical files, untracked local excludes, or real ledger schemas pass in isolation and fail immediately on live repositories. Mirror real target state into a temp folder before running destructive or release scripts.
- **Silent non-zero exits and swallowed exceptions:** Subprocesses or catch blocks that exit non-zero without printing `[FAIL]` or exception context to `stderr` cause outer wrappers and agents to guess blindly. Always surface explicit `stderr` diagnostics and line numbers.
- **Expanding prompt prose for mechanically checkable bugs:** Prose warnings decay under long-context load while `0`-token AST, schema, and dry-run checks fire deterministically on every run.

## Invariants (Do Not Break)

- **First Causal Error Before Mutation:** Always isolate the chronologically first causal error and exact failing line from primary logs or traces before proposing a fix, never patching downstream cascade symptoms.
- **Two-Strike Cascade Halt & Isolated Repro:** After two consecutive failed attempts (`v1 -> v2`) on the same target, stop live mutations and verify the fix inside an isolated temp or dry-run fixture matching real target state before `v3`.
- **Fail-to-Pass & Non-Regression Proof:** Every root-cause fix must demonstrate fail-to-pass reproduction on the triggering counterexample plus cited post-fix verification confirming zero regressions on adjacent invariants.
- **Code-Over-Prose Prevention Gate:** Prefer deterministic zero-token tests, linters, or dry-run assertions over expanding always-on prose rules, and reject new permanent rules for non-recurring one-off faults.
