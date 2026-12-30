#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单轮静态冲刺讲义 · 静态交付自检（不生成讲义，不联网）。

用法：
    python scripts/check_delivery.py <交付文件或目录> --mode static [--json]

检查项（共 24 项，任一项不通过即退出码 1）：
    1. clean_start                 输出目录无旧版 state.json / working-layer.md / 旧 HTML/Typst/PDF
    2. single_main_format          仅一份主交付，无 HTML + Typst + PDF 冗余三件套
    3. cover_and_legend            封面（科目/用途/总页数或模块数）与图例五项齐备
    4. table_of_contents           目录含 PART 01–05、章节速记卡/自测题/页码表、目录后体例说明
    5. toc_counts_sync             目录每章「速记卡 N 张 / 自测 M 题」与正文知识卡数/题数一致
    6. knowledge_body              每模块知识卡含完整知识本体 + 章末自查清单/过关标准
    7. coach_annotations           内嵌式教练引导（徽章/易错框/口诀/顶部关联/加粗标星），无独立批注段
    8. answers_with_tests          自测题均有答案与解析（内联或集中答案区）
    9. summary_and_mock_exam       速记总表四类 + 全真模拟卷 + 答案速查 + 逐题解析
   10. guide_not_schedule          使用说明仅前置 1–2 页柔性路线，无卡死分钟排程/动作三栏表
   11. guide_ratio_check           使用说明 ≤ 2 页或 ≤ 总页数 10%；核心部分 ≥ 80%
   12. not_pure_timetable          不是纯时间表排程，PART 02–05 以知识本体与总表为主体
   13. knowledge_structure_overview 前置「知识结构总览」（真分支树 / 导图骨架）
   14. inference_basis_tags        PART 03 / PART 05 推断题带「推断依据」，禁「预测题/必考题」
   15. print_answers_expanded      纸电同源：打印强制展开 + 客观题内联/集中答案区 + 折页/卡纸遮盖
   16. verification_four_states    四级核实状态与「原文如此，未外部核实」，推断依据不混用
   17. no_stale_references         未引用旧坏产物作为内容来源
   18. typst_visual_grammar        Typst 方正字族、1.5–2 倍行距、前置 ≤2 页、黄金组件齐备
   19. anti_literal_markup         无字面 *...* 星号、Markdown 残留或「答。」机器开头
   20. anti_ascii_tree             概念树/先修链无 |— / ├─ 字符画
   21. anti_bare_black_table_header 表格浅米/浅灰表头 + 细边框，无裸黑表头
   22. anti_triple_duplication     无独立【教练批注】段、无知识本体/批注/速记表三重复述、口诀不重复
   23. anti_machine_labels         机器标签不作正文大标题
   24. answer_format_grammar       客观题选项完整内联答案解析；集中答案区紧凑且不抄题干
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

MAIN_SUFFIXES = {".html", ".htm", ".typ", ".pdf", ".md"}
STALE_NAMES = {"state.json", "working-layer.md"}
STALE_TOKENS = (
    "state.json",
    "working-layer.md",
    "handbook.pdf",
    "handbook.typ",
    "round-1.html",
    "archive/",
    "旧产物",
    "旧版讲义",
    "增量修补",
)
KNOWLEDGE_FIELDS = (
    "核心定义",
    "关键结论",
    "因果链",
    "分类 / 对比",
    "典型案例 / 解析",
    "答题采分点",
)
LEGEND_TOKENS = (
    "加粗关键词",
    "口诀速记",
    "易错陷阱",
    "答案 / 解析位置",
    "来源 / 补充标记",
)
PART_TOKENS = ("PART 01", "PART 02", "PART 03", "PART 04", "PART 05")
SUMMARY_TOKENS = ("时间线", "人物", "数字", "易混对比")
MOCK_TOKENS = ("全真模拟卷", "答案速查", "逐题解析")
VERIFY_TOKENS = ("multi-source", "single-source", "disputed", "unverified")
BODY_MARKERS = ("【知识本体 · 必背】", "知识卡 01", "知识卡 1", "#### 知识卡", "knowledge-card(")
BODY_MARKER = "【知识本体 · 必背】"
MAX_LEADING_CHARS = 9000      # 封面 + 图例 + 目录 + 1–2 页使用说明 + 结构总览的上限
MAX_GUIDE_CHARS = 3000        # 使用说明 / 动作导引自身不得超过约 2 页
MAX_FLOW_ROWS = 2             # 「做到什么算过 / 不过怎么办」三栏动作排程最多作为提示出现次数
CHARS_PER_PAGE = 1200         # A4 中文排版单页文本量近似口径
CORE_RATIO_MIN = 0.80
GUIDE_MAX_PAGES = 2
CONTENT_CHECKS = (
    "cover_and_legend",
    "table_of_contents",
    "toc_counts_sync",
    "knowledge_body",
    "coach_annotations",
    "answers_with_tests",
    "summary_and_mock_exam",
    "guide_not_schedule",
    "guide_ratio_check",
    "not_pure_timetable",
    "knowledge_structure_overview",
    "inference_basis_tags",
    "print_answers_expanded",
    "verification_four_states",
    "no_stale_references",
    "typst_visual_grammar",
    "anti_literal_markup",
    "anti_ascii_tree",
    "anti_bare_black_table_header",
    "anti_triple_duplication",
    "anti_machine_labels",
    "answer_format_grammar",
)
NON_FOUNDER_FONTS = re.compile(
    r"\b(?:SimSun|Microsoft YaHei|KaiTi|SimHei|STSong|STKaiti|宋体|黑体|楷体|微软雅黑)\b",
    re.I,
)
MACHINE_LABELS = ("S1", "GAP-2", "PART 02·01", "multi-source", "single-source", "disputed", "unverified")
TYPST_GOLDEN_COMPONENTS = (
    "knowledge-card", "summary-cards", "mnemonic-box", "trap-box", "quiz-section",
    "answer-inline", "choice-grid", "concept-tree", "data-table", "chapter-bar",
)
STAR_PATTERN = re.compile(r"\*[^*\n]{1,40}\*")
ASCII_TREE = re.compile(r"\|[-—－]+|├─|└─")


def _read_text(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return ""  # PDF 二进制不做文本结构检查；静态模式默认主交付为 HTML/Markdown/Typst
    return path.read_text(encoding="utf-8", errors="replace")


def _visible_text(path: Path) -> str:
    text = _read_text(path)
    if path.suffix.lower() in {".html", ".htm"}:
        text = re.sub(r"<script\b[^>]*>.*?</script>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<style\b[^>]*>.*?</style>", " ", text, flags=re.S | re.I)
        text = re.sub(r"<[^>]+>", " ", text)
    elif path.suffix.lower() == ".typ":
        text = "\n".join(re.sub(r"//.*", "", line) for line in text.splitlines())
    return text


def _main_candidates(target: Path) -> tuple[list[Path], list[str], Path]:
    """返回 (主格式候选, 目录内旧产物名, 待检查的主文件)。"""
    if target.is_file():
        return [target], [], target
    root = target
    stale: list[str] = []
    candidates: list[Path] = []
    for entry in sorted(root.rglob("*")):
        if not entry.is_file():
            continue
        rel = entry.relative_to(root)
        if rel.parts and rel.parts[0].lower() == "archive":
            continue
        if entry.name in STALE_NAMES:
            stale.append(rel.as_posix())
            continue
        if entry.suffix.lower() in MAIN_SUFFIXES:
            candidates.append(entry)
    return candidates, stale, root


def _body_start(text: str) -> int:
    """定位正文主体起点（知识卡或知识本体标记）。"""
    hits = [text.find(m) for m in BODY_MARKERS if text.find(m) >= 0]
    return min(hits) if hits else -1


def _toc_segment(text: str, body_idx: int) -> str:
    heading = re.search(r"(?m)^\s*(?:#+\s*)?目录\s*$", text)
    start = heading.start() if heading else text.find("目录")
    if start < 0:
        return ""
    stops = [body_idx] if body_idx >= 0 else []
    legend = text.find("图例与体例说明", start)
    if legend >= 0:
        stops.append(legend)
    return text[start:min(stops)] if stops else text[start:]


def _parse_toc_counts(toc: str) -> list[tuple[int, int]]:
    """解析目录中每章「速记卡 N 张 / 自测 M 题」，返回 [(cards, tests), ...]。"""
    rows: list[tuple[int, int]] = []
    for line in toc.splitlines():
        if not line.strip():
            continue
        m = re.search(r"速记卡\s*(\d+)\s*张.*?自测(?:题)?\s*(\d+)\s*题", line)
        if m:
            rows.append((int(m.group(1)), int(m.group(2))))
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if (len(cells) >= 5 and re.fullmatch(r"\d{1,2}", cells[0])
                and re.fullmatch(r"\d+", cells[2]) and re.fullmatch(r"\d+", cells[3])
                and re.search(r"P\s*\d+", cells[4])):
            rows.append((int(cells[2]), int(cells[3])))
    return rows


def _heading_pos(text: str, token: str) -> int:
    """定位独立成行的 PART 标题最后一次出现，避免命中目录行中的同名文本。"""
    matches = list(re.finditer(r"(?m)^\s*" + re.escape(token) + r"\b", text))
    return matches[-1].start() if matches else text.rfind(token)


def _chapter_segments(text: str) -> list[str]:
    """切出 PART 02 中的章节正文段（止于 PART 03）。"""
    idx = _body_start(text)
    body = text[idx:] if idx >= 0 else text
    part3 = _heading_pos(body, "PART 03")
    if part3 >= 0:
        body = body[:part3]
    parts = re.split(r"(?m)(?=^#{2,3}\s+(?!PART\b)|^知识卡\s*0?\d+)", body)
    return [p for p in parts if p.strip()]


def _actual_test_count(text: str) -> int:
    """统计正文各章自测段内的实际编号题数（不含 PART 05 模拟卷）。"""
    total = 0
    for seg in _chapter_segments(text):
        m = re.search(r"自测\s*[·:：]|【自测|闭卷自测|quiz-section", seg)
        if not m:
            continue
        tail = seg[m.start():]
        cut = re.search(r"自查清单|过关标准|PART 0[345]|【知识本体|^#{2,3}\s+", tail)
        quiz = tail[:cut.start()] if cut else tail
        total += len(re.findall(r"(?m)^\s*\d+[.、．]\s*(?!\d|【)\S", quiz))
    return total


def _actual_card_count(text: str) -> int:
    """统计正文知识卡数：知识卡标题 / Typst knowledge-card 调用 / 索引行，取最大值避免重复计数。"""
    idx = _body_start(text)
    body = text[idx:] if idx >= 0 else text
    part3 = _heading_pos(body, "PART 03")
    if part3 >= 0:
        body = body[:part3]
    headings = len(re.findall(r"(?:知识卡\s*0?\d+|knowledge-card\s*\()", body))
    rows = len(re.findall(r"(?m)^\s*\|\s*0?\d+\s*\|", body))
    return max(headings, rows)


def _chapter_numbered_items(text: str) -> list[str]:
    """按题号切分 PART 03 / PART 05 题面中的条目，便于逐题检查推断依据。"""
    sections: list[str] = []
    for start_tok, end_toks in (("PART 03", ("PART 04",)), ("PART 05", ("5.2", "集中答案区", "参考答案与解析"))):
        s = _heading_pos(text, start_tok)
        if s < 0:
            continue
        ends = [_heading_pos(text, tok) for tok in end_toks]
        ends = [e for e in ends if e > s]
        e = min(ends) if ends else len(text)
        sec = text[s:e]
        chunks = re.split(r"(?m)(?=^\s*\d+[.、．]\s*(?!\d|【)\S)", sec)
        sections.extend(chunks)
    return sections


def _sentences(s: str) -> set[str]:
    return {
        frag.strip() for frag in re.split(r"[。！？；\n<>/]+", s)
        if len(frag.strip()) >= 12
    }


def _heading_lines(raw: str, suffix: str) -> list[str]:
    """提取可能作为大标题的行（HTML h1–h4 / Markdown 标题 / Typst 标题调用）。"""
    if suffix in {".html", ".htm"}:
        return re.findall(r"(?is)<h[1-4][^>]*>(.*?)</h[1-4]>", raw)
    lines = []
    for line in raw.splitlines():
        if re.match(r"^\s*#{1,4}\s+", line) or re.search(r"\b_bm\(|\bsubhead\(|\bchapter-bar\(", line):
            lines.append(line)
    return lines


def _typst_visual_grammar(raw: str) -> tuple[bool, str]:
    """Typst 视觉硬约束：方正字族、1.5–2 倍行距、前置 ≤2 页、黄金组件齐备。"""
    code = "\n".join(re.sub(r"//.*", "", line) for line in raw.splitlines())
    errs: list[str] = []
    if 'FONTSET = "founder"' not in code:
        errs.append('缺方正字族标记 FONTSET = "founder"')
    fz = set(re.findall(r"\bFZ[A-Za-z0-9\-_]+", raw))
    if len(fz) < 3:
        errs.append(f"方正字位不足（仅 {len(fz)} 款 FZ 字体）")
    bad_fonts = sorted(set(NON_FOUNDER_FONTS.findall(code)))
    if bad_fonts:
        errs.append("出现系统默认字体：" + ",".join(bad_fonts))
    if "SHOW-ANSWERS" not in code:
        errs.append("缺 SHOW-ANSWERS 打印/闭卷开关")
    miss_comp = [c for c in TYPST_GOLDEN_COMPONENTS if "#let " + c not in code]
    if miss_comp:
        errs.append("缺黄金视觉组件：" + ",".join(miss_comp))
    if "#show strong:" not in code or "#show emph:" not in code:
        errs.append("缺 #show strong / #show emph 字族强调转换")

    pars = re.findall(r"#set\s+par\(([^)]*)\)", code)
    leadings = [float(m.group(1)) for p in pars
                for m in [re.search(r"leading:\s*(\d+(?:\.\d+)?)em", p)] if m]
    spacings = [float(m.group(1)) for p in pars
                for m in [re.search(r"spacing:\s*(\d+(?:\.\d+)?)em", p)] if m]
    if re.search(r"(?:leading|spacing):\s*\d+(?:\.\d+)?pt", code):
        errs.append("行距/段距禁止使用绝对 pt")
    if not leadings or min(leadings) < 0.75 or max(leadings) < 0.85:
        errs.append(f"行距未达 1.5–2 倍（leading em={leadings}）")
    if not spacings or min(spacings) < 0.75:
        errs.append(f"段间距不足（spacing em={spacings}）")
    for tok in ("list", "enum"):
        m = re.search(r"#set\s+" + tok + r"\(([^)]*)\)", code)
        if m:
            sp = re.search(r"spacing:\s*(\d+(?:\.\d+)?)em", m.group(1))
            if sp and float(sp.group(1)) < 0.75:
                errs.append(f"{tok} spacing 不足：{sp.group(1)}em")

    body_pos = _body_start(code)
    prefix_raw = code[:body_pos] if body_pos >= 0 else code
    pagebreaks = len(re.findall(r"#pagebreak\(\)", prefix_raw))
    if pagebreaks > 2:
        errs.append(f"前置硬分页 {pagebreaks} 处（封面后目录/图例/导引/总览合计应 ≤2 页）")
    fake_bold = [
        line.strip()[:60] for line in code.splitlines()
        if re.search(r'weight:\s*"bold"', line) and not re.search(r"\bF-(?:MONO|NUM)\b", line)
    ]
    if fake_bold:
        errs.append('方正字族不使用 weight: "bold" 假粗，改用字族切换：' + "；".join(fake_bold[:2]))
    return (not errs), ("方正字族＋1.5–2 倍行距＋前置 ≤2 页＋黄金组件齐备" if not errs else "；".join(errs))


def _immediate_subjective_answer(raw: str) -> bool:
    """检测 Typst 中简答/应用题后 3 行内紧跟「参考答案/解析」（不利纸质整区遮挡）。"""
    lines = raw.splitlines()
    for i, line in enumerate(lines):
        if not re.match(r"^\s*\d+[.、．]\s*(?!\d|【)\S", line):
            continue
        window = "\n".join(lines[i + 1:i + 4])
        if ("参考答案" in window or "解析：" in window or "*解析*" in window) and "集中答案区" not in window:
            return True
    return False


def _check(target: Path) -> dict:
    candidates, stale, root = _main_candidates(target)
    checks: list[dict] = []

    def add(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    add(
        "clean_start",
        not stale,
        "输出目录干净" if not stale else f"存在旧版工作/状态产物：{', '.join(stale)}（须新建目录或移入 archive）",
    )
    main_files = candidates
    add(
        "single_main_format",
        len(main_files) == 1,
        f"主交付文件：{main_files[0].name}" if len(main_files) == 1
        else f"期望单一主交付，实际找到 {len(main_files)} 个：{[p.name for p in main_files]}（禁止 HTML+Typst+PDF 三件套）",
    )

    if len(main_files) != 1:
        for name in CONTENT_CHECKS:
            add(name, False, "单一主交付未确定，无法校验正文")
        return {"ok": False, "target": str(target), "main_file": None, "checks": checks}

    main = main_files[0]
    if main.suffix.lower() == ".pdf":
        add("cover_and_legend", False, "PDF 二进制无法做静态文本结构校验，请改用单文件 HTML 或 Typst 源核验")
        for name in CONTENT_CHECKS[1:]:
            add(name, False, "PDF 无法静态校验正文结构")
        return {"ok": False, "target": str(target), "main_file": str(main), "checks": checks}

    raw = _read_text(main)
    text = _visible_text(main)
    idx = _body_start(text)
    prefix = text[:idx] if idx >= 0 else text
    toc = _toc_segment(text, idx)
    guide_match = re.search(r"(使用说明|动作导引|动作指南)", prefix)
    guide_start = guide_match.start() if guide_match else 0
    guide_end = min([p for p in (
        text.find("知识结构总览", guide_start),
        text.find("PART 01", guide_start),
        idx,
    ) if p >= 0], default=len(prefix))
    guide = prefix[guide_start:guide_end]

    # 3. 封面与图例
    cover_need = ("用途", "总页数", "模块数", "图例")
    miss_cover = [t for t in cover_need if t not in prefix]
    miss_legend = [t for t in LEGEND_TOKENS if t not in text]
    add(
        "cover_and_legend",
        not miss_cover and not miss_legend,
        "封面信息与图例五项齐备" if not miss_cover and not miss_legend
        else f"封面缺：{', '.join(miss_cover)}；图例缺：{', '.join(miss_legend)}",
    )

    # 4. 目录（PART 01–05 + 章节表列 + 目录后体例说明）
    miss_parts = [p for p in PART_TOKENS if p not in prefix]
    toc_cols = ("速记卡数", "自测题数", "页码")
    miss_cols = [c for c in toc_cols if c not in prefix]
    has_toc = "目录" in prefix and "图例与体例说明" in prefix
    toc_missing = [f"PART {p}" for p in miss_parts] + miss_cols
    if not has_toc:
        toc_missing.append("目录或图例与体例说明")
    add(
        "table_of_contents",
        not toc_missing,
        "目录含 PART 01–05、章节速记卡/自测题/页码表与体例说明" if not toc_missing
        else f"目录缺：{', '.join(toc_missing)}",
    )

    # 5. 目录数量交叉校验（目录速记卡/自测题 vs 正文声明与实际知识卡数/题数）
    toc_rows = _parse_toc_counts(toc)
    decl_cards = [int(x) for x in re.findall(r"本章速记卡\s*[:：]\s*(\d+)\s*张", text)]
    decl_tests = [int(x) for x in re.findall(r"本章自测\s*[:：]\s*(\d+)\s*题", text)]
    body_text = text[idx:] if idx >= 0 else text
    actual_cards = _actual_card_count(text)
    actual_tests = _actual_test_count(text)
    toc_cards = sum(c for c, _ in toc_rows)
    toc_tests = sum(t for _, t in toc_rows)
    sync_errs: list[str] = []
    if not toc_rows:
        sync_errs.append("目录缺少逐章「速记卡 N 张 / 自测 M 题」行")
    if toc_rows and decl_cards and len(toc_rows) != len(decl_cards):
        sync_errs.append(f"目录章节数 {len(toc_rows)} 与正文声明章节数 {len(decl_cards)} 不一致")
    if decl_cards and toc_cards != sum(decl_cards):
        sync_errs.append(f"目录速记卡 {toc_cards} 张 vs 正文声明 {sum(decl_cards)} 张")
    if toc_cards != actual_cards:
        sync_errs.append(f"目录速记卡 {toc_cards} 张 vs 正文实际 {actual_cards} 张")
    if decl_tests and toc_tests != sum(decl_tests):
        sync_errs.append(f"目录自测 {toc_tests} 题 vs 正文声明 {sum(decl_tests)} 题")
    if toc_tests != actual_tests:
        sync_errs.append(f"目录自测 {toc_tests} 题 vs 正文实际 {actual_tests} 题")
    if (len(decl_cards) == len(decl_tests) == len(toc_rows) > 0
            and list(zip(decl_cards, decl_tests)) != toc_rows):
        sync_errs.append("目录与正文逐章速记卡/自测题数量不对应")
    add(
        "toc_counts_sync",
        not sync_errs,
        f"目录与正文数量一致（{len(toc_rows)} 章、{toc_cards} 张速记卡、{toc_tests} 题）" if not sync_errs
        else "；".join(sync_errs),
    )

    # 6. 知识本体 + 章末自查清单
    missing_fields = [f for f in KNOWLEDGE_FIELDS if f not in text]
    has_checklist = ("自查清单" in text) and ("过关标准" in text)
    add(
        "knowledge_body",
        actual_cards >= 1 and not missing_fields and has_checklist,
        f"发现 {actual_cards} 张知识卡，含完整知识本体与章末自查清单/过关标准" if (not missing_fields and has_checklist)
        else f"知识本体缺字段：{', '.join(missing_fields)}；缺自查清单/过关标准：{not has_checklist}；知识卡数={actual_cards}",
    )

    # 7. 教练引导：内嵌到知识卡/题目中，禁止独立【教练批注】段
    standalone_coach = re.search(
        r"(?:^\s*#{1,4}\s*[^\n]*【教练批注】|<h[1-4][^>]*>[^<]*【教练批注】|"
        r"^\s*#{1,4}\s*教练批注\s*$|^\s*#{1,4}\s*\d+[.、．]\s*【教练批注】)",
        raw,
        flags=re.M | re.I,
    )
    has_badge = bool(re.search(r"(必背\s*★★★|理解\s*★★|速扫\s*★|badge-label\s*:)", text))
    has_trap = ("易错陷阱" in text) or ("trap-box" in raw)
    has_mnemonic = ("口诀" in text) or ("mnemonic-box" in raw)
    has_assoc = ("知识关联" in text) or ("先修" in text)
    has_bold = bool(re.search(r"(<strong>|<b>|\*\*[^*]+\*\*|#show strong)", raw))
    embedded_ok = (not standalone_coach) and all((has_badge, has_trap, has_mnemonic, has_assoc, has_bold))
    add(
        "coach_annotations",
        embedded_ok,
        "教练引导内嵌（徽章/易错框/口诀/顶部关联/加粗标星），无独立批注段" if embedded_ok
        else f"独立【教练批注】段={bool(standalone_coach)}；"
             f"徽章={has_badge}；易错框={has_trap}；口诀={has_mnemonic}；顶部关联={has_assoc}；加粗={has_bold}",
    )

    # 8. 自测答案与解析
    has_test = any(tok in text for tok in ("【自测 · 可选】", "自测 · 可选", "自测题", "闭卷自测"))
    has_answer = (("参考答案" in text) or ("答案" in text and "（正解）" in text)) and "解析" in text
    add(
        "answers_with_tests",
        (not has_test) or has_answer,
        "无自测题（可选）" if not has_test else
        ("自测题均配答案与解析" if has_answer else "存在自测题但缺少参考答案或解析"),
    )

    # 9. 速记总表 + 模拟卷 + 答案速查 + 逐题解析
    miss_summary = [t for t in SUMMARY_TOKENS if t not in text]
    miss_mock = [t for t in MOCK_TOKENS if t not in text]
    has_summary_title = "速记总表" in text
    summary_missing = list(miss_summary) + (["速记总表标题"] if not has_summary_title else [])
    add(
        "summary_and_mock_exam",
        not summary_missing and not miss_mock,
        "速记总表四类与模拟卷答案解析齐备" if (not summary_missing and not miss_mock)
        else f"速记总表缺：{'、'.join(summary_missing) or '无'}；模拟卷缺：{'、'.join(miss_mock) or '无'}",
    )

    # 10. 使用说明仅前置 1–2 页柔性路线，无卡死分钟/动作三栏表
    rigid_minutes = re.search(r"(超时\s*\d+\s*分钟|立即进下一块|第\s*\d+\s*分钟)", prefix)
    flow_in_prefix = "做到什么算过" in prefix and "不过怎么办" in prefix
    guide_ok = (
        idx >= 0
        and len(prefix) <= MAX_LEADING_CHARS
        and len(guide) <= MAX_GUIDE_CHARS
        and not rigid_minutes
        and not flow_in_prefix
    )
    add(
        "guide_not_schedule",
        guide_ok,
        "使用说明为前置 1–2 页柔性导引" if guide_ok
        else f"导览 {len(prefix)} 字 / 使用说明 {len(guide)} 字，含卡死分钟排程={bool(rigid_minutes)}、动作三栏表={flow_in_prefix}",
    )

    # 11. 使用说明占比与核心部分占比
    declared_pages = re.search(r"总页数\s*[:：]\s*(\d+)\s*页", prefix)
    toc_page_nums = [int(n) for n in re.findall(r"P\s*(\d+)", toc)]
    total_pages = max(
        int(declared_pages.group(1)) if declared_pages else 0,
        max(toc_page_nums, default=0),
        math.ceil(len(text) / CHARS_PER_PAGE),
        1,
    )
    guide_pages = math.ceil(len(guide) / CHARS_PER_PAGE)
    toc_start = text.find("目录")
    core_chars = max(0, len(text) - (toc_start if toc_start >= 0 else 0) - len(guide))
    core_ratio = core_chars / max(1, len(text))
    ratio_ok = (guide_pages <= GUIDE_MAX_PAGES or guide_pages <= 0.10 * total_pages) and core_ratio >= CORE_RATIO_MIN
    add(
        "guide_ratio_check",
        ratio_ok,
        f"使用说明约 {guide_pages} 页 / 总 {total_pages} 页，核心占比 {core_ratio:.0%}" if ratio_ok
        else f"使用说明约 {guide_pages} 页（上限 {GUIDE_MAX_PAGES} 页或总页数 10%={0.10 * total_pages:.1f} 页），核心占比 {core_ratio:.0%} < 80%",
    )

    # 12. 不是纯时间表排程
    flow_pass = text.count("做到什么算过")
    flow_fail = text.count("不过怎么办")
    rigid_any = re.findall(r"超时\s*\d+\s*分钟|立即进下一块", text)
    part_body = all(p in text for p in PART_TOKENS[1:])
    timetable_ok = part_body and flow_pass <= MAX_FLOW_ROWS and flow_fail <= MAX_FLOW_ROWS and not rigid_any
    add(
        "not_pure_timetable",
        timetable_ok,
        "PART 02–05 为知识主体，非纯时间表排程" if timetable_ok
        else f"疑似纯排程：动作三栏出现 {flow_pass}/{flow_fail} 次，硬卡点 {len(rigid_any)} 处，五 PART 齐备={part_body}",
    )

    # 13. 前置知识结构总览（真分支树 / styled box / 折叠树）
    tree_marks = ("概念树", "导图", "<details", "可折叠", "concept-tree", "styled box", "节点卡片")
    overview_ok = "知识结构总览" in prefix and any(m in text for m in tree_marks)
    add(
        "knowledge_structure_overview",
        overview_ok,
        "前置知识结构总览（真分支树 / styled box / 折叠树）齐备" if overview_ok
        else "缺少前置「知识结构总览」或概念树 / 导图骨架",
    )

    # 14. PART 03 / PART 05 推断题依据标签
    numbered_chunks = [
        chunk for chunk in _chapter_numbered_items(text)
        if re.match(r"^\s*\d+[.、．]\s*(?!\d|【)\S", chunk)
    ]
    inference_questions = [
        chunk for chunk in numbered_chunks
        if ("推断" in chunk or "可能设问方式" in chunk or "[推断]" in chunk)
    ]
    bad_inference = [chunk.strip()[:60] for chunk in inference_questions if "推断依据" not in chunk]
    forbid_prediction = [t for t in ("预测题", "必考题") if t in text]
    has_basis = "推断依据" in text
    std_phrase = "基于资料结构的推断" in text
    inference_ok = not bad_inference and not forbid_prediction and has_basis and std_phrase
    add(
        "inference_basis_tags",
        inference_ok,
        "推断题均带「推断依据：基于资料结构的推断」，无预测题/必考题" if inference_ok
        else f"无依据推断题：{bad_inference or '无'}；禁用词：{', '.join(forbid_prediction) or '无'}；"
             f"推断依据字段={has_basis}；需「基于资料结构的推断」表述={std_phrase}",
    )

    # 15. 纸电同源：打印强制展开 + 客观题内联/集中答案区 + 纸质遮盖
    print_impl = any(t in raw for t in ("@media print", "SHOW-ANSWERS", "show/hide", "打印变体"))
    expand_ok = "强制展开" in text
    paper_ok = ("折页" in text) or ("卡纸" in text)
    inline_objective = bool(re.search(r"答案\s*[^\n｜]{1,12}（正解）｜\s*解析", text))
    separated = ("集中答案区" in text or "参考答案与解析" in text) and ("注意点提示" in text or "遮挡线" in text)
    immediate = main.suffix.lower() == ".typ" and _immediate_subjective_answer(raw)
    answers_zone_ok = inline_objective or separated
    print_ok = print_impl and expand_ok and paper_ok and answers_zone_ok and not immediate
    add(
        "print_answers_expanded",
        print_ok,
        "纸电同源：打印强制展开 + 客观题内联/集中答案区 + 折页/卡纸遮盖"
        if print_ok
        else f"打印展开实现={print_impl}；强制展开={expand_ok}；客观题内联={inline_objective}；"
             f"集中答案区与遮挡提示={separated}；简答紧跟答案={immediate}；折页/卡纸遮盖={paper_ok}",
    )

    # 16. 四级核实状态 + 推断依据与核实状态分开
    miss_verify = [t for t in VERIFY_TOKENS if t not in text]
    has_unverified_note = "原文如此，未外部核实" in text
    conflated = re.search(r"推断依据\s*[:：]\s*(multi-source|single-source|disputed|unverified)", text)
    verify_ok = not miss_verify and has_unverified_note and not conflated
    add(
        "verification_four_states",
        verify_ok,
        "四级核实状态与「原文如此，未外部核实」齐备，推断依据未混用" if verify_ok
        else f"核实状态缺：{', '.join(miss_verify) or '无'}；未核实原文标记={has_unverified_note}；推断依据与核实混用={bool(conflated)}",
    )

    # 17. 无旧产物引用
    hit = [tok for tok in STALE_TOKENS if tok in text]
    add(
        "no_stale_references",
        not hit,
        "未引用旧坏产物" if not hit else f"正文出现旧产物引用：{', '.join(hit)}",
    )

    # 18. Typst 视觉与纸质排版硬约束
    if main.suffix.lower() == ".typ":
        visual_ok, visual_detail = _typst_visual_grammar(raw)
    else:
        visual_ok, visual_detail = True, "非 Typst 主交付，不适用"
    add("typst_visual_grammar", visual_ok, visual_detail)

    # 19. 反模式：字面 *...* 星号、Markdown 残留、机器「答。」
    if main.suffix.lower() == ".typ":
        quoted_stars = re.findall(r'"[^"\n]*\*[^*\n]{1,40}\*[^"\n]*"', raw)
        markup_errs: list[str] = []
        if quoted_stars:
            markup_errs.append("Typst 字符串内出现字面星号：" + quoted_stars[0][:50])
        if "#show strong:" not in raw or "#show emph:" not in raw:
            markup_errs.append("粗体/强调未走 #show strong / #show emph")
    else:
        star_hits = STAR_PATTERN.findall(text)
        markup_errs = ["字面星号：" + s for s in star_hits[:3]]
    if "答。" in text:
        markup_errs.append("出现机器开头「答。」")
    if re.search(r"\[@[^\]]+\]", text):
        markup_errs.append("存在未解析引用 [@...]")
    add(
        "anti_literal_markup",
        not markup_errs,
        "无字面星号、无未解析引用与「答。」机器开头" if not markup_errs else "；".join(markup_errs),
    )

    # 20. 反模式：|— / ├─ 字符树
    tree_hits = ASCII_TREE.findall(text)
    add(
        "anti_ascii_tree",
        not tree_hits,
        "概念树/先修链未用字符画" if not tree_hits else f"发现字符树符号：{', '.join(sorted(set(tree_hits)))}",
    )

    # 21. 反模式：裸黑表头（Typst 深底 table-head / HTML 黑底 th）
    header_errs: list[str] = []
    if main.suffix.lower() == ".typ":
        for hex_color in re.findall(r"table-head\s*:\s*rgb\(\s*\"#([0-9a-fA-F]{6})\"\s*\)", raw):
            r, g, b = (int(hex_color[i:i + 2], 16) for i in (0, 2, 4))
            if max(r, g, b) < 150:
                header_errs.append(f"table-head 为深色 #{hex_color}（裸黑表头）")
        if "data-table" in raw and ("fill: T.table-head" not in raw or "fill: T.table-head-text" not in raw):
            header_errs.append("data-table 未使用浅色 T.table-head 与深色 T.table-head-text")
    elif main.suffix.lower() in {".html", ".htm"}:
        if re.search(r"(?is)\bth\s*\{[^}]*background(?:-color)?\s*:\s*(#000(?:000)?|black|rgb\(\s*0\s*,\s*0\s*,\s*0\s*\))", raw):
            header_errs.append("HTML 表头为裸黑背景")
    add(
        "anti_bare_black_table_header",
        not header_errs,
        "浅米/浅灰表头 + 细边框，无裸黑表头" if not header_errs else "；".join(header_errs),
    )

    # 22. 反模式：独立批注段 / 知识本体 vs 批注 vs 速记表三重重复 / 口诀重复
    dup_errs: list[str] = []
    if standalone_coach:
        dup_errs.append("存在独立【教练批注】段，须改为知识卡内嵌引导")
    for seg in _chapter_segments(text):
        body_part = seg[:seg.find("自测")] if "自测" in seg else seg
        card_sentences = _sentences(body_part)
        mnemonic_mentions = len(re.findall(r"记忆口诀|口诀速记|口诀[：:]", seg))
        if mnemonic_mentions > 1:
            dup_errs.append(f"章节内口诀出现 {mnemonic_mentions} 处（应仅一处）")
        m = re.search(r"(?:本章速记卡(?:汇总|索引)?|速记卡索引|索引\s*/\s*对比)", seg)
        if m:
            tail_sentences = _sentences(seg[m.start():])
            overlap = card_sentences & tail_sentences
            if len(overlap) >= 2:
                dup_errs.append(f"章末速记卡表与知识卡重复 {len(overlap)} 条完整句（只允许索引/对比）")
    add(
        "anti_triple_duplication",
        not dup_errs,
        "知识卡单一载体，无独立批注段与三重重复" if not dup_errs else "；".join(dup_errs[:3]),
    )

    # 23. 反模式：机器标签外露为大标题
    label_hits: list[str] = []
    for line in _heading_lines(raw, main.suffix.lower()):
        clean = re.sub(r"<[^>]+>", " ", line)
        for tok in MACHINE_LABELS:
            if re.search(r"(?<![A-Za-z0-9])" + re.escape(tok) + r"(?![A-Za-z0-9])", clean):
                label_hits.append(f"{tok} in {clean.strip()[:40]}")
    add(
        "anti_machine_labels",
        not label_hits,
        "正文大标题均为自然标题，机器标签仅作页脚/脚注" if not label_hits
        else "机器标签外露为大标题：" + "；".join(label_hits[:3]),
    )

    # 24. 答案格式：客观题选项完整内联；集中答案区紧凑不抄题干、禁「答。」
    ans_errs: list[str] = []
    markers = list(re.finditer(r"集中答案区|参考答案与解析|5\.3\s*逐题解析", text))
    answer_marker = markers[-1] if markers else None
    stems = [
        s.strip() for s in re.findall(r"(?m)^\s*\d+[.、．]\s*(?!\d|【)\S.{10,}",
                                      text[:answer_marker.start()] if answer_marker else text)
        if not any(tok in s for tok in ("推断依据", "（正解）", "采分点", "答案要点", "解析"))
    ]
    if answer_marker:
        answer_tail = text[answer_marker.start():]
        repeated = [s for s in stems if s in answer_tail]
        if repeated:
            ans_errs.append(f"答案区重复抄题干 {len(repeated)} 处")
        if "集中答案区" in text and not ("采分点" in answer_tail or "解析" in answer_tail):
            ans_errs.append("集中答案区缺采分点或解析")
    if re.search(r"\[(?:单选|多选)\]", text):
        if not re.search(r"[A-D][.、．]", text):
            ans_errs.append("选择题选项不完整（应有 A–D 选项）")
    add(
        "answer_format_grammar",
        not ans_errs,
        "客观题内联答案解析，集中答案区紧凑不抄题干" if not ans_errs else "；".join(ans_errs[:3]),
    )

    return {
        "ok": all(c["ok"] for c in checks),
        "target": str(target),
        "main_file": str(main),
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="单轮静态冲刺讲义静态自检")
    parser.add_argument("path", help="交付文件或目录")
    parser.add_argument("--mode", choices=["static"], default="static", help="固定为 static")
    parser.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    args = parser.parse_args(argv)
    target = Path(args.path)
    if not target.exists():
        print(json.dumps({"ok": False, "error": f"路径不存在：{target}"}, ensure_ascii=False)
              if args.json else f"路径不存在：{target}")
        return 1
    result = _check(target)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        status = "PASS" if result["ok"] else "FAIL"
        print(f"[{status}] {result['target']}")
        for c in result["checks"]:
            print(f"  {'OK ' if c['ok'] else 'BAD'} {c['name']}: {c['detail']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
