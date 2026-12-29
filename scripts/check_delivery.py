#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单轮静态知识库包 · 静态交付自检（不生成讲义，不联网）。

用法：
    python scripts/check_delivery.py <交付文件或目录> --mode static [--json]

检查项（任一项不通过即退出码 1）：
    1. clean_start            输出目录无旧版 state.json / working-layer.md / 旧 HTML/Typst/PDF
    2. single_main_format     仅一份主交付，无 HTML + Typst + PDF 冗余三件套
    3. knowledge_body         每个模块有完整知识本体（定义/结论/因果链/对比/案例解析/采分点）
    4. coach_annotations      教练批注齐备（高频考点/易错陷阱/口诀/知识关联/优先级）
    5. answers_with_tests     自测题紧跟参考答案与解析，无有题无答案
    6. action_guide_appendix  动作指南/时间表/不过分支未挤占知识正文
    7. no_stale_references    未引用旧坏产物作为内容来源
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
MAX_LEADING_CHARS = 2500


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
        if entry.suffix.lower() in MAIN_SUFFIXES and entry.suffix.lower() != ".pdf":
            candidates.append(entry)
        elif entry.suffix.lower() == ".pdf":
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
        for name in (
            "knowledge_body",
            "coach_annotations",
            "answers_with_tests",
            "action_guide_appendix",
            "no_stale_references",
        ):
            add(name, False, "单一主交付未确定，无法校验正文")
        return {"ok": False, "target": str(target), "main_file": None, "checks": checks}

    main = main_files[0]
    if main.suffix.lower() == ".pdf":
        add("knowledge_body", False, "PDF 二进制无法做静态文本结构校验，请改用单文件 HTML 或 Typst 源核验")
        for name in (
            "coach_annotations",
            "answers_with_tests",
            "action_guide_appendix",
            "no_stale_references",
        ):
            add(name, False, "PDF 无法静态校验正文结构")
        return {"ok": False, "target": str(target), "main_file": str(main), "checks": checks}

    text = _visible_text(main)
    body_marker = "【知识本体 · 必背】"
    modules = text.count(body_marker)
    missing_fields = [f for f in KNOWLEDGE_FIELDS if f not in text]
    add(
        "knowledge_body",
        modules >= 1 and not missing_fields,
        f"发现 {modules} 个知识本体模块" if not missing_fields
        else f"知识本体缺字段：{', '.join(missing_fields)}；模块数={modules}",
    )

    missing_coach = [f for f in COACH_FIELDS if f not in text]
    add(
        "coach_annotations",
        not missing_coach,
        "教练批注五项齐备" if not missing_coach else f"教练批注缺项：{', '.join(missing_coach)}",
    )

    has_test = any(tok in text for tok in ("【自测 · 可选】", "自测题", "闭卷自测"))
    has_answer = "参考答案" in text and "解析" in text
    add(
        "answers_with_tests",
        (not has_test) or has_answer,
        "无自测题（可选）" if not has_test else
        ("自测题紧跟参考答案与解析" if has_answer else "存在自测题但缺少参考答案或解析"),
    )

    idx = text.find(body_marker)
    prefix = text[:idx] if idx >= 0 else text
    flow_in_prefix = "做到什么算过" in prefix and "不过怎么办" in prefix
    add(
        "action_guide_appendix",
        idx >= 0 and len(prefix) <= MAX_LEADING_CHARS and not flow_in_prefix,
        "动作导览未挤占知识正文" if (idx >= 0 and len(prefix) <= MAX_LEADING_CHARS and not flow_in_prefix)
        else f"正文前导览过长（{len(prefix)} 字）或含完整流程表；动作指南须退为简短导览/附录",
    )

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
    parser = argparse.ArgumentParser(description="单轮静态知识库包静态自检")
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
