# Layout Patterns for Frontend Figures

Use these patterns to propose figure structures before generating the full artifact.

## Selection Rule

Choose the simplest pattern that preserves:

- reading order
- comparison logic
- annotation space
- publication readability at target width

When proposing layouts, generate lightweight HTML previews showing panel arrangement as labeled rectangles. Do not only describe layouts in text.

Avoid overly complex asymmetry unless it clearly improves comprehension.

---

## Pattern 1: Balanced 2x2

Best for:

- four equally important panels
- paired comparisons (method A vs B, dataset 1 vs 2)
- ablation studies with four conditions

Characteristics:

- highly stable layout
- easy to label A-D
- simple shared legend placement (bottom or right)
- works at single or double column width

---

## Pattern 2: 2x3 Dense Result Grid

Best for:

- six related result panels
- supplementary figures
- multiple small plots with consistent axes
- multi-dataset or multi-metric comparisons

Use only when:

- typography can remain legible at the target width
- panel gutters are not squeezed too tightly
- all panels share similar visual weight

---

## Pattern 3: Hero + Supporting Column

Best for:

- one dominant panel (architecture diagram, key result) plus 2-3 secondary panels
- a main visualization with quantification beside it
- one primary schematic plus supporting readouts

Strength:

- strong visual hierarchy — communicates what matters first

Risk:

- secondary column can become cramped at single-column width

Typical split: 55-65% hero, 35-45% supporting column.

---

## Pattern 4: Schematic Top, Results Bottom

Best for:

- method overview paired with experimental results
- architecture diagram on top, performance plots below
- graphical abstracts that still need evidence panels

Typical structure:

- full-width schematic or architecture diagram on top (40-50% height)
- 2-4 smaller result panels below (50-60% height)

This is the **most common CS paper figure pattern**: "here's how it works, here's how it performs."

---

## Pattern 5: Workflow Left-to-Right Strip

Best for:

- training/inference pipelines
- data processing workflows
- sequential experimental procedures
- model architecture summaries showing data flow

Use when the story is inherently sequential.

Keep text short and visual blocks consistent. Works best at full (double-column) width.

Risk:

- can become cramped at single-column width
- may need to wrap or switch to top-to-bottom at narrow widths

---

## Pattern 6: Feature Visualization Grid

Best for:

- attention map comparisons across methods or layers
- feature visualization at different network depths
- qualitative comparison of generated outputs
- image restoration / generation results

Typical grouping:

- rows: different input samples or conditions
- columns: different methods, layers, or stages
- first column: input; last column: ground truth or reference

Rules:

- all cells same size
- thin borders between cells
- row/column headers as small labels
- keep grid tight — minimal gutter

---

## Pattern 7: Inset-Focused Layout

Best for:

- attention map zooms
- feature visualization detail
- local detail supporting a larger overview

Rules:

- the parent panel must remain dominant
- inset connectors must be clean and minimal
- avoid more than two inset levels
- clearly mark the ROI region in the parent panel

---

## Pattern 8: Benchmark Table + Plots

Best for:

- computational method comparisons
- ablation studies
- performance summaries with both tabular and visual data

Typical structure:

- table on one side (or top), bar/line plots on the other (or bottom)
- highlight "Ours" row/column with accent color
- align metrics between table and plot if showing the same data

Keep the table compact. Consider whether the table should live inside the figure or remain in the paper body.

---

## Pattern 9: Supplementary Dense Layout

Best for:

- supplemental figures where density is tolerated
- extended ablation grids
- additional qualitative results

Even here, maintain:

- consistent gutters
- consistent label positions
- controlled legend footprint
- legible font sizes

---

## Pattern 10: Graphical Abstract Modular Blocks

Best for:

- graphical abstracts
- visual summary figures
- paper overview / teaser figures

Modules may include:

- inputs / problem
- method block / core contribution
- mechanism / key insight
- outputs / applications / results

This is the one pattern where more design expression is acceptable. Use the Story First principle to determine module order and emphasis.

---

## Pattern 11: Architecture + Ablation Split

Best for:

- NeurIPS / ICML / ICLR method papers
- showing model architecture alongside ablation results
- any figure that needs both "how" and "what if we change X"

Typical structure:

- Left 55-65%: model architecture diagram (created)
- Right 35-45%: ablation bar charts or table (assembled from user's plots)
- shared horizontal alignment between architecture components and corresponding ablation rows

Strength:

- directly connects architectural choices to empirical outcomes
- very common and well-understood in ML papers

---

## Pattern 12: Comparison Grid

Best for:

- CVPR / ECCV image generation / restoration papers
- qualitative visual comparisons across methods
- any figure showing "input → method A → method B → ours → GT"

Typical structure:

- N rows (different input samples) x M columns (different methods)
- first column: input image
- last column: ground truth
- "Ours" column highlighted with subtle accent border or label
- zoom inset panels for detail comparison

Rules:

- all cells same size
- method name labels at column headers
- consistent zoom regions across rows
- tight spacing to enable direct visual comparison

---

## Pattern 13: Teaser / Overview Figure

Best for:

- Figure 1 of any paper — the "hook" figure
- showing the key insight or result at a glance
- combining a simplified architecture with a compelling output

Typical structure:

- full-width layout
- left: simplified version of the method (small architecture or pipeline sketch)
- center: arrow or "produces" indicator
- right: compelling output or key result
- optional: comparison with baseline below or beside

Design freedom:

- more visual flair allowed than standard result figures
- can use accent colors and subtle backgrounds
- emphasis on clarity of the main message

---

## Layout Proposal Format

When proposing options, generate a lightweight HTML preview for each and also describe in this compact form:

### Option Name
- **structure:** panel arrangement description
- **reading order:** how the eye moves through the figure
- **strengths:** why this layout works for this content
- **risks:** potential problems at target width
- **best for:** what kind of figure story this serves

---

## Must-Have Layout Checks

Before committing to a layout, verify:

- panel hierarchy is obvious
- comparison relationships are spatially clear
- legends and annotations have reserved space
- no panel becomes too small for the intended final width
- annotations will not collide with data-heavy regions
- the layout reads naturally (left-to-right, top-to-bottom)
- created diagrams and assembled plots integrate cohesively
