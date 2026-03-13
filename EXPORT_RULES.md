# Export Rules for Auto Figures

Publication-aware export guidance with vector PDF as the primary output target.

## Primary Export Philosophy

- keep vector elements vector — text, lines, shapes must survive as paths in PDF
- keep raster elements at sufficient effective resolution
- avoid fragile browser-only constructs when export reliability matters
- the generated HTML is the review artifact; the PDF is the publication deliverable

## Preferred Output Order

1. **PDF (vector)** — primary deliverable for manuscripts. Must preserve vector fidelity.
2. **SVG** — for further editing in Illustrator/Inkscape if needed.
3. **Raster (PNG)** — only when explicitly requested or for web/social media use.

---

## Vector PDF Export Methods

### Method 1: Browser Print-to-PDF (simplest, recommended)

1. Open the figure HTML in Chrome
2. `Cmd+P` (macOS) or `Ctrl+P` (Windows/Linux)
3. Set destination to "Save as PDF"
4. Set margins to **"None"** (NOT "Default" or "Minimum")
5. **Uncheck** "Headers and footers" if the option appears
6. Save

The CSS includes `@page { margin: 0; size: WIDTHmm HEIGHTmm; }` which:
- Removes the page margin areas where browsers render timestamps and file paths
- Sets the exact PDF dimensions to match the figure
- Combined with `@media print`, hides the review toolbar, guides, editing UI, and viewport decorations

**Troubleshooting:** If you still see timestamps (top-left) or file paths (bottom-left) in the PDF:
- Ensure margins are set to "None" in the print dialog
- In Chrome: go to "More settings" → uncheck "Headers and footers"
- Use Chrome (recommended) rather than Safari for most reliable output
- If all else fails, use Method 2 (Chrome headless) which never adds headers/footers

### Method 2: Chrome Headless (scriptable, recommended)

```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --headless --print-to-pdf=figure.pdf --no-margins --no-pdf-header-footer figure.html

# Linux
google-chrome --headless --print-to-pdf=figure.pdf --no-margins --no-pdf-header-footer figure.html
```

**Best for:** Reproducible, consistent PDF output. Suitable for CI/CD pipelines.

### Method 3: cairosvg (for pure SVG files)

```bash
pip install cairosvg
cairosvg figure.svg -o figure.pdf
```

**Best for:** When the figure is a standalone SVG (not embedded in HTML). Highest vector fidelity.

**Limitation:** Does not process HTML/CSS — only works with pure SVG input.

### Method 4: Puppeteer Script (advanced)

```javascript
const puppeteer = require('puppeteer');
const browser = await puppeteer.launch();
const page = await browser.newPage();
await page.goto('file:///path/to/figure.html', {waitUntil: 'networkidle0'});
await page.pdf({
  path: 'figure.pdf',
  width: '180mm',
  height: '120mm',
  printBackground: true,
  margin: {top: 0, right: 0, bottom: 0, left: 0}
});
await browser.close();
```

**Best for:** Precise dimension control.

### Method 5: Built-in SVG Export (from review HTML)

Click the **Export SVG** button in the review toolbar. This:

1. Clones the SVG canvas element
2. Removes review guides and editing artifacts
3. Resolves CSS custom properties to computed values via `getComputedStyle`
4. Embeds essential figure styles as an inline `<style>` block
5. Downloads a standalone `.svg` file

**Best for:** Further editing in Illustrator or Inkscape. Text remains as `<text>` elements (editable). All vector elements preserved.

**Limitation:** CSS custom properties (`var(--fig-*)`) are resolved at export time. If the SVG viewer doesn't support CSS variables in SVG, the embedded computed values ensure correct rendering.

---

## SVG Safety Rules for PDF Export

### Prefer (safe for PDF)

- `<text>` — text remains selectable and vector in PDF
- `<path>` — arbitrary shapes, clean paths
- `<rect>`, `<line>`, `<polyline>`, `<polygon>` — simple geometry
- `<image>` — embedded raster content (PNG/JPEG)
- `<g>` — grouping
- simple `<clipPath>` — basic clipping
- `<marker>` — arrowheads
- `<linearGradient>`, `<radialGradient>` — simple gradients

### Avoid or Minimize (may break in PDF)

- `foreignObject` — **NEVER use for important content.** Text inside `foreignObject` may be rasterized or lost in PDF.
- complex `<filter>` elements — blur, drop-shadow, feComposite chains may rasterize
- heavy blur/shadow pipelines — use simple strokes instead of shadows
- deeply nested transforms — flatten where possible
- browser-specific CSS tricks — `backdrop-filter`, CSS `filter()`, `-webkit-*` properties
- CSS `background-image` on SVG elements — use SVG `<pattern>` or `<image>` instead
- `transform-origin` combined with percentage-based positioning — behavior varies
- `overflow: hidden` or `overflow: auto` on HTML containers wrapping SVG — Chrome converts these to PDF clip paths, causing all SVG elements to be grouped under one clipping mask in Illustrator (use `overflow: visible` in `@media print`)

### Text Rules

- Use `<text>` elements, never `<div>` inside `foreignObject` for figure text
- Set `font-family` directly on each `<text>` element or via CSS class
- Use `text-anchor` and `dominant-baseline` for positioning
- Avoid relying on CSS `line-height` or `white-space` for SVG text layout

---

## Important Clarification: DPI/PPI

A vector figure is not meaningfully defined by a fixed PPI value.

- **PPI / DPI constraints only apply to raster content** (PNG, JPEG images placed in the figure)
- Vector text, lines, boxes, arrows, and shapes have infinite resolution — they scale perfectly
- When a journal asks for "300 DPI figures," they mean raster content. Vector elements are always acceptable.

## Raster Resolution Check

For each raster asset placed in the figure:

1. Know the asset's pixel dimensions (e.g., 1200 x 800 px)
2. Know its placed size in the figure (e.g., 90mm x 60mm)
3. Calculate effective DPI: `pixel_dimension / (placed_mm / 25.4)`
4. Example: 1200px / (90mm / 25.4) = 1200 / 3.543 = 339 DPI ✓

Warn the user when effective DPI is below target:

| Content Type | Minimum DPI |
|-------------|-------------|
| Photographs, microscopy | 300 |
| Mixed line + raster | 300-600 |
| Screenshots, UI captures | 150 (acceptable for supplementary) |
| Pure line art | Must remain vector |

---

## Font Rules

- **Default font:** Arial. Helvetica as fallback.
- **Maximum 3 font sizes per figure:** label (~8pt), body (~7pt), annotation (~6pt)
- keep figure-wide font choices consistent across all panels
- avoid `foreignObject` for text
- when assembling SVG assets from different sources, use `scripts/extract_svg_text.py --set-font "Arial"` to standardize fonts
- do not rely on exotic web fonts for publication deliverables

---

## Venue-Specific Export Requirements

| Venue | Format | DPI (raster) | Max File Size | Color Space | Notes |
|-------|--------|-------------|---------------|-------------|-------|
| NeurIPS / ICML / ICLR | PDF | 300+ | No limit | RGB | Embedded in LaTeX via `\includegraphics` |
| CVPR / ECCV / ICCV | PDF | 300+ | No limit | RGB | Embedded in LaTeX |
| ACL / EMNLP | PDF | 300+ | No limit | RGB | Embedded in LaTeX |
| Nature / Science / Cell | PDF or EPS | 300+ | 5MB | RGB or CMYK | May require specific dimensions |
| IEEE Transactions | PDF or EPS | 300+ | Varies | RGB or CMYK | Check specific journal guidelines |
| ACM (CHI, etc.) | PDF | 300+ | No limit | RGB | Embedded in LaTeX or Word |
| arXiv preprint | PDF | 200+ | 10MB total | RGB | More lenient, but quality still matters |

---

## Final Delivery Checklist

Before declaring the figure complete:

- [ ] Panel labels are crisp, aligned, and consistently placed
- [ ] Annotation strokes are consistent across the figure
- [ ] Legends are readable and not competing with panels
- [ ] All text uses `<text>` elements (no `foreignObject`)
- [ ] No `foreignObject`, complex filters, or fragile CSS remains
- [ ] Raster assets meet effective DPI expectations at placed size
- [ ] Fonts are from the safe list or explicitly accepted by the user
- [ ] No review-only guides remain in the final output
- [ ] `@page` size matches the figure dimensions (no browser watermarks in PDF)
- [ ] The figure is readable at the actual intended width
- [ ] PDF export tested: vectors remain vector, text is selectable
- [ ] Colors are consistent with the chosen style preset

## Post-Export Verification

After generating the PDF:

1. Open in a PDF viewer that shows vector/raster status (e.g., Acrobat, Illustrator)
2. Zoom to 400% — text and lines should remain crisp (vector)
3. Select text with the text tool — it should be selectable (not rasterized)
4. Check that raster images are not upscaled or blurry
5. Verify overall dimensions match the target (single column, double column, etc.)

## If the User Requests Raster Output

When exporting a raster final figure (PNG):

- use the target physical dimensions first
- then calculate the pixel output needed for the requested DPI
- example: 180mm wide at 300 DPI = 180/25.4 * 300 = 2126 px wide
- be explicit about any vector-to-raster tradeoffs

## Honesty Requirement

If export confidence is partial because of mixed assets, PDF limitations, or uncertain journal requirements, say so explicitly instead of overstating certainty. It is better to flag a potential issue than to deliver a figure that fails journal submission.
