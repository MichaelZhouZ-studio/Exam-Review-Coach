#!/usr/bin/env python3
"""exam-review-coach · 间隔调度器

读取 state.json，输出：
- 下一轮优先回补列表（fail / partial / pass 低信心）
- 常规推进列表
- 可拉长间隔列表（pass 且 confidence 高）
- 核实闸门排除列表（unverified / disputed，不计分）

设计约束：
- 不读取/不输出 score、percentage、duration。
- 排序只看 self_test 与 confidence（单词模块可加 Leitner box）。
- 纯标准库，Python 3.9+。
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

SCOREABLE = {"multi-source", "single-source"}
EXCLUDED = {"disputed", "unverified"}
SELF_TESTS = {"pass", "partial", "fail"}
BASE = {"fail": 100, "partial": 60, "pass": 20}


class StateError(ValueError):
    """state.json 不合法。"""


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def validate_state(state: Any) -> dict[str, Any]:
    """校验最小状态结构并返回原对象；不修改输入。"""
    if not isinstance(state, dict):
        raise StateError("state 必须是 JSON 对象")
    extra = set(state) - {"round", "blocks"}
    if extra:
        raise StateError(f"state 含未知字段: {', '.join(sorted(extra))}")
    if not _is_int(state.get("round")) or state["round"] < 1:
        raise StateError("round 必须是 ≥1 的整数")
    blocks = state.get("blocks")
    if not isinstance(blocks, list):
        raise StateError("blocks 必须是数组")
    seen: set[str] = set()
    for index, block in enumerate(blocks):
        where = f"blocks[{index}]"
        if not isinstance(block, dict):
            raise StateError(f"{where} 必须是对象")
        allowed = {"id", "self_test", "confidence", "verify", "note", "item_type", "box"}
        extra = set(block) - allowed
        if extra:
            raise StateError(f"{where} 含不允许字段（如 score/percentage/duration）: {', '.join(sorted(extra))}")
        for key in ("id", "self_test", "confidence", "verify", "note"):
            if key not in block:
                raise StateError(f"{where} 缺少字段 {key}")
        block_id = block["id"]
        if not isinstance(block_id, str) or not block_id.strip():
            raise StateError(f"{where}.id 必须是非空字符串")
        if block_id in seen:
            raise StateError(f"block id 重复: {block_id}")
        seen.add(block_id)
        if block["self_test"] not in SELF_TESTS:
            raise StateError(f"{where}.self_test 必须是 pass|partial|fail")
        if not _is_int(block["confidence"]) or not 1 <= block["confidence"] <= 5:
            raise StateError(f"{where}.confidence 必须是 1–5 的整数")
        if block["verify"] not in SCOREABLE | EXCLUDED:
            raise StateError(f"{where}.verify 必须是 multi-source|single-source|disputed|unverified")
        if not isinstance(block["note"], str) or len(block["note"]) > 160:
            raise StateError(f"{where}.note 必须是不超过 160 字的字符串")
        if block["self_test"] in {"partial", "fail"} and not block["note"].strip():
            raise StateError(f"{where} 为 {block['self_test']}，note 必须写一句话错因")
        item_type = block.get("item_type", "block")
        if item_type not in {"block", "word"}:
            raise StateError(f"{where}.item_type 必须是 block|word")
        if "box" in block and (not _is_int(block["box"]) or not 1 <= block["box"] <= 5):
            raise StateError(f"{where}.box 必须是 1–5 的整数")
        if item_type == "word" and "box" not in block:
            raise StateError(f"{where} 是 word，需提供 box（1–5）")
    return state


def _reason(block: dict[str, Any]) -> str:
    self_test = block["self_test"]
    confidence = block["confidence"]
    if block.get("item_type") == "word":
        box = block["box"]
        return f"{self_test} · 置信 {confidence} · Leitner 盒 {box}"
    return f"{self_test} · 置信 {confidence}"


def _bucket(block: dict[str, Any]) -> str:
    """返回 priority_review / hold / stretch。只对可计分块调用。"""
    self_test = block["self_test"]
    confidence = block["confidence"]
    if block.get("item_type") == "word":
        box = block["box"]
        if box <= 2 or self_test in {"fail", "partial"} or confidence <= 2:
            return "priority_review"
        if box >= 4 and self_test == "pass" and confidence >= 4:
            return "stretch"
        return "hold"
    if self_test in {"fail", "partial"} or confidence <= 2:
        return "priority_review"
    if self_test == "pass" and confidence >= 4:
        return "stretch"
    return "hold"


def _priority_score(block: dict[str, Any]) -> int:
    score = BASE[block["self_test"]] + (5 - block["confidence"]) * 8
    if block.get("item_type") == "word":
        score += max(0, 4 - block["box"]) * 10
    return score


def schedule(state: dict[str, Any]) -> dict[str, Any]:
    """计算调度结果。输入须已通过 validate_state。"""
    validate_state(state)
    priority_review: list[dict[str, Any]] = []
    hold: list[dict[str, Any]] = []
    stretch: list[dict[str, Any]] = []
    excluded_unscored: list[dict[str, Any]] = []
    warnings: list[str] = []

    for block in state["blocks"]:
        record = {
            "id": block["id"],
            "self_test": block["self_test"],
            "confidence": block["confidence"],
            "verify": block["verify"],
            "note": block["note"],
            "item_type": block.get("item_type", "block"),
            "reason": _reason(block),
            "priority_score": _priority_score(block) if block["verify"] in SCOREABLE else None,
            "excluded_reason": None,
        }
        if block.get("item_type") == "word":
            record["box"] = block["box"]
        if block["verify"] in SCOREABLE:
            bucket = _bucket(block)
            record["bucket"] = bucket
            {"priority_review": priority_review, "hold": hold, "stretch": stretch}[bucket].append(record)
        else:
            record["bucket"] = "excluded_unscored"
            record["excluded_reason"] = "verification_gate"
            excluded_unscored.append(record)
            warnings.append(f"{block['id']} 的核实状态为 {block['verify']}，已排除出得分与调度；请先核实或移出得分点。")

    priority_review.sort(key=lambda item: (-item["priority_score"], item["id"]))
    stretch.sort(key=lambda item: (-item["confidence"], item["priority_score"], item["id"]))
    hold.sort(key=lambda item: item["id"])
    excluded_unscored.sort(key=lambda item: item["id"])

    return {
        "round": state["round"],
        "next_round": state["round"] + 1,
        "summary": {
            "total": len(state["blocks"]),
            "priority_review": len(priority_review),
            "hold": len(hold),
            "stretch": len(stretch),
            "excluded_unscored": len(excluded_unscored),
        },
        "priority_review": priority_review,
        "hold": hold,
        "stretch": stretch,
        "excluded_unscored": excluded_unscored,
        "warnings": warnings,
    }


def _action_text(block: dict[str, Any]) -> str:
    if block["self_test"] == "fail":
        return "先做最小补丁，只补缺口；换情境平行题重测；仍不过则降级。"
    if block["self_test"] == "partial":
        if block.get("item_type") == "word":
            return "先默写本盒单词，错词回到盒 1；对了也不拉长间隔。"
        return "先做 1 道平行题；通过升级 pass，不通过按 fail 补丁。"
    if block["item_type"] == "word":
        return "抽默本盒单词；通过后再考虑升盒。"
    return "先闭卷抽 1 题；不过按 fail 处理，过了再议拉长。"


def render_text(result: dict[str, Any]) -> str:
    lines: list[str] = []
    summary = result["summary"]
    lines.append("exam-review-coach · 调度结果")
    lines.append(f"当前轮：{result['round']} → 下一轮：{result['next_round']}")
    lines.append(
        " | ".join(
            [
                f"已记录 {summary['total']} 块",
                f"优先回补 {summary['priority_review']}",
                f"常规推进 {summary['hold']}",
                f"可拉长间隔 {summary['stretch']}",
                f"核实闸门排除 {summary['excluded_unscored']}",
            ]
        )
    )
    lines.append("排序只看 self_test 与 confidence（单词模块加 Leitner box）；不读取 score/percentage/duration。")

    def section(title: str, rows: list[dict[str, Any]], empty: str, action: bool = False) -> None:
        lines.append("")
        lines.append(title)
        if not rows:
            lines.append(f"  （{empty}）")
            return
        for index, row in enumerate(rows, start=1):
            lines.append(f"{index}. {row['id']}  [{row['reason']}]")
            if row["note"]:
                lines.append(f"   错因/提示：{row['note']}")
            if action:
                lines.append(f"   动作：{_action_text(row)}")

    section("下一轮优先回补（按优先级）", result["priority_review"], "无；本轮没有 fail/partial/低信心块", action=True)
    section("常规推进（pass · 置信 3）", result["hold"], "无", action=False)
    section("可拉长间隔（pass · 置信 ≥4）", result["stretch"], "无", action=False)
    section("核实闸门排除（不计分，不进入得分与调度）", result["excluded_unscored"], "无", action=False)

    if result["warnings"]:
        lines.append("")
        lines.append("提醒")
        for warning in result["warnings"]:
            lines.append(f"- {warning}")
    lines.append("")
    return "\n".join(lines)


def load_state(path: str) -> dict[str, Any]:
    if path == "-":
        raw = sys.stdin.read()
        source = "stdin"
    else:
        file_path = Path(path)
        if not file_path.exists():
            raise StateError(f"文件不存在: {file_path}")
        raw = file_path.read_text(encoding="utf-8-sig")
        source = str(file_path)
    try:
        state = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise StateError(f"{source} 不是合法 JSON: {exc}") from exc
    return validate_state(state)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="schedule.py",
        description="读取 state.json，输出下一轮优先回补与可拉长间隔列表。",
    )
    parser.add_argument("state", help="state.json 路径；用 - 从标准输入读取")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出机器可读 JSON")
    args = parser.parse_args(argv)

    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8")
        result = schedule(load_state(args.state))
    except StateError as exc:
        print(f"state 校验失败：{exc}", file=sys.stderr)
        return 2
    if args.as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_text(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
