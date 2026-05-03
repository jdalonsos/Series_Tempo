# Advanced Time Series Final Project

Replication and extension of Andrew Ang (2023), *Trends and Cycles of Style Factors in the 20th and 21st Centuries*.

This repository contains the full project workflow:

- paper selection and project analysis in French,
- Python code to replicate the empirical results,
- processed outputs, tables, and figures,
- a final LaTeX report and compiled PDF,
- documentation to rerun everything on another computer.

## Project focus

The project reconstructs five U.S. style factors from the Kenneth French Data Library:

- `size`
- `value`
- `quality`
- `momentum`
- `low_volatility`

The empirical analysis covers the common sample from **July 1963 to February 2026** and includes:

- descriptive statistics by sub-period,
- cumulative return paths,
- HP trend-cycle decomposition,
- spectral analysis using Welch estimators,
- two-state Markov-switching models,
- an extension of the original paper through February 2026.

## Repository structure

- `src/`
  Python replication code
- `data/raw/`
  downloaded Kenneth French zip files
- `data/processed/`
  processed factor data and regime probabilities
- `figures/`
  generated charts
- `tables/`
  generated summary tables
- `reports/`
  markdown drafts, final LaTeX report, and compiled PDF
- `analyse_memoire_advanced_time_series_fr.md`
  full paper screening and project recommendation in French
- `memoire_merhy5_plan_detaille_fr.md`
  detailed plan of the selected project
- `REPLICATE_ON_ANOTHER_COMPUTER.md`
  full setup and rerun guide
- `setup_replicate.ps1`
  one-command Windows replication helper
- `publish_to_github.ps1`
  helper script to push the prepared repository to GitHub once a remote repo exists

## Main files

- Replication script: [src/replicate_merhy5.py](src/replicate_merhy5.py)
- Final report source: [reports/memoire_merhy5_final.tex](reports/memoire_merhy5_final.tex)
- Final report PDF: [reports/memoire_merhy5_final.pdf](reports/memoire_merhy5_final.pdf)
- Replication summary: [reports/replication_summary.md](reports/replication_summary.md)

## Python requirements

The project was run with Python **3.12.13** and these main libraries:

- `numpy==2.4.4`
- `pandas==3.0.2`
- `requests==2.33.1`
- `matplotlib==3.10.9`
- `scipy==1.17.1`
- `statsmodels==0.14.6`

See [requirements.txt](requirements.txt).

## Quick start

1. Create a Python environment.
2. Install dependencies from `requirements.txt`.
3. Run the replication script:

```powershell
python .\src\replicate_merhy5.py
```

Or use the helper script on Windows:

```powershell
.\setup_replicate.ps1 -CompileLatex
```

4. Compile the LaTeX report if needed:

```powershell
cd .\reports
pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
```

## Reproducibility note

The raw factor files come from the official Kenneth French Data Library. Small numerical differences with the original paper may appear because the U.S. database construction changed after the December 2024 release, with CRSP moving from the FIZ format to the CIZ format starting in January 2025.

## Public repository note

Third-party PDFs from the course folder and the candidate paper folder are intentionally not included in the public GitHub version of the repository. The repository keeps the reproducible research output while avoiding redistribution of copyrighted source documents.
