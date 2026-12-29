#!/usr/bin/env python3
"""Deterministic pre-flight static analyzer for PowerShell 7 (pwsh) .ps1/.psm1/.psd1 scripts.

Provides pre-delivery syntax and runtime-trap verification in environments without pwsh
(such as Linux sandboxes or cloud agent VMs) with parity against PowerShell AST checks:
  - PS7-001: Pure 7-bit ASCII (zero UTF-8 BOM, zero C0 control bytes outside TAB/LF/CR, zero >= 0x7F) and CRLF.
  - PS7-002: Proper here-string framing (@' / @" at EOL, closing '@ / "@ at column 0) and balanced (), {}, [].
  - PS7-003: Disallowed backtick escapes (e.g. Markdown backticks, `0, `u) or unbraced $var: inside "..." / @"..."@.
  - PS7-004: Reserved automatic variable parameter names ($Args, $Input) inside param(...).
  - PS7-005: [Parameter(Mandatory)] on mutable/generic collections (List, HashSet, Queue, ConcurrentQueue,
             Stack, Hashtable, Dictionary, ArrayList) or (--strict-arrays) typed arrays without [AllowEmptyCollection()],
             Mandatory string collections with [AllowEmptyCollection()] missing [AllowEmptyString()] (ERROR when
             forwarded to a native CLI / ArgumentList, WARN on non-CLI collections), plus Write-Log $Message missing [AllowEmptyString()].
  - PS7-006: Byte-array widening (`+ [byte]...` -> object[]) and 1-arg BinaryWriter.Write($buf) corruption traps.
  - PS7-007: Unary-comma `return ,$expr` inside a helper combined with `@(Helper-Name ...)` caller double-wrapping.
  - PS7-008: `Join-Path` on unverified non-system drive letters ('D:\\', 'G:\\', etc. -> PSDrive DriveNotFoundException).
  - PS7-009: Mutually exclusive cmdlet parameter sets (`Split-Path -LiteralPath ... -Parent`, `-LiteralPath` wildcards,
             `Register-ScheduledTask -Principal` alongside `-Action`/`-Trigger`).
  - PS7-011: Fatal background-threadpool Runspace crash delegates (`add_OutputDataReceived`, `add_ErrorDataReceived`,
             `DataReceivedEventHandler`).
  - PS7-012: Unconditional embedded-Python verification (`$py* = @'...'@`, `python -c @'...'@`, Python shebangs,
             and `$py*B64` Base64 payloads): rejects expandable `@"..."@` Python blocks, decoded C0/0x7F control bytes,
             `SyntaxError`s, and invalid backslash escape sequences (`SyntaxWarning` / `DeprecationWarning`).
"""

from __future__ import annotations

import argparse
import base64
import binascii
import os
import re
import sys
import warnings
from dataclasses import dataclass
from typing import Dict, List, Optional, Set, Tuple


ALLOWED_EXPANDABLE_ESCAPES = frozenset({"r", "n", "t", '"', "$", "`", "a", "b", "e", "f", "v"})

MUTABLE_COLLECTION_RE = re.compile(
    r"(?ix)^(?:"
    r"(?:System\.Collections\.(?:Generic\.|Concurrent\.|ObjectModel\.)?)?"
    r"(?:List|IList|HashSet|ISet|Queue|ConcurrentQueue|Stack|ConcurrentStack|"
    r"Dictionary|ConcurrentDictionary|Collection|ObservableCollection|ReadOnlyCollection)\s*\[.+\]"
    r"|"
    r"(?:System\.Collections\.)?(?:Hashtable|ArrayList|Queue|Stack)"
    r")$"
)

TYPED_ARRAY_RE = re.compile(r"(?ix)^.+\[\s*\]$|^(?:System\.)?Array$")

STRING_COLLECTION_RE = re.compile(
    r"(?ix)^(?:"
    r"(?:System\.)?String\s*\[\s*\]"
    r"|"
    r"(?:System\.Collections\.(?:Generic\.|Concurrent\.|ObjectModel\.)?)?"
    r"(?:List|IList|HashSet|ISet|Queue|ConcurrentQueue|Stack|ConcurrentStack|"
    r"Collection|ObservableCollection|ReadOnlyCollection|IEnumerable)\s*\[\s*(?:System\.)?String\s*\]"
    r")$"
)


@dataclass
class LintIssue:
    path: str
    line: int
    code: str
    severity: str  # "ERROR" or "WARN"
    message: str


@dataclass
class Token:
    kind: str  # CODE, SQ_STR, DQ_STR, HERE_SQ, HERE_DQ
    text: str
    line: int
    col: int


def tokenize_ps7(text: str, filepath: str, issues: List[LintIssue]) -> Tuple[List[Token], str]:
    """Tokenizes PowerShell 7 source while preserving a line-aligned masked code buffer."""
    tokens: List[Token] = []
    masked_chars: List[str] = []
    n = len(text)
    i = 0
    line = 1
    col = 0

    def advance(ch: str, mask_ch: Optional[str] = None) -> None:
        nonlocal line, col
        if ch == "\n":
            masked_chars.append("\n")
            line += 1
            col = 0
        elif ch == "\r":
            masked_chars.append("\r")
        else:
            masked_chars.append(ch if mask_ch is None else mask_ch)
            col += 1

    while i < n:
        ch = text[i]

        # Block comment <# ... #>
        if ch == "<" and (i + 1) < n and text[i + 1] == "#":
            start_line = line
            advance(text[i], " ")
            advance(text[i + 1], " ")
            i += 2
            closed = False
            while i < n:
                if text[i] == "#" and (i + 1) < n and text[i + 1] == ">":
                    advance(text[i], " ")
                    advance(text[i + 1], " ")
                    i += 2
                    closed = True
                    break
                advance(text[i], " ")
                i += 1
            if not closed:
                issues.append(LintIssue(filepath, start_line, "PS7-002", "ERROR", "Unclosed <# ... #> block comment."))
            continue

        # Line comment # ...
        if ch == "#":
            while i < n and text[i] not in "\r\n":
                advance(text[i], " ")
                i += 1
            continue

        # Here-string @' ... '@ or @" ... "@ (must be followed immediately by \r\n or \n)
        if ch == "@" and (i + 1) < n and text[i + 1] in ("'", '"'):
            quote_ch = text[i + 1]
            after_q = i + 2
            if after_q < n and (text[after_q] == "\n" or (text[after_q] == "\r" and (after_q + 1) < n and text[after_q + 1] == "\n")):
                start_line = line
                start_col = col
                buf = [text[i], text[i + 1]]
                advance(text[i], "'")
                advance(text[i + 1], "'")
                i += 2
                if text[i] == "\r":
                    buf.append("\r")
                    advance("\r")
                    i += 1
                buf.append("\n")
                advance("\n")
                i += 1

                closed = False
                while i < n:
                    if col == 0 and text[i] == quote_ch and (i + 1) < n and text[i + 1] == "@":
                        after_close = i + 2
                        if after_close == n or text[after_close] in "\r\n":
                            buf.append(text[i])
                            buf.append(text[i + 1])
                            advance(text[i], "'")
                            advance(text[i + 1], "'")
                            i += 2
                            closed = True
                            break
                        else:
                            issues.append(
                                LintIssue(
                                    filepath,
                                    line,
                                    "PS7-002",
                                    "ERROR",
                                    f"Closing here-string terminator '{quote_ch}@' at column 0 has trailing characters on the same line.",
                                )
                            )
                    # Check indented closing here-string mistake
                    if col > 0 and text[i] == quote_ch and (i + 1) < n and text[i + 1] == "@":
                        line_start = text.rfind("\n", 0, i) + 1
                        prefix = text[line_start:i]
                        after_close = i + 2
                        if prefix.strip() == "" and (after_close == n or text[after_close] in "\r\n"):
                            issues.append(
                                LintIssue(
                                    filepath,
                                    line,
                                    "PS7-002",
                                    "ERROR",
                                    f"Indented closing here-string terminator '{quote_ch}@' (must start strictly at column 0).",
                                )
                            )
                    buf.append(text[i])
                    advance(text[i], "_")
                    i += 1

                if not closed:
                    issues.append(
                        LintIssue(
                            filepath,
                            start_line,
                            "PS7-002",
                            "ERROR",
                            f"Unclosed here-string @{quote_ch} (ensure closing {quote_ch}@ is at column 0 on its own line).",
                        )
                    )
                tok_kind = "HERE_DQ" if quote_ch == '"' else "HERE_SQ"
                tokens.append(Token(tok_kind, "".join(buf), start_line, start_col))
                continue

        # Single-quoted literal string '...'
        if ch == "'":
            start_line = line
            start_col = col
            buf = ["'"]
            advance("'", "'")
            i += 1
            closed = False
            while i < n:
                c = text[i]
                if c == "'":
                    if (i + 1) < n and text[i + 1] == "'":
                        buf.append("''")
                        advance("'", "_")
                        advance("'", "_")
                        i += 2
                        continue
                    buf.append("'")
                    advance("'", "'")
                    i += 1
                    closed = True
                    break
                buf.append(c)
                advance(c, "_")
                i += 1
            if not closed:
                issues.append(LintIssue(filepath, start_line, "PS7-002", "ERROR", "Unclosed single-quoted string literal."))
            tokens.append(Token("SQ_STR", "".join(buf), start_line, start_col))
            continue

        # Double-quoted expandable string "..." (accounting for nested $(...) subexpressions)
        if ch == '"':
            start_line = line
            start_col = col
            buf = ['"']
            advance('"', '"')
            i += 1
            closed = False
            subexpr_depth = 0
            in_sub_sq = False
            while i < n:
                c = text[i]
                if subexpr_depth > 0:
                    if in_sub_sq:
                        if c == "'":
                            if (i + 1) < n and text[i + 1] == "'":
                                buf.append("''")
                                advance("'", "_")
                                advance("'", "_")
                                i += 2
                                continue
                            in_sub_sq = False
                        buf.append(c)
                        advance(c, "_")
                        i += 1
                        continue
                    if c == "'":
                        in_sub_sq = True
                        buf.append(c)
                        advance(c, "_")
                        i += 1
                        continue
                    if c == "(":
                        subexpr_depth += 1
                    elif c == ")":
                        subexpr_depth -= 1
                    buf.append(c)
                    advance(c, "_")
                    i += 1
                    continue

                if c == "`":
                    buf.append("`")
                    advance("`", "_")
                    i += 1
                    if i < n:
                        buf.append(text[i])
                        advance(text[i], "_")
                        i += 1
                    continue
                if c == "$" and (i + 1) < n and text[i + 1] == "(":
                    subexpr_depth = 1
                    buf.append("$(")
                    advance("$", "_")
                    advance("(", "_")
                    i += 2
                    continue
                if c == '"':
                    if (i + 1) < n and text[i + 1] == '"':
                        buf.append('""')
                        advance('"', "_")
                        advance('"', "_")
                        i += 2
                        continue
                    buf.append('"')
                    advance('"', '"')
                    i += 1
                    closed = True
                    break
                buf.append(c)
                advance(c, "_")
                i += 1
            if not closed:
                issues.append(LintIssue(filepath, start_line, "PS7-002", "ERROR", "Unclosed double-quoted string literal."))
            tokens.append(Token("DQ_STR", "".join(buf), start_line, start_col))
            continue

        # Backtick escape outside string (e.g. line continuation or char escape)
        if ch == "`":
            advance(ch)
            i += 1
            if i < n and text[i] not in "\r\n":
                advance(text[i])
                i += 1
            continue

        advance(ch)
        i += 1

    return tokens, "".join(masked_chars)


def check_expandable_strings(tokens: List[Token], filepath: str, issues: List[LintIssue]) -> None:
    """PS7-003: Check expandable double-quoted strings for disallowed backticks and unbraced $var:."""
    unbraced_colon_re = re.compile(
        r"\$(?!(?i:env|script|global|local|private|using|variable|function|alias|drive):)([A-Za-z_][A-Za-z0-9_]*):"
    )
    for tok in tokens:
        if tok.kind not in ("DQ_STR", "HERE_DQ"):
            continue
        raw = tok.text
        inner = raw[2:-2] if tok.kind == "HERE_DQ" else raw[1:-1]
        cur_line = tok.line

        # Track nested $(...) so backticks or colons inside subexpressions aren't misattributed
        idx = 0
        sub_depth = 0
        in_sq = False
        cleaned_for_colon: List[str] = []
        while idx < len(inner):
            c = inner[idx]
            if c == "\n":
                cur_line += 1
                cleaned_for_colon.append("\n")
                idx += 1
                continue
            if sub_depth > 0:
                if in_sq:
                    if c == "'":
                        if (idx + 1) < len(inner) and inner[idx + 1] == "'":
                            idx += 2
                            continue
                        in_sq = False
                    idx += 1
                    continue
                if c == "'":
                    in_sq = True
                elif c == "(":
                    sub_depth += 1
                elif c == ")":
                    sub_depth -= 1
                idx += 1
                continue

            if c == "$" and (idx + 1) < len(inner) and inner[idx + 1] == "(":
                sub_depth = 1
                idx += 2
                continue

            if c == "`":
                if (idx + 1) >= len(inner):
                    issues.append(
                        LintIssue(filepath, cur_line, "PS7-003", "ERROR", "Trailing backtick inside double-quoted string.")
                    )
                    break
                nxt = inner[idx + 1]
                if nxt == "\r" or nxt == "\n":
                    idx += 1
                    continue
                if nxt not in ("r", "n", "t", '"', "$", "`"):
                    issues.append(
                        LintIssue(
                            filepath,
                            cur_line,
                            "PS7-003",
                            "ERROR",
                            f"Disallowed backtick escape (`{nxt}) inside double-quoted string; use single-quoted '...' or @'...'@.",
                        )
                    )
                    break
                idx += 2
                continue

            cleaned_for_colon.append(c)
            idx += 1

        # Check unbraced $var: drive-qualified lookup bug
        for off_idx, sub_ln in enumerate("".join(cleaned_for_colon).splitlines()):
            m_col = unbraced_colon_re.search(sub_ln)
            if m_col:
                issues.append(
                    LintIssue(
                        filepath,
                        tok.line + off_idx,
                        "PS7-003",
                        "ERROR",
                        f"Unbraced '${m_col.group(1)}:' inside expandable string parses as PSDrive scope; wrap as '${{{m_col.group(1)}}}:'.",
                    )
                )


def find_matching_paren(text: str, open_idx: int, open_ch: str = "(", close_ch: str = ")") -> int:
    depth = 0
    for i in range(open_idx, len(text)):
        if text[i] == open_ch:
            depth += 1
        elif text[i] == close_ch:
            depth -= 1
            if depth == 0:
                return i
    return -1


def split_top_level_commas(param_body: str) -> List[Tuple[int, str]]:
    """Splits a param(...) body on top-level commas, returning (char_offset, segment)."""
    parts: List[Tuple[int, str]] = []
    depth_p = 0
    depth_b = 0
    depth_c = 0
    start = 0
    for i, ch in enumerate(param_body):
        if ch == "(":
            depth_p += 1
        elif ch == ")":
            depth_p = max(0, depth_p - 1)
        elif ch == "[":
            depth_b += 1
        elif ch == "]":
            depth_b = max(0, depth_b - 1)
        elif ch == "{":
            depth_c += 1
        elif ch == "}":
            depth_c = max(0, depth_c - 1)
        elif ch == "," and depth_p == 0 and depth_b == 0 and depth_c == 0:
            parts.append((start, param_body[start:i]))
            start = i + 1
    parts.append((start, param_body[start:]))
    return parts


def parse_param_segment(segment: str) -> Tuple[List[str], Optional[Tuple[int, str]]]:
    """Extracts leading top-level [...] attribute/type blocks and the parameter $Name match after them."""
    blocks: List[str] = []
    i = 0
    n = len(segment)
    while i < n:
        if segment[i].isspace():
            i += 1
            continue
        if segment[i] == "[":
            end_i = find_matching_paren(segment, i, "[", "]")
            if end_i != -1:
                blocks.append(segment[i + 1 : end_i].strip())
                i = end_i + 1
                continue
        break
    var_m = re.match(r"\$([A-Za-z_][A-Za-z0-9_]*)", segment[i:])
    if not var_m:
        return blocks, None
    full_m = re.search(r"\$([A-Za-z_][A-Za-z0-9_]*)", segment[i:])
    return (blocks, (i + full_m.start(), full_m.group(1))) if full_m else (blocks, None)


def is_attribute_block(block: str) -> bool:
    if "(" in block and block.endswith(")"):
        return True
    low = block.lower().strip()
    return low in (
        "cmdletbinding",
        "allowemptystring",
        "allowemptycollection",
        "allownull",
        "validatenotnull",
        "validatenotnullorempty",
        "validatenotnullorwhitespace",
    )


def is_cli_arg_forwarded(scope_body: str, pname: str) -> bool:
    """Returns True when $pname is splatted or forwarded into a native command or Process ArgumentList."""
    esc = re.escape(pname)
    if re.search(rf"(?i)@{esc}\b", scope_body):
        return True
    if re.search(rf"(?i)(?:&\s+[^\r\n;]*|-ArgumentList\s+[^\r\n;]*)\${esc}\b", scope_body):
        return True
    if re.search(rf"(?i)\.ArgumentList\.(?:Add|AddRange)\s*\([^)]*\${esc}\b", scope_body):
        return True
    for m_for in re.finditer(
        rf"(?i)\bforeach\s*\(\s*\$([A-Za-z_][A-Za-z0-9_]*)\s+in\s+\${esc}\b",
        scope_body,
    ):
        iter_var = re.escape(m_for.group(1))
        if re.search(rf"(?i)\.ArgumentList\.Add\s*\([^)]*\${iter_var}\b", scope_body):
            return True
        for m_add in re.finditer(
            rf"(?i)\$([A-Za-z_][A-Za-z0-9_]*)\.Add\s*\([^)]*\${iter_var}\b",
            scope_body,
        ):
            buf_var = re.escape(m_add.group(1))
            if re.search(rf"(?i)(?:@{buf_var}\b|-ArgumentList\s+[^\r\n;]*\${buf_var}\b)", scope_body):
                return True
    return False


def check_params_and_functions(
    masked: str,
    raw_text: str,
    filepath: str,
    issues: List[LintIssue],
    strict_arrays: bool,
) -> None:
    """Checks PS7-004 ($Args/$Input), PS7-005 (Mandatory empty collections & Write-Log), and PS7-007 (return , + @())."""
    line_starts = [0]
    for idx, ch in enumerate(masked):
        if ch == "\n":
            line_starts.append(idx + 1)

    def offset_to_line(off: int) -> int:
        lo, hi = 0, len(line_starts) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if line_starts[mid] <= off:
                lo = mid + 1
            else:
                hi = mid - 1
        return hi + 1

    for m_param in re.finditer(r"(?i)\bparam\s*\(", masked):
        open_p = masked.find("(", m_param.start())
        close_p = find_matching_paren(masked, open_p, "(", ")")
        if close_p == -1:
            continue

        before_base = max(0, m_param.start() - 240)
        before_param = masked[before_base : m_param.start()]
        fn_matches = list(re.finditer(r"(?i)\bfunction\s+([A-Za-z_][A-Za-z0-9_-]*)\s*(\{)[^{}]*$", before_param))
        enclosing_fn = fn_matches[-1].group(1) if fn_matches else ""
        if fn_matches:
            fn_brace_open = before_base + fn_matches[-1].start(2)
            fn_brace_close = find_matching_paren(masked, fn_brace_open, "{", "}")
            scope_body = masked[close_p + 1 : fn_brace_close] if fn_brace_close != -1 else masked[close_p + 1 :]
        else:
            scope_body = masked[close_p + 1 :]

        body = masked[open_p + 1 : close_p]
        for seg_off, seg in split_top_level_commas(body):
            if not seg.strip():
                continue
            blocks, var_info = parse_param_segment(seg)
            if not var_info:
                continue
            var_pos, pname = var_info
            abs_off = open_p + 1 + seg_off + var_pos
            pline = offset_to_line(abs_off)

            if pname.lower() in ("args", "input"):
                issues.append(
                    LintIssue(
                        filepath,
                        pline,
                        "PS7-004",
                        "ERROR",
                        f"Reserved automatic variable '${pname}' inside param(...); rename to $CmdArgs or $ArgumentList.",
                    )
                )
            has_mandatory = False
            has_allow_empty_col = False
            has_allow_empty_str = False
            type_blocks: List[str] = []

            for blk in blocks:
                blk_compact = re.sub(r"\s+", "", blk)
                if re.match(r"(?i)^Parameter\(", blk_compact):
                    if re.search(r"(?i)\bMandatory\b", blk) and not re.search(r"(?i)\bMandatory\s*=\s*\$false\b", blk):
                        has_mandatory = True
                elif re.match(r"(?i)^AllowEmptyCollection(?:\(\))?$", blk_compact):
                    has_allow_empty_col = True
                elif re.match(r"(?i)^AllowEmptyString(?:\(\))?$", blk_compact):
                    has_allow_empty_str = True
                elif not is_attribute_block(blk):
                    type_blocks.append(blk.strip())

            param_type = type_blocks[-1] if type_blocks else ""

            if enclosing_fn.lower() == "write-log" and pname.lower() == "message" and not has_allow_empty_str:
                issues.append(
                    LintIssue(
                        filepath,
                        pline,
                        "PS7-005",
                        "WARN",
                        "Write-Log parameter '$Message' is missing [AllowEmptyString()]; blank child-output lines can throw validation errors.",
                    )
                )

            raw_lines_all = raw_text.splitlines()
            raw_line_window = "\n".join(raw_lines_all[max(0, pline - 3) : min(len(raw_lines_all), pline + 1)])
            is_str_col = bool(param_type and STRING_COLLECTION_RE.match(param_type))
            if has_mandatory and not has_allow_empty_col and param_type:
                if "lint_ps7: require-nonempty" in raw_line_window:
                    continue
                str_hint = (
                    " Also add [AllowEmptyString()] if elements may be '' (e.g. CLI args)."
                    if is_str_col
                    else ""
                )
                if MUTABLE_COLLECTION_RE.match(param_type):
                    issues.append(
                        LintIssue(
                            filepath,
                            pline,
                            "PS7-005",
                            "ERROR",
                            f"[Parameter(Mandatory)] on mutable collection '[{param_type}]${pname}' rejects empty collections at bind time; add [AllowEmptyCollection()] or remove Mandatory.{str_hint}",
                        )
                    )
                elif TYPED_ARRAY_RE.match(param_type):
                    sev = "ERROR" if strict_arrays else "WARN"
                    issues.append(
                        LintIssue(
                            filepath,
                            pline,
                            "PS7-005",
                            sev,
                            f"[Parameter(Mandatory)] on array '[{param_type}]${pname}' lacks [AllowEmptyCollection()]; empty @() arguments will throw ParameterBindingValidationException.{str_hint}",
                        )
                    )

            if has_mandatory and has_allow_empty_col and not has_allow_empty_str and is_str_col:
                if ("lint_ps7: require-nonempty" in raw_line_window) or (
                    "lint_ps7: require-nonempty-string" in raw_line_window
                ):
                    continue
                if is_cli_arg_forwarded(scope_body, pname):
                    issues.append(
                        LintIssue(
                            filepath,
                            pline,
                            "PS7-005",
                            "ERROR",
                            f"[Parameter(Mandatory)][AllowEmptyCollection()] on CLI-forwarded string collection '[{param_type}]${pname}' lacks [AllowEmptyString()]; any '' element throws ParameterBindingValidationException.",
                        )
                    )
                else:
                    issues.append(
                        LintIssue(
                            filepath,
                            pline,
                            "PS7-005",
                            "WARN",
                            f"[Parameter(Mandatory)][AllowEmptyCollection()] on string collection '[{param_type}]${pname}' lacks [AllowEmptyString()]; any '' element throws ParameterBindingValidationException (add [AllowEmptyString()] or '# lint_ps7: require-nonempty-string').",
                        )
                    )

    unary_return_fns: Set[str] = set()
    for m_fn in re.finditer(r"(?i)\bfunction\s+([A-Za-z_][A-Za-z0-9_-]*)\s*\{", masked):
        fname = m_fn.group(1)
        brace_open = masked.find("{", m_fn.start())
        brace_close = find_matching_paren(masked, brace_open, "{", "}")
        if brace_close == -1:
            continue
        fn_body = masked[brace_open + 1 : brace_close]
        if re.search(r"(?i)\breturn\s*,", fn_body):
            unary_return_fns.add(fname)

    for fname in sorted(unary_return_fns):
        esc_fn = re.escape(fname)
        for m_call in re.finditer(rf"(?i)@\(\s*{esc_fn}\b", masked):
            cline = offset_to_line(m_call.start())
            issues.append(
                LintIssue(
                    filepath,
                    cline,
                    "PS7-007",
                    "ERROR",
                    f"Double-wrapped collection call '@({fname} ...)': function '{fname}' already returns a unary-comma wrapped array ('return ,...'), creating a nested 1-element object[] ('System.String[]').",
                )
            )


def check_code_hazards(masked: str, raw_text: str, filepath: str, issues: List[LintIssue]) -> None:
    """Checks PS7-002 braces, PS7-006 BinaryWriter/byte+, PS7-008 Join-Path drives, PS7-009 cmdlet sets, PS7-011 Runspace."""
    pairs = {")": "(", "}": "{", "]": "["}
    opens = set(pairs.values())
    stack: List[Tuple[str, int]] = []
    cur_line = 1
    for ch in masked:
        if ch == "\n":
            cur_line += 1
            continue
        if ch in opens:
            stack.append((ch, cur_line))
        elif ch in pairs:
            if not stack or stack[-1][0] != pairs[ch]:
                issues.append(
                    LintIssue(filepath, cur_line, "PS7-002", "ERROR", f"Unmatched closing delimiter '{ch}'.")
                )
                break
            stack.pop()
    if stack:
        top_ch, top_ln = stack[-1]
        issues.append(
            LintIssue(filepath, top_ln, "PS7-002", "ERROR", f"Unclosed delimiter '{top_ch}' opened on line {top_ln}.")
        )

    uses_binary_writer = bool(re.search(r"(?i)BinaryWriter", masked))
    masked_lines = masked.splitlines()
    raw_lines = raw_text.splitlines()

    non_c_drive_lit_re = re.compile(r"""['"][D-Zd-z]:\\['"]""")
    drive_loop_vars: Set[str] = set()
    for r_idx, r_ln in enumerate(raw_lines, 1):
        m_for = re.search(r"(?i)\bforeach\s*\(\s*\$([A-Za-z_][A-Za-z0-9_]*)\s+in\s+@\(([^)]*)\)", r_ln)
        if m_for and non_c_drive_lit_re.search(m_for.group(2)):
            drive_loop_vars.add(m_for.group(1).lower())

    for ln_no, m_ln in enumerate(masked_lines, 1):
        r_ln = raw_lines[ln_no - 1] if (ln_no - 1) < len(raw_lines) else m_ln

        if re.search(r"(?i)\+\s*\[byte\]", m_ln):
            issues.append(
                LintIssue(
                    filepath,
                    ln_no,
                    "PS7-006",
                    "ERROR",
                    "Array-widening '+ [byte]' widens byte[] to object[] (corrupting BinaryWriter.Write into 1-byte Write(bool)); pre-allocate [byte[]]::new($len + 1) + Array::Copy or use Python struct.pack.",
                )
            )

        if uses_binary_writer:
            for m_bw in re.finditer(r"(?i)(\$[A-Za-z_][A-Za-z0-9_]*bw[A-Za-z0-9_]*|\$bw|\$fbw)\.Write\s*\(([^)]*)\)", m_ln):
                arg_str = m_bw.group(2).strip()
                if "," not in arg_str and not re.match(
                    r"(?i)^\[(?:byte|sbyte|int16|uint16|int|int32|uint32|int64|uint64|single|float|double|char|bool)\]",
                    arg_str,
                ):
                    issues.append(
                        LintIssue(
                            filepath,
                            ln_no,
                            "PS7-006",
                            "ERROR",
                            f"Ambiguous 1-argument BinaryWriter '{m_bw.group(1)}.Write({arg_str})': pass 3-arg Write($buf, 0, $buf.Length) for byte[] or an explicit primitive cast (e.g. [uint32]$v).",
                        )
                    )

        if re.search(r"(?i)\bJoin-Path\b", m_ln):
            if re.search(r"""(?i)\bJoin-Path\s+(?:-Path\s+|-LiteralPath\s+)?['"][D-Zd-z]:\\""", r_ln):
                issues.append(
                    LintIssue(
                        filepath,
                        ln_no,
                        "PS7-008",
                        "ERROR",
                        "Join-Path on hardcoded non-C: drive letter queries PSDrive and throws DriveNotFoundException when unmounted; check [System.IO.DriveInfo]::GetDrives() and use [System.IO.Path]::Combine.",
                    )
                )
            for dvar in drive_loop_vars:
                if re.search(rf"(?i)\bJoin-Path\s+\${re.escape(dvar)}\b", m_ln):
                    issues.append(
                        LintIssue(
                            filepath,
                            ln_no,
                            "PS7-008",
                            "ERROR",
                            f"Join-Path on unverified drive-root loop variable '${dvar}' throws DriveNotFoundException before Test-Path; enumerate [System.IO.DriveInfo]::GetDrives() + [System.IO.Path]::Combine.",
                        )
                    )

        if re.search(r"(?i)\bSplit-Path\b", m_ln):
            if re.search(r"(?i)-LiteralPath\b", m_ln) and re.search(r"(?i)-Parent\b", m_ln):
                issues.append(
                    LintIssue(
                        filepath,
                        ln_no,
                        "PS7-009",
                        "ERROR",
                        "Split-Path cannot combine -LiteralPath and -Parent in PowerShell 7; use [System.IO.Path]::GetDirectoryName($p).",
                    )
                )

        if re.search(r"""(?i)-LiteralPath\s+['"][^'"]*\*[^'"]*['"]""", r_ln):
            issues.append(
                LintIssue(
                    filepath,
                    ln_no,
                    "PS7-009",
                    "ERROR",
                    "Wildcard '*' passed to -LiteralPath (which treats '*' literally); use -Path/-Filter or Get-ChildItem -LiteralPath $dir.",
                )
            )

        if re.search(r"(?i)\bRegister-ScheduledTask\b", m_ln):
            if re.search(r"(?i)-Principal\b", m_ln) and re.search(r"(?i)-(?:Action|Trigger|Settings)\b", m_ln):
                issues.append(
                    LintIssue(
                        filepath,
                        ln_no,
                        "PS7-009",
                        "ERROR",
                        "Register-ScheduledTask parameter-set conflict (-Principal with -Action/-Trigger); build $t = New-ScheduledTask ... and pass -InputObject $t.",
                    )
                )

        m_evt = re.search(r"\b(add_OutputDataReceived|add_ErrorDataReceived|DataReceivedEventHandler)\b", m_ln)
        if m_evt:
            issues.append(
                LintIssue(
                    filepath,
                    ln_no,
                    "PS7-011",
                    "ERROR",
                    f"Banned .NET Process threadpool event '{m_evt.group(1)}' crashes pwsh with no Runspace; use main-thread StandardOutput.ReadLineAsync() polling.",
                )
            )


PY_HERE_VAR_RE = re.compile(
    r"(?i)\$(?:py(?:thon)?(?:$|_[A-Za-z0-9_]+|(?:Code|Script|Source|Helper|Body|Src|Main|Patch|"
    r"Materializer|Verifier|Probe|Runner|Check|Test)[A-Za-z0-9_]*)|embeddedPy[A-Za-z0-9_]*)\s*=\s*$"
)
PY_DASH_C_PREFIX_RE = re.compile(
    r"(?i)(?:python3?(?:[.]exe)?|\$(?:py(?:thon)?[A-Za-z0-9_]*))\b[^\r\n]*\s-c\s+$"
)
PY_B64_VAR_RE = re.compile(
    r"(?i)\$(py(?:thon)?[A-Za-z0-9_]*B64|b64Py(?:thon)?[A-Za-z0-9_]*)\s*=\s*$"
)
PY_SHEBANG_RE = re.compile(r"^#!\s*/usr/bin/(?:env\s+)?python3?\b")


def _compile_embedded_python(py_src: str, label: str) -> Optional[Tuple[int, str]]:
    """Compiles embedded Python and promotes invalid-escape warnings (3.11..3.14+) to errors."""
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always", SyntaxWarning)
        warnings.simplefilter("always", DeprecationWarning)
        try:
            compile(py_src, label, "exec")
        except SyntaxError as exc:
            return (exc.lineno or 1, f"{exc.__class__.__name__}: {exc.msg}")
    for w in caught:
        if issubclass(w.category, (SyntaxWarning, DeprecationWarning)) and (
            "invalid escape sequence" in str(w.message)
        ):
            return (w.lineno or 1, f"SyntaxWarning: {w.message}")
    return None


def check_embedded_python(
    tokens: List[Token],
    raw_text: str,
    filepath: str,
    issues: List[LintIssue],
) -> None:
    """PS7-012: Unconditionally AST-checks embedded Python here-strings and $py*B64 payloads."""
    raw_lines = raw_text.splitlines()
    for tok in tokens:
        if tok.kind not in ("HERE_SQ", "HERE_DQ", "SQ_STR", "DQ_STR"):
            continue
        line_idx = tok.line - 1
        prefix = raw_lines[line_idx][: tok.col] if 0 <= line_idx < len(raw_lines) else ""
        opt_window = "\n".join(raw_lines[max(0, line_idx - 1) : min(len(raw_lines), line_idx + 1)])
        if "lint_ps7: ignore-embedded-python" in opt_window:
            continue

        m_b64 = PY_B64_VAR_RE.search(prefix)
        if m_b64:
            var_name = m_b64[1]
            inner = tok.text[2:-2] if tok.kind in ("HERE_SQ", "HERE_DQ") else tok.text[1:-1]
            if tok.kind == "SQ_STR":
                inner = inner.replace("''", "'")
            compact = re.sub(r"\s+", "", inner)
            try:
                decoded_bytes = base64.b64decode(compact, validate=True)
                py_src = decoded_bytes.decode("utf-8")
            except (binascii.Error, ValueError, UnicodeDecodeError) as exc:
                issues.append(
                    LintIssue(
                        filepath,
                        tok.line,
                        "PS7-012",
                        "ERROR",
                        f"Embedded Python Base64 variable '${var_name}' failed UTF-8 Base64 decode: {exc}",
                    )
                )
                continue
            for b_idx, b_val in enumerate(decoded_bytes):
                if (b_val < 0x20 and b_val not in (0x09, 0x0A, 0x0D)) or b_val == 0x7F:
                    py_ln = decoded_bytes[:b_idx].count(b"\n") + 1
                    issues.append(
                        LintIssue(
                            filepath,
                            tok.line,
                            "PS7-012",
                            "ERROR",
                            f"Decoded '${var_name}' contains disallowed control byte 0x{b_val:02X} at Python line {py_ln}.",
                        )
                    )
                    break
            comp_err = _compile_embedded_python(py_src, f"<${var_name}>")
            if comp_err is not None:
                py_ln, err_msg = comp_err
                issues.append(
                    LintIssue(
                        filepath,
                        tok.line,
                        "PS7-012",
                        "ERROR",
                        f"Embedded Python in '${var_name}' failed static compile at Python line {py_ln} ({err_msg}).",
                    )
                )
            continue

        if tok.kind not in ("HERE_SQ", "HERE_DQ"):
            continue
        body = re.sub(r"(?:\r?\n)?['\"]@$", "", re.sub(r"^@['\"]\r?\n", "", tok.text))
        first_nonempty = next((ln.strip() for ln in body.splitlines() if ln.strip()), "")
        is_py_here = bool(
            PY_HERE_VAR_RE.search(prefix)
            or PY_DASH_C_PREFIX_RE.search(prefix)
            or (tok.kind == "HERE_SQ" and PY_SHEBANG_RE.match(first_nonempty))
        )
        if not is_py_here:
            continue
        if tok.kind == "HERE_DQ":
            issues.append(
                LintIssue(
                    filepath,
                    tok.line,
                    "PS7-012",
                    "ERROR",
                    "Expandable @\"...\"@ here-string used for embedded Python expands PowerShell '$var' and backticks; use @'...'@ or $pyCodeB64.",
                )
            )
            continue
        comp_err = _compile_embedded_python(body, "<embedded_python_herestring>")
        if comp_err is not None:
            py_ln, err_msg = comp_err
            issues.append(
                LintIssue(
                    filepath,
                    tok.line + py_ln,
                    "PS7-012",
                    "ERROR",
                    f"Embedded Python here-string failed static compile at Python line {py_ln} ({err_msg}).",
                )
            )


def lint_file(filepath: str, strict_arrays: bool = False) -> List[LintIssue]:
    issues: List[LintIssue] = []
    with open(filepath, "rb") as fh:
        raw_bytes = fh.read()

    # PS7-001: UTF-8 BOM, pure printable 7-bit ASCII (zero C0 control bytes outside TAB/LF/CR, zero >= 0x7F), and CRLF
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        issues.append(
            LintIssue(filepath, 1, "PS7-001", "ERROR", "File starts with UTF-8 BOM; .ps1 files must be pure 7-bit ASCII without BOM.")
        )
    for idx, b in enumerate(raw_bytes):
        if b > 127:
            ln = raw_bytes[:idx].count(b"\n") + 1
            issues.append(
                LintIssue(filepath, ln, "PS7-001", "ERROR", f"Non-ASCII byte 0x{b:02X} at offset {idx}; .ps1 files must stay pure 7-bit ASCII.")
            )
            break
        if (b < 0x20 and b not in (0x09, 0x0A, 0x0D)) or b == 0x7F:
            ln = raw_bytes[:idx].count(b"\n") + 1
            issues.append(
                LintIssue(
                    filepath,
                    ln,
                    "PS7-001",
                    "ERROR",
                    f"Disallowed ASCII control byte 0x{b:02X} at offset {idx}; only TAB (0x09), LF (0x0A), and CR (0x0D) are permitted.",
                )
            )
            break

    cur_line = 1
    for idx, b in enumerate(raw_bytes):
        if b == 10:
            if idx == 0 or raw_bytes[idx - 1] != 13:
                issues.append(
                    LintIssue(filepath, cur_line, "PS7-001", "ERROR", "Bare LF newline detected; PowerShell scripts must use Windows CRLF.")
                )
                break
            cur_line += 1

    raw_text = raw_bytes.decode("ascii", errors="replace")
    tokens, masked = tokenize_ps7(raw_text, filepath, issues)
    check_expandable_strings(tokens, filepath, issues)
    check_embedded_python(tokens, raw_text, filepath, issues)
    check_params_and_functions(masked, raw_text, filepath, issues, strict_arrays=strict_arrays)
    check_code_hazards(masked, raw_text, filepath, issues)
    return issues


def collect_targets(paths: List[str]) -> Tuple[List[str], List[str]]:
    files: List[str] = []
    missing: List[str] = []
    exts = (".ps1", ".psm1", ".psd1")
    for p in paths:
        if not os.path.exists(p):
            missing.append(p)
            continue
        if os.path.isdir(p):
            for fn in sorted(os.listdir(p)):
                if fn.lower().endswith(exts):
                    full = os.path.join(p, fn)
                    if os.path.isfile(full):
                        files.append(os.path.abspath(full))
        else:
            files.append(os.path.abspath(p))
    return files, missing


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Deterministic pre-flight static analyzer for PowerShell 7 scripts.")
    ap.add_argument("paths", nargs="+", help="One or more .ps1/.psm1/.psd1 files or directories.")
    ap.add_argument(
        "--strict-arrays",
        action="store_true",
        help="Treat [Parameter(Mandatory)] typed arrays ([T[]]) missing [AllowEmptyCollection()] as ERROR instead of WARN.",
    )
    ap.add_argument("--quiet", action="store_true", help="Suppress [LINT-PASS] stdout banner when clean.")
    args = ap.parse_args(argv)

    targets, missing = collect_targets(args.paths)
    if missing:
        for m in missing:
            print(f"[LINT-FAIL] Path not found: {m}", file=sys.stderr)
        return 1
    if not targets:
        print("[LINT-FAIL] No PowerShell files matched for analysis.", file=sys.stderr)
        return 1

    all_errors: List[LintIssue] = []
    all_warns: List[LintIssue] = []
    for fp in targets:
        for iss in lint_file(fp, strict_arrays=args.strict_arrays):
            if iss.severity == "ERROR":
                all_errors.append(iss)
            else:
                all_warns.append(iss)

    for w in all_warns:
        fn = os.path.basename(w.path)
        print(f"[LINT-WARN] [{fn}:{w.line}] ({w.code}) {w.message}", file=sys.stderr)

    if all_errors:
        for err in all_errors:
            fn = os.path.basename(err.path)
            print(f"[LINT-FAIL] [{fn}:{err.line}] ({err.code}) {err.message}", file=sys.stderr)
        print(
            f"PowerShell 7 static lint failed with {len(all_errors)} error(s) and {len(all_warns)} warning(s) across {len(targets)} file(s).",
            file=sys.stderr,
        )
        return 1

    if not args.quiet:
        print(
            f"[LINT-PASS] Verified {len(targets)} PowerShell 7 script(s): pure 7-bit ASCII, CRLF, balanced delimiters, 0 runtime trap errors ({len(all_warns)} warning(s))."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
