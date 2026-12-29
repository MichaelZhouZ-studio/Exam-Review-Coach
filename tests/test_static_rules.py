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
<h1>结构夹具 · 单轮静态冲刺讲义</h1>
<p>用途：考前 2 小时冲刺｜总页数：12 页｜模块数：3 章</p>
<h2>图例与体例速查</h2>
<ul><li><strong>加粗关键词</strong>：必背术语</li><li>口诀速记：绑定关键词</li>
<li>易错陷阱：错在哪 → 正确口径</li><li>答案 / 解析位置：自测题下与 PART 05</li>
<li>来源 / 补充标记：[课件] / [AI补充] 不计分</li></ul>
<h2>目录</h2>
<p>PART 01 总览与计划；PART 02 章节速记与自测；PART 03 主观题冲刺；PART 04 速记总表；PART 05 全真模拟卷与答案解析。</p>
<p>章 | 标题 | 速记卡数 | 自测题数 | 页码</p>
<h2>图例与体例说明</h2><p>完整图例与核对方式。</p>
<h2>使用说明（柔性路线）</h2>
<p>先修链 → 核心块 → 交错对比 → 模拟 → 速查；按掌握程度停留，不设硬卡点。</p>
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
<h3>章末自查清单 / 过关标准</h3><p>能默写关键词、复述因果链。</p>
<h2>PART 03 主观题冲刺</h2><p>题型、框架、采分点、示范题。</p>
<h2>PART 04 速记总表</h2><p>时间线 / 会议 / 文献 / 著作、人物、数字、易混对比。</p>
<h2>PART 05 全真模拟卷与答案解析</h2>
<p>5.1 全真模拟卷；5.2 答案速查；5.3 逐题解析：参考答案与解析。</p>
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
            "仅适用于多轮交互动态模式（对话式教练模式）中分块自测前的剧透控制",
            "单轮静态冲刺交付必须给出完整知识本体，不受“先提取后解释”限制",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少产品定位/角色边界：{needle}")

    def test_skill_version_and_five_part_skeleton(self) -> None:
        for needle in (
            "version: 1.2.0",
            "封面与图例体例页",
            "目录页（必须有）",
            "PART 01 总览与计划",
            "PART 02 章节速记与自测",
            "PART 03 主观题冲刺",
            "PART 04 速记总表",
            "PART 05 全真模拟卷与答案解析",
            "章标题、速记卡数量、自测题数量、页码",
            "目录后附图例与体例说明",
            "先修链 → 核心块 → 交错对比 → 模拟 → 速查",
            "「动作指南」是前置导引和块内过关提示，不是替代目录和正文的排程表",
            "章末自查清单 / 过关标准",
            "答案速查表与逐题解析",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少五 PART 骨架/目录规则：{needle}")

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
            "Typst → PDF（优先）",
            "打印友好单文件 HTML（次选）",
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
            "有没有封面与图例体例页、目录页和图例说明？",
            "每个 PART / 章节是否有完整可背知识本体？",
            "自测是否附答案与解析？",
            "使用说明是否喧宾夺主、把正文挤没？",
            "是否仍是纯时间表排程？",
            "是否确认未引用旧产物",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少清洁/禁止/自检规则：{needle}")

    def test_templates_and_docs_aligned(self) -> None:
        for path, needles in (
            (STATIC_TEMPLATE, (
                "封面与图例体例页", "目录页（第 2 页，必须有；按 PART 01–05 结构）",
                "图例与体例说明", "使用说明 / 动作导引", "PART 02 章节速记与自测",
                "PART 03 主观题冲刺", "PART 04 速记总表", "PART 05 全真模拟卷与答案解析",
                "【知识本体 · 必背】", "【教练批注】", "【自测 · 可选】",
                "自查清单 / 过关标准", "答案速查表", "逐题解析", "交付前自检",
            )),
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
            for name in (
                "cover_and_legend", "table_of_contents", "knowledge_body",
                "coach_annotations", "answers_with_tests", "summary_and_mock_exam",
                "guide_not_schedule", "not_pure_timetable", "no_stale_references",
            ):
                self.assertFalse(checks[name]["ok"], f"{name} 应判定不合格")

    def test_checker_rejects_missing_toc_and_rigid_minute_schedule(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            html = compliant_html()
            html = html.replace("<h2>目录</h2>", "<h2>排程</h2>")
            html = html.replace(
                "按掌握程度停留，不设硬卡点。",
                "超时 3 分钟立即进下一块；时段1：做什么动作；做到什么算过；不过怎么办。",
            )
            (root / "rigid.html").write_text(html, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["table_of_contents"]["ok"])
            self.assertFalse(checks["guide_not_schedule"]["ok"])
            self.assertFalse(checks["not_pure_timetable"]["ok"])


if __name__ == "__main__":
    unittest.main()
