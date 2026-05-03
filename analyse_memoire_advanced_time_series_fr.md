# Analyse des consignes et recommandation de papier

## 1. Ce que demandent exactement les consignes

Le document `Consignes_memoire_Advanced_Time_Series (1).pdf` impose un mémoire de recherche, pas une présentation, avec une logique très claire :

- il faut **choisir un article parmi la liste fournie** ;
- il faut **comprendre** sa question économique et économétrique, et pas seulement le résumer ;
- il faut **reproduire les résultats principaux** autant que possible ;
- si la reproduction complète est impossible, il faut **l'expliquer honnêtement** et faire la reproduction la plus proche possible ;
- il faut **proposer une extension** pertinente ;
- il faut **discuter économiquement les résultats, leur robustesse et les limites** ;
- le mémoire doit rester **court, clair, autonome et rigoureux** ;
- la soutenance orale sera en réalité une **séance de questions-réponses**, donc il faut choisir un papier que vous pourrez défendre en détail.

En pratique, cela veut dire qu'un bon papier pour ce projet doit satisfaire quatre conditions :

1. la question doit être intéressante ;
2. les données doivent être accessibles ;
3. la méthodologie doit être réplicable à votre niveau et dans les délais ;
4. l'article doit laisser de la place pour une **extension crédible** et des **tests de robustesse**.

## 2. Grille de sélection retenue

Pour comparer les papiers, j'ai utilisé la grille suivante :

- **Intérêt académique** : le sujet est-il fort pour un mémoire final ?
- **Accessibilité des données** : données publiques, semi-publiques ou propriétaires ?
- **Difficulté de réplication** : faible, moyenne, élevée, très élevée.
- **Potentiel d'extension** : y a-t-il une amélioration naturelle et défendable ?
- **Risque global** : risque de ne pas réussir une reproduction sérieuse avant la date limite.

## 3. Analyse de tous les papiers du dossier

### 3.1. Dossier `chetouane`

| Fichier | Sujet | Données | Difficulté | Verdict |
|---|---|---|---|---|
| `chetouane_1.pdf` | **A single-stage approach for cointegration-based pairs trading**. Pairs trading par cointégration avec statistique unique de décision. | Large base de prix actions multi-pays. Données théoriquement accessibles, mais la réplication exacte du backtest multi-marchés peut être lourde. | Moyenne à élevée | Bon papier, moderne et intéressant, mais pas le plus simple pour une réplication propre si vous n'avez pas une bonne base de prix déjà nettoyée. |
| `chetouane_2.pdf` | **Cointegration-based pairs trading: identifying and exploiting similar exchange-traded funds** (2025). Pairs trading sur ETFs, période 2000-2024. | Très bon point : les ETFs sont beaucoup plus faciles à récupérer que des actions individuelles. La version locale du papier détaille 30 paires d'ETFs. | Moyenne | Très bon candidat si vous voulez un mémoire orienté trading. Moderne, reproductible, extension facile. Un des meilleurs choix du dossier. |
| `chetouane_3.pdf` | **Revisiting the theory of optimum currency areas: Is the CFA franc zone sustainable?**. Panel cointegration et soutenabilité de la zone CFA. | Données macro/panel probablement accessibles via institutions internationales, mais assemblage chronophage. | Élevée | Sujet sérieux, mais plus lourd en construction de base et moins simple à étendre vite et bien. |
| `chetouane_4.pdf` | **Dynamic relationship between investment-grade bonds and credit default swaps**. Price discovery CDS vs spreads obligataires. | Problème majeur : le papier dit explicitement que les données CDS ont été obtenues via **CreditTrade** et **J.P. Morgan Securities**. | Très élevée | À écarter pour un mémoire final sans accès professionnel aux données. Très risqué. |
| `chetouane_5.pdf` | **Using Macroeconomic Forecasts to Improve Mean Reverting Trading Strategies**. Trading sur paires de devises avec variables macro et machine learning. | Les séries de devises sont récupérées dans le papier via Yahoo Finance. Faisable, mais le papier ressemble davantage à un working paper appliqué qu'à un article de référence très solide. | Moyenne | Faisable techniquement, mais moins convaincant académiquement qu'un meilleur candidat du dossier. |

### 3.2. Dossier `ielpo`

| Fichier | Sujet | Données | Difficulté | Verdict |
|---|---|---|---|---|
| `ielpo_1.pdf` | **Nonparametric Long-Term Prediction of Stock Returns With Generated Bond Yields**. Prévision non paramétrique des rendements actions avec rendements obligataires générés. | Le papier utilise des données annuelles du marché danois. Cela peut devenir pénible à reconstituer exactement. | Élevée | Intellectuellement intéressant, mais moins direct à répliquer qu'il n'y paraît. |
| `ielpo_2.pdf` | **HAR Modeling for Realized Volatility Forecasting**. Modèle HAR pour volatilité réalisée. | Très bon sujet de séries temporelles. Mais point important : la bibliothèque officielle Oxford-Man de volatilité réalisée n'est plus maintenue publiquement. | Moyenne à élevée | Excellent papier sur le plan méthodologique, mais l'accès aux séries originales est moins propre aujourd'hui qu'avant. |
| `ielpo_3.pdf` | **Asset Allocation under Multivariate Regime Switching**. Allocation d'actifs sous changements de régimes multivariés. | Données de marché récupérables, mais estimation et optimisation lourdes. | Très élevée | Très ambitieux, trop ambitieux pour viser une reproduction robuste dans un mémoire court. |
| `ielpo_4.pdf` | **Short Rate Nonlinearities and Regime Switches**. Non-linéarités de taux courts et changements de régime. | Taux courts et spreads de terme pour US, UK, Allemagne ; données macro-financières en principe publiques. | Élevée | Très bon papier d'économétrie, mais estimation assez lourde et défense orale plus difficile. |
| `ielpo_5.pdf` | **Regime Switches in Interest Rates** (working paper Ang-Bekaert). Ancêtre plus long de la logique de `ielpo_4`. | Même famille de données que `ielpo_4`. Le PDF local est scanné mais le titre a pu être identifié. | Élevée | Même remarque : intéressant, mais plus risqué qu'un papier à données immédiatement exploitables. |
| `ielpo_6.pdf` | **A Markov Model of Heteroscedasticity, Risk, and Learning in the Stock Market**. Hétéroscédasticité markovienne et risque boursier. | Données boursières plus faciles à obtenir que pour d'autres papiers. | Moyenne à élevée | Bon papier si vous voulez un modèle de Markov-switching classique, mais plus technique qu'ARCH/GARCH standard. |
| `ielpo_7.pdf` | **On the Relation between the Expected Value and the Volatility of the Nominal Excess Return on Stocks**. GARCH-M enrichi avec asymétries. | Données de rendements actions et taux sans difficulté conceptuelle majeure. | Moyenne | Bon candidat économétrique, classique, défendable, avec extensions naturelles. |
| `ielpo_8.pdf` | **Estimating Time Varying Risk Premia in the Term Structure: The ARCH-M Model**. Extension ARCH-M à la prime de terme. | Taux d'intérêt et rendements obligataires ; données publiques possibles via FRED et bases de taux. | Moyenne à élevée | Solide académiquement, mais moins simple qu'il n'y paraît si vous voulez répliquer fidèlement les trois jeux de données originaux. |
| `ielpo_9.pdf` | **Autoregressive Conditional Heteroscedasticity with Estimates of the Variance of United Kingdom Inflation** (Engle, 1982). | Très bon point : inflation UK disponible via bases publiques. | Faible à moyenne | Excellent choix de secours : très robuste, très réplicable, très bon pour un mémoire sérieux, même si moins “sexy” que certains sujets de finance. |

### 3.3. Dossier `merhy`

| Fichier | Sujet | Données | Difficulté | Verdict |
|---|---|---|---|---|
| `merhy_1.PDF` | **Revisiting Fama-French factors' predictability with Bayesian modelling and copula-based portfolio optimization**. | Les facteurs Fama-French sont publics, mais le papier combine prévisions bayésiennes, combinaisons dynamiques et copules. | Très élevée | Sujet très intéressant mais trop large et trop coûteux méthodologiquement pour garantir une reproduction robuste. |
| `merhy_2.pdf` | **Copula-based Black-Litterman portfolio optimization**. | Le papier travaille sur Eurostoxx 50 et S&P 100. Les prix sont récupérables, mais la partie copule + BL + vues VAR/VECM + contraintes de queue est lourde. | Très élevée | Trop ambitieux si votre priorité absolue est la robustesse du rendu final. |
| `merhy_3.pdf` | **Tactical asset allocation using the Kalman filter**. | Les classes d'actifs reposent sur MSCI ACWI, FTSE WGBI, S&P Global REITS, S&P GSCI et T-Bills. Le problème est l'accès exact à certains indices. | Moyenne à élevée | Sujet très intéressant, mais la réplication exacte dépend de données d'indices parfois payantes. |
| `merhy_4.pdf` | **Dynamic factor copula models with estimated cluster assignments**. | Données sur 110 actions US. Les rendements sont récupérables, mais la structure du modèle est très sophistiquée. | Très élevée | Excellent papier de recherche, mauvais choix pour un mémoire final à faible risque. |
| `merhy_5.pdf` | **Trends and Cycles of Style Factors in the 20th and 21st Centuries**. Facteurs size, value, quality, momentum, low volatility ; HP filter, analyse spectrale, régimes. | Point fort majeur : les données viennent des portefeuilles de **Kenneth French**, toujours disponibles en ligne, avec mises à jour jusqu'en **2026** selon les pages officielles. | Faible à moyenne | **Meilleur candidat global** du dossier : intéressant, très réplicable, facilement extensible et défendable. |
| `merhy_6.pdf` | **Pairs trading with general state space models**. | Données de prix d'actifs assez récupérables ; méthodologie state-space non gaussienne + règle optimale Monte Carlo. | Élevée | Excellent papier si vous voulez quelque chose de plus technique que `chetouane_2`, mais le risque d'implémentation est plus grand. |
| `merhy_7.pdf` | **Attribution of hedge fund returns using a Kalman filter**. | Le papier dit explicitement utiliser 100 hedge funds tirés de la base **Hedge Fund Research (HFR)**. Base propriétaire. | Très élevée | À écarter sauf si vous avez déjà accès à HFR. Trop risqué. |

## 4. Résumé synthétique des meilleurs et des pires choix

### Les meilleurs candidats

1. `merhy_5.pdf`  
   Le meilleur équilibre entre intérêt, données publiques, faisabilité, extension et robustesse.

2. `chetouane_2.pdf`  
   Très bon choix si vous voulez absolument un sujet de trading appliqué sur actifs réels et récents.

3. `ielpo_9.pdf`  
   Choix le plus sûr méthodologiquement. Très solide, très défendable, très réplicable.

4. `ielpo_7.pdf`  
   Bon compromis entre économétrie financière classique et faisabilité.

5. `merhy_6.pdf`  
   Intéressant et moderne, mais techniquement plus risqué.

### Les papiers à éviter pour un projet final à faible risque

- `chetouane_4.pdf` : données CDS propriétaires.
- `merhy_7.pdf` : données HFR propriétaires.
- `merhy_4.pdf` : modèle trop complexe pour un mémoire court.
- `merhy_2.pdf` : copules + Black-Litterman + optimisation de queue, trop ambitieux.
- `ielpo_3.pdf` : régime-switching multivarié et allocation dynamique trop lourds.

## 5. Recommandation finale

### Papier recommandé

Je recommande de choisir **`merhy_5.pdf` — "Trends and Cycles of Style Factors in the 20th and 21st Centuries"**.

### Pourquoi ce choix est le plus robuste

- le sujet est intéressant économiquement : évolution des primes factorielles, changement de comportement de la value, momentum, quality, low-volatility ;
- les méthodes sont avancées mais pas déraisonnables : filtre HP, analyse spectrale, modèles de régimes ;
- les données sont **publiques, standardisées, reconnues académiquement** ;
- l'extension est naturelle : il suffit d'actualiser, comparer, tester d'autres filtres, d'autres ruptures, d'autres spécifications de régimes ;
- la soutenance sera plus facile car vous pourrez expliquer proprement chaque bloc ;
- vous réduisez énormément le risque d'être bloqué par les données.

## 6. Vérification des données publiques pour le papier recommandé

Vérification faite au **2 mai 2026**.

### Sources utiles

- **Kenneth French Data Library** :  
  https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html

- **Momentum factor** : la page officielle indique des **monthly returns jusqu'à février 2026**.  
  https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html

- **Residual variance portfolios** : la page officielle indique des **monthly returns jusqu'à janvier 2026**.  
  https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_RESVAR.html

- **Size portfolios** : la page officielle indique des **monthly returns jusqu'à février 2026**.  
  https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_sz.html

- **Operating profitability / quality-related portfolios** : disponibles via la Data Library de Kenneth French.  
  https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html

### Conclusion sur les données

Le papier `merhy_5.pdf` est actuellement **le plus favorable du dossier en termes d'accès aux données**. C'est un avantage décisif.

## 7. Stratégie de mémoire recommandée pour `merhy_5.pdf`

### 7.1. Question de recherche

Le papier cherche à montrer que les facteurs de style ne sont pas stables dans le temps et qu'il faut distinguer :

- une composante de **tendance de long terme** ;
- des **cycles de moyen terme** ;
- des **régimes** de performance/volatilité.

### 7.2. Reproduction minimale crédible

La reproduction minimale devrait inclure :

- reconstitution des cinq séries factorielles mensuelles : size, value, quality, momentum, low volatility ;
- séparation pré-2001 / post-2001 ;
- reproduction des tendances avec filtre HP ;
- reproduction de l'analyse fréquentielle pour identifier les périodicités dominantes ;
- reproduction d'au moins une version des modèles de régimes ;
- vérification des conclusions principales :
  - dégradation de la value au XXIe siècle ;
  - affaiblissement du momentum ;
  - amélioration relative de la quality ;
  - changement de structure des cycles et/ou des régimes.

### 7.3. Extension recommandée

Je recommande l'extension suivante, qui est à la fois simple, forte et défendable :

**Extension principale** : actualiser l'échantillon jusqu'aux données les plus récentes disponibles en 2026, puis tester si les conclusions de l'article tiennent encore après :

- 2023-2024,
- le début de 2025,
- les données disponibles début 2026.

Cette extension est pertinente parce que le papier s'arrête en août 2022, juste après un épisode exceptionnel de remontée des taux et de rotation factorielle.

### 7.4. Deuxième extension possible

Comparer le filtre HP utilisé dans le papier à une alternative plus robuste économétriquement :

- **Hamilton filter** ;
- ou **Baxter-King / Christiano-Fitzgerald band-pass filter** ;
- ou rupture structurelle de type **Bai-Perron** autour de 2000-2001, 2008, 2020.

Cela permettrait d'aller au-delà d'une simple mise à jour de données.

## 8. Plan de robustesse recommandé

Pour que le mémoire soit vraiment solide, je recommande les tests suivants :

### 8.1. Robustesse sur les données

- utiliser les séries factorielles directes quand elles existent ;
- reconstruire en parallèle certains facteurs à partir des déciles lorsque c'est possible ;
- vérifier que les conclusions ne changent pas si on retire les extrêmes 2020-2022 ;
- comparer résultats avec et sans facteur market en contrôle.

### 8.2. Robustesse sur le filtre de tendance

- HP filter avec plusieurs valeurs de lambda ;
- Hamilton filter ;
- comparaison visuelle et statistique des dates de retournement.

### 8.3. Robustesse sur l'analyse spectrale

- changer la longueur des fenêtres du Welch estimator ;
- comparer les fréquences dominantes sur pré-2001 et post-2001 ;
- vérifier si les cycles changent réellement ou si le résultat dépend du paramétrage spectral.

### 8.4. Robustesse sur les régimes

- comparer modèle à 2 régimes et modèle à 3 régimes ;
- comparer régime sur rendement seul vs rendement + volatilité ;
- vérifier la stabilité des probabilités filtrées ;
- regarder si les régimes identifiés sont cohérents avec 2000-2002, 2008-2009, 2020, 2022.

### 8.5. Robustesse économique

- interpréter les résultats en lien avec :
  - changements de régime de taux,
  - crises financières,
  - période post-Covid,
  - rotation value/growth,
  - compression puis remontée de primes de risque.

## 9. Proposition de structure du mémoire

Voici une structure réaliste et conforme aux consignes :

1. **Introduction**  
   Présentation du sujet, intérêt académique, choix du papier et question du mémoire.

2. **Présentation du papier original**  
   Contribution, intuition économique, littérature sur les facteurs de style, méthodes utilisées.

3. **Données**  
   Kenneth French Data Library, définition des facteurs, période, traitement des séries, division des sous-périodes.

4. **Méthodologie de reproduction**  
   HP filter, analyse spectrale, modèles de régimes, choix des paramètres.

5. **Résultats de reproduction**  
   Comparaison avec le papier, écarts éventuels, discussion honnête.

6. **Extension**  
   Actualisation à 2026 et/ou comparaison avec Hamilton filter ou ruptures structurelles.

7. **Tests de robustesse**  
   Variantes de filtres, variantes de régimes, sensibilité de la périodicité, sous-échantillons.

8. **Conclusion**  
   Ce que vous confirmez, ce que vous nuancez, limites, implications économiques.

## 10. Ce qu'il faudra dire clairement dans le mémoire

- ce qui vient du papier original ;
- ce qui vient de votre reproduction ;
- ce qui vient de votre extension ;
- ce que vous n'avez pas pu refaire exactement ;
- pourquoi votre version reste économiquement crédible.

## 11. Si vous voulez un sujet plus “trading” que “facteurs”

Le meilleur second choix est **`chetouane_2.pdf`**.

Pourquoi :

- sujet très actuel ;
- ETFs plus simples que les actions individuelles ;
- reproduction plus concrète visuellement ;
- extension naturelle :
  - seuils adaptatifs,
  - coûts de transaction,
  - filtres de volatilité,
  - cointegration rolling window,
  - comparaison avant/après 2020.

Mais il reste un peu moins robuste que `merhy_5.pdf` sur la question des données et de la reproductibilité académique propre.

## 12. Décision finale

### Recommandation principale

**Choisir `merhy_5.pdf`.**

### Recommandation de secours

- si vous voulez maximiser la sécurité économétrique : **`ielpo_9.pdf`** ;
- si vous voulez maximiser l'orientation trading appliquée : **`chetouane_2.pdf`**.

## 13. Conclusion courte

Si votre priorité numéro un est de rendre un **mémoire final robuste, défendable, proprement reproductible et extensible**, alors le meilleur choix dans ce dossier est clairement :

**`merhy_5.pdf` — Trends and Cycles of Style Factors in the 20th and 21st Centuries.**

C'est le meilleur compromis entre :

- qualité du sujet,
- accessibilité des données,
- faisabilité de la réplication,
- richesse des extensions,
- sécurité méthodologique pour la soutenance.
