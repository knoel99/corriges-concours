# Bac général Terminale — Physique-chimie (spécialité) — jour 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1ad93b33ebf9eecddc3946a34fe63707615b0c89#diff-1306b576633dd0be84e81b2f1a2855feb7a55525f8b4840dff3c75c3a3799d76) |

## Présentation du sujet

L’épreuve dure 3 h 30 et comporte 30 questions réparties en trois exercices indépendants. La calculatrice est autorisée dans les conditions indiquées sur le sujet. L’annexe optique est à rendre avec la copie.

- **À la découverte de Saturne (11 points).** La construction de la lunette afocale conduit au calcul du grossissement. La diffraction fixe une autre limite de résolution. L’étude de Titan utilise ensuite la gravitation et le repère de Frenet.
- **Synthèse de l’arôme de banane (5 points).** Les formules topologiques et les spectres infrarouges permettent d’identifier les espèces. Le bilan de matière, le rendement et la dépense énergétique servent à comparer les trois protocoles.
- **Une formulation de l’aspirine (4 points).** Les couples acide-base expliquent les limites du titrage direct. Le dosage par étalonnage associe une lecture graphique, un bilan de quantité de matière et une comparaison tenant compte de l’incertitude.

Une répartition possible est de consacrer 1 h 45 au premier exercice, 50 min au deuxième et 40 min au troisième, puis 15 min aux vérifications. Les définitions, l’identification des fonctions et les lectures de prédominance sont des questions courtes. Les questions ouvertes sur la diffraction et sur la masse d’aspirine demandent de rédiger plusieurs étapes. En cas de blocage, lire une indication et reprendre le calcul avant de consulter la solution.

## Exercice 1 — À la découverte de Saturne (11 points)

### 1. Observation de Saturne par Huygens

Le centre optique laisse passer un rayon sans le dévier. Une lentille convergente forme l’image d’un point à l’infini dans son plan focal image, perpendiculaire à l’axe. Pour un point hors axe, la direction du faisceau incident fixe la position du point image dans ce plan.

### Q1

> [!INDICATION]
> Penser aux rayons reçus d’un même point très éloigné. Décrire ce que signifie la position de l’image à la sortie de la lunette.

#### Solution

Un point à l’infini envoie sur l’objectif un faisceau de rayons parallèles entre eux. Une **lunette afocale** fait ressortir de l’oculaire un faisceau parallèle pour chaque faisceau parallèle incident. Elle conjugue donc **un objet à l’infini et une image à l’infini**.

### Q2

> [!INDICATION]
> Partir de l’image finale à l’infini. Où doit se trouver l’objet de l’oculaire pour obtenir cette image ?

> [!INDICATION]
> Pour le point de l’objet situé sur l’axe, identifier d’abord son image par l’objectif. Utiliser ensuite la symétrie des foyers d’une lentille mince autour de son centre optique.

#### Solution

Le point $A$, situé à l’infini sur l’axe, a pour image par l’objectif le foyer image $F'_1$. Pour l’oculaire, ce point joue le rôle d’objet. Il doit se trouver au foyer objet de l’oculaire pour que l’image finale de $A$ soit à l’infini.

Sur l’annexe, **placer $F_2$ sur le point déjà marqué $F'_1$**. Reporter ensuite la distance $O_2F_2$ de l’autre côté de $O_2$, sur l’axe, pour placer **$F'_2$ du côté de la sortie**.

### Q3

> [!INDICATION]
> Parmi les deux rayons donnés, identifier celui dont le trajet reste rectiligne à travers l’objectif. Croiser ce trajet avec le plan dans lequel l’objectif forme son image.

> [!INDICATION]
> Une fois le point image trouvé, suivre chaque rayon jusqu’à l’oculaire. Un rayon auxiliaire passant par le centre de l’oculaire permet de trouver la direction de sortie.

#### Solution

1. Tracer le prolongement du rayon incident qui passe par $O_1$. Il coupe la perpendiculaire à l’axe tracée en $F'_1$ au point $B_1$. Le point $A_1$ est sur l’axe en $F'_1$. Quand on dispose la figure avec la lumière allant de gauche à droite, $B_1$ se trouve sous l’axe.
2. Relier le point d’incidence de l’autre rayon sur l’objectif à $B_1$. Les deux trajets issus de l’objectif se croisent en $B_1$. Prolonger chacun jusqu’à l’oculaire et marquer les points d’incidence.
3. Tracer la droite $(B_1O_2)$ comme construction auxiliaire. Le rayon qui suit cette droite traverse $L_2$ sans déviation. Comme $B_1$ est dans le plan focal objet de $L_2$, tous les rayons issus de ce point ressortent dans cette même direction. Tracer **à partir de chacun des points d’incidence sur $L_2$ une parallèle à $(B_1O_2)$** vers la sortie.

Le segment $A_1B_1$ représente **l’image intermédiaire renversée**. Les flèches sur les rayons indiquent la propagation de l’objectif vers l’oculaire.

> [!METHODE]
> Pour une construction à deux lentilles, traiter la première image comme l’objet de la deuxième lentille. Le rayon par le centre optique peut servir de construction auxiliaire même lorsque l’énoncé donne d’autres rayons.

### Q4

> [!INDICATION]
> Sur la figure 4, repérer les extrémités utilisées pour mesurer la longueur du tube. En déduire la vraie séparation entre les centres des lentilles.

> [!INDICATION]
> Comparer cette séparation à celle imposée par le placement des foyers à la Q2.

#### Solution

L’oculaire est à l’extrémité du tube et l’objectif se trouve en retrait de $\ell=36\,\mathrm{cm}$ par rapport à l’autre extrémité. Pour un tube de longueur $L=372\,\mathrm{cm}$, on obtient

$$
O_1O_2=L-\ell
$$

$$
O_1O_2=336\,\mathrm{cm}
$$

Si $F'_1$ et $F_2$ sont confondus, la distance entre les lentilles est la somme des deux distances focales positives. Avec $f'_1=329\,\mathrm{cm}$ et $f'_2=7{,}0\,\mathrm{cm}$, cette somme vaut

$$
f'_1+f'_2=336\,\mathrm{cm}
$$

L’égalité à la précision des données permet de **considérer la lunette comme afocale**.

### Q5

> [!INDICATION]
> Retrouver la direction émergente associée à chacun des points $A$ et $B$. Reporter les deux directions en un point commun pour marquer l’angle.

#### Solution

Le rayon associé à $A$ suit l’axe optique. La direction émergente du faisceau issu de $B$ est celle du rayon auxiliaire qui passe par $O_2$. Sur la figure A1, **tracer l’arc $\theta'$ en $O_2$, du côté de la sortie, entre la demi-droite axiale et le prolongement de $B_1O_2$**. C’est l’écart entre les deux directions de visée dans l’image finale.

### Q6

> [!INDICATION]
> Repérer l’angle apparent de départ et l’angle apparent d’arrivée. Le grossissement doit indiquer par quel facteur le premier a été multiplié.

#### Solution

L’angle de départ est $\theta$, mesuré pour une observation à l’œil nu. L’angle vu à travers la lunette est $\theta'$. En utilisant les valeurs positives de ces deux angles, on obtient

$$
\boxed{G_{\mathrm{Huy}}=\frac{\theta'}{\theta}}
$$

Ce rapport est sans unité. Un grossissement supérieur à un correspond à une augmentation de l’angle apparent.

### Q7

> [!INDICATION]
> Dans les deux triangles rectangles construits de part et d’autre du plan focal commun, repérer la hauteur partagée et les côtés adjacents aux angles.

> [!INDICATION]
> Écrire les tangentes, puis utiliser l’approximation des petits angles en radians au moment de former le rapport.

#### Solution

Le rayon passant par $O_1$ conserve sa direction initiale. L’angle en $O_1$ du triangle rectangle $O_1A_1B_1$ a donc pour mesure $\theta$.

Du côté de l’oculaire, le rayon passant par $O_2$ fixe l’angle de sortie. Dans le triangle $O_2A_1B_1$, l’angle aigu en $O_2$ a pour mesure $\theta'$.

Les deux triangles ont pour côté opposé $A_1B_1$. Les côtés adjacents sont les distances focales correspondantes.

$$
\tan\theta=\frac{A_1B_1}{f'_1}
$$

$$
\tan\theta'=\frac{A_1B_1}{f'_2}
$$

La hauteur commune se simplifie quand on divise la seconde relation par la première.

$$
\frac{\tan\theta'}{\tan\theta}=\frac{f'_1}{f'_2}
$$

Avec la convention des petits angles du sujet, le rapport des tangentes est assimilé au rapport des angles.

$$
\boxed{G_{\mathrm{Huy}}=\frac{f'_1}{f'_2}}
$$

### Q8

> [!INDICATION]
> Appliquer la relation obtenue en exprimant les deux distances focales dans la même unité.

#### Solution

La focale de l’objectif est de $329\,\mathrm{cm}$ et celle de l’oculaire de $7{,}0\,\mathrm{cm}$. Les centimètres se simplifient dans le quotient.

$$
G_{\mathrm{Huy}}=\frac{329\,\mathrm{cm}}{7{,}0\,\mathrm{cm}}
$$

$$
\boxed{G_{\mathrm{Huy}}=47}
$$

### Q9

> [!INDICATION]
> Sur la figure 5, identifier les côtés opposé et adjacent à l’angle sous lequel l’espace $AB$ est vu depuis la Terre.

> [!INDICATION]
> Partir de l’angle sans instrument, calculer celui perçu à travers la lunette, puis utiliser le seuil donné pour l’œil.

#### Solution

Dans le triangle de visée, le côté opposé mesure $D_{A-B}$ et le côté adjacent $D_{\mathrm{T-S}}$. Le rapport des distances vaut la tangente de l’angle. Avec l’approximation des petits angles,

$$
\theta\simeq\frac{D_{A-B}}{D_{\mathrm{T-S}}}
$$

Les distances $3{,}17\times10^4\,\mathrm{km}$ et $1{,}42\times10^9\,\mathrm{km}$ sont déjà exprimées dans la même unité.

$$
\theta\simeq2{,}23\times10^{-5}\,\mathrm{rad}
$$

La lunette augmente l’angle apparent selon

$$
\theta'=G_{\mathrm{Huy}}\theta
$$

$$
\theta'\simeq1{,}0\times10^{-3}\,\mathrm{rad}
$$

Le seuil de l’œil est de $3{,}0\times10^{-4}\,\mathrm{rad}$. L’angle de sortie le dépasse. **Le critère visuel est donc satisfait avec la lunette de Huygens.**

### 2. Prise en compte de la diffraction dans l’observation astronomique

L’objectif transforme l’image d’une source ponctuelle en tache de diffraction. À longueur d’onde fixée, une ouverture plus grande donne une tache angulairement plus petite. Le critère de séparation de deux taches se formule pour les directions d’incidence sur l’objectif.

### Q10

> [!INDICATION]
> Pour chaque lunette, calculer l’angle caractéristique de diffraction en exprimant la longueur d’onde et le diamètre dans la même unité.

> [!INDICATION]
> Revenir à l’angle sous lequel l’écart est vu depuis la Terre pour appliquer le critère de diffraction. Examiner séparément ce que le grossissement change pour l’œil.

#### Solution

L’écart angulaire des directions incidentes est $\theta\simeq2{,}23\times10^{-5}\,\mathrm{rad}$. Il doit atteindre ou dépasser l’angle caractéristique de l’objectif pour que les deux taches soient résolues. Cet angle est donné par

$$
\theta_{\mathrm{diff}}=1{,}22\frac{\lambda}{a}
$$

Pour $\lambda=550\times10^{-9}\,\mathrm m$, le diamètre de $29{,}0\times10^{-3}\,\mathrm m$ de Galilée donne

$$
\theta_{\mathrm{diff,Gal}}\simeq2{,}31\times10^{-5}\,\mathrm{rad}
$$

Avec le diamètre de $51{,}0\times10^{-3}\,\mathrm m$ de Huygens, on obtient

$$
\theta_{\mathrm{diff,Huy}}\simeq1{,}32\times10^{-5}\,\mathrm{rad}
$$

Sur les valeurs nominales, la limite de Galilée dépasse légèrement l’écart à résoudre. Pour Huygens, l’écart à résoudre est supérieur à la limite. Les deux grossissements amènent l’angle apparent au-dessus du seuil de l’œil. Celui de Galilée l’amène de justesse à $3{,}1\times10^{-4}\,\mathrm{rad}$.

**La diffraction à l’objectif empêche la lunette de Galilée de séparer la surface du premier anneau. Les deux conditions de résolution sont remplies pour Huygens.**

> [!PIEGE]
> Pour la diffraction, prendre l’angle incident entre les deux directions. Pour le seuil de résolution de l’œil, prendre l’angle apparent à la sortie.

### 3. Découverte de Titan par Huygens

Le repère de Frenet suit le satellite. Le vecteur unitaire tangent est orienté dans le sens du mouvement. Le vecteur unitaire normal est dirigé vers le centre de la trajectoire circulaire. La composante tangentielle de l’accélération décrit la variation de la valeur de la vitesse et la composante normale traduit le changement de direction.

### Q11

> [!INDICATION]
> Calculer le temps écoulé entre deux observations d’une même position. Relier ce temps à l’unité utilisée pour avancer d’une graduation à la suivante.

#### Solution

Du 25 mars au 10 avril, on compte 16 jours. Le même intervalle sépare le 3 et le 19 avril, puis le 13 et le 29 avril. Ces retours donnent une **période d’environ 16 jours**. Sur son schéma, Huygens utilise donc **16 parts égales pour représenter une révolution**, à raison d’une part par jour environ. Le passage de la graduation 12 le 25 mars à la graduation 13 le 26 mars illustre ce choix.

### Q12

> [!INDICATION]
> Rappeler la loi de gravitation pour deux masses séparées de la distance $R$. Choisir le vecteur unitaire porté par la droite qui relie le satellite au centre de la planète, puis fixer le signe.

#### Solution

La force exercée par Saturne sur Titan est portée par la droite $(ST)$, avec $S$ le centre de Saturne et $T$ la position de Titan. L’attraction est dirigée de $T$ vers $S$. Dans le repère indiqué, ce sens correspond à celui de $\vec u_n$. La loi de gravitation universelle donne

$$
\boxed{\vec F_{\mathrm{S}\to\mathrm{T}}=\frac{G M_{\mathrm S}M_{\mathrm T}}{R^2}\,\vec u_n}
$$

Le coefficient de $\vec u_n$ est positif puisqu’il est égal à la norme de la force.

### Q13

> [!INDICATION]
> Écrire la deuxième loi de Newton pour Titan dans le référentiel galiléen donné et projeter cette loi selon la tangente et la normale.

> [!INDICATION]
> Dans l’expression de l’accélération en repère de Frenet, repérer la composante qui contient la dérivée de la vitesse et celle qui contient le rayon.

#### Solution

On prend Titan pour système et on modélise l’action exercée sur lui par la force gravitationnelle de Saturne seule. Le référentiel saturnocentrique est supposé galiléen.

$$
M_{\mathrm T}\vec a=\vec F_{\mathrm{S}\to\mathrm{T}}
$$

Sur une trajectoire circulaire de rayon $R$, la décomposition de l’accélération donne

$$
\vec a=\frac{\mathrm dv}{\mathrm dt}\,\vec u_t+\frac{v^2}{R}\,\vec u_n
$$

La force étant normale, sa projection selon $\vec u_t$ est nulle.

$$
M_{\mathrm T}\frac{\mathrm dv}{\mathrm dt}=0
$$

La norme $v$ de la vitesse reste constante. **Le mouvement circulaire est uniforme.** La projection selon $\vec u_n$ établit

$$
M_{\mathrm T}\frac{v^2}{R}=\frac{G M_{\mathrm S}M_{\mathrm T}}{R^2}
$$

On simplifie par $M_{\mathrm T}$ et l’on prend la racine positive, car $v$ est une norme.

$$
\boxed{v=\sqrt{\frac{G M_{\mathrm S}}{R}}}
$$

> [!METHODE]
> Sur une trajectoire courbe, une vitesse de norme constante est compatible avec une accélération dirigée vers l’intérieur de la courbure. Les deux projections de la deuxième loi de Newton renseignent sur des aspects différents du mouvement.

### Q14

> [!INDICATION]
> La période est le temps mis pour parcourir un tour. Utiliser la longueur de l’orbite de rayon $R$ et le résultat de la Q13.

> [!INDICATION]
> Mettre le rayon en mètres pour l’application numérique. Convertir ensuite les deux périodes dans une même unité pour évaluer leur écart.

#### Solution

Titan parcourt la distance $2\pi R$ en une période. Son mouvement est uniforme, donc

$$
T_{\mathrm{Kep}}=\frac{2\pi R}{v}
$$

$$
\boxed{T_{\mathrm{Kep}}=2\pi\sqrt{\frac{R^3}{G M_{\mathrm S}}}}
$$

Avec $R=1{,}22\times10^9\,\mathrm m$ et la masse de Saturne de l’énoncé, on obtient

$$
T_{\mathrm{Kep}}\simeq1{,}38\times10^6\,\mathrm s
$$

Un jour compte $86\,400\,\mathrm s$. En conservant les chiffres intermédiaires pour la conversion, on trouve environ $15{,}92\,\mathrm j$, soit **$15{,}9\,\mathrm j$ à trois chiffres significatifs**. La durée « 15 jours 23 heures 13 minutes » vaut environ $15{,}97\,\mathrm j$. Le calcul donne une période plus courte d’environ une heure, soit un écart relatif de l’ordre de $0{,}3\,\%$. **La période calculée est proche de la période historique.**

## Exercice 2 — Synthèse de l’arôme de banane (5 points)

### 1. Identification des espèces mises en jeu dans la réaction

Dans une formule topologique, les sommets et les extrémités de traits sans symbole atomique représentent des carbones. Leurs hydrogènes sont implicites. Un spectre de transmittance présente un creux là où une liaison absorbe le rayonnement infrarouge.

### Q1

> [!INDICATION]
> Repartir des formules semi-développées. Repérer le squelette de chaque chaîne et la position du groupe méthyle avant de supprimer les symboles des carbones et de leurs hydrogènes.

> [!INDICATION]
> Examiner l’environnement immédiat de chaque oxygène. Les atomes à entourer comprennent parfois un carbone et plusieurs oxygènes.

#### Solution

Les points marquent les carbones implicites. Pour la chaîne issue du 3-méthylbutan-1-ol, le carbone lié à l’oxygène est le premier de la chaîne principale et la ramification méthyle se trouve sur le troisième.

```text
3-méthylbutan-1-ol

●       ●
 ╲     ╱ ╲
  ●───●   OH
  │
  ●

Acide éthanoïque

    O
    ║
●───●─OH

Éthanoate de 3-méthylbutyle

    O
    ║   ●       ●
    ║  ╱ ╲     ╱
●───●─O   ●───●
              │
              ●
```

| Espèce | Groupe à entourer sur le dessin | Famille |
|---|---|---|
| 3-méthylbutan-1-ol | Hydroxyle $\mathrm{-OH}$ | **Alcool** |
| Acide éthanoïque | Carboxyle $\mathrm{-C(=O)-OH}$ | **Acide carboxylique** |
| Éthanoate de 3-méthylbutyle | Groupe ester $\mathrm{-C(=O)-O-}$ | **Ester** |

Le groupe carboxyle du deuxième dessin inclut l’oxygène de la double liaison. Dans le troisième dessin, l’oxygène lié simplement au carbone du carbonyle fait aussi partie du groupe caractéristique.

### Q2

> [!INDICATION]
> Écrire la formule brute de chacun des trois composés. Utiliser la conservation de chaque élément pour trouver la formule de $P$.

#### Solution

L’alcool a pour formule brute $\mathrm{C_5H_{12}O}$ et l’acide pour formule $\mathrm{C_2H_4O_2}$. L’ester a pour formule $\mathrm{C_7H_{14}O_2}$. Les coefficients des réactifs et de l’ester valent un.

| Élément | Total dans les réactifs | Dans l’ester | Atomes restant dans $P$ |
|---|---:|---:|---:|
| Carbone | 7 | 7 | 0 |
| Hydrogène | 16 | 14 | 2 |
| Oxygène | 3 | 2 | 1 |

**Le produit $P$ est l’eau**, de formule $\mathrm{H_2O}$. Le bilan de l’estérification s’écrit

$$
\mathrm{C_5H_{12}O}+\mathrm{C_2H_4O_2}\rightleftharpoons\mathrm{C_7H_{14}O_2}+\mathrm{H_2O}
$$

### Q3

> [!INDICATION]
> Chercher une liaison présente dans les deux molécules, puis une liaison portée par une seule. Pour distinguer les bandes, observer leur largeur et leur position.

#### Solution

Les deux molécules possèdent une liaison $\mathrm{C{=}O}$, cohérente avec la bande forte et fine vers $1\,700\,\mathrm{cm^{-1}}$ dans chaque spectre.

Le spectre A montre en plus un large creux autour de $3\,000\,\mathrm{cm^{-1}}$. Il s’étend jusqu’à environ $3\,500\,\mathrm{cm^{-1}}$, au-delà de la limite de $3\,100\,\mathrm{cm^{-1}}$ donnée pour les liaisons $\mathrm{C-H}$.

Cette bande large recouvre une partie de la plage de $3\,200$ à $3\,700\,\mathrm{cm^{-1}}$ indiquée pour la liaison $\mathrm{O-H}$ de l’acide.
Le spectre B montre des absorptions plus resserrées dans la zone des liaisons $\mathrm{C-H}$ et aucune bande large comparable.

**Le spectre A correspond à l’acide éthanoïque et le spectre B à l’éthanoate de 3-méthylbutyle.**

> [!PIEGE]
> Plusieurs fonctions organiques contiennent un carbonyle. Une seconde bande caractéristique peut être nécessaire pour les distinguer.

### 2. Comparaison de protocoles de synthèse

Le rendement est le rapport de la quantité de produit isolé à la quantité maximale déduite du réactif limitant. On peut aussi comparer les masses de ce même produit. Une comparaison de protocoles utilise également les opérations nécessaires, les réactifs auxiliaires et l’énergie consommée.

### Q4

> [!INDICATION]
> Pour chaque étape, repérer ce qui arrive au produit recherché dans le ballon puis lors des lavages.

#### Solution

L’**étape 2 est la transformation chimique** par chauffage à reflux. Elle permet la formation de l’ester. L’**étape 3 est l’isolement de l’ester**. Les lavages et la séparation des phases éliminent des espèces solubles dans l’eau. Le sulfate de magnésium anhydre absorbe l’eau encore présente dans la phase organique.

### Q5

> [!INDICATION]
> À partir des quelques gouttes ajoutées, réfléchir à l’effet de cette espèce sur la vitesse et à son devenir au cours de la réaction.

#### Solution

Un **catalyseur augmente la vitesse de la transformation**. Il participe à des étapes du mécanisme et se retrouve régénéré, de sorte que sa consommation est nulle dans l’équation-bilan. L’acide sulfurique concentré joue ici ce rôle. Son effet porte sur le temps nécessaire pour que le système atteigne son équilibre.

### Q6

> [!INDICATION]
> Relier le chauffage à la vitesse de réaction et suivre le trajet de la vapeur lorsqu’elle atteint le réfrigérant.

#### Solution

Le chauffage élève la température du mélange et **accélère l’estérification**. Les vapeurs montent dans le réfrigérant, refroidissent, se condensent et retombent dans le ballon. Le reflux permet de maintenir le mélange chaud en **limitant la perte d’espèces volatiles**.

### Q7

> [!INDICATION]
> Parmi les couples donnés pour l’ion hydrogénocarbonate, choisir celui dans lequel cet ion capte un proton. Identifier une espèce encore présente dans le mélange et capable de le fournir.

> [!INDICATION]
> Après cette réaction, chercher parmi les produits l’espèce qui donne les bulles et celle qui passe dans la phase aqueuse.

#### Solution

L’acide éthanoïque initialement en excès peut subsister dans le mélange. L’ion hydrogénocarbonate joue ici le rôle de base du couple associé au dioxyde de carbone et à l’eau. Il réagit avec l’acide résiduel selon

$$
\mathrm{CH_3COOH}+\mathrm{HCO_3^-}\longrightarrow\mathrm{CH_3COO^-}+\mathrm{CO_2}+\mathrm{H_2O}
$$

Le gaz observé est **le dioxyde de carbone**. Le lavage transforme l’acide résiduel en ions éthanoate, qui rejoignent la phase aqueuse, et peut aussi neutraliser l’acidité résiduelle due au catalyseur. L’ester étant très peu soluble dans l’eau salée d’après le tableau, le premier lavage favorise sa récupération dans la phase organique.

### Q8

> [!INDICATION]
> Pour chaque réactif pur, passer du volume à la masse en utilisant sa densité, puis à la quantité de matière par la masse molaire.

> [!INDICATION]
> Comparer les quantités corrigées des coefficients stœchiométriques. À partir de la quantité maximale d’ester, exprimer la masse maximale et former le rapport qui définit le rendement.

#### Solution

La densité d’un liquide est le rapport de sa masse volumique à celle de l’eau. On prend $\rho_{\mathrm{eau}}\simeq1{,}00\,\mathrm{g\,mL^{-1}}$. La quantité initiale d’un réactif pur s’exprime donc par

$$
n_0=\frac{d\,\rho_{\mathrm{eau}}V}{M}
$$

Pour le 3-méthylbutan-1-ol, le volume est $22\,\mathrm{mL}$ et la densité $0{,}81$.

$$
n_{0,\mathrm{alcool}}=\frac{0{,}81\,(1{,}00\,\mathrm{g\,mL^{-1}})\,(22\,\mathrm{mL})}{88{,}2\,\mathrm{g\,mol^{-1}}}
$$

$$
n_{0,\mathrm{alcool}}\simeq0{,}202\,\mathrm{mol}
$$

Pour l’acide éthanoïque, le volume est $15\,\mathrm{mL}$ et la densité $1{,}05$.

$$
n_{0,\mathrm{acide}}=\frac{1{,}05\,(1{,}00\,\mathrm{g\,mL^{-1}})\,(15\,\mathrm{mL})}{60{,}0\,\mathrm{g\,mol^{-1}}}
$$

$$
n_{0,\mathrm{acide}}\simeq0{,}263\,\mathrm{mol}
$$

Les coefficients stœchiométriques des réactifs sont égaux à un. **Le 3-méthylbutan-1-ol est limitant** et fixe la quantité maximale d’ester.

$$
m_{\mathrm{th}}=n_{0,\mathrm{alcool}}M_{\mathrm{ester}}
$$

$$
m_{\mathrm{th}}\simeq26{,}3\,\mathrm{g}
$$

La masse isolée est $m_B=19{,}7\,\mathrm g$. Le quotient compare les masses du même composé.

$$
\eta_A=\frac{m_B}{m_{\mathrm{th}}}
$$

$$
\boxed{\eta_A\simeq75\,\%}
$$

> [!METHODE]
> La densité est sans unité. Multiplier par la masse volumique de référence, dans une unité compatible avec les volumes, avant de calculer une quantité de matière.

### Q9

> [!INDICATION]
> Retrouver l’énergie à partir de la puissance constante et de la durée. Exprimer les énergies de chauffage dans la même unité pour la comparaison.

#### Solution

Une puissance d’un watt correspond à un joule par seconde. Pour $P=800\,\mathrm W$ et $\Delta t=30\,\mathrm s$, l’énergie utilisée vaut

$$
E_B=P\Delta t
$$

$$
\boxed{E_B=2{,}4\times10^4\,\mathrm J}
$$

Le chauffe-ballon de A ou de C consomme $4{,}1\times10^5\,\mathrm J$ pendant son fonctionnement. Le rapport des énergies de chauffage vaut

$$
\frac{E_A}{E_B}\simeq17
$$

**Le chauffage dans A et C demande environ 17 fois l’énergie du chauffage de B.**

### Q10

> [!INDICATION]
> Associer aux principes de la figure 1 les données de rendement, de consommation énergétique et de sécurité. Chercher ensuite les différences entre les trois protocoles.

#### Solution

| Protocole | Rendement | Énergie de chauffage | Solvant ajouté à l’étape 2 |
|---|---:|---:|---|
| A | Environ $75\,\%$ | $4{,}1\times10^5\,\mathrm J$ | Aucun |
| B | $87\,\%$ | $2{,}4\times10^4\,\mathrm J$ | Aucun |
| C | $85\,\%$ | $4{,}1\times10^5\,\mathrm J$ | Cyclohexane |

**Le protocole B est le mieux adapté aux principes de chimie verte présentés.** Il limite la dépense énergétique et offre le meilleur rendement. Il évite l’ajout du cyclohexane, dont les pictogrammes indiquent notamment l’inflammabilité et le danger pour le milieu aquatique. Le recours à l’acide sulfurique comme catalyseur est commun aux trois protocoles. Dans C, le Dean-Stark permet de retirer l’eau au fur et à mesure et favorise la formation d’ester, avec une dépense de chauffage supérieure à celle de B.

## Exercice 3 — Une formulation de l’aspirine (4 points)

Dans un couple acide-base, l’acide peut céder un proton et sa base conjuguée peut le capter. La forme majoritaire à un pH donné se lit à partir du $\mathrm{p}K_{\mathrm a}$ ou du diagramme fourni. Pour une solution étalon suffisamment diluée, à longueur d’onde et à cuve fixées, la loi de Beer–Lambert relie l’absorbance à la concentration par une proportionnalité.

### Q1

> [!INDICATION]
> Identifier le groupe de l’acide acétylsalicylique qui cède un proton. Conserver la position relative des deux substituants sur le noyau benzénique.

#### Solution

Le groupe carboxyle $\mathrm{-COOH}$ devient le groupe carboxylate $\mathrm{-COO^-}$. L’autre substituant est le groupe $\mathrm{-O-C(=O)-CH_3}$, lié au cycle par un oxygène.

Les substituants occupent deux carbones adjacents du cycle, en positions **ortho**. La charge négative s’écrit sur un oxygène du carboxylate. Le cercle marque le noyau aromatique.

```text
               C(=O)–O⁻
               │
               C
             ╱   ╲
           CH  ○  C─O─C(=O)─CH₃
           │      │
           CH     CH
             ╲   ╱
               CH
```

### Q2

> [!INDICATION]
> Examiner les fonctions portées par la DL-lysine sous la forme moléculaire dessinée dans le tableau. Repérer le carbone voisin du groupe carbonyle.

#### Solution

Dans $\mathrm{H_2N-(CH_2)_4-CH(NH_2)-COOH}$, on trouve le carboxyle $\mathrm{-COOH}$ et un groupe amino $\mathrm{-NH_2}$ sur le carbone adjacent au carboxyle. Ces deux groupes caractérisent ici un **acide aminé**, plus précisément un acide $\alpha$-aminé. Le second groupe amino appartient à la chaîne latérale.

### Q3

> [!INDICATION]
> Pour l’aspirine, situer le pH de la solution par rapport au $\mathrm{p}K_{\mathrm a}$ du couple.

> [!INDICATION]
> Pour la lysine, repérer le domaine du diagramme qui contient ce pH et compter les charges du groupe carboxylique et des deux groupes amino.

#### Solution

Le pH de $5{,}0$ dépasse le $\mathrm{p}K_{\mathrm a}$ de $3{,}5$ du couple acide acétylsalicylique et ion acétylsalicylate. **L’ion acétylsalicylate est donc prédominant.** Si l’on note $\mathrm{AH}$ l’acide et $\mathrm{A^-}$ sa base conjuguée, l’écart entre pH et $\mathrm{p}K_{\mathrm a}$ donne

$$
\frac{[\mathrm{A^-}]}{[\mathrm{AH}]}=10^{\mathrm{pH}-\mathrm{p}K_{\mathrm a}}
$$

$$
\frac{[\mathrm{A^-}]}{[\mathrm{AH}]}\simeq32
$$

Pour la DL-lysine, $5{,}0$ appartient au domaine compris entre $2{,}2$ et $9{,}2$. Les deux groupes amino sont protonés et le groupe carboxyle est déprotoné. La forme majoritaire est **$\mathrm{H_3N^+-(CH_2)_4-CH(NH_3^+)-COO^-}$**, de charge totale $+1$.

### Q4

> [!INDICATION]
> Dans chaque forme prédominante trouvée, chercher un site qui peut capter un proton lorsque le pH diminue.

#### Solution

Avec un acide fort, le titrant apporte des ions $\mathrm{H_3O^+}$. L’ion acétylsalicylate $\mathrm{A^-}$ peut capter un proton selon l’équilibre

$$
\mathrm{A^-}+\mathrm{H_3O^+}\rightleftharpoons\mathrm{AH}+\mathrm{H_2O}
$$

La forme majoritaire de la DL-lysine, notée $\mathrm{Lys^+}$, porte aussi un carboxylate susceptible de fixer un proton. Elle devient alors le dication $\mathrm{Lys^{2+}}$.

$$
\mathrm{Lys^+}+\mathrm{H_3O^+}\rightleftharpoons\mathrm{Lys^{2+}}+\mathrm{H_2O}
$$

À $\mathrm{pH}=2{,}2$, les formes $\mathrm{Lys^+}$ et $\mathrm{Lys^{2+}}$ sont en proportions égales. Pour l’aspirine, la relation de la Q3 donne alors

$$
\frac{[\mathrm{A^-}]}{[\mathrm{AH}]}=10^{2{,}2-3{,}5}\simeq0{,}05
$$

La protonation de la lysine est donc déjà bien avancée alors que celle de l’ion acétylsalicylate reste incomplète.

**Cette consommation de titrant par les deux espèces empêche de déterminer directement la quantité d’acétylsalicylate par titrage à l’acide fort.**

### Q5

> [!INDICATION]
> Choisir sur le spectre la longueur d’onde où le signal est le plus sensible à la concentration. Lire ensuite la couleur complémentaire de cette radiation sur le cercle.

#### Solution

Le maximum d’absorbance du spectre de la figure 2 se situe vers **$530\,\mathrm{nm}$**. À cette longueur d’onde, une variation de concentration entraîne une variation d’absorbance plus grande que si l’on mesurait dans une zone faiblement absorbée.

Cette longueur d’onde appartient au secteur vert du cercle fourni. La couleur complémentaire se trouve dans le secteur opposé, qui est le rouge. **La solution contenant B apparaît rouge selon le cercle chromatique du sujet.**

### Q6

> [!INDICATION]
> Lire sur la droite d’étalonnage la concentration de B qui correspond à l’absorbance mesurée. Prendre garde à l’unité de l’axe des abscisses.

> [!INDICATION]
> Déterminer la quantité de B dans la fiole de mesure, puis utiliser la stœchiométrie et le rapport des volumes pour retrouver la quantité correspondant au sachet entier.

> [!INDICATION]
> À partir de la masse molaire appropriée, calculer une masse équivalente. Rapporter son écart à la valeur de la notice à l’incertitude-type.

#### Solution

Les points de la figure 3 sont voisins d’une droite passant par l’origine, conformément à la loi de Beer–Lambert aux concentrations étudiées.

$$
A=k c_B
$$

On trace cette droite, on reporte $A=0{,}80$ horizontalement puis on projette le point d’intersection sur l’axe des concentrations. La pente est d’environ $0{,}77\,\mathrm{L\,mmol^{-1}}$. On lit ainsi environ $1{,}04\,\mathrm{mmol\,L^{-1}}$ pour S.

$$
c_B\simeq1{,}04\times10^{-3}\,\mathrm{mol\,L^{-1}}
$$

La solution S a le volume $V_3=50{,}0\,\mathrm{mL}$. La quantité de B produite dans cette fiole vaut

$$
n_B=c_B V_3
$$

$$
n_B\simeq5{,}2\times10^{-5}\,\mathrm{mol}
$$

Les transformations qui conduisent de l’aspirine au salicylate puis à B sont totales et se font dans des proportions un pour un. La quantité $n_B$ est donc égale à la quantité de salicylate dans le prélèvement de volume $V_2=5{,}0\,\mathrm{mL}$. Le volume total $V_1=250\,\mathrm{mL}$ est 50 fois le volume prélevé.

$$
n_{\mathrm{sachet}}=n_B\frac{V_1}{V_2}
$$

$$
n_{\mathrm{sachet}}\simeq2{,}6\times10^{-3}\,\mathrm{mol}
$$

La notice exprime la teneur en équivalent d’acide acétylsalicylique. On utilise donc la masse molaire de cet acide, $M_{\mathrm{AH}}=180{,}2\,\mathrm{g\,mol^{-1}}$.

$$
m_{\mathrm{exp}}=n_{\mathrm{sachet}}M_{\mathrm{AH}}
$$

$$
m_{\mathrm{exp}}\simeq4{,}7\times10^2\,\mathrm{mg}
$$

On compare cette masse expérimentale à $m_{\mathrm{ref}}=500\,\mathrm{mg}$. L’incertitude-type vaut $u(m)=30\,\mathrm{mg}$. Le quotient de comparaison est

$$
z=\frac{|m_{\mathrm{exp}}-m_{\mathrm{ref}}|}{u(m)}
$$

$$
z\simeq1
$$

L’écart représente environ une incertitude-type. Le critère usuel de compatibilité correspond à un écart normalisé inférieur ou égal à deux. **La mesure est donc compatible avec les $500\,\mathrm{mg}$ annoncés sur la notice.**

> [!METHODE]
> Dans un dosage avec prélèvement, annoter chaque concentration et chaque quantité de matière avec la fiole où elle est définie. Le facteur de dilution entre deux solutions relie leurs concentrations. Le rapport du volume total au volume prélevé permet de retrouver la quantité initiale totale.

## Bilan

- Pour une lunette afocale, partir du plan focal commun, puis relier les triangles par la hauteur de l’image intermédiaire. Comparer chaque seuil angulaire à l’angle défini au bon endroit du montage.
- Pour un mouvement circulaire sous l’action d’une force centrale, projeter la deuxième loi de Newton dans le repère de Frenet. La projection normale relie la vitesse au rayon de l’orbite.
- Pour une synthèse, reconnaître les groupes caractéristiques sur les formules, puis utiliser les spectres pour les distinguer. Déterminer le réactif limitant avant le rendement, puis rapprocher ce rendement des coûts en énergie et en solvant.
- Pour un dosage, suivre la quantité de matière de l’espèce recherchée à travers les transformations et les prélèvements. Comparer la masse obtenue à la référence avec un écart dans la même unité que l’incertitude-type.
