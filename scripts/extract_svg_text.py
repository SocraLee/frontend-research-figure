#!/usr/bin/env python3
"""
Extract and optionally modify <text> elements in SVG files.

Usage:
  # Extract text elements as compact JSON (token-efficient)
  python extract_svg_text.py input.svg

  # Modify font-family for all text elements
  python extract_svg_text.py input.svg --set-font "Arial"

  # Modify font-size for all text elements
  python extract_svg_text.py input.svg --set-size "10px"

  # Both at once, write to new file
  python extract_svg_text.py input.svg --set-font "Arial" --set-size "10px" -o output.svg

A typical matplotlib SVG has 50-100KB of XML but only ~50 text elements.
Extract mode outputs ~200 tokens instead of 5K-15K tokens for the full SVG.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


def parse_style(style_str: str) -> dict[str, str]:
    if not style_str:
        return {}
    pairs = {}
    for item in style_str.split(";"):
        item = item.strip()
        if ":" in item:
            k, v = item.split(":", 1)
            pairs[k.strip()] = v.strip()
    return pairs


def serialize_style(style_dict: dict[str, str]) -> str:
    return "; ".join(f"{k}: {v}" for k, v in style_dict.items())


def extract_texts(svg_content: str) -> list[dict]:
    texts = []
    pattern = re.compile(
        r"<text\b([^>]*)>(.*?)</text>", re.DOTALL | re.IGNORECASE
    )
    for match in pattern.finditer(svg_content):
        attrs_str = match.group(1)
        inner = match.group(2)
        content = re.sub(r"<[^>]+>", "", inner).strip()
        content = re.sub(r"\s+", " ", content)

        def attr(name: str) -> str:
            m = re.search(
                rf'{name}\s*=\s*["\']([^"\']*)["\']', attrs_str, re.IGNORECASE
            )
            return m.group(1) if m else ""

        style = parse_style(attr("style"))
        entry = {"content": content}
        x, y = attr("x"), attr("y")
        if x:
            entry["x"] = x
        if y:
            entry["y"] = y
        font_family = attr("font-family") or style.get("font-family", "")
        font_size = attr("font-size") or style.get("font-size", "")
        if font_family:
            entry["font-family"] = font_family
        if font_size:
            entry["font-size"] = font_size
        transform = attr("transform")
        if transform:
            entry["transform"] = transform
        texts.append(entry)
    return texts


def modify_texts(
    svg_content: str,
    set_font: str | None = None,
    set_size: str | None = None,
) -> str:
    def replace_text_tag(match: re.Match) -> str:
        attrs_str = match.group(1)
        inner = match.group(2)

        if set_font:
            if re.search(r"font-family\s*=", attrs_str, re.IGNORECASE):
                attrs_str = re.sub(
                    r'font-family\s*=\s*["\'][^"\']*["\']',
                    f'font-family="{set_font}"',
                    attrs_str,
                    flags=re.IGNORECASE,
                )
            else:
                attrs_str += f' font-family="{set_font}"'
            style_match = re.search(
                r'style\s*=\s*["\']([^"\']*)["\']', attrs_str, re.IGNORECASE
            )
            if style_match:
                style = parse_style(style_match.group(1))
                if "font-family" in style:
                    style["font-family"] = set_font
                    new_style = serialize_style(style)
                    attrs_str = (
                        attrs_str[: style_match.start(1)]
                        + new_style
                        + attrs_str[style_match.end(1) :]
                    )

        if set_size:
            if re.search(r"font-size\s*=", attrs_str, re.IGNORECASE):
                attrs_str = re.sub(
                    r'font-size\s*=\s*["\'][^"\']*["\']',
                    f'font-size="{set_size}"',
                    attrs_str,
                    flags=re.IGNORECASE,
                )
            else:
                attrs_str += f' font-size="{set_size}"'
            style_match = re.search(
                r'style\s*=\s*["\']([^"\']*)["\']', attrs_str, re.IGNORECASE
            )
            if style_match:
                style = parse_style(style_match.group(1))
                if "font-size" in style:
                    style["font-size"] = set_size
                    new_style = serialize_style(style)
                    attrs_str = (
                        attrs_str[: style_match.start(1)]
                        + new_style
                        + attrs_str[style_match.end(1) :]
                    )

        return f"<text{attrs_str}>{inner}</text>"

    pattern = re.compile(
        r"<text\b([^>]*)>(.*?)</text>", re.DOTALL | re.IGNORECASE
    )
    return pattern.sub(replace_text_tag, svg_content)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract or modify <text> elements in SVG files"
    )
    parser.add_argument("svg_file", help="Input SVG file")
    parser.add_argument("--set-font", help="Set font-family on all text elements")
    parser.add_argument("--set-size", help="Set font-size on all text elements")
    parser.add_argument(
        "-o", "--output", help="Output file (default: in-place for modify)"
    )
    args = parser.parse_args()

    svg_path = Path(args.svg_file)
    content = svg_path.read_text(encoding="utf-8", errors="replace")

    if args.set_font or args.set_size:
        modified = modify_texts(content, args.set_font, args.set_size)
        out_path = Path(args.output) if args.output else svg_path
        out_path.write_text(modified, encoding="utf-8")
        texts = extract_texts(modified)
        print(f"Modified {len(texts)} text elements in {out_path}", file=sys.stderr)
    else:
        texts = extract_texts(content)
        print(json.dumps(texts, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
