# ENS Rennes D1 — Mathématiques appliquées 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Le sujet de l’ENS de Cachan est l’option « Mathématiques appliquées et statistiques » du concours D1. Il se traite en quatre heures, avec la calculatrice de poche autorisée dans les conditions de l’énoncé. Les 22 questions principales se répartissent en quatre exercices. Les deux parties de l’exercice 1 sont indépendantes, comme celles de l’exercice 2.

- **Exercice 1 — Statistiques descriptives.** Deux distributions de salaires groupées par classes permettent de construire un histogramme et de comparer dispersion, médianes et répartition de la masse salariale. Une seconde série, composée de 13 couples, conduit du nuage de points à la régression linéaire.
- **Exercice 2 — Analyse.** À partir d’une demande exponentielle et de deux fonctions de production, on interprète une élasticité et on compare rendements globaux, productivité marginale et productivité moyenne.
- **Exercice 3.** Les domaines de définition et les dérivées partielles demandent une attention particulière aux signes et à la frontière du domaine. Deux études de variations distinguent extrema locaux et globaux.
- **Exercice 4 — Probabilités.** Le but est de trouver la loi du rang d’arrêt d’un jeu de tirages sans remise, puis de relier ce rang à l’ordre de jeu.

Les calculs de la première partie de statistique sont sensibles aux erreurs de recopie. Un seul tableau de travail avec amplitudes, centres, effectifs cumulés et produits par les centres permet d’enchaîner les questions. Les calculs d’élasticité et la première dérivation partielle sont brefs. Si un tracé demande du temps, les coordonnées exactes permettent de poursuivre les calculs qui en dépendent.

## Exercice 1 — Statistiques descriptives · Partie 1

**Rappel de cours.** Une classe $[a\,;b[$ contient sa borne inférieure et exclut sa borne supérieure. Dans un histogramme, la largeur traduit l’amplitude et l’aire traduit l’effectif. Avec des salaires groupés, on utilise les centres pour les moments et les masses, puis une interpolation dans chaque classe pour lire les quantiles sur une courbe continue.

### Q1

> [!INDICATION]
> Identifiez ce qu’on relève sur chaque salarié, puis demandez-vous si les intervalles représentent des catégories ou des valeurs possibles d’une grandeur.

#### Solution

La variable est le **salaire mensuel d’un salarié, exprimé en euros**. Elle est **quantitative continue** dans la modélisation du sujet, qui regroupe ses valeurs en classes d’amplitudes différentes.

Un salarié est l’unité statistique. Une classe telle que celle qui s’étend de 800 à 1 000 € rassemble des montants possibles. Elle sert à la présentation des observations.

### Q2

> [!INDICATION]
> Construisez, pour chaque entreprise, une colonne par classe et une colonne qui cumule depuis le début du tableau.

> [!INDICATION]
> Pour lire une proportion au-dessous ou au-dessus d’un seuil, repérez à quelle classe appartient le salaire exactement égal à ce seuil.

#### Solution

Chaque fréquence de classe est l’effectif de la classe divisé par $400$. La fréquence cumulée est la somme des fréquences jusqu’à la classe considérée, incluse.

Par exemple, pour la troisième classe de E₁, la fréquence est $90/400$. Le cumul s’obtient à partir des trois effectifs $35$, $40$ et $90$, dont la somme donne $165$.

| Classe de salaire (€) | Fréquence E₁ (%) | Cumul E₁ (%) | Fréquence E₂ (%) | Cumul E₂ (%) |
|---|---:|---:|---:|---:|
| $[800\,;1\,000[$ | 8,75 | 8,75 | 12,50 | 12,50 |
| $[1\,000\,;1\,200[$ | 10,00 | 18,75 | 12,50 | 25,00 |
| $[1\,200\,;1\,600[$ | 22,50 | 41,25 | 17,50 | 42,50 |
| $[1\,600\,;2\,000[$ | 25,00 | 66,25 | 17,50 | 60,00 |
| $[2\,000\,;2\,500[$ | 20,00 | 86,25 | 15,00 | 75,00 |
| $[2\,500\,;3\,000[$ | 7,50 | 93,75 | 12,50 | 87,50 |
| $[3\,000\,;4\,000[$ | 5,00 | 98,75 | 8,75 | 96,25 |
| $[4\,000\,;6\,000[$ | 1,25 | 100,00 | 3,75 | 100,00 |

Dans E₁, le seuil de 2 500 € exclut la sixième classe et inclut les cinq premières. La proportion de salaires strictement inférieurs à ce seuil est donc

$$\boxed{\frac{345}{400}=86{,}25\,\%.}$$

Dans E₂, 230 salariés gagnent au moins 1 600 €. Dans le modèle continu, qui attribue une fréquence nulle à un point isolé, la proportion au-dessus de 1 600 € est

$$\boxed{\frac{230}{400}=57{,}50\,\%.}$$

Pour les salaires individuels, si $k$ salariés touchent exactement 1 600 €, la proportion strictement supérieure vaut $(230-k)/400$. Comme la classe qui commence à ce seuil compte 70 salariés, la proportion exacte se situe **entre 40 % et 57,50 %**, bornes incluses.

> [!PIEGE]
> Un complément de fréquence cumulé donne ici la proportion de salaires **au moins égaux** à la borne. Pour transformer cette proportion en une proportion strictement au-dessus du seuil, il faut connaître l’effectif placé exactement sur cette borne ou préciser le modèle continu.

### Q3

> [!INDICATION]
> Que doit représenter l’aire d’un rectangle de l’histogramme ? Écrivez l’aire comme le produit de la largeur par la hauteur.

> [!INDICATION]
> Prenez 200 € comme unité de référence pour les amplitudes et calculez les hauteurs correspondantes.

#### Solution

Pour une classe d’effectif $n_i$ et d’amplitude $a_i$ en euros, la hauteur d’un rectangle, en effectif ramené à 200 €, vaut

$$h_i=\frac{200n_i}{a_i}.$$

L’aire du rectangle est alors proportionnelle à $n_i$. Les bases des rectangles sont les classes de Q2.

| Borne inférieure (€) | 800 | 1 000 | 1 200 | 1 600 | 2 000 | 2 500 | 3 000 | 4 000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Amplitude (€) | 200 | 200 | 400 | 400 | 500 | 500 | 1 000 | 2 000 |
| **Hauteur** | **35** | **40** | **45** | **50** | **32** | **12** | **4** | **0,5** |

Histogramme de E₁. Le salaire en euros figure en abscisse et l’effectif ramené à 200 € en ordonnée. Les blocs représentent des bandes de 5 unités de hauteur et de 100 € de largeur.

```text
 50 │        ████
 45 │    ████████
 40 │  ██████████
 35 │████████████▃▃▃▃▃
 30 │█████████████████
 25 │█████████████████
 20 │█████████████████
 15 │█████████████████▃▃▃▃▃
 10 │██████████████████████
  5 │██████████████████████▆▆▆▆▆▆▆▆▆▆▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁
  0 └┴───────┴────────┴────┴─────────┴───────────────────┴
     800     1600     2500 3000      4000                6000
```

> [!METHODE]
> Comparez la première et la cinquième classe. La cinquième contient 80 salariés sur 500 €. La première en contient 35 sur 200 €. Le rectangle de la cinquième classe a une hauteur de 32 et une largeur de 500 €. Le produit de 32 par $500/200$ retrouve bien 80 salariés.

### Q4

> [!INDICATION]
> Remplacez chaque salaire par le milieu de son intervalle, puis calculez deux sommes pondérées, l’une avec les milieux et l’autre avec leurs carrés.

> [!INDICATION]
> Cherchez un indicateur sans unité pour comparer des séries dont les moyennes sont différentes.

#### Solution

On approxime chaque salaire par le centre $c_i$ de sa classe. Les huit centres sont 900, 1 100, 1 400, 1 800, 2 250, 2 750, 3 500 et 5 000 €. Pour l’entreprise $j$, on note $n_{ij}$ l’effectif de la classe $i$. La moyenne, la variance et l’écart-type sont calculés par

$$\bar s_j=\frac{1}{400}\sum_i n_{ij}c_i.$$

$$V_j=\frac{1}{400}\sum_i n_{ij}c_i^2-\bar s_j^2.$$

$$\sigma_j=\sqrt{V_j}.$$

| Grandeur calculée sur les centres | E₁ | E₂ |
|---|---:|---:|
| $\sum_i n_{ij}c_i$ (€) | 739 000 | 794 000 |
| $\sum_i n_{ij}c_i^2$ (€²) | 1 579 025 000 | 1 950 625 000 |
| **Moyenne (€)** | **1 847,50** | **1 985,00** |
| **Variance (€²)** | **534 306,25** | **936 337,50** |
| **Écart-type (€)** | **730,96** | **967,65** |

L’écart-type est plus élevé dans E₂. Pour comparer la dispersion relativement au niveau moyen des salaires, on calcule le coefficient de variation.

$$\mathrm{CV}_j=\frac{\sigma_j}{\bar s_j}.$$

On obtient **39,56 % pour E₁** et **48,75 % pour E₂**. La dispersion estimée est donc plus forte dans E₂, en valeur absolue comme en proportion de la moyenne.

Le second moment pondéré mesure la moyenne des carrés des centres. En lui retranchant le carré de la moyenne, on obtient la moyenne des carrés des écarts à celle-ci. Cette identité évite de recalculer tous les écarts. Le passage des euros aux centimes multiplierait l’écart-type et la moyenne par 100, ce qui laisse leur rapport inchangé.

### Q5

> [!INDICATION]
> Placez les fréquences cumulées aux bornes de chaque classe. Cherchez la valeur du cumul avant la première classe et après la dernière.

> [!INDICATION]
> Pour répartir l’effectif d’une classe uniformément sur son intervalle, faites croître le cumul en suivant la fraction de l’intervalle déjà parcourue.

#### Solution

On répartit uniformément les salaires à l’intérieur de chaque classe pour construire les fonctions de répartition approchées. Entre deux bornes consécutives, la courbe est le segment qui joint les deux points correspondants du tableau. La fonction vaut 0 avant 800 € et 1 à partir de 6 000 €.

| Salaire (€) | 800 | 1 000 | 1 200 | 1 600 | 2 000 | 2 500 | 3 000 | 4 000 | 6 000 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E₁, cumul (%) | 0 | 8,75 | 18,75 | 41,25 | 66,25 | 86,25 | 93,75 | 98,75 | 100 |
| E₂, cumul (%) | 0 | 12,50 | 25,00 | 42,50 | 60,00 | 75,00 | 87,50 | 96,25 | 100 |

Pour un salaire $t$ dans une classe de bornes $a$ et $b$, la fraction de largeur parcourue est $(t-a)/(b-a)$. On multiplie cette fraction par la hausse totale du cumul dans la classe.

$$F(t)=F(a)+\frac{t-a}{b-a}\bigl(F(b)-F(a)\bigr).$$

Le cumul monte davantage sur une classe de fréquence élevée. À fréquence égale, la pente est plus faible lorsque la classe est plus large.

Le tracé échantillonne les deux lignes brisées, avec le salaire en euros en abscisse et le cumul en pourcentage en ordonnée. Les signes 1 et 2 indiquent les deux entreprises. L’astérisque indique des positions confondues à cette résolution et le pointillé marque le niveau 50 %.

```text
100 │                              111111111**************
 95 │                      111111**222222222
 90 │                  1111222222
 85 │                 1  22
 80 │               11 22
 75 │              1  2
 70 │             1 22
 65 │            122
 60 │           12
 55 │          12
 50 │·········12··········································
 45 │        22
 40 │       21
 35 │      21
 30 │     21
 25 │    21
 20 │   21
 15 │  21
 10 │  1
  5 │ *
  0 │*
    └┴───────┴────────┴────┴─────────┴───────────────────┴
     800     1600     2500 3000      4000                6000
```

### Q6

> [!INDICATION]
> Tirez une horizontale à mi-hauteur du graphique et repérez la classe dont le segment la coupe dans chaque entreprise.

> [!INDICATION]
> Comparez le nombre de salariés manquant à la borne gauche pour atteindre la moitié de l’effectif au nombre total de salariés de la classe.

#### Solution

Dans les deux entreprises, le cumul atteint 50 % dans la classe $[1\,600\,;2\,000[$. On note $a$ et $b$ les bornes de cette classe.

Soit $C$ l’effectif cumulé à la borne inférieure et $n$ l’effectif de la classe. Le rang médian 200 est atteint à la fraction $(200-C)/n$ de la largeur de la classe. L’interpolation donne

$$m=a+(b-a)\frac{200-C}{n}.$$

$$m_1=\left(1\,600+400\frac{200-165}{100}\right)\ \text{€}.$$

$$\boxed{m_1=1\,740\ \text{€}.}$$

$$m_2=\left(1\,600+400\frac{200-170}{70}\right)\ \text{€}.$$

$$\boxed{m_2\simeq1\,771{,}43\ \text{€}.}$$

Sur le graphique, l’horizontale de niveau 50 % coupe les deux segments près de 1 750 €, celui de E₂ légèrement à droite de celui de E₁. Dans chaque distribution reconstruite, la médiane partage l’effectif en deux moitiés. Le salaire médian estimé de E₂ est supérieur à celui de E₁ d’environ 31 €.

> [!METHODE]
> Le même calcul donne un quartile. Pour le premier quartile, cherchez le segment où le cumul atteint 25 % et remplacez le rang 200 par le rang 100. Le tableau groupé fixe la classe du quantile. L’interpolation fournit une estimation à l’intérieur de cette classe.

### Q7

> [!INDICATION]
> Passez d’un effectif à une masse en estimant ce que gagne l’ensemble des salariés de la classe. Quel total sert cette fois de dénominateur ?

> [!INDICATION]
> Pour interpréter le tableau, comparez la part des salariés les moins rémunérés avec la part de masse qu’ils reçoivent.

#### Solution

La masse salariale estimée de la classe $i$ est $n_{i1}c_i$. On divise chaque masse par le total de **739 000 €**. Les cumuls sont calculés avant arrondi.

| Classe de salaire (€) | Masse estimée (€) | Fréquence de masse (%) | Cumul de masse (%) |
|---|---:|---:|---:|
| $[800\,;1\,000[$ | 31 500 | 4,26 | 4,26 |
| $[1\,000\,;1\,200[$ | 44 000 | 5,95 | 10,22 |
| $[1\,200\,;1\,600[$ | 126 000 | 17,05 | 27,27 |
| $[1\,600\,;2\,000[$ | 180 000 | 24,36 | 51,62 |
| $[2\,000\,;2\,500[$ | 180 000 | 24,36 | 75,98 |
| $[2\,500\,;3\,000[$ | 82 500 | 11,16 | 87,14 |
| $[3\,000\,;4\,000[$ | 70 000 | 9,47 | 96,62 |
| $[4\,000\,;6\,000[$ | 25 000 | 3,38 | 100,00 |

Les 41,25 % de salariés qui gagnent moins de 1 600 € reçoivent environ 27,27 % de la masse. Les 6,25 % qui gagnent au moins 3 000 € en reçoivent environ 12,86 %. **La part de la masse salariale est supérieure à la part de l’effectif dans le haut de la distribution.**

Si tous les salariés recevaient le même montant, la part de masse cumulée au-dessous de chaque seuil coïnciderait avec la part de l’effectif. En portant en abscisse les cumuls d’effectif et en ordonnée les cumuls de masse, on obtient les points de la courbe de Lorenz aux bornes des classes. Leur écart à la diagonale mesure l’écart à la répartition égalitaire à ces seuils.

## Exercice 1 — Statistiques descriptives · Partie 2

**Rappel de cours.** Un couple d’observations donne un seul point et la covariance tient compte de cet appariement. Le point moyen du nuage a pour coordonnées $(\bar N,\bar W)$. La droite des moindres carrés passe par ce point. Comme on cherche à prédire un salaire à partir d’une durée, les écarts à minimiser sont mesurés verticalement.

### Q1

> [!INDICATION]
> Placez les durées d’études horizontalement. Pour chacune des cinq abscisses distinctes, reportez tous les salaires correspondants.

#### Solution

On place en abscisse $N$, le nombre d’années d’études après le baccalauréat, et en ordonnée $W$, le salaire mensuel net en euros. Les points à placer sont donnés par les ordonnées suivantes.

| Abscisse $N$ | Ordonnées $W$ (€) |
|---:|---|
| 0 | 850, 1 090 |
| 1 | 970, 1 345, 1 652 |
| 2 | 1 600, 1 778, 1 882 |
| 3 | 1 996, 2 214 |
| 4 | 2 445, 2 769, 3 158 |

Nuage de points. Les ordonnées sont placées à la centaine d’euros la plus proche dans le schéma.

```text
3200 │                                        ●
     │
3000 │
     │
2800 │                                        ●
     │
2600 │
     │
2400 │                                        ●
     │
2200 │                              ●
     │
2000 │                              ●
     │                    ●
1800 │                    ●
     │          ●
1600 │                    ●
     │
1400 │
     │          ●
1200 │
     │●
1000 │          ●
     │●
 800 │
     └┴─────────┴─────────┴─────────┴─────────┴
      0         1         2         3         4
```

**Le nuage présente une tendance croissante, approximativement linéaire**, avec plusieurs niveaux de salaire pour une même durée d’études.

Les points d’une même colonne montrent la variabilité à durée fixée. En parcourant les colonnes de gauche à droite, on voit le déplacement de leur niveau général. Ces deux lectures du nuage aident à décider si une droite est une approximation raisonnable.

### Q2

> [!INDICATION]
> Construisez les colonnes des deux variables, de leurs carrés et de leurs produits ligne à ligne.

> [!INDICATION]
> Utilisez les identités qui ramènent les variances et la covariance à des différences de moments.

#### Solution

Les cinq sommes calculées à partir des 13 couples sont les suivantes.

| Somme | Valeur |
|---|---:|
| $\sum_i W_i$ | 23 749 |
| $\sum_i N_i$ | 27 |
| $\sum_i W_i^2$ | 49 156 999 |
| $\sum_i N_i^2$ | 81 |
| $\sum_i W_iN_i$ | 60 605 |

Le produit d’une ligne associe le salaire d’un salarié à sa propre durée d’études. La ligne où le salarié gagne 1 778 € après deux ans contribue pour 3 556 à la somme des produits.

Les moyennes se calculent en divisant les deux premières sommes par 13. Pour les moments descriptifs, avec le même diviseur, on utilise

$$V(W)=\overline{W^2}-\bar W^2.$$

$$V(N)=\overline{N^2}-\bar N^2.$$

$$\operatorname{Cov}(W,N)=\overline{WN}-\bar W\bar N.$$

| Grandeur | Valeur exacte | Valeur approchée |
|---|---:|---:|
| $\bar W$ (€) | $23\,749/13$ | **1 826,85** |
| $\bar N$ (années) | $27/13$ | **2,0769** |
| $V(W)$ (€²) | $75\,025\,986/169$ | **443 940,75** |
| $V(N)$ (années²) | $324/169$ | **1,9172** |
| $\operatorname{Cov}(W,N)$ (€·année) | $146\,642/169$ | **867,70** |

Par exemple, la variance de la durée se calcule ainsi.

$$V(N)=\frac{81}{13}-\left(\frac{27}{13}\right)^2.$$

Le dénominateur des moments est 13 parce que l’on décrit les 13 observations fournies. Le facteur 169 dans les résultats exacts provient du produit de deux dénominateurs égaux à 13.

### Q3

> [!INDICATION]
> Divisez la covariance par le produit des deux écarts-types. Interprétez d’abord le signe, puis la proximité d’une des bornes de l’intervalle des corrélations.

#### Solution

Le coefficient de corrélation linéaire est

$$r=\frac{\operatorname{Cov}(W,N)}{\sqrt{V(W)V(N)}}.$$

$$r=\frac{146\,642}{\sqrt{75\,025\,986\cdot324}}.$$

$$\boxed{r\simeq0{,}9405.}$$

La corrélation linéaire est **forte et positive**. Les durées d’études plus longues sont associées à des salaires plus élevés dans le groupe observé.

Diviser par les deux écarts-types élimine les unités. Le coefficient reste le même si l’on exprime le salaire en centimes ou les études en mois. Pour un nuage dont tous les points seraient alignés sur une droite croissante, on obtiendrait $r=1$.

### Q4

> [!INDICATION]
> Décidez quelle grandeur doit être prédite. Pour la pente de la régression, utilisez la variance de la variable explicative.

> [!INDICATION]
> Une fois la pente trouvée, imposez le passage de la droite par le point moyen du nuage.

#### Solution

On ajuste le salaire $W$ en fonction de la durée $N$ par les moindres carrés. On note $b$ la pente et $a$ l’ordonnée à l’origine.

Pour une pente $b$ fixée, la somme des carrés est minimale quand la moyenne des résidus est nulle. On fixe donc $a=\bar W-b\bar N$. Le carré moyen des résidus s’écrit alors

$$L(b)=V(W)-2b\operatorname{Cov}(W,N)+b^2V(N).$$

Le coefficient de $b^2$ est positif. Le minimum est atteint lorsque $L'(b)=0$.

$$b=\frac{\operatorname{Cov}(W,N)}{V(N)}.$$

$$a=\bar W-b\bar N.$$

$$\boxed{\widehat W(n)=\frac{5\,321}{6}+\frac{73\,321}{162}n.}$$

Le salaire mensuel ajusté au niveau du baccalauréat est **886,83 €**. Pour une année supplémentaire après le baccalauréat, le salaire mensuel ajusté augmente de **452,60 €**.

### Q5

> [!INDICATION]
> Pour juger de la qualité de la droite, comparez la variance des salaires ajustés à celle des salaires observés.

> [!INDICATION]
> Remplacez la pente par le rapport obtenu à la question précédente et reconnaissez le carré d’un coefficient déjà calculé.

#### Solution

En régression linéaire simple avec constante, la variance des salaires ajustés est $b^2 V(N)$. Son rapport à la variance des salaires observés est le coefficient de détermination.

$$R^2=\frac{b^2V(N)}{V(W)}.$$

En remplaçant $b$ par son expression, on obtient $R^2=r^2$, d’où

$$\boxed{R^2\simeq0{,}8846.}$$

L’ajustement linéaire rend compte d’environ **88,46 % de la variance des salaires observés**.

Le résidu est l’écart entre un salaire observé et le salaire correspondant sur la droite. Sa covariance avec $N$ vaut $\operatorname{Cov}(W,N)-bV(N)$ et s’annule par le choix de $b$. Les variances de la part ajustée et du résidu s’additionnent donc pour donner $V(W)$. Il reste environ 11,54 % de variance dans les résidus.

### Q6

> [!INDICATION]
> Traduisez « bac+5 » en une abscisse et situez-la par rapport aux abscisses du nuage avant d’interpréter le résultat.

#### Solution

Au niveau bac+5, on évalue la droite en $n=5$.

$$\widehat W(5)=\frac{5\,321}{6}+5\frac{73\,321}{162}.$$

$$\boxed{\widehat W(5)\simeq3\,149{,}83\ \text{€ par mois}.}$$

Les durées d’études observées vont de 0 à 4 ans. Cette estimation constitue une extrapolation.

> [!PIEGE]
> Les observations renseignent la tendance entre 0 et 4 ans. Pour l’appliquer à 5 ans, on suppose que cette tendance se prolonge au-delà de la dernière durée observée.

## Exercice 2 — Analyse · Partie 1

**Rappel de cours.** L’élasticité rapporte une variation relative de la demande à une variation relative du prix, au voisinage d’un prix donné. Elle est sans unité. Une dérivée ordinaire mesure, elle, la variation de quantité par unité de prix.

### Q1

> [!INDICATION]
> Dérivez l’exponentielle, puis ramenez les variations du prix et de la demande à leurs valeurs initiales respectives.

#### Solution

Pour un prix $p>0$, la demande est positive et sa dérivée vaut

$$q'(p)=-\alpha e^{-\alpha p+2\beta}.$$

L’élasticité-prix de la demande se calcule par

$$\varepsilon(p)=\frac{p\,q'(p)}{q(p)}.$$

$$\boxed{\varepsilon(p)=-\alpha p.}$$

Une autre façon de calculer la dérivée relative $q'(p)/q(p)$ consiste à dériver le logarithme de $q(p)$. Ici, $\ln q(p)$ est affine en $p$. Le terme $2\beta$ règle le niveau de la demande et disparaît à la dérivation.

### Q2

> [!INDICATION]
> Lisez d’abord le signe de l’élasticité, puis comparez sa valeur absolue à 1. Pour la seconde sous-question, évaluez l’expression précédente au prix initial demandé.

#### Solution

**a) Interprétation**

Une hausse de prix de 1 % au voisinage du prix considéré s’accompagne d’une baisse d’environ 0,25 % de la quantité demandée. **La demande est localement inélastique**, car la valeur absolue de l’élasticité est inférieure à 1.

**b) Valeur du paramètre**

Au prix initial $p=5$, l’élasticité vérifie

$$-5\alpha=-\frac14.$$

$$\boxed{\alpha=\frac{1}{20}.}$$

> [!PIEGE]
> Le lien entre les pourcentages est une approximation locale. Avec le prix initial 5 et une hausse de 1 %, le rapport exact des quantités est $q(5{,}05)/q(5)$. Le modèle exponentiel donne $e^{-0{,}0025}$, ce qui correspond à une baisse d’environ 0,2497 %.

## Exercice 2 — Analyse · Partie 2

**Rappel de cours.** La productivité moyenne est la quantité produite par unité de facteur, $f(x)/x$. La productivité marginale $f'(x)$ mesure la variation de la production au voisinage de $x$. Les rendements globaux comparent deux niveaux de production à des échelles différentes et le critère local compare les deux productivités à une même échelle.

### Q1

> [!INDICATION]
> Fixez le multiplicateur demandé et comparez la production obtenue à celle que donnerait une augmentation exactement proportionnelle.

#### Solution

Avec $\delta=3$, l’inégalité devient

$$f(3x)<3f(x).$$

**Pour toute quantité initiale positive du facteur, tripler cette quantité conduit à une production inférieure au triple de la production initiale.**

En divisant le premier membre par $3x$ et le second par la même quantité positive, on obtient

$$\frac{f(3x)}{3x}<\frac{f(x)}{x}.$$

La productivité moyenne baisse dans cette comparaison entre les deux échelles.

### Q2

> [!INDICATION]
> Simplifiez la puissance composée avant de comparer les productions. Cherchez à éliminer le niveau initial du facteur.

> [!INDICATION]
> Pour une même base strictement supérieure à 1, comment compare-t-on deux puissances de cette base ?

#### Solution

Pour $x>0$, la fonction s’écrit $f(x)=x^{2\alpha}$. Pour $\delta>1$, le rapport vaut

$$\frac{f(\delta x)}{\delta f(x)}=\delta^{2\alpha-1}.$$

Cette puissance est strictement inférieure à 1 pour tout $\delta>1$ si et seulement si son exposant est strictement négatif. On obtient donc

$$\boxed{\alpha<\frac12.}$$

À $\alpha=1/2$, le rapport vaut 1 à toute échelle. L’inégalité imposée par l’énoncé est stricte, ce qui écarte cette borne. Pour établir la nécessité de la condition, le choix d’un seul multiplicateur strictement supérieur à 1, par exemple 2, suffit.

### Q3

> [!INDICATION]
> Établissez le signe de la dérivée sur les quantités positives du facteur.

> [!INDICATION]
> Pour la seconde condition, simplifiez la différence entre productivité marginale et productivité moyenne, puis croisez les intervalles obtenus.

#### Solution

Pour une quantité de facteur $x>0$, on dérive la fonction de production.

$$f'(x)=-3x^2+4x+4.$$

$$f'(x)=(2-x)(3x+2).$$

Le facteur $3x+2$ est positif. La productivité marginale est **strictement positive sur $]0,2[$**, nulle en $2$ et négative au-delà. La fonction est **strictement croissante sur $]0,2]$**.

Le critère local compare la productivité marginale $f'(x)$ à la productivité moyenne $f(x)/x$ au même point.

$$f'(x)-\frac{f(x)}{x}=2x(1-x).$$

Cette différence est strictement négative si et seulement si $x>1$ sur le domaine économique. Les **rendements localement décroissants avec productivité marginale strictement positive** correspondent donc à $1<x<2$. Au bord $x=2$ de l’intervalle de croissance, l’inégalité locale reste stricte et la productivité marginale est nulle.

> [!METHODE]
> Si l’on note $A(x)$ la productivité moyenne, la règle du quotient donne
>
> $$A'(x)=\frac{xf'(x)-f(x)}{x^2}.$$
>
> Pour $x>0$, le signe de cette dérivée est donc celui de $f'(x)-f(x)/x$. On peut ainsi reconnaître les rendements localement décroissants en étudiant directement la décroissance de $A$.

## Exercice 3

**Rappel de cours.** Une dérivée partielle se calcule en figeant une coordonnée, puis en dérivant la fonction d’une seule variable obtenue. Il faut d’abord étudier le domaine. À un point de sa frontière, on examine séparément les déplacements possibles dans chaque direction. Les extrema d’une fonction d’une variable se lisent dans les changements de signe de sa dérivée sur chaque intervalle de définition.

### Q1

> [!INDICATION]
> Repérez l’obstacle au domaine de définition. Pour les dérivées, isolez le polynôme élevé à la puissance $n$ et repérez dans quelle direction le dénominateur varie.

#### Solution

On prend $n$ entier. Le numérateur est alors défini sur tout le plan. Le dénominateur $1+x^3$ s’annule uniquement en $x=-1$, donc

$$\boxed{D_f=(\mathbb R\setminus\{-1\})\times\mathbb R.}$$

On pose $u=xy+5x^2+2y$. La dérivée partielle de $u$ selon $x$ vaut $y+10x$. Selon $y$, elle vaut $x+2$.

Le dénominateur a pour dérivée $3x^2$ selon $x$ et il est constant en $y$. Sur $D_f$, les règles du quotient et de la composition donnent

$$\boxed{\frac{\partial f}{\partial x}(x,y)=\frac{n u^{n-1}(y+10x)(1+x^3)-3x^2u^n}{(1+x^3)^2}.}$$

$$\boxed{\frac{\partial f}{\partial y}(x,y)=\frac{n u^{n-1}(x+2)}{1+x^3}.}$$

> [!PIEGE]
> Le domaine s’établit à partir de l’expression de départ. Une éventuelle annulation du numérateur au point où le dénominateur s’annule ne suffit pas à y définir le quotient. Pour $n=1$, le facteur $u^{n-1}$ dans les dérivées est le polynôme constant 1.

### Q2

> [!INDICATION]
> Étudiez le signe du quotient sous le radical, en distinguant le cas nul et la parité de l’exposant entier. Examinez séparément les points d’abscisse nulle.

> [!INDICATION]
> Lorsque $n=2$, simplifiez le radical en tenant compte du signe de $x$. Pour une abscisse nulle, revenez si nécessaire à un taux d’accroissement.

#### Solution

**a) Domaine de définition**

Pour $n$ entier naturel, le quotient sous le radical exige $y\ne0$ et $x^n/y^3\ge0$. Si $n=0$, la puissance est le polynôme constant 1 et il faut $y>0$.

Si $n$ est impair, la puissance et $x$ ont le même signe. L’expression sous la racine est donc positive ou nulle lorsque $xy\ge0$.

Si $n$ est pair strictement positif, le numérateur est strictement positif pour chaque $x\ne0$. Pour $x=0$, il est nul quelle que soit l’ordonnée autorisée.

| Valeur de $n$ | Domaine de $f$ |
|---|---|
| $n=0$ | $\mathbb R\times]0,+\infty[$ |
| $n$ impair | $\{(x,y)\in\mathbb R^2\mid y\ne0\text{ et }xy\ge0\}$ |
| $n$ pair strictement positif | $\bigl(\mathbb R\times]0,+\infty[\bigr)\cup\bigl(\{0\}\times]-\infty,0[\bigr)$ |

**b) Dérivées partielles pour $n=2$**

Sur le demi-plan $y>0$, le radical vaut $|x|/y^{3/2}$, donc $f(x,y)=x|x|/y^{3/2}$. La dérivée de $x|x|$ est $2|x|$, y compris en 0 puisque le taux d’accroissement en 0 vaut $|h|$ et tend vers 0.

$$\boxed{\frac{\partial f}{\partial x}(x,y)=\frac{2|x|}{y^{3/2}}.}$$

$$\boxed{\frac{\partial f}{\partial y}(x,y)=-\frac{3x|x|}{2y^{5/2}}.}$$

En un point $(0,y)$ avec $y<0$, la restriction verticale est constante et donne une dérivée selon $y$ égale à 0. À cette ordonnée, le domaine contient une seule abscisse, 0. Il n’y a donc pas de dérivée partielle selon $x$ en ces points.

> [!METHODE]
> À ordonnée positive, la simplification $\sqrt{x^2}=|x|$ préserve le signe de la fonction, qui suit le signe de $x$. En effet, les restrictions aux deux côtés de la verticale $x=0$ sont quadratiques. Leurs pentes tendent vers 0 à l’approche de cette verticale, ce que confirme le calcul du taux d’accroissement en 0.

### Q3

> [!INDICATION]
> Étudiez les signes des dérivées et testez leurs zéros comme candidats aux extrema.

> [!INDICATION]
> Pour la seconde fonction, dressez les variations séparément de chaque côté de la valeur exclue, puis comparez les comportements aux bornes du domaine.

#### Solution

**Première fonction**

Pour $x<3$, on obtient

$$f'(x)=4-\frac{15}{2\sqrt{9-3x}}.$$

Cette dérivée s’annule lorsque $\sqrt{9-3x}=15/8$, soit en $x=117/64$. Elle est positive avant ce point puis négative jusqu’à 3. La fonction admet donc un **maximum global atteint en $117/64$**.

$$\boxed{f(117/64)=\frac{267}{16}.}$$

Quand $x$ tend vers $-\infty$, le terme $4x$ domine le terme en racine. La fonction tend vers $-\infty$ et **n’admet aucun minimum**.

**Seconde fonction**

Pour $g(x)=x^2/(3-x)$, avec $x\ne3$, on a

$$g'(x)=\frac{x(6-x)}{(3-x)^2}.$$

Sur $]-\infty,3[$, la dérivée est négative jusqu’à 0, puis positive. On a donc un **minimum local en $0$**.

$$\boxed{g(0)=0.}$$

Sur $]3,+\infty[$, la dérivée est positive jusqu’à 6, puis négative. On a donc un **maximum local en $6$**.

$$\boxed{g(6)=-12.}$$

Ces extrema sont globaux sur leurs composantes respectives. Au voisinage de 3, les limites sont $+\infty$ à gauche et $-\infty$ à droite. **Il n’existe aucun extremum global sur $\mathbb R\setminus\{3\}$.**

Avec $s=\sqrt{9-3x}$, la première fonction s’écrit sous une autre forme.

$$f(x)=\frac{267}{16}-\frac43\left(s-\frac{15}{8}\right)^2.$$

Comme $s$ parcourt $]0,+\infty[$, le carré s’annule pour une abscisse du domaine et devient arbitrairement grand. Cela redonne le maximum global et l’absence de minimum. Pour la seconde fonction, la séparation des deux branches explique comment des extrema sur chacune d’elles coexistent avec une fonction non bornée sur l’ensemble du domaine.

## Exercice 4 — Probabilités

**Rappel de cours.** Dans un tirage uniforme sans remise, toutes les permutations des boules distinguées ont la même probabilité. On peut choisir une description plus courte des résultats, par exemple les places occupées par une couleur, à condition que chaque résultat retenu corresponde au même nombre de permutations.

### Q1

> [!INDICATION]
> Imaginez le tirage complet des six boules et décrivez-le en choisissant les positions des deux blanches.

> [!INDICATION]
> Pour chaque rang d’arrêt possible, distinguez la couleur qui s’épuise. Reliez ensuite l’identité du gagnant à la parité du rang.

#### Solution

On considère l’ordre complet qu’auraient les six boules si les tirages se poursuivaient après l’arrêt. Si l’on distingue les six boules, tous les ordres sont équiprobables et chaque paire de positions des blanches correspond au même nombre d’ordres. Il y a donc $\binom{6}{2}=15$ paires équiprobables. Il faut au moins deux tirages pour épuiser une couleur. Après cinq tirages, il ne reste qu’une boule. Le rang $X$ est donc compris entre 2 et 5.

Pour que la deuxième blanche sorte au rang $k$ avant l’épuisement des rouges, on la place au rang $k$ et on choisit le rang de la première parmi les $k-1$ précédents. Pour $k$ de 2 à 5, il reste alors au moins une rouge après le rang $k$. Lorsque les rouges s’épuisent au rang 4, les blanches occupent les rangs 5 et 6. Si les rouges s’épuisent au rang 5, une blanche est au rang 6 et l’autre occupe l’un des quatre premiers rangs.

| $k$ | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|
| Placements où les blanches s’épuisent au rang $k$ | 1 | 2 | 3 | 4 |
| Placements où les rouges s’épuisent au rang $k$ | 0 | 0 | 1 | 4 |
| **$\mathbb P(X=k)$** | **$1/15$** | **$2/15$** | **$4/15$** | **$8/15$** |

Le premier joueur joue aux rangs impairs. Ses deux rangs gagnants sont donc 3 et 5.

$$\boxed{\mathbb P(\text{victoire du premier joueur})=\frac23.}$$

Le second joueur gagne avec la probabilité complémentaire $1/3$. **Il est préférable de jouer en premier.**

> [!METHODE]
> Pour vérifier la dernière colonne, regardez les quatre premiers rangs. Il faut que les deux couleurs soient encore présentes dans l’urne après ces tirages. Les quatre boules tirées contiennent alors exactement une blanche. On choisit sa position parmi les quatre premières et celle de l’autre blanche parmi les deux dernières, ce qui donne huit placements. Le cinquième tirage épuise ensuite l’une des deux couleurs.

## Bilan

- **Données groupées.** Repérez ce qui se lit directement dans les effectifs par classes. Les centres servent à estimer les moments et les masses. La répartition uniforme dans une classe sert à tracer le cumul et à interpoler un quantile. Pour tracer l’histogramme, vérifiez les aires quand les classes ont des amplitudes différentes.
- **Régression.** Le choix de la variable à prédire commande le sens de l’ajustement. Contrôlez le passage par le point moyen, exprimez la pente dans les unités du problème et situez la prédiction par rapport à l’étendue des observations.
- **Analyse.** Dans une formule d’élasticité, identifiez les deux variations relatives. Pour une fonction de production d’un seul facteur, exprimez le critère local avec la productivité moyenne. Dans les calculs de dérivées partielles et d’extrema, étudiez le domaine avant de dériver et examinez ses frontières.
- **Tirages sans remise.** Une loi de rang d’arrêt peut se calculer en prolongeant fictivement les tirages. Comptez alors des ordres complets équiprobables ou des configurations de positions de même poids. Ici, la règle du jeu associe le rang d’arrêt à l’un des joueurs par sa parité.
