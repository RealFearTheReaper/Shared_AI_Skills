#!/usr/bin/env python3
"""Unit tests for skills/powershell-7-scripting/scripts/lint_ps7.py."""

from __future__ import annotations

import base64
import os
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS_DIR = os.path.join(REPO_ROOT, "skills", "powershell-7-scripting", "scripts")
if not os.path.isdir(SCRIPTS_DIR):
    SCRIPTS_DIR = os.path.join(REPO_ROOT, "skills_cloud", "powershell-7-scripting", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import lint_ps7  # noqa: E402


class TestLintPs7Rule005(unittest.TestCase):
    """Covers PS7-005a/b/c (empty-collection & empty-string binding) and CLI-forwarding severity."""

    def _lint_text(self, ps_code: str, strict_arrays: bool = False):
        crlf_code = ps_code.replace("\r\n", "\n").replace("\n", "\r\n")
        with tempfile.NamedTemporaryFile(mode="wb", suffix=".ps1", delete=False) as tf:
            tf.write(crlf_code.encode("ascii"))
            path = tf.name
        try:
            return lint_ps7.lint_file(path, strict_arrays=strict_arrays)
        finally:
            os.unlink(path)

    def test_ps7_005c_cli_splat_is_error(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Invoke-Native {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][string]$FilePath,\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][string[]]$Arguments\n"
            "    )\n"
            "    & $FilePath @Arguments\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=False)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 1)
        self.assertEqual(ps5[0].severity, "ERROR")
        self.assertIn("AllowEmptyString", ps5[0].message)

    def test_ps7_005c_indirect_foreach_cli_splat_is_error(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Invoke-OciFastDeploy {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][string]$PythonExe,\n"
            "        [Parameter(Mandatory = $true)][string]$ScriptPath,\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][string[]]$Arguments\n"
            "    )\n"
            "    $fullArgs = [System.Collections.Generic.List[string]]::new()\n"
            "    $fullArgs.Add($ScriptPath)\n"
            "    foreach ($argItem in $Arguments) {\n"
            "        $fullArgs.Add([string]$argItem)\n"
            "    }\n"
            "    & $PythonExe @fullArgs\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=False)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 1)
        self.assertEqual(ps5[0].severity, "ERROR")

    def test_ps7_005c_start_process_argumentlist_is_error(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Invoke-ExternalToolSafe {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][string]$ExePath,\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][string[]]$ArgumentList\n"
            "    )\n"
            "    Start-Process -FilePath $ExePath -ArgumentList $ArgumentList -Wait\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=False)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 1)
        self.assertEqual(ps5[0].severity, "ERROR")

    def test_ps7_005c_process_start_info_argumentlist_add_is_error(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Invoke-Psi {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][System.Collections.Generic.List[string]]$CmdArgs\n"
            "    )\n"
            "    $psi = [System.Diagnostics.ProcessStartInfo]::new('git')\n"
            "    foreach ($a in $CmdArgs) {\n"
            "        $psi.ArgumentList.Add($a)\n"
            "    }\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=False)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 1)
        self.assertEqual(ps5[0].severity, "ERROR")

    def test_ps7_005c_non_cli_string_collections_are_warn_even_in_strict_arrays(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Add-Targets {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][string[]]$Patterns,\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][System.Collections.Generic.HashSet[string]]$TargetSet\n"
            "    )\n"
            "    foreach ($p in $Patterns) { [void]$TargetSet.Add($p) }\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=True)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 2)
        self.assertTrue(all(i.severity == "WARN" for i in ps5))

    def test_ps7_005c_compliant_with_both_attributes_passes(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Invoke-Native {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][string]$FilePath,\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyString()][AllowEmptyCollection()][string[]]$Arguments\n"
            "    )\n"
            "    & $FilePath @Arguments\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=True)
        self.assertEqual(issues, [])

    def test_ps7_005c_opt_out_comment_suppresses_warning_and_error(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Add-Targets {\n"
            "    param(\n"
            "        # lint_ps7: require-nonempty-string\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][System.Collections.Generic.HashSet[string]]$TargetSet\n"
            "    )\n"
            "    Write-Host $TargetSet.Count\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=True)
        self.assertEqual(issues, [])

    def test_ps7_005c_non_string_collection_not_flagged(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Sum-Values {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][AllowEmptyCollection()][int[]]$Values\n"
            "    )\n"
            "    return $Values.Count\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=True)
        self.assertEqual(issues, [])

    def test_ps7_005b_string_collection_includes_allowemptystring_hint(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Invoke-Native {\n"
            "    param(\n"
            "        [Parameter(Mandatory = $true)][string[]]$Arguments\n"
            "    )\n"
            "    & git @Arguments\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=True)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 1)
        self.assertEqual(ps5[0].severity, "ERROR")
        self.assertIn("AllowEmptyCollection", ps5[0].message)
        self.assertIn("AllowEmptyString", ps5[0].message)

    def test_ps7_005a_write_log_missing_allowemptystring_warns(self) -> None:
        code = (
            "#Requires -Version 7.0\n"
            "function Write-Log {\n"
            "    param([string]$Message)\n"
            "    Write-Host $Message\n"
            "}\n"
        )
        issues = self._lint_text(code, strict_arrays=False)
        ps5 = [i for i in issues if i.code == "PS7-005"]
        self.assertEqual(len(ps5), 1)
        self.assertEqual(ps5[0].severity, "WARN")


class TestLintPs7EmbeddedPythonAndControlBytes(unittest.TestCase):
    """Covers PS7-001 C0/0x7F control-byte rejection and PS7-012 unconditional embedded-Python compile."""

    def _lint_bytes(self, raw_crlf_bytes: bytes):
        suffix = "." + "ps1"
        with tempfile.NamedTemporaryFile(mode="wb", suffix=suffix, delete=False) as tf:
            tf.write(raw_crlf_bytes)
            path = tf.name
        try:
            return lint_ps7.lint_file(path, strict_arrays=True)
        finally:
            os.unlink(path)

    def test_ps7_001_rejects_c0_bel_and_del_bytes(self) -> None:
        raw = b"#Requires -Version 7.0\r\n$p = 'C:\\Dev\x07i-pqc'\r\n"
        issues = self._lint_bytes(raw)
        c0 = [i for i in issues if i.code == "PS7-001"]
        self.assertEqual(len(c0), 1)
        self.assertEqual(c0[0].line, 2)
        self.assertIn("0x07", c0[0].message)

        raw_del = b"#Requires -Version 7.0\r\n$p = 'bad\x7fchar'\r\n"
        c_del = [i for i in self._lint_bytes(raw_del) if i.code == "PS7-001"]
        self.assertEqual(len(c_del), 1)
        self.assertIn("0x7F", c_del[0].message)

    def test_ps7_012_catches_v1_herestring_newline_unicode_and_invalid_escape(self) -> None:
        bad_nl = b"#Requires -Version 7.0\r\n$pyCode = @'\r\nx = 1\r\ns = \"broken\r\n\"\r\n'@\r\n"
        iss_nl = [i for i in self._lint_bytes(bad_nl) if i.code == "PS7-012"]
        self.assertEqual(len(iss_nl), 1)
        self.assertEqual(iss_nl[0].line, 4)
        self.assertIn("SyntaxError", iss_nl[0].message)

        bad_esc = b"#Requires -Version 7.0\r\n$pyHelper = @'\r\ntoks = (\"c:\\dev\", \"c:\\gaming\")\r\n'@\r\n"
        iss_esc = [i for i in self._lint_bytes(bad_esc) if i.code == "PS7-012"]
        self.assertEqual(len(iss_esc), 1)
        self.assertIn("invalid escape sequence", iss_esc[0].message)

        bad_dq = b"#Requires -Version 7.0\r\n$pyCode = @\"\r\nx = 1\r\n\"@\r\n"
        iss_dq = [i for i in self._lint_bytes(bad_dq) if i.code == "PS7-012"]
        self.assertEqual(len(iss_dq), 1)
        self.assertIn("Expandable", iss_dq[0].message)

    def test_ps7_012_validates_pycode_b64_and_ignores_non_python_blocks(self) -> None:
        good_b64 = base64.b64encode(b"from pathlib import Path\np = Path(r'C:\\Dev\\ok')\n")
        bad_c0_only_b64 = base64.b64encode(b"s = r'c:\\Dev\x07i'\n")
        bad_both_b64 = base64.b64encode(b"s = 'c:\\Dev\x07i'\n")
        clean_script = (
            b"#Requires -Version 7.0\r\n"
            b"$sqlQuery = @'\r\nSELECT * FROM runs WHERE status = 'FAIL';\r\n'@\r\n"
            b"$payloadB64 = 'eNrLz0lVslJQKklMAgAL3QMb'\r\n"
            b"$pyCodeB64 = '" + good_b64 + b"'\r\n"
        )
        self.assertEqual(self._lint_bytes(clean_script), [])

        iss_c0 = [i for i in self._lint_bytes(b"#Requires -Version 7.0\r\n$pyCodeB64 = '" + bad_c0_only_b64 + b"'\r\n") if i.code == "PS7-012"]
        self.assertEqual(len(iss_c0), 1)
        self.assertIn("0x07", iss_c0[0].message)

        iss_both = [i for i in self._lint_bytes(b"#Requires -Version 7.0\r\n$pyCodeB64 = '" + bad_both_b64 + b"'\r\n") if i.code == "PS7-012"]
        self.assertEqual(len(iss_both), 2)


if __name__ == "__main__":
    unittest.main()
