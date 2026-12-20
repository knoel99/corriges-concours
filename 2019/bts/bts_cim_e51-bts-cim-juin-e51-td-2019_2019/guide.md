# BTS CIM — e51 bts cim juin — e51 td 2019 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4110bc424579a066bec2ec47ab747441bc6b529d#diff-4402ec133316683867cdc5e1bfcd671d7cc6ca713f0cf076185326081489a465) |

## Présentation du sujet

Sous-épreuve E51 « Conception détaillée – Pré-industrialisation » du BTS Conception et industrialisation en microtechniques, session 2019 (code 19-CDE5PI-ME1, durée 4 h, coefficient 2). Le dossier comprend le travail demandé (2 pages), le dossier technique DT1 à DT12 et les documents réponses DR1 à DR8, sur lesquels on répond, sauf pour la question 5.4 qui se traite sur copie.

**Thème.** Un minidrone reçoit des accessoires (canon à billes, pince, caméra) par simple emboîtement. Le support A du canon porte quatre plots métalliques de connectique, aujourd'hui surmoulés. Pour accompagner la hausse des quantités (série de 100 000 pièces, lots mensuels de 8 000), l'entreprise veut injecter le support sans les plots, par huit, et poser les plots ensuite.

**Découpage.** Sept parties, 19 questions. La partie 2 reprend le coût trouvé à la question 1.3 ; les parties 6 et 7 sont indépendantes du reste :

- parties 1 et 2 : mise en grappe, coût de revient, seuil de rentabilité et retour sur investissement ;
- partie 3 : effort de verrouillage, volume injecté et choix d'une presse ;
- partie 4 : lecture de résultats de simulation rhéologique et choix de la position du seuil ;
- partie 5 : conception détaillée (logement du plot, jeux fonctionnels), choix de composants dans un catalogue, implantation d'un éjecteur tubulaire dans le moule, gamme de fabrication d'une broche ;
- parties 6 et 7 : choix d'un matériau sur diagramme et correction du retour élastique en cambrage.

**Notions mobilisées.** Injection des thermoplastiques (grappe, carotte, canal, seuil, plan de joint, éjection), calcul de coûts, lecture de catalogue et de dessins de définition, ajustements, procédés d'usinage (tournage, fraisage, électro-érosion), propriétés mécaniques des matériaux, mise en forme des tôles.

**Barème et gestion du temps.** La proposition officielle de corrigé répartit 60 points : 13 pour la partie 1, 7 pour la partie 2, 6 pour la partie 3, 3 pour la partie 4, 25 pour la partie 5 (dont 12 pour la seule question 5.3 et 7 pour la question 5.4), 2 pour la partie 6 et 4 pour la partie 7. À quatre minutes par point, il faut réserver environ 1 h 40 à la partie 5 et ne pas dépasser 50 minutes sur la partie 1. Les parties 6 et 7 (6 points, une vingtaine de minutes) ne dépendent de rien : ne pas les sacrifier en fin d'épreuve.

**Questions abordables à ne pas laisser passer.** Q1.3 (tableau guidé ligne par ligne), Q2.1 à Q2.4 (deux droites et leur intersection), Q3.1 à Q3.3 (deux sommes et une comparaison), Q4.1 et Q4.2 (lecture d'échelles), Q6.1, Q7.1 et Q7.2 (lecture d'un diagramme et d'un tableau).

**Sources et limites.** Le travail demandé ne porte que quelques valeurs (8 mm entre pièces, grappe de 8 pièces, cambrage à 97°) : les autres valeurs viennent du dossier technique de la session (DT1 à DT12). Les documents réponses DR1 à DR8 sont des feuilles de tracé : les dessins demandés sont décrits (construction, cotes, croquis de principe hors échelle). Deux valeurs se relèvent sur des tracés à l'échelle et sont reprises de la proposition officielle de corrigé : la distance de 11,5 mm entre empreintes (Q1.2) et les longueurs des éjecteurs (Q5.2).

## Problématique du support

Le support est actuellement surmoulé à l'unité avec ses plots, puis assemblé par soudage avec la carte électronique. On envisage de l'injecter sans les plots et d'ajouter ceux-ci avant le soudage de la carte. Il faut s'assurer que cette solution est économiquement valable, puis préparer son industrialisation.

## 1 — Estimer le coût de production du support

Cette partie prépare la comparaison économique : on vérifie d'abord que huit empreintes tiennent autour de la carotte, puis on chiffre ce que coûte un support produit par grappe de huit.

**Rappels de cours.** À chaque cycle, la presse remplit le moule par la carotte (canal principal, dans l'axe de la buse), puis par les canaux d'alimentation, qui débouchent dans chaque empreinte par un seuil, étranglement qui fige vite et se casse facilement. L'ensemble démoulé, pièces et système d'alimentation, s'appelle la grappe. Dans une grappe circulaire, toutes les empreintes sont à la même distance de la carotte : les longueurs d'écoulement sont égales et les empreintes se remplissent en même temps (grappe équilibrée). Le coût de revient d'une pièce additionne la matière, le temps de machine, la main-d'œuvre et l'entretien ; les frais engagés une fois par lot se répartissent sur les pièces du lot.

### Q1.1

> [!INDICATION]
> Une grappe circulaire se construit par répétition angulaire : combien de degrés séparent deux empreintes voisines quand il y en a huit ?

> [!INDICATION]
> Le motif à répéter est l'ensemble déjà tracé sur le DR1 : canal, seuil et contour de l'empreinte. Il tourne autour du centre de la carotte.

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

> [!METHODE]
> Sur le papier, la répétition se fait au compas et au rapporteur : un cercle passant par le milieu des seuils, huit axes à 45°, puis report du rectangle perpendiculairement à chaque axe. Les empreintes des branches à 45° se dessinent inclinées, pas « droites ».

### Q1.2

> [!INDICATION]
> Chercher les deux points les plus proches de deux empreintes voisines : ce ne sont ni les centres ni les milieux des côtés.

> [!INDICATION]
> Mesurer cette distance sur le tracé à l'échelle. Pour la contrôler par le calcul, remarquer que deux empreintes voisines sont symétriques par rapport à la bissectrice de leurs axes.

#### Solution

**Mesure.** Sur le tracé à l'échelle, la plus petite distance entre deux pièces voisines se lit entre leurs deux coins intérieurs en regard, c'est-à-dire les coins les plus proches de la carotte : 11,5 mm.

**Contrôle par le calcul.** On place l'origine au centre de la carotte et l'axe des abscisses suivant l'axe de l'empreinte 1. Le coin intérieur de l'empreinte 1 tourné vers l'empreinte 2 a pour coordonnées $(d\,;\,a)$, où $d$ est la distance de l'axe de la carotte à la face intérieure de l'empreinte et $a$ sa demi-largeur, soit 12 mm. L'empreinte 2 est l'image de l'empreinte 1 par la symétrie dont l'axe est la bissectrice des deux branches, inclinée de 22,5°. La distance entre les deux pièces est le double de la distance du coin à cette bissectrice :

$$e = 2\,(d \sin 22{,}5^\circ - a \cos 22{,}5^\circ)$$

La cote de 11,5 mm correspond à une face intérieure située à 44 mm de l'axe de la carotte :

$$e = 2\,(44 \times 0{,}3827 - 12 \times 0{,}9239)$$

$$\boxed{e \approx 11{,}5\ \text{mm}}$$

**Conclusion.** Comme 11,5 mm est supérieur aux 8 mm exigés, **la mise en grappe de huit pièces est validée**, avec une marge de 3,5 mm.

**Pour aller plus loin.** La condition des 8 mm fixe le rayon minimal d'implantation de la face intérieure des empreintes :

$$d_{\min} = \frac{4 + 12 \cos 22{,}5^\circ}{\sin 22{,}5^\circ}$$

soit 39,4 mm. La grappe tracée, à 44 mm, garde 4,6 mm de réserve sur le rayon.

> [!METHODE]
> Pour n empreintes identiques réparties sur un cercle, deux voisines sont symétriques par rapport à la bissectrice de leurs axes, inclinée de 180°/n sur chacun. La distance minimale vaut deux fois la distance à cette bissectrice du point le plus proche. La relation se réutilise pour toute grappe circulaire.

> [!PIEGE]
> Ne pas mesurer la distance entre les centres des empreintes ni entre leurs grands côtés : ce sont les coins intérieurs qui se rapprochent le plus. Et ne pas conclure sans écrire la comparaison avec les 8 mm exigés : c'est elle qui valide.

### Q1.3

> [!INDICATION]
> Suivre les lignes du DR2 dans l'ordre : matière, temps de machine, pose des plots, entretien du moule. Toutes les données sont dans les tableaux 1 et 2 du DT4.

> [!INDICATION]
> La matière injectée à chaque cycle comprend la carotte et les huit canaux, en plus des huit pièces. Passer des volumes aux masses avec la masse volumique, en surveillant les unités.

> [!INDICATION]
> Les frais engagés une fois par lot (montage, réglage, démontage, entretien) se répartissent sur les 8 000 pièces du lot. Les temps donnés en secondes se convertissent en heures avant d'appliquer un taux horaire.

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

Ce coût s'entend hors achat du moule (5 000 €), pris en compte dans la partie 2. Il se compare aux 0,50 € du support actuel.

**Lecture du résultat.** La pose manuelle des plots pèse 0,111 € sur 0,157 €, soit 71 % du coût ; la machine en représente 21 %, l'entretien 6 % et la matière 2 %. L'économie par rapport au support actuel vient du passage à huit empreintes par cycle, pas de la matière.

**Contrôles de vraisemblance.** La masse d'une pièce donnée par le DT4 (0,8 g) est cohérente avec son volume : 773 mm³ à 1,05 g/cm³ donnent 0,81 g. Le système d'alimentation (6,93 g) pèse plus que les huit pièces réunies (6,4 g) : sur d'aussi petites pièces, la carotte et les canaux représentent plus de la moitié de la matière injectée.

> [!METHODE]
> Un coût de revient se construit poste par poste, avec une seule unité de sortie (ici l'euro par pièce). Pour chaque poste : quantité consommée par lot ou par cycle, multipliée par son prix unitaire, puis divisée par le nombre de pièces concernées.

> [!PIEGE]
> Trois conversions font perdre des points. Les volumes sont en mm³ et la masse volumique en kg/m³ : passer par 1,05 g/cm³ et 1 cm³ = 1 000 mm³. Le prix matière est à la tonne : une tonne vaut un million de grammes. La pose des plots dure 10 s à 40 €/h : elle coûte 0,111 € et non 0,011 € ; comme ce poste pèse plus des deux tiers du total, une erreur ici fausse toute la partie 2.

## 2 — Valider la solution pour la production des supports

On compare maintenant les deux industrialisations sur la durée : la solution actuelle ne demande aucun investissement mais coûte cher à la pièce, la solution envisagée demande un moule neuf mais produit à bas coût.

**Rappels de cours.** Le coût total d'une production s'écrit comme la somme d'un terme fixe (investissement) et d'un terme proportionnel au nombre de pièces : c'est une droite, d'ordonnée à l'origine le terme fixe et de pente le coût unitaire. Le seuil de rentabilité entre deux solutions est le nombre de pièces à partir duquel celle qui demande l'investissement devient la moins chère. En notant F les termes fixes et c les coûts unitaires, avec l'indice 1 pour la solution sans investissement et l'indice 2 pour l'autre :

$$N_0 = \frac{F_2 - F_1}{c_1 - c_2}$$

Le retour sur investissement est la durée nécessaire pour produire ce nombre de pièces.

### Q2.1

> [!INDICATION]
> Écrire chaque coût total comme un terme fixe plus un terme proportionnel au nombre de pièces produites.

> [!INDICATION]
> Dans la solution actuelle, le moule est amorti : quel est le terme fixe ? Dans la solution envisagée, le moule est à acheter et le coût unitaire vient d'être calculé.

#### Solution

Soit $N$ le nombre de supports produits et $C$ le coût total en euros.

Production actuelle : le moule est amorti, il ne reste que le coût de 0,50 € par pièce.

$$\boxed{C_1(N) = 0{,}50\,N}$$

Production envisagée : il faut acheter le moule (5 000 €), puis chaque support coûte 0,157 €.

$$\boxed{C_2(N) = 5\,000 + 0{,}157\,N}$$

Les applications numériques qui suivent gardent la valeur non arrondie de 0,15694 €. Pour un lot de huit pièces, c'est-à-dire une grappe, le terme proportionnel vaut 4,00 € dans le premier cas et 1,26 € dans le second : avec $n$ grappes, les équations s'écrivent 4,00 n et 5 000 + 1,26 n.

> [!PIEGE]
> L'énoncé parle d'un « lot de 8 pièces », alors que le graphique du DR3 est gradué en nombre de pièces : on exprime donc les coûts en fonction du nombre de pièces. Autre oubli classique : les 5 000 € du moule, sans lesquels les deux droites passeraient par l'origine et ne se couperaient jamais ailleurs.

### Q2.2

> [!INDICATION]
> Deux points suffisent pour tracer une droite : choisir des abscisses rondes, adaptées à l'échelle du DR3.

#### Solution

Les deux coûts sont des droites. Échelles du DR3 : 1 cm pour 1 000 pièces en abscisse, 1 cm pour 1 000 € en ordonnée.

| Nombre de pièces | 0 | 10 000 | 16 000 | 20 000 |
|---|---|---|---|---|
| Production actuelle, en € | 0 | 5 000 | 8 000 | 10 000 |
| Production envisagée, en € | 5 000 | 6 569 | 7 511 | 8 139 |

- La droite de la production actuelle passe par l'origine et par le point (20 000 ; 10 000).
- La droite de la production envisagée part de 5 000 € sur l'axe des ordonnées et passe par le point (20 000 ; 8 139).
- Elles se coupent au voisinage de 14 600 pièces et de 7 300 €. À gauche de ce point, la production actuelle est la moins chère ; à droite, c'est la production envisagée.

> [!METHODE]
> Prendre les deux points d'une droite aussi éloignés que l'échelle le permet : l'erreur de tracé sur la pente est plus faible. Nommer chaque droite sur le graphique et repérer l'intersection par ses deux projections sur les axes.

### Q2.3

> [!INDICATION]
> Le seuil de rentabilité est le nombre de pièces pour lequel les deux coûts sont égaux.

> [!INDICATION]
> Le retour sur investissement en mois s'obtient à partir de ce nombre et de la production mensuelle, donnée au DT3.

#### Solution

Le seuil de rentabilité est l'abscisse du point d'intersection des deux droites :

$$0{,}50\,N_0 = 5\,000 + 0{,}15694\,N_0$$

$$N_0 = \frac{5\,000}{0{,}50 - 0{,}15694}$$

$$\boxed{N_0 \approx 14\,575\ \text{pièces}}$$

La production est de 8 000 pièces par mois (DT3). Le retour sur investissement vaut donc

$$t_0 = \frac{14\,575}{8\,000}$$

$$\boxed{t_0 \approx 1{,}8\ \text{mois}}$$

L'investissement est récupéré au cours du deuxième lot mensuel.

**Pour aller plus loin.** Les frais de lot (60 € de montage, réglage et démontage, 80 € d'entretien) ont été répartis sur les 8 000 pièces, comme le prévoit le DR2. Si on les impute lot par lot, deux lots sont engagés quand le croisement se produit, et le coût proportionnel se réduit à la matière, à l'injection et à la pose, soit 0,1394 € par pièce :

$$N_0' = \frac{5\,000 + 2 \times 140}{0{,}50 - 0{,}1394}$$

soit environ 14 640 pièces. Le résultat reste dans le deuxième mois : la conclusion ne change pas.

> [!METHODE]
> Seuil de rentabilité : investissement supplémentaire divisé par l'économie réalisée sur chaque pièce. Ici, 5 000 € à récupérer à raison de 0,343 € par pièce. Vérifier ensuite que la lecture graphique de la question précédente donne le même ordre de grandeur.

### Q2.4

> [!INDICATION]
> Comparer le délai trouvé au délai maximal que s'est fixé l'entreprise (DT3), puis conclure par une phrase.

#### Solution

Le retour sur investissement, 1,8 mois, est très inférieur aux 6 mois maximum imposés (DT3). Dès la fin du deuxième lot (16 000 pièces), la solution envisagée a coûté 7 511 € contre 8 000 € pour la solution actuelle. Sur la série de 100 000 pièces, l'économie atteint

$$G = 100\,000 \times (0{,}50 - 0{,}15694) - 5\,000$$

soit environ 29 300 €. **La solution envisagée est validée économiquement** : injection du support sans plots par grappe de huit, puis pose des plots avant le soudage de la carte.

**Pour aller plus loin.** Si l'on amortit le moule sur toute la série, il ajoute 5 000 / 100 000, soit 0,05 € par pièce : le support revient alors à 0,207 € moule compris, toujours loin des 0,50 € actuels.

> [!PIEGE]
> « Conclure » ne se réduit pas à recopier 1,8 mois : il faut citer le critère du cahier des charges (6 mois maximum) et dire explicitement que la solution est retenue.

## 3 — Choisir un moyen de production

Le moule à huit empreintes est plus gros que le moule actuel : il faut vérifier quelle presse de l'atelier peut le tenir fermé et le remplir.

**Rappels de cours.** Pendant l'injection, la matière sous pression pousse sur les deux moitiés du moule et tend à l'ouvrir au plan de joint. L'effort d'ouverture est le produit de la pression dans l'empreinte par la surface projetée de la grappe sur le plan de joint ; la presse doit fournir un effort de verrouillage supérieur. Deux jeux d'unités cohérents : des MPa (ou N/mm²) multipliés par des mm² donnent des newtons ; des bars multipliés par des cm² donnent des décanewtons. Un bar vaut 0,1 MPa. La presse doit aussi pouvoir injecter le volume de la grappe et atteindre la pression nécessaire à la matière.

### Q3.1

> [!INDICATION]
> L'effort qui tend à ouvrir le moule est le produit d'une pression par une surface : laquelle ?

> [!INDICATION]
> La surface projetée de la grappe comprend la carotte, les huit canaux avec leur seuil et les huit pièces. Attention aux unités : des bars et des mm² ne se multiplient pas directement.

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

Le sujet ne donne pas de coefficient de sécurité : on s'en tient à cette valeur minimale, en gardant à l'esprit qu'une marge est toujours prise en atelier.

> [!PIEGE]
> Multiplier 1 000 bar par 4 514 mm² sans conversion donne un nombre sans signification. Deux écritures sûres : 100 N/mm² × 4 514 mm², ou 1 000 bar × 45,14 cm² qui donne des décanewtons. Autre oubli fréquent : ne compter que les huit pièces, sans la carotte ni les canaux, qui représentent pourtant plus du tiers de la surface.

> [!METHODE]
> La question demande un calcul à détailler : écrire la relation littérale, poser les valeurs avec leurs unités, puis donner le résultat. Un résultat seul, même exact, ne répond pas à la consigne.

### Q3.2

> [!INDICATION]
> Même décompte que pour la surface, avec les volumes de la colonne « support modifié » du DT4. Convertir en cm³ pour comparer aux capacités des presses.

#### Solution

Volume de matière à injecter pour une grappe (DT4, support modifié) :

$$V = V_{\text{carotte}} + 8\,(V_{\text{canal+seuil}} + V_{\text{pièce}})$$

$$V = 3\,000 + 8 \times (450 + 773)$$

$$\boxed{V = 12\,784\ \text{mm}^3}$$

soit 12,8 cm³. Contrôle : à 1,05 g/cm³, ce volume pèse 13,4 g, valeur cohérente avec les 13,33 g du DR2.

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

> [!METHODE]
> Pour remplir un tableau de choix, mettre toutes les valeurs d'une même ligne dans la même unité (ici le décanewton pour les forces, le cm³ pour les volumes), puis écrire la comparaison case par case. Un kilonewton vaut 100 décanewtons.

### Q3.3

> [!INDICATION]
> Une presse convient si elle satisfait tous les critères à la fois : volume injectable, pression d'injection, effort de verrouillage.

#### Solution

Le volume de la grappe (12,8 cm³) est inférieur au volume injectable des trois presses, et la pression de 1 000 bar est disponible sur les trois. Le critère décisif est le verrouillage : il faut 451 kN, or l'ARBURG 170S n'offre que 150 kN et la BABYPLAST 6/12 que 62 kN.

**On retient la DEMAG 500** (1 500 kN, 231 cm³, 1 855 bar) : c'est la seule presse qui satisfait à la fois le volume, la pression et l'effort de verrouillage.

Remarque. La grappe n'utilise que 30 % du verrouillage et moins de 6 % du volume injectable de la DEMAG 500 : la presse est largement surdimensionnée, mais c'est la seule des trois qui puisse tenir le moule fermé.

> [!PIEGE]
> Ne pas choisir sur le seul volume : 12,8 cm³ tiennent dans les 15 cm³ des deux petites presses, qui sont pourtant incapables de maintenir le moule fermé. Le choix se justifie en citant le critère qui élimine chaque presse écartée.

## 4 — Exploiter les données rhéologiques du support

Une simulation de remplissage a été faite pour deux emplacements du seuil. Il s'agit de lire trois cartes de résultats par emplacement et d'en tirer un choix argumenté.

**Rappels de cours.** La perte de charge est la pression nécessaire pour pousser la matière du seuil jusqu'au point le plus éloigné : plus elle est faible, plus le remplissage est facile et moins la presse est sollicitée. Le temps avant éjection est la durée de refroidissement nécessaire pour que la pièce soit assez rigide pour être éjectée : il est imposé par les zones les plus épaisses et il commande le temps de cycle. La gaine libre est l'épaisseur de matière encore fluide au cœur de la paroi, le reste étant déjà figé contre le moule : tant qu'elle n'est pas nulle, la pression de maintien peut encore compenser le retrait.

### Q4.1

> [!INDICATION]
> Lire les valeurs extrêmes de chaque échelle de couleurs. Les six cartes n'ont pas la même échelle : on ne compare pas les couleurs d'une carte à l'autre, on compare les nombres.

> [!INDICATION]
> Pour chaque critère, se demander quel sens est favorable : une perte de charge faible ou forte ? un temps avant éjection court ou long ? une veine fluide épaisse ou mince ?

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

> [!PIEGE]
> Le rouge ne vaut pas la même chose sur deux cartes : il correspond à 316 bar sur l'une et à 261 bar sur l'autre. Comparer les couleurs ferait croire que les deux positions se valent.

> [!METHODE]
> Devant un tableau de critères notés 0 ou 1, écrire pour chaque critère la grandeur lue pour chaque solution et le sens favorable, avant de mettre les notes. Le correcteur voit alors d'où vient chaque point, même si une lecture est discutable, comme ici pour la gaine libre.

### Q4.2

> [!INDICATION]
> Additionner les points de chaque position, puis justifier le choix par ses conséquences industrielles : pression nécessaire, temps de cycle.

#### Solution

**On retient la position 2**, seuil latéral au milieu de la pièce : elle l'emporte sur deux critères sur trois.

- La perte de charge maximale passe de 316,4 à 261,1 bar, soit 55 bar de moins (environ 17 %).
- Le temps avant éjection passe de 9,3 à 5,4 s, soit 4 s de moins (environ 43 %), ce qui raccourcit directement le cycle.
- Le critère perdu reste acceptable : la gaine libre ne descend pas en dessous de 0,276 mm, aucune zone n'est entièrement figée en fin de remplissage.

Remarques. Un seuil placé au milieu de la pièce raccourcit le plus long chemin d'écoulement, ce qui explique la baisse des pertes de charge. À titre d'ordre de grandeur, le cycle de 12 s annoncé au DT4 laisse 6,6 s hors refroidissement avec 5,4 s, mais 2,7 s seulement avec 9,3 s pour injecter, ouvrir, éjecter et refermer le moule. Enfin, l'intitulé de la simulation 2 mentionne une épaisseur modifiée : une partie du gain peut venir de cette modification, mais le sujet demande de comparer les deux résultats tels qu'ils sont fournis.

## 5 — Choisir une solution d'injection plastique

C'est la partie la plus lourde (25 points sur 60). Elle enchaîne quatre tâches de bureau d'études et de méthodes : dessiner le logement du plot rapporté, choisir des composants standard, les implanter dans le moule, puis proposer la fabrication d'une broche de forme.

**Rappels de cours.**

- **Mise en position d'une pièce rapportée.** Un appui plan arrête la pièce suivant son axe, un centrage court la positionne dans le plan. Les autres surfaces doivent avoir du jeu, faute de quoi le montage est surabondant et ne se monte plus dès que les cotes varient.
- **Éjecteur tubulaire.** Il sert à éjecter la matière qui entoure une broche de moulage. La broche, fixe, est ancrée dans la semelle ; le tube, mobile, est ancré dans la batterie d'éjection et coulisse autour de la broche. Il pousse sur une face annulaire, donc tout près du point où la pièce serre le plus sur le moule.
- **Désignation catalogue.** Série, diamètre nominal, longueur. Pour l'éjecteur tubulaire, le diamètre nominal D est celui de l'alésage, donc celui de la broche.
- **Procédés.** Le tournage réalise les surfaces de révolution, le fraisage les plans et les formes ouvertes accessibles à une fraise. L'électro-érosion par enfonçage reproduit en creux la forme d'une électrode et sait faire des formes borgnes à angles vifs. L'électro-érosion à fil découpe des contours débouchants avec un fil tendu ; le rayon minimal d'un angle rentrant est le rayon du fil augmenté de la distance d'étincelage.

### Q5.1

> [!INDICATION]
> Le plot n'est plus noyé dans la matière : il lui faut un logement venu de moulage. Sur le dessin du DT3, quelle surface du plot peut servir d'appui suivant l'axe ? Laquelle peut le centrer ?

> [!INDICATION]
> Trois jeux sont à prévoir : un jeu radial large autour de la plus grande surface du plot, un jeu de centrage faible, et un jeu axial qui garantit que la carte électronique porte sur le support.

> [!INDICATION]
> Le logement de la collerette sera moulé par une broche du commerce (question suivante) : choisir le jeu radial pour tomber sur un diamètre du catalogue.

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

Pourquoi ces trois jeux. La collerette en appui sur le fond du puits arrête le plot suivant son axe ; l'embase dans son trou le centre. Le puits, lui, ne doit pas centrer une seconde fois : d'où son jeu large. Une fois la carte posée et la queue soudée, le plot est prisonnier entre le fond du puits et la soudure.

> [!METHODE]
> Pour dessiner le logement d'une pièce rapportée : partir du dessin de définition de la pièce, choisir la surface d'appui et la surface de centrage, donner du jeu partout ailleurs, puis vérifier la condition de montage de la pièce voisine (ici, la carte en appui sur le support).

> [!PIEGE]
> Dessiner le plot au contact du support sur tous ses diamètres revient à le surmouler de nouveau : il ne se monterait pas. À l'inverse, oublier le jeu axial J ferait porter la carte sur les quatre plots, avec des soudures sous contrainte.

### Q5.2

> [!INDICATION]
> Un éjecteur tubulaire coulisse autour d'une broche fixe : les deux éléments ont le même diamètre nominal D, celui de la forme moulée par la broche.

> [!INDICATION]
> Lire dans les tableaux des séries 626 et 628 la ligne du diamètre retenu, puis composer la référence comme dans l'exemple de commande du catalogue : série, diamètre, longueur.

#### Solution

La broche moule le puits de Ø3,50 : son diamètre est D = 3,5 mm. L'éjecteur tubulaire coulisse sur cette broche : son diamètre intérieur est le même, D = 3,5 mm. Lecture du catalogue (DT8 et DT9) :

| Élément | Série | Caractéristiques pour D = 3,5 | Référence |
|---|---|---|---|
| Broche (éjecteur nitruré à tête cylindrique) | 628 | tête Ø7 × 3, corps Ø3,5 g6 | **628 - 3,5 - 160** |
| Éjecteur tubulaire nitruré rodé | 626 | tête Ø12 × 5, diamètre extérieur 6 g6, alésage Ø3,5 H5 rodé sur 45 mm | **626 - 3,5 - 100** |

Il en faut quatre de chaque, un ensemble par passage de plot. Les longueurs se relèvent sur la coupe du moule (DR7) : on prend la longueur de catalogue immédiatement supérieure au besoin, puis on recoupe à la cote. Les longueurs de 160 mm (broche ancrée dans la semelle) et de 100 mm (tube ancré dans la batterie d'éjection) sont celles de la proposition officielle.

Vérifications. Le diamètre 3,5 existe dans les deux séries, ce qui justifie après coup le jeu A de 0,30 mm. La broche est plus longue que le tube, puisqu'elle traverse toute la batterie d'éjection pour s'ancrer dans la semelle. L'alésage H5 du tube et le corps g6 de la broche forment un ajustement glissant précis, sans retouche.

> [!PIEGE]
> Le diamètre D de la série 626 est le diamètre intérieur du tube, pas son diamètre extérieur (colonne D1). Commander un « 626 - 6 » en pensant au diamètre extérieur donnerait un tube à alésage de 6 mm.

### Q5.3

> [!INDICATION]
> Repérer ce qui bouge et ce qui reste fixe pendant l'éjection : la batterie d'éjection avance, la semelle ne bouge pas.

> [!INDICATION]
> Chaque tête doit être emprisonnée dans un lamage : celle de la broche dans une plaque fixe, celle du tube entre les deux plaques de la batterie.

> [!INDICATION]
> En bout, le tube affleure la surface moulante et la broche dépasse de la profondeur de la forme à mouler. Penser aussi aux jeux de passage dans les plaques traversées.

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

Points à faire apparaître sur le DR7, puisque la question pèse 12 points : les deux têtes dans leurs lamages, les hachures de chaque plaque coupée, les jeux de passage, la portée de guidage du tube dans l'empreinte, l'affleurement du tube et le dépassement de la broche dans le détail D.

> [!METHODE]
> Pour implanter un élément dans une carcasse de moule, suivre son axe de l'arrière vers le plan de joint et se demander, plaque par plaque : est-il arrêté ici (lamage et tête), guidé ici (ajustement), ou simplement de passage (jeu) ? Un guidage n'a besoin que d'une portée courte près de l'empreinte ; ailleurs, on dégage.

> [!PIEGE]
> Ancrer la tête de la broche dans la batterie d'éjection, comme celle du tube, est l'erreur à ne pas commettre : la broche avancerait avec le tube et rien ne serait éjecté. Autre erreur : laisser le tube en retrait ou en saillie de la surface moulante, ce qui marquerait la pièce.

### Q5.4

> [!INDICATION]
> Classer les surfaces de la broche du DT10 : lesquelles sont de révolution ? Laquelle est une forme en creux qui ne débouche pas ?

> [!INDICATION]
> Sans enfonçage, il reste l'électro-érosion à fil, qui ne réalise que des découpes débouchantes. Comment rendre débouchante une forme borgne ?

> [!INDICATION]
> Penser à une broche en plusieurs éléments assemblés, et vérifier que le rayon laissé par le fil dans les angles est admis par le dessin de définition.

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

Compléments de gamme. Une broche de moule est en acier traité : on tourne en laissant une surépaisseur, on trempe, puis on rectifie les diamètres avant la découpe au fil, qui travaille sans difficulté dans l'acier trempé. La question ne demande que les opérations de mise en forme, avec pour chacune la machine et les croquis de début et de fin.

> [!METHODE]
> Choisir le procédé d'après la surface à obtenir : révolution, donc tournage ; contour débouchant à génératrices parallèles, donc fil ; forme borgne, donc enfonçage ou fraisage si l'outil passe. Quand la seule forme impossible est borgne, on la rend débouchante en décomposant la pièce : la face de l'élément rapporté devient le fond de la forme.

> [!PIEGE]
> Proposer « rainurage à la fraise » sans regarder les dimensions : pour respecter un rayon d'angle de 0,25, il faudrait une fraise de 0,5 mm de diamètre travaillant à 6 mm de profondeur, soit douze fois son diamètre. Et ne pas oublier la consigne de forme : un croquis de début et un croquis de fin pour chaque opération, plus la machine.

## Problématique de la lame ressort

La lame ressort doit répondre à deux critères essentiels du cahier des charges : sa durée de vie en utilisation et sa conformité au dessin de définition. La partie 6 traite le premier critère par le choix du matériau, la partie 7 le second par le réglage de l'outil de cambrage.

## 6 — Choisir un matériau

**Rappels de cours.** La limite élastique est la contrainte au-delà de laquelle une pièce garde une déformation permanente : un ressort doit travailler en dessous, sinon il ne revient plus à sa forme. La limite de fatigue est la contrainte alternée qu'une pièce supporte indéfiniment sans se rompre : elle conditionne la durée de vie d'une lame fléchie à chaque tir. Un diagramme de choix de matériaux place chaque famille dans un plan dont les axes sont deux propriétés, en échelles logarithmiques ; les exigences du cahier des charges y découpent une zone admissible.

### Q6.1

> [!INDICATION]
> Reporter les deux exigences du DT12 sur les axes du diagramme : elles délimitent une zone admissible.

> [!INDICATION]
> Chercher la famille dont le domaine recouvre cette zone, et pas seulement celle qui la touche.

#### Solution

Exigences (DT12) : limite élastique d'au moins 500 MPa et limite de fatigue d'au moins 200 MPa, pour un matériau non oxydable.

Sur le diagramme, on trace la verticale d'abscisse 200 MPa (limite de fatigue) et l'horizontale d'ordonnée 500 MPa (limite élastique). La zone admissible est le quart de plan situé à droite de la première et au-dessus de la seconde.

- Aucun des domaines des alliages d'aluminium, de magnésium et de zinc n'entre dans cette zone : il leur manque la limite de fatigue, la limite élastique, ou les deux.
- Les laitons et les bronzes en atteignent au mieux le coin (environ 200 MPa et 500 MPa), sans aucune marge.
- Le domaine des aciers inoxydables la recouvre largement : limite de fatigue jusqu'à 700 MPa environ, limite élastique jusqu'à 1 000 MPa environ.

**On choisit un acier inoxydable**, dans un état écroui garantissant au moins 500 MPa de limite élastique. Justification : c'est la seule famille du diagramme qui satisfait les deux critères avec une marge, donc la tenue de la lame à la déformation permanente (limite élastique) et sa durée de vie sous flexions répétées (limite de fatigue). Ce choix est cohérent avec le tableau de retour élastique du DT11, qui prévoit les aciers inoxydables en tôle mince.

Le diagramme désigne une famille, pas une nuance. En pratique, on retiendrait un feuillard inoxydable pour ressorts, par exemple un X10CrNi18-8 écroui, dont il faudrait vérifier les caractéristiques garanties ; le sujet ne demande pas d'aller jusque-là.

> [!METHODE]
> Sur un diagramme à échelles logarithmiques, repérer les graduations (ici 20, 50, 100, 200, 500 sur chaque axe) avant de tracer les deux droites limites. La bonne famille est celle dont le domaine occupe la zone admissible ; une famille qui ne fait que toucher la limite est écartée, faute de marge.

> [!PIEGE]
> Ne pas répondre sur un seul critère. Les alliages d'aluminium à durcissement structural dépassent 500 MPa de limite élastique, mais leur limite de fatigue est trop faible ; inversement, certains alliages atteignent 200 MPa en fatigue sans tenir la limite élastique.

## 7 — Concevoir un poste de cambrage

**Rappels de cours.** Quand on plie une tôle, le métal est déformé plastiquement au voisinage du pli, mais il conserve une part de déformation élastique qui se relâche dès que l'outil se retire : le pli se rouvre légèrement, c'est le retour élastique. On le compense en pliant davantage. La correction dépend du matériau, de l'épaisseur et du rapport entre le rayon de pliage et l'épaisseur : plus le matériau est dur et plus le rayon est grand devant l'épaisseur, plus le retour élastique est important.

### Q7.1

> [!INDICATION]
> Après cambrage, la tôle se rouvre : l'outil doit donc former un angle différent de l'angle voulu. Dans quel sens ?

> [!INDICATION]
> Choisir la ligne du tableau du DT11 avec le matériau retenu, l'épaisseur de la lame et le rapport entre le rayon de pliage et l'épaisseur, puis appliquer la relation donnée en légende.

#### Solution

La lame a une épaisseur de 0,20 mm et tous les rayons de cambrage valent 0,2 mm (DT11) : le rayon intérieur est égal à une fois l'épaisseur. Pour un acier inoxydable d'épaisseur inférieure à 0,8 mm et un rayon au plus égal à une fois l'épaisseur, le tableau du DT11 donne une correction de 3,5°.

Le retour élastique rouvre le pli après cambrage : l'outil doit former un angle plus fermé que l'angle recherché. Avec les notations du DT11 (angle recherché α, correction β) :

$$\alpha_{\text{outil}} = \alpha - \beta$$

$$\alpha_{\text{outil}} = 97^\circ - 3{,}5^\circ$$

$$\boxed{\alpha_{\text{outil}} = 93{,}5^\circ}$$

Vérification du sens : l'outil forme 93,5°, la lame se rouvre de 3,5° et revient à 97°. La cote d'angle du DT11 porte une tolérance de 0,5° : la correction de 3,5° est sept fois plus grande, on ne peut donc pas la négliger.

> [!PIEGE]
> Ne pas ajouter la correction : avec un outil à 100,5°, la lame finirait à 104° après retour élastique. Ne pas non plus se tromper de ligne : pour un rayon supérieur à une fois l'épaisseur, la correction passerait à 4,6°.

### Q7.2

> [!INDICATION]
> La cote à porter est celle de l'outil, pas celle de la pièce finie. Entre quelles surfaces de la matrice se mesure l'angle du pli ?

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

> [!METHODE]
> Une cote angulaire se place avec deux lignes d'attache prolongeant les deux faces et un arc centré sur leur intersection. Sur un dessin d'outillage, on cote ce que l'outilleur doit usiner (93,5°), jamais la cote de la pièce (97°).

## Bilan

**Résultats à retrouver.**

- Grappe : huit empreintes à 45° ; 11,5 mm entre pièces voisines pour 8 mm exigés.
- Coût : 0,157 € par support hors moule, contre 0,50 € aujourd'hui.
- Rentabilité : coûts 0,50 N et 5 000 + 0,157 N ; seuil à 14 575 pièces environ ; retour sur investissement de 1,8 mois pour 6 mois admis.
- Presse : 4 514 mm² de surface projetée, verrouillage supérieur à 451 kN, 12,8 cm³ par grappe ; DEMAG 500.
- Seuil : position 2, deux critères sur trois.
- Plot : puits Ø3,50, centrage sur l'embase Ø2,40, retrait axial J.
- Éjection : broches 628 - 3,5 - 160 fixes, éjecteurs tubulaires 626 - 3,5 - 100 mobiles.
- Broche de forme : deux éléments goupillés, corps tourné puis découpé au fil, insert de 24 mm découpé au fil.
- Lame ressort : acier inoxydable ; 93,5° sur la matrice pour 97° sur la pièce.

**Méthodes à retenir.**

- Grappe circulaire : pas angulaire de 360° divisé par le nombre d'empreintes ; distance minimale entre voisines par symétrie autour de la bissectrice.
- Coût de revient : poste par poste, dans une seule unité ; frais de lot divisés par la taille du lot.
- Comparaison de deux solutions : deux droites, seuil égal à l'investissement divisé par l'économie unitaire, délai égal au seuil divisé par la cadence.
- Presse à injecter : surface projetée multipliée par la pression pour le verrouillage, volume de la grappe pour la capacité, puis vérification de tous les critères à la fois.
- Rhéologie : lire les nombres et non les couleurs, annoncer le sens favorable de chaque critère.
- Pièce rapportée : un appui, un centrage, du jeu ailleurs, et la condition de montage de la pièce voisine.
- Éjecteur tubulaire : broche fixe dans la semelle, tube mobile dans la batterie, même diamètre nominal.
- Forme borgne sans enfonçage : décomposer la pièce pour rendre la forme débouchante, puis fil.
- Cambrage : angle de l'outil égal à l'angle voulu diminué de la correction de retour élastique.

**Prérequis à revoir.** Conversions d'unités (mm³, cm³, g, tonne ; bar, MPa, daN, kN ; secondes et heures), vocabulaire du moule d'injection (semelle, batterie d'éjection, plaque porte-éjecteurs, empreinte, plan de joint), désignation des ajustements, domaines d'emploi des procédés d'usinage, définitions de la limite élastique et de la limite de fatigue.

**Questions transposables.** Le tableau de coût de la question 1.3 et le seuil de rentabilité de la partie 2 reviennent dans la plupart des sujets E51, de même que le choix de presse par le verrouillage et le volume. L'implantation d'un éjecteur dans une coupe de moule et la gamme d'une broche de forme sont les deux exercices graphiques à s'entraîner à faire vite.

**Limites de ce corrigé.** Les documents réponses n'étant pas reproduits, les tracés sont décrits et les croquis sont des schémas de principe hors échelle. La distance de 11,5 mm (Q1.2) et les longueurs des éjecteurs (Q5.2) se relèvent sur des dessins à l'échelle et sont reprises de la proposition officielle. Le classement du critère « gaine libre » (Q4.1) dépend de la lecture retenue ; il ne change pas le choix final.
