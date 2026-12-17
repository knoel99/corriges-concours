# BTS CIM — Épreuve E4 — Gant bionique (2025) · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/df7a3fd0cd020b26a5e1cc3fa22cec521a305591#diff-b5eb217c5334637972d4821fb0a0c050d0cafb2f1b5a2945a00f08f1e92c8dcd) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique (4 h, coefficient 2) porte sur un gant autonome qui assiste la préhension. Chacun des cinq doigts possède un tendon, une unité de traction et un capteur de force. Les 36 questions portent successivement sur les tendons, la motorisation, l’autonomie, la mesure de position et l’interface de commande.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d’actionnement (force et course) des tendons au niveau des unités de traction

### Q1
#### Solution

La fonction FP1 du DT4 fixe l’effort nominal de la main à 75 N. À répartition uniforme sur les cinq doigts,

$$
F_{\mathrm{doigt}}=\frac{F_{\mathrm{main}}}{5}
$$

$$
\boxed{F_{\mathrm{doigt}}=15\,\mathrm{N}}
$$

### Q2
#### Solution

À effort, longueur et section fixés, l’allongement élastique est inversement proportionnel au module de Young. Le **polyéthylène haut module (HMPE)** possède le module le plus élevé du DT8, soit **116 GPa**.

### Q3
#### Solution

Pour un tendon circulaire de diamètre 0,5 mm, la section vaut

$$
S=\frac{\pi d^2}{4}
$$

$$
S\simeq 0{,}19635\,\mathrm{mm^2}
$$

Sans frottement, la traction vaut 15 N. La loi de Hooke s’applique sur 1 400 mm de tendon, avec un module de $116\,000\,\mathrm{N/mm^2}$.

$$
\Delta L=\frac{F_{\mathrm{doigt}}L}{ES}
$$

$$
\Delta L\simeq\frac{15\times1\,400}{116\,000\times0{,}19635}\,\mathrm{mm}
$$

$$
\boxed{\Delta L\simeq0{,}92\,\mathrm{mm}}
$$

### Q4
#### Solution

Pour le majeur XL, en suivant le tracé vert du tendon artificiel sur le DR1 à l’échelle 1/1, on mesure environ **140 mm doigt déplié et 55 mm doigt plié**. Il faut reprendre la différence de longueur.

$$
c_{\mathrm{gant}}=L_{\text{déplié}}-L_{\text{plié}}
$$

$$
\boxed{c_{\mathrm{gant}}\simeq85\,\mathrm{mm}}
$$

Les éléments de correction retiennent les estimations de 135 et 45 mm, soit une course de 90 mm. On reprend cette valeur en Q5 pour retrouver leur dimensionnement.

### Q5
#### Solution

Le crochet doit également compenser l’allongement sous charge. Le coefficient de majoration porte sur la somme des deux déplacements.

$$
c_{\min}=1{,}5\,(c_{\mathrm{gant}}+\Delta L)
$$

Avec les 85 mm mesurés en Q4, on trouve environ 129 mm. Avec les 90 mm retenus dans les éléments de correction, le calcul donne environ 136,4 mm. Pour ce second calcul, en réservant 1 mm à l’allongement, on retient

$$
c_{\min,\mathrm{retenue}}=1{,}5\,(90+1)\,\mathrm{mm}
$$

$$
\boxed{c_{\min,\mathrm{retenue}}=136{,}5\,\mathrm{mm}}
$$

### Q6
#### Solution

Sans frottement dans la gaine, l’unité doit exercer **15 N**. La contrainte normale de traction vaut

$$
\sigma=\frac{F_{\mathrm{doigt}}}{S}
$$

$$
\boxed{\sigma\simeq76{,}4\,\mathrm{MPa}}
$$

Avec la section arrondie à 0,196 mm², on trouve 76,5 MPa. La contrainte est très inférieure aux **3 600 MPa** indiqués pour le HMPE. **La vérification est satisfaite si l’on prend cette valeur pour limite élastique**, comme dans les éléments de correction. Le DT8 la désigne comme résistance à la traction et ne donne pas séparément la limite élastique.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d’actionnement (force et course) des tendons

La suite impose une force de 15 N et une course de 150 mm par unité.

## 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

### Q7
#### Solution

La grille du DR1 se complète à partir des avantages du DT8.

| Solution | Simplicité | Rendement | Fiabilité | Rigidité (réactivité) | Faible encombrement |
|---|:---:|:---:|:---:|:---:|:---:|
| Tambour d’enroulement | X | — | — | — | — |
| Pignon-crémaillère | X | — | — | — | — |
| Levier | X | — | X | — | — |
| Vis-écrou classique | X | — | — | X | X |
| **Vis-écrou à billes** | **X** | **X** | **X** | **X** | **X** |
| Moteur linéaire | X | — | X | X | — |
| Pignon et courroie d’entraînement | — | X | — | — | — |

Le DT8 cite la rigidité de la vis classique, d’où la croix dans cette colonne laissée vide par les éléments de correction. Son mauvais rendement et son risque d’usure l’écartent. **Seule la vis à billes réunit les cinq avantages.**

### Q8
#### Solution

Pour un diamètre nominal de 5 mm, la ligne $5\times2$ du DT9 donne un **pas de 2 mm**. Le développement d’un tour d’hélice donne

$$
\tan\alpha=\frac{p}{\pi D}
$$

$$
\alpha=\arctan\left(\frac{2}{5\pi}\right)
$$

$$
\boxed{\alpha\simeq7{,}26^\circ}
$$

### Q9
#### Solution

Sur l’abaque du DT10, à l’abscisse $7{,}26^\circ$, on lit le rendement sur la courbe des vis à billes de facteur de frottement $\mu=0{,}005$.

$$
\boxed{\eta_{\mathrm{vis}}\simeq0{,}95}
$$

### Q10
#### Solution

La vis reçoit un couple et entraîne l’écrou en translation, ce qui correspond au cas 1 du DT10. Sa formule donne le couple en N·m avec le pas exprimé en millimètres.

$$
C_{\mathrm{vis}}=\frac{F\,p_{\mathrm{mm}}}{2\,000\pi\eta_{\mathrm{vis}}}
$$

Sur un tour, le travail utile est $Fp$ et le travail fourni vaut $2\pi C_{\mathrm{vis}}$. Avec le pas en mètres, on retrouve la même relation.

$$
C_{\mathrm{vis}}=\frac{Fp}{2\pi\eta_{\mathrm{vis}}}
$$

$$
C_{\mathrm{vis}}\simeq\frac{15\times0{,}002}{2\pi\times0{,}95}\,\mathrm{N\,m}
$$

$$
\boxed{C_{\mathrm{vis}}\simeq5{,}03\,\mathrm{mN\,m}}
$$

### Q11
#### Solution

Le temps maximal de serrage est de 1,5 s (FP1). Pour parcourir les 150 mm imposés, la vitesse moyenne minimale du crochet est

$$
v_{\min}=\frac{c}{t_{\max}}
$$

$$
\boxed{v_{\min}=100\,\mathrm{mm/s}}
$$

La vis fait avancer l’écrou de 2 mm par tour. Sa fréquence vaut 50 tr/s, soit, en tr/min,

$$
N_{\mathrm{vis}}=\frac{60v_{\min}}{p}
$$

$$
\boxed{N_{\mathrm{vis}}=3\,000\,\mathrm{tr/min}}
$$

## 2.2 — Détermination des grandeurs d’entraînement du moteur à partir de la transmission de puissance par poulies-courroie

### Q12
#### Solution

La courroie crantée entraîne les deux poulies sans saut de dent. Avec la convention sortie sur entrée,

$$
i=\frac{N_{\mathrm{vis}}}{N_m}
$$

$$
i=\frac{Z_m}{Z_v}
$$

Les poulies ont respectivement 21 et 40 dents.

$$
\boxed{i=0{,}525}
$$

### Q13
#### Solution

$$
N_m=\frac{N_{\mathrm{vis}}}{i}
$$

Pour 3 000 tr/min à la vis, on obtient $3\,000/0{,}525$, soit environ 5 714,3 tr/min. On retient **5 715 tr/min au minimum** à l’entier supérieur.

### Q14
#### Solution

Le TD3 impose désormais un couple de 5 mN·m sur la vis et un rendement de courroie de 0,95. Le rapport des puissances mécaniques donne

$$
\eta_{\mathrm{courroie}}=\frac{C_{\mathrm{vis}}N_{\mathrm{vis}}}{C_m N_m}
$$

$$
C_m=\frac{i C_{\mathrm{vis}}}{\eta_{\mathrm{courroie}}}
$$

$$
C_m=\frac{0{,}525\times5}{0{,}95}\,\mathrm{mN\,m}
$$

$$
\boxed{C_m\simeq2{,}76\,\mathrm{mN\,m}}
$$

## 2.3 — Choix de la motorisation et de sa commande

### Q15
#### Solution

Le point minimal de sélection est fixé à 3 mN·m et 6 200 tr/min. Le critère $C_m<C_d/2$ impose

$$
C_d>6\,\mathrm{mN\,m}
$$

Pour garantir $N>N_0/2$ dès la vitesse minimale de 6 200 tr/min, on retient le critère de présélection

$$
N_0<12\,400\,\mathrm{tr/min}
$$

La tension nominale doit rester au plus égale à 15 V. On complète le DR2 avec les caractéristiques du DT13.

| Moteur Faulhaber | Tension | $C_d$ en mN·m | $N_0$ en tr/min |
|---|---|---|---|
| SR 1016 012 | Oui, 12 V | Non, 2,32 | Non, 14 100 |
| **CXR 1741** | Oui, 12 V | Oui, 27,9 | Oui, 7 600 |
| CR 2657 012 | Oui, 12 V | Oui, 278 | Oui, 6 300 |
| S/G 1624 012S | Oui, 12 V | Non, 4,23 | Non, 13 000 |

Les deux modèles présélectionnés sont le CXR 1741 et le CR 2657 012. En approchant la caractéristique couple-vitesse par une droite entre les points à vide et au blocage, on estime leur vitesse à 3 mN·m.

$$
N\simeq N_0\left(1-\frac{C_m}{C_d}\right)
$$

On obtient respectivement environ 6 780 et 6 230 tr/min pour un seuil de 6 200 tr/min. Le premier mesure 17 mm de diamètre sur 41 mm de long, contre 26 mm sur 57 mm pour le second. On choisit le **Faulhaber 1741U012CXR**, plus compact. Le DR2 permet de confirmer sa vitesse en charge.

### Q16
#### Solution

Sur le DR2, placer le point de fonctionnement à **l’intersection de la verticale d’abscisse 3 mN·m et de la droite noire décroissante** de vitesse. Tracer l’horizontale de ce point jusqu’à l’axe noir des fréquences de rotation.

### Q17
#### Solution

L’intersection se situe légèrement au-dessous de la graduation 7 000 tr/min. La lecture graphique donne

$$
\boxed{N\simeq6\,850\,\mathrm{tr/min}}
$$

### Q18
#### Solution

Au couple de 3 mN·m, la vitesse lue dépasse de quelque 650 tr/min le minimum de 6 200 tr/min. Elle dépasse aussi la moitié de la vitesse à vide, soit 3 800 tr/min. **Les deux conditions de vitesse sont respectées.**

### Q19
#### Solution

Au blocage, la vitesse s’annule pour un couple voisin de 28 mN·m. À cette abscisse, la droite rouge pointillée donne sur l’axe rouge un courant voisin de **2,1 A**. La force contre-électromotrice s’annule à l’arrêt. Le DT14 permet de vérifier cet ordre de grandeur.

$$
I_{\max}=\frac{U_m}{R_{\mathrm{induit}}}
$$

$$
I_{\max}\simeq\frac{12}{5{,}8}\,\mathrm{A}
$$

$$
\boxed{I_{\max}\simeq2{,}07\,\mathrm{A}}
$$

### Q20
#### Solution

À la tension nominale du moteur, 12 V restent en dessous des 36 V admis par le DRV8800. Le courant de blocage de 2,1 A reste inférieur à sa limite de 2,8 A en crête (DT16). **Le DRV8800 convient en tension et en courant de crête** pour un moteur.

## 2.4 — Représentation des solutions constructives d’une unité de traction

### Q21
#### Solution

**Proposition d’ensemble pour le DR3** à reporter à l’échelle 2/1. Les deux axes sont parallèles. Le support avant porte le moteur et le roulement situé du côté des poulies.

```text
Coupe C-C                            côté transmission à droite

             traction ←───── crochet
                                │
       ┌──────── profilé ─────┐ │ ┌────────────────────────┐
  [palier AR]════ vis 5 × 2 ═[écrou]═══════════════[palier AV]──(40)
       └───────────────────────────────────────────────────┤      ║
                                    [codeur][moteur]───────┤────(21)
                                                    support AV  courroie

Coupe I-I au droit du crochet             Vue côté courroie

                    crochet                      ╭───────╮
                       │                        ╱  40 d.  ╲
               ●─────┐ │ ┌─────●                │    ⊙    │  vis
               │  ┌────┴────┐  │  patin         ╲         ╱
               │  │   (⊙)   │  │  écrou          │       │
               │  └─────────┘  │                 │ 21 d. │
               ●───────────────●                 │   ⊙   │  moteur
                                                 ╰───────╯
          ●  canal de fixation du tube     ⊙  axe de rotation
```

- **Paliers.** Reprendre les deux roulements dessinés et les portées de vis Ø5 H7/p6 du DR3. À l’avant, retenir la bague extérieure entre épaulement et flasque. Immobiliser la bague intérieure sur la vis par le montage serré et deux arrêts, par exemple un anneau d’arrêt et une entretoise en appui sur le moyeu de la poulie. À l’arrière, laisser la bague extérieure coulisser axialement dans son logement avec une réserve de jeu. La vis reste guidée radialement aux deux extrémités.
- **Supports.** Centrer chaque support par un emboîtement court dans le profilé et l’appuyer sur la face d’extrémité. Le maintenir par quatre vis autotaraudeuses passant librement dans le support et prenant dans les quatre canaux d’angle du tube. Choisir un diamètre adapté à ces canaux et une longueur donnant une prise suffisante dans le tube. Dégager les têtes côté courroie.
- **Moteur.** Prolonger le support avant vers le bas. Centrer le nez Ø6 dans un alésage avec jeu de montage et plaquer la face du moteur par des vis M1,6 sur le cercle Ø10 du DT14. Limiter leur pénétration à la profondeur taraudée de 3,5 mm.
- **Transmission.** Aligner la poulie motrice de 21 dents, alésage Ø2 (6A18M021DF3002), et la poulie de vis de 40 dents, alésage Ø3 (6A18M040DF3003). Monter la seconde sur la vis en Ø3 H7/p6. Le croquis de correction indique Ø2 H7/p6 côté moteur. Avec l’arbre de série du DT14, de diamètre inférieur à 2 mm, on propose un collage de retenue du moyeu pour assurer sa fixation. Représenter une courroie crantée non croisée de 72 dents au pas de 1 mm et de largeur 3 mm. Laisser un jeu entre les pièces tournantes et le support.
- **Écrou et crochet.** Loger l’écrou cylindrique Ø10 g6, de longueur 14 mm, dans un patin solidaire du crochet. Le retenir entre deux joues axiales et engager un ergot dans sa rainure longitudinale de largeur 2 mm pour interdire sa rotation. Visser les deux moitiés du patin de part et d’autre du crochet. Guider le patin dans le profilé avec un jeu de glissement. Le crochet sort par la fente et suit l’écrou sur les 150 mm de course.

Les détails suivants complètent les vues de principe. BE désigne la bague extérieure, BI la bague intérieure.

```text
Arrêts axiaux des roulements                         côté poulies →
Palier arrière
   Support   │ jeu axial │  [BE]  │ jeu axial │   logement glissant
   Vis   ───────────────────[BI]────────────────   Ø5 H7/p6

Palier avant
   Support          épaulement│[BE]│flasque
   Vis   ───────────── anneau ─[BI]─ entretoise ─ poulie menée
                            Ø5 H7/p6              Ø3 H7/p6

Fixation d’un support (coupe par une vis d’angle)
   Extérieur │   support    │ profilé
      tête ■──── passage ───┼─/\/\/\/→ canal du tube
                  avec jeu  │ prise du filetage
                            ↑ faces en appui

Montage du moteur en coupe (vis de fixation ramenée dans le plan)
        moteur               support avant             transmission
   taraudage M1,6 ←────────── vis, passage libre
   face du moteur ┤├───────── face d’appui
          nez Ø6 ─┼────────── alésage de centrage
        arbre Ø2 ═╪══════════════════════════════════ poulie collée

Écrou et patin (coupe longitudinale)
                          crochet vissé au patin
                                   │
               patin ┌─────────────┴─────────────┐
           vis ──────┼── joue│[écrou Ø10]│joue ──┼──────
                     └───────────────────────────┘
                                 14 mm
```

En coupe I-I, dessiner l’ergot en prise avec la rainure de l’écrou, ainsi que le jeu de glissement entre le patin et les flancs du profilé. Le dessin complet du DR3 corrigé donne la disposition des trois vues. [Éléments de correction, page 6](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/18620/18620-elements-de-correction-e4-gant-bionique-2025.pdf#page=6)

## Problématique 3 — Choisir la batterie en rapport avec l’autonomie indiquée dans le cahier des charges tout en minimisant l’encombrement

### Q22
#### Solution

Le courant fourni par la batterie a quatre valeurs successives pendant 10 s, 1 s, 5 s et 2 s. La moyenne sur le cycle est pondérée par ces durées.

$$
\langle I\rangle=\frac{\sum_k I_k\Delta t_k}{T}
$$

$$
\langle I\rangle=\frac{0{,}10\times10+2{,}6\times1+0{,}50\times5+0{,}20\times2}{18}\,\mathrm{A}
$$

$$
\boxed{\langle I\rangle\simeq0{,}36\,\mathrm{A}}
$$

### Q23
#### Solution

La fonction FC5 du DT5 prévoit 6 à 8 h d’autonomie. Pour la durée maximale de **8 h**, le TD5 demande de retenir le courant moyen de 0,40 A issu des essais.

$$
Q=I_{\mathrm{retenu}}\,t_{\max}
$$

$$
\boxed{Q=3{,}2\,\mathrm{A\,h}}
$$

### Q24
#### Solution

Les trois batteries lithium-ion du DT13 ont une tension nominale de 14,4 V, inférieure à 15 V, et une capacité supérieure à 3,2 A·h. Pour des dimensions en millimètres, le volume d’encombrement en centimètres cubes est

$$
V=\frac{L\,l\,h}{1\,000}
$$

| Modèle | Capacité (A·h) | Dimensions (mm) | Volume (cm³) |
|---|---:|---|---:|
| RRC2024 | 6,60 | 167 × 107 × 21 | 375,25 |
| RRC2054-2 | 6,90 | 150 × 77 × 22 | 254,10 |
| **RRC2054** | **3,45** | **85 × 77 × 22** | **143,99** |

Le modèle **RRC2054** est le moins volumineux et offre une réserve nominale de 0,25 A·h.

## Problématique 4 — Valider le choix des composants de la chaîne d’information pour capter la position des tendons

La position de chaque tendon est déduite de la rotation du moteur correspondant. La prise d’origine fournit la référence de position au démarrage.

## 4.1 — Validation du choix du capteur de position

### Q25
#### Solution

Pour $k$ impulsions par tour sur une voie, l’angle entre deux impulsions successives est

$$
\Delta\theta=\frac{360^\circ}{k}
$$

Pour un pas angulaire au plus égal à 1°, il faut au moins 360 impulsions par tour. La première version adaptée du DT14 est le **codeur IE2-512**, à **512 impulsions par tour et par voie**.

$$
\boxed{\Delta\theta\simeq0{,}703^\circ}
$$

### Q26
#### Solution

Avec les 155 tours moteur imposés en Q26 pour la course complète de l’écrou, le nombre d’impulsions sur A ou sur B est

$$
n_{\mathrm{imp}}=k\,n_{\mathrm{mot}}
$$

$$
n_{\mathrm{imp}}=512\times155
$$

$$
\boxed{n_{\mathrm{imp}}=79\,360\ \text{impulsions par voie}}
$$

Cette valeur utilise le nombre de tours donné localement. Le rapport de la Q12 donnerait environ 142,86 tours moteur pour 75 tours de vis.

## 4.2 — Prise d’origine du système

### Q27
#### Solution

| Phase du DR4 | Tension | Ordre des fronts de même nature | Sens selon le DT14 |
|---|---|---|---|
| 1. Retour à l’origine | $U_m<0$ | B précède A | **Antihoraire** |
| 2. Arrêt | $U_m=0$ | A et B restent fixes | **Immobile** |
| 3. Serrage | $U_m>0$ | A précède B | **Horaire** |

### Q28
#### Solution

La table du DT16 donne les états à inscrire sous les trois phases du DR4. X désigne un niveau indifférent, 0 ou 1.

| Entrée du DRV8800 | 1. Retour | 2. Freinage lent | 3. Serrage |
|---|:---:|:---:|:---:|
| PHASE | 0 | X | 1 |
| ENABLE | 1 | 0 | 1 |
| MODE | X | 1 | X |
| nSLEEP | 1 | 1 | 1 |

**Le freinage lent maintient le pont actif et court-circuite le moteur.** La dernière ligne du DT16 comporte une coquille. Le freinage rapide demande MODE à 0 dans les deux sens. [Fiche du DRV8800, tableau 8-1](https://www.ti.com/lit/ds/symlink/drv8800.pdf#page=14)

### Q29
#### Solution

Durant le retour commandé, la butée se manifeste par **l’absence prolongée de fronts sur les deux voies**. Les signaux restent à leur dernier niveau, tous deux à 1 sur le DR4. Le microcontrôleur détecte l’expiration d’une temporisation réarmée à chaque front et passe au freinage lent.

### Q30
#### Solution

Pendant la phase alimentée, on mesure la tension aux bornes de la résistance $R_{\mathrm{SENSE}}$ du DRV8800. Le courant dans cette résistance est dirigé vers la masse pour les deux polarités de la tension moteur. Si $I_m$ désigne le courant moteur orienté,

$$
U_{\mathrm{SENSE}}=R_{\mathrm{SENSE}}\,|I_m|
$$

Quand le moteur s’immobilise sous tension, sa force contre-électromotrice s’annule et le courant augmente. **Un dépassement durable du seuil de courant**, après la pointe de démarrage, permet de détecter le blocage et de commander l’arrêt.

## Problématique 5 — Proposer une interface homme-machine (I.H.M.) pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2 (DT4/16)

La télécommande affiche la charge et reçoit la consigne. Le capteur de chaque doigt fournit la mesure de force nécessaire à l’asservissement.

## 5.1 — Visualisation du niveau de batterie

### Q31
#### Solution

On parcourt les seuils du plus élevé au plus faible. On écrit les valeurs du port en décimal. Ainsi, 15 vaut 01111 en binaire pour les quatre DEL blanches et 16 vaut 10000 pour la DEL rouge seule.

```text
Début
    Lire NCAN
    Si NCAN > 828 alors
        PORTB ← 15
    Sinon si NCAN > 796 alors
        PORTB ← 7
    Sinon si NCAN > 767 alors
        PORTB ← 3
    Sinon si NCAN > 736 alors
        PORTB ← 1
    Sinon
        PORTB ← 16
    Fin si
Fin
```

Les quatre premières branches correspondent aux limites de 80 %, 60 %, 40 % et 20 %. Elles allument respectivement **quatre, trois, deux ou une des DEL blanches**. La dernière allume **la DEL rouge seule**. Le test strict du DR4 place une valeur égale à un seuil dans le palier inférieur.

## 5.2 — Acquisition de la force de serrage

### Q32
#### Solution

Pour 20 N appliqués sur 1 cm², l’intersection de la verticale avec la courbe logarithmique du DT15 donne environ 0,75 kΩ.

$$
\boxed{R\simeq750\,\Omega}
$$

### Q33
#### Solution

L’entrée non inverseuse ne prélève aucun courant. Les résistances $R$ et $R_1$ sont donc traversées par le même courant.

$$
I=\frac{V_{\mathrm{dd}}}{R+R_1}
$$

La tension mesurée aux bornes de la résistance reliée à la masse vaut

$$
\boxed{V_+=V_{\mathrm{dd}}\frac{R_1}{R+R_1}}
$$

### Q34
#### Solution

Le montage suiveur impose $V_{\mathrm{OUT}}=V_+$. La relation du pont diviseur donne

$$
R_1=\frac{V_{\mathrm{OUT}}R}{V_{\mathrm{dd}}-V_{\mathrm{OUT}}}
$$

Pour 4 V en sortie sous 5 V, avec 750 Ω pour le capteur,

$$
R_1=\frac{4\times750}{5-4}\,\Omega
$$

$$
\boxed{R_1=3\,000\,\Omega}
$$

### Q35
#### Solution

Pour $R$ fixée, la tension croît avec $R_1$. Dans la série E12, 3 kΩ se situe entre 2,7 et 3,3 kΩ. On choisit la valeur inférieure.

$$
\boxed{R_1=2{,}7\,\mathrm{k}\Omega}
$$

À la force maximale, la tension vaut $5\times2\,700/(750+2\,700)$ volts, soit **3,91 V**, sous la limite de 4 V.

## 5.3 — Acquisition de la force souhaitée par l’opérateur

### Q36
#### Solution

Sur le DR5, chaque poussoir normalement ouvert relie son entrée au +5 V. Chaque résistance de 56 kΩ rappelle son entrée à la masse.

```text
+5 V ── poussoir « + » ──●── PA0
                         │
                     R2  56 kΩ
                         │
                        0 V

+5 V ── poussoir « − » ──●── PA1
                         │
                     R1  56 kΩ
                         │
                        0 V
```

**PA0 et PA1 sont à 0 au repos.** Un appui sur « + » porte PA0 à 1. Un appui sur « − » porte PA1 à 1. Les deux entrées sont indépendantes.

## Bilan

Chaque tendon en HMPE transmet **15 N**. La course retenue de **150 mm** couvre les 136,5 mm calculés avec les estimations des éléments de correction et la majoration. La vis à billes de pas 2 mm doit tourner à 3 000 tr/min. Le **1741U012CXR** associé au **DRV8800** satisfait les critères de vitesse, de couple, de tension et de courant de crête.

La **RRC2054** couvre les 8 h prévues avec le plus faible encombrement des trois modèles. Le codeur **IE2-512** distingue des déplacements angulaires inférieurs au degré. La mesure de force avec **2,7 kΩ** fournit environ 3,91 V à 20 N.
