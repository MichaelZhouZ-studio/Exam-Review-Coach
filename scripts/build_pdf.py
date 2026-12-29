#!/usr/bin/env python3
"""Typst → PDF 两遍构建与页检工具（exam-review-coach 工具包）。

用途：把 HTML 交互层的配套 Typst 打印源编译成 PDF，避免浏览器 window.print()
的分页/断页问题。只做编译与页检，不修改 Typst 源，也不联网。

用法：
    python scripts/build_pdf.py SOURCE.typ [OUTPUT.pdf]
    python scripts/build_pdf.py SOURCE.typ OUTPUT.pdf --png page-check-dir
    python scripts/build_pdf.py SOURCE.typ OUTPUT.pdf --json

依赖：Typst CLI（自动从 PATH、TYPST_BIN 或本机常见安装目录发现）；
      页检与 PNG 渲染可选依赖 PyMuPDF，缺失时仍可完成编译并给出提示。
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any


class BuildError(Exception):
    """可预期的构建失败，直接向用户输出可读原因。"""


def find_typst(explicit: str | None = None) -> Path:
    """定位 Typst CLI：显式参数 → 环境变量 → PATH → 本机常见目录。"""
    if explicit:
        direct = Path(explicit).expanduser()
        if direct.is_file():
            return direct
        on_path = shutil.which(explicit)
        if on_path:
            return Path(on_path)
        raise BuildError(f"找不到指定的 Typst 可执行文件：{explicit}")

    env = os.environ.get("TYPST_BIN")
    if env:
        return find_typst(env)

    on_path = shutil.which("typst")
    if on_path:
        return Path(on_path)

    # 不写死用户名：相对 home 查找常见安装位置
    roots = [Path.home() / ".workbuddy" / "binaries", Path.home() / ".local" / "bin"]
    patterns = ("typst*/**/typst.exe", "typst*/**/typst", "typst.exe", "typst")
    for root in roots:
        if not root.is_dir():
            continue
        for pattern in patterns:
            hits = sorted(root.glob(pattern), reverse=True)
            for hit in hits:
                if hit.is_file():
                    return hit
    raise BuildError(
        "未找到 Typst CLI。请安装 Typst，或用 --typst 指定路径，或设置 TYPST_BIN。"
    )


def compile_once(typst: Path, source: Path, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(typst), "compile", str(source), str(output)]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip()
        raise BuildError(f"Typst 编译失败（{source.name}）：\n{detail}")
    if not output.is_file() or output.stat().st_size < 1000:
        raise BuildError(f"Typst 未生成有效 PDF：{output}")


def inspect_pdf(pdf: Path, png_dir: Path | None = None) -> dict[str, Any]:
    """用 PyMuPDF 检查页数、页脚稳定性、空白页与越界文本；可选逐页渲染 PNG。"""
    try:
        import pymupdf  # type: ignore
    except ImportError:
        return {"available": False, "fonts": [], "warnings": ["未安装 PyMuPDF，跳过页检与 PNG 渲染"]}

    doc = pymupdf.open(pdf)
    pages = doc.page_count
    warnings: list[str] = []
    blank_pages: list[int] = []
    overflow_pages: list[int] = []
    footers: list[str] = []
    metadata = {k: (doc.metadata.get(k) or "").strip() for k in ("title", "author", "subject", "keywords", "creator")}
    missing_meta = [k for k in ("title", "author", "subject", "keywords") if not metadata[k]]
    if missing_meta:
        warnings.append(
            "PDF 文档属性缺失：" + "、".join(missing_meta)
            + "；请在 .typ 顶部保留 #set document(title:..., author:..., description:..., keywords:...)"
        )

    for i, page in enumerate(doc):
        rect = page.rect
        lines = [
            "".join(s["text"] for s in line["spans"]).strip()
            for block in page.get_text("dict")["blocks"]
            if "lines" in block
            for line in block["lines"]
            if line["spans"]
        ]
        lines = [t for t in lines if t]
        if not lines:
            blank_pages.append(i + 1)
        if i >= 1 and lines:
            footers.append(lines[-1])
        for block in page.get_text("dict")["blocks"]:
            if "lines" not in block:
                continue
            for line in block["lines"]:
                bbox = line["bbox"]
                if bbox[0] < -2 or bbox[1] < -2 or bbox[2] > rect.width + 2 or bbox[3] > rect.height + 2:
                    overflow_pages.append(i + 1)
                    break
        if png_dir is not None:
            png_dir.mkdir(parents=True, exist_ok=True)
            page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5)).save(png_dir / f"page-{i+1:02d}.png")

    if blank_pages:
        warnings.append(f"空白页：{blank_pages}")
    if overflow_pages:
        warnings.append(f"文字越出页面边界：{sorted(set(overflow_pages))}")
    expected = f"共 {pages} 页"
    stable_footers = [f for f in footers if expected in f]
    if footers and len(stable_footers) != len(footers):
        warnings.append(f"页脚总页数与 {pages} 页不一致，示例：{footers[0]}")

    fonts = sorted({f[3] for page in doc for f in page.get_fonts()})
    doc.close()
    return {
        "available": True,
        "pages": pages,
        "fonts": fonts,
        "metadata": metadata,
        "footers": footers[:3],
        "blank_pages": blank_pages,
        "overflow_pages": sorted(set(overflow_pages)),
        "footer_stable": bool(footers) and len(stable_footers) == len(footers),
        "warnings": warnings,
    }


def build(source: Path, output: Path, typst: Path, png_dir: Path | None, do_check: bool) -> dict[str, Any]:
    if not source.is_file():
        raise BuildError(f"Typst 源文件不存在：{source}")
    if source.suffix.lower() != ".typ":
        raise BuildError(f"源文件不是 .typ：{source}")

    version = subprocess.run(
        [str(typst), "--version"], capture_output=True, text=True, encoding="utf-8", errors="replace"
    ).stdout.strip()

    source_text = source.read_text(encoding="utf-8")
    warnings: list[str] = []
    if "#set document(" not in source_text or any(
        key not in source_text for key in ("title:", "author:", "description:", "keywords:")
    ):
        warnings.append(
            "源文件缺少 #set document(...) 文档信息部件（title/author/description/keywords），导出 PDF 属性将为空"
        )

    # 两遍编译：第二遍让 counter(page).final() 收敛，且可用于核对页数稳定
    compile_once(typst, source, output)
    first = inspect_pdf(output) if do_check else {"available": False, "warnings": []}
    compile_once(typst, source, output)
    second = inspect_pdf(output, png_dir) if do_check else {"available": False, "warnings": []}

    result: dict[str, Any] = {
        "ok": True,
        "source": str(source),
        "pdf": str(output),
        "typst": str(typst),
        "version": version,
        "pages": second.get("pages"),
        "footer_stable": second.get("footer_stable"),
        "fonts": second.get("fonts", []),
        "metadata": second.get("metadata", {}),
        "warnings": list(dict.fromkeys(warnings + first.get("warnings", []) + second.get("warnings", []))),
    }
    if do_check and first["available"] and second["available"]:
        if first["pages"] != second["pages"]:
            result["warnings"].append(f"两遍编译页数不一致：{first['pages']} → {second['pages']}")
        if not second.get("footer_stable"):
            result["warnings"].append("页脚“共 M 页”与最终页数不一致，请再编译一遍")
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Typst → PDF 两遍构建与页检（exam-review-coach）")
    parser.add_argument("source", type=Path, help="配套 Typst 打印源（.typ）")
    parser.add_argument("output", type=Path, nargs="?", help="输出 PDF，默认与源文件同名同目录")
    parser.add_argument("--typst", help="显式指定 Typst CLI 路径")
    parser.add_argument("--png", type=Path, help="逐页渲染 PNG 到指定目录")
    parser.add_argument("--no-check", action="store_true", help="跳过 PyMuPDF 页检")
    parser.add_argument("--json", action="store_true", help="以 JSON 输出构建结果")
    args = parser.parse_args(argv)

    try:
        typst = find_typst(args.typst)
        source = args.source.resolve()
        output = (args.output or source.with_suffix(".pdf")).resolve()
        info = build(source, output, typst, args.png, not args.no_check)
    except BuildError as exc:
        if args.json:
            print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        else:
            print(f"构建失败：{exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print(f"已生成：{info['pdf']}")
        print(f"Typst：{info['version']}")
        if info.get("pages") is not None:
            print(f"页数：{info['pages']}；页脚总页数稳定：{info.get('footer_stable')}")
        if info.get("fonts"):
            print(f"嵌入字体：{len(info['fonts'])} 款")
        meta = info.get("metadata") or {}
        if meta:
            print(f"PDF 属性：标题={meta.get('title') or '（空）'}；作者={meta.get('author') or '（空）'}；关键词={meta.get('keywords') or '（空）'}")
        for w in info["warnings"]:
            print(f"页检提示：{w}")
    return 0 if not info["warnings"] else 2


if __name__ == "__main__":
    sys.exit(main())
