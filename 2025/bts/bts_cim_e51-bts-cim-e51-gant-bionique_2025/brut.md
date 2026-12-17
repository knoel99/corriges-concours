# BTS CIM — E51 — Gant bionique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c66a58ae4ac7fc6854354293256b6bc01a73805#diff-2625f3ac8bbcf9de640a6f96e4664cce98803b65f52086ce3d915376d867f57c) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et pré-industrialisation dure quatre heures et compte pour un coefficient de 2. Le gant BIOHAND assiste la préhension. Chaque doigt est muni d’un capteur de pression et d’un câble commandé par une unité de traction. L’étude porte sur deux pièces de cette unité, le carter qui protège la transmission par poulies et courroie et le crochet qui transmet le mouvement à la tirette.

Les 26 questions se répartissent en sept activités. La première partie étudie le passage du frittage à l’injection pour le carter. La seconde prépare la production du crochet en acier par découpage sur un outil à suivre. Les croquis textuels indiquent les tracés à reporter sur les documents-réponses. Les valeurs calculées sont arrondies au millième quand l’arrondi est nécessaire.

## Partie 1 — Production du carter

### Activité 1 — Étude économique

### Q1.1

#### Solution

| Terme du coût | Fabrication additive par frittage | Injection plastique |
|---|---|---|
| Coût unitaire $A$ | $10\times 8/120$, matière comprise, soit **0,667 €/carter** | $(30/200+0{,}05)/2$, soit **0,100 €/carter** |
| Coût d’outillage $B$ | Machine existante et aucun outillage spécifique chiffré, soit **0 €** | Carcasse et deux empreintes, $1\,200+2\times 500$, soit **2 200 €** |

Une moulée fournit deux carters. Le coût de la matière et le coût de la machine par cycle sont donc tous deux ramenés à une pièce.

### Q1.2

#### Solution

Pour $n$ carters, les coûts totaux en euros sont donnés par les deux expressions affines suivantes. Le coefficient du frittage est conservé sous sa forme exacte pour la suite.

$$\boxed{C_{t,\mathrm{frittage}}(n)=\frac{2}{3}n}$$

$$\boxed{C_{t,\mathrm{injection}}(n)=\frac{1}{10}n+2\,200}$$

### Q1.3

#### Solution

L’égalité des coûts correspond à la quantité $n_*$ définie par

$$\frac{2}{3}n_*=\frac{1}{10}n_*+2\,200.$$

On en déduit

$$n_*=\frac{2\,200}{2/3-1/10}.$$

L’intersection se situe à **3 882,353 carters**. Comme le coût unitaire d’injection est inférieur, **l’injection devient moins chère à partir de 3 883 carters** dans le modèle demandé.

### Q1.4

#### Solution

La série de 5 000 carters dépasse le seuil. Sur la première année, outillage compris, on obtient

$$C_{t,\mathrm{frittage}}(5\,000)\simeq 3\,333{,}333\ \mathrm{EUR}.$$

$$C_{t,\mathrm{injection}}(5\,000)=2\,700{,}000\ \mathrm{EUR}.$$

L’économie atteint **633,333 € dès la première série annuelle**. La cadence passe de $120/8$, soit 15 carters/h, à $2\times200$, soit 400 carters/h. **Le changement de procédé est économiquement pertinent** pour la production demandée.

### Activité 2 — Choix d’un matériau

### Q2

#### Solution

**Proposition pour le DR1 — polypropylène (PP), dans un grade répondant aux quatre critères.**

| Graphe du DT8 | Sélection à reporter | Lecture pour le PP |
|---|---|---|
| 1, prix et module de Young | Entre 1 et 2 GPa, en dessous de 2 €/kg | Une partie du domaine PP se trouve à droite de 1 GPa et sous la limite de prix. |
| 2, dureté Vickers et ténacité | Au moins 10 HV, à droite de 2 MPa·m$^{1/2}$ | Le haut du domaine PP atteint 10 HV et au-delà, avec une ténacité supérieure à la limite. |

Le PE et le PS échouent notamment en ténacité. Le PET et le PVC du graphe ont un module supérieur à 2 GPa. Les deux graphes désignent le PP comme famille à retenir. **La conformité du grade choisi se vérifie sur ses quatre caractéristiques**, puisqu’une partie seulement du domaine PP passe le filtre de dureté.

### Activité 3 — Étude de rhéologie

### Q3.1

#### Solution

Sur le DT10, des fronts se rejoignent vers l’extrémité opposée au seuil et en aval d’obstacles comme les perçages et le bossage. Les températures du front lues sur la carte sont comprises entre **236,950 et 239,375 °C**, dans la plage de transformation de **215 à 245 °C**. Les fronts sont encore assez chauds pour se ressouder selon ce critère. **La carte thermique ne met pas en évidence de faiblesse par jonction à froid.** La tenue locale des lignes voisines des fixations se vérifie sur les premiers carters.

### Q3.2

#### Solution

- **Extrémité arrondie opposée au seuil.** Le point rouge du DT10 se situe au raccord du fond et de la paroi, à distance du plan de joint. Placer à cet endroit un insert éventé dans le noyau. Relier sa fine rainure à un dégagement débouchant à l’extérieur du moule.
- **Bossage central et extrémités de son renfort.** Éventer au voisinage des points rouges par une broche ou un éjecteur éventé, ou par un joint d’insert au droit des points d’accumulation. Un méplat ou une micro-rainure conduit l’air vers un dégagement débouchant. La portée côté empreinte retient la matière et limite la bavure.

```text
Poche d’air → entrée mince au point de piégeage → dégagement → extérieur
               joint de moule, broche ou insert selon la zone
```

### Q3.3

#### Solution

La zone rouge-orangé du DT10 coïncide avec le renfort du bossage. **Amincir ou évider ce renfort au raccord avec la paroi**, en conservant le fût autour de la fixation et une nervure de liaison. Le fond du carter garde une épaisseur aussi régulière que possible. Les raccords arrondis évitent une variation brutale d’épaisseur.

```text
Coupe de principe au raccord du renfort et du fond

    renfort massif                 nervure amincie
        █████                            ██
        █████                            ██
    ━━━━━━━━━━━ fond               ━━━━━━━━━━━ fond
```

La diminution de la masse locale réduit le retrait différentiel à l’origine de la retassure.

### Q3.4

#### Solution

Le DT9 montre un remplissage complet en environ **0,723 s**, avec une pression maximale de **23,44 MPa** en fin de remplissage. Le DT10 situe les températures du front dans la plage de transformation. **L’injection est retenue sous réserve d’éventer les deux zones de piégeage et de corriger la surépaisseur du renfort.** Une nouvelle simulation et les premiers essais devront confirmer l’évacuation de l’air, l’état des surfaces et la tenue aux fixations.

### Activité 4 — Conception du moule d’injection

### Q4.1

#### Solution

Sur les deux vues du DR2, tracer le **plan de joint dans le plan de la face ouverte de la bride**, perpendiculaire à la direction d’ouverture. Le marquer par le trait mixte à losanges du DT9. Reporter le **seuil latéral sur le petit bord de la bride, entre les deux trous Ø2**, au point indiqué par la simulation DT9. On reconnaît ce bord au petit décrochement de la bride sur la coupe A-A du DT7. Placer le point noir au joint et orienter la flèche vers la pièce **en haut de la solution 1 (↓) et en bas de la solution 2 (↑)**.

```text
       DR2, solution 1                  DR2, solution 2
            ◇                                          ◇
            ↓                                          ┆
            ●█████████████                █████████████┆
                        ██                ██
   mobile    noyau      ██ fixe    mobile ██    noyau    fixe
   (bleu)               ██ (rouge) (bleu) ██             (rouge)
            ┆█████████████                █████████████●
            ┆                                          ↑
            ◇                                          ◇
       ◇ plan de joint     ● seuil     █ carter (bossage omis)
```

| Disposition | Tracé et couleurs à reporter sur le DR2 | Avantage | Inconvénient |
|---|---|---|---|
| 1 | Joint sur le bord gauche de la section. Colorier en bleu le noyau intérieur et le côté mobile à gauche, en rouge l’empreinte extérieure et le côté fixe à droite. | Le retrait serre le carter sur le noyau mobile. L’éjection est accessible et les traces se placent sur la bride ou à l’intérieur. | L’éjection doit décoller le carter sans déformer sa paroi mince. |
| 2 | Joint sur le bord droit de la section. Colorier en bleu l’empreinte extérieure côté mobile à gauche, en rouge le noyau intérieur et le côté fixe à droite. | L’extérieur de la pièce est accessible depuis le côté mobile. Le seuil latéral reste possible. | Le retrait tend à retenir la pièce sur le noyau fixe. Cette disposition demanderait un dispositif de transfert ou d’éjection côté fixe. |

**Solution 1 retenue.** À l’ouverture, le carter accompagne le noyau mobile et se trouve du côté de la batterie d’éjection du moule à deux plaques.

### Q4.2

#### Solution

**DR3, éjecteurs cylindriques.** Une implantation possible comporte quatre éjecteurs Ø3 mm. Deux arrivent sur les coins pleins de la bride à l’extrémité opposée aux trous Ø2. Deux poussent sur le fond intérieur vers l’autre extrémité, symétriquement de part et d’autre de l’axe et en retrait des parois. La coupe C-C passe entre les éjecteurs. Les coupes locales ci-dessous passent par l’axe d’un éjecteur de chaque paire. En vue de face côté noyau, reporter les quatre zones d’appui.

```text
                   extrémité sans perçages de bride
                   ┌─────────────────────┐
                   │ ●                 ● │  appui sur la bride
                   │       bossage       │
                   │      ●       ●      │  appui dans le fond
                   │ ○                 ○ │  trous Ø2 existants
                   └─────────────────────┘
                      ● éjecteur Ø3

Coupes locales, batterie à gauche, carter en coupe (█)
                                  joint
                                    ↓
  ┃━━━━━━ éjecteur Ø3 ━━━━━━━━━━━━━→███  bride
  ┃                                 │
  ┃━━━━━━ éjecteur Ø3 ━━━━━━━━━━━━━━━━━━━━━━━━━━━→██  fond
                   guidage dans le noyau
```

**DR4, plaque dévêtisseuse.** Dessiner une plaque mobile ajourée au profil du noyau. Hachurer la face plane d’appui de la bride autour de l’ouverture, au droit de la matière et en laissant libres les passages des broches. En coupe C-C, montrer la plaque d’éjection périphérique avançant autour du noyau.

```text
Coupe C-C du DR4, bossage central omis
                                     carter (█)
                 ┌────────┐   ↓
              →  │ plaque │██████████████████
                 └────────┘                 ██
                          noyau             ██
                 ┌────────┐                 ██
              →  │ plaque │██████████████████
                 └────────┘
Les deux appuis appartiennent à la même plaque ajourée.
```

| Système | Avantages | Inconvénients |
|---|---|---|
| Cylindriques | Éléments standards simples. Points d’appui répartissables selon la géométrie. | Appuis ponctuels et marques circulaires. Risque de flexion locale du fond mince. Les broches occupent certains appuis utiles. |
| Plaque dévêtisseuse | Effort mieux réparti sur la bride. Pas de marques ponctuelles dans le fond. | Plaque profilée supplémentaire à guider et à usiner. Effort appliqué essentiellement à la périphérie du carter. |

**Entre ces deux propositions, la plaque dévêtisseuse est préférable pour la bride et la paroi mince d’environ 1,5 mm.** Le bossage central peut toutefois nécessiter son propre appui à l’éjection.

### Q4.3

#### Solution

Sur le DR5, tracer pour **une seule empreinte** le joint vertical entre les deux plaques porte-empreinte. À gauche, le noyau mobile forme l’intérieur et sa poche façonne l’extérieur du bossage central. À droite, l’empreinte fixe forme l’extérieur du carter. Prolonger la carotte existante jusqu’au joint. Au joint, tracer la branche du canal vers le petit bord de la bride puis le seuil latéral réduit de la Q4.1.

```text
 MOBILE (bleu)                       JOINT       FIXE (rouge)
                                       │
 Arrache-carotte en Z (gris) ──────→ [pied] ◀──── carotte (orange)
                                       │ canal au joint
                                       ● seuil en haut de la bride (DR5)
 Batterie → tubulaire 1 (violet) ─────→│ appui annulaire du bossage
 Semelle → broche mobile Ø2,20 (gris) ─┼─▶◀─ broche fixe Ø3,50
                                       │
                          noyau mobile │ enveloppe extérieure fixe

Détail axial du trou étagé du DT7, moule fermé (█ carter)
                             joint   contact des broches
                               ↓     ↓
           noyau mobile        ██████████████████████████████
  ┌──── tubulaire 1 ──────────┐██████┌────────────────────────
  └───────────────────────────┘██████│
  ───────────────────────────────────┤
             broche Ø2,20            │      broche Ø3,50
  ───────────────────────────────────┤
  ┌───────────────────────────┐██████│
  └──── tubulaire 1 ──────────┘██████└────────────────────────
           noyau mobile        ██████████████████████████████
                               ├─────┼───────────────────────┤
                                1 mm          7,50 mm
  Ø4 H7/g6 entre noyau et tubulaire
  Ø2,20 H5/g6 entre tubulaire et broche mobile
```

- **Noyau et broches.** Centrer le noyau dans la plaque porte-empreinte mobile et l’immobiliser axialement par son talon épaulé et la contre-plaque. La broche Ø2,20, guidée par le tubulaire, est solidaire de la semelle mobile par sa tête retenue. Elle avance de 1 mm dans la pièce à partir de la face d’appui du tubulaire. À droite, centrer et épauler la broche Ø3,50 dans le fixe, avec reprise de l’effort sur son appui arrière. Les deux broches se touchent en fermeture pour mouler le trou étagé débouchant du DT7.
- **Tubulaire 1.** Capturer sa tête entre plaque et contre-plaque d’éjection. Au repos, son nez affleure l’appui annulaire du bossage. La batterie pousse le tubulaire vers la droite après ouverture. La tige centrale reste en place par rapport au noyau mobile et le tubulaire dégage le bossage autour de cette tige.
- **Jeux à porter sur le croquis.** Les ajustements proposés assurent le coulissement du tubulaire dans le noyau et sur la broche. Le DT13 impose le diamètre extérieur $D_1$ g6 et l’alésage $D$ H5. Dégager les passages hors des portées de guidage et laisser la course de la batterie libre le long de la broche. Les 52 mm libres du DR5 permettent une course d’éjection de 10 mm, par exemple, supérieure à la profondeur totale du carter de 8,50 mm. Représenter les appuis sans interstice au joint et au contact axial des deux broches en position fermée.
- **Arrache-carotte.** En face de la carotte, ajouter un arrache-carotte en Z côté mobile, porté par la batterie. Le décrochement conserve la carotte et le canal côté mobile pendant l’ouverture. Prévoir le dégagement de la moulée hors du Z après la poussée de la batterie.

### Q4.4

#### Solution

Selon le DT11, une empreinte reçoit **deux éjecteurs Ø3, un tubulaire central et deux tubulaires aux trous de bride**. Le diamètre $D$ du DT13 est l’alésage de la douille. Les diamètres de broche sont donc 2,20 mm au centre et 2 mm aux deux autres trous. Pour ces alésages, le catalogue donne un diamètre extérieur $D_1$ de 4 mm.

La tête d’un éjecteur est logée du côté arrière de la plaque d’éjection, contre la contre-plaque d’éjection. Pour une face d’appui au joint, la longueur totale minimale se calcule ainsi à partir du DR5.

$$L_{\text{éjecteur}}=(20+52+50+40)\ \mathrm{mm}.$$

La longueur minimale des cylindriques Ø3 et des tubulaires est de **162 mm**. Les longueurs des broches sont calculées avec un dos de tête en appui sur la face intérieure de la semelle mobile, côté tasseaux. La longueur de base jusqu’au joint vaut

$$L_0=(105+50+40)\ \mathrm{mm}.$$

Ajouter 1 mm pour la partie Ø2,20 du trou étagé central et 1,50 mm d’épaisseur de bride pour les broches Ø2. Les pointes arrivent ainsi à l’obturation côté fixe.

| Nom | Diamètre nominal | Quantité pour le moule à deux empreintes | Longueur minimale | Référence DT12 ou DT13 proposée |
|---|---|---:|---:|---|
| Éjecteur cylindrique | Ø3 mm | 4 | 162 mm | `644-3-200` |
| Tubulaire 1 | Ø2,20 intérieur, Ø4 extérieur | 2 | 162 mm | `626-2,2-175` |
| Broche du tubulaire 1 | Ø2,20 mm | 2 | 196 mm | `641-2,2-250` |
| Tubulaire 2 | Ø2 intérieur, Ø4 extérieur | 4 | 162 mm | `626-2-175` |
| Broche du tubulaire 2 | Ø2 mm | 4 | 196,50 mm | `641-2-200` |

**Choisir une longueur disponible au moins égale à la longueur minimale, puis ajuster les nez à l’empreinte et les pointes aux appuis.** À Ø2,20, la longueur de 200 mm est absente de la gamme 641 du DT12. Sur le DT7, l’axe de chaque trou de bride se trouve à $(19-15)/2=2$ mm du bord latéral. Le rayon extérieur du tubulaire 2 vaut aussi 2 mm. Son appui est donc tangent au bord aux cotes nominales, sans marge pour un décentrage.

## Partie 2 — Production du crochet d’entraînement

### Activité 5 — Détermination des jeux

### Q5.1

#### Solution

Le crochet est en **S235, acier doux, d’épaisseur 1 mm** d’après le DT16. Le **cas 3** du DT14 minimise la hauteur de bavure, comprise entre 3 et 6 % de l’épaisseur. Dans la ligne « acier doux » du DT15, ce cas donne un jeu **diamétral** compris entre 8 et 10 % de l’épaisseur.

$$J_{d,\min}=0{,}080\ \mathrm{mm}.$$

$$J_{d,\max}=0{,}100\ \mathrm{mm}.$$

$$\boxed{IT_J=0{,}020\ \mathrm{mm}}$$

Le jeu radial correspondant, à tracer sur un seul côté, est compris entre **0,040 et 0,050 mm**.

### Q5.2

#### Solution

Pour obtenir le trou du poste 2, le **poinçon est de diamètre nominal 2,200 mm**. La matrice est plus grande du jeu diamétral.

$$D_{\mathrm{matrice}}=D_{\text{poinçon}}+J_d.$$

Pour un poinçon au diamètre nominal, l’ouverture de matrice est comprise entre **2,280 et 2,300 mm**, soit **Ø2,290 ± 0,010 mm**. En fabrication, vérifier les deux diamètres conjoints pour tenir le jeu. Par exemple, si l’on alloue ±0,005 mm au poinçon et ±0,005 mm à la matrice autour de leurs valeurs nominales, le jeu reste dans l’intervalle demandé.

### Q5.3

#### Solution

Outil fermé, la tôle est serrée contre la face de matrice. Placer l’extrémité du poinçon à **1 mm sous cette face**, c’est-à-dire après traversée du millimètre de tôle. Coter le jeu radial entre le poinçon et la portée droite de matrice.

```text
                         poinçon Ø2,200
                      │                │
                ┬ ┌───┤                ├───┐
Bande           │ │///│                │///│
1 mm            │ │///│                │///│
                │ │///│                │///│
Face matrice    ┼ ━━━┓│                │┏━━━
                │    ┃│                │┃
Pénétration     │    ┃│                │┃  ← jeu radial 0,045
1 mm            │    ┃│                │┃
                ┴    ┃└────────────────┘┃
                     ┃                  ┃
                    ╱                    ╲  dégagement
                     ←─ Ø2,290 nominal ─→
              Jeux latéraux grossis pour la lecture.
```

Les deux espaces latéraux en partie droite de matrice représentent chacun **0,045 mm au nominal**, dans la plage 0,040 à 0,050 mm.

### Activité 6 — Choix de la presse de découpe

### Q6.1

#### Solution

Dans chaque disposition du DT17, un crochet correspond à un pas $p$ d’une bande de largeur $b$.

$$S_{\mathrm{bande}}=b\,p.$$

| Disposition | Largeur $b$ (mm) | Pas $p$ (mm) | Surface consommée par crochet (mm²) |
|---|---:|---:|---:|
| Horizontale | 16,37 | 31,50 | 515,655 |
| Verticale | 32,96 | 12,14 | **400,134** |
| De biais | 18,22 | 26,57 | 484,105 |

**Retenir la disposition verticale**, qui consomme le moins de matière par pièce.

### Q6.2

#### Solution

Avec la surface utile arrondie imposée de 228,5 mm² par crochet, le taux de perte est

$$P=100\frac{S_{\mathrm{bande}}-S_{\mathrm{utile}}}{S_{\mathrm{bande}}}.$$

L’application aux grandeurs du DT17 donne

$$P=100\frac{32{,}96\times12{,}14-228{,}5}{32{,}96\times12{,}14}.$$

**La perte est de 42,894 %, inférieure à la limite de 50 %.**

### Q6.3

#### Solution

L’effort de découpage est le produit de la section cisaillée par la résistance au cisaillement.

$$F_d=P_c\,e\,R_c.$$

Le périmètre $P_c$ est en mm et l’épaisseur $e$ en mm. Pour le S235, le tableau DT15 indique $R_c=400\ \mathrm{MPa}$, soit 400 N/mm². Avec 102,80 mm de périmètre et 1 mm d’épaisseur, on trouve **41 120 N** pour $F_d$.

$$F_{\text{éj}}=0{,}0130F_d.$$

$$F_{\text{dév}}=0{,}07F_d.$$

Les efforts d’éjection et de dévêtissage valent respectivement **534,560 N** et **2 878,400 N**.

### Q6.4

#### Solution

Le dimensionnement demandé additionne les trois efforts.

$$F_{\mathrm{total}}=F_d+F_{\text{éj}}+F_{\text{dév}}.$$

On obtient **44 532,960 N**, soit **44,533 kN** au millième.

### Q6.5

#### Solution

**Choisir la presse 2 de 60 kN.** La presse 1 est limitée à 30 kN, ce qui est inférieur au besoin de 44,533 kN. La presse 2 est la première capacité suffisante et laisse une marge de **15,467 kN** sur l’effort calculé.

### Activité 7 — Définition de l’outil de découpe

### Q7.1

#### Solution

**Former les deux Ø1 H8 en deux opérations**, par prépoinçonnage sous-coté puis rasage des trous avec des poinçons de finition. Placer la finition avant le détourage pour que la tôle reste bien tenue. La surépaisseur de reprise est à régler avec le procédé retenu. Vérifier le résultat sur les trous finis avec un calibre adapté à l’intervalle de 1,000 à 1,014 mm.

| Poste sur le DR6 | Poinçons à noircir sur la silhouette | Pilotes et squelette |
|---|---|---|
| 1 | Deux Ø3 sur les rives, hors de la pièce. | Les deux trous reçoivent les pilotes aux postes suivants. |
| 2 | Un Ø2,20, deux Ø1,50 et les deux avant-trous sous-cotés, centrés sur les Ø1 H8. | Deux pilotes Ø3 en vert. Bande encore pleine autour du profil. |
| 3 | Deux poinçons de rasage des avant-trous. | Deux pilotes Ø3 en vert. Les autres trous déjà ouverts restent blancs. |
| 4 | Découpe du contour gauche selon le DT18. | Conserver les rives et les attaches de la pièce. |
| 5 | Découpe du contour droit selon le DT18. | Les deux contours sont dégagés. Le crochet reste relié aux rives par ses attaches d’extrémité. |
| 6 | Aucun poinçon. | Reporter les deux pilotes Ø3 en vert et conserver le squelette. |
| 7 | Coupure des attaches supérieure et inférieure. | Séparation du crochet dans la disposition verticale. |
| 8 à 10 | Postes libres. | Laisser les silhouettes correspondantes sans outil. |

Sur le DR6, prolonger les deux rives dans le sens d’avance. Dessiner les évidements successifs jusqu’aux attaches, les deux bandes de matière qui joignent les extrémités du crochet à ces rives. Les évidements déjà réalisés suivent la bande au poste suivant.

```text
Avance →   Pas de 12 mm (DT18)
   1        2        3        4        5        6        7
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━█━━━━━━
      ●        P        P        ○        ○        P    █   ○
                           ██       ┌─ ██    ┌─ ─┐    ┌─ ─┐
           ●        ◎      █ ○      │ ○ ███  │ ○ └─┐  │ ○ └─┐
           ●        ○      █ ○      │ ○  ██  │ ○   │  │ ○   │
                           ██       └┐   ██  └┐    ╲  └┐    ╲
                           ██        │    █   │     │  │     │
           ●        ○      █ ○      ┌┘○   █  ┌┘○    │ ┌┘○    │
                           ██       └┐    █  └┐     ╲ └┐     ╲
                           ██        │    █   │     │  │     │
           ●        ○      █ ○      ┌┘○ ███  ┌┘○ ┌──┘ ┌┘○ ┌──┘
           ●        ◎      █ ○      │ ○ ██   │ ○ ┌┘   │ ○ ┌┘
                           ██       └─ ██    └─ ─┘    └─ ─┘
      ●        P        P        ○        ○        P    █   ○
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━█━━━━━━
À noircir    ● poinçonnage, ◎ rasage, █ détourage ou séparation
En vert      P pilote Ø3       En blanc   ○ trou déjà percé
```

### Q7.2

#### Solution

**Montage par talon épaulé captif.** Le logement profilé du porte-poinçons ajuste la position et l’orientation du corps. En partie haute, un logement épaulé débouchant côté plaque de choc reçoit le talon élargi. Le talon peut être rapporté et goupillé sur la tête du corps. L’épaulement du porte-poinçons le retient lors de la remontée de l’outil. La plaque de choc ferme le logement et reprend l’effort de découpe sur la face arrière du poinçon.

```text
                 plaque de choc
           ━━━━━━━━━━━━━━━━━━━━━━━━━
 Porte-    █████┌───────────┐███████   talon captif
 poinçons  █████└───┐   ┌───┘███████   appuis de retenue
           █████████│   │███████████   logement profilé
                    │   │              corps du poinçon
```

Sur le DR7, représenter l’épaulement et l’appui arrière dans les coupes. En vue suivant l’axe du poinçon, reporter le contour du logement et, en traits cachés quand elle est masquée, la projection du talon. Le libellé indique « côté gauche ». Le croquis suit le **contour droit** représenté sur le DT18 et la perspective du DR7. Sur ce profil, le talon déborde du corps à gauche et à droite en coupe A-A, en haut et en bas en coupe B-B. Le même maintien convient au poinçon gauche en adaptant le logement à son profil.

### Q7.3

#### Solution

**Découper le profil prismatique du corps par électroérosion à fil** dans un brut conducteur en acier à outils. Préparer deux faces planes et parallèles. Orienter le fil perpendiculairement aux faces et déplacer son axe dans un plan parallèle à celles-ci suivant le profil du DR8. Le fil suit le profil complexe sur la hauteur et les passes de finition permettent de régler la cote. Les portées de tête et le montage du talon relèvent d’une reprise locale.

### Q7.4

#### Solution

Placer le **départ dans la chute**, en face du grand dos rectiligne du poinçon, et amorcer le fil depuis un bord accessible du brut ou un trou d’enfilage dans la chute. Faire un raccord d’approche sur le dos, parcourir le contour fermé, puis dégager le fil vers la chute. Le centre du fil suit un tracé décalé vers la chute, de la somme du rayon du fil et du jeu d’électroérosion.

```text
                   départ ●   ↗ sortie
                           ↘ ↗
       ╭────────────────────P────────→─────────────╮
       ↑          A                                ↓
       │          │  ·  ·  ·                       │
       │          │           ·  ·  ·              │
       │   ╭──╮   │                    ·  ·  B     │
       │   │  ╰───╯                          │     │
       │ ╭─╯  creux      ← sens du fil       ╰───╮ │
       ╰─╯                                       ╰─╯
                AB est le segment incliné à 8,53°.
```

Depuis P, suivre le dos vers la droite, contourner le pied droit, remonter jusqu’en B puis suivre la pente de B vers A. Redescendre vers l’arrondi et les décrochements de gauche, contourner le pied gauche et revenir à P par le dos. **Le raccord d’entrée et de sortie se fait sur le dos, à distance des arêtes de découpe.** Maintenir le poinçon à la fin du parcours pour éviter que son déplacement coince le fil.

### Q7.5

#### Solution

Avec $e=1\ \mathrm{mm}$ et une précompression de 4,5 mm, la démarche du DR8 donne

$$C_t=2e+2\ \mathrm{mm}.$$

$$C_t=4{,}000\ \mathrm{mm}.$$

$$\Delta L=L_{pc}+C_t.$$

$$\Delta L=8{,}500\ \mathrm{mm}.$$

$$L=5\Delta L.$$

$$\boxed{L=42{,}500\ \mathrm{mm}}$$

Avec l’effort de dévêtissage de **2 050 N** imposé pour cette question, les quatre ressorts se partagent l’effort en fin de course.

$$K=\frac{F_{\text{dév}}}{4\Delta L}.$$

$$\boxed{K\simeq 60{,}294\ \mathrm{N/mm}}$$

Au DT19, retenir le **ressort jaune 358-16-44-60,9** en quatre exemplaires. Les trois séries proposées ont le même **diamètre extérieur de 16 mm**. La longueur libre du ressort jaune de 44 mm dépasse les 42,500 mm calculés et sa raideur de 60,9 N/mm dépasse la raideur requise. Avec le ressort de 44 mm, régler la longueur montée à $44-4{,}5=39{,}500$ mm pour conserver la précompression imposée. La compression de 8,500 mm reste dans la plage du catalogue pour cette référence, sous la flèche de 11 mm de la colonne B. Les quatre ressorts développent **2 070,600 N** en fin de course.

## Bilan

- Le carter devient moins coûteux à injecter à partir de **3 883 pièces**. Pour la série de 5 000 carters, l’injection avec deux empreintes est retenue. Le PP est la famille candidate. L’étude du moule retient le noyau mobile, un seuil en bord de bride, des évents aux fins d’écoulement et une éjection mixte.
- Pour le crochet d’acier S235, le jeu diamétral de découpage est de **0,080 à 0,100 mm**. La disposition verticale limite la perte à **42,894 %** et l’effort total de **44,533 kN** conduit à la presse de **60 kN**. Les deux Ø1 H8 sont obtenus par prépoinçonnage et finition avant la séparation. Le DR8 conduit à quatre ressorts **358-16-44-60,9**.
