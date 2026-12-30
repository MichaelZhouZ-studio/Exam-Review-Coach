# -*- coding: utf-8 -*-
"""示例资产与文档契约的静态测试（不依赖浏览器与第三方包）。"""
from __future__ import annotations

import base64
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "examples" / "demo"

REQUIRED_FILES = [
    ROOT / "SKILL.md",
    ROOT / "README.md",
    ROOT / "LICENSE",
    ROOT / "NOTICE",
    ROOT / "references" / "retrieval-and-spacing.md",
    ROOT / "references" / "interleaving.md",
    ROOT / "references" / "feynman-and-self-explanation.md",
    ROOT / "references" / "verification.md",
    ROOT / "assets" / "working-layer-template.md",
    ROOT / "assets" / "state.schema.json",
    ROOT / "assets" / "state.example.json",
    ROOT / "assets" / "html-template.md",
    ROOT / "assets" / "typst-handbook.typ",
    ROOT / "assets" / "typst-handbook.md",
    ROOT / "scripts" / "schedule.py",
    ROOT / "scripts" / "build_pdf.py",
    ROOT / "scripts" / "embed_print.py",
    ROOT / "tests" / "test_schedule.py",
    DEMO / "source-pack.md",
    DEMO / "working-layer.md",
    DEMO / "state.json",
    DEMO / "schedule-output.txt",
    DEMO / "round-1.html",
    DEMO / "handbook.typ",
    DEMO / "handbook.pdf",
]


def load_course() -> dict:
    html = (DEMO / "round-1.html").read_text(encoding="utf-8")
    match = re.search(
        r'<script type="application/json" id="course-data">(.*?)</script>',
        html,
        flags=re.S,
    )
    if not match:
        raise AssertionError("round-1.html 缺少 course-data JSON 区块")
    return json.loads(match.group(1))


class DemoAssetsTest(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        missing = [str(p.relative_to(ROOT)) for p in REQUIRED_FILES if not p.exists()]
        self.assertEqual(missing, [], f"缺少交付文件: {missing}")

    def test_state_matches_between_demo_and_example(self) -> None:
        demo = json.loads((DEMO / "state.json").read_text(encoding="utf-8"))
        example = json.loads((ROOT / "assets" / "state.example.json").read_text(encoding="utf-8"))
        self.assertEqual(demo, example)
        self.assertEqual(set(demo), {"round", "blocks"})
        self.assertEqual(demo["round"], 1)
        allowed = {"id", "self_test", "confidence", "verify", "note"}
        forbidden = {"score", "percentage", "duration"}
        for block in demo["blocks"]:
            self.assertTrue(set(block) <= allowed)
            self.assertFalse(set(block) & forbidden)
            self.assertIn(block["self_test"], {"pass", "partial", "fail"})
            self.assertIn(block["verify"], {"multi-source", "single-source", "disputed", "unverified"})
            self.assertIsInstance(block["confidence"], int)
            self.assertTrue(1 <= block["confidence"] <= 5)
            self.assertLessEqual(len(block["note"]), 160)
            if block["self_test"] in {"partial", "fail"}:
                self.assertTrue(block["note"].strip(), f"{block['id']} 的 partial/fail 缺少错因")

    def test_schema_forbids_scores_and_unscored_requires_verify(self) -> None:
        schema = json.loads((ROOT / "assets" / "state.schema.json").read_text(encoding="utf-8"))
        raw = json.dumps(schema, ensure_ascii=False)
        for key in ('"score"', '"percentage"', '"duration"'):
            self.assertNotIn(key, raw)
        block = schema["$defs"]["block"]
        self.assertFalse(block["additionalProperties"])
        props = block["properties"]
        for key in ("id", "self_test", "confidence", "verify", "note"):
            self.assertIn(key, props)
        self.assertEqual(
            props["verify"]["enum"],
            ["multi-source", "single-source", "disputed", "unverified"],
        )
        self.assertIn("只有前两项可进入得分与调度", props["verify"]["description"])

    def test_html_course_data_contract(self) -> None:
        course = load_course()
        self.assertEqual(course["meta"]["courseId"], "demo-learning-science")
        self.assertEqual(course["meta"]["round"], 1)
        blocks = course["blocks"]
        self.assertEqual(
            [b["id"] for b in blocks],
            ["b1-retrieval", "b2-spacing", "b3-interleaving", "b4-self-explanation"],
        )
        for block in blocks:
            self.assertIn(block["verify"], {"multi-source", "single-source"})
            self.assertIn("anchor", block)
            self.assertTrue(block["skeleton"])
            self.assertEqual(len(block["soul"]), 3)
            self.assertGreaterEqual(len(block["test"]), 4)
            types = [q["type"] for q in block["test"]]
            self.assertIn("因果链填空", types)
            self.assertTrue(any(t.startswith("为什么") for t in types))
            self.assertTrue(block["criteria"].get("pass"))
            self.assertTrue(block["criteria"].get("partial"))
            self.assertTrue(block["criteria"].get("fail"))
            self.assertTrue(block["failBranch"])
            for q in block["test"]:
                self.assertTrue(q.get("scorable"))
                self.assertTrue(q["points"], f"{q['id']} 缺少采分点")
                self.assertNotIn(q["answer"], q["prompt"], f"{q['id']} 题干泄露答案")
                for point in q["points"]:
                    self.assertNotIn(point, q["prompt"], f"{q['id']} 题干泄露采分点")
                for point in q["points"]:
                    self.assertNotIn("未外部核实", point)
                    self.assertNotIn("所有言语材料都稳定有效", point)

        unscored = course["unscored"]
        self.assertEqual(len(unscored), 1)
        self.assertEqual(unscored[0]["verify"], "unverified")
        self.assertIn("原文如此", unscored[0]["source"])

    def test_html_is_offline_and_interactive(self) -> None:
        html = (DEMO / "round-1.html").read_text(encoding="utf-8")
        self.assertNotRegex(html, r"<script[^>]+\bsrc=")
        self.assertNotRegex(html, r"<link[^>]+stylesheet")
        self.assertNotIn("@import", html)
        self.assertNotIn("fetch(", html)
        self.assertNotIn("XMLHttpRequest", html)
        self.assertNotRegex(html, r"https?://")
        # 答案默认收起，打印强制展开
        self.assertRegex(html, r"\.answer-body\s*\{\s*display:\s*none;")
        self.assertRegex(html, r"\.answer\.open\s+\.answer-body\s*\{\s*display:\s*block;")
        self.assertIn("@media print", html)
        self.assertRegex(html, r"\.answer-body\s*\{[^}]*display:\s*block\s*!important", re.S)
        # 状态与备份
        self.assertIn("localStorage", html)
        self.assertIn("FileReader", html)
        self.assertIn('type="file"', html)
        self.assertIn("Blob", html)
        self.assertIn("download", html)
        self.assertIn('aria-expanded="false"', html)
        self.assertIn('name="viewport"', html)
        # 不展示总分、百分比或排名
        self.assertNotIn("总分", html.replace("不写总分", "").replace("不记录总分", "").replace("不回填整张卷子的总分", ""))
        self.assertNotIn("百分比", html.replace("不计算分数或百分比", "").replace("不显示总分、百分比", ""))
        # 自评控件与不计分区
        self.assertIn('data-field="self_test"', html)
        self.assertIn('data-field="confidence"', html)
        self.assertIn('data-field="note"', html)
        self.assertIn("原文与存疑（不计分）", html)
        self.assertIn("initialState", json.dumps(load_course(), ensure_ascii=False))
        self.assertEqual(course_round := load_course()["initialState"]["round"], 1)
        self.assertEqual(course_round, 1)

    def test_print_uses_typst_toolchain(self) -> None:
        """正式打印由 HTML 内嵌的 Typst 定版 PDF 承担，浏览器直打仅兜底。"""
        builder = ROOT / "scripts" / "build_pdf.py"
        embedder = ROOT / "scripts" / "embed_print.py"
        companion = DEMO / "handbook.typ"
        pdf = DEMO / "handbook.pdf"
        template = ROOT / "assets" / "typst-handbook.typ"
        self.assertTrue(builder.is_file(), "缺少 scripts/build_pdf.py")
        self.assertTrue(embedder.is_file(), "缺少 scripts/embed_print.py")
        self.assertTrue(companion.is_file(), "缺少 HTML 配套 handbook.typ")
        self.assertEqual(
            companion.read_text(encoding="utf-8"),
            template.read_text(encoding="utf-8"),
            "配套 handbook.typ 应与模板同源",
        )
        builder_src = builder.read_text(encoding="utf-8")
        for needle in ["typst", "compile", "TYPST_BIN", "--json", "--png", "footer_stable", '"metadata"']:
            self.assertIn(needle, builder_src)
        embedder_src = embedder.read_text(encoding="utf-8")
        for needle in ["base64", "handbook-typ", "handbook-pdf-base64", "幂等"]:
            self.assertIn(needle, embedder_src)
        self.assertIn("counter(page).final()", template.read_text(encoding="utf-8"))

        html = (DEMO / "round-1.html").read_text(encoding="utf-8")
        embedded = re.search(
            r'<script type="text/plain" id="handbook-typ">\n(.*?)</script>', html, re.S
        )
        self.assertIsNotNone(embedded, "HTML 缺少内嵌的配套 Typst 源")
        self.assertEqual(embedded.group(1), companion.read_text(encoding="utf-8"))
        embedded_pdf = re.search(
            r'<script type="text/plain" id="handbook-pdf-base64">\n(.*?)</script>', html, re.S
        )
        self.assertIsNotNone(embedded_pdf, "HTML 缺少内嵌的定版 PDF")
        self.assertEqual(base64.b64decode(embedded_pdf.group(1)), pdf.read_bytes())
        self.assertIn('id="btn-print">打印 / 存 PDF</button>', html)
        self.assertNotIn("打印版源 (.typ)", html)
        self.assertIn('id="btn-browser-print"', html)
        self.assertIn("$(\"btn-print\").addEventListener(\"click\", handleDownloadPdf)", html)
        self.assertIn("$(\"btn-browser-print\").addEventListener(\"click\", function () { window.print(); })", html)
        self.assertIn("#btn-browser-print", html.split("@media print")[1])

        for script in (builder, embedder):
            proc = subprocess.run(
                [sys.executable, str(script), "--help"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_typst_document_metadata(self) -> None:
        """交付的 .typ 必须带文档信息部件，导出 PDF 属性不得空白。"""
        for path in (ROOT / "assets" / "typst-handbook.typ", DEMO / "handbook.typ"):
            typ = path.read_text(encoding="utf-8")
            self.assertIn("#set document(", typ, f"{path.name} 缺少 #set document(...)")
            for field in ("title:", "author:", "description:", "keywords:"):
                self.assertIn(field, typ, f"{path.name} 缺少文档信息字段 {field}")
        builder_src = (ROOT / "scripts" / "build_pdf.py").read_text(encoding="utf-8")
        self.assertIn('"metadata"', builder_src)
        self.assertIn("#set document(", builder_src)

        try:
            import pymupdf  # type: ignore
        except ImportError:
            pass
        else:
            doc = pymupdf.open(DEMO / "handbook.pdf")
            for field in ("title", "author", "subject", "keywords"):
                self.assertTrue((doc.metadata.get(field) or "").strip(), f"示例 PDF 属性 {field} 为空")
            doc.close()

        sys.path.insert(0, str(ROOT / "scripts"))
        try:
            import build_pdf
        finally:
            sys.path.pop(0)
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            typst = build_pdf.find_typst()
            good = tmp_dir / "good.typ"
            good.write_text((ROOT / "assets" / "typst-handbook.typ").read_text(encoding="utf-8"), encoding="utf-8")
            info = build_pdf.build(good, tmp_dir / "good.pdf", typst, None, True)
            substantive = [w for w in info["warnings"] if "未安装 PyMuPDF" not in w]
            self.assertEqual(substantive, [], f"合源构建不应有实质警告：{info['warnings']}")
            metadata = info.get("metadata") or {}
            if metadata:  # PyMuPDF 可用时检查导出的 PDF 文档属性
                self.assertTrue(metadata.get("title"))
                self.assertTrue(metadata.get("author"))
                self.assertTrue(metadata.get("keywords"))

            bad = tmp_dir / "bad.typ"
            bad.write_text('#set page(paper: "a4")\n无文档信息。\n', encoding="utf-8")
            bad_info = build_pdf.build(bad, tmp_dir / "bad.pdf", typst, None, True)
            self.assertTrue(any("#set document(" in w for w in bad_info["warnings"]))
            try:
                import pymupdf  # type: ignore  # noqa: F401
            except ImportError:
                pass
            else:
                self.assertTrue(any("PDF 文档属性缺失" in w for w in bad_info["warnings"]))

    def test_typst_template_structure(self) -> None:
        typ = (ROOT / "assets" / "typst-handbook.typ").read_text(encoding="utf-8")
        for needle in [
            "cover()",
            "plan-table",
            "mnemonic-box",
            "trap-box",
            "patch-box",
            "quiz-section",
            "criteria-row",
            "三段式框架",
            "30 秒速查单页",
            "采分点",
            "答案 · 先遮住上方作答",
            "多源已核实",
            "单源已核实",
            "原文与存疑",
            "原文如此",
        ]:
            self.assertIn(needle, typ, f"Typst 模板缺少: {needle}")
        self.assertNotIn("费曼 g=0.55", typ)
        self.assertNotIn("必考题", typ.replace("不写成“预测题/必考题”", "").replace("预测题/必考题", ""))

        pdf = (DEMO / "handbook.pdf").read_bytes()
        self.assertTrue(pdf.startswith(b"%PDF"))
        self.assertGreater(len(pdf), 100_000)

    def test_no_pii_or_local_paths(self) -> None:
        email = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
        phone = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
        id_card = re.compile(r"(?<!\d)\d{17}[\dXx](?!\d)")
        local_path = re.compile(r"[A-Za-z]:\\Users\\|AppData\\Local|/Users/|Zhou\s+Michael", re.I)
        school = re.compile(r"[\u4e00-\u9fa5]{2,}(?:大学|学院|中学|小学|附属学校)")
        text_files: list[Path] = []
        for path in ROOT.rglob("*"):
            if not path.is_file():
                continue
            if path.resolve() == Path(__file__).resolve():
                continue  # 本测试文件自身包含检测用正则
            if any(part in {".git", "__pycache__"} for part in path.parts):
                continue
            if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".pyc", ".pdf"}:
                continue
            text_files.append(path)
        self.assertGreater(len(text_files), 10)
        for path in text_files:
            text = path.read_text(encoding="utf-8")
            rel = str(path.relative_to(ROOT))
            self.assertIsNone(email.search(text), f"{rel} 出现邮箱样字符串")
            self.assertIsNone(phone.search(text), f"{rel} 出现手机号样字符串")
            self.assertIsNone(id_card.search(text), f"{rel} 出现身份证样字符串")
            self.assertIsNone(local_path.search(text), f"{rel} 出现本机路径或用户名")
            self.assertIsNone(school.search(text), f"{rel} 出现疑似学校名")


if __name__ == "__main__":
    unittest.main()
