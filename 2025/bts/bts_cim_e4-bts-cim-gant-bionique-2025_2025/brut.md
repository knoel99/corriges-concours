# BTS CIM — E4 — Gant bionique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9a44dc12ac2cf50194b6cfc81832eed9834715b7#diff-c64a9b68b0eacee4eaff3ff6a69d7b5f79dd381d6eb653ccf24b9311ae8d450c) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure 4 heures. Elle étudie un gant autonome qui fournit une partie de l’effort de préhension pour réduire la sollicitation de la main. Les cinq doigts possèdent chacun un tendon, un capteur de force et une unité de traction indépendante. Les 36 questions traitent successivement des tendons, de la motorisation et de la transmission, de la batterie, du repérage des tendons et de l’interface homme-machine. Les lectures graphiques sont effectuées sur le PDF du sujet.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d’actionnement (force et course) des tendons au niveau des unités de traction

### Q1

#### Solution

La force nominale de la main est répartie entre les cinq doigts conformément au modèle de l’étude (DT4/16 et DT6/16).

$$
F_{\mathrm{doigt}} = \frac{F_{\mathrm{main}}}{5}
$$

$$
\boxed{F_{\mathrm{doigt}} = 15\ \mathrm{N}}
$$

### Q2

#### Solution

À effort, longueur et section identiques, l’allongement élastique est inversement proportionnel au module de Young. Le tableau DT8/16 donne le module le plus élevé pour le **polyéthylène haut module (HMPE)**, avec $E=116\ \mathrm{GPa}$.

### Q3

#### Solution

La section du tendon vaut $S=\pi d^2/4$, soit $0{,}196\ \mathrm{mm^2}$. La loi de Hooke en traction donne

$$
\Delta l = \frac{F_{\mathrm{doigt}}\,l}{E\,S}
$$

Avec $l=1\,400\ \mathrm{mm}$ et $E=116\,000\ \mathrm{N\,mm^{-2}}$, on obtient

$$
\boxed{\Delta l \simeq 0{,}92\ \mathrm{mm}}
$$

### Q4

#### Solution

Sur le DR1/5 à l’échelle 1:1, on mesure le long de l’axe du tracé vert du tendon artificiel, par une succession de courts segments. On relève **environ 140 mm doigt déplié et 53 mm doigt plié**. Le déplacement nécessaire au gant est la différence des longueurs.

$$
c_{\mathrm{gant}} = L_{\text{déplié}} - L_{\text{plié}}
$$

$$
\boxed{c_{\mathrm{gant}} \simeq 87\ \mathrm{mm}}
$$

Les éléments de correction de l’épreuve retiennent **135 mm doigt déplié et 45 mm doigt plié**, soit **90 mm** de déplacement. La mesure sur le dessin reste approximative.

### Q5

#### Solution

L’unité doit absorber le déplacement au gant et l’allongement sous charge. Le coefficient de 1,5 majore leur somme.

$$
c_{\min} = 1{,}5\left(c_{\mathrm{gant}}+\Delta l\right)
$$

$$
\boxed{c_{\min} \simeq 132\ \mathrm{mm}}
$$

Avec les 90 mm des éléments de correction et l’allongement arrondi à 1 mm, la même formule donne $1{,}5\times(90+1)=136{,}5\ \mathrm{mm}$.

### Q6

#### Solution

En l’absence de frottement dans la gaine, **la force d’actionnement nominale est de 15 N**. La contrainte normale dans le tendon est

$$
\sigma = \frac{F_{\mathrm{actionnement}}}{S}
$$

$$
\boxed{\sigma \simeq 76{,}4\ \mathrm{MPa}}
$$

La contrainte est très inférieure à la résistance à la traction tabulée du HMPE, $3\,600\ \mathrm{MPa}$. **La tenue au regard de la résistance tabulée est vérifiée.** Pour conclure au maintien dans le domaine élastique, il faudrait disposer d’une limite élastique $R_e$ supérieure à $76{,}4\ \mathrm{MPa}$. Le DT8/16 donne uniquement la résistance à la traction.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d’actionnement (force et course) des tendons

### 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

### Q7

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

### Q8

#### Solution

Pour le diamètre nominal $D=5\ \mathrm{mm}$, la ligne $5\times 2$ du DT9/16 donne **un pas $p$ de 2 mm par tour**. Le développé de l’hélice sur un tour donne un triangle de hauteur $p$ et de base $\pi D$.

$$
\alpha = \arctan\left(\frac{p}{\pi D}\right)
$$

$$
\boxed{\alpha \simeq 7{,}3^\circ}
$$

### Q9

#### Solution

Sur l’abaque du DT10/16, à l’abscisse $\alpha\simeq 7{,}3^\circ$, on rejoint la courbe de facteur de frottement $\mu=0{,}005$ et on lit l’ordonnée.

$$
\boxed{\eta_{\mathrm{vis}} \simeq 0{,}96}
$$

### Q10

#### Solution

Pour la transformation d’un couple en déplacement linéaire, le travail utile par tour vaut $Fp$. Le travail d’entrée vaut $2\pi C_{\mathrm{vis}}$. Avec le pas exprimé en mètres, on a

$$
C_{\mathrm{vis}} = \frac{Fp}{2\pi\eta_{\mathrm{vis}}}
$$

Pour $F=15\ \mathrm{N}$ et $p=2{,}0\times 10^{-3}\ \mathrm{m}$, il vient

$$
\boxed{C_{\mathrm{vis}} \simeq 5{,}0\ \mathrm{mN\,m}}
$$

### Q11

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

### 2.2 — Détermination des grandeurs d’entraînement du moteur à partir de la transmission de puissance par poulies-courroie

### Q12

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

### Q13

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

### 2.3 — Choix de la motorisation et de sa commande

### Q15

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

### Q16

#### Solution

Sur le DR2/5, tracer la verticale passant par $C_m=3\ \mathrm{mN\,m}$ et marquer son intersection avec **la droite noire de vitesse $N$**. C’est le point de fonctionnement couple-vitesse.

### Q17

#### Solution

Depuis ce point, tracer l’horizontale vers l’échelle noire de vitesse, immédiatement à gauche du graphe. On lit

$$
\boxed{N \simeq 6\,800\ \mathrm{tr\,min^{-1}}}
$$

### Q18

#### Solution

La vitesse relevée dépasse le minimum de $6\,200\ \mathrm{tr\,min^{-1}}$. Elle dépasse aussi la moitié de la vitesse à vide.

$$
\frac{N_0}{2} = 3\,800\ \mathrm{tr\,min^{-1}}
$$

**Les deux conditions de fréquence de rotation sont satisfaites.**

### Q19

#### Solution

Le blocage correspond à une vitesse nulle, à l’abscisse du couple de démarrage, vers $28\ \mathrm{mN\,m}$. À cette abscisse, le pointillé rouge donne, sur l’échelle rouge du courant,

$$
\boxed{I_{\max} \simeq 2{,}0\ \mathrm{A}}
$$

### Q20

#### Solution

Le DRV8800 accepte 36 V à l’alimentation et 2,8 A en crête par moteur. La tension nominale du moteur est de 12 V et le courant de blocage est d’environ 2,0 A. **Le driver est compatible en tension et en courant de crête.**

### 2.4 — Représentation des solutions constructives d’une unité de traction

### Q21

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

## Problématique 3 — Choisir la batterie en rapport avec l’autonomie indiquée dans le cahier des charges tout en minimisant l’encombrement

### Q22

#### Solution

Sur un cycle de durée $T=18\ \mathrm{s}$, la moyenne est pondérée par les durées $\Delta t_k$ de chaque palier de courant.

$$
\langle I \rangle = \frac{\sum_k I_k\Delta t_k}{T}
$$

Le numérateur vaut $0{,}10\times 10+2{,}6\times 1+0{,}50\times 5+0{,}20\times 2$ en ampères-secondes.

$$
\boxed{\langle I \rangle \simeq 0{,}36\ \mathrm{A}}
$$

### Q23

#### Solution

L’autonomie maximale demandée par FC5 est de **8 h**. Avec le courant moyen imposé de $0{,}40\ \mathrm{A}$, la capacité nécessaire est

$$
Q = \langle I \rangle\,t
$$

$$
\boxed{Q = 3{,}2\ \mathrm{Ah}}
$$

### Q24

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

## Problématique 4 — Valider le choix des composants de la chaîne d’information pour capter la position des tendons

### 4.1 — Validation du choix du capteur de position

### Q25

#### Solution

Sur un canal, pour $n$ impulsions par tour, la résolution angulaire est

$$
\Delta\theta = \frac{360^\circ}{n}
$$

La condition $\Delta\theta\leq 1^\circ$ impose au moins 360 impulsions par tour. **Le premier modèle du DT14/16 qui convient est l’IE2-512**, avec une résolution d’environ $0{,}70^\circ$.

### Q26

#### Solution

Sur A ou sur B, le nombre d’impulsions est le produit du nombre de tours moteur par le nombre d’impulsions par tour. On emploie les **155 tours moteur imposés à cette question**.

$$
n_{\mathrm{course}} = n\,n_{\mathrm{tours,m}}
$$

$$
\boxed{n_{\mathrm{course}} = 79\,360\ \text{impulsions}}
$$

Avec les poulies de la Q12, 75 tours de vis correspondent à $75\times 40/21\simeq 142{,}86$ tours moteur, soit environ **73 143 impulsions par canal**. Les 79 360 impulsions répondent à la donnée de 155 tours de la Q26, incompatible avec ce rapport.

### 4.2 — Prise d’origine du système

### Q27

#### Solution

Selon le DT14/16, **A en avance sur B correspond au sens horaire**, et B en avance sur A au sens antihoraire. On compare les fronts homologues des chronogrammes du DR4/5.

| Cas | Tension moteur | Ordre des fronts | Sens |
| --- | --- | --- | --- |
| 1, retour à l’origine | $U_m<0$ | B avant A | **Antihoraire** |
| 3, déplacement vers le serrage | $U_m>0$ | A avant B | **Horaire** |

### Q28

#### Solution

Les trois phases demandent successivement la tension négative, le freinage lent à tension nulle et la tension positive. La table du DT16/16 donne les états suivants.

| Entrée | Cas 1, retour à l’origine | Cas 2, arrêt avec freinage lent | Cas 3, serrage |
| --- | --- | --- | --- |
| PHASE | 0 | X (choix 1) | 1 |
| ENABLE | 1 | 0 | 1 |
| MODE | X | 1 | X |
| nSLEEP | 1 | 1 | 1 |

X désigne un état indifférent selon la ligne de fonctionnement utilisée. On peut conserver MODE à 1 sur tout le cycle. Le choix PHASE à 1 à l’arrêt sélectionne le freinage lent sans ambiguïté dans la table du DT16/16.

### Q29

#### Solution

**Le blocage se traduit par la disparition des fronts sur A et B.** Pendant l’ordre de retour, le programme détecte la butée lorsque le temps écoulé depuis le dernier front dépasse une temporisation choisie. Le compteur de position peut alors être remis à zéro.

### Q30

#### Solution

Pendant le retour sous tension, le courant dans la résistance $R_{\mathrm{SENSE}}$ du pont en H circule vers la masse. Son intensité est la valeur absolue du courant moteur $I_m$ orienté de OUT+ vers OUT−.

$$
V_{\mathrm{SENSE}} = R_{\mathrm{SENSE}}\,\lvert I_m\rvert
$$

Au blocage, la force contre-électromotrice s’annule et le courant tend vers sa valeur de blocage. **Un dépassement persistant d’un seuil de courant pendant le retour signale la butée.** La temporisation évite de confondre ce cas avec la pointe de démarrage.

## Problématique 5 — Proposer une Interface Homme-Machine (I.H.M.) pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2 (DT4/16)

### 5.1 — Visualisation du niveau de batterie

### Q31

#### Solution

Sur le DR4/5, lire $N_{\mathrm{CAN}}$, puis suivre la branche « non » d’un test jusqu’au suivant. Chaque branche « oui » mène à l’écriture indiquée, puis à la fin de l’algorigramme.

| Test, dans l’ordre | Valeur à écrire dans PORTB sur « oui » |
| --- | --- |
| $N_{\mathrm{CAN}}>828$ | `$15` |
| $N_{\mathrm{CAN}}>796$ | `$7` |
| $N_{\mathrm{CAN}}>767$ | `$3` |
| $N_{\mathrm{CAN}}>736$ | `$1` |

Si le dernier test est faux, écrire **`$16`** dans PORTB. Les valeurs de PORTB sont transcrites dans la notation du sujet. Si les quatre voyants blancs sont sur PB0 à PB3 et le rouge sur PB4, les nombres 15 et 16 sont à lire en décimal. Les masques hexadécimaux correspondants sont `0x0F` et `0x10`.

### 5.2 — Acquisition de la force de serrage

### Q32

#### Solution

Sur le graphe à échelles logarithmiques du DT15/16, partir de 20 N, rejoindre la courbe et lire l’ordonnée, comprise entre 0,7 et 0,8 kΩ.

$$
\boxed{R(20\ \mathrm{N}) \simeq 0{,}75\ \mathrm{k\Omega}}
$$

### Q33

#### Solution

Le capteur $R$ est relié au $+5\ \mathrm{V}$ et $R_1$ à la masse. Comme le courant dans l’entrée non-inverseuse est négligeable, $R$ et $R_1$ sont parcourus par le même courant. Le diviseur de tension donne

$$
\boxed{V_+ = V_{\mathrm{dd}}\frac{R_1}{R+R_1}}
$$

### Q34

#### Solution

L’amplificateur est monté en suiveur, donc $V_{\mathrm{OUT}}=V_+$. On isole $R_1$ dans la relation du constructeur.

$$
R_1 = \frac{V_{\mathrm{OUT}}}{V_{\mathrm{dd}}-V_{\mathrm{OUT}}}\,R
$$

Avec une alimentation de 5 V, une sortie visée à 4 V et $R\simeq 0{,}75\ \mathrm{k\Omega}$ à 20 N, la valeur calculée de $R_1$ est **environ $3{,}0\ \mathrm{k\Omega}$**.

### Q35

#### Solution

À force donnée, $V_{\mathrm{OUT}}$ augmente avec $R_1$. On retient donc la plus grande valeur E12 inférieure ou égale à la valeur calculée.

$$
\boxed{R_1 = 2{,}7\ \mathrm{k\Omega}}
$$

Le diviseur donne environ **3,91 V à 20 N**. Avec la valeur E12 suivante, $3{,}3\ \mathrm{k\Omega}$, il donnerait environ 4,07 V. Comme la résistance du FSR croît quand la force diminue, la tension reste inférieure au plafond pour le reste de la plage étudiée.

### 5.3 — Acquisition de la force souhaitée par l’opérateur

### Q36

#### Solution

Les deux boutons sont normalement ouverts. Le nœud entre chaque bouton et sa résistance de rappel va à l’entrée correspondante.

```text
+5 V ── bouton « + » ──┬── PA0
                       └── R2, 56 kΩ ── masse

+5 V ── bouton « − » ──┬── PA1
                       └── R1, 56 kΩ ── masse
```

**Au repos**, la résistance ramène l’entrée à la masse, donc à 0. **À l’appui**, le bouton relie l’entrée au +5 V, donc à 1.

## Bilan

Une unité de traction fournit nominalement 15 N. La vis à billes de pas 2 mm et le moteur 1741U012CXR permettent le mouvement demandé pour la course de dimensionnement de 150 mm. La batterie RRC2054 couvre les huit heures visées au courant moyen retenu. Le codeur IE2-512 mesure le déplacement à partir d’une prise d’origine, tandis que le FSR fournit une tension croissante avec la force de serrage.
