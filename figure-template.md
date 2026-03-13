# Figure Template

Use this as the baseline structure for HTML/SVG review artifacts.

## Goals

The artifact should:

- open directly in a browser with no build step
- show the assembled/created figure at realistic scale
- support zoom for inspection
- optionally show review guides
- include print-ready styling for PDF export
- keep the figure structure simple enough to export safely

## Recommended File Structure

A single HTML file with:

- inline CSS (including full `figure-base.css` with preset overrides)
- a wrapper for review controls
- one main SVG figure canvas with layered groups
- `<defs>` section for reusable markers and gradients
- optional review-only guide layer
- minimal inline JavaScript for zoom, guide toggles, and export helpers
- optional inline editing support

## Suggested DOM Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Figure: [figure title]</title>
  <!-- Google Fonts link here if using non-system fonts -->
  <style>
    /* === FIGURE BASE CSS === */
    /* Include full contents of figure-base.css here */

    /* === PRESET OVERRIDES === */
    :root {
      /* Override variables from the chosen style preset */
    }

    /* === FIGURE-SPECIFIC STYLES === */
    /* Any styles specific to this figure */
  </style>
</head>
<body>
  <div class="app-shell">

    <header class="review-toolbar">
      <div class="review-meta">
        <!-- Figure title, venue, dimensions -->
      </div>
      <div class="review-controls">
        <button onclick="zoomIn()">Zoom In</button>
        <button onclick="zoomOut()">Zoom Out</button>
        <button onclick="fitToView()">Fit</button>
        <button onclick="toggleGuides()">Guides</button>
        <button onclick="exportView()">Export PDF</button>
      </div>
    </header>

    <main class="figure-stage">
      <div class="figure-viewport">
        <svg class="figure-canvas" viewBox="0 0 1800 1200"
             role="img" aria-label="Scientific figure">

          <defs>
            <!-- Arrowhead markers -->
            <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
                    markerWidth="8" markerHeight="8" orient="auto-start-reverse">
              <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fig-ink)"/>
            </marker>
            <marker id="arrow-accent" viewBox="0 0 10 10" refX="9" refY="5"
                    markerWidth="8" markerHeight="8" orient="auto-start-reverse">
              <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--fig-accent)"/>
            </marker>
            <!-- Additional markers, gradients, clipPaths as needed -->
          </defs>

          <!-- Layer 1: Panel frames and backgrounds -->
          <g id="panel-frames">
            <!-- Optional boundaries, white backplates, background boxes -->
          </g>

          <!-- Layer 2: Assembled assets -->
          <g id="panel-assets">
            <!-- Placed SVG content, <image> raster assets, placeholders -->
          </g>

          <!-- Layer 3: Created diagram elements -->
          <g id="creation-elements">
            <!-- Architecture diagrams, flowcharts, pipelines -->
            <!-- Created by the skill from text descriptions -->
          </g>

          <!-- Layer 4: Annotation geometry -->
          <g id="annotation-geometry">
            <!-- Arrows, boxes, brackets, connectors, swatches -->
          </g>

          <!-- Layer 5: Annotation text -->
          <g id="annotation-text">
            <!-- Panel labels, legend text, dimension labels, callouts -->
          </g>

          <!-- Layer 6: Review guides (hidden in export) -->
          <g id="review-guides" data-review-only="true">
            <!-- Alignment guides, panel bounds, debug labels -->
          </g>

        </svg>
      </div>
    </main>

  </div>

  <script>
    /* === REVIEW CONTROLS === */
    // Minimal JavaScript for review functionality
  </script>
</body>
</html>
```

## Canvas Sizing Guidance

Use a figure-space coordinate system tied to intended final dimensions.

Recommended mapping: **10 SVG units = 1 mm**

Examples:

| Target Size | viewBox |
|------------|---------|
| 180mm x 120mm (full width) | `0 0 1800 1200` |
| 85mm x 85mm (single column square) | `0 0 850 850` |
| 114mm x 80mm (1.5 column) | `0 0 1140 800` |
| 180mm x 60mm (full width, short) | `0 0 1800 600` |

Keep layout math simple and proportional.

## Required Layers

### `panel-frames`
Optional boundaries, white backplates, and panel background boxes. Use `class="panel-frame"` for styling.

### `panel-assets`
Contains placed SVG content (inlined), `<image>` raster assets, or placeholders.

### `creation-elements`
Contains SVG content **created** by the skill from text descriptions — architecture diagrams, flowcharts, pipeline visualizations. Uses classes from `figure-base.css`: `diagram-node`, `diagram-text`, `diagram-connector`, `dimension-label`.

### `annotation-geometry`
Contains arrows, boxes, brackets, scale bars, swatches, and connector lines. Uses classes: `annotation-line`, `connector-line`, `roi-box`.

### `annotation-text`
Contains panel labels, legend text, dimension annotations, and callouts. Uses classes: `panel-label`, `legend-text`, `annotation-text`.

### `review-guides`
Contains optional alignment guides, panel bounds, or debug labels. Always uses `data-review-only="true"` attribute. Hidden in print/export via CSS.

## Recommended Review Controls

Keep controls minimal:

- **Zoom In / Out** — scale the SVG viewport
- **Fit to View** — reset to fit viewport width
- **Toggle Guides** — show/hide the review-guides layer
- **Export PDF** — show export instructions or trigger `window.print()`

## Minimal Review JavaScript

```javascript
let zoom = 1;
const canvas = document.querySelector('.figure-canvas');
const viewport = document.querySelector('.figure-viewport');

function zoomIn() {
  zoom = Math.min(zoom * 1.25, 5);
  canvas.style.width = `${zoom * 100}%`;
}

function zoomOut() {
  zoom = Math.max(zoom / 1.25, 0.25);
  canvas.style.width = `${zoom * 100}%`;
}

function fitToView() {
  zoom = 1;
  canvas.style.width = '100%';
}

function toggleGuides() {
  document.body.classList.toggle('guides-hidden');
}

function exportView() {
  // Trigger browser print dialog for PDF export
  window.print();
}
```

Avoid large dependencies and avoid building a state-heavy application. The review is secondary to the figure itself.

## Optional: Inline Editing Support

When the user requests inline editing capability, add JS-based text editing:

```javascript
// Enable click-to-edit on text elements
document.querySelectorAll('.panel-label, .annotation-text, .diagram-text, .legend-text').forEach(el => {
  el.style.cursor = 'pointer';
  el.addEventListener('dblclick', function() {
    const currentText = this.textContent;
    const input = prompt('Edit text:', currentText);
    if (input !== null) {
      this.textContent = input;
    }
  });
});
```

This is a lightweight approach. For more sophisticated editing, the primary loop remains: user feedback → Claude updates code → regenerate artifact.

## Modification Workflow

When revising an existing figure:

- preserve `id` values for major groups
- keep panel grouping stable
- isolate newly added annotations in separate groups if useful
- maintain the layer order: frames → assets → creation → annotation-geom → annotation-text → guides

## Final Export Preparation

For final delivery:

- remove or hide `review-guides` (done automatically via `@media print`)
- remove debug labels and placeholder fills
- ensure text and overlay geometry remain crisp
- verify the `viewBox` dimensions match the intended physical size
