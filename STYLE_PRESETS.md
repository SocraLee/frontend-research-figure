# Style Presets for Frontend Figures

8 venue-aware aesthetic presets for scientific figures. Each preset defines a cohesive visual system: typography, colors, line weights, and signature elements.

## How to Use

1. Identify the target venue from Phase 1
2. Use the Venue Quick Reference to select 2-3 candidate presets
3. Generate preview HTML files applying each preset to a mock version of the user's figure
4. Let the user pick by seeing, not by reading descriptions

## CSS Variable Convention

Every preset overrides the same `:root` variables defined in `figure-base.css`. This ensures consistent application across assembly and creation elements.

---

## CS Conference Presets

### 1. Modern Conference

**Best for:** NeurIPS, ICML, ICLR, general ML conferences
**Vibe:** Polished, trustworthy, contemporary

**Typography:**
- Labels: Helvetica Neue (700)
- Body: Helvetica Neue (400)
- Fallback: Arial, sans-serif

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
  --fig-font-label: "Helvetica Neue", Arial, sans-serif;
  --fig-font-body: "Helvetica Neue", Arial, sans-serif;
  --fig-label-size: 32px;
  --fig-body-size: 18px;
  --fig-annotation-size: 14px;
  --fig-stroke-width: 2;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Clean lines with generous whitespace
- Rounded corners (rx=6) on diagram nodes
- Subtle colored header bars on architecture blocks
- Panel labels bold uppercase, placed outside content top-left
- Single-pixel panel frame borders

**Line Weights:**
- Diagram connectors: 2px
- Panel frames: 1.5px
- Annotation arrows: 2px
- ROI boxes: 2px

---

### 2. Vibrant Technical

**Best for:** CVPR, ECCV, ICCV (vision conferences tend toward more color)
**Vibe:** Eye-catching, colorful, energetic

**Typography:**
- Labels: IBM Plex Sans (600)
- Body: IBM Plex Sans (400)
- Source: Google Fonts

**Colors:**
```css
:root {
  --fig-bg: #ffffff;
  --fig-ink: #111827;
  --fig-accent: #3b82f6;
  --fig-muted: #6b7280;
  --fig-line: #e5e7eb;
  --fig-node-fill: rgba(59, 130, 246, 0.12);
  --fig-node-stroke: #3b82f6;
  --fig-cat-1: #3b82f6;  /* blue */
  --fig-cat-2: #22c55e;  /* green */
  --fig-cat-3: #f97316;  /* orange */
  --fig-cat-4: #8b5cf6;  /* purple */
  --fig-cat-5: #ef4444;  /* red */
  --fig-font-label: "IBM Plex Sans", sans-serif;
  --fig-font-body: "IBM Plex Sans", sans-serif;
  --fig-label-size: 32px;
  --fig-body-size: 18px;
  --fig-annotation-size: 14px;
  --fig-stroke-width: 2;
  --fig-panel-label-weight: 600;
}
```

**Signature Elements:**
- Color-coded pipeline stages with distinct fills
- Bolder visual presence — filled diagram blocks at 12% opacity
- Rounded corners (rx=8) on nodes
- Category colors used liberally for semantic grouping
- Panel labels bold, colored accent

**Line Weights:**
- Diagram connectors: 2.5px
- Panel frames: 1.5px
- Annotation arrows: 2px
- ROI boxes: 2.5px

---

### 3. Clean Minimal

**Best for:** Any venue; the universal safe choice
**Vibe:** Restrained, high data-ink ratio, cannot go wrong

**Typography:**
- Labels: Arial (700)
- Body: Arial (400)
- Source: System font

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
  --fig-label-size: 30px;
  --fig-body-size: 16px;
  --fig-annotation-size: 13px;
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

## Journal Presets

### 4. Classic Journal

**Best for:** Nature, Science, Cell family
**Vibe:** Authoritative, restrained, publication-traditional

**Typography:**
- Labels: Helvetica (700)
- Body: Helvetica (400)
- Source: System font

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
  --fig-font-label: Helvetica, Arial, sans-serif;
  --fig-font-body: Helvetica, Arial, sans-serif;
  --fig-label-size: 28px;
  --fig-body-size: 16px;
  --fig-annotation-size: 12px;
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
- Smaller font sizes than conference presets

**Line Weights:**
- Diagram connectors: 1.5px
- Panel frames: 0.75px
- Annotation arrows: 1.5px
- ROI boxes: 1.5px

---

### 5. Refined Scientific

**Best for:** High-end journals with more design latitude, graphical abstracts for journals
**Vibe:** Elegant, editorial, subtly designed

**Typography:**
- Labels: Source Sans 3 (600)
- Body: Source Sans 3 (400)
- Source: Google Fonts

**Colors:**
```css
:root {
  --fig-bg: #fafafa;
  --fig-ink: #333333;
  --fig-accent: #b45309;
  --fig-muted: #78716c;
  --fig-line: #e7e5e4;
  --fig-node-fill: rgba(180, 83, 9, 0.06);
  --fig-node-stroke: #b45309;
  --fig-cat-1: #b45309;
  --fig-cat-2: #1d4ed8;
  --fig-cat-3: #047857;
  --fig-cat-4: #7c2d12;
  --fig-cat-5: #6d28d9;
  --fig-font-label: "Source Sans 3", sans-serif;
  --fig-font-body: "Source Sans 3", sans-serif;
  --fig-label-size: 30px;
  --fig-body-size: 17px;
  --fig-annotation-size: 13px;
  --fig-stroke-width: 1.5;
  --fig-panel-label-weight: 600;
}
```

**Signature Elements:**
- Slightly warm palette (off-white background, warm accent)
- Thin accent lines as section dividers
- Elegant spacing — generous margins
- Subtle editorial feel without being distracting
- Well-suited for graphical abstracts in journal style

**Line Weights:**
- Diagram connectors: 1.5px
- Panel frames: 1px
- Annotation arrows: 1.5px
- ROI boxes: 1.5px

---

### 6. Swiss Clean

**Best for:** IEEE Transactions, ACM journals, technical publications
**Vibe:** Geometric precision, Bauhaus-inspired, dense but organized

**Typography:**
- Labels: Archivo (700)
- Body: Archivo (400)
- Source: Google Fonts

**Colors:**
```css
:root {
  --fig-bg: #ffffff;
  --fig-ink: #0a0a0a;
  --fig-accent: #dc2626;
  --fig-muted: #525252;
  --fig-line: #d4d4d4;
  --fig-node-fill: rgba(220, 38, 38, 0.05);
  --fig-node-stroke: #0a0a0a;
  --fig-cat-1: #dc2626;
  --fig-cat-2: #0a0a0a;
  --fig-cat-3: #2563eb;
  --fig-cat-4: #525252;
  --fig-cat-5: #059669;
  --fig-font-label: Archivo, sans-serif;
  --fig-font-body: Archivo, sans-serif;
  --fig-label-size: 30px;
  --fig-body-size: 16px;
  --fig-annotation-size: 13px;
  --fig-stroke-width: 2;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Visible grid alignment — panels snap to a strict grid
- Geometric precision with sharp corners (rx=0 on most elements)
- Red accent used sparingly for emphasis
- Dense but clearly organized through alignment
- Strong typographic hierarchy

**Line Weights:**
- Diagram connectors: 2px
- Panel frames: 1.5px
- Annotation arrows: 2px
- ROI boxes: 2px

---

## Cross-Venue Presets

### 7. Dark Technical

**Best for:** Graphical abstracts, teaser figures, figures that will appear on dark slides or posters
**Vibe:** Striking, modern, high-contrast

**Typography:**
- Labels: Inter (700)
- Body: Inter (400)
- Source: Google Fonts

**Colors:**
```css
:root {
  --fig-bg: #0f172a;
  --fig-ink: #f1f5f9;
  --fig-accent: #06b6d4;
  --fig-muted: #94a3b8;
  --fig-line: #334155;
  --fig-node-fill: rgba(6, 182, 212, 0.12);
  --fig-node-stroke: #06b6d4;
  --fig-cat-1: #06b6d4;  /* cyan */
  --fig-cat-2: #f59e0b;  /* amber */
  --fig-cat-3: #a78bfa;  /* violet */
  --fig-cat-4: #34d399;  /* emerald */
  --fig-cat-5: #f472b6;  /* pink */
  --fig-font-label: Inter, sans-serif;
  --fig-font-body: Inter, sans-serif;
  --fig-label-size: 32px;
  --fig-body-size: 18px;
  --fig-annotation-size: 14px;
  --fig-stroke-width: 2;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Dark background with bright, saturated accents
- Glowing node highlights (subtle box-shadow or bright stroke)
- High-contrast text on dark
- Striking on dark presentation slides or poster backgrounds
- NOT suitable for most journal submissions (use for graphical abstracts, talks, posters)

**Line Weights:**
- Diagram connectors: 2px
- Panel frames: 1px (subtle on dark)
- Annotation arrows: 2px
- ROI boxes: 2px

---

### 8. Whiteboard Sketch

**Best for:** Approachable method figures, blog posts, tutorials, accessible explanations
**Vibe:** Hand-drawn feeling, friendly, approachable

**Typography:**
- Labels: Caveat (700) — or Patrick Hand
- Body: system sans-serif (400)
- Source: Google Fonts

**Colors:**
```css
:root {
  --fig-bg: #fffbf5;
  --fig-ink: #374151;
  --fig-accent: #6366f1;
  --fig-muted: #9ca3af;
  --fig-line: #d1d5db;
  --fig-node-fill: rgba(99, 102, 241, 0.08);
  --fig-node-stroke: #374151;
  --fig-cat-1: #6366f1;  /* indigo */
  --fig-cat-2: #f97316;  /* orange */
  --fig-cat-3: #10b981;  /* emerald */
  --fig-cat-4: #ec4899;  /* pink */
  --fig-cat-5: #8b5cf6;  /* violet */
  --fig-font-label: Caveat, "Patrick Hand", cursive;
  --fig-font-body: "Helvetica Neue", Arial, sans-serif;
  --fig-label-size: 36px;
  --fig-body-size: 18px;
  --fig-annotation-size: 15px;
  --fig-stroke-width: 2.5;
  --fig-panel-label-weight: 700;
}
```

**Signature Elements:**
- Slightly rounded, imperfect-feeling lines (larger rx values, softer corners)
- Warm off-white background
- Pastel fills for diagram blocks
- Hand-drawn-style font for labels gives approachable feel
- Body text remains clean sans-serif for readability
- Best for explanatory diagrams, NOT for formal publications

**Line Weights:**
- Diagram connectors: 2.5px
- Panel frames: 2px
- Annotation arrows: 2.5px
- ROI boxes: 2px

---

## Venue Quick Reference

| Venue | Recommended Presets | Typical Width |
|-------|-------------------|---------------|
| NeurIPS / ICML / ICLR | Modern Conference, Clean Minimal | Full width (~5.5in / 140mm) |
| CVPR / ECCV / ICCV | Vibrant Technical, Modern Conference | Full or half width |
| ACL / EMNLP / NAACL | Modern Conference, Clean Minimal | Full width (varies) |
| Nature / Science / Cell | Classic Journal, Refined Scientific | 89mm or 183mm |
| IEEE Transactions | Swiss Clean, Clean Minimal | 3.5in or 7in |
| ACM (SIGCHI, etc.) | Modern Conference, Swiss Clean | Varies |
| arXiv preprint | Any (Modern Conference recommended) | Full width |
| Blog / tutorial | Whiteboard Sketch, Vibrant Technical | Flexible |
| Poster / talk figure | Dark Technical, Vibrant Technical | Large format |

## Font Safety Reference

| Font | Source | System Available | PDF Safe | Notes |
|------|--------|-----------------|----------|-------|
| Helvetica Neue | System (macOS) | macOS only | Yes | Most journal-safe; use Arial as fallback |
| Arial | System | All platforms | Yes | Universal fallback |
| Helvetica | System (macOS) | macOS only | Yes | Classic journal standard |
| IBM Plex Sans | Google Fonts | No — must link | Yes (if embedded) | Modern technical feel |
| Source Sans 3 | Google Fonts | No — must link | Yes (if embedded) | Excellent readability |
| Inter | Google Fonts | No — must link | Yes (if embedded) | Widespread, clean |
| Archivo | Google Fonts | No — must link | Yes (if embedded) | Geometric, modern |
| Caveat | Google Fonts | No — must link | Yes (if embedded) | Handwritten feel — informal only |

**Rule:** For formal publications, default to Helvetica/Arial (system fonts). Use Google Fonts only when the user accepts the dependency and the venue allows it.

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
