# Auto Figures

**Create and assemble publication-ready scientific figures for CS research using HTML/SVG.**

Replace Adobe Illustrator for the narrow but high-value tasks of panel assembly, layout alignment, and diagram creation in computer science papers.

## Philosophy

> "People don't know what they want until they see it."

This skill shows you visual options instead of asking abstract questions. It generates 2-3 HTML previews of your figure in different styles, and you pick by reacting to what you see.

**Core observation:** In the past, using code to create polished PDF/SVG figures was too costly compared to just using Illustrator. With Claude's coding ability, this balance has shifted. For the subset of tasks that CS researchers actually need Illustrator for — panel assembly, alignment, architecture diagrams, flowcharts — code generation is now faster and more consistent.

## What This Does

- **Assembles** multi-panel figures from your existing plots, images, and diagrams
- **Creates** CS-domain diagrams: neural network architectures, training pipelines, system diagrams, flowcharts, algorithm visualizations
- **Aligns** panels with consistent gutters, labels, and annotations
- **Exports** vector PDF suitable for publication
- **Adapts** to your target venue (NeurIPS, CVPR, Nature, IEEE, etc.)

## What This Does NOT Do

- Replace Illustrator for freeform artistic illustration
- Generate experimental data or plots (bring your matplotlib/seaborn outputs as assets)
- Create complex biomedical diagrams (cells, molecules) — those should be input assets
- Edit arbitrary PDFs at the object level

## The Dividing Line

If the visual encodes **measured data** (experimental results, statistical values) → provide it as an input asset (SVG/PNG from matplotlib, etc.)

If the visual encodes **structure or process** describable in text (how layers connect, how data flows) → the skill creates it in SVG.

## Installation

```bash
# Copy the skill files to Claude's skills directory
mkdir -p ~/.claude/skills/auto-figures/scripts
cp SKILL.md STYLE_PRESETS.md LAYOUT_PATTERNS.md CREATION_PATTERNS.md \
   ANNOTATION_PATTERNS.md EXPORT_RULES.md figure-template.md figure-base.css \
   README.md ~/.claude/skills/auto-figures/
cp scripts/check_figure_assets.py ~/.claude/skills/auto-figures/scripts/
```

## Usage

Invoke with `/auto-figures` in Claude Code, then describe what you need:

**Assembly + Creation (most common):**
> "Create Figure 1 for my NeurIPS paper: a vision transformer architecture on top with cross-attention to text, and three result plots below comparing to baselines."

**Standalone Diagram:**
> "Create a diagram of our training pipeline: data augmentation → backbone → two task heads with separate losses."

**Assembly Only:**
> "Assemble Figure 2 from these four result plots. Target: CVPR, double column."

**Revision:**
> "Revise this figure to make the panel labels consistent and add dimension annotations to the architecture."

**Graphical Abstract:**
> "Create a graphical abstract for our ICLR paper on self-supervised learning."

## Included Styles (8 Presets)

| Preset | Best For |
|--------|----------|
| Modern Conference | NeurIPS, ICML, ICLR |
| Vibrant Technical | CVPR, ECCV, ICCV |
| Clean Minimal | Any venue (safest choice) |
| Classic Journal | Nature, Science, Cell |
| Refined Scientific | High-end journals |
| Swiss Clean | IEEE, ACM |
| Dark Technical | Graphical abstracts, posters |
| Whiteboard Sketch | Tutorials, blogs |

## Architecture

Progressive disclosure: SKILL.md is loaded always; supporting files are loaded on-demand per phase.

| File | Purpose | Loaded When |
|------|---------|-------------|
| SKILL.md | Core workflow, phases, modes | Always |
| STYLE_PRESETS.md | 8 aesthetic presets | Phase 2 |
| LAYOUT_PATTERNS.md | 13 layout patterns | Phase 2 |
| CREATION_PATTERNS.md | CS diagram creation | Phase 3 |
| ANNOTATION_PATTERNS.md | Scientific overlays | Phase 3 |
| EXPORT_RULES.md | PDF export guidance | Phase 5 |
| figure-template.md | HTML/SVG structure | Phase 3 |
| figure-base.css | Baseline CSS | Phase 3 |

## License

MIT
