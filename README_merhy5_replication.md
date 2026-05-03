# Replication package for Ang (2023)

## Main files

- [src/replicate_merhy5.py](/D:/M2_MoSEF/TimeSeriesFinal/src/replicate_merhy5.py)
- [reports/memoire_merhy5_draft_fr.md](/D:/M2_MoSEF/TimeSeriesFinal/reports/memoire_merhy5_draft_fr.md)
- [reports/replication_summary.md](/D:/M2_MoSEF/TimeSeriesFinal/reports/replication_summary.md)
- [tables/period_stats.csv](/D:/M2_MoSEF/TimeSeriesFinal/tables/period_stats.csv)
- [tables/regime_summary.csv](/D:/M2_MoSEF/TimeSeriesFinal/tables/regime_summary.csv)
- [tables/spectral_peaks.csv](/D:/M2_MoSEF/TimeSeriesFinal/tables/spectral_peaks.csv)

## Generated figures

- [figures/factor_cumulative_returns.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/factor_cumulative_returns.png)
- [figures/hp_trend_panels.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/hp_trend_panels.png)
- [figures/spectral_density_grid.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/spectral_density_grid.png)
- [figures/value_regime_probabilities.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/value_regime_probabilities.png)
- [figures/value_hp_lambda_robustness.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/value_hp_lambda_robustness.png)

## How to rerun

Use:

```powershell
$env:PYTHONIOENCODING='utf-8'
& 'C:\Users\Juan David Alonso\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe' '.\src\replicate_merhy5.py'
```

## What the script does

1. downloads the official Kenneth French zip files;
2. parses the monthly tables;
3. reconstructs the five style factors from portfolio deciles;
4. computes summary statistics by sub-period;
5. extracts HP trends;
6. computes spectral peaks using a Welch estimator;
7. estimates 2-state Markov-switching models;
8. saves tables, figures, and a short markdown summary.

## Important note

The replication uses the common sample **July 1963 to February 2026**, because the quality and low-volatility datasets begin in July 1963. This matches the logic of the original paper more closely than using the longer history available for size and value alone.
