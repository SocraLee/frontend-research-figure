# Figure Template

Use this as the baseline structure for HTML/SVG review artifacts.

## Goals

The artifact should:

- open directly in a browser with no build step
- show the assembled/created figure at realistic scale
- support zoom for inspection
- support inline editing (text + element repositioning)
- optionally show review guides
- export clean vector PDF via `Cmd+P` with no browser watermarks
- keep the figure structure simple enough to export safely

## Recommended File Structure

A single HTML file with:

- inline CSS (including full `figure-base.css` with preset overrides)
- `@page` rule with explicit size matching the figure dimensions (suppresses browser headers/footers)
- a wrapper for review controls
- one main SVG figure canvas with layered groups
- `<defs>` section for reusable markers and gradients
- optional review-only guide layer
- inline JavaScript for zoom, guide toggles, inline editing, and export

## Suggested DOM Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Figure: [figure title]</title>
  <style>
    /* === PAGE SIZING (suppresses browser headers/footers in PDF) === */
    @page {
      margin: 0;
      size: 180mm 120mm; /* Match to figure dimensions */
    }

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
        <button onclick="toggleEdit()" id="editBtn">Edit</button>
        <button onclick="exportView()">Export PDF</button>
        <button onclick="exportSVG()">Export SVG</button>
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
            <!-- Add data-editable to elements that should be interactive -->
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
    /* === INLINE EDITING === */
    // See JavaScript sections below
  </script>
</body>
</html>
```

## @page Sizing Rule

**Critical for clean PDF export.** The `@page` CSS rule suppresses browser-injected headers (date) and footers (URL) by setting page margins to zero and specifying the exact output size.

Set the `size` value to match the figure's physical dimensions:

```css
@page {
  margin: 0;
  size: 180mm 120mm; /* full-width figure */
}
```

Common sizes:

| Figure Type | @page size |
|------------|-----------|
| Full width (double column) | `size: 180mm 120mm;` |
| Single column | `size: 85mm 85mm;` |
| 1.5 column | `size: 114mm 80mm;` |

The `@page` size should match the `viewBox` aspect ratio (10 SVG units = 1 mm).

## Canvas Sizing Guidance

Use a figure-space coordinate system tied to intended final dimensions.

Recommended mapping: **10 SVG units = 1 mm**

| Target Size | viewBox | @page size |
|------------|---------|-----------|
| 180mm x 120mm (full width) | `0 0 1800 1200` | `180mm 120mm` |
| 85mm x 85mm (single column) | `0 0 850 850` | `85mm 85mm` |
| 114mm x 80mm (1.5 column) | `0 0 1140 800` | `114mm 80mm` |
| 180mm x 60mm (full width, short) | `0 0 1800 600` | `180mm 60mm` |

## Required Layers

### `panel-frames`
Optional boundaries, white backplates, and panel background boxes. Use `class="panel-frame"` for styling.

### `panel-assets`
Contains placed SVG content (inlined), `<image>` raster assets, or placeholders.

### `creation-elements`
Contains SVG content **created** by the skill from text descriptions — architecture diagrams, flowcharts, pipeline visualizations. Uses classes: `diagram-node`, `diagram-text`, `diagram-connector`, `dimension-label`. Add `data-editable` attribute to elements that should be interactive.

### `annotation-geometry`
Contains arrows, boxes, brackets, scale bars, swatches, and connector lines. Uses classes: `annotation-line`, `connector-line`, `roi-box`.

### `annotation-text`
Contains panel labels, legend text, dimension annotations, and callouts. Uses classes: `panel-label`, `legend-text`, `annotation-text`.

### `review-guides`
Contains optional alignment guides, panel bounds, or debug labels. Always uses `data-review-only="true"` attribute. Hidden in print/export via CSS.

## The `data-editable` Attribute

Add `data-editable` to any SVG element that should be interactive in edit mode:

- `<rect data-editable>` — can be selected, dragged, resized
- `<image data-editable>` — can be selected, dragged, resized
- `<g data-editable>` — the group can be selected and dragged as a unit
- `<text data-editable>` — can be double-clicked to edit content

Apply `data-editable` to:
- Panel frames and image panels
- Diagram node groups (the `<g>` wrapping rect + text)
- Panel labels and annotation text
- Legend groups

Do NOT apply `data-editable` to:
- Arrowhead markers in `<defs>`
- Review guides
- Individual elements inside an already-editable `<g>`

## Review Controls

Keep controls minimal:

- **Zoom In / Out** — scale the SVG viewport
- **Fit to View** — reset to fit viewport width
- **Toggle Guides** — show/hide the review-guides layer
- **Edit** — toggle edit mode (enables select/drag/resize/text editing)
- **Export PDF** — trigger `window.print()` for clean PDF output

## Review JavaScript

```javascript
/* === ZOOM CONTROLS === */
let zoom = 1;
const canvas = document.querySelector('.figure-canvas');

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
  window.print();
}

function exportSVG() {
  const svg = canvas.cloneNode(true);
  // Remove review-only elements and editing artifacts
  svg.querySelectorAll('[data-review-only], .fig-resize-handle').forEach(el => el.remove());
  // Resolve CSS custom properties to computed values
  const computed = getComputedStyle(document.documentElement);
  const vars = [
    '--fig-bg', '--fig-ink', '--fig-accent', '--fig-muted', '--fig-line',
    '--fig-node-fill', '--fig-node-stroke',
    '--fig-cat-1', '--fig-cat-2', '--fig-cat-3', '--fig-cat-4', '--fig-cat-5',
    '--fig-font-label', '--fig-font-body',
    '--fig-label-size', '--fig-body-size', '--fig-annotation-size',
    '--fig-stroke-width', '--fig-panel-label-weight'
  ];
  const rootVars = vars.map(v => `  ${v}: ${computed.getPropertyValue(v).trim()};`).join('\n');
  const styleEl = document.createElementNS('http://www.w3.org/2000/svg', 'style');
  styleEl.textContent = `:root {\n${rootVars}\n}\n` +
    /* Embed essential figure styles inline */
    `.panel-label { font-family: var(--fig-font-label); font-size: var(--fig-label-size); font-weight: var(--fig-panel-label-weight); fill: var(--fig-ink); }` +
    `.diagram-node { fill: var(--fig-node-fill); stroke: var(--fig-node-stroke); stroke-width: var(--fig-stroke-width); }` +
    `.diagram-text { font-family: var(--fig-font-body); font-size: var(--fig-body-size); fill: var(--fig-ink); }` +
    `.diagram-connector { stroke: var(--fig-ink); stroke-width: var(--fig-stroke-width); fill: none; }` +
    `.annotation-line, .connector-line { stroke: var(--fig-ink); stroke-width: var(--fig-stroke-width); fill: none; }` +
    `.annotation-text, .legend-text { font-family: var(--fig-font-body); font-size: var(--fig-annotation-size); fill: var(--fig-ink); }`;
  svg.prepend(styleEl);
  // Set SVG namespace and remove HTML-specific attributes
  svg.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
  svg.removeAttribute('class');
  svg.removeAttribute('style');
  // Download
  const blob = new Blob([svg.outerHTML], { type: 'image/svg+xml' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = document.title.replace('Figure: ', '').replace(/\s+/g, '-').toLowerCase() + '.svg';
  a.click();
  URL.revokeObjectURL(a.href);
}
```

## Inline Editing JavaScript

Include this by default in all generated figures. It provides two capabilities:

### Text Editing (double-click)

```javascript
/* === TEXT EDITING === */
document.querySelectorAll('text[data-editable]').forEach(el => {
  el.addEventListener('dblclick', function(e) {
    if (!document.body.classList.contains('edit-mode')) return;
    e.stopPropagation();
    const input = prompt('Edit text:', this.textContent);
    if (input !== null) this.textContent = input;
  });
});
```

### Element Select, Drag, and Resize

```javascript
/* === ELEMENT EDITING === */
let selected = null;
let dragging = false;
let dragStart = { x: 0, y: 0 };
let elemStart = { x: 0, y: 0 };

function toggleEdit() {
  document.body.classList.toggle('edit-mode');
  const btn = document.getElementById('editBtn');
  btn.classList.toggle('active');
  if (!document.body.classList.contains('edit-mode')) deselect();
}

function deselect() {
  if (selected) selected.classList.remove('fig-selected');
  selected = null;
  // Remove any resize handles
  document.querySelectorAll('.fig-resize-handle').forEach(h => h.remove());
}

// Click to select editable elements
canvas.addEventListener('click', function(e) {
  if (!document.body.classList.contains('edit-mode')) return;
  const target = e.target.closest('[data-editable]');
  deselect();
  if (target) {
    selected = target;
    selected.classList.add('fig-selected');
    addResizeHandle(target);
  }
});

// Drag to move selected element
canvas.addEventListener('mousedown', function(e) {
  if (!selected || !document.body.classList.contains('edit-mode')) return;
  const target = e.target.closest('[data-editable]');
  if (target !== selected && !e.target.classList.contains('fig-resize-handle')) return;
  if (e.target.classList.contains('fig-resize-handle')) return; // handled separately
  dragging = true;
  const pt = svgPoint(e);
  dragStart = { x: pt.x, y: pt.y };
  const tx = selected.transform?.baseVal?.getItem(0);
  if (tx && tx.type === SVGTransform.SVG_TRANSFORM_TRANSLATE) {
    elemStart = { x: tx.matrix.e, y: tx.matrix.f };
  } else {
    elemStart = {
      x: parseFloat(selected.getAttribute('x') || 0),
      y: parseFloat(selected.getAttribute('y') || 0)
    };
  }
  e.preventDefault();
});

canvas.addEventListener('mousemove', function(e) {
  if (!dragging || !selected) return;
  const pt = svgPoint(e);
  const dx = pt.x - dragStart.x;
  const dy = pt.y - dragStart.y;
  const tx = selected.transform?.baseVal?.getItem(0);
  if (tx && tx.type === SVGTransform.SVG_TRANSFORM_TRANSLATE) {
    tx.setTranslate(elemStart.x + dx, elemStart.y + dy);
  } else if (selected.hasAttribute('x')) {
    selected.setAttribute('x', elemStart.x + dx);
    selected.setAttribute('y', elemStart.y + dy);
  } else {
    // Fallback: set transform
    selected.setAttribute('transform', `translate(${elemStart.x + dx}, ${elemStart.y + dy})`);
  }
  // Update resize handle position
  updateResizeHandle();
});

canvas.addEventListener('mouseup', function() { dragging = false; });

// Delete selected element
document.addEventListener('keydown', function(e) {
  if (!selected || !document.body.classList.contains('edit-mode')) return;
  if (e.key === 'Delete' || e.key === 'Backspace') {
    if (document.activeElement.tagName === 'INPUT') return;
    selected.remove();
    deselect();
  }
});

// Helper: convert mouse event to SVG coordinates
function svgPoint(e) {
  const pt = canvas.createSVGPoint();
  pt.x = e.clientX;
  pt.y = e.clientY;
  return pt.matrixTransform(canvas.getScreenCTM().inverse());
}

// Helper: add resize handle to bottom-right of selected element
function addResizeHandle(el) {
  document.querySelectorAll('.fig-resize-handle').forEach(h => h.remove());
  const bbox = el.getBBox();
  const handle = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
  handle.setAttribute('class', 'fig-resize-handle');
  handle.setAttribute('x', bbox.x + bbox.width - 6);
  handle.setAttribute('y', bbox.y + bbox.height - 6);
  handle.setAttribute('width', 12);
  handle.setAttribute('height', 12);
  handle.setAttribute('rx', 2);

  let resizing = false, rStart = {}, origBBox = {};
  handle.addEventListener('mousedown', function(e) {
    e.stopPropagation();
    resizing = true;
    rStart = svgPoint(e);
    origBBox = { w: bbox.width, h: bbox.height };
  });
  canvas.addEventListener('mousemove', function(e) {
    if (!resizing) return;
    const pt = svgPoint(e);
    const dw = pt.x - rStart.x;
    const dh = pt.y - rStart.y;
    const rect = el.tagName === 'rect' ? el : el.querySelector('rect');
    const img = el.tagName === 'image' ? el : el.querySelector('image');
    if (rect) {
      rect.setAttribute('width', Math.max(20, origBBox.w + dw));
      rect.setAttribute('height', Math.max(20, origBBox.h + dh));
    }
    if (img) {
      img.setAttribute('width', Math.max(20, origBBox.w + dw));
      img.setAttribute('height', Math.max(20, origBBox.h + dh));
    }
    updateResizeHandle();
  });
  canvas.addEventListener('mouseup', function() { resizing = false; });

  canvas.appendChild(handle);
}

function updateResizeHandle() {
  if (!selected) return;
  const handle = document.querySelector('.fig-resize-handle');
  if (!handle) return;
  const bbox = selected.getBBox();
  handle.setAttribute('x', bbox.x + bbox.width - 6);
  handle.setAttribute('y', bbox.y + bbox.height - 6);
}
```

## Modification Workflow

When revising an existing figure:

- preserve `id` values for major groups
- keep panel grouping stable
- isolate newly added annotations in separate groups if useful
- maintain the layer order: frames → assets → creation → annotation-geom → annotation-text → guides

## Final Export Preparation

For final delivery:

- review guides hidden automatically via `@media print`
- editing UI (selection outline, resize handles) hidden via `@media print`
- `@page { margin: 0 }` suppresses browser timestamps and file paths
- verify the `@page size` matches the figure dimensions
- verify the `viewBox` dimensions match the intended physical size
