# Guide complet pour relancer le projet sur un autre ordinateur

Ce document explique comment reproduire le projet depuis zéro sur une autre machine.

## 1. Prérequis

Il faut :

- un ordinateur avec accès à internet ;
- Python **3.12** de préférence ;
- `git` ;
- une distribution LaTeX si vous voulez recompiler le PDF du mémoire.

Pour LaTeX :

- sous Windows : TinyTeX, TeX Live ou MiKTeX conviennent très bien ;
- sous macOS ou Linux : TeX Live est en général le plus simple.

## 2. Cloner le dépôt

```bash
git clone https://github.com/jdalonsos/Series_Tempo.git
cd Series_Tempo
```

## 3. Créer un environnement virtuel

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Installer les dépendances Python

```bash
pip install -r requirements.txt
```

## 5. Lancer la réplication complète

### Windows PowerShell

```powershell
python .\src\replicate_merhy5.py
```

Ou, plus simplement :

```powershell
.\setup_replicate.ps1 -CompileLatex
```

### macOS / Linux

```bash
python src/replicate_merhy5.py
```

## 6. Ce que fait le script

Le script :

1. télécharge les fichiers officiels Kenneth French ;
2. extrait les tables mensuelles utiles ;
3. reconstruit les cinq facteurs de style à partir des déciles ;
4. forme l'échantillon commun de juillet 1963 à février 2026 ;
5. calcule les statistiques par sous-période ;
6. estime les tendances avec le filtre HP ;
7. réalise l'analyse spectrale de type Welch ;
8. estime les modèles de Markov-switching à deux régimes ;
9. enregistre les données traitées, tableaux, figures et métadonnées.

## 7. Fichiers générés

Après exécution, vous devez retrouver notamment :

- `data/raw/*.zip`
- `data/processed/monthly_style_factor_returns.csv`
- `data/processed/regime_probabilities.csv`
- `tables/period_stats.csv`
- `tables/regime_summary.csv`
- `tables/sample_summary.csv`
- `tables/spectral_peaks.csv`
- `figures/factor_cumulative_returns.png`
- `figures/hp_trend_panels.png`
- `figures/spectral_density_grid.png`
- `figures/value_hp_lambda_robustness.png`
- `figures/value_regime_probabilities.png`
- `reports/replication_summary.md`
- `reports/run_metadata.json`

## 8. Recompiler le mémoire LaTeX

Depuis le dossier `reports`, lancer :

```bash
pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
pdflatex -interaction=nonstopmode -halt-on-error memoire_merhy5_final.tex
```

Le PDF final attendu est :

- `reports/memoire_merhy5_final.pdf`

## 9. En cas de problème

### Dépendances Python

Mettre `pip` à jour puis réinstaller :

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Problème LaTeX

Vérifiez que votre distribution contient au minimum :

- `babel`
- `lmodern`
- `geometry`
- `graphicx`
- `booktabs`
- `float`
- `hyperref`
- `amsmath`
- `array`
- `longtable`

### Problème de téléchargement des données

Si le site de Kenneth French est momentanément indisponible, il suffit de relancer le script plus tard. Les téléchargements se font directement depuis la source officielle.

## 10. Vérifications utiles

Après relance, vous pouvez vérifier que :

- l'échantillon va bien jusqu'à **février 2026** ;
- le PDF final se compile ;
- les figures sont présentes ;
- les tableaux sont bien générés ;
- le message principal est conservé :
  - `value` et `momentum` sont plus forts avant 2001 ;
  - `quality` résiste mieux après 2001 ;
  - la fenêtre 2022-2026 nuance un peu le diagnostic sans le renverser.

## 11. Remarque sur l'égalité exacte avec le papier

De petits écarts peuvent apparaître par rapport aux chiffres de l'article original, parce que :

- la Kenneth French Data Library évolue dans le temps ;
- les conventions CRSP ont changé après la mise à jour de décembre 2024 ;
- les modèles spectraux et de régimes restent un peu sensibles aux versions logicielles et aux détails d'optimisation.

L'important est que les conclusions qualitatives principales restent stables.
