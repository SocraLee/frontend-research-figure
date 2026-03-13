# Annotation Patterns for Frontend Figures

Use native SVG overlays for annotations whenever possible. All annotations live in the `annotation-geometry` and `annotation-text` layers.

## General Rules

- annotations must be visually subordinate to the scientific content
- use consistent stroke width families across the figure
- use consistent arrowhead and corner radius styles
- avoid excessive color variation in annotations
- annotation text should be short and placed predictably

---

## Panel Labels

Requirements:

- single capital letters by default: A, B, C...
- placed consistently across all panels
- bold and highly legible
- outside content if layout allows; inside top-left only when necessary
- use the preset's `--fig-label-size` and `--fig-panel-label-weight`

```svg
<text class="panel-label" x="10" y="38">A</text>
```

---

## Arrows

Use for:

- pointing to structures of interest
- indicating flow or movement
- connecting labels to targets

Rules:

- one arrow style per figure unless a second style encodes a real semantic distinction
- keep arrowheads modest (8px marker width)
- avoid crossing data-heavy areas
- use `marker-end="url(#arrow)"` with the standard arrowhead from `<defs>`

---

## Legends

Types:

- color legend (swatches + labels)
- line style legend (solid/dashed + labels)
- condition / group legend

Rules:

- compact, aligned, and easy to scan
- use SVG rect swatches (12x12 or 14x14 px)
- do not let legends visually compete with panels
- place in reserved dead space: bottom-right, bottom-center, or dedicated legend panel

```svg
<g id="legend" transform="translate(x, y)">
  <rect width="14" height="14" fill="var(--fig-cat-1)"/>
  <text x="20" y="12" class="annotation-text" font-size="13">Method A</text>
  <rect y="22" width="14" height="14" fill="var(--fig-cat-2)"/>
  <text x="20" y="34" class="annotation-text" font-size="13">Method B</text>
</g>
```

---

## ROI Boxes

Use when:

- indicating zoom regions
- highlighting a subregion for inset inspection

Rules:

- thin but visible stroke (2-3px)
- do not cover critical detail
- use a contrasting color if the image background is dark
- use connector lines only when necessary

---

## Inset Connectors

Use when:

- linking a parent image to a zoomed crop

Rules:

- simple straight or gently angled connector
- avoid decorative curves unless needed for collision avoidance
- preserve a clear source-to-target relationship
- match the ROI box color

---

## CS-Specific Annotations

### Dimension Annotations

Show tensor shapes next to architecture layers or data flow connectors.

Rules:

- monospace font (SF Mono, Fira Code, Consolas)
- small size: 12-13px
- color: `--fig-muted`
- connected by thin lines (1px) to the relevant connector or block
- format: `[B, C, H, W]` or `B×C×H×W`

```svg
<text class="dimension-label" x="350" y="165"
      font-family="'SF Mono', 'Fira Code', Consolas, monospace"
      font-size="12" fill="var(--fig-muted)">[B, 256, 14, 14]</text>
```

### Performance Callouts

Highlight a specific result with a callout box.

Rules:

- small rounded rectangle background with accent color
- bold text showing the metric value
- thin connector line to the relevant bar, plot point, or table cell
- use sparingly — one or two per figure at most

```svg
<g id="callout">
  <rect x="0" y="0" width="100" height="28" rx="4"
        fill="var(--fig-accent)" opacity="0.1"
        stroke="var(--fig-accent)" stroke-width="1"/>
  <text x="50" y="19" text-anchor="middle" font-weight="700"
        font-size="14" fill="var(--fig-accent)">93.2% Top-1</text>
  <line x1="50" y1="28" x2="50" y2="60"
        stroke="var(--fig-accent)" stroke-width="1" stroke-dasharray="3 2"/>
</g>
```

### Method Name Labels

Bold labels identifying methods in comparison figures.

Rules:

- consistent placement: above columns in grids, beside rows in comparisons
- "Ours" highlighted with `--fig-accent` color or bold weight
- baseline methods in `--fig-ink` at normal weight
- consistent font size across all method labels

```svg
<text x="250" y="20" text-anchor="middle" class="annotation-text"
      font-size="14" font-weight="700" fill="var(--fig-accent)">Ours</text>
<text x="450" y="20" text-anchor="middle" class="annotation-text"
      font-size="14" fill="var(--fig-ink)">Baseline A</text>
```

### Zoom Insets for Feature Maps

Similar to standard ROI boxes but specialized for attention maps and feature visualizations.

Rules:

- source region marked with a colored box on the parent image
- inset panel placed adjacent with a connector line
- inset border matches the ROI box color
- label the inset (e.g., "Detail" or layer name)

### Equation References

For mathematical notation in figures.

Rules:

- **Simple formulas** (e.g., `L = L_cls + λL_reg`): render as SVG `<text>` with Unicode subscripts/superscripts. Use italic font for variables.
- **Complex formulas** (multi-line, fractions, integrals): provide as pre-rendered image assets. Do not attempt to build complex LaTeX in SVG text.
- Keep equation text readable at the figure's target size.

---

## Domain-Specific Annotations (When Applicable)

### Scale Bars (for microscopy / imaging figures)

Requirements:

- positioned consistently within image panels
- include explicit units
- bar length must be faithful to user-provided scale information
- style must remain visible against the image background

### Condition Strips

Useful for:

- treatment vs control labels
- genotype / perturbation categories
- timepoint headers

Use restrained background bands or text groups.

### Statistical Annotations

Allowed elements:

- p-value text
- significance brackets
- n labels

Rules:

- use only when the user explicitly includes or requests them
- do not invent statistical annotations
- maintain consistent bracket geometry

---

## Overlay Layering Model

Recommended SVG grouping order (back to front):

1. `panel-frames` — background, panel boundaries, white backplates
2. `panel-assets` — placed SVG content, `<image>` raster assets
3. `creation-elements` — created diagram content (architecture, flowchart, etc.)
4. `annotation-geometry` — arrows, boxes, brackets, connectors, swatches
5. `annotation-text` — panel labels, legend text, dimension labels, callouts
6. `review-guides` — optional alignment guides, debug labels (review only)

---

## Review-Only Helpers

Allowed in HTML review but not in final export:

- panel bounding boxes
- baseline and alignment guides
- asset names / placeholders
- grid overlay

These must be in the `review-guides` layer with `data-review-only="true"` and easy to disable for final delivery.
