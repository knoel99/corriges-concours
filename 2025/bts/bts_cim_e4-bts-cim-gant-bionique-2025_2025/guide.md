# BTS CIM — E4 — Gant bionique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a44dc12ac2cf50194b6cfc81832eed9834715b7#diff-7a5d08e69d9cf9bce09119d4a9bb2d929188f0efbb8411485c5c7aa29fecf188) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure 4 heures, avec calculatrice selon les conditions de la page de garde. Le gant étudié assiste des gestes de préhension au travail. Au contact d’un objet, il tend les cinq tendons artificiels jusqu’à atteindre la force demandée, la maintient, puis détend les tendons au relâchement. La chaîne d’énergie (batterie, drivers, moteurs, transmission et tendons) et la chaîne d’information (capteurs, microcontrôleur et télécommande) sont étudiées au fil des 36 questions.

| Problématique | Questions | Travail et notions à mobiliser | Temps conseillé |
| --- | --- | --- | --- |
| Tendons | Q1 à Q6 | Traction, loi de Hooke, mesure d’une longueur à l’échelle | 30 min |
| Unités de traction | Q7 à Q21 | Vis-écrou, cinématique et bilan de puissance, moteur à courant continu, dessin d’ensemble | 100 min |
| Autonomie | Q22 à Q24 | Courant moyen sur un cycle, capacité et dimensions de batterie | 20 min |
| Position des tendons | Q25 à Q30 | Résolution du codeur incrémental, chronogrammes, commande du pont en H | 30 min |
| Interface | Q31 à Q36 | Tests sur le code du CAN, pont diviseur, suiveur, câblage des boutons | 40 min |

Utiliser les 20 minutes de lecture prévues pour repérer les pages de données et distinguer les résultats calculés des valeurs imposées pour la suite. Q1, Q11 à Q14, Q22 à Q26 et Q33 sont des applications directes une fois les conventions posées. Q21 demande davantage de temps. Commencer par placer les grandes pièces en coupe, puis compléter les fixations en vue de bout.

Chercher d’abord chaque réponse sur le document indiqué. Les deux échelles d’un graphe ou les repères d’une coupe sont plus faciles à suivre sur le PDF du sujet. Les valeurs lues sur ces figures sont données à la précision du tracé.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d’actionnement (force et course) des tendons au niveau des unités de traction

Une traction simple impose une contrainte normale égale à l’effort axial divisé par la section. Dans le domaine de Hooke, l’allongement relatif est proportionnel à cette contrainte. Pour la course, distinguer la variation géométrique de longueur dans le gant et l’allongement du tendon entre le gant et le bloc de traction.

### Q1

> [!INDICATION]
> Relever dans le cahier des charges à combien de doigts correspond la valeur de la force totale.

#### Solution

La force nominale de la main est répartie entre les cinq doigts conformément au modèle de l’étude (DT4/16 et DT6/16).

$$
F_{\mathrm{doigt}} = \frac{F_{\mathrm{main}}}{5}
$$

$$
\boxed{F_{\mathrm{doigt}} = 15\ \mathrm{N}}
$$

Le partage entre cinq doigts conserve la tolérance de ±5 %, soit une plage de 14,25 à 15,75 N par doigt.

### Q2

> [!INDICATION]
> Identifier dans le formulaire de traction la propriété du matériau qui gouverne l’allongement sous un même effort.

#### Solution

À effort, longueur et section identiques, l’allongement élastique est inversement proportionnel au module de Young. Le tableau DT8/16 donne le module le plus élevé pour le **polyéthylène haut module (HMPE)**, avec $E=116\ \mathrm{GPa}$.

> [!METHODE]
> Le module de Young caractérise la raideur du matériau. La résistance à la traction concerne la tenue sous charge. Choisir d’abord le matériau pour l’allongement demandé, puis vérifier la contrainte avec le seuil approprié.

### Q3

> [!INDICATION]
> Calculer la section à partir du diamètre. Relier ensuite la contrainte à l’allongement relatif avec la loi de Hooke.

> [!INDICATION]
> Si la section est en millimètres carrés, exprimer la longueur en millimètres et le module en newtons par millimètre carré.

#### Solution

La section du tendon vaut $S=\pi d^2/4$, soit $0{,}196\ \mathrm{mm^2}$. La loi de Hooke en traction donne

$$
\Delta l = \frac{F_{\mathrm{doigt}}\,l}{E\,S}
$$

Avec $l=1\,400\ \mathrm{mm}$ et $E=116\,000\ \mathrm{N\,mm^{-2}}$, on obtient

$$
\boxed{\Delta l \simeq 0{,}92\ \mathrm{mm}}
$$

Le calcul peut se vérifier par la déformation relative, sans dimension.

$$
\varepsilon = \frac{F_{\mathrm{doigt}}}{ES}
$$

$$
\varepsilon \simeq 6{,}6\times 10^{-4}
$$

> [!PIEGE]
> La cote de 0,5 mm est un diamètre. L’utiliser comme rayon multiplierait la section par quatre.

### Q4

> [!INDICATION]
> Repérer sur les deux vues les extrémités du tendon artificiel et relever l’échelle annoncée.

> [!INDICATION]
> Suivre les courbures avec de petits segments successifs. Comparer les deux longueurs ainsi mesurées.

#### Solution

Sur le DR1/5 à l’échelle 1:1, on mesure le long de l’axe du tracé vert du tendon artificiel, par une succession de courts segments. On relève **environ 140 mm doigt déplié et 53 mm doigt plié**. Le déplacement nécessaire au gant est la différence des longueurs.

$$
c_{\mathrm{gant}} = L_{\text{déplié}} - L_{\text{plié}}
$$

$$
\boxed{c_{\mathrm{gant}} \simeq 87\ \mathrm{mm}}
$$

Les éléments de correction de l’épreuve retiennent **135 mm doigt déplié et 45 mm doigt plié**, soit **90 mm** de déplacement. La mesure sur le dessin reste approximative.

> [!METHODE]
> Sur le DR1/5 imprimé en taille réelle, reporter les segments sur une bande de papier. Dans le PDF, convertir leurs longueurs à partir des dimensions physiques de la page.

### Q5

> [!INDICATION]
> Recenser la part de course qui ferme le doigt et celle qui permet de tendre le tendon sous charge.

> [!INDICATION]
> Appliquer le coefficient de majoration à l’ensemble du déplacement nécessaire.

#### Solution

L’unité doit absorber le déplacement au gant et l’allongement sous charge. Le coefficient de 1,5 majore leur somme.

$$
c_{\min} = 1{,}5\left(c_{\mathrm{gant}}+\Delta l\right)
$$

$$
\boxed{c_{\min} \simeq 132\ \mathrm{mm}}
$$

Avec les 90 mm des éléments de correction et l’allongement arrondi à 1 mm, la même formule donne $1{,}5\times(90+1)=136{,}5\ \mathrm{mm}$.

La course de dimensionnement de 150 mm imposée à la problématique suivante dépasse les deux estimations. Pour la suite, utiliser les données imposées à chaque sous-partie.

### Q6

> [!INDICATION]
> Établir l’effort transmis dans un tendon avec l’hypothèse sur la gaine. En déduire la contrainte dans sa section.

> [!INDICATION]
> Lire l’intitulé de la colonne de résistance du DT8/16 avant de conclure sur le seuil disponible.

#### Solution

En l’absence de frottement dans la gaine, **la force d’actionnement nominale est de 15 N**. La contrainte normale dans le tendon est

$$
\sigma = \frac{F_{\mathrm{actionnement}}}{S}
$$

$$
\boxed{\sigma \simeq 76{,}4\ \mathrm{MPa}}
$$

La contrainte est très inférieure à la résistance à la traction tabulée du HMPE, $3\,600\ \mathrm{MPa}$. **La tenue au regard de la résistance tabulée est vérifiée.** Pour conclure au maintien dans le domaine élastique, il faudrait disposer d’une limite élastique $R_e$ supérieure à $76{,}4\ \mathrm{MPa}$. Le DT8/16 donne uniquement la résistance à la traction.

À la borne haute de la tolérance de force, 15,75 N par doigt donnent environ 80,2 MPa.

> [!METHODE]
> Pour vérifier la tenue élastique, comparer la contrainte à la limite élastique. Lorsque le sujet fixe un coefficient de sécurité, diviser la limite par ce coefficient.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d’actionnement (force et course) des tendons

Le moteur entraîne la vis par la courroie. L’écrou, empêché de tourner, entraîne le crochet en translation. La vitesse se transmet selon les rapports cinématiques. Pour relier les couples et les efforts, établir un bilan de puissance à chaque étage avec son propre rendement.

### 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

Le pas donne l’avance sur un tour. Le produit d’un couple par l’angle parcouru et celui d’une force par le déplacement sont deux expressions d’un travail. La comparaison des deux sur un tour évite de mélanger la fréquence en tours par minute et la vitesse angulaire.

### Q7

> [!INDICATION]
> Associer les avantages et inconvénients du DT8/16 aux colonnes du DR1/5.

> [!INDICATION]
> Pour la fiabilité, examiner les remarques sur l’usure et le principe de contact des pièces.

#### Solution

Cases à cocher sur le DR1/5 d’après les qualités de chaque solution indiquées dans le DT8/16.

| Solution | Simplicité | Rendement | Fiabilité | Rigidité | Faible encombrement |
| --- | --- | --- | --- | --- | --- |
| Tambour d’enroulement | Oui | — | — | — | — |
| Pignon-crémaillère | Oui | — | — | — | — |
| Levier | Oui | — | Oui | — | — |
| Vis-écrou classique | Oui | — | — | Oui | Oui |
| Vis-écrou à billes | Oui | Oui | Oui | Oui | Oui |
| Moteur linéaire | Oui | — | Oui | Oui | — |
| Pignon et courroie d’entraînement | — | Oui | — | — | — |

Pour le levier, on retient la fiabilité d’une articulation simple, dont le DT8/16 ne signale aucun risque particulier d’usure. Pour la vis classique, le DT8/16 cite explicitement la rigidité parmi les avantages.

Pour le moteur linéaire, le DT8/16 mentionne l’absence d’usure. Pour la vis à billes, le roulement limite l’usure par frottement par rapport à la vis classique. **La vis-écrou à billes est retenue** pour son très bon rendement, sa rigidité, sa compacité et la fiabilité permise par le roulement des billes. Son coût est plus élevé que celui de la vis classique.

Un tiret correspond à un inconvénient indiqué par le DT8/16 ou à un critère pour lequel le document est muet. La flexibilité de la courroie explique par exemple pourquoi sa case « rigidité » reste vide.

### Q8

> [!INDICATION]
> Relever le pas au diamètre nominal choisi. Sur le développé d’un tour d’hélice, identifier les deux côtés qui donnent la tangente de l’angle.

#### Solution

Pour le diamètre nominal $D=5\ \mathrm{mm}$, la ligne $5\times 2$ du DT9/16 donne **un pas $p$ de 2 mm par tour**. Le développé de l’hélice sur un tour donne un triangle de hauteur $p$ et de base $\pi D$.

$$
\alpha = \arctan\left(\frac{p}{\pi D}\right)
$$

$$
\boxed{\alpha \simeq 7{,}3^\circ}
$$

> [!PIEGE]
> Choisir la ligne du diamètre nominal de 5 mm. Le diamètre de 4 mm qui figure sur la même ligne est une autre cote de la vis.

### Q9

> [!INDICATION]
> Choisir la famille de courbes liée au contact roulant et repérer le facteur de frottement donné.

> [!INDICATION]
> Projeter l’angle d’hélice sur cette courbe, puis lire l’efficacité sur l’axe vertical.

#### Solution

Sur l’abaque du DT10/16, à l’abscisse $\alpha\simeq 7{,}3^\circ$, on rejoint la courbe de facteur de frottement $\mu=0{,}005$ et on lit l’ordonnée.

$$
\boxed{\eta_{\mathrm{vis}} \simeq 0{,}96}
$$

La formule théorique du DT10/16 fournit un contrôle. On calcule d’abord l’angle de frottement associé au facteur $\mu$.

$$
\varphi = \arctan(\mu)
$$

$$
\varphi \simeq 0{,}29^\circ
$$

En transformation d’un couple en translation, le rendement théorique est alors

$$
\eta_{\mathrm{vis}} = \frac{\tan\alpha}{\tan(\alpha+\varphi)}
$$

On retrouve environ 0,962, cohérent avec l’abaque.

> [!PIEGE]
> Le facteur de frottement est sans unité. Le convertir en angle pour l’introduire dans une somme avec l’angle d’hélice.

### Q10

> [!INDICATION]
> Partir du cas « couple vers déplacement linéaire » du DT10/16. Écrire le travail d’entrée et le travail utile sur un tour de la vis.

#### Solution

Pour la transformation d’un couple en déplacement linéaire, le travail utile par tour vaut $Fp$. Le travail d’entrée vaut $2\pi C_{\mathrm{vis}}$. Avec le pas exprimé en mètres, on a

$$
C_{\mathrm{vis}} = \frac{Fp}{2\pi\eta_{\mathrm{vis}}}
$$

Pour $F=15\ \mathrm{N}$ et $p=2{,}0\times 10^{-3}\ \mathrm{m}$, il vient

$$
\boxed{C_{\mathrm{vis}} \simeq 5{,}0\ \mathrm{mN\,m}}
$$

> [!METHODE]
> Le rendement est le rapport du travail utile au travail fourni. À force axiale donnée, une baisse du rendement augmente le couple d’entrée.

### Q11

> [!INDICATION]
> Partir de la vitesse linéaire requise par le délai maximal. Convertir cette vitesse en tours par minute avec l’avance par tour.

#### Solution

Le crochet doit parcourir la course imposée de 150 mm en 1,5 s au plus. La vitesse moyenne minimale est

$$
v_{\min} = \frac{c}{t_{\max}}
$$

$$
\boxed{v_{\min} = 100\ \mathrm{mm\,s^{-1}}}
$$

La vis fait avancer l’écrou d’un pas par tour. La fréquence en tours par minute s’obtient en multipliant $v_{\min}/p$ par 60.

$$
N_{\mathrm{vis}} = 60\frac{v_{\min}}{p}
$$

$$
\boxed{N_{\mathrm{vis}} = 3\,000\ \mathrm{tr\,min^{-1}}}
$$

La vis parcourt 50 tours par seconde car chaque tour déplace l’écrou de 2 mm. Multiplier ces 50 tours par le nombre de secondes dans une minute donne la fréquence demandée.

### 2.2 — Détermination des grandeurs d’entraînement du moteur à partir de la transmission de puissance par poulies-courroie

Une courroie crantée impose le même débit de dents au contact de chaque poulie. Le rapport de fréquences s’écrit aussi avec les vitesses angulaires, car elles diffèrent des fréquences en tours par minute par le même facteur de conversion.

$$
\omega = \frac{2\pi N}{60}
$$

### Q12

> [!INDICATION]
> Pour un même laps de temps, exprimer le nombre de dents qui passent devant un point fixe sur chacune des poulies.

#### Solution

Les nombres de dents défilant par minute sont égaux sur les deux poulies. Avec le rapport défini en sortie sur entrée, il vient

$$
r = \frac{N_{\mathrm{vis}}}{N_m}
$$

$$
r = \frac{Z_m}{Z_v}
$$

$$
\boxed{r = 0{,}525}
$$

La réduction exprimée en entrée sur sortie vaut environ **1,90**.

Le bilan des dents s’écrit

$$
Z_vN_{\mathrm{vis}} = Z_mN_m
$$

La poulie de vis étant la plus grande, elle tourne plus lentement que la poulie de moteur. Ce sens de variation permet de vérifier le rapport choisi.

### Q13

> [!INDICATION]
> Isoler la fréquence moteur dans la définition du rapport utilisée à la Q12, en prenant la fréquence de vis imposée.

#### Solution

Avec la fréquence de vis imposée de $3\,000\ \mathrm{tr\,min^{-1}}$,

$$
N_m = \frac{N_{\mathrm{vis}}}{r}
$$

$$
\boxed{N_m \simeq 5\,714{,}3\ \mathrm{tr\,min^{-1}}}
$$

Pour respecter le délai de 1,5 s avec une consigne entière en tr/min, on arrondit $3\,000\times 40/21$ par excès à **5 715 tr/min**.

### Q14

> [!INDICATION]
> Écrire chaque puissance comme le produit d’un couple et d’une vitesse angulaire. Remonter de la puissance à la vis à la puissance fournie par le moteur.

#### Solution

La puissance mécanique transmise à la vis est égale à la puissance du moteur multipliée par $\eta_{\mathrm{pc}}$, le rendement de la transmission par poulies et courroie.

$$
C_{\mathrm{vis}}\omega_{\mathrm{vis}} = \eta_{\mathrm{pc}} C_m\omega_m
$$

$$
C_m = \frac{r C_{\mathrm{vis}}}{\eta_{\mathrm{pc}}}
$$

Avec $C_{\mathrm{vis}}=5\ \mathrm{mN\,m}$ et $\eta_{\mathrm{pc}}=0{,}95$, on obtient

$$
\boxed{C_m \simeq 2{,}76\ \mathrm{mN\,m}}
$$

Le couple ramené au moteur avec un rendement unitaire serait de 2,625 mN·m. Les pertes l’augmentent jusqu’à 2,76 mN·m.

### 2.3 — Choix de la motorisation et de sa commande

À tension fixée, la courbe couple-vitesse d’un moteur à courant continu se modélise par une droite entre le point à vide et le point de blocage. Comparer les données à la même tension et au couple de service. Le tableau sert à présélectionner les moteurs, puis le graphe permet de contrôler le modèle choisi.

### Q15

> [!INDICATION]
> Lire pour chaque modèle les dimensions, la tension nominale et les deux extrémités de la caractéristique couple-vitesse.

> [!INDICATION]
> Vérifier les deux conditions de vitesse à 3 mN·m. Comparer l’encombrement parmi les moteurs qui passent tous les critères.

#### Solution

Les valeurs imposées sont $C_m=3\ \mathrm{mN\,m}$ et $N\geq 6\,200\ \mathrm{tr\,min^{-1}}$. On vérifie aussi $U_m\leq 15\ \mathrm{V}$, puis les critères constructeur sur la demi-vitesse à vide et le demi-couple de démarrage. À partir des deux points extrêmes du DT13/16, on estime la vitesse en charge avec la caractéristique affine d’un moteur à courant continu.

$$
N(C_m) \simeq N_0\left(1-\frac{C_m}{C_d}\right)
$$

| Modèle | Tension ≤ 15 V | $C_m<C_d/2$ | $N\geq 6\,200$ et $N>N_0/2$ (tr/min) | Diamètre × longueur |
| --- | --- | --- | --- | --- |
| SR 1016 012 | Oui, 12 V | Non, seuil 1,16 mN·m | Non, couple de 3 mN·m inaccessible | 10 × 16 mm |
| CXR 1741 | Oui, 12 V | Oui, seuil 13,95 mN·m | Oui, environ 6 783, seuil constructeur 3 800 | 17 × 41 mm |
| CR 2657 012 | Oui, 12 V | Oui, seuil 139 mN·m | Oui selon l’estimation, environ 6 232, seuil constructeur 3 150 | 26 × 57 mm |
| S/G 1624 012S | Oui, 12 V | Non, seuil 2,115 mN·m | Non, environ 3 780, seuil constructeur 6 500 | 16 × 24 mm |

**Le Faulhaber CXR 1741 en version 12 V (1741U012CXR) est retenu.** Il satisfait les critères et son encombrement est inférieur à celui du CR 2657 012.

Le CR 2657 012 franchit le seuil des 6 200 tr/min d’environ 32 tr/min selon cette estimation. Le CXR 1741 offre une marge de vitesse plus large.

> [!PIEGE]
> La vitesse à vide sert à construire le seuil constructeur. Le minimum de 6 200 tr/min s’applique à la vitesse au couple de service.

### Q16

> [!INDICATION]
> Identifier parmi les courbes du DR2/5 celle qui exprime la grandeur demandée en fonction du couple.

#### Solution

Sur le DR2/5, tracer la verticale passant par $C_m=3\ \mathrm{mN\,m}$ et marquer son intersection avec **la droite noire de vitesse $N$**. C’est le point de fonctionnement couple-vitesse.

### Q17

> [!INDICATION]
> Projeter le point de fonctionnement sur l’axe de sa grandeur. Utiliser la couleur de la courbe pour choisir l’échelle.

#### Solution

Depuis ce point, tracer l’horizontale vers l’échelle noire de vitesse, immédiatement à gauche du graphe. On lit

$$
\boxed{N \simeq 6\,800\ \mathrm{tr\,min^{-1}}}
$$

Le point se situe entre les deux graduations de 6 000 et 7 000 tr/min, plus près de la seconde.

### Q18

> [!INDICATION]
> Retrouver dans le sujet le seuil d’usage et le seuil préconisé par le fabricant. Les comparer à la même vitesse en charge.

#### Solution

La vitesse relevée dépasse le minimum de $6\,200\ \mathrm{tr\,min^{-1}}$. Elle dépasse aussi la moitié de la vitesse à vide.

$$
\frac{N_0}{2} = 3\,800\ \mathrm{tr\,min^{-1}}
$$

**Les deux conditions de fréquence de rotation sont satisfaites.**

La marge sur l’exigence d’usage est d’environ 600 tr/min.

### Q19

> [!INDICATION]
> Chercher le point où l’arbre s’arrête sur la caractéristique de vitesse. À son abscisse, aller chercher la lecture sur l’échelle de courant.

#### Solution

Le blocage correspond à une vitesse nulle, à l’abscisse du couple de démarrage, vers $28\ \mathrm{mN\,m}$. À cette abscisse, le pointillé rouge donne, sur l’échelle rouge du courant,

$$
\boxed{I_{\max} \simeq 2{,}0\ \mathrm{A}}
$$

On peut contrôler cet ordre de grandeur avec la résistance d’induit du DT14/16. Au blocage, la force contre-électromotrice est nulle. En régime établi, le courant vaut approximativement

$$
I_{\mathrm{bloc}} = \frac{U_m}{R_{\mathrm{induit}}}
$$

L’application à 12 V et 5,8 Ω donne environ 2,07 A, en accord avec la lecture graphique.

### Q20

> [!INDICATION]
> Comparer séparément la tension et le courant de blocage aux limites correspondantes du driver.

#### Solution

Le DRV8800 accepte 36 V à l’alimentation et 2,8 A en crête par moteur. La tension nominale du moteur est de 12 V et le courant de blocage est d’environ 2,0 A. **Le driver est compatible en tension et en courant de crête.**

Les 36 V caractérisent le driver. Pour retrouver le point de fonctionnement donné par le DR2/5, on se place aux 12 V nominaux du moteur.

### 2.4 — Représentation des solutions constructives d’une unité de traction

Les surfaces d’appui et de centrage assurent la mise en position, ou MIP. Les vis, anneaux et brides assurent le maintien en position, ou MAP. Pour un guidage par deux roulements, repérer le palier qui fixe la position axiale et le palier qui peut absorber les écarts de longueur au montage.

### Q21

> [!INDICATION]
> Sur la coupe, repérer la face de bout du tube, le côté de la transmission, les deux roulements et la fente qui guide le crochet.

> [!INDICATION]
> Pour chaque liaison, choisir les surfaces qui placent les pièces puis les organes qui les retiennent. Vérifier la continuité de la reprise de l’effort axial de la vis jusqu’au tube.

#### Solution

Proposition à reporter sur la coupe C-C du DR3/5. La vis est en haut, le moteur en dessous et la transmission est à droite, à l’extérieur du support avant.

| Ensemble | Mise en position (MIP) | Maintien en position (MAP) et jeux |
| --- | --- | --- |
| Guidage de la vis | Centrer les deux roulements dans des alésages coaxiaux des supports. Monter les bagues intérieures sur les portées de la vis en reprenant l’ajustement Ø5 H7/p6 indiqué. | À l’avant, arrêter la bague extérieure entre un épaulement et un couvercle vissé, avec jeu autour de l’arbre. Immobiliser la bague intérieure sur la portée lisse par le serrage indiqué, complété par collage. Ce palier fixe reprend l’effort axial. À l’arrière, prévoir une bague extérieure coulissante axialement dans son logement et un jeu de bout. |
| Supports avant et arrière sur le profilé | Appuyer les supports sur les faces de bout du tube et les centrer par un emboîtement court dans le profil. | Tracer quatre vis autotaraudeuses par support dans l’axe des logements longitudinaux repérés en vue de bout. Loger les têtes cylindriques dans des lamages et laisser du jeu dans les trous de passage. Seuls les avant-trous du tube reçoivent les filets. Pour un profilé en métal tendre, choisir le bout plat F du DT12/16. |
| Moteur sur le support avant | Plaquer la face de fixation du moteur sur le support et guider son bossage Ø6 avec un faible jeu dans une lumière verticale (DT14/16). | Passer trois vis à 120° dans trois lumières parallèles à la première et les engager dans les taraudages M1,6 sur le cercle Ø10. Adapter la longueur à l’épaisseur du support et à la profondeur taraudée de 3,5 mm. Serrer après réglage de la tension de la courroie. Laisser un jeu entre les têtes et la poulie. |
| Poulies-courroie | Monter la poulie de 21 dents à alésage Ø2 H7 sur l’arbre du moteur. Pour la vis, choisir la poulie de 40 dents avec un ajustement Ø3 H7/h6 sur le tourillon d’extrémité. Orienter les moyeux vers le support et aligner les dentures dans un même plan. | Serrer les vis de pression des moyeux sur les portées, avec méplats si nécessaire. Enrouler la courroie crantée de 72 dents, au pas de 1 mm et de largeur 3 mm, autour des deux poulies flasquées. Laisser un jeu axial entre moyeux et support. |
| Écrou à billes et crochet | Sur la vis $5\times 2$, loger l’écrou cylindrique Ø10 g6 de longueur 14 mm dans un porte-écrou alésé Ø10 H7, en appui sur un épaulement. Décaler ce logement le long de la vis pour dégager la lame du crochet. | Fermer le logement par une bride vissée et engager une languette dans la rainure de largeur 2 mm de l’écrou, avec jeu au fond, pour reprendre le couple. Fixer la lame entre les deux joues du porte-écrou par deux vis transversales passant dans les perçages du crochet. Guider le crochet en translation dans la fente longitudinale du tube. Laisser un jeu de coulissement sur toute la course. |

Les références de poulies du DT11/16 correspondant à cette proposition sont **6A18M021DF3002** côté moteur et **6A18M040DF3003** côté vis.

```text
Coupe C-C de principe, hors échelle
  arrière                         crochet          avant
                                     │
       ┌──────────── profilé ────────┼───────────┐
  ┌────┤         ┌─────────┬────●────┴───●──┐    ├────┐
  │    │         │         ├────────────────┘    │    │
  │ RL ╞══ vis ══╡  écrou  ╞═════════════════════╡ RF ╞══[40]
  └────┤         └─────────┘                     │    │    ║
       └─────────────────────────────────────────┤    │    ║
                            ┌────────────────────┤    │    ║
                            │       moteur       ╞════╪══[21]
                            └────────────────────┴────┘

Vue de bout côté poulies       Fixation du support avant
  ┌─────────────────┐          (coupe locale passant par ○)
  │ ○   ╭─────╮   ○ │
  │    ╱       ╲    │            profilé     support
  │   │    40   │   │          ────────────┬─────────┐
  │ ○  ╲       ╱  ○ │             /////////│      ┌──┤
  │     ╲     ╱     │             ════════════════╡  │
  │      ╲   ╱      │             /////////│      └──┤
  │      (21)       │          ────────────┴─────────┘
  └─────────────────┘
```

RL désigne le roulement arrière libre axialement dans son support et RF le roulement avant fixe. Les points pleins repèrent les fixations du crochet sur le porte-écrou et les cercles vides celles du support sur le tube. La courroie relie les poulies de 40 et 21 dents sans croisement.

Les dispositifs d’arrêt doivent porter séparément sur la bague qu’ils retiennent. Comme les axes des autotaraudeuses sont hors du plan de coupe, les repérer en vue de bout dans les quatre logements du profilé.

La lame du crochet représentée sur le DR3/5 est trop mince pour recevoir directement l’alésage Ø10. Dans une coupe transversale au niveau des deux joues, montrer le passage d’une vis à travers la première joue et le crochet, puis son engagement dans la joue opposée. Le porte-écrou et le crochet doivent pouvoir parcourir ensemble les 150 mm entre les supports.

> [!PIEGE]
> Choisir les alésages de poulies d’après le tourillon réduit côté vis et l’arbre du moteur. Le Ø5 du DR3/5 concerne les roulements.

## Problématique 3 — Choisir la batterie en rapport avec l’autonomie indiquée dans le cahier des charges tout en minimisant l’encombrement

L’aire sous le chronogramme du courant représente la quantité d’électricité délivrée. Sur un cycle de plusieurs paliers, chaque durée sert de poids dans la moyenne. La capacité d’une batterie en ampères-heures se compare ensuite à la consommation moyenne multipliée par la durée en heures.

### Q22

> [!INDICATION]
> Découper le cycle aux changements de courant. Pondérer chaque palier par le temps pendant lequel il dure.

#### Solution

Sur un cycle de durée $T=18\ \mathrm{s}$, la moyenne est pondérée par les durées $\Delta t_k$ de chaque palier de courant.

$$
\langle I \rangle = \frac{\sum_k I_k\Delta t_k}{T}
$$

Le numérateur vaut $0{,}10\times 10+2{,}6\times 1+0{,}50\times 5+0{,}20\times 2$ en ampères-secondes.

$$
\boxed{\langle I \rangle \simeq 0{,}36\ \mathrm{A}}
$$

Les trois changements de courant sont aux instants 10, 11 et 16 s. Le maintien dure donc 5 s. Au total, le cycle consomme 6,5 A·s pendant 18 s.

> [!PIEGE]
> Une moyenne arithmétique des intensités conviendrait pour quatre paliers de même durée.

### Q23

> [!INDICATION]
> Prendre la borne haute de la plage d’autonomie et la valeur moyenne de courant issue des essais en usage habituel.

#### Solution

L’autonomie maximale demandée par FC5 est de **8 h**. Avec le courant moyen imposé de $0{,}40\ \mathrm{A}$, la capacité nécessaire est

$$
Q = \langle I \rangle\,t
$$

$$
\boxed{Q = 3{,}2\ \mathrm{Ah}}
$$

En coulombs, 3,2 Ah représentent 11 520 C.

### Q24

> [!INDICATION]
> Filtrer les modèles sur la technologie, la tension et la capacité minimale. Comparer ensuite les dimensions des modèles admissibles.

#### Solution

Les trois batteries du DT13/16 sont lithium-ion, de tension nominale 14,4 V, et offrent une capacité supérieure à 3,2 Ah. On compare le volume de leur parallélépipède d’encombrement.

$$
V_{\mathrm{env}} = Llh
$$

La **RRC2054** fournit 3,45 Ah pour des dimensions de 85 × 77 × 22 mm. Son volume d’encombrement est d’environ 144 cm³, contre 254 cm³ pour la RRC2054-2 et 375 cm³ pour la RRC2024. Elle est **la plus compacte**. À $0{,}40\ \mathrm{A}$, l’autonomie nominale s’obtient par

$$
t = \frac{Q_{\mathrm{nom}}}{\langle I \rangle}
$$

$$
\boxed{t \simeq 8{,}6\ \mathrm{h}}
$$

> [!METHODE]
> Une capacité de 3,45 Ah pour un besoin de 3,2 Ah donne une marge nominale de 0,25 Ah.

## Problématique 4 — Valider le choix des composants de la chaîne d’information pour capter la position des tendons

Le codeur relève une rotation relative de l’arbre moteur. Le nombre d’impulsions donne l’amplitude du mouvement et l’ordre des deux canaux son sens. Une référence mécanique à la mise sous tension permet ensuite d’exprimer le déplacement du crochet à partir d’une origine.

### 4.1 — Validation du choix du capteur de position

Le DT14/16 fournit un nombre d’impulsions par tour et par canal. Chaque impulsion complète correspond à un secteur angulaire. Le comptage d’un seul type de front sur un seul canal donne une mesure à cette résolution.

### Q25

> [!INDICATION]
> Partager un tour moteur par le nombre d’impulsions sur un canal. Traduire le degré demandé en inégalité sur ce nombre.

#### Solution

Sur un canal, pour $n$ impulsions par tour, la résolution angulaire est

$$
\Delta\theta = \frac{360^\circ}{n}
$$

La condition $\Delta\theta\leq 1^\circ$ impose au moins 360 impulsions par tour. **Le premier modèle du DT14/16 qui convient est l’IE2-512**, avec une résolution d’environ $0{,}70^\circ$.

Le calibre précédent, 256, donne un pas de 1,41° par impulsion.

### Q26

> [!INDICATION]
> Utiliser les tours du moteur, où est monté le codeur. Multiplier par le nombre d’impulsions d’une seule sortie par tour.

#### Solution

Sur A ou sur B, le nombre d’impulsions est le produit du nombre de tours moteur par le nombre d’impulsions par tour. On emploie les **155 tours moteur imposés à cette question**.

$$
n_{\mathrm{course}} = n\,n_{\mathrm{tours,m}}
$$

$$
\boxed{n_{\mathrm{course}} = 79\,360\ \text{impulsions}}
$$

> [!PIEGE]
> Avec les poulies de la Q12, 75 tours de vis correspondent à $75\times 40/21\simeq 142{,}86$ tours moteur, soit environ **73 143 impulsions par canal**. Les 79 360 impulsions répondent à la donnée de 155 tours de la Q26, incompatible avec ce rapport.

### 4.2 — Prise d’origine du système

Dans un pont en H, le sens du courant dépend de la polarité appliquée au moteur. Les entrées logiques fixent cette polarité ou le mode d’arrêt. Lors de la prise d’origine, le moteur reste commandé jusqu’à ce que le programme détecte la butée.

### Q27

> [!INDICATION]
> Dans chaque phase en mouvement, repérer lequel des deux canaux change d’état en premier pour deux fronts de même type.

> [!INDICATION]
> Comparer l’ordre obtenu à la convention horaire et antihoraire du DT14/16.

#### Solution

Selon le DT14/16, **A en avance sur B correspond au sens horaire**, et B en avance sur A au sens antihoraire. On compare les fronts homologues des chronogrammes du DR4/5.

| Cas | Tension moteur | Ordre des fronts | Sens |
| --- | --- | --- | --- |
| 1, retour à l’origine | $U_m<0$ | B avant A | **Antihoraire** |
| 3, déplacement vers le serrage | $U_m>0$ | A avant B | **Horaire** |

On retrouve le même déphasage en comparant deux fronts montants homologues.

### Q28

> [!INDICATION]
> Sélectionner dans le DT16/16 une ligne par phase, à partir du signe de la tension et du freinage demandé.

#### Solution

Les trois phases demandent successivement la tension négative, le freinage lent à tension nulle et la tension positive. La table du DT16/16 donne les états suivants.

| Entrée | Cas 1, retour à l’origine | Cas 2, arrêt avec freinage lent | Cas 3, serrage |
| --- | --- | --- | --- |
| PHASE | 0 | X (choix 1) | 1 |
| ENABLE | 1 | 0 | 1 |
| MODE | X | 1 | X |
| nSLEEP | 1 | 1 | 1 |

X désigne un état indifférent selon la ligne de fonctionnement utilisée. On peut conserver MODE à 1 sur tout le cycle. Le choix PHASE à 1 à l’arrêt sélectionne le freinage lent sans ambiguïté dans la table du DT16/16.

En freinage lent, le pont est actif et met les bornes du moteur au même potentiel. Avec nSLEEP à 0, le pont serait en haute impédance.

### Q29

> [!INDICATION]
> Comparer le défilement des fronts pendant la rotation et quand l’arbre est immobile. Choisir une grandeur temporelle que le programme peut surveiller.

#### Solution

**Le blocage se traduit par la disparition des fronts sur A et B.** Pendant l’ordre de retour, le programme détecte la butée lorsque le temps écoulé depuis le dernier front dépasse une temporisation choisie. Le compteur de position peut alors être remis à zéro.

Les niveaux immobiles dépendent de la position en butée. Fixer la temporisation au-delà de l’intervalle normal entre fronts en mouvement.

### Q30

> [!INDICATION]
> Repérer dans le DT16/16 le composant qui permet de convertir le courant moteur en un signal mesurable.

> [!INDICATION]
> Relier l’annulation de la vitesse au changement de courant dans le moteur.

#### Solution

Pendant le retour sous tension, le courant dans la résistance $R_{\mathrm{SENSE}}$ du pont en H circule vers la masse. Son intensité est la valeur absolue du courant moteur $I_m$ orienté de OUT+ vers OUT−.

$$
V_{\mathrm{SENSE}} = R_{\mathrm{SENSE}}\,\lvert I_m\rvert
$$

Au blocage, la force contre-électromotrice s’annule et le courant tend vers sa valeur de blocage. **Un dépassement persistant d’un seuil de courant pendant le retour signale la butée.** La temporisation évite de confondre ce cas avec la pointe de démarrage.

En régime électrique établi, la tension moteur se répartit entre la chute ohmique et la force contre-électromotrice $E_m$.

$$
U_m = R_{\mathrm{induit}} I_m + E_m
$$

Pour un sens de marche fixé, la disparition de la force contre-électromotrice augmente la valeur absolue du courant. Le microcontrôleur peut comparer le signal de mesure à un seuil caractérisé en essais, puis commander le freinage lent lorsque le dépassement se prolonge.

## Problématique 5 — Proposer une Interface Homme-Machine (I.H.M.) pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2 (DT4/16)

La télécommande traite ici trois informations. Pour la batterie, le CAN produit un code numérique à comparer à des seuils. Pour la force mesurée, le montage adapte la résistance du capteur en une tension. Pour le réglage de la consigne, deux entrées logiques détectent les appuis.

### 5.1 — Visualisation du niveau de batterie

Chaque comparaison doit couvrir un intervalle de codes du CAN. Le sens de parcours des seuils et le choix de l’inégalité déterminent le traitement des valeurs aux frontières.

### Q31

> [!INDICATION]
> Partir du premier losange du DR4/5 et suivre la branche « non » vers les seuils plus bas.

> [!INDICATION]
> Associer les codes du CAN de la table de seuils aux écritures de PORTB qui donnent le nombre de voyants blancs voulu.

#### Solution

Sur le DR4/5, lire $N_{\mathrm{CAN}}$, puis suivre la branche « non » d’un test jusqu’au suivant. Chaque branche « oui » mène à l’écriture indiquée, puis à la fin de l’algorigramme.

| Test, dans l’ordre | Valeur à écrire dans PORTB sur « oui » |
| --- | --- |
| $N_{\mathrm{CAN}}>828$ | `$15` |
| $N_{\mathrm{CAN}}>796$ | `$7` |
| $N_{\mathrm{CAN}}>767$ | `$3` |
| $N_{\mathrm{CAN}}>736$ | `$1` |

Si le dernier test est faux, écrire **`$16`** dans PORTB. Les valeurs de PORTB sont transcrites dans la notation du sujet. Si les quatre voyants blancs sont sur PB0 à PB3 et le rouge sur PB4, les nombres 15 et 16 sont à lire en décimal. Les masques hexadécimaux correspondants sont `0x0F` et `0x10`.

Avec les comparaisons strictes du DR4/5, 828 allume trois voyants blancs, 796 en allume deux, 767 en allume un et 736 allume le voyant rouge. Le code 859 suit déjà la première branche « oui ». Chaque mesure doit mener à une seule écriture du port.

> [!METHODE]
> Un essai sur chaque seuil, puis juste au-dessus, vérifie la cohérence de la chaîne de tests avec les signes de comparaison du diagramme à compléter.

### 5.2 — Acquisition de la force de serrage

Un pont diviseur fournit une fraction de la tension d’alimentation. Un suiveur reproduit cette tension à sa sortie, tout en prélevant un courant négligeable au point milieu. Vérifier sur le schéma quelle résistance est reliée à la masse pour l’expression du numérateur.

### Q32

> [!INDICATION]
> Repérer la graduation 20 N dans la décennie de 10 à 100 N. Reporter le point de la courbe sur l’échelle verticale.

#### Solution

Sur le graphe à échelles logarithmiques du DT15/16, partir de 20 N, rejoindre la courbe et lire l’ordonnée, comprise entre 0,7 et 0,8 kΩ.

$$
\boxed{R(20\ \mathrm{N}) \simeq 0{,}75\ \mathrm{k\Omega}}
$$

> [!PIEGE]
> Sur chacun des deux axes, l’espacement graphique suit le logarithme. Entre les graduations 10 et 100, la graduation 20 est près de 10. Utiliser les lignes secondaires du quadrillage.

### Q33

> [!INDICATION]
> Suivre le trajet du courant de l’alimentation à la masse. Identifier la résistance aux bornes de laquelle la tension d’entrée est mesurée.

#### Solution

Le capteur $R$ est relié au $+5\ \mathrm{V}$ et $R_1$ à la masse. Comme le courant dans l’entrée non-inverseuse est négligeable, $R$ et $R_1$ sont parcourus par le même courant. Le diviseur de tension donne

$$
\boxed{V_+ = V_{\mathrm{dd}}\frac{R_1}{R+R_1}}
$$

Le courant dans la branche résistive vaut

$$
I_{\mathrm{div}} = \frac{V_{\mathrm{dd}}}{R+R_1}
$$

### Q34

> [!INDICATION]
> Repérer le retour direct de la sortie de l’amplificateur sur l’entrée inverseuse.

> [!INDICATION]
> Multiplier l’égalité du diviseur par son dénominateur, puis regrouper les termes qui contiennent la résistance de réglage.

#### Solution

L’amplificateur est monté en suiveur, donc $V_{\mathrm{OUT}}=V_+$. On isole $R_1$ dans la relation du constructeur.

$$
R_1 = \frac{V_{\mathrm{OUT}}}{V_{\mathrm{dd}}-V_{\mathrm{OUT}}}\,R
$$

Avec une alimentation de 5 V, une sortie visée à 4 V et $R\simeq 0{,}75\ \mathrm{k\Omega}$ à 20 N, la valeur calculée de $R_1$ est **environ $3{,}0\ \mathrm{k\Omega}$**.

L’étape intermédiaire après regroupement est

$$
V_{\mathrm{OUT}}R = (V_{\mathrm{dd}}-V_{\mathrm{OUT}})R_1
$$

Ici, l’écart entre l’alimentation et la sortie visée vaut 1 V. La résistance de réglage vaut donc quatre fois celle du capteur au point de calcul.

### Q35

> [!INDICATION]
> Étudier comment la tension de sortie évolue quand on augmente la résistance de réglage à force fixée.

> [!INDICATION]
> Repérer les deux valeurs E12 qui encadrent le résultat de la Q34 et tester le respect du plafond.

#### Solution

À force donnée, $V_{\mathrm{OUT}}$ augmente avec $R_1$. On retient donc la plus grande valeur E12 inférieure ou égale à la valeur calculée.

$$
\boxed{R_1 = 2{,}7\ \mathrm{k\Omega}}
$$

Le diviseur donne environ **3,91 V à 20 N**. Avec la valeur E12 suivante, $3{,}3\ \mathrm{k\Omega}$, il donnerait environ 4,07 V. Comme la résistance du FSR croît quand la force diminue, la tension reste inférieure au plafond pour le reste de la plage étudiée.

Pour voir le sens de variation, on peut diviser le numérateur et le dénominateur par $R_1$.

$$
V_{\mathrm{OUT}} = \frac{V_{\mathrm{dd}}}{1+R/R_1}
$$

À force croissante, $R$ diminue et la sortie monte. Le point à 20 N suffit ainsi pour vérifier le maximum dans le modèle nominal.

### 5.3 — Acquisition de la force souhaitée par l’opérateur

Une entrée logique doit avoir un niveau défini même lorsque son bouton est ouvert. Une résistance de rappel vers la masse fixe un état bas au repos. Le contact fermé impose le niveau de l’alimentation au même nœud.

### Q36

> [!INDICATION]
> Construire une branche par entrée. Décider quel élément fixe le niveau de l’entrée au repos et quel élément le fixe à l’appui.

#### Solution

Les deux boutons sont normalement ouverts. Le nœud entre chaque bouton et sa résistance de rappel va à l’entrée correspondante.

```text
+5 V ── bouton « + » ──┬── PA0
                       └── R2, 56 kΩ ── masse

+5 V ── bouton « − » ──┬── PA1
                       └── R1, 56 kΩ ── masse
```

**Au repos**, la résistance ramène l’entrée à la masse, donc à 0. **À l’appui**, le bouton relie l’entrée au +5 V, donc à 1.

En appuyant sur les deux boutons, on obtient un niveau 1 sur les deux entrées. Chaque résistance limite le courant dans sa propre branche.

## Bilan

Pour un dimensionnement mécanique, partir de l’effort par tendon, puis séparer la course géométrique, l’allongement élastique et la course imposée pour la vérification. Le pas de vis transforme la vitesse linéaire en vitesse de rotation. Les rendements s’appliquent au passage d’une puissance à l’autre, ce qui fournit le couple à chaque étage.

Pour un choix de composant, convertir la spécification en grandeurs directement comparables à la fiche technique. Refaire l’exercice de la Q15 à un autre couple entraîne à situer un point moteur en charge. Modifier la durée d’un palier de la Q22 permet de prévoir l’évolution de l’autonomie sans recalculer le chronogramme en entier.

Pour la mesure et la commande, relier chaque information physique au signal exploité par le microcontrôleur. Revoir le comptage d’impulsions à partir d’une origine, la lecture d’un pont diviseur et le câblage d’une entrée au repos. Les changements de convention se vérifient sur les points limites, par exemple un code du CAN égal à un seuil ou l’arrêt du défilement des fronts en butée.
