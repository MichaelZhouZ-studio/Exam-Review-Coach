# -*- coding: utf-8 -*-
"""静态知识库模式规则与交付自检的静态回归测试（不生成讲义、不联网）。"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import check_delivery  # noqa: E402


SKILL = (ROOT / "SKILL.md").read_text(encoding="utf-8")
STATIC_TEMPLATE = (ROOT / "assets" / "static-knowledge-pack.md").read_text(encoding="utf-8")


def compliant_html() -> str:
    """仅作结构校验用的最小夹具，不含真实科目内容。"""
    return """<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>结构夹具</title>
<style>body{font-family:sans-serif}@media print{.nav{display:none}}</style></head><body>
<h1>结构夹具</h1><p>开头导览：★★★ 必背 → ★★ 次背 → ★ 速扫。</p>
<h2>模块 01</h2>
<h3>1.【知识本体 · 必背】</h3>
<ul><li><strong>核心定义</strong>：<b>关键词</b>说明</li><li><strong>关键结论</strong>：结论一</li>
<li><strong>因果链</strong>：因为 A → 所以 B → 因此 C</li><li><strong>分类 / 对比</strong>：对照表</li>
<li><strong>典型案例 / 解析</strong>：案例与完整解析</li><li><strong>答题采分点</strong>：①②③</li></ul>
<h3>2.【教练批注】</h3>
<ul><li><strong>高频考点</strong>：常考处</li><li><strong>易错陷阱</strong>：错在哪 → 正确口径</li>
<li><strong>记忆口诀</strong>：短口诀</li><li><strong>知识关联</strong>：与先修章对应</li>
<li><strong>优先级</strong>：★★★</li></ul>
<h3>3.【自测 · 可选】</h3>
<p>1. 简答示例题？</p><p><strong>参考答案</strong>：完整答案</p><p><strong>解析</strong>：采分依据</p>
<h2>速记卡与速记总表</h2><p>口诀 + 易错陷阱 + 优先级</p>
<h2>附录（动作指南）</h2><p>极简导览；不过怎么办：回看对应知识本体。</p>
</body></html>"""


class StaticRulesTest(unittest.TestCase):
    def test_skill_product_positioning_and_role_boundary(self) -> None:
        for needle in (
            "这不是“只提问不给答案的教练”",
            "也不是“只有知识点没有引导的题库”",
            "教练引导式的静态知识库",
            "完整可背知识本体",
            "嵌入式教练批注",
            "附带答案解析的可选自测",
            "不通过「留白/空骨架」体现",
            "知识呈现教练",
            "静态知识库模式例外",
            "仅适用于对话式教练模式",
            "静态知识库模式不受此限",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少产品定位/角色边界：{needle}")

    def test_skill_rounds_and_single_main_format(self) -> None:
        for needle in (
            "考前 2 小时冲刺",
            "单轮复习",
            "不足 30 分钟",
            "同一套单轮静态冲刺包",
            "只改变同一静态包内的阅读优先级",
            "不得另起一套只有流程",
            "单一主交付",
            "不得同时冗余输出 HTML + Typst + PDF 三件套",
            "知识本体必须**完整内嵌在页面中**",
            "作为**同一主交付的 `@media print` 打印样式或同源派生物**",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少轮次/格式规则：{needle}")

    def test_skill_three_layer_template_and_anti_pattern(self) -> None:
        for needle in (
            "1.【知识本体 · 必背】",
            "2.【教练批注】",
            "3.【自测 · 可选】",
            "**核心定义**",
            "**关键结论**",
            "**因果链**",
            "**分类 / 对比**",
            "**典型案例 / 解析**",
            "**答题采分点**",
            "**高频考点**",
            "**易错陷阱**",
            "**记忆口诀**",
            "**知识关联**",
            "**优先级**",
            "**参考答案**",
            "**解析**",
            "速记卡 + **加粗关键词** + 口诀 + 易错陷阱 + 自测及答案解析 + 主观题采分点 + 速记总表",
            "体育新闻学概论",
            "判定为不合格",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少三层模板/反面案例：{needle}")

    def test_skill_clean_start_prohibitions_and_self_check(self) -> None:
        for needle in (
            "强制清洁检查",
            "新建干净目录，或把旧产物整体移入 `archive/`",
            "禁止把旧坏产物当作内容来源做增量修补",
            "只从原始课件 / 资料重新提取",
            "不得以“先提取后解释”“先自测再学”为由留空知识本体",
            "不得用动作指南、时间表",
            "不得在单轮静态模式下输出 HTML + Typst + PDF 多套冗余交付",
            "不得出现无参考答案与解析的自测题",
            "任一项不通过必须修正后再交付",
            "每个模块是否有完整知识本体",
            "自测是否全部紧跟参考答案与解析",
            "是否只交付单一主格式",
            "动作指南 / 时间表 / 不过分支是否仅为开头导览或附录",
            "是否确认未引用旧产物",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少清洁/禁止/自检规则：{needle}")

    def test_templates_and_docs_aligned(self) -> None:
        for path, needles in (
            (STATIC_TEMPLATE, ("【知识本体 · 必背】", "【教练批注】", "【自测 · 可选】", "速记总表", "交付自检")),
            ((ROOT / "assets" / "working-layer-template.md").read_text(encoding="utf-8"),
             ("mode: static-knowledge", "【知识本体 · 必背】", "启动清洁检查")),
            ((ROOT / "assets" / "html-template.md").read_text(encoding="utf-8"),
             ("只产出一个 HTML 文件", "知识本体完整内嵌", "不额外生成 `handbook.typ`")),
            ((ROOT / "assets" / "typst-handbook.md").read_text(encoding="utf-8"),
             ("模式边界（重要）", "不适用本条", "无 HTML 三件套")),
            ((ROOT / "README.md").read_text(encoding="utf-8"),
             ("教练引导式的静态知识库", "清洁启动", "单轮单主格式", "static-knowledge-pack.md")),
            ((ROOT / "PRD-exam-review-coach.md").read_text(encoding="utf-8"),
             ("教练引导式静态知识库", "单一主交付", "三层结构")),
            ((ROOT / "references" / "retrieval-and-spacing.md").read_text(encoding="utf-8"),
             ("适用范围", "先遮答案 / 先提取后解释”不适用")),
        ):
            for needle in needles:
                self.assertIn(needle, path, f"文档未对齐：{needle}")

    def test_checker_accepts_compliant_single_main_delivery(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "static-pack.html").write_text(compliant_html(), encoding="utf-8")
            result = check_delivery._check(root)
            self.assertTrue(result["ok"], result["checks"])
            self.assertEqual([c["name"] for c in result["checks"] if not c["ok"]], [])
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "check_delivery.py"), str(root), "--mode", "static", "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            self.assertTrue(json.loads(proc.stdout)["ok"])

    def test_checker_rejects_stale_artifacts_and_triple_delivery(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            html = compliant_html()
            (root / "static-pack.html").write_text(html, encoding="utf-8")
            (root / "handbook.typ").write_text("#set page(paper: \"a4\")\n", encoding="utf-8")
            (root / "handbook.pdf").write_bytes(b"%PDF-1.4\n")
            (root / "state.json").write_text('{"round": 1, "blocks": []}', encoding="utf-8")
            (root / "working-layer.md").write_text("# 旧工作层\n", encoding="utf-8")
            (root / "archive").mkdir()
            (root / "archive" / "old.html").write_text("旧版产物", encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["clean_start"]["ok"])
            self.assertFalse(checks["single_main_format"]["ok"])
            self.assertIn("state.json", checks["clean_start"]["detail"])
            self.assertIn("handbook.typ", checks["single_main_format"]["detail"])

    def test_checker_rejects_skeleton_flow_doc_and_answerless_tests(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            flow_table = "".join(
                f"<p>时段{i}：做什么动作；做到什么算过；不过怎么办。</p>" for i in range(60)
            )
            bad = f"""<!doctype html><html><body>
            <h1>期末动作讲义</h1>{flow_table}
            <h2>模块 01 骨架（不展开）</h2><p>关键词 1｜关键词 2</p>
            <h2>自测题</h2><p>1. 请回答？</p>
            <p>详见旧版 state.json 与 handbook.pdf 的答案。</p>
            </body></html>"""
            (root / "action-only.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            for name in ("knowledge_body", "coach_annotations", "answers_with_tests",
                         "action_guide_appendix", "no_stale_references"):
                self.assertFalse(checks[name]["ok"], f"{name} 应判定不合格")


if __name__ == "__main__":
    unittest.main()
