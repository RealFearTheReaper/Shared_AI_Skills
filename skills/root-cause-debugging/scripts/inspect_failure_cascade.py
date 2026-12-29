#!/usr/bin/env python3
"""Deterministic failure-cascade, first-causal-error, and v1..vN attempt-diff inspector.

Extracts chronologically first causal errors (and uncapped first-traceback terminal exceptions)
from log files (--logs), detects per-slug back-to-back failure streaks in JSONL run histories
(--jsonl), and computes pairwise line-delta and fault-shift summaries across sequential attempt
artifacts (--diff-attempts, optionally paired with --logs).
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from typing import Any

RE_ERROR_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("explicit_fail_tag", re.compile(r"\[(?:FAIL|ERROR|FATAL|LINT-FAIL|AIRUN_EXCEPTION)\]")),
    ("python_traceback", re.compile(r"^Traceback \(most recent call last\):")),
    (
        "python_exception",
        re.compile(
            r"^(?:[A-Za-z_][A-Za-z0-9_.]*)?(?:Error|Exception|Fault|SyntaxError|AssertionError|KeyError|ValueError|TypeError|RuntimeError|OSError|PermissionError|FileNotFoundError|DatabaseError):"
        ),
    ),
    (
        "powershell_error",
        re.compile(
            r"(?:ParserError|ParameterBindingException|RuntimeException|CommandNotFoundException|DriveNotFoundException|NativeCommandExitException|At line:\d+ char:\d+)"
        ),
    ),
    (
        "nonzero_exit",
        re.compile(
            r"(?:EXIT_CODE=(?!0\b)-?\d+|exited with code (?!0\b)-?\d+|STATUS=(?:FAIL|INTERRUPTED)\b)"
        ),
    ),
    (
        "compiler_or_cli_fatal",
        re.compile(r"(?i)^(?:fatal:|error(?:\[E\d+\])?:|gh:\s+HTTP\s+[45]\d\d|WinError\s+\d+)"),
    ),
)

RE_BENIGN_ZERO_COUNT = re.compile(
    r"(?i)\b0\s+(?:errors?|failures?|hits?|warnings?|regressions?|violations?)\b"
)
RE_EXIT_CODE = re.compile(r"(?:EXIT_CODE=|exited with code )(-?\d+)")
RE_TIMESTAMP = re.compile(
    r"(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?|\[\d{2}:\d{2}:\d{2}\])"
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest().upper()


SCRIPT_ARTIFACT_EXTS: frozenset[str] = frozenset(
    "." + ext
    for ext in (
        "ps1", "psm1", "psd1", "py", "pyw", "sh", "bash", "zsh",
        "js", "mjs", "cjs", "ts", "tsx", "jsx", "rs", "go",
        "c", "cc", "cpp", "h", "hpp", "cs", "java", "sql",
    )
)
RE_LEADING_TS_PREFIX = re.compile(
    r"^(?:(?:\[\d{2}:\d{2}:\d{2}(?:\.\d+)?\]|"
    r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?) ?)+"
)
RE_EPHEMERAL_PID = re.compile(r"(?i)(?<=\bpid)\d+|(?<=_pid)\d+|(?<=\bPID=)\d+")
RE_CHAINED_TB_HEADER = re.compile(
    r"^(?:During handling of the above exception, another exception occurred:|"
    r"The above exception was the direct cause of the following exception:)"
)


def strip_leading_timestamps(line: str) -> str:
    return RE_LEADING_TS_PREFIX.sub("", line.rstrip("\r\n")).strip()


def normalize_error_signature(kind: str, excerpt: str) -> tuple[str, str]:
    cleaned = strip_leading_timestamps(excerpt)
    cleaned = RE_EPHEMERAL_PID.sub("<PID>", cleaned)
    return (kind, cleaned)


def _is_script_artifact(path: Path) -> bool:
    return path.suffix.lower() in SCRIPT_ARTIFACT_EXTS


def classify_error_line(line: str) -> str | None:
    stripped = line.strip()
    if not stripped:
        return None
    if RE_BENIGN_ZERO_COUNT.search(stripped) and "[FAIL]" not in stripped and "[ERROR]" not in stripped:
        return None
    body = strip_leading_timestamps(stripped)
    for kind, pat in RE_ERROR_PATTERNS:
        if pat.search(stripped) or pat.search(body):
            return kind
    return None


def inspect_log_file(path: Path, max_events: int = 20) -> dict[str, Any]:
    raw_bytes = path.read_bytes()
    text = raw_bytes.decode("utf-8", errors="replace")
    lines = text.splitlines()

    events: list[dict[str, Any]] = []
    total_error_lines = 0
    detected_exit_code: int | None = None
    first_ts: str | None = None
    last_ts: str | None = None
    first_causal: dict[str, Any] | None = None
    in_first_tb = False
    first_tb_terminal: dict[str, Any] | None = None

    for idx, raw_line in enumerate(lines, start=1):
        m_ts = RE_TIMESTAMP.search(raw_line)
        if m_ts:
            ts_val = m_ts[1]
            if first_ts is None:
                first_ts = ts_val
            last_ts = ts_val

        m_exit = RE_EXIT_CODE.search(raw_line)
        if m_exit:
            try:
                detected_exit_code = int(m_exit[1])
            except ValueError:
                pass

        body_unstripped = RE_LEADING_TS_PREFIX.sub("", raw_line.rstrip("\r\n"))
        body_clean = body_unstripped.strip()
        if in_first_tb and RE_CHAINED_TB_HEADER.match(body_clean):
            in_first_tb = False

        kind = classify_error_line(raw_line)
        if kind is not None:
            if in_first_tb and body_unstripped.startswith((" ", "\t")):
                continue
            total_error_lines += 1
            ev: dict[str, Any] = {
                "line": idx,
                "kind": kind,
                "excerpt": body_clean[:240],
                "raw_excerpt": raw_line.strip()[:240],
            }
            if first_causal is None:
                first_causal = dict(ev)
                if kind == "python_traceback":
                    in_first_tb = True
            elif in_first_tb:
                if kind == "python_exception":
                    first_tb_terminal = dict(ev)
                    in_first_tb = False
                elif kind != "python_traceback":
                    in_first_tb = False
            if len(events) < max_events:
                events.append(ev)

    if first_causal is not None and first_tb_terminal is not None:
        first_causal["terminal_exception"] = first_tb_terminal
    status = "FAIL" if (first_causal is not None or (detected_exit_code not in (None, 0))) else "PASS"
    return {
        "file": str(path),
        "name": path.name,
        "sha256": hashlib.sha256(raw_bytes).hexdigest().upper(),
        "line_count": len(lines),
        "status": status,
        "exit_code": detected_exit_code,
        "first_timestamp": first_ts,
        "last_timestamp": last_ts,
        "first_causal_error": first_causal,
        "total_error_lines": total_error_lines,
        "downstream_cascade_lines": max(0, total_error_lines - (1 if first_causal else 0)),
        "sampled_events": events,
    }


def causal_error_signature(diag: dict[str, Any]) -> tuple[str, str] | None:
    fc = diag.get("first_causal_error")
    if not fc:
        return None
    anchor = fc.get("terminal_exception") or fc
    return normalize_error_signature(str(anchor["kind"]), str(anchor["excerpt"]))


def diff_attempt_files(
    paths: list[Path],
    paired_logs: list[Path] | None = None,
) -> list[dict[str, Any]]:
    use_paired_logs = paired_logs is not None and len(paired_logs) == len(paths)
    diffs: list[dict[str, Any]] = []
    for idx in range(1, len(paths)):
        prev_p = paths[idx - 1]
        curr_p = paths[idx]
        prev_lines = prev_p.read_text(encoding="utf-8", errors="replace").splitlines()
        curr_lines = curr_p.read_text(encoding="utf-8", errors="replace").splitlines()

        added = 0
        removed = 0
        hunk_headers: list[str] = []
        for dl in difflib.unified_diff(
            prev_lines,
            curr_lines,
            fromfile=prev_p.name,
            tofile=curr_p.name,
            lineterm="",
        ):
            if dl.startswith("@@"):
                hunk_headers.append(dl)
            elif dl.startswith("+") and not dl.startswith("+++"):
                added += 1
            elif dl.startswith("-") and not dl.startswith("---"):
                removed += 1

        fix_induced_shift: bool | None = False
        if use_paired_logs and paired_logs is not None:
            shift_source = "paired_logs"
            prev_sig = causal_error_signature(inspect_log_file(paired_logs[idx - 1]))
            curr_sig = causal_error_signature(inspect_log_file(paired_logs[idx]))
            fix_induced_shift = bool(prev_sig and curr_sig and prev_sig != curr_sig)
        elif _is_script_artifact(prev_p) or _is_script_artifact(curr_p):
            shift_source = "script_only_no_paired_logs"
            fix_induced_shift = None
        else:
            shift_source = "log_attempts"
            prev_sig = causal_error_signature(inspect_log_file(prev_p))
            curr_sig = causal_error_signature(inspect_log_file(curr_p))
            fix_induced_shift = bool(prev_sig and curr_sig and prev_sig != curr_sig)

        diffs.append(
            {
                "from_attempt": prev_p.name,
                "to_attempt": curr_p.name,
                "from_sha256": sha256_file(prev_p),
                "to_sha256": sha256_file(curr_p),
                "identical": prev_lines == curr_lines,
                "lines_added": added,
                "lines_removed": removed,
                "hunk_count": len(hunk_headers),
                "hunks": hunk_headers[:10],
                "shift_source": shift_source,
                "fix_induced_shift": fix_induced_shift,
            }
        )
    return diffs


def inspect_jsonl_history(path: Path, max_events: int = 20) -> dict[str, Any]:
    raw_lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    runs_by_id: dict[str, dict[str, Any]] = {}
    ordered_runs: list[dict[str, Any]] = []

    for line_no, raw in enumerate(raw_lines, start=1):
        s = raw.strip()
        if not s:
            continue
        try:
            obj = json.loads(s)
        except json.JSONDecodeError:
            continue
        if not isinstance(obj, dict):
            continue

        run_id = str(obj.get("run_id") or obj.get("id") or f"line_{line_no}")
        event_type = str(obj.get("event") or obj.get("kind") or "").lower()
        ts_val = str(
            obj.get("ts_utc")
            or obj.get("timestamp_utc")
            or obj.get("started_utc")
            or obj.get("ended_utc")
            or obj.get("ts")
            or obj.get("ts_local")
            or ""
        )
        if run_id not in runs_by_id:
            rec: dict[str, Any] = {
                "run_id": run_id,
                "line": line_no,
                "slug": str(obj.get("slug") or obj.get("tool") or ""),
                "command": str(obj.get("command") or obj.get("cmd") or "")[:200],
                "status": str(obj.get("status") or "UNKNOWN").upper(),
                "exit_code": obj.get("exit_code"),
                "timestamp": ts_val,
            }
            if obj.get("duration_ms") is not None:
                rec["duration_ms"] = obj["duration_ms"]
            runs_by_id[run_id] = rec
            ordered_runs.append(rec)
        else:
            rec = runs_by_id[run_id]
            if obj.get("status"):
                rec["status"] = str(obj["status"]).upper()
            if "exit_code" in obj and obj["exit_code"] is not None:
                rec["exit_code"] = obj["exit_code"]
            if obj.get("duration_ms") is not None:
                rec["duration_ms"] = obj["duration_ms"]
            if not rec["timestamp"] and ts_val:
                rec["timestamp"] = ts_val
            if event_type == "exit" and ts_val:
                rec["ended_utc"] = ts_val

    failed_runs: list[dict[str, Any]] = []
    global_max_streak = 0
    global_cur_streak = 0
    cur_by_slug: dict[str, int] = {}
    max_by_slug: dict[str, int] = {}
    for r in ordered_runs:
        slug_key = r["slug"] or "__unscoped__"
        is_fail = r["status"] in {"FAIL", "FAILED", "ERROR", "INTERRUPTED"} or (
            isinstance(r.get("exit_code"), int) and r["exit_code"] != 0
        )
        if is_fail:
            global_cur_streak += 1
            global_max_streak = max(global_max_streak, global_cur_streak)
            cur_by_slug[slug_key] = cur_by_slug.get(slug_key, 0) + 1
            max_by_slug[slug_key] = max(max_by_slug.get(slug_key, 0), cur_by_slug[slug_key])
            failed_runs.append(r)
        else:
            global_cur_streak = 0
            cur_by_slug[slug_key] = 0

    max_slug_streak = max(max_by_slug.values(), default=0)
    return {
        "file": str(path),
        "total_runs": len(ordered_runs),
        "failed_run_count": len(failed_runs),
        "max_consecutive_failure_streak": max_slug_streak,
        "global_max_consecutive_failure_streak": global_max_streak,
        "streaks_by_slug": max_by_slug,
        "cascade_detected": max_slug_streak >= 2,
        "failed_runs": failed_runs[-max_events:],
    }


def format_human_report(report: dict[str, Any]) -> str:
    out: list[str] = []
    for lg in report.get("logs", []):
        fc = lg["first_causal_error"]
        term = fc.get("terminal_exception") if fc else None
        fc_str = (
            (
                f"First@L{fc['line']}->L{term['line']} ({term['kind']}): {term['excerpt']}"
                if term
                else f"First@L{fc['line']} ({fc['kind']}): {fc['excerpt']}"
            )
            if fc
            else "No causal error markers detected"
        )
        out.append(
            f"[LOG] {lg['name']} | status={lg['status']} | exit={lg['exit_code']} | "
            f"errors={lg['total_error_lines']} (cascade_tail={lg['downstream_cascade_lines']}) | {fc_str}"
        )
    if report.get("jsonl"):
        jl = report["jsonl"]
        out.append(
            f"[JSONL] {Path(jl['file']).name} | runs={jl['total_runs']} | "
            f"failed={jl['failed_run_count']} | max_streak={jl['max_consecutive_failure_streak']} | "
            f"cascade={jl['cascade_detected']}"
        )
    for df in report.get("attempt_diffs", []):
        out.append(
            f"[DIFF] {df['from_attempt']} -> {df['to_attempt']} | "
            f"+{df['lines_added']}/-{df['lines_removed']} lines across {df['hunk_count']} hunk(s) | "
            f"fix_induced_shift={df['fix_induced_shift']}"
        )
    return "\n".join(out)


class _SelfTestSuite(unittest.TestCase):
    def test_01_first_causal_error_and_cascade_classification(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            log_p = Path(td) / "v1.log"
            log_p.write_text(
                "[12:00:01] [START] job\n"
                "[12:00:02] Verified 0 errors in baseline\n"
                "[12:00:03] RuntimeError: Payload SHA-256 mismatch for SKILL.md\n"
                "[12:00:04] [FAIL] Downstream cleanup aborted\n"
                "[12:00:05] EXIT_CODE=1\n",
                encoding="utf-8",
            )
            res = inspect_log_file(log_p)
            self.assertEqual(res["status"], "FAIL")
            self.assertEqual(res["exit_code"], 1)
            self.assertIsNotNone(res["first_causal_error"])
            self.assertEqual(res["first_causal_error"]["line"], 3)
            self.assertEqual(res["first_causal_error"]["kind"], "python_exception")
            self.assertEqual(res["downstream_cascade_lines"], 2)

    def test_02_paired_v1_v4_attempt_diff_and_fix_induced_shift(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            v1 = Path(td) / "v1.log"
            v2 = Path(td) / "v2.log"
            v3 = Path(td) / "v3.log"
            v1.write_text(
                "Step 1\nSyntaxError: unterminated string literal\nEXIT_CODE=1\n",
                encoding="utf-8",
            )
            v2.write_text(
                "Step 1\nRuntimeError: Public hygiene violation in README\nEXIT_CODE=1\n",
                encoding="utf-8",
            )
            v3.write_text(
                "Step 1\n[PASS] Completed with 0 errors\nEXIT_CODE=0\n",
                encoding="utf-8",
            )
            diffs = diff_attempt_files([v1, v2, v3])
            self.assertEqual(len(diffs), 2)
            self.assertTrue(diffs[0]["fix_induced_shift"])
            self.assertFalse(diffs[1]["fix_induced_shift"])
            self.assertEqual(inspect_log_file(v3)["status"], "PASS")

    def test_03_jsonl_failure_streak_extraction(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            jp = Path(td) / "history.jsonl"
            records = [
                {"run_id": "r1", "event": "input", "slug": "Deploy", "status": "RUNNING"},
                {"run_id": "r1", "event": "exit", "slug": "Deploy", "status": "FAIL", "exit_code": 1},
                {"run_id": "r2", "event": "exit", "slug": "Deploy", "status": "FAIL", "exit_code": 1},
                {"run_id": "r3", "event": "exit", "slug": "Deploy", "status": "PASS", "exit_code": 0},
            ]
            jp.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
            res = inspect_jsonl_history(jp)
            self.assertEqual(res["total_runs"], 3)
            self.assertEqual(res["failed_run_count"], 2)
            self.assertEqual(res["max_consecutive_failure_streak"], 2)
            self.assertTrue(res["cascade_detected"])

    def test_04_same_traceback_different_timestamps_and_deep_frames(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            a = Path(td) / "a.log"
            b = Path(td) / "b.log"
            c = Path(td) / "c.log"
            frames = "".join(
                f"[{{ts}}]   File \"job.py\", line {i}, in step\n[{{ts}}]     raise ValueError(\"[FAIL] inner\")\n"
                for i in range(1, 8)
            )
            tpl = "[{ts}] Traceback (most recent call last):\n" + frames + "[{ts}] RuntimeError: {msg}\n"
            a.write_text(tpl.format(ts="19:22:18", msg="Hygiene violation in AGENTS"), encoding="utf-8")
            b.write_text(tpl.format(ts="19:41:33", msg="Hygiene violation in AGENTS"), encoding="utf-8")
            c.write_text(tpl.format(ts="19:45:00", msg="Hygiene violation in CHANGELOG"), encoding="utf-8")
            diffs = diff_attempt_files([a, b, c])
            self.assertFalse(diffs[0]["fix_induced_shift"])
            self.assertTrue(diffs[1]["fix_induced_shift"])

    def test_05_script_diff_never_scans_source_as_logs(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            s1 = Path(td) / ("v1." + "ps1")
            s2 = Path(td) / ("v2." + "ps1")
            l1 = Path(td) / "v1.log"
            l2 = Path(td) / "v2.log"
            s1.write_text("Write-Host 'RuntimeError: literal in script'\n", encoding="utf-8")
            s2.write_text("Write-Error '[FAIL] literal in catch'\n", encoding="utf-8")
            unpaired = diff_attempt_files([s1, s2])
            self.assertIsNone(unpaired[0]["fix_induced_shift"])
            self.assertEqual(unpaired[0]["shift_source"], "script_only_no_paired_logs")
            l1.write_text("[19:09:03] SyntaxError: bad string\nEXIT_CODE=1\n", encoding="utf-8")
            l2.write_text("[19:22:18] RuntimeError: hygiene hit\nEXIT_CODE=1\n", encoding="utf-8")
            paired = diff_attempt_files([s1, s2], paired_logs=[l1, l2])
            self.assertTrue(paired[0]["fix_induced_shift"])
            self.assertEqual(paired[0]["shift_source"], "paired_logs")

    def test_06_jsonl_ts_utc_and_per_slug_streak_isolation(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            jp = Path(td) / "AIRUN_HISTORY.jsonl"
            rows = [
                {"run_id": "o1", "slug": "OtherJob", "event": "exit", "status": "FAIL", "exit_code": 1, "ts_utc": "2026-12-28T23:04:14Z"},
                {"run_id": "o2", "slug": "OtherJob", "event": "exit", "status": "PASS", "exit_code": 0, "ts_utc": "2026-12-28T23:14:53Z"},
                {"run_id": "p1", "slug": "PublishJob", "event": "input", "ts_utc": "2026-12-29T00:09:02Z"},
                {"run_id": "p1", "slug": "PublishJob", "event": "exit", "status": "FAIL", "exit_code": 1, "ts_utc": "2026-12-29T00:09:03Z"},
                {"run_id": "o3", "slug": "OtherJob", "event": "exit", "status": "PASS", "exit_code": 0, "ts_utc": "2026-12-29T00:15:00Z"},
                {"run_id": "p2", "slug": "PublishJob", "event": "exit", "status": "FAIL", "exit_code": 1, "ts_utc": "2026-12-29T00:22:18Z"},
            ]
            jp.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
            res = inspect_jsonl_history(jp)
            self.assertEqual(res["failed_runs"][0]["timestamp"], "2026-12-28T23:04:14Z")
            self.assertEqual(res["streaks_by_slug"]["PublishJob"], 2)
            self.assertEqual(res["streaks_by_slug"]["OtherJob"], 1)
            self.assertEqual(res["max_consecutive_failure_streak"], 2)
            self.assertEqual(res["global_max_consecutive_failure_streak"], 1)
            self.assertTrue(res["cascade_detected"])


def run_self_tests() -> int:
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(_SelfTestSuite)
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
    result = runner.run(suite)
    if not result.wasSuccessful():
        sys.stderr.write("[FAIL] inspect_failure_cascade --self-test failed\n")
        return 1
    print("[PASS] inspect_failure_cascade --self-test (6/6 tests OK)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(
        description="Extract first causal errors, JSONL failure streaks, and pairwise attempt diffs."
    )
    ap.add_argument("--logs", nargs="+", type=Path, default=None, help="Log or transcript files to inspect.")
    ap.add_argument("--jsonl", type=Path, default=None, help="Structured run-history JSONL file to inspect.")
    ap.add_argument(
        "--diff-attempts",
        nargs="+",
        type=Path,
        default=None,
        help="Sequential v1..vN attempt files (logs or scripts) to diff pairwise.",
    )
    ap.add_argument("--max-events", type=int, default=20, help="Maximum sampled error events per file.")
    ap.add_argument("--json", action="store_true", help="Emit JSON output.")
    ap.add_argument("--self-test", action="store_true", help="Run built-in stdlib unit tests.")
    return ap


def main(argv: list[str] | None = None) -> int:
    ns = build_parser().parse_args(argv)
    if ns.self_test:
        return run_self_tests()

    if not ns.logs and not ns.jsonl and not ns.diff_attempts:
        sys.stderr.write(
            "[ERROR] Provide at least one of --logs, --jsonl, --diff-attempts, or --self-test.\n"
        )
        return 2

    report: dict[str, Any] = {
        "schema_version": "1.0",
        "logs": [],
        "jsonl": None,
        "attempt_diffs": [],
    }

    if ns.logs:
        for lp in ns.logs:
            if not lp.is_file():
                sys.stderr.write(f"[FAIL] Log file not found: {lp}\n")
                return 1
            report["logs"].append(inspect_log_file(lp, max_events=ns.max_events))

    if ns.jsonl:
        if not ns.jsonl.is_file():
            sys.stderr.write(f"[FAIL] JSONL file not found: {ns.jsonl}\n")
            return 1
        report["jsonl"] = inspect_jsonl_history(ns.jsonl, max_events=ns.max_events)

    if ns.diff_attempts:
        if len(ns.diff_attempts) < 2:
            sys.stderr.write("[FAIL] --diff-attempts requires at least 2 files (e.g., v1 v2).\n")
            return 1
        for ap_file in ns.diff_attempts:
            if not ap_file.is_file():
                sys.stderr.write(f"[FAIL] Attempt file not found: {ap_file}\n")
                return 1
        paired = ns.logs if (ns.logs and len(ns.logs) == len(ns.diff_attempts)) else None
        report["attempt_diffs"] = diff_attempt_files(ns.diff_attempts, paired_logs=paired)

    if ns.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(format_human_report(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
