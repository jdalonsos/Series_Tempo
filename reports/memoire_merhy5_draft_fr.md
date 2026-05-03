# Tendances, cycles et regimes des facteurs de style

## Reproduction et extension de Ang (2023)

## Introduction

Les facteurs de style occupent une place centrale dans la finance empirique et dans la gestion d'actifs. Depuis les travaux fondateurs sur la taille, la value ou encore le momentum, une large partie de la littérature considère que certains portefeuilles long-short permettent de capter des primes relativement persistantes dans le temps. Pourtant, l'experience empirique recente montre que ces facteurs connaissent des phases de forte surperformance, de faiblesse durable, voire de veritables changements de comportement. La crise financiere mondiale, la longue periode de taux bas, le choc Covid, puis la remontée rapide des taux ont ravive la question de la stabilite des primes factorielles.

L'article de Andrew Ang, *Trends and Cycles of Style Factors in the 20th and 21st Centuries* (2023), s'inscrit directement dans ce debat. Son objectif est de montrer que les facteurs de style ne doivent pas etre compris uniquement a travers leur moyenne historique. Ils presentent au contraire des composantes de tendance de long terme, des cycles de moyen terme et des regimes de performance differencies. Cette approche permet de mieux comprendre, par exemple, si la faiblesse recente d'un facteur comme la value provient d'un simple creux cyclique ou d'un affaiblissement plus profond de sa dynamique structurelle.

Le present memoire poursuit un double objectif. D'une part, il propose une reproduction des principaux resultats du papier de Ang (2023) a partir des donnees officielles de la Kenneth French Data Library. D'autre part, il etend l'analyse en prolongeant l'echantillon jusqu'aux dernieres donnees disponibles au moment de ce travail, soit **fevrier 2026**, afin d'evaluer la persistance ou la revision des tendances identifiees dans l'article original, qui s'arrete en aout 2022.

Nos resultats confirment l'idee generale du papier. Sur l'echantillon commun **juillet 1963 - fevrier 2026**, le facteur value affiche une performance annualisee beaucoup plus faible apres 2001 qu'avant 2001, tandis que le facteur momentum voit egalement sa rentabilite moyenne se contracter fortement. A l'inverse, le facteur quality se renforce dans la periode post-2001. L'extension montre toutefois que la dynamique recente depuis septembre 2022 nuance certains constats : la value se redresse partiellement, le momentum retrouve une performance positive, alors que la quality et surtout la low volatility se tassent sur la periode la plus recente.

La suite du memoire est structuree comme suit. La section suivante presente le papier original et son apport a la litterature. Nous decrivons ensuite les donnees et la construction des facteurs, puis la methodologie de reproduction. Nous exposons ensuite les principaux resultats empiriques, avant de presenter l'extension jusqu'en 2026 et plusieurs tests de robustesse. Nous terminons enfin par une conclusion sur la portee des resultats et les limites de l'exercice.

## 1. Presentation du papier et positionnement dans la litterature

L'article de Ang (2023) etudie cinq facteurs de style americains : **size**, **value**, **quality**, **momentum** et **low volatility**. L'idee de depart est simple mais puissante : la performance d'un facteur ne doit pas etre resumee par une moyenne historique unique, car cette moyenne masque potentiellement des evolutions lentes de tendance et des cycles de differentes frequences. Le papier s'interesse donc a la decomposition des rendements factoriels selon trois dimensions :

- une composante de **tendance de long terme** ;
- une composante de **cycle** autour de cette tendance ;
- une structure de **regimes**, dans laquelle le facteur peut alterner entre etats de rendement et de volatilite differents.

La contribution du papier est double. D'abord, il montre que les comportements des facteurs diffèrent nettement entre la periode **pre-2001** et la periode **post-2001**. Ensuite, il compare plusieurs outils de series temporelles pour documenter cette instabilite : le filtre de Hodrick-Prescott pour isoler la tendance, l'analyse spectrale pour identifier les periodicites dominantes, et les modeles a regimes de type Markov-switching pour caracteriser les phases distinctes de performance et de volatilite.

Cette contribution s'inscrit dans trois courants de litterature. Le premier est celui de la finance factorielle, dans lequel les facteurs de style sont interpretes soit comme des primes de risque, soit comme des anomalies persistantes. Le second porte sur les ruptures structurelles, les changements de regimes et l'instabilite des relations financieres au cours du temps. Le troisieme renvoie aux outils de decomposition temporelle, largement utilises en macroeconomie mais moins souvent appliques de maniere systematique aux rendements factoriels.

L'interet du papier pour un memoire d'Advanced Time Series est donc evident : il articule une question economique forte avec plusieurs outils de traitement des series temporelles, tout en restant suffisamment proche de donnees publiques pour permettre une reproduction credible.

## 2. Donnees

### 2.1. Sources de donnees

Toutes les series de ce memoire proviennent de la **Kenneth French Data Library**, source de reference pour les rendements factorielles et les tris de portefeuilles actions aux Etats-Unis. Les donnees ont ete verifiees sur les pages officielles au debut du mois de mai 2026. Les fichiers utilises dans la replication sont :

- `Portfolios_Formed_on_ME_CSV.zip` pour le facteur **size** ;
- `Portfolios_Formed_on_BE-ME_CSV.zip` pour le facteur **value** ;
- `Portfolios_Formed_on_OP_CSV.zip` pour le facteur **quality** ;
- `10_Portfolios_Prior_12_2_CSV.zip` pour le facteur **momentum** ;
- `Portfolios_Formed_on_RESVAR_CSV.zip` pour le facteur **low volatility** ;
- `F-F_Research_Data_Factors_CSV.zip` pour le facteur de marche en exces et le taux sans risque.

Un point methodologique important doit etre signale. La page principale de la Kenneth French Data Library precise que la construction des series americaines a change apres la publication de **decembre 2024** : a partir de **janvier 2025**, les rendements sont derives du nouveau format CRSP **CIZ**, alors que les anciennes publications reposaient sur le format **FIZ**. Cette transition peut engendrer de legers ecarts numeriques avec les resultats du papier original, sans remettre en cause les conclusions qualitatives principales.

### 2.2. Construction des facteurs

Plutot que d'utiliser uniquement les facteurs deja pre-construits quand ils existent, nous adoptons une strategie proche de celle de Ang (2023) en reconstruisant les facteurs a partir des **deciles de portefeuilles** lorsque cela est possible. Cette approche permet de rester plus proche de l'idee du papier local : representer chaque facteur comme l'ecart de performance entre les portefeuilles les plus fortement exposes a la caracteristique et les portefeuilles les moins exposes.

Les facteurs sont donc construits comme suit :

- **Size** : moyenne des deux plus petits deciles moins moyenne des deux plus grands deciles ;
- **Value** : moyenne des deux plus hauts deciles de book-to-market moins moyenne des deux plus bas ;
- **Quality** : moyenne des deux plus hauts deciles d'operating profitability moins moyenne des deux plus bas ;
- **Momentum** : moyenne des deux portefeuilles gagnants moins moyenne des deux portefeuilles perdants ;
- **Low volatility** : moyenne des deux plus faibles deciles de variance residuelle moins moyenne des deux plus forts.

Toutes les series sont converties en rendements mensuels decimaux.

### 2.3. Echantillon

Le papier original travaille sur la periode **juillet 1963 - aout 2022**. La date de debut commune s'explique par la disponibilite des series quality et low volatility. Pour rester comparable au papier, notre echantillon de travail commence donc en **juillet 1963**. Grace a la mise a jour de la base Kenneth French, notre extension prolonge l'echantillon jusqu'au **28 fevrier 2026**.

Nous considerons les sous-periodes suivantes :

- **pre-2001** : juillet 1963 - decembre 2000 ;
- **post-2001** : janvier 2001 - fevrier 2026 ;
- **extension recente** : septembre 2022 - fevrier 2026.

## 3. Methodologie

### 3.1. Analyse descriptive

La premiere etape consiste a calculer les statistiques descriptives des cinq facteurs : moyenne annualisee, volatilite annualisee, ratio de Sharpe, asymetrie et kurtosis. Nous comparons ensuite ces grandeurs entre les sous-periodes pre-2001, post-2001 et recente. Cette etape permet de verifier directement si les performances moyennes et les risques associes ont change dans le temps.

### 3.2. Dynamique cumulee des facteurs

Nous construisons ensuite l'evolution de richesse cumulee d'un investissement unitaire dans chaque facteur long-short. Cette representation visuelle permet de faire apparaitre les longues phases de surperformance ou de stagnation et de mettre en perspective le changement de comportement autour de 2001, choix de rupture central dans le papier de Ang (2023).

### 3.3. Filtrage de tendance

Pour isoler la composante de long terme, nous appliquons le **filtre de Hodrick-Prescott** a la somme cumulée des log-rendements mensuels. Le lissage retenu est celui usuellement utilise pour des donnees mensuelles, soit **lambda = 129600**. Cette decomposition fournit pour chaque facteur :

- une tendance lisse de long terme ;
- un cycle residuel autour de cette tendance.

Cette methode est particulierement utile pour le facteur value, dont la dynamique semble changer nettement entre la fin du XXe siecle et les annees post-2000.

### 3.4. Analyse spectrale

Nous utilisons ensuite un estimateur de type **Welch** pour etudier la densite spectrale des rendements mensuels de chaque facteur. Les pics spectraux les plus importants permettent d'identifier les periodicites dominantes. L'objectif n'est pas de retrouver exactement les valeurs numeriques du papier original, qui dependent de choix techniques fins, mais de verifier si certains facteurs semblent porter des cycles plus longs que d'autres et si des composantes de basse frequence apparaissent nettement.

### 3.5. Modeles a regimes

Enfin, nous estimons pour chaque facteur un modele **Markov-switching a 2 regimes** avec moyenne constante par regime et variance specifique a chaque regime. Cette specification est volontairement simple : elle permet d'identifier des etats de faible et de forte performance, tout en captant des differences de volatilite. Nous exploitons ensuite les probabilites lissees pour caracteriser la persistance des regimes, en particulier pour le facteur value.

### 3.6. Robustesse

Deux types de robustesse sont consideres :

- robustesse temporelle par **extension de l'echantillon** jusqu'en 2026 ;
- robustesse du filtrage de tendance en comparant le filtre HP standard a une version moins lisse avec **lambda = 14400**.

## 4. Resultats de reproduction

### 4.1. Statistiques descriptives

Les statistiques descriptives confirment deja le message principal du papier. Les moyennes annualisees montrent des differences nettes entre la periode pre-2001 et la periode post-2001.

Pour la periode **pre-2001**, nous obtenons :

- **value** : **5,04 %** ;
- **momentum** : **13,74 %** ;
- **quality** : **2,28 %** ;
- **size** : **1,73 %** ;
- **low volatility** : **4,26 %**.

Pour la periode **post-2001**, les moyennes annualisees deviennent :

- **value** : **1,52 %** ;
- **momentum** : **1,72 %** ;
- **quality** : **4,21 %** ;
- **size** : **1,52 %** ;
- **low volatility** : **1,52 %**.

Ces resultats vont dans le sens de Ang (2023). Le facteur **value** perd une part importante de sa rentabilite moyenne apres 2001. Le **momentum** reste positif, mais beaucoup moins fortement qu'avant 2001. A l'inverse, la **quality** affiche une moyenne plus elevee dans la periode recente que dans la periode precedente, ce qui est coherent avec l'idee d'une amelioration de sa tendance de long terme.

Le facteur **size** apparait plus stable en moyenne, meme si sa performance recente est moins convaincante lorsque l'on regarde l'extension. Enfin, la **low volatility** garde une moyenne positive sur longue periode, mais sa performance moyenne est nettement plus faible apres 2001 qu'avant 2001.

### 4.2. Evolution cumulee des facteurs

La Figure 1, generee dans [factor_cumulative_returns.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/factor_cumulative_returns.png), met en evidence l'heterogeneite des trajectoires.

Le fait stylise le plus frappant est la domination du **momentum** sur longue periode. La richesse cumulee associee a ce facteur augmente tres fortement a partir des annees 1980, avec des episodes de drawdown marqués, notamment autour de 2009 et plus tard dans la periode recente. La **value** suit une trajectoire ascendante jusqu'au milieu des annees 2000, puis sa dynamique s'affaiblit clairement. La **quality** se renforce progressivement, surtout depuis le debut des annees 2000. Le facteur **low volatility** apparait beaucoup plus heurte, avec une dynamique de long terme positive mais plus modeste. Enfin, le facteur **size** reste relativement proche de la stagnation a l'echelle de l'ensemble de l'echantillon.

Le trait vertical en 2001 montre que le decoupage choisi dans le papier n'est pas arbitraire : visuellement, plusieurs facteurs semblent en effet entrer dans une nouvelle phase apres cette date.

### 4.3. Tendance et cycle

La Figure 2, disponible dans [hp_trend_panels.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/hp_trend_panels.png), reproduit une decomposition tendance-cycle pour **value**, **momentum** et **quality**.

Pour le facteur **value**, la tendance HP augmente de maniere robuste jusqu'au milieu des annees 2000, puis elle s'infléchit progressivement. Cette dynamique est tres proche de l'interpretation proposee par Ang (2023) : la sous-performance recente de la value ne releve pas uniquement de fluctuations de court terme, mais aussi d'un ralentissement, voire d'une inversion partielle de sa tendance longue.

Pour le **momentum**, la tendance de long terme croît tres fortement jusque vers le debut des annees 2000, avant de se stabiliser puis de se tasser. Cette lecture confirme que le momentum reste un facteur tres rentable sur longue periode, mais que sa dynamique moyenne s'affaiblit au XXIe siecle.

Pour la **quality**, en revanche, la tendance se redresse progressivement apres 2001, ce qui confirme le renforcement de ce facteur dans l'environnement contemporain.

### 4.4. Analyse spectrale

Les resultats spectraux complets sont disponibles dans `tables/spectral_peaks.csv` et la densite spectrale figure dans [spectral_density_grid.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/spectral_density_grid.png).

Les pics spectraux les plus importants sur l'echantillon complet sont :

- **value** : environ **0,5 an** et **1 an**, avec egalement une composante autour de **5 ans** ;
- **momentum** : environ **0,25 an** et **2,5 ans** ;
- **quality** : environ **5 ans** et **0,91 an** ;
- **size** : surtout des cycles de plus courte frequence, autour de **0,5 an** et **0,33 an** ;
- **low volatility** : une composante notable autour de **3,33 ans**.

Ces resultats ne doivent pas etre sur-interpretes numeriquement, car ils dependent de la methode de lissage spectral et de la longueur des fenetres. En revanche, ils vont dans le sens du papier original : les facteurs ne sont pas caracterises par une unique periodicite simple, et certains d'entre eux, notamment **quality**, **value** et **low volatility**, semblent porter des composantes plus lentes que le simple bruit de haute frequence.

### 4.5. Regimes

Les modeles a regimes montrent que les facteurs peuvent etre decrits par des etats persistants, differencies par leur moyenne et leur variance.

Les resultats les plus marquants sont :

- pour **momentum**, le regime de faible performance a une moyenne de **-0,12 %** par mois, contre **1,11 %** pour le regime favorable ;
- pour **size**, la difference est egalement nette entre **-0,26 %** et **2,76 %** ;
- pour **value**, les deux regimes restent en moyenne positifs, mais le regime haut est nettement plus favorable (**0,90 %** contre **0,14 %**) ;
- pour **quality** et **low volatility**, la separation des regimes repose davantage sur l'intensite de la performance et la variance que sur un basculement net entre moyenne positive et moyenne negative.

La Figure 3, disponible dans [value_regime_probabilities.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/value_regime_probabilities.png), montre les probabilites lissees du regime faible pour la value. On observe des episodes prolonges de faible regime autour du milieu des annees 1970, du debut des annees 1990, de 2008-2010, puis surtout a partir de la fin des annees 2010 et au debut des annees 2020. Ce point est tres utile pour la soutenance : il permet de relier l'affaiblissement de la value a des episodes identifiables de changement de regime.

## 5. Extension jusqu'en 2026

L'extension constitue la contribution principale de ce memoire par rapport au papier original. Alors que Ang (2023) s'arrete en **aout 2022**, nous prolongeons l'echantillon jusqu'en **fevrier 2026**.

Les moyennes annualisees sur la periode **septembre 2022 - fevrier 2026** sont :

- **value** : **2,65 %** ;
- **momentum** : **3,21 %** ;
- **quality** : **-0,34 %** ;
- **size** : **-6,72 %** ;
- **low volatility** : **-9,77 %**.

Ces chiffres apportent plusieurs enseignements interessants.

D'abord, la **value** se redresse par rapport a la moyenne post-2001. Elle reste loin de ses performances du pre-2001, mais son rendement annualise recent est superieur a sa moyenne de long terme depuis 2001. Cela suggere que la faiblesse structurelle identifiee par Ang (2023) n'implique pas forcement une disparition complete du facteur. Il existe donc un rebond partiel post-2022.

Ensuite, le **momentum** retrouve egalement une performance plus honorable que sa moyenne post-2001. Le facteur reste volatil, mais l'extension indique qu'il ne faut pas conclure trop vite a une extinction durable.

En revanche, la **quality**, dont la tendance de long terme restait ascendante dans la reproduction principale, connait une periode recente plus faible. Ce point nuance l'idee d'une domination univoque de la quality au XXIe siecle.

Enfin, les facteurs **size** et surtout **low volatility** apparaissent fragilises dans la phase recente. Cela peut s'interpreter a la lumiere du nouvel environnement macrofinancier : inflation plus forte, remontée des taux, et rotation des styles d'investissement.

L'extension jusqu'en 2026 ne contredit donc pas le papier original, mais elle le prolonge de facon utile. Elle montre que la lecture en termes de tendances et regimes reste pertinente, tout en rappelant que les conclusions sur la supériorité relative des facteurs doivent etre re-evaluees a mesure que les donnees se mettent a jour.

## 6. Robustesse

### 6.1. Robustesse du filtrage HP

Nous avons compare la tendance du facteur value obtenue avec le parametre mensuel standard **lambda = 129600** a une version moins lisse avec **lambda = 14400**. La figure correspondante est disponible dans [value_hp_lambda_robustness.png](/D:/M2_MoSEF/TimeSeriesFinal/figures/value_hp_lambda_robustness.png).

Le resultat essentiel reste stable : quelle que soit l'intensite du lissage, la value presente une progression de long terme jusque dans les annees 2000, puis une inflexion a la baisse. Le niveau exact et le moment precis du retournement peuvent legerement varier, mais l'histoire economique generale est robuste.

### 6.2. Robustesse temporelle

La comparaison entre la fenetre originale du papier et l'extension 2022-2026 constitue deja un test de robustesse fort. Les messages principaux du papier restent valables :

- baisse de la value au XXIe siecle par rapport au pre-2001 ;
- affaiblissement du momentum par rapport a son age d'or ;
- amelioration relative de la quality dans le post-2001.

Cependant, l'extension montre que les conclusions ne sont pas fixes une fois pour toutes. Certains facteurs rebondissent, d'autres se tassent. Cela confirme justement l'interet de la lecture tendance-cycle-regime.

### 6.3. Limites de la reproduction

Malgre la proximite des donnees et des outils, notre reproduction ne peut pas etre identique trait pour trait au papier original pour plusieurs raisons.

Premiere limite, certains details de paramétrage de l'analyse spectrale et des modeles de regimes ne sont pas totalement explicités dans le PDF fourni localement. Deuxieme limite, la base Kenneth French a connu une modification de construction apres 2024. Troisieme limite, l'approche Markov-switching retenue ici est volontairement parcimonieuse avec seulement deux regimes, ce qui privilegie la lisibilite sur la sophistication.

Ces limites doivent etre reconnues clairement, mais elles n'empechent pas une reproduction credibile. Au contraire, le fait que les conclusions qualitatives centrales soient preservees malgre ces differences renforce leur solidite.

## 7. Discussion economique

Les resultats obtenus permettent une lecture economique assez claire.

Le facteur **value** semble avoir subi au XXIe siecle une phase structurellement moins porteuse qu'auparavant. Cette faiblesse peut etre reliee a la longue periode de baisse des taux, a la domination des valeurs de croissance, puis a la concentration des performances boursieres sur les grandes firmes technologiques. Le rebond partiel observe apres 2022 suggere toutefois qu'une normalisation monetaire peut redonner de l'oxygene a ce facteur.

Le **momentum** reste le facteur le plus rentable sur longue periode, mais c'est aussi le plus fragile a certaines ruptures de regime. Cela est coherent avec la litterature sur les crashs du momentum. Les resultats de Markov-switching soulignent d'ailleurs qu'il s'agit d'un facteur fortement regime-dependant.

La **quality** apparait comme un facteur plus robuste dans le long terme recent, ce qui peut s'expliquer par la prime accordee a des entreprises plus profitables dans un environnement de croissance molle et d'incertitude accrue. Toutefois, l'extension 2022-2026 montre que meme ce facteur n'est pas a l'abri de phases plus faibles.

La **low volatility** et la **size** semblent aujourd'hui plus sensibles aux transformations du regime macrofinancier. Les mauvaises performances recentes de la low volatility peuvent etre interpretees comme le produit d'une revalorisation des actifs plus risqués dans certaines phases de marche et d'un changement d'arbitrage lorsque les taux remontent.

## Conclusion

Ce memoire proposait une reproduction et une extension du papier de Ang (2023) sur les tendances, cycles et regimes des facteurs de style. A partir des donnees officielles de la Kenneth French Data Library, nous avons reconstruit cinq facteurs de style et applique une batterie d'outils de series temporelles : statistiques descriptives, trajectoires cumulées, filtre de Hodrick-Prescott, analyse spectrale et modeles a regimes de Markov-switching.

Les resultats confirment l'essentiel du message du papier. La **value** et le **momentum** sont nettement moins performants apres 2001 qu'avant 2001, alors que la **quality** se renforce au XXIe siecle. Les decompositions de tendance montrent que ces evolutions ne relevent pas seulement du bruit de court terme. Les modeles a regimes renforcent cette lecture en mettant en evidence des phases persistantes de moindre performance.

L'extension jusqu'en **fevrier 2026** apporte une nuance importante. La value et le momentum montrent un rebond partiel depuis septembre 2022, tandis que la quality, la size et la low volatility paraissent plus faibles sur la periode la plus recente. Ainsi, la lecture du papier est validee, mais elle doit rester dynamique : les facteurs continuent d'evoluer sous l'effet de nouvelles conditions macrofinancieres.

La principale limite du travail reste l'impossibilite de reproduire exactement tous les choix techniques du papier original. Neanmoins, les conclusions qualitatives principales sont robustes, ce qui rend l'exercice pertinent a la fois sur le plan economique et sur le plan econometrique. Plus generalement, ce memoire montre qu'une approche en termes de tendance, cycle et regime enrichit fortement l'analyse des primes factorielles par rapport a une simple comparaison de moyennes historiques.

## References

Ang, A. (2023). *Trends and Cycles of Style Factors in the 20th and 21st Centuries*. The Journal of Portfolio Management, Quantitative Special Issue.

Fama, E. F., & French, K. R. Data Library.  
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html

Momentum factor details.  
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html

Portfolios formed on operating profitability.  
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_port_form_op.html

Portfolios formed on book-to-market.  
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_form_btm.html

Portfolios formed on residual variance.  
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_port_form_RESVAR.html
