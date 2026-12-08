#!/usr/bin/env python3
"""
Exact 1-indexed line indexer, searcher, and SKILL.md verifier for china-workplace-success.
Covers all 14 books (12 US workplace classics + 2 Chinese workplace classics = 253 units).

Usage:
  python3 scripts/index_lines.py                  # Dump README + all 14 books & 253 unit ranges
  python3 scripts/index_lines.py --dump           # Same as default: dump all 14 books & 253 units
  python3 scripts/index_lines.py --json           # Dump full 14-book index as JSON
  python3 scripts/index_lines.py --query <kw>     # Search 253 units by keyword(s), returns file:Lstart-Lend
  python3 scripts/index_lines.py --verify         # Strictly verify every Lstart-Lend (all 14 books + jump hints)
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

EXPECTED_US_BOOKS = 12
EXPECTED_CN_BOOKS = 2
EXPECTED_BOOKS = EXPECTED_US_BOOKS + EXPECTED_CN_BOOKS
EXPECTED_US_UNITS = 213
EXPECTED_CN_UNITS = 40
EXPECTED_UNITS = EXPECTED_US_UNITS + EXPECTED_CN_UNITS

# Read tool single-call ceiling (46,080 bytes / 800 lines); appended China blocks D-F must fit in 1 read_file
SINGLE_READ_MAX_BYTES = 46080
CHINA_BLOCK_MAX_BYTES = 44000
CHINA_BLOCK_MAX_LINES = 780

# Per-book rules identifying all 253 core chapters/units inside "## 三、..." .. "## 四、..."
UNIT_RULES: Dict[str, Callable[[int, str], bool]] = {
    # 12 US classics (stage1..stage4, 213 units)
    "01_how_to_win_friends.md": lambda lvl, txt: lvl == 4 and txt.startswith("第 "),
    "02_think_and_grow_rich.md": lambda lvl, txt: lvl == 3 and (txt.startswith("原版序言") or txt.startswith("第")),
    "03_greatest_salesman.md": lambda lvl, txt: lvl == 4 and txt.startswith("第 "),
    "04_effective_executive.md": lambda lvl, txt: lvl == 3 and txt.startswith("第"),
    "05_seven_habits.md": lambda lvl, txt: lvl == 4 and (txt.startswith("第") or txt.startswith("附录")),
    "06_influence.md": lambda lvl, txt: lvl == 3 and txt.startswith("第 "),
    "07_mindset.md": lambda lvl, txt: lvl == 3 and txt.startswith("第"),
    "08_deep_work.md": lambda lvl, txt: lvl == 3
    and (txt.startswith("前言") or txt.startswith("第") or txt.startswith("准则") or txt.startswith("结论")),
    "09_atomic_habits.md": lambda lvl, txt: (lvl == 3 and (txt.startswith("引言") or txt.startswith("结语")))
    or (lvl == 4 and txt.startswith("第")),
    "10_lean_in.md": lambda lvl, txt: lvl == 3 and (txt.startswith("导言") or txt.startswith("第")),
    "11_principles.md": lambda lvl, txt: (
        lvl == 4 and (txt.startswith("第一部分 第") or txt.startswith("第二部分 第"))
    )
    or (lvl == 5 and txt.startswith("工作原则 第")),
    "12_naval_almanack.md": lambda lvl, txt: (lvl == 3 and txt.startswith("【前置导读】"))
    or (lvl == 4 and (bool(re.match(r"^\d+\.\d+\s+", txt)) or txt.startswith("附录"))),
    # 2 Chinese classics (china/, 40 units)
    "13_chengshi.md": lambda lvl, txt: lvl == 4 and bool(re.match(r"^第\d+单元\b", txt)),
    "14_goutong_de_fangfa.md": lambda lvl, txt: lvl == 4 and bool(re.match(r"^第\s*\d+\s*章", txt)),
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
    """Extract core methodology name and scenario tags from a unit's body lines."""
    text = "\n".join(unit_lines)

    # Extract scenario tags cleanly from the "主要应用场景" section until "适用角度"
    scenes: List[str] = []
    scene_candidates = ["开会", "汇报", "日常", "battle", "Battle", "合作", "业务启动", "空降"]
    sc_block: List[str] = []
    capturing = False
    for l in unit_lines:
        if "主要应用场景" in l:
            capturing = True
            sc_block.append(l)
            continue
        if capturing:
            if "适用角度" in l or re.match(r"^####\s+3\.", l):
                break
            sc_block.append(l)
    sc_header = sc_block[0] if sc_block else ""
    tag_tokens = re.findall(r"【([^】]+)】|`([^`]+)`|\*\*([^*：:]+)[：:]\*\*", "\n".join(sc_block))
    tag_text = " ".join(t for grp in tag_tokens for t in grp if t)
    if not tag_text:
        tag_text = sc_header + " " + " ".join(l[:30] for l in sc_block[1:])
    for sc in scene_candidates:
        if sc in tag_text:
            norm = "battle" if sc.lower() == "battle" else sc
            if norm not in scenes:
                scenes.append(norm)

    # Extract methodology framework name
    framework = ""
    for i, l in enumerate(unit_lines):
        if "实操方法论框架" in l:
            m = re.search(r"实操方法论框架[*_`：: ]*(.+)$", l)
            if m:
                framework = m.group(1).strip()
            break
    if not framework:
        for i, l in enumerate(unit_lines):
            if "具体做法与实操方法论" in l:
                for nxt in unit_lines[i + 1 : i + 5]:
                    if nxt.strip():
                        framework = nxt.strip()
                        break
                break
    framework = re.sub(r"[*`]", "", framework).strip()
    return {
        "scenes": "/".join(scenes),
        "framework_raw": framework[:160],
        "preview": re.sub(r"\s+", " ", text)[:240],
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
    origin = "china" if path.parent.name == "china" else "us"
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

    idx_profile = find_h2_idx(lambda t: t.startswith("一、"))
    idx_toc = find_h2_idx(lambda t: t.startswith("二、"))
    idx_body = find_h2_idx(lambda t: t.startswith("三、"))
    idx_matrix = find_h2_idx(lambda t: "7" in t and "场景" in t)
    idx_sec4 = find_h2_idx(lambda t: t.startswith("四、"))

    assert idx_profile is not None and idx_toc is not None and idx_body is not None and idx_matrix is not None, (
        f"Structural heading missing in {rel_path}"
    )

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
            lvl == 3 and ("附：" in txt or "附录与系统整合" in txt)
        ):
            s, e = heading_span(lines, headings, idx)
            extras.append({"title": txt, "start": s, "end": e})

    if path.name not in UNIT_RULES:
        raise KeyError(f"No unit parsing rule defined for {path.name}")
    rule = UNIT_RULES[path.name]
    units: List[Dict[str, Any]] = []
    for idx, (ln, lvl, txt) in enumerate(headings):
        if body_start_line < ln < body_next_h2_line and rule(lvl, txt):
            s, e = heading_span(lines, headings, idx)
            meta = extract_unit_meta(lines[s - 1 : e])
            units.append(
                {
                    "book_file": rel_path,
                    "origin": origin,
                    "title": txt,
                    "start": s,
                    "end": e,
                    "scenes": meta["scenes"],
                    "framework_raw": meta["framework_raw"],
                }
            )

    book_title = headings[0][2] if headings else path.stem
    return {
        "rel_path": rel_path,
        "filename": path.name,
        "origin": origin,
        "title": book_title,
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


def book_sort_key(path: Path) -> Tuple[int, str]:
    m = re.match(r"^(\d+)_", path.name)
    return (int(m.group(1)) if m else 999, path.as_posix())


def scan_all() -> Tuple[Dict[str, Any], List[Dict[str, Any]], Dict[str, Dict[Tuple[int, int], str]]]:
    readme = scan_readme()
    book_paths = sorted(
        list(REFS_DIR.glob("stage*/*.md")) + list(REFS_DIR.glob("china/*.md")),
        key=book_sort_key,
    )
    books = [scan_book(p) for p in book_paths]
    all_valid: Dict[str, Dict[Tuple[int, int], str]] = {readme["rel_path"]: readme["valid_spans"]}
    for b in books:
        all_valid[b["rel_path"]] = b["valid_spans"]
    return readme, books, all_valid


def cmd_dump(as_json: bool = False) -> int:
    readme, books, _ = scan_all()
    total_units = sum(b["unit_count"] for b in books)
    us_books = [b for b in books if b["origin"] == "us"]
    cn_books = [b for b in books if b["origin"] == "china"]
    if as_json:
        out = {
            "total_books": len(books),
            "us_books": len(us_books),
            "china_books": len(cn_books),
            "total_units": total_units,
            "us_units": sum(b["unit_count"] for b in us_books),
            "china_units": sum(b["unit_count"] for b in cn_books),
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

    print(
        f"\nBOOKS: {len(books)} books ({len(us_books)} US + {len(cn_books)} China), "
        f"{total_units} core units ({sum(b['unit_count'] for b in us_books)} US + "
        f"{sum(b['unit_count'] for b in cn_books)} China)"
    )
    for b in books:
        st = b["structure"]
        tag = "中式" if b["origin"] == "china" else "美系"
        ex = ", ".join(f"{e['title'][:18]}=L{e['start']}-L{e['end']}" for e in st["extras"])
        print(
            f"\n[{tag}][{b['rel_path']}] total={b['total_lines']} units={b['unit_count']} | "
            f"档案=L{st['profile']['start']}-L{st['profile']['end']} "
            f"目录=L{st['toc']['start']}-L{st['toc']['end']} "
            f"正文=L{st['body']['start']}-L{st['body']['end']} "
            f"矩阵=L{st['matrix']['start']}-L{st['matrix']['end']}"
            + (f" | 附: {ex}" if ex else "")
        )
        for i, u in enumerate(b["units"], 1):
            print(f"  {i:02d}. L{u['start']}-L{u['end']} | {u['title']} | [{u['scenes']}] | {u['framework_raw'][:70]}")
    return 0


def cmd_query(query: str, limit: int = 15, origin: str = "all") -> int:
    _, books, _ = scan_all()
    if origin in ("us", "china"):
        books = [b for b in books if b["origin"] == origin]

    terms = [t.strip().lower() for t in re.split(r"[\s,，、/]+", query) if t.strip()]
    if not terms:
        print("Empty query.", file=sys.stderr)
        return 2

    hits: List[Tuple[int, str, str, Dict[str, Any], str]] = []
    for b in books:
        lines = (SKILL_DIR / b["rel_path"]).read_text(encoding="utf-8").splitlines()
        m_book = re.search(r"《[^》]+》", b["title"])
        book_label = m_book.group(0) if m_book else b["filename"]
        origin_tag = "中式" if b["origin"] == "china" else "美系"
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
                hits.append((score, origin_tag, book_label, u, snippet))

    hits.sort(key=lambda x: (-x[0], x[3]["book_file"], x[3]["start"]))
    cn_hits = sum(1 for h in hits if h[1] == "中式")
    us_hits = len(hits) - cn_hits
    print(
        f"Query: {query!r} (origin={origin}) -> {len(hits)} matched units "
        f"(美系 {us_hits} / 中式 {cn_hits}, showing top {min(limit, len(hits))}):\n"
    )
    for score, origin_tag, book_label, u, snippet in hits[:limit]:
        print(f"- {u['book_file']}:L{u['start']}-L{u['end']}  [{origin_tag}·{book_label}] {u['title']}")
        if u["scenes"] or u["framework_raw"]:
            print(f"    场景: {u['scenes'] or '-'} | 框架: {u['framework_raw'][:85]}")
        if snippet:
            print(f"    命中: {snippet}")
    return 0


def build_skill_self_spans(lines: List[str]) -> Tuple[Dict[Tuple[int, int], str], Optional[Tuple[int, int]]]:
    """Compute valid line spans inside SKILL.md itself (for verifying top jump hints)."""
    headings = parse_headings(lines)
    valid: Dict[Tuple[int, int], str] = {}
    block_d_start: Optional[int] = None
    for idx, (ln, lvl, txt) in enumerate(headings):
        s, e = heading_span(lines, headings, idx)
        valid[(s, e)] = txt
        if lvl == 2 and re.match(r"^区块\s*D", txt):
            block_d_start = s

    china_tail_span: Optional[Tuple[int, int]] = None
    if block_d_start is not None:
        end_line = last_content_line(lines, block_d_start, len(lines))
        china_tail_span = (block_d_start, end_line)
        valid[china_tail_span] = "区块 D–F（中国本土增补全部区块）"
    return valid, china_tail_span


def cmd_verify() -> int:
    if not SKILL_MD.exists():
        print(f"ERROR: {SKILL_MD} does not exist.", file=sys.stderr)
        return 1

    readme, books, all_valid = scan_all()
    errors: List[str] = []

    us_books = [b for b in books if b["origin"] == "us"]
    cn_books = [b for b in books if b["origin"] == "china"]
    us_units = sum(b["unit_count"] for b in us_books)
    cn_units = sum(b["unit_count"] for b in cn_books)
    total_units = us_units + cn_units

    if len(books) != EXPECTED_BOOKS:
        errors.append(f"Expected {EXPECTED_BOOKS} books in references/, found {len(books)}")
    if len(us_books) != EXPECTED_US_BOOKS:
        errors.append(f"Expected {EXPECTED_US_BOOKS} US books in stage1..4/, found {len(us_books)}")
    if len(cn_books) != EXPECTED_CN_BOOKS:
        errors.append(f"Expected {EXPECTED_CN_BOOKS} China books in china/, found {len(cn_books)}")
    if us_units != EXPECTED_US_UNITS:
        errors.append(f"Expected {EXPECTED_US_UNITS} US units, found {us_units}")
    if cn_units != EXPECTED_CN_UNITS:
        errors.append(f"Expected {EXPECTED_CN_UNITS} China units, found {cn_units}")

    raw_bytes = SKILL_MD.read_bytes()
    text = raw_bytes.decode("utf-8")
    lines = text.splitlines()
    byte_count = len(raw_bytes)
    line_count = len(lines)

    # Verify YAML frontmatter
    if not text.startswith("---\n"):
        errors.append("SKILL.md missing YAML frontmatter header")
    else:
        fm_end = text.find("\n---\n", 4)
        if fm_end == -1:
            errors.append("SKILL.md YAML frontmatter not closed with ---")
        else:
            fm = text[4:fm_end]
            if not re.search(r"^name:\s*china-workplace-success\s*$", fm, re.M):
                errors.append("Frontmatter missing exact 'name: china-workplace-success'")
            if not re.search(r"^description:\s*\S+", fm, re.M):
                errors.append("Frontmatter missing 'description'")
            if "成事" not in fm or "沟通的方法" not in fm:
                errors.append("Frontmatter description must mention both 《成事》 and 《沟通的方法》")

    # Compute SKILL.md self spans (Block D/E/F + combined D-F)
    skill_self_spans, china_tail_span = build_skill_self_spans(lines)
    if china_tail_span is None:
        errors.append("SKILL.md missing '## 区块 D' China supplement heading")
    else:
        d_start, d_end = china_tail_span
        tail_bytes = len("\n".join(lines[d_start - 1 : d_end]).encode("utf-8"))
        tail_lines = d_end - d_start + 1
        if tail_bytes >= CHINA_BLOCK_MAX_BYTES:
            errors.append(
                f"China supplement (Blocks D-F) byte size {tail_bytes} >= single-read limit {CHINA_BLOCK_MAX_BYTES}"
            )
        if tail_lines >= CHINA_BLOCK_MAX_LINES:
            errors.append(
                f"China supplement (Blocks D-F) line count {tail_lines} >= single-read limit {CHINA_BLOCK_MAX_LINES}"
            )

    # Verify explicit references/...md:Lstart-Lend, SKILL.md:Lstart-Lend, and contextual Block A/C/E/F ranges
    explicit_ref_pat = re.compile(r"(references/[A-Za-z0-9_./-]+\.md):L(\d+)-L(\d+)")
    explicit_self_pat = re.compile(r"(SKILL\.md):L(\d+)-L(\d+)")
    path_pat = re.compile(r"(references/[A-Za-z0-9_./-]+\.md)")
    range_pat = re.compile(r"\bL(\d+)-L(\d+)\b")

    checked_explicit = 0
    checked_self = 0
    checked_contextual = 0
    top_jump_hits: List[Tuple[int, int]] = []

    current_index_block: Optional[str] = None  # "C" or "F"
    current_book_in_block: Optional[str] = None
    indexed_units_in_c: Dict[str, Set[Tuple[int, int]]] = {b["rel_path"]: set() for b in us_books}
    indexed_units_in_f: Dict[str, Set[Tuple[int, int]]] = {b["rel_path"]: set() for b in cn_books}

    for lineno, line in enumerate(lines, 1):
        # Detect Block C (US 12 books) and Block F (China 2 books) boundaries
        if re.match(r"^##\s+.*区块\s*C", line):
            current_index_block = "C"
            current_book_in_block = None
        elif re.match(r"^##\s+.*区块\s*F", line):
            current_index_block = "F"
            current_book_in_block = None
        elif line.startswith("## "):
            current_index_block = None
            current_book_in_block = None

        explicit_spans_on_line: Set[Tuple[int, int]] = set()

        # 1a. Explicit references/...md:Lstart-Lend checks
        for m in explicit_ref_pat.finditer(line):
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

        # 1b. Explicit SKILL.md:Lstart-Lend self-reference checks (jump hints)
        for m in explicit_self_pat.finditer(line):
            s, e = int(m.group(2)), int(m.group(3))
            explicit_spans_on_line.add((m.start(2) - 1, m.end(3)))
            checked_self += 1
            if lineno <= 30:
                top_jump_hits.append((s, e))
            if (s, e) not in skill_self_spans:
                expected = [k for k in skill_self_spans if k[0] == s]
                hint = f" (start L{s} expects L{expected[0][0]}-L{expected[0][1]})" if expected else ""
                errors.append(
                    f"SKILL.md:{lineno}: INVALID self-reference SKILL.md:L{s}-L{e}{hint}"
                )

        # 2. Contextual checks inside Block C or Block F
        if current_index_block in ("C", "F"):
            pm = path_pat.search(line)
            if pm and line.lstrip().startswith("#"):
                current_book_in_block = pm.group(1)
                if current_book_in_block not in all_valid:
                    errors.append(
                        f"SKILL.md:{lineno}: unknown Block {current_index_block} book path {current_book_in_block}"
                    )
            elif current_book_in_block:
                for rm in range_pat.finditer(line):
                    if (rm.start(), rm.end()) in explicit_spans_on_line:
                        continue
                    s, e = int(rm.group(1)), int(rm.group(2))
                    checked_contextual += 1
                    if (s, e) not in all_valid[current_book_in_block]:
                        expected = [k for k in all_valid[current_book_in_block] if k[0] == s]
                        hint = f" (expects L{expected[0][0]}-L{expected[0][1]})" if expected else ""
                        errors.append(
                            f"SKILL.md:{lineno}: INVALID Block {current_index_block} range "
                            f"{current_book_in_block}:L{s}-L{e}{hint}"
                        )
                    else:
                        if current_index_block == "C" and current_book_in_block in indexed_units_in_c:
                            indexed_units_in_c[current_book_in_block].add((s, e))
                        elif current_index_block == "F" and current_book_in_block in indexed_units_in_f:
                            indexed_units_in_f[current_book_in_block].add((s, e))
        else:
            # 3. Contextual checks in Markdown table rows (Block A / Block E) containing exactly one file path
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
                            f"SKILL.md:{lineno}: INVALID table range {row_rel}:L{s}-L{e}{hint}"
                        )
            else:
                # Ensure no orphan L<num>-L<num> range slips past verification
                for rm in range_pat.finditer(line):
                    if (rm.start(), rm.end()) in explicit_spans_on_line:
                        continue
                    errors.append(
                        f"SKILL.md:{lineno}: UNATTACHED line range {rm.group(0)} "
                        f"(must use explicit references/...md:{rm.group(0)}, SKILL.md:{rm.group(0)}, or Block A/C/E/F context)"
                    )

    # Verify top jump hint points to exact full China supplement span
    if china_tail_span is not None and china_tail_span not in top_jump_hits:
        errors.append(
            f"Missing exact top jump hint (lines 1-30) pointing to China supplement "
            f"SKILL.md:L{china_tail_span[0]}-L{china_tail_span[1]}"
        )

    # Verify all 213 US units are present in Block C and all 40 China units are present in Block F
    covered_us = 0
    for b in us_books:
        rel = b["rel_path"]
        got = indexed_units_in_c.get(rel, set())
        for u in b["units"]:
            key = (u["start"], u["end"])
            if key in got:
                covered_us += 1
            else:
                errors.append(f"MISSING in Block C: {rel}:L{u['start']}-L{u['end']} ({u['title']})")

    covered_cn = 0
    for b in cn_books:
        rel = b["rel_path"]
        got = indexed_units_in_f.get(rel, set())
        for u in b["units"]:
            key = (u["start"], u["end"])
            if key in got:
                covered_cn += 1
            else:
                errors.append(f"MISSING in Block F: {rel}:L{u['start']}-L{u['end']} ({u['title']})")

    print("=== china-workplace-success Verification Report ===")
    print(f"SKILL.md total    : {byte_count:,} bytes | {line_count} lines")
    if china_tail_span is not None:
        d_start, d_end = china_tail_span
        tail_bytes = len("\n".join(lines[d_start - 1 : d_end]).encode("utf-8"))
        print(
            f"China blocks D-F  : SKILL.md:L{d_start}-L{d_end} "
            f"({tail_bytes:,} bytes < {CHINA_BLOCK_MAX_BYTES:,} | {d_end - d_start + 1} lines)"
        )
    print(
        f"Books / Units     : {len(books)}/{EXPECTED_BOOKS} books "
        f"(US {len(us_books)}/{EXPECTED_US_BOOKS}, China {len(cn_books)}/{EXPECTED_CN_BOOKS}) | "
        f"Block C {covered_us}/{EXPECTED_US_UNITS} + Block F {covered_cn}/{EXPECTED_CN_UNITS} = "
        f"{covered_us + covered_cn}/{EXPECTED_UNITS} units"
    )
    print(
        f"References checked: {checked_explicit} explicit ref + {checked_self} jump-hint self + "
        f"{checked_contextual} contextual (Block A/C/E/F) = "
        f"{checked_explicit + checked_self + checked_contextual} total"
    )

    if errors:
        print(f"\nFAILED with {len(errors)} error(s):")
        for err in errors:
            print(f"  [FAIL] {err}")
        return 1

    print(
        "\nALL CHECKS PASSED (14/14 books, 253/253 units covered, 100% exact line numbers & jump hints)."
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Index, query, and verify china-workplace-success (14 books / 253 units)."
    )
    parser.add_argument("--dump", action="store_true", help="Dump full 14-book structure and 253 unit ranges")
    parser.add_argument("--json", action="store_true", help="Output full 14-book index as JSON")
    parser.add_argument(
        "--verify", action="store_true", help="Verify SKILL.md line ranges (14 books + jump hints) and coverage"
    )
    parser.add_argument("--query", type=str, help="Search all 253 units by keyword(s)")
    parser.add_argument(
        "--origin",
        choices=["all", "us", "china"],
        default="all",
        help="Filter --query by book origin (all, us, china)",
    )
    parser.add_argument("--limit", type=int, default=15, help="Max results for --query (default: 15)")
    args = parser.parse_args()

    if args.verify:
        return cmd_verify()
    if args.query:
        return cmd_query(args.query, limit=args.limit, origin=args.origin)
    return cmd_dump(as_json=args.json)


if __name__ == "__main__":
    sys.exit(main())
