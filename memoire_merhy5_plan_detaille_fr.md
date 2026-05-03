# Mémoire prêt à construire

## Papier choisi

**Andrew Ang (2023), “Trends and Cycles of Style Factors in the 20th and 21st Centuries”**

## 1. Positionnement général du mémoire

### Pourquoi ce papier est un bon choix

Ce papier est particulièrement adapté au mémoire d’**Advanced Time Series** pour cinq raisons :

- il traite de **séries temporelles financières longues** ;
- il mobilise plusieurs outils de décomposition temporelle : **filtrage de tendance**, **analyse spectrale**, **modèles à régimes** ;
- il porte sur une vraie question économique : les primes factorielles sont-elles stables dans le temps ?
- les données sont **publiques, standardisées, reconnues académiquement** ;
- il offre une **extension naturelle très forte** : mettre à jour l’échantillon jusqu’en **février 2026** et tester la robustesse des conclusions.

### Idée centrale du mémoire

Le mémoire doit montrer que les facteurs de style, souvent présentés comme des sources stables de rendement de long terme, connaissent en réalité des **changements structurels de tendance**, des **cycles de durée variable** et des **régimes de performance distincts**. La reproduction du papier doit valider cette intuition, puis l’extension doit montrer si les conclusions restent valables avec les données les plus récentes.

## 2. Titre recommandé

### Titre académique simple

**Tendances, cycles et régimes des facteurs de style : reproduction et extension de Ang (2023)**

### Titre un peu plus précis

**Les facteurs de style sont-ils stables dans le temps ? Reproduction et extension de “Trends and Cycles of Style Factors in the 20th and 21st Centuries”**

### Titre plus économétrique

**Décomposition temporelle des primes factorielles : filtrage, analyse spectrale et changements de régimes sur les facteurs de style**

## 3. Question de recherche

### Question principale

Les rendements des facteurs de style américains présentent-ils des **tendances de long terme**, des **cycles de moyen terme** et des **régimes distincts** qui changent entre le XXe siècle tardif et le XXIe siècle ?

### Question d’extension

Les conclusions de Ang (2023), établies jusqu’en août 2022, restent-elles valides lorsque l’on prolonge l’échantillon jusqu’aux dernières données disponibles en **février 2026** ?

## 4. Hypothèses de travail

Vous pouvez annoncer dès l’introduction quatre hypothèses simples :

### H1

Les facteurs de style ne sont pas stationnaires autour d’une moyenne fixe, mais contiennent une **composante de tendance évolutive**.

### H2

Les facteurs présentent des **cycles de durée différente**, et ces cycles changent entre la période pré-2001 et post-2001.

### H3

Le facteur **value** a connu une rupture marquée au XXIe siècle, avec une dynamique moins favorable qu’auparavant.

### H4

L’extension jusqu’en 2026 confirme au moins partiellement la persistance d’un changement structurel dans les facteurs, mais elle peut atténuer ou modifier l’interprétation du choc 2017-2022.

## 5. Contribution attendue de votre mémoire

Votre mémoire doit afficher clairement trois contributions :

1. **Compréhension et synthèse** du papier original.
2. **Reproduction** d’une partie centrale de ses résultats.
3. **Extension originale** fondée sur l’actualisation des données et des tests de robustesse supplémentaires.

## 6. Structure recommandée du mémoire sur 15 pages

L’objectif est de rester sous **15 pages maximum**, donc il faut être strict sur la longueur.

### Plan court et robuste

1. **Introduction** — 1.5 page  
2. **Présentation du papier et de la littérature** — 2 pages  
3. **Données** — 1.5 page  
4. **Méthodologie** — 2.5 pages  
5. **Résultats de reproduction** — 2.5 pages  
6. **Extension et tests de robustesse** — 3 pages  
7. **Conclusion** — 1 page  
8. **Références** — hors comptage si autorisé, sinon compressées

## 7. Squelette rédigé section par section

## 7.1. Introduction

### Objectif de la section

Présenter le sujet, expliquer pourquoi il est important, annoncer le papier choisi, puis annoncer ce que vous faites de plus que l’article original.

### Contenu recommandé

Paragraphe 1 :
Les facteurs de style comme la value, le momentum, la quality, la size ou la low volatility occupent une place centrale dans la finance empirique et la gestion d’actifs. Ils sont souvent interprétés comme des primes de risque persistantes ou comme des anomalies relativement stables dans le temps. Pourtant, leur performance observée varie fortement selon les périodes historiques.

Paragraphe 2 :
Le papier de Ang (2023) propose de décomposer les rendements de ces facteurs en tendances de long terme, cycles et régimes, afin de montrer que leurs propriétés diffèrent sensiblement entre la période pré-2001 et la période post-2001.

Paragraphe 3 :
Dans ce mémoire, nous reproduisons les principaux résultats du papier, puis nous proposons une extension en mettant à jour l’échantillon jusqu’en février 2026 et en testant la robustesse des conclusions à d’autres méthodes de décomposition temporelle et de segmentation des régimes.

### Fin d’introduction : annonce du plan

Vous terminez avec une phrase du type :
La suite du mémoire présente d’abord le papier original, puis les données et la méthodologie utilisées pour la reproduction, avant d’exposer les résultats obtenus, l’extension proposée et les principaux tests de robustesse.

## 7.2. Présentation du papier et de la littérature

### Objectif

Montrer que vous avez compris l’article, son intuition économique et son apport.

### Ce qu’il faut dire

- le papier ne traite pas seulement du niveau moyen des facteurs ;
- il cherche à distinguer :
  - **tendance de long terme**,
  - **cycle**,
  - **régimes** ;
- il compare deux sous-périodes :
  - **pré-2001**,
  - **post-2001** ;
- il applique trois familles d’outils :
  - **filtre HP**,
  - **analyse spectrale**,
  - **modèles de Markov-switching**.

### Intuition économique à rédiger

La contribution du papier est de montrer qu’une mauvaise performance récente d’un facteur ne doit pas forcément être interprétée comme un simple accident cyclique. Elle peut refléter un affaiblissement plus profond de sa tendance de long terme ou une modification de son régime de fonctionnement.

### Lien à la littérature

Vous pouvez positionner rapidement le papier dans trois littératures :

- littérature sur les **facteurs de style** ;
- littérature sur les **cycles financiers et ruptures structurelles** ;
- littérature sur les **modèles à régimes et décomposition tendance-cycle**.

## 7.3. Données

### Sources officielles à utiliser

- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html)
- [Momentum factor](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html)
- [Operating profitability portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_port_form_op.html)
- [Book-to-market portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_form_btm.html)
- [Residual variance portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_RESVAR.html)

### Point important à mentionner

La Data Library de Kenneth French a changé de format CRSP à partir de **janvier 2025**. La page officielle indique que les séries sont désormais construites avec le format **CIZ**, alors que les anciennes reposaient sur le format **FIZ**. Cela doit être signalé comme une possible source mineure d’écart entre vos résultats et ceux de Ang (2023), même si l’effet sur les grandes conclusions devrait rester limité.

### Variables à retenir

Le papier travaille sur cinq facteurs :

- **Size**
- **Value**
- **Quality** via l’operating profitability
- **Momentum**
- **Low volatility** via la variance résiduelle / idiosyncratic volatility

### Construction pratique

Deux stratégies sont possibles :

#### Option A — la plus rapide

Utiliser les séries de facteurs déjà disponibles lorsqu’elles existent directement dans la bibliothèque.

#### Option B — la plus fidèle à l’esprit du papier

Reconstruire les facteurs à partir des **portefeuilles déciles** :

- facteur = moyenne des déciles 9 et 10
- moins moyenne des déciles 1 et 2

Cette option correspond au résumé du papier local et donne un angle plus personnel au mémoire.

### Recommandation

Vu la contrainte de temps, le plus intelligent est :

- reproduction principale avec les séries officielles les plus directes ;
- vérification complémentaire sur au moins un ou deux facteurs via les déciles.

### Périodes

Le papier distingue :

- **pré-2001** : juillet 1963 à décembre 2000
- **post-2001** : janvier 2001 à août 2022

Votre extension peut utiliser :

- **échantillon mis à jour** : jusqu’à **février 2026** quand disponible

## 7.4. Méthodologie

Cette section doit être claire, pas trop lourde, mais suffisamment rigoureuse.

### 7.4.1. Analyse descriptive

Commencez par :

- moyenne
- volatilité
- skewness
- kurtosis
- corrélations
- performances cumulées

Faites-le :

- sur tout l’échantillon
- sur pré-2001
- sur post-2001
- sur l’échantillon étendu jusqu’en 2026

### 7.4.2. Décomposition tendance-cycle

Méthode principale :

- **Hodrick-Prescott filter** sur séries mensuelles

À expliquer :

- la tendance capte la composante lente de long terme ;
- le cycle est l’écart autour de cette tendance ;
- cette méthode permet de visualiser la modification structurelle du facteur value.

### 7.4.3. Analyse spectrale

But :

- identifier les périodicités dominantes ;
- vérifier si les cycles changent d’une période à l’autre.

À expliquer simplement :

- on estime la densité spectrale ;
- les pics spectraux correspondent aux fréquences dominantes ;
- on compare les cycles dominants entre sous-périodes.

### 7.4.4. Modèles à régimes

Méthode :

- Markov-switching sur les rendements factoriels

Version simple et suffisante pour le mémoire :

- modèle à **2 régimes**
  - régime favorable
  - régime défavorable

Variables :

- rendement seulement
ou
- rendement et volatilité conditionnelle

### 7.4.5. Extension de robustesse

Vous pouvez ajouter une alternative au filtre HP :

- **Hamilton filter**

Cela vous permet d’écrire une vraie section de robustesse méthodologique, très valorisante dans un mémoire de séries temporelles.

## 8. Résultats de reproduction attendus

Vous n’avez pas besoin de reproduire absolument tous les tableaux du papier. Il faut surtout reproduire les messages principaux.

### Résultats centraux à viser

- le facteur **value** a une dynamique nettement moins favorable au XXIe siècle ;
- le **momentum** perd de la force en moyenne ;
- la **quality** s’améliore relativement ;
- les cycles existent mais changent moins fortement que les tendances ;
- la structure en régimes reste informative.

### Ce que vous devez écrire si les chiffres diffèrent

Si vos résultats numériques ne sont pas identiques, il faut l’assumer clairement :

Les écarts observés peuvent s’expliquer par des différences de construction des séries, par la mise à jour de la base Kenneth French après 2024, ainsi que par des choix de paramétrage dans les filtres et méthodes spectrales. Toutefois, les conclusions qualitatives principales restent similaires.

## 9. Extension recommandée

## Extension principale

**Mettre à jour toutes les séries jusqu’en février 2026 et vérifier si les résultats du papier restent valides.**

### Pourquoi cette extension est forte

- elle est simple à expliquer ;
- elle est légitime académiquement ;
- elle répond directement à la question de persistance des tendances ;
- elle permet de réexaminer l’interprétation du rebond value post-2022.

### Questions à traiter

- la value reste-t-elle dans un régime défavorable après 2022 ?
- la quality conserve-t-elle sa tendance haussière ?
- le momentum retrouve-t-il une dynamique plus stable ?
- la low volatility reste-t-elle attractive dans un contexte de taux plus élevés ?

## Extension secondaire

Comparer la décomposition par filtre HP à une décomposition par **Hamilton filter**.

### Intérêt

- montrer que les conclusions ne dépendent pas d’un seul filtre ;
- renforcer la crédibilité économétrique du mémoire ;
- répondre à une critique classique du filtre HP.

## 10. Tests de robustesse

Votre mémoire doit inclure une vraie section “robustesse”. C’est indispensable vu les consignes.

### Robustesse 1 — changement d’échantillon

- reproduction papier : jusqu’en août 2022
- extension : jusqu’en février 2026

### Robustesse 2 — sensibilité du filtre HP

- tester plusieurs valeurs de lambda
- comparer visuellement les tendances

### Robustesse 3 — filtre alternatif

- Hamilton filter

### Robustesse 4 — nombre de régimes

- comparer 2 régimes et 3 régimes

### Robustesse 5 — exclusion des périodes extrêmes

- retirer 2020-2022
- vérifier si la conclusion sur value dépend trop du choc Covid / inflation / remontée des taux

### Robustesse 6 — construction des facteurs

- série officielle directe
- série reconstruite depuis les déciles pour au moins un sous-ensemble de facteurs

## 11. Tableaux et figures à produire

Il faut viser peu de figures, mais des figures fortes.

### Tableau 1

Statistiques descriptives des cinq facteurs :

- moyenne
- écart-type
- skewness
- kurtosis

pour :

- échantillon complet
- pré-2001
- post-2001
- post-2022 ou échantillon étendu

### Figure 1

Performance cumulée des cinq facteurs sur tout l’échantillon.

### Figure 2

Décomposition HP trend-cycle du facteur value.

### Figure 3

Décomposition HP trend-cycle du facteur momentum ou quality.

### Figure 4

Densité spectrale ou périodicités dominantes par facteur.

### Figure 5

Probabilités filtrées du modèle à régimes pour le facteur value.

### Tableau 2

Durée moyenne des cycles ou fréquences dominantes par sous-période.

### Tableau 3

Résumé des régimes :

- rendement moyen par régime
- volatilité par régime
- probabilité de persistance

### Tableau 4

Synthèse des tests de robustesse.

## 12. Ce qu’il faut dire à la soutenance

La soutenance reposera probablement sur des questions de compréhension.

### Questions probables

- pourquoi ce papier ?
- pourquoi 2001 comme rupture ?
- pourquoi le filtre HP ?
- que mesure exactement l’analyse spectrale ?
- que signifie un régime dans un modèle de Markov-switching ?
- vos résultats confirment-ils vraiment le papier ?
- quelles sont les limites de votre reproduction ?
- que change l’extension jusqu’en 2026 ?

### Réponse de fond à préparer

Le cœur du mémoire est de montrer que la performance des facteurs n’est pas seulement une affaire de moyenne historique, mais de structure temporelle. L’intérêt du papier vient justement du fait qu’il combine lecture économique et outils de séries temporelles.

## 13. Limites à reconnaître honnêtement

Vous devez être transparent sur les limites :

- le papier original mobilise plusieurs choix techniques parfois peu détaillés ;
- l’analyse spectrale dépend du paramétrage ;
- la notion de “quality” peut varier selon les proxys ;
- la mise à jour des données Kenneth French après 2024 peut créer de petits écarts ;
- les régimes identifiés sont sensibles à la spécification.

Reconnaître ces limites renforce le mémoire au lieu de l’affaiblir.

## 14. Plan de rédaction final prêt à copier

### Introduction

Ce mémoire étudie la stabilité temporelle des facteurs de style en finance, à partir de l’article de Andrew Ang (2023), “Trends and Cycles of Style Factors in the 20th and 21st Centuries”. L’objectif est double. D’une part, nous reproduisons les principaux résultats du papier, qui montrent que les facteurs de style présentent des tendances de long terme, des cycles et des régimes distincts. D’autre part, nous proposons une extension en actualisant l’échantillon jusqu’en février 2026 et en testant la robustesse des conclusions à d’autres choix méthodologiques. Cette question est importante car les facteurs sont souvent utilisés comme sources stables de performance de long terme, alors même que leur comportement peut changer profondément selon les périodes historiques.

### Transition vers la présentation du papier

Le papier de Ang (2023) s’inscrit dans la littérature sur les primes factorielles et cherche à dépasser une lecture purement moyenne-variance des rendements en distinguant leurs composantes de tendance, de cycle et de régime.

### Transition vers les données

Afin de reproduire cette analyse, nous utilisons des séries mensuelles publiques issues de la Kenneth French Data Library, qui permettent de suivre les principaux facteurs de style sur une longue période historique.

### Transition vers l’extension

Notre principale contribution consiste à prolonger l’échantillon initial de l’article et à vérifier si la faiblesse récente de certains facteurs, en particulier la value, correspond à un simple épisode cyclique ou à une transformation plus durable.

## 15. Plan opérationnel sur 3 jours

La date limite des consignes est le **5 mai 2026**. Nous sommes le **2 mai 2026**. Il faut donc travailler de manière agressive et structurée.

### 2 mai 2026

- finaliser le choix du papier
- télécharger les séries Kenneth French
- construire les cinq facteurs
- faire les graphiques de performance cumulée
- faire les statistiques descriptives
- rédiger introduction + présentation du papier + données

### 3 mai 2026

- implémenter filtre HP
- produire les graphiques trend/cycle
- faire l’analyse spectrale
- commencer les modèles à régimes
- rédiger la méthodologie

### 4 mai 2026

- finaliser reproduction
- faire l’extension jusqu’en 2026
- lancer les robustesses
- rédiger résultats + extension + robustesse + conclusion

### 5 mai 2026

- relire
- raccourcir à 15 pages
- vérifier la cohérence des tableaux et figures
- préparer les réponses possibles pour la soutenance

## 16. Ce qu’il faut faire ensuite

L’étape logique suivante est :

1. récupérer les séries,
2. préparer un notebook ou script,
3. produire automatiquement les tableaux et figures,
4. rédiger directement à partir de ce plan.

Si vous le souhaitez, l’étape suivante la plus utile est que je vous prépare maintenant :

- soit un **plan ultra détaillé section par section avec texte encore plus rédigé** ;
- soit directement un **script de réplication** pour télécharger/nettoyer les données et produire les premiers graphiques.
