# Bac technologique STI2D — Le sujet de l'épreuve au format Pdf 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/eb63cb173fa4af64d7fc879847bc85627ab5381b#diff-0a45f6b76fb9e1a0e0c900500c47b2363c0ef5d1983d352329d382cccd3422cb) |

## Présentation du sujet

À Pagny-sur-Moselle, la turbine Kaplan fournit 330 kW grâce au dénivelé entre le canal et la Moselle. Comment exploiter le reste du débit autorisé tout en laissant passer les poissons ? Comment garder la prise d'eau de la Kaplan dégagée ?

L'épreuve d'enseignements technologiques transversaux (16ET2D) dure **4 h**, coefficient 8. La calculatrice est autorisée. Les deux parties sont indépendantes et les huit documents réponses sont à rendre avec la copie.

- **Partie 1, 3 h, Q1.1 à Q1.23.** Réserver environ 30 min au choix de la turbine, 55 min aux efforts et aux fondations, 35 min à la chaîne de puissance, 25 min au réseau et 35 min au bilan économique et environnemental.
- **Partie 2, 1 h, Q2.1 à Q2.7.** Consacrer environ 35 min au fonctionnement du dégrilleur, aux sondes et au cycle des vérins, puis 25 min à la simulation, à la conclusion et à la relecture.

Le tracé des forces en Q1.7 et les branches simultanées en Q2.4 demandent du soin. En cas de blocage en Q1.7, les charges données au DR3 permettent de poursuivre. Les lectures du DT8, du schéma réseau et du DT9 restent indépendantes de la statique.

## Partie 1 — Comment augmenter la production d'une énergie renouvelable tout en préservant la biodiversité et en respectant la réglementation ?

Pour choisir une seconde machine, il faut déterminer la part du débit autorisé que la Kaplan utilise déjà.

**Rappel de cours.** À puissance constante, l'énergie produite en kWh est le produit de la puissance en kW par la durée en heures.

### Q1.1

> [!INDICATION]
> Sur le second feuillet du DT1, repérer les deux barres de la filière hydraulique. Quelle année sert de référence pour exprimer la hausse en pourcentage ?

> [!INDICATION]
> Chercher la seconde action dans les perspectives de développement du premier feuillet. Pour les contraintes, rapprocher le passage sur les débits réservés, en fin des perspectives du premier feuillet, de l'extrait du plan anguilles du second.

#### Solution

Certaines centrales hydrauliques peuvent rapidement accroître leur puissance en période de pointe et contribuer à l'équilibre entre production et consommation.

| Ligne du tableau 1 du DR1 | Objectif | 2009 | Prévision 2020 | Hausse |
|---|---|---:|---:|---:|
| Énergies renouvelables | Développer la production d'électricité renouvelable | 41,3 GW | environ 61 GW | +47,7 % |
| Hydraulique | Accroître la puissance hydroélectrique disponible | 25,3 GW | **28 GW** | **+10,7 %** |

La hausse visée pour l'hydraulique est de 2,7 GW. Pour calculer le taux d'évolution, on divise cette hausse par la puissance installée en 2009.

$$
\begin{aligned}
t_{\mathrm{hyd}} &= \frac{P_{2020}-P_{2009}}{P_{2009}} \\
&= \frac{28-25{,}3}{25{,}3} \\
&\approx 0{,}107.
\end{aligned}
$$

Le ministère prévoit de créer des centrales, notamment au fil de l'eau, et de **moderniser et suréquiper les centrales existantes**. Le projet étudié relève de cette seconde action.

Trois contraintes s'appliquent à l'utilisation de l'eau du canal.

1. Préserver la qualité de l'eau.
2. Respecter les débits réservés pour maintenir la vie aquatique et limiter les prélèvements.
3. Maintenir la circulation des poissons et réduire la mortalité dans les turbines, en particulier lors de la migration des anguilles vers l'océan.

> [!PIEGE]
> Les valeurs de 2020 sont des prévisions. La hausse de la puissance hydraulique se calcule sur sa valeur initiale, tandis que la part de la filière se calculerait sur l'ensemble des renouvelables.

### Q1.2

> [!INDICATION]
> Suivre les deux lignes horizontales qui prolongent les surfaces libres de l'eau sur la coupe DT2. Vérifier l'unité du plan avant de placer l'abscisse sur le DR1.

> [!INDICATION]
> Sur l'abaque, chaque droite oblique porte une valeur de débit. Sélectionner celle du prélèvement autorisé pour la microcentrale.

#### Solution

La cote entre les surfaces libres du canal et de la Moselle est de 850 cm, soit **8,50 m** de chute.

Quand le débit du canal dépasse 25 m³/s, la centrale peut prélever au maximum **6,2 m³/s**.

Sur le DR1, on procède en trois temps.

1. Tracer la verticale issue de 8,50 m sur l'axe des hauteurs.
2. Marquer son intersection avec la droite portant l'étiquette 6,20 m³/s.
3. Tracer par ce point une horizontale jusqu'à l'axe des puissances.

On lit, à la précision du tracé,

$$
\boxed{P_{\mathrm{disponible}}\approx 400\ \mathrm{kW}}.
$$

> [!METHODE]
> Le DR1 donne déjà la puissance disponible sur la turbine. Une nouvelle multiplication par le rendement de la Kaplan fausserait cette lecture.

### Q1.3

> [!INDICATION]
> Conserver la même hauteur de chute et faire la lecture dans l'autre sens. Cette fois, l'ordonnée est donnée et c'est l'étiquette de la droite oblique qui manque.

#### Solution

Le constructeur recommande 330 kW pour préserver l'installation. À cette ordonnée, la verticale de 8,50 m rencontre la droite marquée 5,00 m³/s.

La Kaplan utilise **environ 5,0 m³/s**. Au prélèvement maximal, il reste

$$
\begin{aligned}
Q_{\mathrm{reste}} &= Q_{\max}-Q_{\mathrm{Kaplan}} \\
&\approx (6{,}2-5{,}0)\ \mathrm{m^3/s} \\
&\approx \boxed{1{,}2\ \mathrm{m^3/s}}.
\end{aligned}
$$

> [!PIEGE]
> La différence des ordonnées donne une puissance. Le choix de la machine exige une différence de débits, en mètres cubes par seconde.

### Q1.4

> [!INDICATION]
> Dans le diagramme de contexte, repérer l'acteur « Poissons » et la relation qui le lie au système (préserver l'ichtyofaune). Utiliser la colonne « Turbine ichtyocompatible » du DT3 pour un premier tri.

> [!INDICATION]
> Pour chaque machine encore en lice, vérifier séparément les intervalles de hauteur et de débit, puis le critère de rendement annoncé juste avant la question.

#### Solution

La machine doit laisser passer les poissons (ichtyocompatibilité, DT4), accepter 8,50 m de chute et environ 1,2 m³/s, et dépasser 90 % de rendement.

| Turbine du DT3 | Confrontation aux exigences |
|---|---|
| Pelton | Les minima de 200 m et 4 m³/s sont trop élevés. Le rendement de 90 % est insuffisant. Les poissons ne peuvent pas franchir la turbine sans dommage. |
| Kaplan | La chute et le rendement de 95 % conviennent, mais la mortalité des poissons l'exclut. |
| Francis | Elle exige au moins 10 m et 4 m³/s, et ne convient pas au passage des poissons. |
| Banki | La chute et le débit conviennent, mais le rendement se limite à 82 % et le DT3 indique une mortalité des poissons de 100 %. |
| VLH | Elle est ichtyocompatible avec 95 % de rendement, mais exige au plus 4,5 m de chute et au moins 10 m³/s. |
| Vis hydrodynamique | Elle accepte de 1 à 10 m de chute et de 0 à 10 m³/s. Le DT3 annonce 92 % de rendement et le passage des poissons est possible. |

**Seule la vis hydrodynamique satisfait l'ensemble des critères du DT3 et du DT4.**

### Q1.5

> [!INDICATION]
> Quantifier d'abord le gain local de puissance. Relier ensuite le mode d'extension aux actions du DT1 et préciser à quelle condition le débit total peut être utilisé.

#### Solution

La nouvelle unité doit ajouter 70 kW à la production de la Kaplan. Au point de fonctionnement considéré,

$$
\begin{aligned}
P_{\mathrm{totale}} &= P_{\mathrm{Kaplan}}+P_{\mathrm{ajout}} \\
&= (330+70)\ \mathrm{kW} \\
&= \boxed{400\ \mathrm{kW}}.
\end{aligned}
$$

La hausse relative de puissance vaut

$$
\begin{aligned}
t_P &= \frac{P_{\mathrm{ajout}}}{P_{\mathrm{Kaplan}}} \\
&= \frac{70}{330} \\
&\approx 0{,}212.
\end{aligned}
$$

**Le suréquipement accroît de 21,2 % la puissance renouvelable du site.** Il contribue ainsi à l'objectif national d'augmentation des capacités hydrauliques.

La vis lente permet aux poissons de rejoindre la Moselle. Aux arrondis du DR1, les deux débits de 5,0 et 1,2 m³/s totalisent 6,2 m³/s. **Le prélèvement reste dans la limite autorisée lorsque le débit du canal dépasse 25 m³/s.**

> [!METHODE]
> La lecture de 5,0 m³/s est approchée. Le DT6 donne un débit constructeur de 1,22 m³/s pour la vis. À ce débit précis, il faudrait limiter la Kaplan à 4,98 m³/s pour respecter le plafond total. Cette nuance disparaît à la précision de l'abaque.

## Partie 1 (suite) — Comment implanter la nouvelle unité hydroélectrique dans la digue sans la fragiliser ?

Les paliers transmettent les efforts de la vis à la structure. On cherche les charges verticales que celle-ci transmet à son tour aux micropieux.

**Rappel de cours.** Une liaison parfaite qui laisse libre une translation ne transmet pas de force dans cette direction. Pour un solide en équilibre soumis à trois forces non parallèles, les trois droites d'action passent par un même point et les vecteurs forces forment un triangle fermé lorsqu'on les place bout à bout.

### Q1.6

> [!INDICATION]
> Repérer l'axe de la vis dans le DT5. Dans la première colonne de chaque torseur, rechercher si la composante selon cet axe peut être non nulle.

#### Solution

L'axe $(AB)$ a pour direction $\vec x_1$. Dans les torseurs du DT5, la première colonne décrit la force et la seconde montre que les moments au centre des liaisons sont nuls.

| Palier | Liaison | Efforts transmissibles |
|---|---|---|
| A, en haut | **Linéaire annulaire** d'axe $(A,\vec x_1)$ | Deux composantes radiales, suivant $\vec y_1$ et $\vec z_1$ |
| B, en bas | **Rotule** de centre B | Trois composantes, dont une axiale suivant $\vec x_1$ |

L'arbre peut coulisser en A. La rotule immobilise le point B dans le bâti. **Seul B reprend la poussée axiale.** L'ensemble guide la vis en rotation.

### Q1.7

> [!INDICATION]
> Isoler la vis. Sur le dessin de gauche du DR2, deux supports sont déjà connus. Les prolonger pour trouver le point par lequel doit passer le troisième.

> [!INDICATION]
> Sur le dessin de droite, partir de la flèche issue de D. Pour fermer le triangle, tracer une parallèle à un support par la pointe de la flèche et une parallèle à l'autre support par D.

#### Solution

**1. Tracer les supports.** La résultante du poids et de l'eau passe par G suivant la flèche inclinée du DR2. En A, la réaction suit $\vec y_1$, perpendiculaire à l'arbre.

On prolonge les deux droites jusqu'à leur intersection I. Le troisième support doit lui aussi passer par I. La réaction en B est donc portée par **la droite $(BI)$**.

**2. Construire le dynamique à partir de D.** Le principe fondamental de la statique impose

$$
\vec R+\vec A_{0\to 1}+\vec B_{0\to 1}=\vec 0.
$$

On nomme E la pointe de la flèche issue de D. Avec une échelle $k$ de 38 kN/cm, la longueur du segment DE vaut

$$
\begin{aligned}
DE &= \frac{\lVert\vec R\rVert}{k} \\
&= \frac{172}{38}\ \mathrm{cm} \\
&\approx 4{,}53\ \mathrm{cm}.
\end{aligned}
$$

La parallèle à $(AI)$ par E et la parallèle à $(BI)$ par D se coupent en F. Pour fermer le triangle, on parcourt EF de E vers F (réaction en A), puis FD de F vers D (réaction en B).

**3. Mesurer.** EF et FD mesurent environ 1,47 cm et 3,8 cm. Leurs projections verticales valent environ 1,20 cm et 3,13 cm. On multiplie ces longueurs par 38 kN/cm.

| Force exercée sur la vis | Point | Direction | Sens | Norme approchée | Projection sur $\vec y$ |
|---|---|---|---|---:|---:|
| Poids et eau | G | $(GI)$ | Bas et droite | 172 kN | −165 kN environ, pour contrôle |
| Réaction du palier A | A | $\vec y_1$ | Haut et droite | **56 kN** | **+46 kN** |
| Réaction du palier B | B | $(BI)$ | Haut et gauche | **144 kN** | **+119 kN** |

L'axe de la vis fait 35° avec l'horizontale, donc sa normale fait 35° avec la verticale. On vérifie ainsi la projection en A.

$$
\begin{aligned}
A_y &= \lVert\vec A_{0\to 1}\rVert\cos 35^\circ \\
&\approx 56\cos 35^\circ\ \mathrm{kN} \\
&\approx 46\ \mathrm{kN}.
\end{aligned}
$$

Les projections ascendantes équilibrent la composante verticale de la résultante. **Sur les paliers, les forces ont les mêmes intensités et les sens opposés**, vers le bas à gauche en A et vers le bas à droite en B.

> [!PIEGE]
> Le DR2 porte les indices $0\to 1$, du bâti vers la vis. Pour déterminer les actions de la vis sur les paliers, inverser les flèches une fois le triangle fermé.

### Q1.8

> [!INDICATION]
> Isoler sur la coupe B-B les deux parois verticales et le fond de l'auge. Les zones hachurées et le bac métallique ont leurs propres lignes dans le DR3.

> [!INDICATION]
> Pour soustraire deux rectangles, compter combien d'épaisseurs sont à enlever sur la largeur et combien sur la hauteur. Convertir les cotes en mètres.

#### Solution

La section en U a une largeur $b$ de 3,40 m, une hauteur $h$ de 2,95 m et une épaisseur $e$ de 0,30 m. Comme le haut est ouvert, on obtient

$$
\begin{aligned}
b_{\mathrm{int}} &= b-2e \\
&= 2{,}80\ \mathrm{m} \\
h_{\mathrm{int}} &= h-e \\
&= 2{,}65\ \mathrm{m}.
\end{aligned}
$$

La section de béton armé est la différence des aires des rectangles extérieur et intérieur.

$$
\begin{aligned}
S &= bh-b_{\mathrm{int}}h_{\mathrm{int}} \\
&= (3{,}40\times 2{,}95-2{,}80\times 2{,}65)\ \mathrm{m^2} \\
&= \boxed{2{,}61\ \mathrm{m^2}}.
\end{aligned}
$$

Un mètre d'auge contient donc 2,61 m³ de béton armé. Avec le poids volumique indiqué au DT6, le poids par unité de longueur vaut

$$
\begin{aligned}
p &= \gamma_{\mathrm{BA}}S \\
&= 25\times 2{,}61\ \mathrm{kN/m} \\
&= \boxed{65{,}25\ \mathrm{kN/m}}.
\end{aligned}
$$

> [!METHODE]
> Le poids volumique en kN/m³ contient déjà l'effet de la pesanteur. En le multipliant par une aire, on obtient des kN/m. Une multiplication supplémentaire par la longueur donne des kN.

### Q1.9

> [!INDICATION]
> Choisir la longueur sur la ligne de l'auge du DR3. Répartir son poids selon la note (1), puis additionner séparément chacune des trois colonnes de charges.

#### Solution

Le DR3 indique **15,81 m** pour l'auge et 14,71 m pour le bac métallique. Le poids de l'auge vaut

$$
\begin{aligned}
F_{\mathrm{auge}} &= pL \\
&= 65{,}25\times 15{,}81\ \mathrm{kN} \\
&\approx 1\,032\ \mathrm{kN}.
\end{aligned}
$$

Le DR3 impose la répartition suivante.

$$
\begin{aligned}
F_{\mathrm{auge,haut}} &= \frac{F_{\mathrm{auge}}}{3} \\
&\approx 344\ \mathrm{kN} \\
F_{\mathrm{auge,bas}} &= \frac{2F_{\mathrm{auge}}}{3} \\
&\approx 688\ \mathrm{kN}.
\end{aligned}
$$

On reporte les charges arrondies au kilonewton et on conserve les valeurs déjà imprimées.

| Origine de la charge | Total (kN) | En haut (kN) | En bas (kN) |
|---|---:|---:|---:|
| Vis | 164 | 46 | 119 |
| Bac métallique | 38 | 13 | 25 |
| **Auge en béton armé** | **1 032** | **344** | **688** |
| Béton de scellement | 506 | 169 | 337 |
| Eau dans la vis | 185 | 62 | 123 |
| Structure et eau de l'appui haut | 466 | 466 | 0 |
| Structure et eau de l'appui bas | 208 | 0 | 208 |
| **Total du DR3** | **2 599** | **1 100** | **1 500** |

L'écart de 1 kN avec la somme des appuis vient de la ligne « Vis ». Les deux parts donnent 165 kN pour 164 kN imprimés. On retient **1 100 kN en haut et 1 500 kN en bas**.

> [!PIEGE]
> La répartition par tiers concerne l'auge. Chaque appui reprend intégralement son propre poids.

### Q1.10

> [!INDICATION]
> Identifier dans le DT7 la charge limite liée au sol et la charge admissible utilisée pour le calcul. Lire les deux coefficients de la formule.

#### Solution

Pour le micropieu de diamètre 200 mm et de profondeur 18,50 m, le frottement latéral donne une charge limite de 629 kN. Le DT7 fixe la charge admissible.

$$
\begin{aligned}
Q_{\max} &= \frac{0{,}7\,Q_{\mathrm{su}}}{1{,}40} \\
&= \frac{0{,}7\times629}{1{,}40}\ \mathrm{kN} \\
&= \boxed{314{,}5\ \mathrm{kN}}.
\end{aligned}
$$

On retrouve bien la moitié de la charge limite pour **un micropieu**.

### Q1.11

> [!INDICATION]
> Déterminer un nombre entier de micropieux pour chaque appui. Vérifier ensuite le résultat en calculant ce que porte effectivement un micropieu dans chaque groupe.

#### Solution

Dans un groupe de $n$ micropieux également chargés, la charge par micropieu doit respecter

$$
\frac{F_{\mathrm{appui}}}{n}<Q_{\max}.
$$

On divise chaque charge par 314,5 kN. Les quotients ne sont pas entiers, on passe donc à l'entier supérieur pour chaque appui.

| Appui | Quotient | Minimum | Vérification par micropieu |
|---|---:|---:|---:|
| Bas | $1\,500/314{,}5\approx 4{,}77$ | **5** | $1\,500/5=300\ \mathrm{kN}$ |
| Haut | $1\,100/314{,}5\approx 3{,}50$ | **4** | $1\,100/4=275\ \mathrm{kN}$ |

Les deux charges restent inférieures à 314,5 kN. Il faut donc **neuf micropieux de 18,50 m**. Les dix prévus suffisent pour éviter une surcharge axiale, avec au moins cinq micropieux en bas et quatre en haut.

> [!METHODE]
> La vérification porte sur les charges verticales. La stabilité globale de la digue relève de l'étude géotechnique du site.

## Partie 1 (suite) — Comment exploiter l'énergie de la rotation lente de la vis hydrodynamique ?

Pour suivre l'énergie sur le DR4, repérer l'arbre ou les bornes électriques où chaque grandeur est demandée.

**Rappel de cours.** La puissance mécanique d'un arbre est le produit du couple par la vitesse angulaire en radians par seconde. Le rendement est le rapport de la puissance utile à la puissance reçue. Les rendements de composants en série se multiplient.

### Q1.12

> [!INDICATION]
> Suivre les cinq flèches horizontales du DR4. À chaque liaison, chercher ce qui transporte l'énergie. Quels composants changent sa nature et lesquels se contentent d'en adapter les caractéristiques ?

#### Solution

Les engrenages adaptent la vitesse de rotation et le transformateur adapte la tension. La nature de l'énergie change à la traversée de la vis puis de la génératrice.

| Case de gauche à droite | Connexion | Forme d'énergie à inscrire |
|---|---|---|
| 1 | Canal → vis | **Hydraulique** |
| 2 | Vis → multiplicateur | **Mécanique de rotation**, arbre lent |
| 3 | Multiplicateur → génératrice | **Mécanique de rotation**, arbre rapide |
| 4 | Génératrice → transformateur | **Électrique alternative triphasée**, 400 V et 50 Hz |
| 5 | Transformateur → réseau | **Électrique alternative triphasée**, 20 kV et 50 Hz |

Les deux branches auxiliaires du transformateur sont en alternatif. L'unité 1 apporte la production de la Kaplan et les condensateurs assurent la compensation de puissance réactive.

### Q1.13

> [!INDICATION]
> Dans le DT6, identifier les deux caractéristiques de sortie de la vis. Pour obtenir le couple en newtons-mètres, vérifier les unités de ces deux données avant d'utiliser le formulaire.

#### Solution

Le DT6 donne la puissance utile et la vitesse de l'arbre lent à reporter dans le DR4.

$$
\boxed{P_V=85{,}79\ \mathrm{kW}}
$$

$$
\boxed{N_V=25{,}25\ \mathrm{tr/min}}.
$$

Un tour correspond à $2\pi$ radians et une minute à 60 secondes. La vitesse angulaire est donc

$$
\begin{aligned}
\omega_V &= \frac{2\pi N_V}{60} \\
&= \frac{2\pi\times25{,}25}{60}\ \mathrm{rad/s} \\
&\approx 2{,}644\ \mathrm{rad/s}.
\end{aligned}
$$

Avec 85 790 W et la vitesse non arrondie, on obtient

$$
\begin{aligned}
P_V &= C_V\omega_V \\
C_V &= \frac{P_V}{\omega_V} \\
&= \frac{85\,790\times60}{2\pi\times25{,}25}\ \mathrm{N\,m} \\
&\approx \boxed{32\,445\ \mathrm{N\,m}}.
\end{aligned}
$$

La rotation lente explique la valeur élevée du couple, environ **32,4 kN·m**.

> [!PIEGE]
> Les 70 kW désignent l'objectif électrique. Le couple de la vis dépend de la puissance mécanique à l'entrée du multiplicateur.

### Q1.14

> [!INDICATION]
> Sélectionner la ligne du DT8 par sa puissance nominale, puis la contrôler avec le courant du DR4. Lire la vitesse dans la colonne correspondant au fonctionnement en génératrice.

#### Solution

La génératrice à six pôles de 75 kW est la **LSES 315 SN**. Le courant de 119 A confirme la ligne choisie.

| Paramètre à compléter | Lecture du DT8 |
|---|---:|
| Rendement de la génératrice | **93,7 %**, soit 0,937 |
| Vitesse nominale de rotation $N_N$ | **1 018 tr/min** |

Les 1 000 tr/min en tête de tableau correspondent au synchronisme. En génératrice, le rotor tourne ici légèrement plus vite que le champ tournant.

### Q1.15

> [!INDICATION]
> Repérer le côté entrée et le côté sortie des engrenages. Avec la convention sortie sur entrée, quelle valeur du rapport traduirait une augmentation de la vitesse ?

#### Solution

L'arbre d'entrée du multiplicateur tourne à 25,25 tr/min et son arbre de sortie à 1 018 tr/min. Le rapport des vitesses vaut

$$
\begin{aligned}
r &= \frac{N_{\mathrm{sortie}}}{N_{\text{entrée}}} \\
&= \frac{N_N}{N_V} \\
&= \frac{1\,018}{25{,}25} \\
&\approx \boxed{40{,}32}.
\end{aligned}
$$

Pendant un tour de la vis, la génératrice effectue un peu plus de 40 tours.

> [!METHODE]
> Le rapport des vitesses peut dépasser 1 même si le rendement reste inférieur à 1. Il y a multiplication de vitesse et perte de puissance.

### Q1.16

> [!INDICATION]
> Partir de la puissance utile donnée en Q1.13 et s'arrêter juste à la sortie de la génératrice. Entourer sur le DR4 les composants réellement traversés entre ces deux points.

> [!INDICATION]
> Calculer d'abord la puissance que reçoit la génératrice et la comparer à sa puissance nominale. Appliquer ensuite son rendement sous forme décimale.

#### Solution

Le multiplicateur reçoit la puissance utile de la vis. Il transmet à la génératrice la puissance suivante.

$$
\begin{aligned}
P_{\text{entrée G}} &= \eta_{\mathrm{mult}}P_V \\
&= 0{,}874\times85{,}79\ \mathrm{kW} \\
&\approx 74{,}98\ \mathrm{kW}.
\end{aligned}
$$

On retrouve les 75 kW du DR4 à l'arrondi près. La puissance électrique fournie aux bornes de la génératrice vaut

$$
\begin{aligned}
P_G &= \eta_G P_{\text{entrée G}} \\
&= \eta_G\eta_{\mathrm{mult}}P_V \\
&= 0{,}937\times0{,}874\times85{,}79\ \mathrm{kW} \\
&\approx \boxed{70{,}26\ \mathrm{kW}}.
\end{aligned}
$$

En partant de 75 kW arrondis, on trouverait aussi 70,3 kW au dixième. **La génératrice fournit les 70 kW visés.** Le multiplicateur concilie les 25,25 tr/min de la vis avec les 1 018 tr/min de la génératrice.

> [!PIEGE]
> La puissance de la vis tient déjà compte des pertes hydrauliques. Le transformateur se situe après le point de calcul demandé.

## Partie 1 (suite) — Comment gérer à distance la production totale d'énergie de la nouvelle centrale ?

On vérifie la liaison physique sur le schéma de la page 6, puis l'adressage des appareils sur le DR5.

**Rappel de cours.** Une adresse IPv4 contient quatre octets de huit bits. Le masque distingue la partie réseau et la partie hôte. Dans un ET logique, un bit du masque à 1 conserve le bit de l'adresse, un bit à 0 donne toujours 0.

### Q1.17

> [!INDICATION]
> Sur le schéma, partir de l'API placé à droite et s'arrêter à la box. Observer le symbole de la liaison et l'indication portée sur la carte.

#### Solution

L'antenne de l'automate programmable industriel (API) de la vis et les ondes vers la box indiquent une **liaison Wi-Fi**. La 4G dessert le smartphone et Ethernet les autres automates.

### Q1.18

> [!INDICATION]
> Écrire chaque octet sur huit bits. Pour le dernier octet, décomposer 50 en une somme de puissances de deux.

> [!INDICATION]
> Aligner l'adresse et le masque. Appliquer le ET bit à bit, puis comparer le résultat à l'adresse réseau de la box.

#### Solution

Le dernier octet 50 se décompose en 32 + 16 + 2, soit `00110010`. Le troisième octet 2 se code `00000010`. On complète le DR5.

| Donnée | Écriture binaire | Écriture décimale |
|---|---|---|
| IP de la carte | `11000000.10101000.00000010.00110010` | `192.168.2.50` |
| Masque | `11111111.11111111.11111111.00000000` | `255.255.255.0` |
| ET logique | `11000000.10101000.00000010.00000000` | `192.168.2.0` |

Le masque conserve les trois premiers octets et annule le quatrième. **La carte appartient au réseau `192.168.2.0/24`**, qui diffère de celui de la box, `192.168.1.0/24`.

### Q1.19

> [!INDICATION]
> Écarter les deux valeurs extrêmes du dernier octet. Relever ensuite sur le schéma les adresses déjà prises par la box, les deux autres API, le poste et l'imprimante.

#### Solution

Le masque `255.255.255.0` laisse huit bits pour distinguer les hôtes. On dispose de 256 valeurs dont deux sont réservées.

| Usage | Adresse ou plage |
|---|---|
| Réseau | `192.168.1.0` |
| Hôtes | **`192.168.1.1` à `192.168.1.254`** |
| Diffusion | `192.168.1.255` |

La box, les deux autres automates, le poste et l'imprimante occupent respectivement les adresses terminées par 1, 10, 20, 30 et 40. **`192.168.1.50` avec le masque `255.255.255.0`** conserve le numéro d'hôte de la vis en corrigeant l'octet du réseau.

### Q1.20

> [!INDICATION]
> Dans la capture, comparer les compteurs de paquets envoyés et reçus. Repérer également où se trouve le poste qui a émis les requêtes.

#### Solution

Les quatre requêtes ont reçu une réponse, soit **0 % de perte**. Les temps d'aller-retour vont de 1 à 4 ms. Le poste local peut bien joindre l'API de la vis.

**La gestion à distance est envisageable.** Le test porte sur la liaison locale. Il reste à vérifier le pilotage par l'application depuis un smartphone connecté à Internet.

## Partie 1 (suite) — L'investissement engagé est-il rentable, l'entreprise viable et le choix technologique vivable ?

Le DT9 fournit les productions saisonnières de la centrale avant et après les travaux. Il faut isoler la part de l'extension.

**Rappel de cours.** Le temps de retour simple est la somme à financer divisée par le gain net annuel supposé constant.

### Q1.21

> [!INDICATION]
> Faire deux soustractions entre les tableaux « après travaux » et « avant travaux » du DT9. Garder les résultats séparés jusqu'au calcul des recettes.

> [!INDICATION]
> Repérer les primes applicables à cette petite installation et la condition portant sur l'hiver. Convertir chaque tarif en euros par kWh avant de multiplier.

#### Solution

Pour chaque saison, on calcule l'augmentation de production.

$$
\Delta E=E_{\text{après}}-E_{\mathrm{avant}}.
$$

| Saison | Avant (kWh) | Après (kWh) | Supplément (kWh) |
|---|---:|---:|---:|
| Été | 1 591 152 | 1 857 936 | **266 784** |
| Hiver | 1 264 680 | 1 449 672 | **184 992** |
| Année | 2 855 832 | 3 307 608 | **451 776** |

On ajoute au tarif de base de 6,07 centimes par kWh la prime de 2,50 centimes pour petite installation. La production régulière en hiver donne droit à 1,68 centime de plus par kWh d'hiver.

$$
\begin{aligned}
t_{\text{été}} &= \frac{6{,}07+2{,}50}{100}\ \mathrm{EUR/kWh} \\
&= 0{,}0857\ \mathrm{EUR/kWh} \\
t_{\text{hiver}} &= \frac{6{,}07+2{,}50+1{,}68}{100}\ \mathrm{EUR/kWh} \\
&= 0{,}1025\ \mathrm{EUR/kWh}.
\end{aligned}
$$

On multiplie chaque supplément d'énergie par son tarif, puis on additionne les recettes.

$$
\begin{aligned}
G_{\text{été}} &= 266\,784\times0{,}0857\ \mathrm{EUR} \\
&\approx 22\,863{,}39\ \mathrm{EUR} \\
G_{\text{hiver}} &= 184\,992\times0{,}1025\ \mathrm{EUR} \\
&= 18\,961{,}68\ \mathrm{EUR} \\
G &= G_{\text{été}}+G_{\text{hiver}} \\
&\approx \boxed{41\,825{,}07\ \mathrm{EUR/an}}.
\end{aligned}
$$

> [!PIEGE]
> Le tarif de 15 centimes concerne l'énergie hydraulique des mers. La microcentrale utilise l'eau d'un canal et relève du premier tarif hydraulique du DT9.

### Q1.22

> [!INDICATION]
> Distinguer la dépense payée une seule fois du coût récurrent. Placer l'aide publique et l'entretien du bon côté de la fraction donnant le temps de retour.

#### Solution

La subvention couvre 40 % du coût initial, soit 238 000 €. La part à financer par l'exploitant est donc de 60 %.

$$
\begin{aligned}
I_{\mathrm{net}} &= I_0(1-s) \\
&= 595\,000\times0{,}60\ \mathrm{EUR} \\
&= 357\,000\ \mathrm{EUR}.
\end{aligned}
$$

On retranche les 1 000 € d'entretien annuel de la recette supplémentaire.

$$
\begin{aligned}
G_{\mathrm{net}} &= G-C_{\mathrm{entretien}} \\
&\approx (41\,825{,}07-1\,000)\ \mathrm{EUR/an} \\
&\approx 40\,825{,}07\ \mathrm{EUR/an}.
\end{aligned}
$$

Le temps de retour simple vaut alors

$$
\begin{aligned}
T &= \frac{I_{\mathrm{net}}}{G_{\mathrm{net}}} \\
&\approx \frac{357\,000}{40\,825{,}07}\ \text{ans} \\
&\approx \boxed{8{,}74\ \text{ans}}.
\end{aligned}
$$

Cela représente environ **8 ans et 9 mois**.

> [!METHODE]
> À 41 000 € nets par an environ, huit années rapportent 328 000 € et neuf années 369 000 €. Le capital à récupérer se situe entre ces deux montants.

### Q1.23

> [!INDICATION]
> Lire la légende de la page 8 avant de comparer les paires de barres. Compléter la comparaison environnementale par celle du temps de retour avec la limite fixée page 7.

#### Solution

**À quantité d'électricité égale**, les huit barres de la microcentrale sont plus basses que celles du mix français, notamment pour la consommation d'énergie non renouvelable et l'écotoxicité aquatique. Pour cette dernière, on lit environ 1 000 points contre 13 000 pour le mix.

**La vis hydrodynamique a le moins d'impact selon cette étude.** Le retour en 8,74 ans est inférieur au seuil de 13 ans. L'extension répond aux deux critères.

## Partie 2 — Comment garantir un débit d'eau nécessaire au bon fonctionnement de l'unité de production initiale (type Kaplan) ?

Les débris accumulés sur la grille freinent l'eau. Pour un même débit, la perte de charge augmente et le niveau amont s'élève par rapport à l'aval. Les sondes détectent cet écart.

**Rappel de cours.** Un diagramme d'exigences précise le service à assurer. Le diagramme de définition de blocs identifie les composants. Le diagramme d'états décrit les actions exécutées et les conditions de passage à l'étape suivante.

### Q2.1

> [!INDICATION]
> Dans le DT10, suivre les liens partant des blocs « Grille » et « Dégrilleur ». Distinguer ce qui se passe en permanence de ce qui se passe lors du nettoyage.

#### Solution

L'exigence 14 demande de bloquer les poissons et les déchets. **La grille** les retient à l'entrée de la prise d'eau pour éviter qu'ils ne soient entraînés dans la Kaplan.

L'exigence 1.3 porte sur l'enlèvement des branches et des déchets. **Le dégrilleur** libère les intervalles entre les barreaux pour que l'eau puisse continuer à alimenter la turbine. L'écart de niveau de part et d'autre de la grille commande son intervention.

### Q2.2

> [!INDICATION]
> Associer chaque verbe du DR6 à un élément nommé sur le dessin du DT11. Pour distinguer les vérins, examiner ce qui bouge pendant les étapes où un seul vérin est actionné.

#### Solution

À l'état 1, A agit seul et le balancier se dégage. À l'état 4, B agit seul et le bras descend. On complète ainsi les sept blocs du DR6, de gauche à droite.

| Fonction déjà inscrite | Bloc à inscrire |
|---|---|
| Indiquer le niveau d'eau | **Sonde de niveau** (sonde 1 en amont, sonde 2 en aval) |
| Retenir les déchets et bloquer les poissons | **Grille** |
| Saisir les déchets | **Râteau** |
| Ouvrir et fermer le balancier | **Vérin A** |
| Monter et descendre le bras | **Vérin B** |
| Collecter les déchets | **Bac de réception** |
| Supporter le bras et guider le râteau | **Bâti**, avec sa tôle de raccordement |

Le râteau soulève les déchets et les dépose dans le bac en fin de course.

### Q2.3

> [!INDICATION]
> Pour la ligne a du DR7, ne comparer que les colonnes où le dégrilleur est actif. Dans chaque colonne, soustraire les deux intensités relevées au même instant.

> [!INDICATION]
> Sur la droite du DT12, relever la hauteur de pleine échelle qui correspond à 20 mA. En déduire la hauteur d'eau correspondant à 1 mA.

#### Solution

**a) Relevé à retenir.** On calcule l'écart amont moins aval pour les quatre colonnes où la dernière ligne vaut 1.

| Relevé actif | Sonde 1 (mA) | Sonde 2 (mA) | Écart (mA) |
|---|---:|---:|---:|
| **3** | **18,3** | **16,7** | **1,6** |
| 11 | 19,0 | 17,2 | 1,8 |
| 13 | 18,9 | 16,8 | 2,1 |
| 16 | 18,4 | 16,5 | 1,9 |

Le relevé 3 donne le plus petit écart observé en fonctionnement.

**b) Conversion des intensités.** La caractéristique du DT12 est une droite passant par l'origine. La pleine échelle est de 2 m pour 20 mA. Le coefficient de conversion vaut donc

$$
\begin{aligned}
k &= \frac{H_{\max}}{I_{\max}} \\
&= \frac{2}{20}\ \mathrm{m/mA} \\
&= 0{,}10\ \mathrm{m/mA}.
\end{aligned}
$$

Les hauteurs de part et d'autre de la grille sont

$$
\begin{aligned}
H_{s1} &= kI_1 \\
&= 0{,}10\times18{,}3\ \mathrm{m} \\
&= \boxed{1{,}83\ \mathrm{m}} \\
H_{s2} &= kI_2 \\
&= 0{,}10\times16{,}7\ \mathrm{m} \\
&= \boxed{1{,}67\ \mathrm{m}}.
\end{aligned}
$$

**c) Garde de la transition.** La sonde 1 est en amont. À l'écart minimal observé en fonctionnement,

$$
\begin{aligned}
\Delta H &= H_{s1}-H_{s2} \\
&= (1{,}83-1{,}67)\ \mathrm{m} \\
&= 0{,}16\ \mathrm{m}.
\end{aligned}
$$

Avec la démarche imposée par le DR7, la condition de départ du cycle est donc

$$
\boxed{H_{s1}-H_{s2}\geq 0{,}16\ \mathrm{m}}.
$$

> [!METHODE]
> Tester la condition sur un relevé proche du seuil où la machine reste arrêtée. Aux relevés 2 et 12, l'écart de 1,5 mA correspond à 15 cm. Le dégrilleur reste bien inactif.

### Q2.4

> [!INDICATION]
> Lire le code des positions dans la marge du DR8. Repérer les deux paires d'états placées entre des barres de synchronisation.

> [!INDICATION]
> Au dépliage, un vérin termine sa course avant l'autre. Chercher dans le DT11 quel mouvement doit se poursuivre pendant l'état 4. Faire le même suivi après la temporisation.

#### Solution

Une tige rentrée est en position 0, une tige sortie en position 1. « Inter » désigne la position intermédiaire de A. Les branches situées entre deux barres de synchronisation s'exécutent simultanément. On place ici A à gauche et B à droite.

| Case du DR8 | Action à inscrire |
|---|---|
| **État 2** | Rentrer la tige du vérin A |
| **État 3** | Sortir la tige du vérin B |
| **État 4** | Continuer à sortir la tige du vérin B |
| **État 6** | Sortir la tige du vérin A |
| **État 7** | Rentrer la tige du vérin B |

On vérifie le cycle en suivant la position du râteau.

1. **Repos et dégagement.** A est sortie et B rentrée. Lorsque l'écart de niveau atteint le seuil, l'état 1 fait rentrer A jusqu'à la position intermédiaire, ce qui dégage le balancier de la tôle.
2. **Dépliage et descente.** Aux états 2 et 3, A rentre pendant que B sort. Quand A est entièrement rentrée, l'état 4 laisse B finir de sortir. Le râteau descend au pied de la grille.
3. **Mise en appui.** À l'état 5, B reste sortie et immobile. A commence à sortir pour mettre le râteau en pression contre la grille. La temporisation dure 5 s.
4. **Remontée et déchargement.** Aux états 6 et 7, la sortie de A et la rentrée de B maintiennent le contact du râteau pendant la remontée. La perte de contact en haut de la tôle aide au déchargement. Lorsque A est entièrement sortie et B entièrement rentrée, la position de repos est retrouvée.

> [!PIEGE]
> Une action et la condition de fin de cette action sont deux informations différentes. « Sortir B » est une commande de mouvement. La condition $B=1$ signifie que cette course est terminée.

### Q2.5

> [!INDICATION]
> Sur les cartes du DT14, rechercher la zone où le matériau est le plus sollicité. Quel extrême faut-il retenir pour la contrainte ? Et pour la marge de sécurité ?

> [!INDICATION]
> Isoler la limite élastique dans la relation du DT14. Classer les aciers du DT13 par limite croissante et chercher le premier qui satisfait le besoin en milieu humide.

#### Solution

La contrainte maximale se situe au raccordement de la tige avec l'œillet. Au même endroit, le coefficient de sécurité est minimal. Les légendes du DT14 donnent

$$
\boxed{CS_{\min}=6{,}14}
$$

$$
\boxed{\sigma_{\max}=44{,}91\ \mathrm{MPa}}.
$$

**Rappel de cours.** Au-delà de la limite élastique, une déformation permanente peut apparaître. La limite pratique tient compte de la marge de sécurité.

On identifie la limite pratique à la contrainte maximale comme le demande l'énoncé.

$$
\begin{aligned}
\sigma_{\mathrm{pe}} &= \frac{\sigma_e}{CS_{\min}} \\
\sigma_e &= CS_{\min}\,\sigma_{\max} \\
&= 6{,}14\times44{,}91\ \mathrm{MPa} \\
&\approx \boxed{275{,}75\ \mathrm{MPa}}.
\end{aligned}
$$

L'acier à basse teneur en carbone (250 MPa) est insuffisant. Les nuances à 305, 400 et 450 MPa conviendraient mécaniquement. **L'acier inoxydable à 280 MPa** couvre au plus près le besoin et résiste à la corrosion en milieu humide.

> [!PIEGE]
> Diviser 40 kN par la section de diamètre 70 mm donnerait une contrainte moyenne. Le maximum local du DT14 tient compte de la concentration de contraintes au raccordement.

### Q2.6

> [!INDICATION]
> Relever la valeur à l'extrémité mobile sur la troisième carte. Comparer les deux valeurs avec le même nombre de décimales, puis revenir aux hypothèses de calcul de l'effort.

#### Solution

La carte des déplacements indique 0 mm à l'œillet et **0,2735 mm** à l'extrémité mobile. L'énoncé donne **0,3 mm** pour l'allongement mesuré. La différence entre les valeurs affichées est

$$
\begin{aligned}
\Delta u &= u_{\text{mesuré}}-u_{\text{simulé}} \\
&= (0{,}3-0{,}2735)\ \mathrm{mm} \\
&= \boxed{0{,}0265\ \mathrm{mm}}.
\end{aligned}
$$

Deux éléments permettent d'interpréter cet écart.

- Le résultat de mesure est communiqué au dixième de millimètre. À ce même rang, la simulation donne aussi 0,3 mm. **Les deux valeurs sont compatibles avec cet arrondi.**
- Le modèle suppose une traction de 40 kN sans frottements. Les frottements et la masse de déchets peuvent augmenter la traction réelle et donc l'allongement.

Les données disponibles ne permettent pas d'isoler une cause unique de la différence affichée.

### Q2.7

> [!INDICATION]
> Relier les étapes du raisonnement à la question de départ. Quel signe révèle le colmatage, quelle action le réduit et quelle vérification mécanique justifie le choix de l'actionneur ?

#### Solution

L'accumulation de débris réduit la section de passage à travers la grille. Les deux sondes détectent le dénivelé qui en résulte. Dès **16 cm d'écart**, le cycle positionne le râteau en bas de la grille, le maintient en appui pendant la remontée et déverse les déchets dans le bac.

Pour le cas de charge étudié, la tige du vérin B présente un coefficient de sécurité minimal de 6,14 et un déplacement simulé compatible avec la mesure. **Le dégrilleur est donc adapté au maintien du débit de la Kaplan face au risque de colmatage.**

La grille dégagée laisse passer l'eau disponible. Le débit du canal doit encore dépasser 19 m³/s pour satisfaire l'exigence 9 du DT10.

## Bilan

- **Lire un abaque dans les deux sens.** À hauteur fixée, le DR1 permet de passer du débit à la puissance disponible, puis de la puissance retenue au débit utilisé. On trouve ainsi environ 1,2 m³/s pour la vis.
- **Suivre les efforts jusqu'aux appuis.** Le triangle des forces donne les réactions. Le calcul des micropieux utilise leurs projections verticales et les poids de la structure. Les deux groupes nécessitent au minimum quatre micropieux en haut et cinq en bas.
- **Repérer les limites d'un calcul de puissance.** Entre l'arbre de la vis et les bornes de la génératrice, deux rendements interviennent. On obtient 70,26 kW. Sur une année, le supplément d'énergie de 451 776 kWh se valorise saison par saison et conduit à un retour en 8,74 ans.
- **Interpréter les mesures.** La capture confirme la communication locale avec la carte. Un écart de 16 cm entre les sondes déclenche le nettoyage. Le déplacement de 0,2735 mm est compatible avec les 0,3 mm rapportés.

Pour refaire les passages les plus techniques sans aide, reprendre la construction du DR2, puis masquer les légendes des états du DR8 et retrouver les actions à partir des positions initiale et finale des vérins.
