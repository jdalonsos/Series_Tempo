# Projet Final d'Advanced Time Series

Ce dépôt rassemble la réplication et l'extension de l'article de Andrew Ang (2023), *Trends and Cycles of Style Factors in the 20th and 21st Centuries*.

L'idée du projet est simple : reprendre le papier sur des bases reproductibles, reconstruire les facteurs à partir de la Kenneth French Data Library, puis prolonger l'analyse jusqu'en février 2026.

## Ce que contient le dépôt

- le travail de sélection et d'analyse des papiers en français ;
- le code Python de réplication ;
- les données traitées, tableaux et figures ;
- le mémoire final en LaTeX et en PDF ;
- la documentation pour relancer le projet sur une autre machine ;
- un dossier prêt à être importé dans Overleaf.

## Objet du projet

Le projet reconstruit cinq facteurs de style américains :

- `size`
- `value`
- `quality`
- `momentum`
- `low_volatility`

L'analyse empirique porte sur l'échantillon commun **juillet 1963 - février 2026** et comprend :

- des statistiques descriptives par sous-période ;
- des trajectoires de performance cumulée ;
- une décomposition tendance-cycle avec filtre HP ;
- une analyse spectrale de type Welch ;
- des modèles de Markov-switching à deux régimes ;
- une extension du papier original jusqu'en février 2026.

## Structure du dépôt

- `src/`
  code Python principal
- `data/raw/`
  fichiers source téléchargés depuis la Kenneth French Data Library
- `data/processed/`
  données traitées utilisées dans l'analyse
- `figures/`
  figures générées par le script
- `tables/`
  tableaux de résultats
- `reports/`
  brouillons, résumé empirique, source LaTeX et PDF final
- `overleaf/`
  version prête à être téléversée dans Overleaf
- `analyse_memoire_advanced_time_series_fr.md`
  analyse des papiers possibles et justification du choix final
- `memoire_merhy5_plan_detaille_fr.md`
  plan détaillé du mémoire
- `REPLICATE_ON_ANOTHER_COMPUTER.md`
  guide complet pour relancer le projet ailleurs

## Fichiers principaux

- Script de réplication : [src/replicate_merhy5.py](src/replicate_merhy5.py)
- Mémoire final en LaTeX : [reports/memoire_merhy5_final.tex](reports/memoire_merhy5_final.tex)
- Mémoire final en PDF : [reports/memoire_merhy5_final.pdf](reports/memoire_merhy5_final.pdf)
- Résumé de réplication : [reports/replication_summary.md](reports/replication_summary.md)
- Dossier Overleaf : [overleaf](overleaf)

## Dépendances Python

Le projet a été exécuté avec Python **3.12.13** et les bibliothèques suivantes :

- `numpy==2.4.4`
- `pandas==3.0.2`
- `requests==2.33.1`
- `matplotlib==3.10.9`
- `scipy==1.17.1`
- `statsmodels==0.14.6`

Le détail est dans [requirements.txt](requirements.txt).

## Démarrage rapide

1. Cloner le dépôt :

```bash
git clone https://github.com/jdalonsos/Series_Tempo.git
cd Series_Tempo
```

2. Créer un environnement Python.
3. Installer les dépendances :

```bash
pip install -r requirements.txt
```

4. Lancer la réplication :

```powershell
python .\src\replicate_merhy5.py
```

Sous Windows, on peut aussi utiliser le script helper :

```powershell
.\setup_replicate.ps1 -CompileLatex
```

5. Si besoin, compiler le mémoire LaTeX :

```powershell
cd .\reports
pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
```

## Reproductibilité

Les fichiers bruts proviennent de la Kenneth French Data Library. De petits écarts numériques par rapport au papier original restent possibles, en particulier parce que la construction de la base américaine a changé après la mise à jour de décembre 2024, avec le passage du format CRSP `FIZ` au format `CIZ` à partir de janvier 2025.

Ces écarts ne remettent pas en cause les conclusions qualitatives principales du projet.

## Remarque sur la version publique

Les PDF du dossier de consignes et du dossier de papiers candidats ne sont pas inclus dans la version publique GitHub. Le dépôt conserve tout ce qui est nécessaire pour reproduire le travail, sans republier des documents tiers qui peuvent être protégés.
