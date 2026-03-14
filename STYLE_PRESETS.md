# Style Presets for Auto Figures

4 focused presets covering the top-tier CS venues and CNS journals, plus a universal fallback.

**To add your own presets:** Fork this skill and add new presets following the same CSS variable convention. Every preset overrides the same `:root` variables defined in `figure-base.css`.

---

## 1. ML Conference

**Best for:** NeurIPS, ICML, ICLR
**Vibe:** Clean, modern, diagram-forward

**Typography:**
- Font: Arial (700 for labels, 400 for body)
- 3-tier sizes: 8pt labels / 7pt body / 6pt annotation

**Colors:**
```css
:root {
  --fig-bg: #ffffff;
  --fig-ink: #1a1a1a;
  --fig-accent: #2563eb;
  --fig-muted: #6b7280;
  --fig-line: #d1d5db;
  --fig-node-fill: rgba(37, 99, 235, 0.08);
  --fig-node-stroke: #2563eb;
  --fig-cat-1: #2563eb;  /* blue */
  --fig-cat-2: #059669;  /* green */
  --fig-cat-3: #d97706;  /* amber */
  --fig-cat-4: #7c3aed;  /* purple */
  --fig-cat-5: #dc2626;  /* red */
  --fig-font-label: Arial, Helvetica, sans-serif;
  --fig-font-body: Arial, Helvetica, sans-serif;
  --fig-label-size: 28px;       /* ~8pt */
  --fig-body-size: 25px;        /* ~7pt */
  --fig-annotation-size: 21px;  /* ~6pt */
  --fig-stroke-width: 2;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Architecture diagrams dominate — generous whitespace around blocks
- Rounded corners (rx=6) on diagram nodes
- Subtle colored header bars on architecture blocks
- Panel labels bold, placed outside content top-left
- Category colors used for semantic grouping in diagrams
- Full width (~5.5in / 140mm) is standard

**Line Weights:**
- Diagram connectors: 2px
- Panel frames: 1.5px
- Annotation arrows: 2px
- ROI boxes: 2px

---

## 2. Vision Conference

**Best for:** CVPR, ECCV
**Vibe:** Visual, image-forward, comparison-ready

**Typography:**
- Font: Arial (700 for labels, 400 for body)
- 3-tier sizes: 8pt labels / 7pt body / 6pt annotation

**Colors:**
```css
:root {
  --fig-bg: #ffffff;
  --fig-ink: #1a1a1a;
  --fig-accent: #0891b2;
  --fig-muted: #6b7280;
  --fig-line: #d1d5db;
  --fig-node-fill: rgba(8, 145, 178, 0.10);
  --fig-node-stroke: #0891b2;
  --fig-cat-1: #0891b2;  /* teal */
  --fig-cat-2: #dc2626;  /* red */
  --fig-cat-3: #059669;  /* green */
  --fig-cat-4: #d97706;  /* amber */
  --fig-cat-5: #7c3aed;  /* purple */
  --fig-font-label: Arial, Helvetica, sans-serif;
  --fig-font-body: Arial, Helvetica, sans-serif;
  --fig-label-size: 28px;       /* ~8pt */
  --fig-body-size: 25px;        /* ~7pt */
  --fig-annotation-size: 21px;  /* ~6pt */
  --fig-stroke-width: 1.5;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Image-heavy figures: comparison grids, qualitative result rows, attention/feature map overlays
- Tighter panel spacing — images should be close for easy comparison
- Thin borders (1px) to not distract from image content
- Method name labels above or below image columns
- "Ours" column highlighted with accent color border or background
- ROI zoom insets common for detail comparison
- Full or half width depending on content

**Line Weights:**
- Diagram connectors: 1.5px
- Panel frames: 1px
- Annotation arrows: 1.5px
- ROI boxes: 1.5px

---

## 3. CNS Journal

**Best for:** Cell, Nature, Science (CNS) family
**Vibe:** Authoritative, restrained, publication-traditional

**Typography:**
- Font: Arial (700 for labels, 400 for body)
- 3-tier sizes: 8pt labels / 7pt body / 6pt annotation

**Colors:**
```css
:root {
  --fig-bg: #ffffff;
  --fig-ink: #1f2937;
  --fig-accent: #4a5568;
  --fig-muted: #9ca3af;
  --fig-line: #e5e7eb;
  --fig-node-fill: rgba(74, 85, 104, 0.06);
  --fig-node-stroke: #4a5568;
  --fig-cat-1: #2563eb;
  --fig-cat-2: #dc2626;
  --fig-cat-3: #059669;
  --fig-cat-4: #d97706;
  --fig-cat-5: #7c3aed;
  --fig-font-label: Arial, Helvetica, sans-serif;
  --fig-font-body: Arial, Helvetica, sans-serif;
  --fig-label-size: 28px;       /* ~8pt */
  --fig-body-size: 25px;        /* ~7pt */
  --fig-annotation-size: 21px;  /* ~6pt */
  --fig-stroke-width: 1.5;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Outside panel labels (bold capital letters, never inside the panel if avoidable)
- Thin rules separating panels
- Compact, subordinate legends
- Restrained everything — no decorative elements
- Follows Nature figure guidelines closely

**Line Weights:**
- Diagram connectors: 1.5px
- Panel frames: 0.75px
- Annotation arrows: 1.5px
- ROI boxes: 1.5px

---

## 4. Clean Minimal

**Best for:** Any venue — the universal safe choice. Also good for arXiv preprints.
**Vibe:** Restrained, high data-ink ratio, cannot go wrong

**Typography:**
- Font: Arial (700 for labels, 400 for body)
- 3-tier sizes: 8pt labels / 7pt body / 6pt annotation

**Colors:**
```css
:root {
  --fig-bg: #ffffff;
  --fig-ink: #000000;
  --fig-accent: #2563eb;
  --fig-muted: #737373;
  --fig-line: #d4d4d4;
  --fig-node-fill: none;
  --fig-node-stroke: #000000;
  --fig-cat-1: #000000;
  --fig-cat-2: #525252;
  --fig-cat-3: #2563eb;
  --fig-cat-4: #737373;
  --fig-cat-5: #a3a3a3;
  --fig-font-label: Arial, Helvetica, sans-serif;
  --fig-font-body: Arial, Helvetica, sans-serif;
  --fig-label-size: 28px;       /* ~8pt */
  --fig-body-size: 25px;        /* ~7pt */
  --fig-annotation-size: 21px;  /* ~6pt */
  --fig-stroke-width: 1.5;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- No fills on diagram blocks (outline only)
- Minimal decoration — maximum data-ink ratio
- Thin, precise strokes
- Black and white with single accent color for emphasis only
- Panel labels bold black, consistently outside

**Line Weights:**
- Diagram connectors: 1.5px
- Panel frames: 1px
- Annotation arrows: 1.5px
- ROI boxes: 1.5px

---

## Venue Quick Reference

| Venue | Recommended Presets | Typical Width |
|-------|-------------------|---------------|
| NeurIPS / ICML / ICLR | ML Conference, Clean Minimal | Full width (~5.5in / 140mm) |
| CVPR / ECCV | Vision Conference, Clean Minimal | Full or half width |
| Nature / Science / Cell | CNS Journal, Clean Minimal | 89mm or 183mm |
| arXiv preprint | Clean Minimal, ML Conference | Full width |

## Font and Size Rules

**Default font:** Arial (all presets). Helvetica as fallback on macOS.

**3-tier font size system** (default based on 7pt standard, 10 SVG units = 1mm):

| Tier | Role | Default | SVG units |
|------|------|---------|-----------|
| Label | Panel labels (a, b, c...) | 8pt | 28 |
| Body | Axis labels, legend, diagram text | 7pt | 25 |
| Annotation | Tick labels, dimension notes, callouts | 6pt | 21 |

**Hard rule:** A figure must not use more than 3 font sizes. This ensures visual consistency and prevents font-size creep. Users may customize the 3 sizes in Phase 2.

| Font | Source | PDF Safe | Notes |
|------|--------|----------|-------|
| Arial | System (all platforms) | Yes | Default for all presets |
| Helvetica | System (macOS) | Yes | Fallback |

All presets use only system fonts — no external font dependencies.

## Color Application Rules for Diagrams

When creating diagrams, apply preset colors as follows:

- **Block fills:** Use `--fig-cat-N` at 8-12% opacity (or `--fig-node-fill` for uniform)
- **Block borders:** Use `--fig-cat-N` at full opacity (or `--fig-node-stroke` for uniform)
- **Arrows / connectors:** Use `--fig-ink`
- **Text inside blocks:** Use `--fig-ink`
- **Background:** Use `--fig-bg`
- **Muted / secondary text:** Use `--fig-muted`
- **Highlight "Ours" in comparisons:** Use `--fig-accent`
- **Dimension annotations:** Use `--fig-muted` in monospace

## Adding Your Own Presets

Fork this skill and add new presets by:

1. Copy an existing preset block above
2. Change the name, vibe, and all CSS variable values
3. Add your preset to the Venue Quick Reference table
4. If using non-system fonts, add a Google Fonts `<link>` in the HTML template and note the font in the Font Safety Reference
