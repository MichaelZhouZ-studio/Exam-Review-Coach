#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单轮静态冲刺讲义 · 静态交付自检（不生成讲义，不联网）。

用法：
    python scripts/check_delivery.py <交付文件或目录> --mode static [--json]

检查项（任一项不通过即退出码 1）：
    1. clean_start            输出目录无旧版 state.json / working-layer.md / 旧 HTML/Typst/PDF
    2. single_main_format     仅一份主交付，无 HTML + Typst + PDF 冗余三件套
    3. cover_and_legend       封面（科目/用途/总页数或模块数）与图例五项齐备
    4. table_of_contents      目录含 PART 01–05、章节速记卡/自测题/页码表、目录后体例说明
    5. knowledge_body         每模块有完整知识本体（定义/结论/因果链/对比/案例解析/采分点）+ 章末自查清单
    6. coach_annotations      教练批注齐备（高频考点/易错陷阱/口诀/知识关联/优先级）
    7. answers_with_tests     自测题紧跟参考答案与解析，无有题无答案
    8. summary_and_mock_exam  速记总表四类 + 全真模拟卷 + 答案速查 + 逐题解析
    9. guide_not_schedule     使用说明仅前置 1–2 页柔性路线，无卡死分钟排程/动作三栏表
   10. not_pure_timetable     不是纯时间表排程，PART 02–05 以知识本体与总表为主体
   11. no_stale_references    未引用旧坏产物作为内容来源
"""
from __future__ import annotations

import argparse
import json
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
COACH_FIELDS = (
    "高频考点",
    "易错陷阱",
    "记忆口诀",
    "知识关联",
    "优先级",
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
BODY_MARKER = "【知识本体 · 必背】"
MAX_LEADING_CHARS = 9000      # 封面 + 图例 + 目录 + 1–2 页使用说明的上限
MAX_GUIDE_CHARS = 3000        # 使用说明 / 动作导引自身不得超过约 2 页
MAX_FLOW_ROWS = 2             # 「做到什么算过 / 不过怎么办」三栏动作排程最多作为提示出现次数
CONTENT_CHECKS = (
    "cover_and_legend",
    "table_of_contents",
    "knowledge_body",
    "coach_annotations",
    "answers_with_tests",
    "summary_and_mock_exam",
    "guide_not_schedule",
    "not_pure_timetable",
    "no_stale_references",
)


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

    text = _visible_text(main)
    idx = text.find(BODY_MARKER)
    prefix = text[:idx] if idx >= 0 else text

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

    # 5. 知识本体 + 章末自查清单
    modules = text.count(BODY_MARKER)
    missing_fields = [f for f in KNOWLEDGE_FIELDS if f not in text]
    has_checklist = ("自查清单" in text) and ("过关标准" in text)
    add(
        "knowledge_body",
        modules >= 1 and not missing_fields and has_checklist,
        f"发现 {modules} 个知识本体模块，含章末自查清单/过关标准" if (not missing_fields and has_checklist)
        else f"知识本体缺字段：{', '.join(missing_fields)}；缺自查清单/过关标准：{not has_checklist}；模块数={modules}",
    )

    # 6. 教练批注
    missing_coach = [f for f in COACH_FIELDS if f not in text]
    add(
        "coach_annotations",
        not missing_coach,
        "教练批注五项齐备" if not missing_coach else f"教练批注缺项：{', '.join(missing_coach)}",
    )

    # 7. 自测答案与解析
    has_test = any(tok in text for tok in ("【自测 · 可选】", "自测题", "闭卷自测"))
    has_answer = "参考答案" in text and "解析" in text
    add(
        "answers_with_tests",
        (not has_test) or has_answer,
        "无自测题（可选）" if not has_test else
        ("自测题紧跟参考答案与解析" if has_answer else "存在自测题但缺少参考答案或解析"),
    )

    # 8. 速记总表 + 模拟卷 + 答案速查 + 逐题解析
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

    # 9. 使用说明仅前置 1–2 页柔性路线，无卡死分钟/动作三栏表
    guide_match = re.search(r"(使用说明|动作导引|动作指南)", prefix)
    guide_start = guide_match.start() if guide_match else 0
    guide = prefix[guide_start:]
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

    # 10. 不是纯时间表排程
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

    # 11. 无旧产物引用
    hit = [tok for tok in STALE_TOKENS if tok in text]
    add(
        "no_stale_references",
        not hit,
        "未引用旧坏产物" if not hit else f"正文出现旧产物引用：{', '.join(hit)}",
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
