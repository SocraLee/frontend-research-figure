# Creation Patterns for CS Diagrams

This file provides SVG creation guidance for common CS diagram types. Use when the user needs a diagram **created from a text description** rather than assembled from existing assets.

## General Creation Rules

1. Always define arrowhead markers in `<defs>` before using them.
2. Apply the chosen style preset's CSS variables for colors, fonts, and stroke widths.
3. Keep diagrams at the level of detail a human would draw on a whiteboard — abstract stacks of N layers as "x N" blocks, not N individual blocks.
4. All created content goes in the `<g id="creation-elements">` layer.
5. Use semantic `id` values for major groups (e.g., `id="encoder"`, `id="decoder"`).
6. Maintain consistent spacing: use a grid of 20-40px units for positioning.

## Required SVG Definitions

Every figure with created diagrams must include these in `<defs>`:

```svg
<defs>
  <!-- Standard arrowhead -->
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fig-ink)"/>
  </marker>

  <!-- Colored arrowhead (for category-colored connectors) -->
  <marker id="arrow-accent" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="8" markerHeight="8" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fig-accent)"/>
  </marker>
</defs>
```

Add additional markers for each category color if the diagram uses color-coded connectors.

---

## Pattern 1: Neural Network Architecture

**When to use:** User describes a model with layers, skip connections, attention mechanisms.

**SVG Building Blocks:**

- **Layer block:** `<g>` containing `<rect>` + `<text>`. Rounded corners for operations (rx=6), sharp corners for data tensors (rx=0).
- **Skip connection:** Curved `<path>` using cubic bezier that arcs above or below the main flow.
- **Attention block:** Specialized group with multiple parallel paths converging.
- **Residual connection:** Arrow bypassing a block and merging with its output using `+` symbol.

**Layout Algorithm:**

1. Determine primary flow direction (left-to-right or top-to-bottom).
2. Place layers sequentially along the primary axis with consistent spacing (80-120px between blocks).
3. Size blocks proportionally — wider blocks for larger layers if desired, but uniform height.
4. Place skip connections as curved paths that arc around intermediate blocks.
5. Group repeated structures (e.g., "Transformer Block x 12") as a single block with iteration label.

**Dimension Annotation Placement:**

- Place tensor shapes `[B, C, H, W]` above or below connectors in monospace, using `--fig-muted` color.
- Use `font-size: 12px` for dimension labels — they are supplementary information.
- Align dimension labels to the midpoint of the connector they describe.

**Color Coding by Operation Type:**

| Operation | Suggested Category |
|-----------|-------------------|
| Convolution | `--fig-cat-1` |
| Attention / Transformer | `--fig-cat-2` |
| MLP / Linear | `--fig-cat-3` |
| Normalization | `--fig-cat-4` |
| Pooling / Reduction | `--fig-cat-5` |
| Activation | No fill — text only |

**Example Structure (what user says → what gets created):**

User: "ResNet with 4 stages, skip connections, ending in global average pooling and FC"

Created structure:
```
Input → Conv-BN-ReLU → [ResBlock x 3] → [ResBlock x 4] → [ResBlock x 6] → [ResBlock x 3] → GAP → FC → Output
         ↑ skip ↓        ↑ skip ↓         ↑ skip ↓          ↑ skip ↓
```

---

## Pattern 2: Training Pipeline

**When to use:** User describes a training procedure with data loading, augmentation, forward pass, loss computation, optimization.

**SVG Building Blocks:**

- **Stage block:** Rounded rectangle (`rx=8`) with stage name.
- **Data source:** Cylinder shape (two ellipses + rectangle) for datasets.
- **Loss branch:** Downward arrow from main pipeline to loss computation block.
- **Gradient flow:** Dashed arrow in reverse direction.

**Layout Algorithm:**

1. Main pipeline flows left-to-right.
2. Data sources attach from above or from the left edge.
3. Loss functions branch downward from the relevant pipeline stage.
4. Gradient / backprop arrows shown as dashed lines flowing right-to-left (if requested).
5. Auxiliary tasks branch vertically from shared backbone.

**Stage Grouping:**

Use dashed boundary boxes (`stroke-dasharray="6 4"`) to group related stages:
- Data Pipeline (loading, augmentation, batching)
- Forward Pass (encoder, decoder, heads)
- Loss & Optimization (loss computation, backward, optimizer step)

---

## Pattern 3: System Architecture

**When to use:** User describes a software system with components, services, data stores, communication patterns.

**SVG Building Blocks:**

- **Service/Component:** Rectangle with label.
- **Database:** Cylinder shape.
- **Queue/Message Bus:** Parallelogram (skewed rectangle).
- **External Service:** Rectangle with double border (nested rects).
- **User/Client:** Simplified person icon or labeled rectangle.

**Layout Algorithm:**

1. Layered layout: clients on top, application services in middle, data stores at bottom.
2. Or free-form for microservices with clustering by domain.
3. Communication lines: solid for synchronous, dashed for asynchronous.
4. Protocol labels on connection lines (REST, gRPC, WebSocket, pub/sub).

**Subsystem Grouping:**

Use dashed boundary boxes with a title label in the top-left corner to group related services.

---

## Pattern 4: Flowchart / Algorithm

**When to use:** User describes an algorithm with decisions, loops, sequential steps.

**SVG Building Blocks:**

- **Process:** Rectangle with label.
- **Decision:** Diamond (rotated square or `<polygon>` with 4 points).
- **Start/End:** Rounded rectangle (large rx).
- **I/O:** Parallelogram.
- **Loop-back:** Curved path returning to an earlier step.

**Layout Algorithm:**

1. Primary flow: top-to-bottom.
2. Decision branches: "Yes" continues downward, "No" branches right (or vice versa — be consistent).
3. Label decision branches on the connecting arrows.
4. Loop-back arrows curve to the left or right of the main flow column.
5. Keep all blocks the same width for clean alignment.

**Diamond Construction:**

```svg
<!-- Decision diamond centered at (cx, cy) with half-width hw and half-height hh -->
<polygon points="cx,cy-hh cx+hw,cy cx,cy+hh cx-hw,cy"
         fill="var(--fig-node-fill)" stroke="var(--fig-node-stroke)"
         stroke-width="var(--fig-stroke-width)"/>
<text x="cx" y="cy" text-anchor="middle" dominant-baseline="central"
      class="diagram-text" font-size="14">Condition?</text>
```

---

## Pattern 5: Data Processing Pipeline

**When to use:** User describes data transforms, preprocessing, feature extraction, ETL.

**SVG Building Blocks:**

- **Transform block:** Rectangle with operation name.
- **Data format indicator:** Small text label below connectors showing data shape.
- **Branch point:** Circle at pipeline fork/merge points.
- **Parallel paths:** Vertically stacked pipelines with merge point.

**Layout Algorithm:**

1. Left-to-right primary flow.
2. Data shape annotations between blocks: `[B, 3, 224, 224]` → transform → `[B, 768]`.
3. Fork points use a small circle; merge points use a small circle or "concat" block.
4. Parallel paths stack vertically with the same horizontal extent.

**Shape Annotations:**

Use monospace font, small size (12-13px), color `--fig-muted`:
```svg
<text class="dimension-label" x="350" y="165"
      font-family="SF Mono, Fira Code, Consolas, monospace"
      font-size="12" fill="var(--fig-muted)">[B, 768, 14, 14]</text>
```

---

## Pattern 6: Comparison / Ablation Table

**When to use:** User wants a styled comparison table as part of the figure (not a LaTeX table in the paper body).

**SVG Building Blocks:**

- **Table structure:** SVG `<rect>` for cells, `<text>` for content, `<line>` for borders.
- **Header row:** Darker background fill.
- **"Ours" row:** Highlighted with `--fig-accent` at low opacity.
- **Best values:** Bold text, or colored with `--fig-accent`.
- **Checkmarks:** `<path>` or Unicode character ✓.
- **Crosses:** `<path>` or Unicode character ✗.

**Layout Algorithm:**

1. Define column widths based on content (wider for method names, narrower for metrics).
2. Fixed row height (30-40px).
3. Alternate row backgrounds for readability (optional, subtle).
4. Right-align numeric values.
5. Left-align method names.
6. Bold or color the best value in each column.

**Table Cell Construction:**

```svg
<g id="table">
  <!-- Header row -->
  <rect x="0" y="0" width="600" height="36" fill="#f3f4f6"/>
  <text x="10" y="24" font-weight="600" class="diagram-text" font-size="14">Method</text>
  <text x="200" y="24" font-weight="600" class="diagram-text" font-size="14" text-anchor="end">Top-1</text>
  <!-- Data rows... -->
  <!-- "Ours" row highlighted -->
  <rect x="0" y="144" width="600" height="36" fill="rgba(37, 99, 235, 0.08)"/>
</g>
```

---

## Pattern 7: Attention / Feature Visualization Grid

**When to use:** User has attention maps or feature visualizations to arrange in a systematic grid for comparison.

This pattern is primarily **assembly** (placing provided image assets) but with **created** structural elements (grid lines, labels, zoom insets).

**SVG Building Blocks:**

- **Image cells:** `<image>` elements in a grid.
- **Grid lines:** Thin `<line>` elements separating cells.
- **Column/row headers:** `<text>` labels.
- **Zoom inset:** Small panel with ROI connector to source.

**Layout Algorithm:**

1. Define grid: rows = samples, columns = methods/layers.
2. All cells same size.
3. Tight spacing (2-4px gutters).
4. Column headers above, row headers to the left.
5. Optional: zoom insets for detail panels placed outside the main grid.

---

## SVG Building Block Library

Reusable SVG snippets. Adapt positions, sizes, colors, and text to each diagram.

### Rectangular Block with Text

```svg
<g transform="translate(x, y)">
  <rect width="120" height="50" rx="6"
        fill="var(--fig-node-fill)" stroke="var(--fig-node-stroke)"
        stroke-width="var(--fig-stroke-width)"/>
  <text x="60" y="30" text-anchor="middle" dominant-baseline="central"
        class="diagram-text" font-size="14">Layer Name</text>
</g>
```

### Rounded Block (for operations)

```svg
<g transform="translate(x, y)">
  <rect width="120" height="50" rx="25"
        fill="var(--fig-node-fill)" stroke="var(--fig-node-stroke)"
        stroke-width="var(--fig-stroke-width)"/>
  <text x="60" y="30" text-anchor="middle" dominant-baseline="central"
        class="diagram-text" font-size="14">ReLU</text>
</g>
```

### Straight Arrow Connector

```svg
<line x1="x1" y1="y1" x2="x2" y2="y2"
      stroke="var(--fig-ink)" stroke-width="var(--fig-stroke-width)"
      marker-end="url(#arrow)"/>
```

### Curved Arrow Connector (for skip connections)

```svg
<!-- Curve from (x1,y1) to (x2,y2) arcing through control points -->
<path d="M x1,y1 C cx1,cy1 cx2,cy2 x2,y2"
      fill="none" stroke="var(--fig-ink)" stroke-width="var(--fig-stroke-width)"
      marker-end="url(#arrow)"/>
```

**Control point calculation for skip connections:**
- For a rightward skip over distance D, use control points offset vertically by D*0.3 above the main flow.
- For a downward skip, offset horizontally.

### Database Cylinder

```svg
<g transform="translate(x, y)">
  <rect x="0" y="10" width="80" height="40" fill="var(--fig-node-fill)"
        stroke="var(--fig-node-stroke)" stroke-width="var(--fig-stroke-width)"/>
  <ellipse cx="40" cy="10" rx="40" ry="10" fill="var(--fig-node-fill)"
           stroke="var(--fig-node-stroke)" stroke-width="var(--fig-stroke-width)"/>
  <ellipse cx="40" cy="50" rx="40" ry="10" fill="var(--fig-node-fill)"
           stroke="var(--fig-node-stroke)" stroke-width="var(--fig-stroke-width)"/>
  <text x="40" y="35" text-anchor="middle" class="diagram-text" font-size="13">Dataset</text>
</g>
```

### Dashed Boundary Box (for subsystems)

```svg
<g>
  <rect x="x" y="y" width="w" height="h" rx="8"
        fill="none" stroke="var(--fig-muted)" stroke-width="1"
        stroke-dasharray="6 4"/>
  <text x="x+8" y="y-6" class="diagram-text" font-size="12"
        fill="var(--fig-muted)">Subsystem Name</text>
</g>
```

### Plus/Merge Circle (for residual connections)

```svg
<g transform="translate(cx, cy)">
  <circle r="12" fill="white" stroke="var(--fig-ink)" stroke-width="var(--fig-stroke-width)"/>
  <text x="0" y="1" text-anchor="middle" dominant-baseline="central"
        class="diagram-text" font-size="16" font-weight="700">+</text>
</g>
```

### Iteration Label (for repeated blocks)

```svg
<text x="x" y="y" class="diagram-text" font-size="13"
      fill="var(--fig-muted)" font-style="italic">× 12</text>
```

---

## Abstraction Guidelines

To keep diagrams readable:

- **Repeated layers:** Show as a single block with "× N" label. Never draw 12 identical transformer blocks.
- **Standard operations:** Group (Conv → BN → ReLU) into a single "Conv Block" unless internal details matter.
- **Parallel paths:** Show as 2-3 representative paths. Use "..." or "× K heads" for larger parallel structures.
- **Encoder-decoder:** Show as two large blocks with a connection, not as the full internal structure of each.
- **Detail insets:** If one part of the architecture needs more detail, show it as a zoomed inset connected to the main diagram.

The goal is a **communication diagram**, not a code blueprint. Show the key ideas and structure, not every computational step.
