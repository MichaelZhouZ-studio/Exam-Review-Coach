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
TYPST_DOC = (ROOT / "assets" / "typst-handbook.md").read_text(encoding="utf-8")
PRD = (ROOT / "PRD-exam-review-coach.md").read_text(encoding="utf-8")


def compliant_html() -> str:
    """小样例结构夹具：每章一张知识卡，内嵌徽章/易错/口诀/关联，无独立批注段与三重重复。"""
    return """<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>结构夹具</title>
<style>body{font-family:sans-serif}.card{border-radius:2mm}details>summary{cursor:pointer}
@media print { details { display: block !important } .nav { display: none } }</style></head><body>
<h1>结构夹具 · 单轮静态冲刺讲义</h1>
<p>用途：考前 2 小时冲刺｜总页数：12 页｜模块数：1 章</p>
<h2>图例与体例速查</h2>
<p>图例：<strong>加粗关键词</strong>：必背术语｜口诀速记：浅黄框，每章仅一次｜易错陷阱：紧贴对应结论｜答案 / 解析位置：判断/选择题下内联，简答集中答案区与 PART 05；中间隔注意点提示 / 遮挡线｜来源 / 补充标记：multi-source / single-source 计分，disputed / unverified 不计分；unverified 保留原文并标「原文如此，未外部核实」。推断依据：基于资料结构的推断，与核实状态分开。</p>
<h2>目录</h2>
<p>PART 01 总览与计划；PART 02 章节速记与自测；PART 03 主观题冲刺；PART 04 速记总表；PART 05 全真模拟卷与答案解析。</p>
<p>章 | 标题 | 速记卡数 | 自测题数 | 页码</p>
<p>| 01 | 结构夹具章 | 速记卡 1 张 | 自测 1 题 | P5 |</p>
<p>PART 03 主观题冲刺 P9；PART 04 速记总表 P10；PART 05 全真模拟卷与答案解析 P11。</p>
<h2>图例与体例说明</h2><p>完整图例、答案核对方式与不计分标记口径；核实状态作页脚小标，不作大标题。</p>
<h2>使用说明（柔性路线）</h2>
<p>先修链 → 核心块 → 交错对比 → 模拟 → 速查；按掌握程度停留，不设硬卡点。电子端同页可核对，打印时强制展开；折页或用卡纸盖住答案区，翻面核对。</p>
<h2>知识结构总览（概念树 / 导图骨架）</h2>
<div class="concept-tree"><p>先修链：概念 A → 概念 B → 概念 C。根节点：核心主题；分支节点卡片：章 01 关键词与因果链｜章 02 易混对比与采分点。</p></div>
<h3>PART 02 章节速记与自测</h3>
<h3>结构夹具章</h3>
<p>知识关联 / 先修：承接概念 A，后续连接概念 C｜建议时间：15 分钟｜速记卡 1 张｜自测 1 题</p>
<div class="card" data-badge="必背 ★★★">
<h4>知识卡 01 · 核心定义与因果链　必背 ★★★</h4>
<ul><li><strong>核心定义</strong>：<strong>关键词</strong>说明，完整定义不留白，明确概念边界与适用条件，保证闭卷可直接背诵。<li><strong>关键结论</strong>：结论一与结论二，逐条可背，覆盖机制、条件与边界，避免只给空泛概括或关键词堆砌。<li><strong>因果链</strong>：因为 A → 所以 B → 因此 C；机制、条件与边界完整写出，能解释变量变化带来的结果差异与例外情形。<li><strong>分类 / 对比</strong>：易混概念对照表，逐项列出定义差异、关键词与适用场景，表头浅米底细边框，直接可背可默写。<li><strong>典型案例 / 解析</strong>：案例描述与完整解析，说明案例如何对应本知识点、为何命中关键结论，并指出常见误判；解析按「情境 → 对应定义 → 机制推导 → 条件边界 → 结论」五步展开，确保读者不依赖题干提示也能独立复述。<li><strong>答题采分点</strong>：①②③，主观题可直接套用的得分点，标来源标签，不含不计分内容；每点配一句可默写关键词，便于与速记总表交叉核对。</ul>
<p class="trap-box"><strong>易错陷阱</strong>：把 A 与 B 对调 → 正确口径：先界定条件再判断机制。</p>
<p class="mnemonic-box"><strong>记忆口诀</strong>：先定边界，再推因果。</p>
</div>
<p>本章速记卡：1 张 ｜ 本章自测：1 题</p>
<h4>自测 · 可选（右上角自测记录栏：□ 全对 □ 部分 □ 不过）</h4>
<p>1. [判断] 核心定义是否必须明确概念边界与适用条件？<strong>答案 对（正解）｜解析</strong>：定义需同时给出边界与条件，避免只背关键词。</p>
<h3>章末自查清单 / 过关标准</h3><p>能默写关键词、复述因果链、说出易错陷阱正确口径。</p>
<h2>PART 03 主观题冲刺</h2>
<p>1. 推断题示例：说明概念差异并举例。<strong>推断依据</strong>：基于资料结构的推断（课件 §1）。示范题附完整答案与采分点；来源信任层级见页脚核实标记。</p>
<h2>PART 04 速记总表</h2>
<p>时间线 / 会议 / 文献 / 著作、人物、数字、易混对比四类速查表，覆盖全部章节的关键事实与易错口径。</p>
<p>速记总表行结构：类别｜条目｜一句话核心｜关键词｜易错口径｜优先级。时间线按年份顺序排列，会议与文献列出名称、年份与核心结论，人物列出所属流派与代表作，数字列出年份与统计口径，易混对比列出概念 A 与概念 B 的定义差异、关键词与口诀；考前最后一遍只读本表与各章加粗关键词即可完成速扫复核；表格内每条同时给出可默写关键词、易错口径与优先级，便于与正文逐章交叉核对，防止只记结论不记条件或把存疑条目混进得分点。</p>
<h2>PART 05 全真模拟卷与答案解析</h2>
<p>5.1 全真模拟卷（闭卷留白，题面不提示章节）</p>
<p>1. [单选] 比较两种口径并说明条件。 A. 只背结论 B. 先界定条件再推机制 C. 只看案例 D. 直接套用口诀。<strong>推断依据</strong>：基于资料结构的推断（课件 §2）。</p>
<p>2. [简答] 说明核心结论与因果链。</p>
<h3>5.2 答案速查表</h3><p>1. B｜2. 见逐题解析。</p>
<p>注意点提示 / 遮挡线：纸质用折页或卡纸遮盖以下答案区。</p>
<h3>5.3 逐题解析 · 集中答案区（紧凑列题号 + 答案要点 + 解析，不重复题干）</h3>
<p>1. <strong>答案 B（正解）｜解析</strong>：机制推导须以条件界定为前提。</p>
<p>2. <strong>采分点</strong>：① 界定条件 ② 推出机制 ③ 举例核对｜<strong>解析</strong>：漏条件是最常见错因，打印强制展开。</p>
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

    def test_skill_knowledge_card_embedded_template_and_anti_pattern(self) -> None:
        for needle in (
            "知识卡片为唯一可背知识载体",
            "删除强制独立 `【教练批注】` 章节/段落",
            "#### 知识卡 01",
            "**核心定义**",
            "**关键结论**",
            "**因果链**",
            "**典型案例 / 解析**",
            "**答题采分点**",
            "内嵌式教练引导（硬规则，禁止独立批注段复述）",
            "必背 ★★★",
            "每章只出现一次",
            "机器标签外露禁令",
            "答案 对（正解）｜解析",
            "禁止 `答。`",
            "浅米 / 浅灰表头",
            "禁止 `|—` 字符画",
            "禁止输出字面 `*...*`",
            "体育新闻学概论",
            "判定为不合格",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少知识卡内嵌模板/反模式规则：{needle}")
        self.assertNotIn("#### 2.【教练批注】", SKILL)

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
            "不得设置独立 `【教练批注】` 段",
            "不得在成品正文输出字面 `*...*`",
            "任一项不通过必须修正后再交付",
            "有没有封面与图例体例页、目录页和图例说明？",
            "每个 PART / 章节是否有完整可背知识本体？",
            "自测是否附答案与解析且格式正确？",
            "使用说明是否喧宾夺主、把正文挤没？",
            "是否仍是纯时间表排程？",
            "是否确认未引用旧产物",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少清洁/禁止/自检规则：{needle}")

    def test_skill_new_gaps_alignment(self) -> None:
        for needle in (
            "知识结构总览（前置结构视图，可折叠树或导图式骨架）",
            "结构填空自测",
            "连续两次不过时**退回要点级自测，不加码**",
            "推断依据：基于资料结构的推断",
            "不得写「预测题 / 必考题」",
            "纸电同源 · 打印强制展开",
            "`@media print`",
            "show/hide 模式或打印变体",
            "折页 / 卡纸遮盖",
            "推断依据标签与核实状态分开，不混用",
            "原文如此，未外部核实",
            "≤ 总页数 10%",
            "合计 **≥ 80%**",
            "触发条件：用户说“背单词/词汇/单词表”",
            "单词级 Leitner 盒",
            '"item_type": "word"',
            "平时不加载词汇模块",
            "不引入 Anki 等额外软件",
            "≤3 天 / 4–7 天 / >7 天",
            "不要求用户复制或回传大段 JSON 字符串",
            "纸质冲刺**：红/黄/绿勾选",
        ):
            self.assertIn(needle, SKILL, f"SKILL.md 缺少新增缺口规则：{needle}")
        self.assertIn('"round": 1', SKILL)
        for field in ("self_test", "confidence", "verify", "note"):
            self.assertIn(f'"{field}"', SKILL, f"state.json 最小字段缺 {field}")

    def test_reference_project_landings(self) -> None:
        for needle in (
            "`@media print` 强制展开",
            "`SHOW-ANSWERS` show/hide 模式或打印变体",
            "原文如此，未外部核实",
            "折页 / 卡纸遮盖动作",
            "`trap-box` 与「30 秒速查单页」",
            "全真模拟卷闭卷留白 + 答案速查表与逐题解析",
            "前置「知识结构总览」",
            "两遍编译 + PNG 逐页检查",
        ):
            self.assertIn(needle, PRD, f"PRD 参考项目落点缺：{needle}")

    def test_templates_and_docs_aligned(self) -> None:
        for path, needles in (
            (STATIC_TEMPLATE, (
                "封面与图例体例页", "目录页（第 2 页，必须有；按 PART 01–05 结构）",
                "图例与体例说明", "使用说明 / 动作导引", "知识结构总览",
                "PART 02 章节速记与自测", "PART 03 主观题冲刺", "PART 04 速记总表",
                "PART 05 全真模拟卷与答案解析", "知识卡 01", "内嵌式教练引导",
                "机器标签外露禁令", "答案 对（正解）｜解析", "集中答案区",
                "自查清单 / 过关标准", "答案速查表", "逐题解析",
                "推断依据", "原文如此，未外部核实", "折页 / 卡纸", "打印强制展开",
                "本章速记卡：", "本章自测：", "退回要点级自测", "交付前自检",
            )),
            (TYPST_DOC, (
                "模式边界（重要）", "图 1–2 黄金视觉组件", "knowledge-card",
                "summary-cards", "choice-grid", "answer-inline", "concept-tree",
                "无 HTML 三件套", "SHOW-ANSWERS", "来源信任层级", "两遍编译",
                "浅米 / 浅灰表头", "禁止 `|—`",
            )),
            ((ROOT / "assets" / "typst-handbook.typ").read_text(encoding="utf-8"), (
                "#let knowledge-card", "#let summary-cards", "#let answer-inline",
                "#let choice-grid", "#let concept-tree", "#let chapter-bar",
                "#let SHOW-ANSWERS = true", "table-head: rgb(\"#f1e8d3\")",
            )),
            ((ROOT / "assets" / "working-layer-template.md").read_text(encoding="utf-8"),
             ("mode: static-knowledge", "【知识本体 · 必背】", "启动清洁检查")),
            ((ROOT / "assets" / "html-template.md").read_text(encoding="utf-8"),
             ("只产出一个 HTML 文件", "知识本体完整内嵌", "不额外生成 `handbook.typ`",
              "@media print", "折页 / 卡纸遮盖", "答案 X（正解）｜解析")),
            ((ROOT / "README.md").read_text(encoding="utf-8"),
             ("教练引导式的静态知识库", "清洁启动", "单轮单主格式", "static-knowledge-pack.md")),
            ((ROOT / "PRD-exam-review-coach.md").read_text(encoding="utf-8"),
             ("教练引导式静态知识库", "单一主交付", "知识卡片结构")),
            ((ROOT / "references" / "retrieval-and-spacing.md").read_text(encoding="utf-8"),
             ("适用范围", "先遮答案 / 先提取后解释”不适用")),
        ):
            for needle in needles:
                self.assertIn(needle, path, f"文档未对齐：{needle}")

    def test_small_sample_one_knowledge_card_with_embedded_coach(self) -> None:
        """验收小样例：每章一张知识卡含完整内容与徽章、无独立批注段、无三重重复。"""
        html = compliant_html()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "static-pack.html").write_text(html, encoding="utf-8")
            result = check_delivery._check(root)
            self.assertTrue(result["ok"], result["checks"])
            self.assertEqual(len(result["checks"]), 24)
            self.assertEqual([c["name"] for c in result["checks"] if not c["ok"]], [])
            self.assertNotIn("【教练批注】", html)
            self.assertEqual(html.count("知识卡 01"), 1)
            self.assertEqual(html.count("记忆口诀"), 1)
            self.assertNotIn("*取舍代价*", html)
            self.assertNotIn("|—", html)
            self.assertNotIn("答。", html)
            self.assertIn("答案 对（正解）｜解析", html)
            self.assertIn("集中答案区", html)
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
            (root / "static-pack.html").write_text(compliant_html(), encoding="utf-8")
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
            for name in check_delivery.CONTENT_CHECKS:
                if name in {"typst_visual_grammar", "anti_bare_black_table_header",
                            "anti_literal_markup", "anti_ascii_tree", "anti_triple_duplication",
                            "anti_machine_labels", "answer_format_grammar"}:
                    continue  # 纯骨架/流程夹具未触发这几类样式/重复反模式
                self.assertFalse(checks[name]["ok"], f"{name} 应判定不合格")

    def test_checker_toc_counts_sync_positive_and_9_vs_6(self) -> None:
        html = compliant_html()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ok.html").write_text(html, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertTrue(checks["toc_counts_sync"]["ok"], checks["toc_counts_sync"])

        six_questions = "\n".join(
            f"<p>{i}. [判断] 简答示例题 {i}？<strong>答案 对（正解）｜解析</strong>：对应要点。</p>"
            for i in range(2, 7)
        )
        bad = (html
               .replace("自测 1 题 | P5", "自测 9 题 | P5")
               .replace("本章自测：1 题", "本章自测：6 题")
               .replace(
                   '<p>1. [判断] 核心定义是否必须明确概念边界与适用条件？<strong>答案 对（正解）｜解析</strong>：定义需同时给出边界与条件，避免只背关键词。</p>',
                   '<p>1. [判断] 核心定义是否必须明确概念边界与适用条件？<strong>答案 对（正解）｜解析</strong>：定义需同时给出边界与条件，避免只背关键词。</p>\n' + six_questions,
               ))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "mismatch.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["toc_counts_sync"]["ok"])
            self.assertIn("目录自测 9 题 vs 正文实际 6 题", checks["toc_counts_sync"]["detail"])

    def test_checker_rejects_guide_ratio_overrun(self) -> None:
        long_guide = "".join(f"<p>导引条目 {i}：先修链 → 核心块 → 交错对比 → 模拟 → 速查，逐步说明柔性路线。</p>" for i in range(60))
        bad = compliant_html().replace(
            "<h2>使用说明（柔性路线）</h2>",
            f"<h2>使用说明（柔性路线）</h2>{long_guide}",
        )
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "guide.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["guide_ratio_check"]["ok"], checks["guide_ratio_check"])
            self.assertIn("核心占比", checks["guide_ratio_check"]["detail"])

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
            for name in ("table_of_contents", "toc_counts_sync", "guide_not_schedule",
                         "not_pure_timetable"):
                self.assertFalse(checks[name]["ok"], f"{name} 应判定不合格")

    def test_checker_rejects_inference_without_basis_and_prediction_words(self) -> None:
        bad = (compliant_html()
               .replace("<strong>推断依据</strong>：基于资料结构的推断（课件 §1）", "")
               .replace("<strong>推断依据</strong>：基于资料结构的推断（课件 §2）", "")
               .replace("PART 05 全真模拟卷与答案解析", "PART 05 全真模拟卷与答案解析（必考题）"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "inference.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["inference_basis_tags"]["ok"], checks["inference_basis_tags"])

    def test_checker_rejects_missing_structure_print_and_verification(self) -> None:
        bad = (compliant_html()
               .replace("<h2>知识结构总览（概念树 / 导图骨架）</h2>", "<h2>占位</h2>")
               .replace('<div class="concept-tree"><p>先修链：概念 A → 概念 B → 概念 C。根节点：核心主题；分支节点卡片：章 01 关键词与因果链｜章 02 易混对比与采分点。</p></div>', "<p>占位</p>")
               .replace("@media print { details { display: block !important } .nav { display: none } }", "")
               .replace("「原文如此，未外部核实」", ""))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "gaps.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["knowledge_structure_overview"]["ok"])
            self.assertFalse(checks["print_answers_expanded"]["ok"])
            self.assertFalse(checks["verification_four_states"]["ok"])

    def test_checker_rejects_standalone_coach_and_triple_duplication(self) -> None:
        bad = (compliant_html()
               .replace('<p class="trap-box"><strong>易错陷阱</strong>：把 A 与 B 对调 → 正确口径：先界定条件再判断机制。</p>', "")
               .replace('<p class="mnemonic-box"><strong>记忆口诀</strong>：先定边界，再推因果。</p>', "")
               .replace(
                   "<h3>章末自查清单 / 过关标准</h3>",
                   "<h4>2.【教练批注】</h4><p><strong>高频考点</strong>：加粗关键词｜<strong>易错陷阱</strong>：A 与 B 对调｜<strong>记忆口诀</strong>：先定边界，再推因果｜<strong>知识关联</strong>：概念 A｜<strong>优先级</strong>：必背 ★★★</p>"
                   "<p>本章速记卡汇总：<strong>核心定义</strong>：<strong>关键词</strong>说明，完整定义不留白，明确概念边界与适用条件，保证闭卷可直接背诵。<strong>关键结论</strong>：结论一与结论二，逐条可背，覆盖机制、条件与边界，避免只给空泛概括或关键词堆砌。</p>"
                   "<h3>章末自查清单 / 过关标准</h3>",
               ))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "coach-dup.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["coach_annotations"]["ok"], checks["coach_annotations"])
            self.assertFalse(checks["anti_triple_duplication"]["ok"], checks["anti_triple_duplication"])
            self.assertIn("独立【教练批注】段", checks["anti_triple_duplication"]["detail"])

    def test_checker_rejects_literal_stars_ascii_tree_and_machine_headings(self) -> None:
        bad = (compliant_html()
               .replace("明确概念边界与适用条件，保证闭卷可直接背诵", "*取舍代价* 与明确概念边界与适用条件，保证闭卷可直接背诵")
               .replace("根节点：核心主题；分支节点卡片：章 01 关键词与因果链｜章 02 易混对比与采分点。", "根节点<br>|— 章 01 关键词与因果链<br>|— 章 02 易混对比")
               .replace("<h4>知识卡 01 · 核心定义与因果链　必背 ★★★</h4>", "<h4>S1 · PART 02·01 核心定义与因果链　必背 ★★★</h4>")
               .replace("<h3>结构夹具章</h3>", "<h3>unverified 结构夹具章</h3>"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "anti.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            for name in ("anti_literal_markup", "anti_ascii_tree", "anti_machine_labels"):
                self.assertFalse(checks[name]["ok"], f"{name} 应判定不合格")

    def test_checker_rejects_black_table_header_and_answer_stem_duplication(self) -> None:
        bad = (compliant_html()
               .replace(".card{border-radius:2mm}", ".card{border-radius:2mm}th{background:#000;color:#fff}")
               .replace("<p>2. <strong>采分点</strong>：① 界定条件 ② 推出机制 ③ 举例核对｜<strong>解析</strong>：漏条件是最常见错因，打印强制展开。</p>",
                        "<p>2. 答。2. [简答] 说明核心结论与因果链。<strong>采分点</strong>：① 界定条件 ② 推出机制｜<strong>解析</strong>：漏条件是最常见错因。</p>"))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bad-style.html").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["anti_bare_black_table_header"]["ok"])
            self.assertFalse(checks["anti_literal_markup"]["ok"])
            self.assertFalse(checks["answer_format_grammar"]["ok"])

    def test_checker_enforces_typst_visual_and_answers_separation(self) -> None:
        """反面案例（2026-12-29 新闻摄影）：默认字体 + 0.65em 行距 + 三页前置 + 题下紧跟答案。"""
        bad_typ = """#let FONTSET = "founder"
#let F-BODY = "SimSun"
#let F-HEAD = "Microsoft YaHei"
#set text(font: F-BODY, size: 9.4pt)
#set par(leading: 0.65em, spacing: 0.55em)
#show strong: set text(font: F-HEAD, weight: "bold")
#pagebreak()#pagebreak()#pagebreak()
目录与图例与体例说明与使用说明与知识结构总览；强制展开；折页或卡纸；
集中答案区；注意点提示 / 遮挡线；multi-source / single-source / disputed / unverified；
原文如此，未外部核实；推断依据：基于资料结构的推断；
PART 01 总览；PART 02 章节；PART 03 主观题；PART 04 速记总表；PART 05 全真模拟卷；
速记总表：时间线 / 会议 / 人物 / 数字 / 易混对比；全真模拟卷 / 答案速查 / 逐题解析；
核心定义 / 关键结论 / 因果链 / 分类 / 对比 / 典型案例 / 解析 / 答题采分点；
高频考点 / 易错陷阱 / 记忆口诀 / 知识关联 / 优先级；加粗关键词 / 口诀速记 / 答案 / 解析位置 / 来源 / 补充标记；
本章速记卡：1 张 ｜ 本章自测：1 题
| 章 | 标题 | 速记卡数 | 自测题数 | 页码 |
| 01 | 示例章 | 1 | 1 | P5 |
1.【知识本体 · 必背】
1. 简答示例题？
   参考答案：紧跟题下的答案。解析：采分依据。
自查清单 / 过关标准：能复述。
"""
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "bad.typ").write_text(bad_typ, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["typst_visual_grammar"]["ok"])
            for token in ("SimSun", "0.65", "前置硬分页", "weight"):
                self.assertIn(token, checks["typst_visual_grammar"]["detail"])
            self.assertFalse(checks["print_answers_expanded"]["ok"])
            self.assertIn("简答紧跟答案=True", checks["print_answers_expanded"]["detail"])

    def test_checker_rejects_typst_dark_header_and_literal_star_in_string(self) -> None:
        typ = (ROOT / "assets" / "typst-handbook.typ").read_text(encoding="utf-8")
        bad = typ.replace('table-head: rgb("#f1e8d3")', 'table-head: rgb("#111111")')
        bad = bad.replace('#let DOC-DESC = "学习科学导论示例：', '#let DOC-DESC = "*取舍代价* 学习科学导论示例：')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "dark.typ").write_text(bad, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertFalse(checks["anti_bare_black_table_header"]["ok"])
            self.assertFalse(checks["anti_literal_markup"]["ok"])
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "template.typ").write_text(typ, encoding="utf-8")
            checks = {c["name"]: c for c in check_delivery._check(root)["checks"]}
            self.assertTrue(checks["anti_bare_black_table_header"]["ok"])
            self.assertTrue(checks["anti_literal_markup"]["ok"])
            self.assertTrue(checks["typst_visual_grammar"]["ok"], checks["typst_visual_grammar"])


if __name__ == "__main__":
    unittest.main()
