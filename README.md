# Pharmaceutical R&D Data Analysis Toolkit

Reproducible Python workflows for pharmaceutical formulation analysis, statistical validation, and publication-ready visualization (300 DPI PNG / vector PDF).

## Repository Structure
- `scripts/plot_style.py` — Unified journal-style Matplotlib configuration (Nature/ACS aesthetic, 300 DPI, vector PDF).
- `scripts/dissolution_plot.py` — *In vitro* dissolution profile plotting (Mean ± SD) with automated FDA similarity factor ($f_2$) calculation.
- `scripts/group_stats_plot.py` — Group comparison bar plots with individual data overlays, One-way ANOVA, and Tukey HSD post-hoc significance markers.
- `data/` — Public sample datasets (`data/private/` is git-ignored for confidential lab data).
- `figures/` — Generated publication-ready figures.

## Sample Outputs

### 1. In Vitro Dissolution Profile & $f_2$ Similarity Factor
![Dissolution Profile](figures/dissolution_profile.png)

### 2. Group Comparison (One-way ANOVA & Tukey HSD)
![Group Comparison](figures/group_comparison.png)

## Quick Start
```bash
conda env create -f environment.yml
conda activate pharm
python scripts/dissolution_plot.py
python scripts/group_stats_plot.py
```
