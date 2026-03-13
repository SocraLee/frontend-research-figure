#!/usr/bin/env python3
"""
Optional helper for Frontend Figures.

What it does:
- scans an asset folder
- emits a simple manifest
- estimates effective raster DPI if placed dimensions are provided
- reads SVG viewBox/width/height for vector dimension info
- adjusts DPI warnings based on target venue

This is intentionally lightweight. It is not a full publication preflight tool.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Optional

try:
    from PIL import Image
except Exception:  # pragma: no cover
    Image = None


RASTER_EXTS = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp"}
VECTOR_EXTS = {".svg", ".pdf", ".eps"}

# Venue-specific minimum DPI requirements
VENUE_DPI = {
    "nature": 300,
    "science": 300,
    "cell": 300,
    "ieee": 300,
    "acm": 300,
    "neurips": 300,
    "icml": 300,
    "iclr": 300,
    "cvpr": 300,
    "eccv": 300,
    "iccv": 300,
    "acl": 300,
    "arxiv": 200,
    "default": 300,
}


@dataclass
class AssetRecord:
    path: str
    kind: str
    width_px: Optional[int] = None
    height_px: Optional[int] = None
    svg_viewbox: Optional[str] = None
    svg_width: Optional[str] = None
    svg_height: Optional[str] = None
    placed_width_mm: Optional[float] = None
    placed_height_mm: Optional[float] = None
    effective_dpi_x: Optional[float] = None
    effective_dpi_y: Optional[float] = None
    note: Optional[str] = None


def mm_to_inches(mm: float) -> float:
    return mm / 25.4


def estimate_dpi(px: int, mm: float) -> Optional[float]:
    if px is None or mm is None or mm <= 0:
        return None
    return px / mm_to_inches(mm)


def classify(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in RASTER_EXTS:
        return "raster"
    if ext in VECTOR_EXTS:
        return "vector-or-placement"
    return "other"


def inspect_image(path: Path) -> tuple[Optional[int], Optional[int], Optional[str]]:
    if Image is None:
        return None, None, "Pillow not installed; raster dimensions unavailable"
    try:
        with Image.open(path) as im:
            return int(im.width), int(im.height), None
    except Exception as e:  # pragma: no cover
        return None, None, f"Could not read image: {e}"


def inspect_svg(path: Path) -> tuple[Optional[str], Optional[str], Optional[str]]:
    """Extract viewBox, width, and height from an SVG file."""
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
        # Only look at the first <svg> tag
        svg_match = re.search(r"<svg[^>]*>", content, re.IGNORECASE | re.DOTALL)
        if not svg_match:
            return None, None, None

        svg_tag = svg_match.group(0)

        viewbox = None
        vb_match = re.search(r'viewBox\s*=\s*["\']([^"\']+)["\']', svg_tag, re.IGNORECASE)
        if vb_match:
            viewbox = vb_match.group(1).strip()

        width = None
        w_match = re.search(r'width\s*=\s*["\']([^"\']+)["\']', svg_tag, re.IGNORECASE)
        if w_match:
            width = w_match.group(1).strip()

        height = None
        h_match = re.search(r'height\s*=\s*["\']([^"\']+)["\']', svg_tag, re.IGNORECASE)
        if h_match:
            height = h_match.group(1).strip()

        return viewbox, width, height
    except Exception:
        return None, None, None


def parse_placements(path: Optional[Path]) -> dict[str, dict[str, float]]:
    if path is None:
        return {}
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise ValueError("placements JSON must be an object keyed by filename")
    return data


def get_min_dpi(venue: Optional[str]) -> int:
    if venue is None:
        return VENUE_DPI["default"]
    venue_lower = venue.lower().strip()
    for key, dpi in VENUE_DPI.items():
        if key in venue_lower:
            return dpi
    return VENUE_DPI["default"]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scan figure assets and estimate effective DPI"
    )
    parser.add_argument("asset_dir", help="Directory containing figure assets")
    parser.add_argument(
        "--placements-json",
        help="JSON file mapping filename -> placed_width_mm / placed_height_mm",
    )
    parser.add_argument("--output", help="Write manifest JSON here")
    parser.add_argument(
        "--venue",
        help="Target venue for DPI warnings (e.g., neurips, nature, arxiv)",
    )
    args = parser.parse_args()

    asset_dir = Path(args.asset_dir)
    placements = (
        parse_placements(Path(args.placements_json)) if args.placements_json else {}
    )
    min_dpi = get_min_dpi(args.venue)

    records: list[AssetRecord] = []

    for path in sorted(asset_dir.rglob("*")):
        if not path.is_file():
            continue

        kind = classify(path)
        placed = placements.get(path.name, {})
        rec = AssetRecord(
            path=str(path.relative_to(asset_dir)),
            kind=kind,
            placed_width_mm=placed.get("placed_width_mm"),
            placed_height_mm=placed.get("placed_height_mm"),
        )

        if kind == "raster":
            width_px, height_px, note = inspect_image(path)
            rec.width_px = width_px
            rec.height_px = height_px
            rec.note = note
            rec.effective_dpi_x = (
                estimate_dpi(width_px, rec.placed_width_mm)
                if width_px and rec.placed_width_mm
                else None
            )
            rec.effective_dpi_y = (
                estimate_dpi(height_px, rec.placed_height_mm)
                if height_px and rec.placed_height_mm
                else None
            )
            if rec.effective_dpi_x and rec.effective_dpi_y:
                low = min(rec.effective_dpi_x, rec.effective_dpi_y)
                if low < min_dpi:
                    extra = (
                        f"Low effective DPI (~{low:.1f}); "
                        f"minimum for {args.venue or 'default'} is {min_dpi}; "
                        f"consider larger source or smaller placement"
                    )
                    rec.note = f"{rec.note}; {extra}" if rec.note else extra
        elif kind == "vector-or-placement":
            if path.suffix.lower() == ".svg":
                viewbox, width, height = inspect_svg(path)
                rec.svg_viewbox = viewbox
                rec.svg_width = width
                rec.svg_height = height
            elif path.suffix.lower() == ".pdf":
                rec.note = (
                    "PDF treated as placement asset unless "
                    "separate editable vector source is available"
                )

        records.append(rec)

    output = {
        "venue": args.venue,
        "min_dpi": min_dpi,
        "assets": [asdict(r) for r in records],
    }
    text = json.dumps(output, indent=2)

    if args.output:
        Path(args.output).write_text(text, encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
