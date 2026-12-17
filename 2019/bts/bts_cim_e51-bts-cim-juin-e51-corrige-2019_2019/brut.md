# BTS CIM — e51 bts cim juin — e51 corrige 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve E51 de conception détaillée et pré-industrialisation du BTS CIM dure **4 heures** et a pour coefficient **2**. Le support A du minidrone reçoit quatre plots de connexion. Pour une série de 100 000 supports, on envisage de remplacer le surmoulage unitaire des plots par l’injection simultanée de huit supports en ABS, puis de monter les plots avant soudage de la carte électronique.

Les parties 1 à 4 portent sur la grappe, le coût, la presse et le seuil d’injection. La partie 5 traite du logement des plots, de l’éjection et de l’usinage d’une broche. Les parties 6 et 7 concernent le matériau d’une lame ressort et l’angle de sa matrice de cambrage. Les repères **DT** renvoient au dossier technique et **DC** à la proposition de corrigé fournie.

## 1 — Estimer le coût de production du support

### Q1.1

#### Solution

La grappe possède **huit empreintes** autour d’une carotte centrale. Le pas angulaire est le quotient d’un tour par le nombre d’empreintes.

$$\theta=\frac{360^\circ}{8}$$

On reproduit donc une branche par rotations successives de **45°**. En vue du plan de joint, les numéros représentent les supports et le point central la carotte.

```text
                       ┌─────────┐
               ╲       │    3    │       ╱
             ╱   ╲     └────┬────┘     ╱   ╲
           ╱       ╲        │        ╱       ╲
         ╱   4   ╱          │          ╲   2   ╲
       ╱       ╱╲           │           ╱╲       ╲
         ╲   ╱    ╲         │         ╱    ╲   ╱
           ╲        ╲       │       ╱        ╱
                      ╲     │     ╱
 ┌─────┐                ╲   │   ╱                ┌─────┐
 │     │                  ╲ │ ╱                  │     │
 │  5  ├────────────────────●────────────────────┤  1  │
 │     │                  ╱ │ ╲                  │     │
 └─────┘                ╱   │   ╲                └─────┘
                      ╱     │     ╲
           ╱        ╱       │       ╲        ╲
         ╱   ╲    ╱         │         ╲    ╱   ╲
       ╲       ╲╱           │           ╲╱       ╱
         ╲   6   ╲          │          ╱   8   ╱
           ╲       ╱        │        ╲       ╱
             ╲   ╱     ┌────┴────┐     ╲   ╱
               ╱       │    7    │       ╲
                       └─────────┘
```

Chaque rectangle mesure **16 mm dans le sens radial et 24 mm dans le sens tangentiel**. Le canal arrive au milieu du grand côté intérieur. On reporte les cotes de DC1, soit 38 mm du bord de la carotte à la pièce et 1 mm au seuil. Les huit trajets d’alimentation ont la même longueur et la même géométrie.

### Q1.2

#### Solution

Les deux coins intérieurs en regard de deux empreintes voisines donnent la plus petite distance. La cote portée sur DC1 vaut 11,50 mm. Par symétrie, elle s’applique aux huit intervalles.

$$\boxed{11{,}50\ \mathrm{mm}>8\ \mathrm{mm}}$$

**La grappe est valide**, avec une marge de 3,50 mm sur l’écartement minimal.

### Q1.3

#### Solution

Pour un cycle, la carotte est commune et chaque support a son canal et son seuil. La masse volumique de l’ABS vaut 1,05 g/cm³. On prend la masse de 0,8 g par support donnée dans DT4.

$$V_{\mathrm{alim}}=V_{\mathrm{carotte}}+8V_{\mathrm{canal+seuil}}$$

$$m_{\mathrm{grappe}}=\rho V_{\mathrm{alim}}+8m_{\mathrm{support}}$$

| Grandeur du DR2 | Calcul | Résultat |
|---|---|---:|
| Volume d’alimentation | $(3\,000+8\times450)/1\,000$ | 6,60 cm³ |
| Masse d’alimentation | $6{,}60\times1{,}05$ | 6,93 g |
| Masse de la grappe | $6{,}93+8\times0{,}8$ | 13,33 g |
| Masse imputée à un support | $13{,}33/8$ | 1,66625 g |
| Cycles pour 8 000 pièces | $8\,000/8$ | 1 000 |
| Injection à 12 s par cycle | $1\,000\times12/3\,600$ | 3 h 20 min |
| Machine avec montage, réglage et démontage | 3 h 20 min + 1 h | 4 h 20 min |
| Machine par lot | $60\times(1+10/3)$ | 260 € |
| Entretien à chaque démontage | $2\times40$ | 80 € |

Le coût unitaire hors achat du moule additionne la matière, la machine, la pose des quatre plots et l’entretien. Une tonne contient un million de grammes.

$$c=c_{\mathrm{ABS}}+c_{\mathrm{machine}}+c_{\mathrm{pose}}+c_{\mathrm{entretien}}$$

| Poste | Calcul par support | Coût en € |
|---|---|---:|
| ABS à 2 000 €/t | $1{,}66625\times2\,000/10^6$ | 0,0033325 |
| Machine | $260/8\,000$ | 0,0325 |
| Pose des quatre plots | $40\times10/3\,600$ | 0,111111… |
| Entretien | $80/8\,000$ | 0,0100 |

$$\boxed{c\simeq0{,}15694\ \text{euro par support}}$$

Le tableau DC2 retient 0,00332 € de matière et 0,11 € de pose. La somme de ses quatre postes donne **0,15582 € par support**. On distingue cette valeur de référence du calcul sans arrondi intermédiaire.

## 2 — Comparer économiquement une modification

### Q2.1

#### Solution

Soit $N$ le nombre de supports, identique pour les deux procédés. Le moule actuel est amorti. Le nouveau coûte 5 000 €. En répartissant les frais de lot sur 8 000 pièces, les coûts totaux en euros sont de la forme $C(N)=F+c_uN$. Avec le coût de DC2, on obtient les droites de DC3.

$$\boxed{C_1(N)=0{,}50N}$$

$$\boxed{C_2(N)=5\,000+0{,}15582N}$$

Pour le calcul sans arrondi intermédiaire, la seconde droite devient $C_2^*(N)=5\,000+cN$, avec $c$ calculé en Q1.3.

### Q2.2

#### Solution

On trace chaque droite à l’échelle de **1 cm pour 1 000 supports** en abscisse et **1 cm pour 1 000 €** en ordonnée. Les coordonnées suivantes permettent de reproduire le tracé.

| Supports | $C_1$ en € | $C_2$ en € | $C_2^*$ en € |
|---:|---:|---:|---:|
| 0 | 0 | 5 000,00 | 5 000,00 |
| 10 000 | 5 000 | 6 558,20 | 6 569,44 |
| 16 000 | 8 000 | 7 493,12 | 7 511,10 |
| 20 000 | 10 000 | 8 116,40 | 8 138,87 |

```text
Coût (k€)
10 │                                                      C1   ·╱
   │                                                        ·╱·
 9 │                                                     ·╱·
   │                                                  ·╱·    C2
 8 │                                               ·╱·   ──•────•
   │                                           ─×╱────•──
 7 │                                  ─•────•─╱─
   │                         •────•───    ·╱·
 6 │               •────•────          ·╱·
   │     •────•────                 ·╱·
 5 │•────                        ·╱·
   │                          ·╱·
 4 │                       ·╱·
   │                    ·╱·
 3 │                 ·╱·
   │              ·╱·
 2 │           ·╱·
   │        ·╱·
 1 │     ·╱·
   │  ·╱·
 0 │●──────────────┬──────────────┬──────────────┬──────────────┬
    0              5             10             15             20
                                          Milliers de supports
```

La croix repère l’intersection de $C_1$ et $C_2$ vers **14,5 milliers de supports et 7,26 k€**. Les deux variantes du nouveau coût sont pratiquement confondues à cette échelle.

### Q2.3

#### Solution

À l’intersection, l’économie cumulée sur les pièces couvre les 5 000 € du moule. Avec $c_2$ pour coût unitaire du procédé modifié et $q$ pour production mensuelle, on a

$$N_0=\frac{5\,000}{0{,}50-c_2}$$

$$t_0=\frac{N_0}{q}$$

| Base de calcul | Intersection en pièces | Premier entier rentable | Délai à 8 000 pièces/mois |
|---|---:|---:|---:|
| DC3, 0,15582 €/pièce | 14 527,28 | **14 528** | 1,816 mois |
| DT4, calcul non arrondi | 14 574,86 | **14 575** | 1,822 mois |

Le seuil annoncé sur DC3 est donc d’environ **14 527 pièces**, soit **1,8 mois**. Par grappes complètes, les premiers volumes rentables sont respectivement 14 528 et 14 576 supports.

### Q2.4

#### Solution

Au terme du deuxième lot, le gain sur 16 000 supports vaut $C_1(16\,000)-C_2(16\,000)$, soit **506,88 €** avec DC3 et **488,90 €** avec les coûts non arrondis. Le retour intervient **au cours du deuxième mois**, dans la limite des six mois imposés. **La modification est économiquement justifiée.**

## 3 — Choisir le moyen de production

### Q3.1

#### Solution

La surface projetée sur le plan de joint comprend la carotte et les huit ensembles canal, seuil et support.

$$S=S_{\mathrm{carotte}}+8(S_{\mathrm{canal+seuil}}+S_{\mathrm{support}})$$

$$S=\bigl[450+8(150+358)\bigr]\,\mathrm{mm^2}$$

On trouve **4 514 mm²**, soit **45,14 cm²**. La pression de l’ABS vaut 1 000 bar. Un bar agissant sur un centimètre carré produit un décanewton.

$$F_{\mathrm{ouv}}=pS$$

$$F_{\mathrm{ouv}}=1\,000\times45{,}14\ \mathrm{daN}$$

$$\boxed{F_{\mathrm{verrouillage}}>45\,140\ \mathrm{daN}}$$

Il faut donc dépasser 451,4 kN. Avec une surface arrondie à 45 cm², DC4 donne 45 000 daN.

### Q3.2

#### Solution

Le support modifié occupe 773 mm³. Le volume à injecter en une fois vaut

$$V_g=V_{\mathrm{carotte}}+8(V_{\mathrm{canal+seuil}}+V_{\mathrm{support}})$$

$$V_g=\bigl[3\,000+8(450+773)\bigr]\,\mathrm{mm^3}$$

On obtient 12 784 mm³, soit **12,784 cm³**.

| Grandeur | DEMAG 500 | ARBURG 170S | BABYPLAST 6/12 |
|---|---:|---:|---:|
| Verrouillage disponible (daN) | 150 000 | 15 000 | 6 200 |
| Effort d’ouverture (daN) | 45 140 | 45 140 | 45 140 |
| Volume maximal selon DT4 (cm³) | 231 | 15 | 15 |
| Volume de la grappe (cm³) | 12,8 | 12,8 | 12,8 |
| Pression maximale (bar) | 1 855 | 2 000 | 1 100 |
| Pression demandée (bar) | 1 000 | 1 000 | 1 000 |

La capacité de l’ARBURG est donnée pour 34 cm³ sur DC4 et 15 cm³ sur DT4. Même la plus petite valeur couvre le volume demandé.

### Q3.3

#### Solution

Les trois presses satisfont aux conditions de volume et de pression. Les forces de 150 kN et 62 kN des deux petites presses restent inférieures aux 451,4 kN nécessaires. **Seule la DEMAG 500 convient**, avec 1 500 kN de verrouillage.

## 4 — Exploiter et comparer les données rhéologiques du support

### Q4.1

#### Solution

En passant de la position 1 à la position 2, la perte de charge maximale baisse de 316,4 à 261,1 bar (DT5) et le temps maximal avant éjection de 9,342 à 5,358 s (DT7). DC5 attribue le point de gaine libre à la position 1, dont le maximum atteint 1,917 mm contre 1,405 mm en position 2 (DT6).

| Position du seuil | Pertes de charge | Temps avant éjection | Gaine libre | Total |
|---|---:|---:|---:|---:|
| 1, en bout de pièce | 0 | 0 | 1 | **1** |
| 2, au milieu du grand côté | 1 | 1 | 0 | **2** |

### Q4.2

#### Solution

**On retient la position 2**. À poids égaux, elle gagne deux critères sur trois. Elle réduit la perte de charge maximale de 55,3 bar et le temps maximal avant éjection d’environ 4,0 s.

## 5 — Définir une solution microtechnique

### Q5.1

#### Solution

Aux quatre emplacements, on remplace le surmoulage par un **trou étagé débouchant**. La collerette s’appuie sur l’épaulement et la queue de Ø 0,60 mm traverse la carte. En coupe de principe, les plages pleines représentent le support en ABS.

```text
             Côté contact
            │ │     │ │          partie fendue
███████ A┌──┘ └─────┘ └──┐A ███████  lamage Ø 3,50
███████  └──┬─────────┬──┘  ███████  collerette Ø 2,90
███████████j│         │j███████████  portée Ø 2,40
███████████ └───┐ ┌───┘ ███████████
███████████  J  │ │  J  ███████████  retrait axial
────────────────│ │────────────────  appui de la carte
                │ │                  queue à souder
```

Le jeu $A$ de 0,30 mm est radial. Il représente 0,60 mm sur le diamètre. Le diamètre du lamage recevant la collerette de Ø 2,90 mm vaut donc

$$D_{\mathrm{lamage}}=D_{\mathrm{collerette}}+2A$$

$$\boxed{D_{\mathrm{lamage}}=3{,}50\ \mathrm{mm}}$$

La portée de centrage du plot mesure 2,40 mm de diamètre. Sur DC6, on lit le jeu de 0,10 mm au plus comme un jeu radial $j$. Le petit diamètre $d$ du trou vérifie alors $d=2{,}40+2j$ en millimètres, soit **2,60 mm au maximum**, avec un jeu de montage positif.

L’épaisseur de la collerette est de 0,25 mm. La portée s’étend sur 0,75 mm sous celle-ci. On conserve un **retrait axial $J$ positif** entre la face arrière du plot et le plan d’appui de la carte, pour que la carte porte sur l’ABS.

### Q5.2

#### Solution

La broche et l’alésage de guidage du tube ont le même diamètre nominal de 3,50 mm. Les références Rabourdin des séries DT8 et DT9 sont les suivantes.

| Élément | Diamètre fonctionnel | Longueur catalogue | Référence |
|---|---:|---:|---|
| Éjecteur plein employé comme broche | 3,5 mm | 160 mm | **628-3.5-160** |
| Éjecteur tubulaire | 3,5 mm intérieur | 100 mm | **626-3.5-100** |

Le diamètre extérieur du tube est de 6 mm. L’ajustement entre son alésage et la broche est Ø 3,5 H5/g6.

### Q5.3

#### Solution

**Coupe B-B de principe, moule fermé.** La broche 628 reste solidaire de la semelle du demi-moule mobile. La batterie entraîne le tube 626, figuré par les hachures obliques. Les signes + indiquent la matière du support. Le dispositif est placé sur l’axe d’un des quatre logements.

```text
         Arrière du demi-moule mobile
████████████┌─────────┐████████████   semelle
████████████└──┐   ┌──┘████████████   tête 628
██████████████ │   │ ██████████████
               │   │                  tige 628
══════════════ │   │ ══════════════   contre-plaque
███████┌──────┐│   │┌──────┐███████   tête 626
███████└──┐///││   ││///┌──┘███████   porte-éjecteurs
          │///││   ││///│             ↓ course de la batterie
█████████ │///││   ││///│ █████████   plaque d’appui
█████████ │///││   ││///│ █████████   empreinte mobile
██████████│///││   ││///│██████████   portée de guidage
──────────┴───┴┤   ├┴───┴──────────   face annulaire du tube
+++++++++++++++└┐ ┌┘+++++++++++++++   ABS, logement étagé
++++++++++++++++│ │++++++++++++++++   passage débouchant
════════════════╧═╧════════════════   empreinte opposée
```

- **Détail C.** Loger la tête de la broche, Ø 7 mm et épaisseur 3 mm, dans la semelle arrière. Dégager le passage de sa tige dans la batterie. Retenir la tête du tube, Ø 12 mm et épaisseur 5 mm, entre la plaque porte-éjecteurs et sa contre-plaque.
- **Détail D.** Guider l’extérieur du tube de Ø 6 mm dans l’empreinte et son alésage de Ø 3,5 mm sur la broche, sur le même axe. Au repos, la face annulaire affleure la surface moulante. La broche dépasse de cette face pour former le lamage. Son extrémité réduite au diamètre $d$ vient au contact de l’empreinte opposée pour laisser le passage ouvert.
- **Éjection.** Après ouverture, le tube avance autour de la broche et pousse sur la couronne d’ABS entourant le trou. Le support se dégage du noyau. Le retour de la batterie rétablit l’affleurement.

### Q5.4

#### Solution

La broche de forme du DT10 présente une rainure arrêtée. Pour travailler sans électroérosion par enfonçage, on réalise **un corps cylindrique 1 ouvert au fil et un insert prismatique 2 goupillé**. La face avant de l’insert constitue le fond de la rainure. Pour un insert affleurant l’arrière du corps de 27,50 mm et en retrait de 3,50 mm par rapport à l’épaulement, la longueur utile est

$$H=L_{\mathrm{corps}}-\ell_{\mathrm{retrait}}$$

$$\boxed{H=24{,}00\ \mathrm{mm}}$$

La longueur totale de la broche, embout compris, est de 30,00 mm.

Les croquis successifs sont hors échelle. Le cercle de l’opération 6 représente le perçage transversal et le trait de l’opération 7 la goupille.

```text
Opération et machine       Avant                Après

1  Tour                  ┌─────────────┐        ┌───────────┐
   Profil                │  barre      │   →  ┌─┘     1     │
                         └─────────────┘      └─┐           │
                                                └───────────┘

2  Érosion à fil           ╭─────╮               ╭─────╮
   Bout du corps          (   1   )        →    ( ╭────╯
                           ╰─────╯              ( ╰────╮
                                                 ╰─────╯

3  Fraiseuse             ┌─────────────┐      ┌─────────┐
   Longueur              │  brut de 2  │   →  │    2    │
                         └─────────────┘      └─────────┘
                                               ← 24 mm →

4  Érosion à fil         ┌─────────┐           ╭───────╮
   Bout de l’insert      │    2    │       →  (    2    )
                         └─────────┘           ╰───────╯

5  Établi                 1 et 2 séparés        ┌───────────┐
   Mise en position                           ──┘  1        │
   Profil                                  →       ┌────────┤
                                                   │    2   │
                                              ──┐  └────────┤
                                                └───────────┘
6  Perceuse-aléseuse     [ 1 et 2 bridés ] →  [ 1 et 2  o ]
7  Presse d’assemblage   [ 1 et 2  o ]     →  [ 1 et 2  │ ]
```

1. Dresser et tourner le corps à Ø 5,21 mm sur 27,50 mm et son bout à Ø 4,25 mm sur 2,50 mm.
2. Découper l’ouverture sur toute la longueur, fil parallèle à l’axe. Le petit diamètre se trouve partagé en deux saillies.
3. Fraiser les deux faces parallèles du brut de l’insert à 24,00 mm l’une de l’autre.
4. Découper au fil le profil complémentaire, avec le rayon de 1,30 mm au détail C.
5. Ajuster les pièces et placer la face avant de l’insert à 3,50 mm en retrait de l’épaulement, soit à 6,00 mm du bout.
6. Brider les pièces en position, percer et aléser ensemble le passage de la goupille vers l’arrière.
7. Goupiller et contrôler le profil. Les raccordements repérés B et C admettent des rayons de 0,25 mm. Vérifier le reliquat dû au rayon du fil et reprendre localement l’excédent s’il dépasse le profil admissible.

## 6 — Choisir un matériau

### Q6.1

#### Solution

Sur le diagramme DT12, la verticale à 200 MPa en abscisse fixe la limite de fatigue minimale et l’horizontale à 500 MPa en ordonnée fixe la limite élastique minimale. La zone admissible est à droite de la première et au-dessus de la seconde, frontières comprises.

**On retient un acier inoxydable** dont la nuance et l’état satisfont simultanément ces deux minima. Le domaine des inoxydables recoupe largement la zone admissible.

## 7 — Concevoir un poste de cambrage

### Q7.1

#### Solution

L’épaisseur de la tôle inoxydable et le rayon intérieur valent chacun 0,20 mm. Pour une épaisseur inférieure à 0,8 mm et un rayon au plus égal à l’épaisseur, DT11 indique une correction $\beta$ de 3,5°. L’angle s’ouvre au déchargement. Pour obtenir l’angle final $\alpha$ de 97°, il faut imposer

$$\alpha_{\mathrm{outil}}=\alpha-\beta$$

$$\alpha_{\mathrm{outil}}=97^\circ-3{,}5^\circ$$

$$\boxed{\alpha_{\mathrm{outil}}=93{,}5^\circ}$$

### Q7.2

#### Solution

Sur DR8, coter **93,5°** entre le plat supérieur de la matrice, vers la droite, et le flanc qui descend vers la gauche. Centrer l’arc de cote à l’intersection théorique de ces faces.

```text
                sommet théorique
                        ●──────────┬──────── plat supérieur
                        │          ↑
                        │  93,5°   │
                        │         ╱
                       ╱        ╱
                       │←──────╯
                       │
                 flanc de la matrice
```

## Bilan

L’injection de **huit supports par cycle**, avec 11,50 mm entre voisins, est rentable dès le deuxième mois. La **DEMAG 500** satisfait aux besoins de verrouillage et de volume. Le **seuil 2** gagne deux critères sur trois. Le lamage de Ø 3,50 mm permet une éjection tubulaire autour de la broche. La broche de forme se réalise en deux pièces. Pour la tôle inoxydable, **93,5° sur la matrice** donnent les 97° recherchés après retour élastique.
