#!/usr/bin/env python3
"""
Exact 1-indexed line indexer, searcher, and SKILL.md verifier for workplace-success.

Usage:
  python3 scripts/index_lines.py                  # Print book structures + all 213 unit ranges
  python3 scripts/index_lines.py --json           # Dump full index as JSON
  python3 scripts/index_lines.py --query <kw>     # Search units by keyword(s), returns exact file:Lstart-Lend
  python3 scripts/index_lines.py --verify         # Strictly verify every Lstart-Lend, CJK=0, & size limits
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Set, Tuple

SKILL_DIR = Path(__file__).resolve().parent.parent
REFS_DIR = SKILL_DIR / "references"
SKILL_MD = SKILL_DIR / "SKILL.md"

MAX_BYTES = 44000
MAX_LINES = 780
EXPECTED_BOOKS = 12
EXPECTED_UNITS = 213

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")

SCENARIO_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Meetings", re.compile(r"\bMeetings?\b", re.I)),
    ("Reporting", re.compile(r"\bReporting\b", re.I)),
    ("Daily Work", re.compile(r"\bDaily Work\b", re.I)),
    ("Conflict/Battle", re.compile(r"\bConflict\s*/\s*Battle\b|\bConflict\b|\bBattle\b", re.I)),
    ("Collaboration", re.compile(r"\bCollaboration\b", re.I)),
    ("Business Launch", re.compile(r"\bBusiness Launch\b", re.I)),
    ("Onboarding/Parachute", re.compile(r"\bOnboarding\s*/\s*Parachute\b|\bOnboarding\b|\bParachute\b", re.I)),
]

# Per-book rules identifying the exact 213 core chapters/units inside Section 3 / III
UNIT_RULES: Dict[str, Callable[[int, str], bool]] = {
    "01_how_to_win_friends.md": lambda lvl, txt: lvl == 4 and txt.startswith("Chapter "),
    "02_think_and_grow_rich.md": lambda lvl, txt: lvl == 3
    and (txt.startswith("Original Prefaces") or txt.startswith("Chapter ")),
    "03_greatest_salesman.md": lambda lvl, txt: lvl == 4 and txt.startswith("Chapter "),
    "04_effective_executive.md": lambda lvl, txt: lvl == 3 and txt.startswith("Chapter "),
    "05_seven_habits.md": lambda lvl, txt: lvl == 4
    and (txt.startswith("Chapter ") or txt.startswith("Appendix ")),
    "06_influence.md": lambda lvl, txt: lvl == 3 and txt.startswith("Chapter "),
    "07_mindset.md": lambda lvl, txt: lvl == 3 and txt.startswith("Chapter "),
    "08_deep_work.md": lambda lvl, txt: lvl == 3
    and (
        txt.startswith("Introduction")
        or txt.startswith("Chapter ")
        or txt.startswith("Rule #")
        or txt.startswith("Conclusion")
    ),
    "09_atomic_habits.md": lambda lvl, txt: (
        lvl == 3 and (txt.startswith("Introduction") or txt.startswith("Conclusion"))
    )
    or (lvl == 4 and txt.startswith("Chapter ")),
    "10_lean_in.md": lambda lvl, txt: lvl == 3
    and (txt.startswith("Introduction") or txt.startswith("Chapter ")),
    "11_principles.md": lambda lvl, txt: (
        lvl == 4 and (txt.startswith("Part I, Chapter") or txt.startswith("Part II, Chapter"))
    )
    or (lvl == 5 and txt.startswith("Work Principle ")),
    "12_naval_almanack.md": lambda lvl, txt: (lvl == 3 and txt.startswith("[Front Matter]"))
    or (lvl == 4 and (bool(re.match(r"^\d+\.\d+\s+", txt)) or txt.startswith("Appendix "))),
}


def parse_headings(lines: List[str]) -> List[Tuple[int, int, str]]:
    """Return list of (1-indexed line_no, heading_level, heading_text)."""
    result: List[Tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            result.append((idx + 1, len(m.group(1)), m.group(2).strip()))
    return result


def last_content_line(lines: List[str], start_line: int, end_line_incl: int) -> int:
    """Trim trailing blank lines and horizontal rule separators ('---')."""
    i = end_line_incl
    while i >= start_line:
        s = lines[i - 1].strip()
        if s != "" and s != "---":
            return i
        i -= 1
    return start_line


def heading_span(
    lines: List[str], headings: List[Tuple[int, int, str]], h_idx: int
) -> Tuple[int, int]:
    """Compute exact 1-indexed (start, end) of headings[h_idx] using Markdown hierarchy."""
    start_line, level, _ = headings[h_idx]
    end_bound = len(lines)
    for j in range(h_idx + 1, len(headings)):
        if headings[j][1] <= level:
            end_bound = headings[j][0] - 1
            break
    return start_line, last_content_line(lines, start_line, end_bound)


def extract_unit_meta(unit_lines: List[str]) -> Dict[str, str]:
    """Extract standardized English scenario tags and core methodology framework name."""
    scenes: List[str] = []
    sc_block: List[str] = []
    capturing = False
    for l in unit_lines:
        if "Primary Scenarios" in l:
            capturing = True
            sc_block.append(l)
            continue
        if capturing:
            if "Power Angle" in l or re.match(r"^####\s+3\.", l):
                break
            sc_block.append(l)

    sc_text = "\n".join(sc_block)
    # Prefer tags in backticks, brackets, or bold sub-bullet labels
    tag_tokens = re.findall(r"`([^`]+)`|\[([^\]]+)\]|\*\*([^*:]+):\*\*", sc_text)
    tag_str = " ".join(t for grp in tag_tokens for t in grp if t)
    if not tag_str:
        tag_str = sc_block[0] if sc_block else ""
    for label, pat in SCENARIO_PATTERNS:
        if pat.search(tag_str):
            scenes.append(label)
    if not scenes and sc_text:
        for label, pat in SCENARIO_PATTERNS:
            if pat.search(sc_text):
                scenes.append(label)

    # Extract methodology framework name
    framework = ""
    fw_re = re.compile(
        r"(?:Operational Framework|Methodology Framework|Actionable Framework|Framework)\s*[*_`]*\s*:\s*(.+)$",
        re.I,
    )
    for l in unit_lines:
        m = fw_re.search(l)
        if m:
            framework = m.group(1).strip()
            break
    if not framework:
        for i, l in enumerate(unit_lines):
            if "Actionable Playbook" in l:
                for nxt in unit_lines[i + 1 : i + 5]:
                    if nxt.strip():
                        framework = nxt.strip()
                        break
                break
    framework = re.sub(r"[*`]", "", framework).strip()
    return {
        "scenes": "/".join(scenes),
        "framework_raw": framework[:160],
    }


def scan_readme() -> Dict[str, Any]:
    path = REFS_DIR / "README.md"
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}")
    lines = path.read_text(encoding="utf-8").splitlines()
    headings = parse_headings(lines)
    sections = []
    valid_spans: Dict[Tuple[int, int], str] = {}
    for idx, (ln, lvl, txt) in enumerate(headings):
        s, e = heading_span(lines, headings, idx)
        valid_spans[(s, e)] = txt
        if lvl in (1, 2, 3):
            sections.append({"level": lvl, "title": txt, "start": s, "end": e})
    return {
        "rel_path": "references/README.md",
        "total_lines": len(lines),
        "sections": sections,
        "valid_spans": valid_spans,
    }


def scan_book(path: Path) -> Dict[str, Any]:
    rel_path = f"references/{path.relative_to(REFS_DIR).as_posix()}"
    lines = path.read_text(encoding="utf-8").splitlines()
    headings = parse_headings(lines)
    valid_spans: Dict[Tuple[int, int], str] = {}
    for idx, (ln, lvl, txt) in enumerate(headings):
        s, e = heading_span(lines, headings, idx)
        valid_spans[(s, e)] = txt

    def find_h2_idx(pred: Callable[[str], bool]) -> Optional[int]:
        for idx, (_, lvl, txt) in enumerate(headings):
            if lvl == 2 and pred(txt):
                return idx
        return None

    idx_profile = find_h2_idx(lambda t: "Book Profile" in t)
    idx_toc = find_h2_idx(lambda t: "Table of Contents" in t)
    idx_body = find_h2_idx(lambda t: t.startswith(("3.", "III.")))
    idx_matrix = find_h2_idx(lambda t: "7-Scenario" in t)
    idx_sec4 = find_h2_idx(lambda t: t.startswith(("4.", "IV.")))

    assert (
        idx_profile is not None
        and idx_toc is not None
        and idx_body is not None
        and idx_matrix is not None
    ), f"Structural heading missing in {rel_path}"

    profile_span = heading_span(lines, headings, idx_profile)
    toc_span = heading_span(lines, headings, idx_toc)

    body_start_line = headings[idx_body][0]
    body_next_h2_line = headings[idx_sec4][0] if idx_sec4 is not None else headings[idx_matrix][0]
    body_end_line = last_content_line(lines, body_start_line, body_next_h2_line - 1)
    body_span = (body_start_line, body_end_line)
    valid_spans[body_span] = headings[idx_body][2]

    matrix_span = heading_span(lines, headings, idx_matrix)

    extras: List[Dict[str, Any]] = []
    for idx, (ln, lvl, txt) in enumerate(headings):
        if idx in (idx_profile, idx_toc, idx_body, idx_matrix):
            continue
        if (lvl == 2 and ln >= body_next_h2_line) or (
            lvl == 3 and ("Appendix:" in txt or "Appendix &" in txt)
        ):
            s, e = heading_span(lines, headings, idx)
            extras.append({"title": txt, "start": s, "end": e})

    rule = UNIT_RULES[path.name]
    units: List[Dict[str, Any]] = []
    for idx, (ln, lvl, txt) in enumerate(headings):
        if body_start_line < ln < body_next_h2_line and rule(lvl, txt):
            s, e = heading_span(lines, headings, idx)
            meta = extract_unit_meta(lines[s - 1 : e])
            units.append(
                {
                    "book_file": rel_path,
                    "title": txt,
                    "start": s,
                    "end": e,
                    "scenes": meta["scenes"],
                    "framework_raw": meta["framework_raw"],
                }
            )

    raw_title = headings[0][2] if headings else path.stem
    clean_title = re.sub(r"[*]", "", raw_title).split("—")[0].split(" - ")[0].strip()
    return {
        "rel_path": rel_path,
        "filename": path.name,
        "title": clean_title,
        "total_lines": len(lines),
        "structure": {
            "profile": {"start": profile_span[0], "end": profile_span[1], "title": headings[idx_profile][2]},
            "toc": {"start": toc_span[0], "end": toc_span[1], "title": headings[idx_toc][2]},
            "body": {"start": body_span[0], "end": body_span[1], "title": headings[idx_body][2]},
            "matrix": {"start": matrix_span[0], "end": matrix_span[1], "title": headings[idx_matrix][2]},
            "extras": extras,
        },
        "unit_count": len(units),
        "units": units,
        "valid_spans": valid_spans,
    }


def scan_all() -> Tuple[Dict[str, Any], List[Dict[str, Any]], Dict[str, Dict[Tuple[int, int], str]]]:
    readme = scan_readme()
    book_paths = sorted(REFS_DIR.glob("stage*/*.md"))
    books = [scan_book(p) for p in book_paths]
    all_valid: Dict[str, Dict[Tuple[int, int], str]] = {readme["rel_path"]: readme["valid_spans"]}
    for b in books:
        all_valid[b["rel_path"]] = b["valid_spans"]
    return readme, books, all_valid


def cmd_dump(as_json: bool = False) -> int:
    readme, books, _ = scan_all()
    total_units = sum(b["unit_count"] for b in books)
    if as_json:
        out = {
            "total_books": len(books),
            "total_units": total_units,
            "readme": {k: v for k, v in readme.items() if k != "valid_spans"},
            "books": [{k: v for k, v in b.items() if k != "valid_spans"} for b in books],
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    print(f"README: {readme['rel_path']} ({readme['total_lines']} lines)")
    for s in readme["sections"]:
        if s["level"] in (2, 3):
            indent = "  " if s["level"] == 2 else "    "
            print(f"{indent}L{s['start']}-L{s['end']}  {s['title']}")

    print(f"\nBOOKS: {len(books)} books, {total_units} core units")
    for b in books:
        st = b["structure"]
        ex = ", ".join(f"{e['title'][:26]}=L{e['start']}-L{e['end']}" for e in st["extras"])
        print(
            f"\n[{b['rel_path']}] total={b['total_lines']} units={b['unit_count']} | "
            f"Profile=L{st['profile']['start']}-L{st['profile']['end']} "
            f"TOC=L{st['toc']['start']}-L{st['toc']['end']} "
            f"Body=L{st['body']['start']}-L{st['body']['end']} "
            f"Matrix=L{st['matrix']['start']}-L{st['matrix']['end']}"
            + (f" | Extra: {ex}" if ex else "")
        )
        for i, u in enumerate(b["units"], 1):
            print(f"  {i:02d}. L{u['start']}-L{u['end']} | {u['title']} | [{u['scenes']}] | {u['framework_raw'][:70]}")
    return 0


def cmd_query(query: str, limit: int = 15) -> int:
    _, books, _ = scan_all()
    terms = [t.strip().lower() for t in re.split(r"[\s,/]+", query) if t.strip()]
    if not terms:
        print("Empty query.", file=sys.stderr)
        return 2

    hits: List[Tuple[int, str, Dict[str, Any], str]] = []
    for b in books:
        lines = (SKILL_DIR / b["rel_path"]).read_text(encoding="utf-8").splitlines()
        book_label = b["title"]
        for u in b["units"]:
            body = "\n".join(lines[u["start"] - 1 : u["end"]])
            title_l = u["title"].lower()
            fw_l = u["framework_raw"].lower()
            body_l = body.lower()
            if all(t in title_l or t in body_l or t in book_label.lower() for t in terms):
                score = 0
                for t in terms:
                    if t in title_l:
                        score += 10
                    if t in fw_l:
                        score += 6
                    score += min(body_l.count(t), 5)
                snippet = ""
                for l in lines[u["start"] - 1 : u["end"]]:
                    ll = l.lower()
                    if any(t in ll for t in terms) and not l.startswith("#"):
                        snippet = re.sub(r"[*`]", "", l.strip())[:110]
                        break
                hits.append((score, book_label, u, snippet))

    hits.sort(key=lambda x: (-x[0], x[2]["book_file"], x[2]["start"]))
    print(f"Query: {query!r} -> {len(hits)} matched units (showing top {min(limit, len(hits))}):\n")
    for score, book_label, u, snippet in hits[:limit]:
        print(f"- {u['book_file']}:L{u['start']}-L{u['end']}  [{book_label}] {u['title']}")
        if u["scenes"] or u["framework_raw"]:
            print(f"    Scenarios: {u['scenes'] or '-'} | Framework: {u['framework_raw'][:85]}")
        if snippet:
            print(f"    Match: {snippet}")
    return 0


def cmd_verify() -> int:
    if not SKILL_MD.exists():
        print(f"ERROR: {SKILL_MD} does not exist.", file=sys.stderr)
        return 1

    readme, books, all_valid = scan_all()
    errors: List[str] = []

    if len(books) != EXPECTED_BOOKS:
        errors.append(f"Expected {EXPECTED_BOOKS} books in references/, found {len(books)}")
    total_units = sum(b["unit_count"] for b in books)
    if total_units != EXPECTED_UNITS:
        errors.append(f"Expected {EXPECTED_UNITS} units across 12 books, found {total_units}")

    raw_bytes = SKILL_MD.read_bytes()
    text = raw_bytes.decode("utf-8")
    lines = text.splitlines()
    byte_count = len(raw_bytes)
    line_count = len(lines)

    if byte_count >= MAX_BYTES:
        errors.append(f"SKILL.md byte size {byte_count} >= limit {MAX_BYTES}")
    if line_count >= MAX_LINES:
        errors.append(f"SKILL.md line count {line_count} >= limit {MAX_LINES}")

    # Enforce CJK=0 across SKILL.md, README.md, and all 12 reference books
    cjk_files = [SKILL_MD, REFS_DIR / "README.md"] + sorted(REFS_DIR.glob("stage*/*.md"))
    total_cjk = 0
    for fpath in cjk_files:
        content = fpath.read_text(encoding="utf-8")
        hits = CJK_RE.findall(content)
        if hits:
            total_cjk += len(hits)
            errors.append(
                f"CJK/Fullwidth leak in {fpath.relative_to(SKILL_DIR)}: {len(hits)} chars (sample: {''.join(hits[:10])!r})"
            )

    # Verify YAML frontmatter
    if not text.startswith("---\n"):
        errors.append("SKILL.md missing YAML frontmatter header")
    else:
        fm_end = text.find("\n---\n", 4)
        if fm_end == -1:
            errors.append("SKILL.md YAML frontmatter not closed with ---")
        else:
            fm = text[4:fm_end]
            if not re.search(r"^name:\s*workplace-success\s*$", fm, re.M):
                errors.append("Frontmatter missing exact 'name: workplace-success'")
            if not re.search(r"^description:\s*\S+", fm, re.M):
                errors.append("Frontmatter missing 'description'")

    explicit_pat = re.compile(r"(references/[A-Za-z0-9_./-]+\.md):L(\d+)-L(\d+)")
    path_pat = re.compile(r"(references/[A-Za-z0-9_./-]+\.md)")
    range_pat = re.compile(r"\bL(\d+)-L(\d+)\b")

    checked_explicit = 0
    checked_contextual = 0
    in_block_c = False
    current_book_c: Optional[str] = None
    indexed_units_in_c: Dict[str, Set[Tuple[int, int]]] = {b["rel_path"]: set() for b in books}

    for lineno, line in enumerate(lines, 1):
        if re.match(r"^##\s+.*Block\s*C\b", line):
            in_block_c = True
            current_book_c = None
        elif in_block_c and line.startswith("## ") and "Block C" not in line:
            in_block_c = False
            current_book_c = None

        explicit_spans_on_line: Set[Tuple[int, int]] = set()
        for m in explicit_pat.finditer(line):
            rel, s_str, e_str = m.group(1), m.group(2), m.group(3)
            s, e = int(s_str), int(e_str)
            explicit_spans_on_line.add((m.start(2) - 1, m.end(3)))
            checked_explicit += 1
            if rel not in all_valid:
                errors.append(f"SKILL.md:{lineno}: unknown reference file {rel}")
            elif (s, e) not in all_valid[rel]:
                ref_lines = (SKILL_DIR / rel).read_text(encoding="utf-8").splitlines()
                start_txt = ref_lines[s - 1][:60] if 1 <= s <= len(ref_lines) else "<OOB>"
                end_txt = ref_lines[e - 1][:60] if 1 <= e <= len(ref_lines) else "<OOB>"
                expected = [k for k in all_valid[rel] if k[0] == s]
                hint = f" (start L{s} expects L{expected[0][0]}-L{expected[0][1]})" if expected else ""
                errors.append(
                    f"SKILL.md:{lineno}: INVALID range {rel}:L{s}-L{e}{hint} | start={start_txt!r} | end={end_txt!r}"
                )

        if in_block_c:
            pm = path_pat.search(line)
            if pm and line.lstrip().startswith("#"):
                current_book_c = pm.group(1)
                if current_book_c not in all_valid:
                    errors.append(f"SKILL.md:{lineno}: unknown Block C book path {current_book_c}")
            elif current_book_c:
                for rm in range_pat.finditer(line):
                    if (rm.start(), rm.end()) in explicit_spans_on_line:
                        continue
                    s, e = int(rm.group(1)), int(rm.group(2))
                    checked_contextual += 1
                    if (s, e) not in all_valid[current_book_c]:
                        expected = [k for k in all_valid[current_book_c] if k[0] == s]
                        hint = f" (expects L{expected[0][0]}-L{expected[0][1]})" if expected else ""
                        errors.append(
                            f"SKILL.md:{lineno}: INVALID Block C range {current_book_c}:L{s}-L{e}{hint}"
                        )
                    else:
                        indexed_units_in_c[current_book_c].add((s, e))
        else:
            row_paths = list(dict.fromkeys(path_pat.findall(line)))
            if len(row_paths) == 1 and line.lstrip().startswith("|"):
                row_rel = row_paths[0]
                for rm in range_pat.finditer(line):
                    if (rm.start(), rm.end()) in explicit_spans_on_line:
                        continue
                    s, e = int(rm.group(1)), int(rm.group(2))
                    checked_contextual += 1
                    if row_rel not in all_valid:
                        errors.append(f"SKILL.md:{lineno}: unknown table row file {row_rel}")
                    elif (s, e) not in all_valid[row_rel]:
                        expected = [k for k in all_valid[row_rel] if k[0] == s]
                        hint = f" (expects L{expected[0][0]}-L{expected[0][1]})" if expected else ""
                        errors.append(
                            f"SKILL.md:{lineno}: INVALID Block A range {row_rel}:L{s}-L{e}{hint}"
                        )
            else:
                for rm in range_pat.finditer(line):
                    if (rm.start(), rm.end()) in explicit_spans_on_line:
                        continue
                    errors.append(
                        f"SKILL.md:{lineno}: UNATTACHED line range {rm.group(0)} (must use explicit path:L-L or Block A/C context)"
                    )

    covered_units = 0
    for b in books:
        rel = b["rel_path"]
        got = indexed_units_in_c.get(rel, set())
        for u in b["units"]:
            key = (u["start"], u["end"])
            if key in got:
                covered_units += 1
            else:
                errors.append(f"MISSING in Block C: {rel}:L{u['start']}-L{u['end']} ({u['title']})")

    print("=== workplace-success Verification Report ===")
    print(f"SKILL.md size     : {byte_count:,} bytes (limit < {MAX_BYTES:,}) | {line_count} lines (limit < {MAX_LINES})")
    print(f"Books / Units     : {len(books)}/{EXPECTED_BOOKS} books | {covered_units}/{EXPECTED_UNITS} units indexed in Block C")
    print(f"References checked: {checked_explicit} explicit (path:L-L) + {checked_contextual} contextual (Block A/C) = {checked_explicit + checked_contextual} total")
    print(f"CJK/Fullwidth leak: {total_cjk} chars across SKILL.md + README.md + 12 books")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for err in errors:
            print(f"  [FAIL] {err}")
        return 1

    print("\nALL CHECKS PASSED (100% exact line numbers, 213/213 units covered, CJK=0, size within budget).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Index, query, and verify workplace-success line ranges.")
    parser.add_argument("--json", action="store_true", help="Output full index as JSON")
    parser.add_argument("--verify", action="store_true", help="Verify SKILL.md line ranges, coverage, CJK=0, and size limits")
    parser.add_argument("--query", type=str, help="Search 213 units by keyword(s)")
    parser.add_argument("--limit", type=int, default=15, help="Max results for --query (default: 15)")
    args = parser.parse_args()

    if args.verify:
        return cmd_verify()
    if args.query:
        return cmd_query(args.query, limit=args.limit)
    return cmd_dump(as_json=args.json)


if __name__ == "__main__":
    sys.exit(main())
