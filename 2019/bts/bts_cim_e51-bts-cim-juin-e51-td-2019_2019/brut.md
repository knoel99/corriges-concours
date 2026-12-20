# BTS CIM — e51 bts cim juin — e51 td 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4110bc424579a066bec2ec47ab747441bc6b529d#diff-59b121816f5f139cf62f9c5358b30a5749a9d3738f5bc91ac3635ad9ff12ae60) |

## Présentation du sujet

Sous-épreuve E51 « Conception détaillée – Pré-industrialisation » du BTS Conception et industrialisation en microtechniques, session 2019 (code 19-CDE5PI-ME1, durée 4 h, coefficient 2). Le support d'étude est le canon à billes d'un minidrone, accessoire qui se fixe sur le drone par emboîtement.

Le travail demandé compte **19 questions**, réparties en sept parties et deux problématiques :

- **Problématique du support** (parties 1 à 5). Le support A du canon est aujourd'hui injecté à l'unité avec ses quatre plots de connectique surmoulés. On étudie son injection sans les plots dans un moule à huit empreintes, les plots étant posés avant le soudage de la carte électronique : mise en grappe et coût (partie 1), comparaison économique (partie 2), choix de la presse (partie 3), position du seuil d'injection (partie 4), logement du nouveau plot, éjection tubulaire et fabrication d'une broche du moule (partie 5).
- **Problématique de la lame ressort** (parties 6 et 7). Choix du matériau, puis angle de cambrage compte tenu du retour élastique.

**Sources et limites.** Le travail demandé ne porte que quelques valeurs (8 mm entre pièces, grappe de 8 pièces, cambrage à 97°) : les autres valeurs viennent du dossier technique de la session (DT1 à DT12). Les documents réponses DR1 à DR8 sont des feuilles de tracé : les dessins demandés sont décrits (construction, cotes, croquis de principe hors échelle). Deux valeurs se relèvent sur des tracés à l'échelle et sont reprises de la proposition officielle de corrigé : la distance de 11,5 mm entre empreintes (Q1.2) et les longueurs des éjecteurs (Q5.2).

## Problématique du support

Le support est actuellement surmoulé à l'unité avec ses plots, puis assemblé par soudage avec la carte électronique. On envisage de l'injecter sans les plots et d'ajouter ceux-ci avant le soudage de la carte. Il faut s'assurer que cette solution est économiquement valable, puis préparer son industrialisation.

## 1 — Estimer le coût de production du support

### Q1.1

#### Solution

La mise en grappe est circulaire : les huit empreintes sont réparties régulièrement autour de la carotte centrale. Le pas angulaire vaut

$$\theta = \frac{360^\circ}{8}$$

soit **45°** entre deux empreintes voisines.

Tracé sur le DR1 :

1. mener par le centre de la carotte huit axes décalés de 45° ;
2. reproduire sur chaque axe le système d'alimentation déjà dessiné (canal, puis seuil), à l'identique ;
3. reproduire au bout de chaque seuil le contour extérieur de l'empreinte déjà dessiné : un rectangle de 16 mm dans le sens radial sur 24 mm, le seuil arrivant au milieu du grand côté tourné vers la carotte.

```text
                      [3]
            [4]        |        [2]
               \       |       /
                 \     |     /
                   \   |   /
       [5] ----------- O ----------- [1]
                   /   |   \
                 /     |     \
               /       |       \
            [6]        |        [8]
                      [7]

 O : carotte     traits : canal + seuil     [k] : empreinte 16 x 24
```

Croquis de principe hors échelle : chaque empreinte tourne avec sa branche et présente son grand côté à la carotte. Les huit branches ont la même longueur et la même section : la grappe est équilibrée, les huit empreintes se remplissent en même temps.

### Q1.2

#### Solution

La plus petite distance entre deux pièces voisines sépare leurs deux coins intérieurs en regard, c'est-à-dire les coins les plus proches de la carotte. Mesurée sur le tracé à l'échelle, elle vaut 11,5 mm.

Contrôle par le calcul. Deux empreintes voisines sont symétriques par rapport à la bissectrice de leurs axes, inclinée de 22,5° sur chacun d'eux. La distance cherchée est le double de la distance du coin à cette bissectrice :

$$e = 2\,(d \sin 22{,}5^\circ - a \cos 22{,}5^\circ)$$

où $d$ est la distance de l'axe de la carotte à la face intérieure de l'empreinte et $a$ la demi-largeur de l'empreinte, soit 12 mm. La cote de 11,5 mm correspond à une face intérieure située à 44 mm de l'axe :

$$e = 2\,(44 \times 0{,}3827 - 12 \times 0{,}9239)$$

$$\boxed{e \approx 11{,}5\ \text{mm}}$$

Comme 11,5 mm est supérieur aux 8 mm exigés, **la mise en grappe de huit pièces est validée**, avec une marge de 3,5 mm.

### Q1.3

#### Solution

Données (DT3 et DT4) : ABS de masse volumique 1 050 kg/m³, soit 1,05 g/cm³, à 2 000 € la tonne ; lot mensuel de 8 000 pièces ; cycle d'injection de 12 s pour une grappe ; presse à 60 €/h ; pose des quatre plots en 10 s à 40 €/h ; entretien du moule de 2 h à 40 €/h à chaque démontage.

| Ligne du DR2 | Calcul | Résultat |
|---|---|---|
| Nombre de pièces par grappe | donnée | 8 |
| Masse d'une pièce | donnée | 0,8 g |
| Masse du système d'alimentation | (3 000 + 8 × 450) mm³ = 6,6 cm³, puis 6,6 × 1,05 | 6,93 g |
| Masse injectée par grappe | 6,93 + 8 × 0,8 | 13,33 g |
| Masse injectée pour obtenir une pièce | 13,33 / 8 | 1,666 g |
| Coût matière par pièce | 1,666 × 2 000 / 1 000 000 | 0,0033 € |
| Nombre de cycles par lot | 8 000 / 8 | 1 000 |
| Temps machine d'injection par lot | 1 000 × 12 / 3 600 | 3,33 h |
| Temps de montage, réglage et démontage par lot | donnée | 1 h |
| Temps total machine par lot | 3,33 + 1 | 4,33 h |
| Coût machine par lot | 4,33 × 60 | 260 € |
| Coût machine par pièce | 260 / 8 000 | 0,0325 € |
| Pose manuelle des quatre plots, par pièce | 40 × 10 / 3 600 | 0,1111 € |
| Entretien du moule par lot | 2 × 40 | 80 € |
| Entretien du moule par pièce | 80 / 8 000 | 0,0100 € |

Le coût de réalisation d'un support est la somme des quatre postes :

$$c = c_{\text{matière}} + c_{\text{machine}} + c_{\text{plots}} + c_{\text{entretien}}$$

$$c = 0{,}0033 + 0{,}0325 + 0{,}1111 + 0{,}0100$$

$$\boxed{c \approx 0{,}157\ \text{euro par support}}$$

Ce coût s'entend hors achat du moule (5 000 €), pris en compte dans la partie 2. Il se compare aux 0,50 € du support actuel. La pose manuelle des plots en représente 71 %.

## 2 — Valider la solution pour la production des supports

### Q2.1

#### Solution

Soit $N$ le nombre de supports produits et $C$ le coût total en euros.

Production actuelle : le moule est amorti, il ne reste que le coût de 0,50 € par pièce.

$$\boxed{C_1(N) = 0{,}50\,N}$$

Production envisagée : il faut acheter le moule (5 000 €), puis chaque support coûte 0,157 €.

$$\boxed{C_2(N) = 5\,000 + 0{,}157\,N}$$

Les applications numériques qui suivent gardent la valeur non arrondie de 0,15694 €. Pour un lot de huit pièces, c'est-à-dire une grappe, le terme proportionnel vaut 4,00 € dans le premier cas et 1,26 € dans le second : avec $n$ grappes, les équations s'écrivent 4,00 n et 5 000 + 1,26 n.

### Q2.2

#### Solution

Les deux coûts sont des droites. Échelles du DR3 : 1 cm pour 1 000 pièces en abscisse, 1 cm pour 1 000 € en ordonnée.

| Nombre de pièces | 0 | 10 000 | 16 000 | 20 000 |
|---|---|---|---|---|
| Production actuelle, en € | 0 | 5 000 | 8 000 | 10 000 |
| Production envisagée, en € | 5 000 | 6 569 | 7 511 | 8 139 |

- La droite de la production actuelle passe par l'origine et par le point (20 000 ; 10 000).
- La droite de la production envisagée part de 5 000 € sur l'axe des ordonnées et passe par le point (20 000 ; 8 139).
- Elles se coupent au voisinage de 14 600 pièces et de 7 300 €. À gauche de ce point, la production actuelle est la moins chère ; à droite, c'est la production envisagée.

### Q2.3

#### Solution

Le seuil de rentabilité est l'abscisse du point d'intersection des deux droites :

$$0{,}50\,N_0 = 5\,000 + 0{,}15694\,N_0$$

$$N_0 = \frac{5\,000}{0{,}50 - 0{,}15694}$$

$$\boxed{N_0 \approx 14\,575\ \text{pièces}}$$

La production est de 8 000 pièces par mois (DT3). Le retour sur investissement vaut donc

$$t_0 = \frac{14\,575}{8\,000}$$

$$\boxed{t_0 \approx 1{,}8\ \text{mois}}$$

L'investissement est récupéré au cours du deuxième lot mensuel.

### Q2.4

#### Solution

Le retour sur investissement, 1,8 mois, est très inférieur aux 6 mois maximum imposés (DT3). Dès la fin du deuxième lot (16 000 pièces), la solution envisagée a coûté 7 511 € contre 8 000 € pour la solution actuelle. Sur la série de 100 000 pièces, l'économie atteint

$$G = 100\,000 \times (0{,}50 - 0{,}15694) - 5\,000$$

soit environ 29 300 €. **La solution envisagée est validée économiquement** : injection du support sans plots par grappe de huit, puis pose des plots avant le soudage de la carte.

## 3 — Choisir un moyen de production

### Q3.1

#### Solution

Surface projetée de la grappe sur le plan de joint (DT4) :

$$S = S_{\text{carotte}} + 8\,(S_{\text{canal+seuil}} + S_{\text{pièce}})$$

$$S = 450 + 8 \times (150 + 358)$$

$$S = 4\,514\ \text{mm}^2$$

soit 45,14 cm². La pression d'injection de l'ABS est de 1 000 bar, soit 100 N/mm². L'effort qui tend à ouvrir le moule vaut

$$F = p \times S$$

$$F = 100 \times 4\,514$$

$$\boxed{F = 451\,400\ \text{N}}$$

soit 451,4 kN ou 45 140 daN. **L'effort de verrouillage à appliquer sur le moule doit être supérieur à 451 kN** (environ 46 tonnes).

### Q3.2

#### Solution

Volume de matière à injecter pour une grappe (DT4, support modifié) :

$$V = V_{\text{carotte}} + 8\,(V_{\text{canal+seuil}} + V_{\text{pièce}})$$

$$V = 3\,000 + 8 \times (450 + 773)$$

$$\boxed{V = 12\,784\ \text{mm}^3}$$

soit 12,8 cm³.

Tableau de choix de la presse (DR4), avec les caractéristiques du DT4 :

| Critère | DEMAG 500 | ARBURG 170S | BABYPLAST 6/12 |
|---|---|---|---|
| Force de verrouillage constructeur | 1 500 kN, soit 150 000 daN | 150 kN, soit 15 000 daN | 62 kN, soit 6 200 daN |
| Force de verrouillage calculée | 45 140 daN | 45 140 daN | 45 140 daN |
| Verrouillage suffisant | oui | non | non |
| Volume injectable constructeur | 231 cm³ | 15 cm³ | 15 cm³ |
| Volume calculé d'une grappe | 12,8 cm³ | 12,8 cm³ | 12,8 cm³ |
| Volume suffisant | oui | oui | oui |
| Pression maximale d'injection | 1 855 bar | 2 000 bar | 1 100 bar |
| Pression suffisante (1 000 bar) | oui | oui | oui |

### Q3.3

#### Solution

Le volume de la grappe (12,8 cm³) est inférieur au volume injectable des trois presses, et la pression de 1 000 bar est disponible sur les trois. Le critère décisif est le verrouillage : il faut 451 kN, or l'ARBURG 170S n'offre que 150 kN et la BABYPLAST 6/12 que 62 kN.

**On retient la DEMAG 500** (1 500 kN, 231 cm³, 1 855 bar) : c'est la seule presse qui satisfait à la fois le volume, la pression et l'effort de verrouillage.

## 4 — Exploiter les données rhéologiques du support

### Q4.1

#### Solution

Valeurs lues sur les échelles des simulations. La position 1 est le point d'injection latéral en bout de pièce, la position 2 le point d'injection latéral au milieu de la pièce.

| Critère | Position 1 | Position 2 | Sens favorable |
|---|---|---|---|
| Pertes de charge maximales (DT5) | 316,4 bar | 261,1 bar | la plus faible |
| Gaine libre (DT6) | de 0 à 1,917 mm | de 0,276 à 1,405 mm | la plus grande |
| Temps avant éjection maximal (DT7) | 9,342 s | 5,358 s | le plus court |

- Pertes de charge : moins il en faut pour remplir l'empreinte, moins la presse est sollicitée. Point à la position 2.
- Temps avant éjection : plus il est court, plus le cycle est court. Point à la position 2.
- Gaine libre : c'est l'épaisseur de matière encore fluide en fin de remplissage ; plus elle est grande, mieux la pression de maintien se transmet. La position 1 conserve la veine la plus épaisse (1,917 mm contre 1,405 mm). Point à la position 1.

Tableau du DR5 (1 = solution à retenir, 0 = solution à ne pas retenir) :

| Position du seuil | Pertes de charge | Temps avant éjection | Gaine libre | Total |
|---|---|---|---|---|
| 1 | 0 | 0 | 1 | **1** |
| 2 | 1 | 1 | 0 | **2** |

Remarque : si l'on comparait les minima de gaine libre (0 mm contre 0,276 mm), le point irait à la position 2. Le choix de la question suivante n'en dépend pas.

### Q4.2

#### Solution

**On retient la position 2**, seuil latéral au milieu de la pièce : elle l'emporte sur deux critères sur trois.

- La perte de charge maximale passe de 316,4 à 261,1 bar, soit 55 bar de moins (environ 17 %).
- Le temps avant éjection passe de 9,3 à 5,4 s, soit 4 s de moins (environ 43 %), ce qui raccourcit directement le cycle.
- Le critère perdu reste acceptable : la gaine libre ne descend pas en dessous de 0,276 mm, aucune zone n'est entièrement figée en fin de remplissage.

## 5 — Choisir une solution d'injection plastique

### Q5.1

#### Solution

Le nouveau plot (DT3) comporte, de la tête vers la queue : une tête fendue Ø1,89 haute de 2,20 (fentes de 0,20), une collerette Ø2,90 épaisse de 0,25, une embase Ø2,40 haute de 0,75 qui se raccorde à la queue, et une queue à souder Ø0,60 (cote 1,70).

Le plot n'étant plus surmoulé, le support modifié lui offre un logement étagé débouchant, venu de moulage. Le plot s'y monte par le côté emboîtement, queue en avant.

| Élément du plot | Cotes du plot | Forme du support | Jeu |
|---|---|---|---|
| Tête fendue | Ø1,89, hauteur 2,20 | libre dans le puits | sans objet |
| Collerette | Ø2,90, épaisseur 0,25 | puits Ø3,50, appui sur le fond du puits | A = 0,30 au rayon |
| Embase | Ø2,40, hauteur 0,75 | trou Ø2,50 dans le fond | 0,05 au rayon |
| Queue | Ø0,60 | sort côté carte et traverse la carte | soudée |

```text
                  ███   ███                   tête fendue Ø1,89
                  ███   ███
  ░░░░░░░░░░░░    ███   ███    ░░░░░░░░░░░░   puits Ø3,50
  ░░░░░░░░░░░░    ███   ███    ░░░░░░░░░░░░
  ░░░░░░░░░░░░ ███████████████ ░░░░░░░░░░░░   collerette Ø2,90 : jeu radial A = 0,30
  ░░░░░░░░░░░░░░ ███████████ ░░░░░░░░░░░░░░   embase Ø2,40 dans un trou Ø2,50
  ░░░░░░░░░░░░░░   ███████   ░░░░░░░░░░░░░░
  ░░░░░░░░░░░░░░     ███     ░░░░░░░░░░░░░░   retrait J de l'embase
  ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒ ███ ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒   carte en appui sur le support
                     ███                      queue Ø0,60 à souder

  ░ support (ABS)     █ plot     ▒ carte électronique
```

Coupe de principe hors échelle, jeux exagérés. Jeux fonctionnels à localiser sur le dessin :

- **jeu radial A = 0,30 mm** entre la collerette et le puits. Il est choisi pour que le puits soit moulé par une broche du catalogue :

$$D_{\text{puits}} = 2{,}90 + 2 \times 0{,}30$$

$$\boxed{D_{\text{puits}} = 3{,}50\ \text{mm}}$$

- **jeu de centrage d'au plus 0,1 mm** entre l'embase Ø2,40 et son trou (trou Ø2,50, soit 0,05 mm au rayon). C'est lui qui positionne le plot et présente la queue en face du trou de la carte ;
- **jeu axial J positif** entre l'extrémité de l'embase et le plan d'appui de la carte : la carte électronique doit porter sur le support, pas sur les plots. L'épaisseur du fond sous la collerette vaut donc 0,75 + J.

Tracé à l'échelle : chaque cote est multipliée par l'échelle imprimée sur le DR6 (par exemple 10:1 : la collerette Ø2,90 se dessine alors sur 29 mm).

### Q5.2

#### Solution

La broche moule le puits de Ø3,50 : son diamètre est D = 3,5 mm. L'éjecteur tubulaire coulisse sur cette broche : son diamètre intérieur est le même, D = 3,5 mm. Lecture du catalogue (DT8 et DT9) :

| Élément | Série | Caractéristiques pour D = 3,5 | Référence |
|---|---|---|---|
| Broche (éjecteur nitruré à tête cylindrique) | 628 | tête Ø7 × 3, corps Ø3,5 g6 | **628 - 3,5 - 160** |
| Éjecteur tubulaire nitruré rodé | 626 | tête Ø12 × 5, diamètre extérieur 6 g6, alésage Ø3,5 H5 rodé sur 45 mm | **626 - 3,5 - 100** |

Il en faut quatre de chaque, un ensemble par passage de plot. Les longueurs se relèvent sur la coupe du moule (DR7) : on prend la longueur de catalogue immédiatement supérieure au besoin, puis on recoupe à la cote. Les longueurs de 160 mm (broche ancrée dans la semelle) et de 100 mm (tube ancré dans la batterie d'éjection) sont celles de la proposition officielle.

### Q5.3

#### Solution

Principe : la broche est fixe, le tube est mobile avec la batterie d'éjection.

```text
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█████████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   semelle : tête de la broche en lamage
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓█████▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   semelle : corps de la broche
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ █████ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   contre-plaque d'éjection : passage avec jeu
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒█████▒▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓   plaque porte-éjecteurs : tête du tube
                  ▒▒█████▒▒                   course d'éjection
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ ▒▒█████▒▒ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   plaque d'appui : passage avec jeu
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒█████▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   empreinte mobile : tube guidé, affleurant
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░█████░░▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   puits du plot moulé par la broche
  ░░░░░░░░░░░░░░░░░░░███░░░░░░░░░░░░░░░░░░░   fond du support : téton de la broche
  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓   empreinte fixe : appui du téton

  ▓ acier du moule     ▒ éjecteur tubulaire     █ broche     ░ support (ABS)
```

Coupe de principe hors échelle, moule fermé, suivant l'axe d'un plot.

**Détail C (échelle 2:1) : ancrage des têtes.**

- Broche 628 : tête Ø7 × 3 logée dans un lamage de la semelle du côté mobile (par exemple Ø7,5, profondeur 3) et immobilisée en translation. Le corps traverse la batterie d'éjection par des trous de passage avec jeu (par exemple Ø4).
- Tube 626 : tête Ø12 × 5 logée dans un lamage de la plaque porte-éjecteurs (par exemple Ø12,5, profondeur 5), fermé par la contre-plaque d'éjection. Le corps Ø6 traverse la plaque d'appui avec jeu (par exemple Ø6,5).

**Détail D (échelle 5:1) : extrémité côté empreinte.**

- Le tube est guidé dans l'empreinte mobile (Ø6 H7/g6). Sa face avant affleure la surface moulante : elle moule la face annulaire qui entoure le puits.
- La broche, guidée par l'alésage rodé du tube (Ø3,5 H5/g6), dépasse du tube de la profondeur du puits : elle moule l'alésage Ø3,50 et la face d'appui de la collerette.
- L'extrémité de la broche est reprise en téton Ø2,50 sur l'épaisseur du fond : ce téton moule le trou de l'embase et vient en appui sur l'empreinte fixe, ce qui rend le trou débouchant.

Fonctionnement : à l'ouverture, le support reste sur la partie mobile. La batterie avance, les quatre tubes poussent sur la matière autour des puits et dégagent le support des broches, qui restent immobiles. Au recul de la batterie, la face avant des tubes revient à l'affleurement.

### Q5.4

#### Solution

La broche (DT10) est un cylindre Ø5,21 long de 27,50, prolongé par un bout Ø4,25 long de 2,50. Elle porte une rainure de forme, de profil défini par les détails B et C (rayon R1,30, angles rentrants au rayon admissible de 0,25). Cette rainure part de l'extrémité et s'arrête à 3,50 de l'épaulement, donc à 6,00 de l'extrémité.

Analyse. La rainure est borgne, étroite, profonde et à angles vifs : une fraise de rayon 0,25 ne peut pas travailler à 6 mm de profondeur, et l'électro-érosion par enfonçage n'est pas disponible. L'électro-érosion à fil sait découper ce profil, le rayon laissé par le fil (de l'ordre de 0,15 mm) restant inférieur au rayon admissible de 0,25 ; mais elle ne réalise que des découpes débouchantes.

**On réalise donc la broche en deux éléments** : un corps cylindrique 1, dans lequel la rainure est découpée au fil sur toute la longueur, et un insert prismatique 2 qui rebouche la découpe à l'arrière. La face avant de l'insert constitue le fond de la rainure. Longueur de l'insert, affleurant la face arrière du corps :

$$H = 27{,}50 - 3{,}50$$

$$\boxed{H = 24{,}00\ \text{mm}}$$

| N° | Opération | Machine | Pièce en début d'opération | Pièce en fin d'opération |
|---|---|---|---|---|
| 1 | Tournage du corps 1 | Tour | Barreau d'acier à outils Ø6 | Cylindre Ø5,21 × 27,50 avec bout Ø4,25 × 2,50, faces dressées, longueur totale 30,00 |
| 2 | Découpe de la rainure dans le corps 1 | Électro-érosion à fil, fil parallèle à l'axe de la broche | Cylindre épaulé plein | Corps ouvert sur toute sa longueur au profil des détails B et C (section en « C ») |
| 3 | Mise à longueur de l'insert 2 | Fraiseuse | Bloc brut prismatique | Bloc à deux faces parallèles distantes de 24,00 |
| 4 | Contournage de l'insert 2 | Électro-érosion à fil | Bloc de hauteur 24,00 | Prisme au profil complémentaire de la découpe, ajusté sans jeu dans le corps |
| 5 | Assemblage | Établi et perceuse | Corps 1 et insert 2 séparés | Insert emmanché, affleurant l'arrière du corps, arrêté par une goupille transversale |
| 6 | Contrôle | Projecteur de profil | Broche assemblée | Profondeur de rainure 6,00 et rayons d'angle au plus égaux à 0,25 vérifiés |

Croquis (à refaire à main levée sur la copie) :

```text
Op. 1 - tour : corps 1 tourné, vue de côté

        ┌─────────────────────────────┐
   ┌────┤                             │
   │                                  │
   └────┤                             │
        └─────────────────────────────┘
   │2,50│            27,50            │

Op. 2 - fil : corps 1 avant et après découpe, vue en bout

      ██████               ██████
    ██████████           ██████████
    ██████████     →     ███
    ██████████           ██████████
      ██████               ██████

Op. 5 - assemblage : insert 2 goupillé dans le corps 1, coupe

        ┌─────────────────────────────┐
   ┌────┤                             │
   ├────┴──────┬──────────────────────┤
     rainure   │      insert 2     o  │
   ├────┬──────┴──────────────────────┤
   └────┤                             │
        └─────────────────────────────┘
        │ 3,50 │        24,00         │      o : goupille
```

Croquis des opérations 3, 4 et 6 (début et fin, à refaire sur la copie) :

```text
Op. 3 - fraisage de l'insert 2, vue de côté
  début : bloc brut
  ┌──────────────────────────────┐
  │                              │
  └──────────────────────────────┘
  fin : bloc à deux faces parallèles, H = 24,00
  ┌──────────────┐
  │              │
  └──────────────┘

Op. 4 - contournage au fil de l'insert 2, vue en bout
  début : bloc de section rectangulaire
  ┌──────────────┐
  │              │
  └──────────────┘
  fin : prisme au profil complémentaire de la découpe, sans jeu
  ┌──────────────┐
  │ ░░░░░░░░░░░░ │
  └──────────────┘

Op. 6 - contrôle au projecteur de profil, broche assemblée, vue de côté
  début : broche assemblée
  ═════════════════════════════════════
  fin : rainure contrôlée, profondeur 6,00 depuis l'extrémité
  ═════════════════════════════════════
  ├──────┤ 6,00
```

Variantes. Si la rainure traverse le corps de part en part, celui-ci est remplacé par deux demi-coquilles découpées au fil, et la broche comporte trois éléments goupillés. La zone de matière laissée par le rayon du fil dans les angles est admise par le dessin de définition ; à défaut, on la supprime par une reprise locale.

## Problématique de la lame ressort

La lame ressort doit répondre à deux critères essentiels du cahier des charges : sa durée de vie en utilisation et sa conformité au dessin de définition.

## 6 — Choisir un matériau

### Q6.1

#### Solution

Exigences (DT12) : limite élastique d'au moins 500 MPa et limite de fatigue d'au moins 200 MPa, pour un matériau non oxydable.

Sur le diagramme, on trace la verticale d'abscisse 200 MPa (limite de fatigue) et l'horizontale d'ordonnée 500 MPa (limite élastique). La zone admissible est le quart de plan situé à droite de la première et au-dessus de la seconde.

- Aucun des domaines des alliages d'aluminium, de magnésium et de zinc n'entre dans cette zone : il leur manque la limite de fatigue, la limite élastique, ou les deux.
- Les laitons et les bronzes en atteignent au mieux le coin (environ 200 MPa et 500 MPa), sans aucune marge.
- Le domaine des aciers inoxydables la recouvre largement : limite de fatigue jusqu'à 700 MPa environ, limite élastique jusqu'à 1 000 MPa environ.

**On choisit un acier inoxydable**, dans un état écroui garantissant au moins 500 MPa de limite élastique. Justification : c'est la seule famille du diagramme qui satisfait les deux critères avec une marge, donc la tenue de la lame à la déformation permanente (limite élastique) et sa durée de vie sous flexions répétées (limite de fatigue). Ce choix est cohérent avec le tableau de retour élastique du DT11, qui prévoit les aciers inoxydables en tôle mince.

## 7 — Concevoir un poste de cambrage

### Q7.1

#### Solution

La lame a une épaisseur de 0,20 mm et tous les rayons de cambrage valent 0,2 mm (DT11) : le rayon intérieur est égal à une fois l'épaisseur. Pour un acier inoxydable d'épaisseur inférieure à 0,8 mm et un rayon au plus égal à une fois l'épaisseur, le tableau du DT11 donne une correction de 3,5°.

Le retour élastique rouvre le pli après cambrage : l'outil doit former un angle plus fermé que l'angle recherché. Avec les notations du DT11 (angle recherché α, correction β) :

$$\alpha_{\text{outil}} = \alpha - \beta$$

$$\alpha_{\text{outil}} = 97^\circ - 3{,}5^\circ$$

$$\boxed{\alpha_{\text{outil}} = 93{,}5^\circ}$$

### Q7.2

#### Solution

Sur le DR8, on porte une cote angulaire de **93,5°** entre les deux faces actives de la matrice qui forment le pli : la face plane et le flanc incliné. L'arc de cote est centré sur l'arête d'intersection de ces deux faces.

```text
              ┌─────────────────────   face plane de la matrice
              │  93,5°
             │
             │    flanc de la matrice, incliné de 3,5° au-delà de la perpendiculaire
            │
```

Croquis de principe hors échelle. Après retrait du poinçon, la lame s'ouvre de 3,5° et prend l'angle de 97° du dessin de définition.

## Bilan

- **Grappe** : huit empreintes à 45° autour de la carotte ; 11,5 mm entre pièces voisines pour 8 mm exigés.
- **Coût** : 0,157 € par support hors moule, dont 0,111 € de pose manuelle des plots, contre 0,50 € aujourd'hui.
- **Rentabilité** : coûts 0,50 N et 5 000 + 0,157 N ; seuil à 14 575 pièces environ ; retour sur investissement de 1,8 mois pour 6 mois admis ; solution validée.
- **Presse** : surface projetée 4 514 mm², verrouillage supérieur à 451 kN, volume de grappe 12,8 cm³ ; seule la DEMAG 500 convient.
- **Seuil** : position 2 (au milieu de la pièce), meilleure en pertes de charge et en temps avant éjection.
- **Logement du plot** : puits Ø3,50 pour la collerette Ø2,90, centrage sur l'embase Ø2,40, retrait axial pour que la carte porte sur le support.
- **Éjection** : quatre broches 628 - 3,5 - 160 fixes et quatre éjecteurs tubulaires 626 - 3,5 - 100 mobiles.
- **Broche de forme** : deux éléments (corps tourné puis découpé au fil, insert prismatique de 24 mm découpé au fil), goupillés.
- **Lame ressort** : acier inoxydable ; angle de 93,5° sur la matrice pour obtenir 97° après retour élastique.
