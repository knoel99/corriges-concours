# Bac technologique STI2D — 2023-AC - Pôle Gare de la ville d’Hazebrouck 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4f5900bf5865847c7b28fd0169f1b49134442b57#diff-10bc4532f21ba520c599e265cd5a5850af018f823789d0bd1a70458a60340b0b) |

## Présentation du sujet

Cet oral de contrôle d’ingénierie, innovation et développement durable évalue les enseignements communs et l’enseignement spécifique architecture et construction. La rénovation du pôle gare d’Hazebrouck associe un parking silo de 551 places, doté d’ombrières photovoltaïques, et une passerelle piétonne qui relie les deux côtés des voies et dessert les quais.

- **Q1 à Q4, enseignements communs** — Identifier les effets attendus du projet et suivre la chaîne d’énergie, depuis le rayonnement reçu par les panneaux jusqu’à la consommation annuelle de foyers.
- **Q5 à Q10, enseignement spécifique** — Évaluer les charges de la travée puis vérifier la contrainte et l’allongement des haubans de la passerelle de type bow-string.

L’épreuve est de coefficient 16. La calculatrice est autorisée. Pendant l’heure de préparation, commencez par repérer les données dans le dossier technique et ressource (DTR). La Q1 et les lectures de tableau des Q2, Q6 et Q8 sont des points d’entrée rapides. Gardez du temps pour les changements d’unité et les conclusions des Q4 et Q9, qui exigent une comparaison chiffrée. Pour les dix minutes d’exposé sur les vingt minutes d’interrogation, préparez une conclusion courte sur chacun des deux objectifs de l’étude.

## Partie relative aux enseignements communs

Les premiers calculs relient la surface des panneaux à l’énergie électrique produite. Le kilowattheure (kWh) est une unité d’énergie. Une irradiation journalière exprime l’énergie solaire reçue par unité de surface pendant une journée.

### Q1

> [!INDICATION]
> Repérez ce que le projet change pour les déplacements, pour les personnes qui accèdent aux quais et pour le territoire.

#### Solution

Les trois piliers sont **environnemental, social et économique**. Le dossier permet de les illustrer chacun par un choix d’aménagement.

- **Environnemental** — Les panneaux des ombrières convertissent une partie du rayonnement solaire en électricité. La rénovation du pôle gare vise aussi à faciliter l’usage du train et les mobilités actives.
- **Social** — Des ascenseurs relient la nouvelle passerelle aux quais. Les personnes à mobilité réduite peuvent ainsi accéder plus facilement au train.
- **Économique** — Le parking facilite l’accès à la gare et la passerelle la relie au secteur de la gare routière. Cette meilleure desserte sert l’objectif de redynamisation du territoire affiché par la communauté de communes.

> [!METHODE]
> Pour chaque pilier illustré, nommez un aménagement précis et expliquez en une phrase son effet sur le service rendu ou sur le territoire. Le sujet demande d’illustrer au moins deux piliers distincts.

### Q2

> [!INDICATION]
> Utilisez l’angle porté sur la coupe du DTR1 pour choisir la bonne colonne du tableau du DTR2. Quelle ligne représente une journée moyenne sur l’année ?

> [!INDICATION]
> Comptez les bandes couvertes sur le plan de toiture. Vérifiez le sens de la cote de largeur sur la coupe, puis suivez les unités pour passer à une énergie annuelle.

#### Solution

La coupe de l’ombrière (figure 5 du DTR1) indique $15^\circ$ pour l’inclinaison des panneaux. Le tableau 1 du DTR2 donne une irradiation journalière pour chaque mois et une moyenne. À l’intersection de la colonne « Inclinaison 15° » et de la ligne « Moyenne », on lit

$$
\boxed{H_j = 3{,}07\,\mathrm{kWh\cdot m^{-2}\cdot j^{-1}}}
$$

La figure 6 du DTR1 montre quatre bandes rectangulaires. Chacune mesure 120 m de long et la coupe cote sa largeur de 6,8 m dans le plan incliné des panneaux. Si $n$ désigne le nombre de bandes et si $L$ et $\ell$ sont la longueur et la largeur d’une bande, l’aire photovoltaïque vaut

$$
A_{\mathrm{pv}} = n L \ell
$$

L’aire d’une bande est de 816 m², d’où, pour les quatre bandes,

$$
\boxed{A_{\mathrm{pv}} = 3\,264\,\mathrm{m^2}}
$$

Le produit de l’irradiation journalière par la surface donne l’énergie reçue par l’installation en une journée moyenne. Pour obtenir le total annuel, on multiplie encore par le nombre de jours $N_j$.

$$
E_{\mathrm{sol}} = H_j A_{\mathrm{pv}} N_j
$$

Le calcul $3{,}07\times3\,264\times365$ donne 3 657 475,2 kWh pour une année de 365 jours. Avec la précision des données, on retient

$$
\boxed{E_{\mathrm{sol}}\simeq 3{,}66\times10^6\,\mathrm{kWh}}
$$

> [!PIEGE]
> La cote de 6,8 m suit le panneau sur la coupe. Elle peut servir directement au calcul de son aire. L’angle sert ici à sélectionner l’irradiation dans le tableau.

### Q3

> [!INDICATION]
> Identifiez l’énergie qui entre dans les panneaux et l’énergie utile qui en sort. Écrivez leur rapport, puis isolez la grandeur demandée.

#### Solution

Dans une chaîne d’énergie, le rendement rapporte l’énergie utile à l’énergie reçue, mesurées sur une même durée. Ici, **le rendement est la fraction de l’énergie solaire incidente convertie en électricité**.

$$
\eta = \frac{E_{\mathrm{el}}}{E_{\mathrm{sol}}}
$$

Une valeur de 19,1 % signifie que les panneaux fournissent 19,1 kWh d’énergie électrique pour 100 kWh d’énergie solaire reçue. Pour le calcul, le pourcentage s’écrit sous forme décimale.

$$
\eta = 0{,}191
$$

La production annuelle s’obtient par

$$
E_{\mathrm{el}} = \eta E_{\mathrm{sol}}
$$

L’énoncé fixe l’énergie solaire à 3 700 000 kWh par an à partir de cette question. Le produit $0{,}191\times3\,700\,000$ donne

$$
\boxed{E_{\mathrm{el}} = 706\,700\,\mathrm{kWh}}
$$

On retient **environ 707 000 kWh d’électricité par an**, valeur donnée à la question suivante.

### Q4

> [!INDICATION]
> Ramenez la production à la consommation d’un seul foyer sur la même période. Relevez ensuite dans le DTR3 le nombre de foyers exigé.

#### Solution

La production annuelle de 707 000 kWh est à rapporter à la consommation annuelle moyenne de 4 700 kWh pour un foyer. Un quotient d’énergies sur la même durée donne ici un nombre de consommations de référence.

$$
N_{\mathrm{eq}} = \frac{E_{\mathrm{el}}}{E_{\mathrm{foyer}}}
$$

$$
N_{\mathrm{eq}}\simeq 150{,}43
$$

Cela correspond à **150 foyers entiers** dont on peut couvrir la consommation moyenne sur l’année. Le DTR3 fixe un minimum de 120 foyers dans l’exigence « Énergie produite » (1.1.3.1). Avec 150 foyers, **l’installation satisfait cette exigence**.

> [!METHODE]
> On peut exprimer le seuil du diagramme dans l’unité de la production. Les 120 foyers représentent un besoin annuel de 564 000 kWh. La production de 707 000 kWh dépasse ce besoin.

## Partie relative à l'enseignement spécifique

Le tablier transmet les charges aux haubans, qui travaillent en traction et les reportent à l’arc métallique. Le poids propre constitue une charge permanente. La fréquentation de la passerelle est prise en compte dans une charge d’exploitation. L’ELU sert ici à vérifier la résistance des haubans et l’ELS à contrôler leur déformation dans les conditions de service.

### Q5

> [!INDICATION]
> Repérez dans le tableau 2 les masses données par pièce et celle donnée par mètre linéaire. Quelle relation permet ensuite de passer de la masse totale à une force ?

#### Solution

Le tableau 2 du DTR4 donne 180 000 kg pour le tablier métallique, 180 kg par arche lumineuse et 15 kg par mètre linéaire de garde-corps. Pour les arches, on multiplie la masse unitaire par le nombre $n_{\mathrm{a}}$ d’arches. Pour les garde-corps, on multiplie la masse linéique $\mu_{\mathrm{g}}$ par leur longueur cumulée $L_{\mathrm{g}}$.

$$
m = m_{\mathrm{tablier}} + n_{\mathrm{a}} m_{\mathrm{a}} + L_{\mathrm{g}}\mu_{\mathrm{g}}
$$

Les quatorze arches représentent 2 520 kg et les 150 mètres linéaires de garde-corps 2 250 kg. On ajoute ces deux masses à celle du tablier.

$$
\boxed{m = 184\,770\,\mathrm{kg}}
$$

Le poids propre est la charge permanente $G$ demandée. Sa valeur s’obtient en multipliant la masse par l’intensité de la pesanteur.

$$
G = mg
$$

Avec $g$ égal à $9{,}81\,\mathrm{N\cdot kg^{-1}}$, on obtient 1 812 593,7 N. On divise par 1 000 pour exprimer la force en kilonewtons.

$$
\boxed{G\simeq 1\,813\,\mathrm{kN}}
$$

### Q6

> [!INDICATION]
> Cherchez la catégorie d’usage qui cite explicitement les passerelles au tableau 3. Quelle surface de la travée reçoit cette charge ?

#### Solution

La charge d’exploitation traduit l’usage de la construction. Le tableau 3 du DTR5 cite les passerelles dans la catégorie C5, celle des espaces susceptibles d’accueillir des foules importantes. À cette catégorie correspond

$$
\boxed{q_k = 5\,\mathrm{kN\cdot m^{-2}}}
$$

On applique la charge à la surface de circulation de la travée. Le DTR4 indique une portée de 75 m et une largeur de 3,5 m. Avec $L_{\mathrm{tr}}$ et $\ell_{\mathrm{tr}}$ pour ces dimensions, l’aire chargée vaut

$$
A_{\mathrm{tr}} = L_{\mathrm{tr}}\ell_{\mathrm{tr}}
$$

Le produit $75\times3{,}5$ donne 262,5 m². La charge totale $Q$ s’obtient en multipliant la charge par mètre carré par cette surface.

$$
Q = q_k A_{\mathrm{tr}}
$$

$$
\boxed{Q = 1\,312{,}5\,\mathrm{kN}}
$$

> [!METHODE]
> L’unité de la donnée indique l’opération. Une charge en kilonewtons par mètre carré, multipliée par une aire en mètres carrés, donne une charge en kilonewtons.

### Q7

> [!INDICATION]
> Repérez dans le DTR4 le nombre de haubans. Appliquez à la charge ELU donnée l’hypothèse de répartition uniforme.

> [!INDICATION]
> Utilisez le diamètre réel de la référence indiquée au DTR6 pour calculer l’aire du disque. Dans quelles unités faut-il exprimer la force et l’aire pour obtenir des MPa ?

#### Solution

L’énoncé donne une charge globale à l’ELU de 4 700 kN qui tient déjà compte des charges permanentes, d’exploitation et climatiques. Le DTR4 indique $n_{\mathrm{h}}$ égal à 24 haubans. Avec le partage uniforme imposé, l’effort de traction dans chacun vaut

$$
F = \frac{F_{\mathrm{ELU}}}{n_{\mathrm{h}}}
$$

$$
\boxed{F\simeq 195{,}8\,\mathrm{kN}}
$$

On conserve la précision du quotient $4\,700/24$ pour la suite. Après conversion en newtons, on dispose d’environ 195 833 N par hauban. Le diamètre $d$ de la référence M30 est de 29,2 mm d’après le tableau 4 du DTR6. L’aire de la section circulaire s’exprime à partir de ce diamètre.

$$
S = \frac{\pi d^2}{4}
$$

$$
S\simeq 669{,}7\,\mathrm{mm^2}
$$

La contrainte est la force de traction rapportée à la section. Un newton par millimètre carré correspond à un mégapascal.

$$
\sigma = \frac{F}{S}
$$

$$
\boxed{\sigma\simeq 292{,}4\,\mathrm{MPa}}
$$

En arrondissant l’effort à 196 kN avant le calcul, on obtient environ 292,7 MPa, soit **293 MPa** au mégapascal près. Cette dernière valeur est celle que l’énoncé fixe pour la Q8.

> [!PIEGE]
> M30 est la référence du hauban. Utilisez la cote de diamètre donnée dans la colonne M30. Pour appliquer la formule de contrainte avec une section en millimètres carrés, multipliez la valeur de l’effort en kilonewtons par 1 000.

### Q8

> [!INDICATION]
> Imaginez que l’effort de traction soit retiré après avoir allongé le hauban. À quelle condition retrouve-t-il sa longueur initiale ? Repérez la grandeur correspondante pour la nuance choisie.

#### Solution

**La limite élastique correspond à la contrainte à partir de laquelle une déformation permanente apparaît.** Tant que le hauban reste dans le domaine élastique, la déformation due à la traction disparaît lorsque l’on retire l’effort.

Le tableau 5 du DTR6 donne une limite élastique de 520 MPa pour l’acier inoxydable S520. On compare cette valeur à la contrainte maximale de 293 MPa imposée par l’énoncé pour l’ELU.

$$
293\,\mathrm{MPa} < 520\,\mathrm{MPa}
$$

**Le choix du hauban satisfait le critère de résistance demandé à l’ELU.** La valeur de 25 % également donnée pour l’acier S520 caractérise son allongement après rupture. Le seuil à employer dans cette vérification est la limite élastique.

### Q9

> [!INDICATION]
> Repérez la mention « Max » et l’unité de la légende du DTR7. L’exigence du DTR3 exprime-t-elle le seuil en longueur ou en proportion de la longueur initiale ?

> [!INDICATION]
> Convertissez la longueur initiale dans l’unité du résultat simulé, puis exprimez la limite du DTR3 dans cette même unité.

#### Solution

À l’ELS, l’énoncé retient une charge globale de 3 300 kN. Le DTR7 donne une simulation du déplacement du hauban le plus long. Sur la légende de la figure 10, le type est « Déplacement », l’unité est le millimètre et le maximum donne l’allongement à relever.

$$
\boxed{\Delta L_{\max} = 9{,}235\,\mathrm{mm}}
$$

L’exigence « Allongement haubans » (1.2.3.2) du DTR3 fixe la limite à 0,1 % de la longueur initiale. Écrit sous forme décimale, ce pourcentage vaut 0,001. En appliquant ce facteur à la longueur initiale $L_0$ de 9,8 m, soit 9 800 mm, on obtient

$$
\Delta L_{\mathrm{adm}} = 0{,}001 L_0
$$

$$
\Delta L_{\mathrm{adm}} = 9{,}8\,\mathrm{mm}
$$

On compare les deux valeurs en millimètres.

$$
9{,}235\,\mathrm{mm} < 9{,}8\,\mathrm{mm}
$$

**L’exigence d’allongement est satisfaite à l’ELS.**

> [!METHODE]
> On peut également exprimer l’allongement simulé en pourcentage. Le rapport entre 9,235 mm et 9 800 mm vaut environ 0,0942 %. Cette valeur se compare directement au seuil de 0,1 %.

### Q10

> [!INDICATION]
> Appuyez la conclusion sur un aménagement qui facilite l’accès à la gare, sur le bilan photovoltaïque et sur un résultat pour chacun des états limites.

#### Solution

**La rénovation répond à des objectifs de développement durable.** La passerelle et ses ascenseurs améliorent l’accès aux quais, en particulier pour les personnes à mobilité réduite. L’articulation entre le train, les bus et le parking facilite les déplacements et sert l’objectif de redynamisation locale. Les ombrières ajoutent une production photovoltaïque équivalente à la consommation annuelle de 150 foyers, au-delà des 120 exigés.

**Les haubans M30 en acier S520 conviennent pour les deux vérifications effectuées.** À l’ELU, les 293 MPa restent sous la limite élastique de 520 MPa. À l’ELS, l’allongement simulé du hauban le plus long est de 9,235 mm pour un maximum admissible de 9,8 mm.

## Bilan

Pour préparer une vérification de ce type, relevez dans le diagramme des exigences la grandeur à contrôler, son seuil et le sens de la comparaison. Réunissez ensuite les documents qui permettent de calculer cette grandeur ou de la lire sur un résultat de simulation. À l’oral, citez la référence du document au moment où vous utilisez la valeur.

Pour retrouver l’énergie annuelle, multipliez l’irradiation journalière par la surface des panneaux et le nombre de jours. Pour calculer le poids, multipliez la masse par l’intensité de la pesanteur, puis convertissez les newtons en kilonewtons. Pour obtenir l’allongement admissible en millimètres, appliquez le pourcentage à la longueur initiale exprimée en millimètres. Dans un autre exercice de traction, divisez la force en newtons par la section calculée en mm² à partir du diamètre pour obtenir directement la contrainte en MPa.
