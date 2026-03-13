# Auto Figures: Pub-ready Figs with Nature Language

Auto Figures is a Claude skill for creating and assembling scientific figures in HTML/SVG, then exporting them to publication-ready vector PDF.

**Describe** the idea. **Attach** the assets. **Get** a publication-ready figure.

> Draw a CVPR vivid style figure 1 to introduce the overview of skill Auto-Figures.

![Example](./Example.png)

## Installation

```bash
git clone https://github.com/SocraLee/auto-figures.git ~/.claude/skills/auto-figures
```

> ***Bye illustrator!***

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

If the visual encodes **structure or process** describable in text (how layers connect, how data flows) → the skill creates it in SVG.

If the visual encodes **measured data** (experimental results, statistical values) → provide it as an input asset (SVG/PNG from matplotlib, etc.)

## Usage

Invoke with `/auto-figures` in Claude Code, then describe what you need:

**Assembly + Creation (most common):**
> "Create Figure 1: a conditional diffusion transformer architecture designed with dilated attention."

**Standalone Diagram:**
> "Create a diagram of our training pipeline: large-scale pretraining then finetuning on five downtream tasks."

**Assembly Only:**

> "Assemble Figure 2 from these four result plots. Target: CVPR, double column."

**Revision:**
> "Given my story: ..., revise this figure for better story telling."

**Graphical Abstract:**
> "Create a graphical abstract for our ICLR paper on self-supervised learning."

## Included Styles (8 Presets)

| Preset | Best For |
|--------|----------|
| Modern Conference | NeurIPS, ICML, ICLR |
| Vibrant Technical | CVPR, ECCV, ICCV |
| Classic Journal | Nature, Science, Cell, and their series |
| Clean Minimal | Any venue (safest choice) |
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

## Credits

Created with Claude Code 

Inspired by [Frontend Slides](https://github.com/zarazhangrui/frontend-slides), which inspires me that when coding is cheap, paradigm shift happens everywhere.

> Coding is the medium for storytelling. 

## License

MIT
