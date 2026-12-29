#!/usr/bin/env python3
"""把配套 .typ 与已编译的定版 PDF 内嵌进单文件 HTML（exam-review-coach 工具包）。

用途：HTML 点「打印 / 存 PDF」直接下载内嵌的 Typst 定版 PDF，无需再过 agent
转换，也避免浏览器 window.print() 的断页问题。内联的是纯文本与 base64，
HTML 仍保持单文件离线自包含，不联网、不依赖外部文件。

用法：
    python scripts/embed_print.py HTML --typ handbook.typ --pdf handbook.pdf

幂等：重复执行会替换已存在的内嵌块，不会叠加。
"""
from __future__ import annotations

import argparse
import base64
import re
import sys
from pathlib import Path


class EmbedError(Exception):
    """可预期的参数或内容错误。"""


TYP_BLOCK = 'script type="text/plain" id="handbook-typ"'
PDF_BLOCK = 'script type="text/plain" id="handbook-pdf-base64"'


def replace_or_append(html: str, block_id: str, payload: str) -> str:
    """替换指定 id 的 text/plain script 块；不存在则插在 </body> 前。"""
    pattern = re.compile(rf'<script type="text/plain" id="{re.escape(block_id)}">.*?</script>', re.S)
    block = f'<script type="text/plain" id="{block_id}">\n{payload}</script>'
    if pattern.search(html):
        return pattern.sub(lambda _: block, html, count=1)
    if html.count("</body>") != 1:
        raise EmbedError("HTML 缺少唯一的 </body>，无法插入内嵌块")
    return html.replace("</body>", block + "\n</body>", 1)


def embed(html_path: Path, typ_path: Path | None, pdf_path: Path | None) -> dict[str, int]:
    if not html_path.is_file():
        raise EmbedError(f"HTML 文件不存在：{html_path}")
    html = html_path.read_text(encoding="utf-8")
    sizes: dict[str, int] = {}

    if typ_path is not None:
        if not typ_path.is_file():
            raise EmbedError(f"Typst 源文件不存在：{typ_path}")
        typ = typ_path.read_text(encoding="utf-8")
        if "</script" in typ.lower():
            raise EmbedError("Typst 源包含 </script，无法安全内嵌")
        html = replace_or_append(html, "handbook-typ", typ)
        sizes["typ"] = len(typ.encode("utf-8"))

    if pdf_path is not None:
        if not pdf_path.is_file():
            raise EmbedError(f"PDF 文件不存在：{pdf_path}")
        raw = pdf_path.read_bytes()
        if not raw.startswith(b"%PDF"):
            raise EmbedError(f"不是有效的 PDF：{pdf_path}")
        b64 = base64.b64encode(raw).decode("ascii")
        html = replace_or_append(html, "handbook-pdf-base64", b64)
        sizes["pdf"] = len(raw)
        sizes["pdf_base64"] = len(b64)

    html_path.write_text(html, encoding="utf-8", newline="\n")
    sizes["html"] = html_path.stat().st_size
    return sizes


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="将 .typ 与定版 .pdf 内嵌进单文件 HTML")
    parser.add_argument("html", type=Path, help="目标单文件 HTML")
    parser.add_argument("--typ", type=Path, help="配套 Typst 打印源")
    parser.add_argument("--pdf", type=Path, help="两遍编译并页检通过的定版 PDF")
    args = parser.parse_args(argv)
    if args.typ is None and args.pdf is None:
        parser.error("至少提供 --typ 或 --pdf")
    try:
        sizes = embed(args.html, args.typ, args.pdf)
    except EmbedError as exc:
        print(f"内嵌失败：{exc}", file=sys.stderr)
        return 1
    print(f"已内嵌到 {args.html}：{sizes}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
