---
name: auto-figures
description: "Create and assemble publication-ready scientific figures for CS research. Builds multi-panel layouts, creates architecture/pipeline/flowchart diagrams from descriptions, and exports vector PDF. Use when the user wants to build, revise, or create a research figure, graphical abstract, or methods diagram."
---

# Auto Figures

Create and assemble scientific figures in a browser-friendly, SVG-first workflow. Replaces Adobe Illustrator for the narrow but high-value task of assembling panels, aligning layouts, and creating CS diagrams.

## Core Principles

1. **Show first, Ask then** — generate 2-3 visual previews for the user to react to. People discover what they want by seeing it, not by answering abstract questions.
2. **Create AND Assemble** — create CS-domain diagrams (architectures, pipelines, flowcharts) from text descriptions. Assemble external assets (plots, photos, experimental results) from provided files. Never fabricate scientific data or experimental results.
3. **Story First** — every figure tells a story within the paper. Understand the narrative before proposing layouts.
4. **SVG-First, Vector-Safe** — preserve vector fidelity throughout. All created elements must remain vector. Export to PDF with vectors intact.
5. **Publication Awareness** — typography, line weights, colors, and spacing must be appropriate for the target venue (journal vs. conference, single vs. double column).

## Capability Boundaries

### Will Create in SVG (from text descriptions)

- deep learning model architecture diagrams (layers, skip connections, attention heads)
- training / inference pipeline visualizations
- system architecture diagrams (client-server, microservices, data flow)
- algorithm flowcharts and decision trees
- comparison tables and benchmark result layouts
- method overview schematics
- graphical abstracts for CS papers
- data processing pipelines
- ablation study result layouts

### Expects as Input Assets (will NOT create)

- experimental result plots (matplotlib, seaborn, etc. — user provides SVG/PNG)
- photographs, microscopy, medical imaging
- complex biological / chemical illustrations
- hand-drawn sketches or artistic illustrations
- 3D renderings or CAD outputs
- geographic maps or satellite imagery

**The dividing line:** if the visual encodes measured data that must be scientifically accurate, it must come from the user. If the visual encodes structure or process that can be faithfully described in text, the skill creates it.

## Non-Goals

Do not treat this skill as:

- a full illustration product (use Illustrator for freeform artistic work)
- a full arbitrary-PDF editor
- a substitute for generating actual experimental data or plots
- a tool for complex biomedical diagrams (cells, molecules, anatomical structures) — these should be input assets

---

## Phase 0: Detect Mode

Determine which mode applies:

- **Mode A: New Figure (Assembly + Creation)** — build a figure that may combine created diagrams with provided assets.
- **Mode B: Existing Figure Revision** — revise a prior figure artifact. Same flow as Mode A but with an existing starting point: (if SVG/PDF, transfer to PNG first) → read current figure → double-check Phase 1 if your are not fully aware of the story.
- **Mode C: Standalone Diagram Creation** — create a single CS diagram (architecture, pipeline, flowchart) without multi-panel assembly.

If the request mentions existing HTML/SVG, inspect that artifact before proposing changes.

---

## Phase 1: Story & Content Discovery

Phase 1 has 5 steps executed in strict order. **Do NOT skip or compress steps. Do NOT jump to Phase 2 until Step 1.5 is passed.**

For Mode C (standalone diagram), Step 1.1 uses only Questions 1 and 3. All other steps still apply in full.

---

### Step 1.1: Ask Classification Questions

Ask ALL of the following via a single AskUserQuestion call:

**Question 0 — Paper Context** (header: "The Big Picture"):
What story does your paper tell? What's the research about? Provide details that are directly & indirectly related to the figure to be created.

**Question 1 — Figure Context** (header: "Purpose"):
What story does this figure tell? Options:
- "Shows how our method works" — Architecture / pipeline / approach
- "Shows what we achieved" — Results / comparisons / ablations
- "Shows both method + results" — Combined overview figure
- "Visual summary" — Graphical abstract / teaser figure

**Question 2 — Content Sources** (header: "Materials", multiSelect: true):
What materials do you have? Options:
- "Result plots (SVG/PNG/PDF from matplotlib, etc.)"
- "Photographs or experimental images"
- "Text description of architecture/pipeline to create"
- "Rough sketch or existing figure to improve"

**Question 3 — Target Venue** (header: "Venue"):
Where is this being published? Options:
- "ML conference (NeurIPS, ICML, ICLR)"
- "Vision conference (CVPR, ECCV)"
- "Nature / Science / Cell family"
- "Preprint / arXiv / not sure"

**Question 4 — Column Width** (header: "Width"):
Figure width constraint? Options:
- "Single column (~85mm / 3.3in)"
- "1.5 column (~114mm / 4.5in)"
- "Full width / double column (~180mm / 7in)"
- "Not sure — suggest for me"

---

### Step 1.2: Process Input Assets

If the user provides assets, classify each as:
- editable vector (SVG)
- raster image (PNG/JPEG)
- placement-only (PDF)

**Handling Input SVG Assets:**

**Do NOT read the full content of input SVG files.** A single matplotlib plot SVG can be 50-100KB (5K-15K tokens) of path data and tick labels — reading it wastes context and provides no useful information.

Instead:
1. **Read only the first 5-10 lines** to extract `viewBox` / `width` / `height` for sizing
2. **Convert to PNG for visual understanding** if you need to see what the plot looks like:
   ```bash
   /Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
     --headless --screenshot=preview.png --window-size=800,600 input.svg
   ```
3. **Inline the SVG as-is** into the figure HTML without parsing internal elements
4. **To inspect or modify text** in input SVGs (font standardization, size adjustments), use:
   ```bash
   python scripts/extract_svg_text.py input.svg                    # extract text metadata (~200 tokens)
   python scripts/extract_svg_text.py input.svg --set-font "Arial" # batch modify font
   python scripts/extract_svg_text.py input.svg --set-size "25"    # batch modify size
   ```

If the user provides no assets, skip this step.

---

### Step 1.3: Deep-Read Research Context

**The classification questions in Step 1.1 are NOT enough to understand the research.** They only tell you the figure type — not the content. You must now build genuine understanding.

Read everything the user provides — paper draft, abstract, method section, related figures, reference images, prior figure attempts. If the user gave a paper PDF, read the relevant sections thoroughly (not just the abstract).

If the user's description so far is too brief (a sentence or two), ask targeted follow-up questions before proceeding:
- "Could you share your paper draft, abstract, or a detailed method description?"
- "What problem does this work solve? What is the key insight?"
- For architecture diagrams: "What are the key components? What is the data flow? Where is the novel contribution?"
- For result figures: "What are the baselines? What metric matters most? What's the key takeaway?"
- For pipeline diagrams: "What are the stages? What transforms happen at each step?"

**Do NOT proceed to Step 1.4 until you have enough context to understand the research.** A one-sentence description is almost never enough.

---

### Step 1.4: Produce Comprehension Summary

Present the following **three sections** to the user as a formatted message (not as a question — as a written summary for the user to review):

**Research Summary** (3-5 bullet points):
- What problem the paper addresses
- What the proposed method/approach is
- What makes it different from prior work (the key contribution)
- What the main results or findings are (if relevant to this figure)

**Figure Story** (1-2 sentences in this exact format):
> "This figure tells the reader that [narrative purpose]. After seeing this figure, the reader should understand [key takeaway]."

**Figure Highlights** (2-5 bullet points — the specific visual elements that must appear):
- Each highlight = one concrete thing the viewer should see or learn from the figure
- Examples: "the skip connection from encoder to decoder", "our method outperforms all baselines on metric X", "the three-stage pipeline: preprocess → train → evaluate"
- These directly drive what gets created/assembled in Phase 3

---

### Step 1.5: User Confirmation Gate (MANDATORY — DO NOT SKIP)

**HARD RULE: Do NOT proceed to Phase 2 until the user explicitly confirms the comprehension summary from Step 1.4.** Asking a few questions and jumping to creation is the #1 failure mode of this skill.

After presenting the summary, ask via AskUserQuestion (header: "Comprehension check"):
> "Is my understanding correct? Specifically: (1) does the Research Summary capture your work? (2) does the Figure Story match your intent? (3) are the Figure Highlights the right elements to feature?"

Options:
- "All correct — proceed to style" → move to Phase 2
- "Research Summary needs correction" → user corrects, revise summary, re-confirm
- "Figure Story is off" → user clarifies narrative, revise summary, re-confirm
- "Figure Highlights need adjustment" → user adds/removes/changes, revise summary, re-confirm

**Loop until the user selects "All correct."** Do not proceed to Phase 2 on partial confirmation or ambiguous responses.

**Why this gate exists:** A figure that looks polished but misrepresents the method is worse than a rough sketch that captures the right idea. The comprehension summary is not busywork — it is the blueprint that Phase 3 builds from. If the Figure Story or Highlights are wrong, everything downstream is wasted effort.

---

## Phase 2: Style Discovery (Show first, Ask then)

This is the critical visual discovery phase. Most people cannot articulate design preferences in words.

### Step 2.0: Collect Initial Idea

Before generating previews from scratch, ask (header: "Initial idea"):
Do you have any initial idea for this figure? Options:
- "Yes — let me describe" — user shares a rough idea (content layout, visual style, reference figure, etc.)
- "No — start from scratch"

This collects a vague direction (could be about content, layout, style, or anything) to inform the preview generation in Steps 2.1-2.3. It does NOT skip any subsequent step — all previews are still generated, but they are guided by the user's initial idea rather than starting from zero. This saves thinking tokens by narrowing the design space early.

### Step 2.1: Generate Style Previews

Read [STYLE_PRESETS.md](STYLE_PRESETS.md) for available presets.

Based on the venue from Phase 1, generate **2-3 single-panel HTML preview files** showing different aesthetic directions. Each preview should use the user's described content (simplified or placeholder-based) to show a representative mock figure.

Save previews to `.claude-design/figure-previews/` (style-a.html, style-b.html, style-c.html). Each should be self-contained, ~50-150 lines, showing the figure concept in that style.

| Venue | Suggested Presets to Preview |
|-------|------------------------------|
| ML conference (NeurIPS, ICML, ICLR) | ML Conference, Clean Minimal |
| Vision conference (CVPR, ECCV) | Vision Conference, Clean Minimal |
| Nature / Science / Cell | CNS Journal, Clean Minimal |
| Other / arXiv | Clean Minimal, ML Conference |

Open each preview automatically for the user.

### Step 2.2: User Picks Style

Ask (header: "Style"):
Which approach do you prefer? Options: Style A: [Name] / Style B: [Name] / Style C: [Name] / Custom

If "Custom", ask for specifics.

### Step 2.3: Layout Proposals

#### Multi-Panel Figures (Mode A)

Generate **2-3 layout option previews** — lightweight HTML showing panel arrangement as labeled rectangles with the chosen style applied.

Read [LAYOUT_PATTERNS.md](LAYOUT_PATTERNS.md) for available patterns.

Ask (header: "Layout"):
Which arrangement works best? Options: Layout A: [Name] / Layout B: [Name] / Layout C: [Name]

#### Standalone Diagrams (Mode C)

Even without multi-panel layout, a standalone diagram has its own internal layout (block placement, flow direction, grouping). Generate **1-2 wireframe previews** — lightweight HTML showing the diagram's spatial structure with brief placeholder text labels instead of final content.

The wireframe should show:
- approximate positions and relative sizes of major blocks
- flow direction (left-to-right, top-to-bottom, etc.)
- grouping boundaries (which blocks belong together)
- where connectors and annotations will go

Use simple labeled rectangles and arrows — no styling detail yet, just spatial structure. This validates the diagram's information architecture before investing in the full creation.

Ask (header: "Structure"):
Does this layout capture the right structure? Options: Looks good / Adjust flow direction / Rearrange blocks / Add or remove components

### Step 2.4: Font Size (optional)

The default is a 3-tier system based on 7pt (see STYLE_PRESETS.md). If the user wants to customize, ask (header: "Font size"):
Use default font sizes (8pt / 7pt / 6pt)? Options:
- "Default (8pt / 7pt / 6pt)" — recommended for most venues
- "Larger (9pt / 8pt / 7pt)" — for single-column or poster figures
- "Smaller (7pt / 6pt / 5pt)" — for dense multi-panel figures
- "Custom" — user specifies exact sizes

**Hard rule:** A figure must not use more than 3 font sizes. This ensures visual consistency. The 3 tiers are: panel labels, body text, and annotations.

---

## Phase 3: Assembly & Creation

Before generating, read these supporting files:
- [figure-template.md](figure-template.md) — HTML/SVG structure
- [figure-base.css](figure-base.css) — baseline styles (include in full)
- [ANNOTATION_PATTERNS.md](ANNOTATION_PATTERNS.md) — scientific overlays

### Assembly Path (for provided assets)

1. Place asset panels (SVG inlined where possible, raster as `<image>` elements)
2. Apply consistent panel framing using the chosen style preset
3. Add panel labels (a, b, c...)
4. Add annotations (arrows, brackets, legends, dimension labels)
5. Ensure consistent typography and stroke widths across the figure

### Creation Path (for described content)

Read [CREATION_PATTERNS.md](CREATION_PATTERNS.md) for CS diagram creation guidance.

1. Parse the text description into structural components
2. Select the appropriate creation pattern
3. Generate SVG elements using the building block library
4. Apply the chosen style preset's color palette and typography
5. Add dimension annotations and labels as needed

### Combined Path (most common for CS papers)

Typical example:
- Panel A: Created architecture diagram (from description)
- Panels B-D: Assembled result plots (from user's SVG/PNG)
- This naturally maps to "Schematic Top, Results Bottom" or "Hero + Supporting Column" layouts

### Assembly Rules

1. Include the full contents of `figure-base.css` with the chosen preset's variable overrides
2. Follow the DOM structure from `figure-template.md`
3. Use native SVG for all created content: text, arrows, boxes, connectors, legend swatches
4. Keep raster panels as image assets; do not rasterize vector content
5. Prefer simple, robust SVG primitives over fragile browser-only effects
6. Keep the figure visually restrained unless the user explicitly wants a designed graphical abstract

### Scientific Figure Style Defaults

- **Font:** Arial by default. Sans-serif only unless the user explicitly requests otherwise.
- **Font sizes:** Maximum 3 sizes per figure (label / body / annotation). Default: 8pt / 7pt / 6pt. See Step 2.4 for user customization.
- Panel labels must be unambiguous and consistently placed
- Legends must be compact, aligned, and visually subordinate to the main content
- Stroke widths and font sizes must be consistent across the full figure
- When assembling input SVG assets, use `scripts/extract_svg_text.py` to standardize fonts and sizes across panels
- Avoid flashy gradients, glows, excessive shadows, and decorative animation in paper figures

### Revision Guidelines (Mode B)

When revising an existing figure:
1. Preserve the overall structure; identify the alignment system before moving panels
2. For "cleaner" / "better balanced" requests, prefer: consistent gutters, aligned edges, unified labels, simpler legends, reduced clutter
3. Keep new annotations in a dedicated overlay layer
4. If changes would create crowding, propose: split panel, externalize legend, or reduce annotation density
5. Never silently make the figure denser if readability will suffer

### Review Artifact Requirements

The generated HTML must:
- render in a browser with no build step
- clearly show panel boundaries when useful
- optionally display review guides / alignment helpers
- support zooming for inspection
- include inline editing: double-click text to edit, click elements to select/drag/resize in edit mode
- add `data-editable` attribute to panels, diagram nodes, annotation text, and other interactive elements
- keep content readable at the intended figure size
- include a toolbar with zoom controls, guide toggles, edit mode toggle, and export button

---

## Phase 4: Export Safety Check

Before final delivery, read [EXPORT_RULES.md](EXPORT_RULES.md) and verify:

- `@page { margin: 0; size: WIDTHmm HEIGHTmm; }` is set matching the figure dimensions (suppresses browser timestamps/paths in PDF)
- vector elements remain vector where expected
- raster assets have sufficient effective DPI at final placed size
- fonts are consistent and safe for the target venue
- no fragile export constructs (no `foreignObject`, no complex CSS filters)
- line weights remain legible at intended print size

Provide PDF export instructions appropriate to the user's platform. If there are tradeoffs or uncertainties, say so explicitly.

---

## Phase 5: Delivery

1. **Clean up** — delete `.claude-design/figure-previews/` if it exists
2. **Open** — launch the final figure HTML in the browser
3. **Summarize** — tell the user:
   - file location, chosen style name, panel count
   - PDF export: `Cmd+P` → margins "None" → Save as PDF (no browser watermarks thanks to `@page` rule)
   - SVG export: click "Export SVG" button for a standalone SVG file (editable in Illustrator/Inkscape, text remains as `<text>`)
   - inline editing: click "Edit" button to toggle edit mode; double-click text to edit; click elements to select/drag/resize
   - how to request further revisions via Claude

---

## Mode-Specific Guidance

### Mode A: New Figure (Assembly + Creation)

Full flow: Phase 1 (questions + comprehension gate) → Phase 2 → Phase 3 → Phase 4 → Phase 5

### Mode B: Existing Figure Revision

Same flow as Mode A, but with an existing starting point. Read and understand the existing figure first, then: Phase 1 (comprehension gate — confirm understanding of existing figure + desired changes) → Phase 2 (propose changes visually) → Phase 3 (apply with revision guidelines) → Phase 4 → Phase 5

### Mode C: Standalone Diagram Creation

Full flow: Phase 1 (story + venue + **comprehension gate**) → Phase 2 (style + wireframe layout) → Phase 3 (creation path) → Phase 4 → Phase 5

**All three modes require passing the Research Comprehension Gate before entering Phase 2.** No exceptions.

The wireframe step (Phase 2.3) is important even for standalone diagrams: it validates block positions, flow direction, and grouping before the full diagram is created. Use brief placeholder labels (e.g., "Encoder", "Loss", "Data") instead of final content.

Use more design freedom than standard paper figures. Allowed embellishments:
- color-coded blocks and stages
- subtle background shading for grouping
- dimension annotations
- mild accent color coding

---

## Hard Constraints

- Do not fabricate scientific data, experimental results, or statistical values.
- Do not rasterize the whole figure unless the user explicitly asks for raster output.
- Do not use `foreignObject`, complex CSS filters, or browser-only effects that break PDF export.
- Do not let optional UI polish interfere with the main assembly/creation task.
- Do not confuse browser review convenience with publication deliverable quality.
- Do not claim arbitrary imported PDFs are fully editable.

## Success Criteria

A successful result is:

- **scientifically faithful** to provided materials and descriptions
- **structurally clean** with clear organization and consistent alignment
- **easy to review** in browser with zoom and guides
- **easy to revise** through the skill loop (user feedback → code update → regenerate)
- **publication-aware** in export decisions (vector PDF, DPI, fonts, venue conventions)
- **story-driven** — the figure clearly communicates its intended narrative

---

## Supporting Files

| File | Purpose | When to Read |
|------|---------|-------------|
| [STYLE_PRESETS.md](STYLE_PRESETS.md) | 4 aesthetic presets (ML Conference, Vision Conference, CNS Journal, Clean Minimal) | Phase 2 (style discovery) |
| [LAYOUT_PATTERNS.md](LAYOUT_PATTERNS.md) | 13 layout composition patterns for multi-panel figures | Phase 2 (layout proposals) |
| [CREATION_PATTERNS.md](CREATION_PATTERNS.md) | SVG creation guidance for CS diagrams (architectures, pipelines, flowcharts) | Phase 3 (creation path) |
| [ANNOTATION_PATTERNS.md](ANNOTATION_PATTERNS.md) | Scientific annotation overlays and labeling rules | Phase 3 (assembly) |
| [EXPORT_RULES.md](EXPORT_RULES.md) | Publication-safe export, vector PDF methods, venue requirements | Phase 4 (export) |
| [figure-template.md](figure-template.md) | HTML/SVG DOM structure template | Phase 3 (generation) |
| [figure-base.css](figure-base.css) | Baseline CSS with preset variable system — include in full | Phase 3 (generation) |
| [scripts/check_figure_assets.py](scripts/check_figure_assets.py) | Asset scanning and DPI estimation utility | When user has local assets |
| [scripts/extract_svg_text.py](scripts/extract_svg_text.py) | Extract/modify text elements in SVG (font standardization) | When assembling SVG assets |
