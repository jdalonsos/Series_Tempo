# Package de réplication pour Ang (2023)

Ce fichier résume rapidement les éléments utiles pour relancer la réplication du projet centré sur l'article de Andrew Ang (2023).

## Fichiers principaux

- [src/replicate_merhy5.py](src/replicate_merhy5.py)
- [reports/memoire_merhy5_draft_fr.md](reports/memoire_merhy5_draft_fr.md)
- [reports/replication_summary.md](reports/replication_summary.md)
- [tables/period_stats.csv](tables/period_stats.csv)
- [tables/regime_summary.csv](tables/regime_summary.csv)
- [tables/spectral_peaks.csv](tables/spectral_peaks.csv)

## Figures générées

- [figures/factor_cumulative_returns.png](figures/factor_cumulative_returns.png)
- [figures/hp_trend_panels.png](figures/hp_trend_panels.png)
- [figures/spectral_density_grid.png](figures/spectral_density_grid.png)
- [figures/value_regime_probabilities.png](figures/value_regime_probabilities.png)
- [figures/value_hp_lambda_robustness.png](figures/value_hp_lambda_robustness.png)

## Comment relancer le script

Commande simple :

```powershell
python .\src\replicate_merhy5.py
```

## Ce que fait le script

1. il télécharge les fichiers officiels Kenneth French ;
2. il lit les tables mensuelles ;
3. il reconstruit les cinq facteurs de style à partir des déciles ;
4. il calcule les statistiques par sous-période ;
5. il extrait les tendances HP ;
6. il identifie les principaux pics spectraux avec un estimateur de Welch ;
7. il estime des modèles de Markov-switching à deux régimes ;
8. il enregistre les tableaux, figures et un résumé des résultats.

## Point important

La réplication utilise l'échantillon commun **juillet 1963 - février 2026**, car les séries `quality` et `low_volatility` commencent en juillet 1963. Ce choix est plus fidèle à la logique du papier que l'utilisation de l'historique plus long disponible pour `size` et `value` seuls.
