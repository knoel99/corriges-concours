# BTS CIM — E51 · Session 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a357bdd15375d346aea8ebf197f7ed7dfd4d2aeb#diff-6a9081248f1a9345508e36083c432e0abc7524b6069f2dd126d6b26a8551900b) |

## Présentation du sujet

Le sujet de pré-industrialisation du BTS CIM (E51, 4 h, coefficient 2) porte sur un **moulin à poivre électrique**. La rupture d’axes moulés conduit à étudier un porte-satellites à axes métalliques soutenus à leurs deux extrémités. Il faut chiffrer cette évolution, adapter le pignon au surmoulage, choisir la matière du corps du réducteur, concevoir la bague de liaison et l’outillage d’injection, puis adapter la fabrication de la bride du concasseur.

Les six activités regroupent **21 questions**, pour un total de **40 points**. Les croquis sont des coupes ou des vues de principe hors échelle. Les dimensions indiquées sont celles des pièces, en millimètres.

## Activité 1 — Valider économiquement une amélioration

### Q1.1

#### Solution

Pour une production annuelle $N$, un taux de retour $t$ et un coût $p$ par retour, le coût mensuel moyen vaut

$$
C_{\mathrm{NC}}=\frac{Ntp}{12}.
$$

Les $15\,000$ moulins donnent $15\,000\times 0{,}02$ retours, soit 300 par an. À 80 € par retour, la perte annuelle est de 24 000 €.

$$
\boxed{C_{\mathrm{NC}}=2\,000\ \text{euros/mois}}
$$

### Q1.2

#### Solution

Chaque réducteur comprend quatre étages de trois satellites, soit **12 axes**. Le coût $c$ de 0,02 € par axe comprend son assemblage.

$$
C_{\mathrm{ass}}=\frac{N\,n_{\text{étages}}\,n_{\text{axes/étage}}\,c}{12}
$$

$$
C_{\mathrm{ass}}=\frac{15\,000\times 4\times 3\times 0{,}02}{12}
$$

Le coût annuel atteint 3 600 €, soit **300 € par mois**.

### Q1.3

#### Solution

Les outillages actuels sont amortis. L’investissement réunit le moule du porte-satellites, la modification du moule des satellites et le poste d’assemblage des axes.

$$
I=I_{\mathrm{moule}}+I_{\mathrm{modification}}+I_{\mathrm{poste}}
$$

$$
I=(25\,000+500+10\,000)\ \text{euros}
$$

$$
\boxed{I=35\,500\ \text{euros}}
$$

### Q1.4

#### Solution

On suppose que la modification supprime les retours chiffrés en Q1.1. Après $x$ mois, les coûts cumulés en euros sont

$$
C_{\mathrm{actuel}}(x)=2\,000x
$$

$$
C_{\text{amélioré}}(x)=35\,500+300x.
$$

L’économie mensuelle est de 1 700 €. L’égalité des coûts donne le délai de récupération.

$$
x_*=\frac{I}{C_{\mathrm{NC}}-C_{\mathrm{ass}}}
$$

$$
x_*=\frac{35\,500}{2\,000-300}
$$

$$
x_*\simeq 20{,}88\ \text{mois}
$$

L’investissement est couvert au cours du **21e mois**.

### Q1.5

#### Solution

Le délai de 21 mois respecte la limite de deux ans, soit 24 mois. À cette échéance, l’économie nette est

$$
G_{24}=24(C_{\mathrm{NC}}-C_{\mathrm{ass}})-I
$$

$$
\boxed{G_{24}=5\,300\ \text{euros}}
$$

**Le projet est acceptable** dans les hypothèses de l’étude.

## Activité 2 — Adapter une pièce à un procédé de fabrication

### Q2.1

#### Solution

**DR1, échelle 6.** Le pignon planétaire du troisième étage est en inox 304 fritté. Seul le pied cylindrique A est repris. La denture de 9 dents au module 0,6 et le trou axial borgne restent libres. On conserve la hauteur totale $5{,}7^{+0{,}2}_{0}$, la hauteur de pied $2{,}5\pm0{,}1$ et l’enveloppe de diamètre $7\pm0{,}2$.

```text
Coupe A–A du surmoulage                     Coupe A–A du pignon seul

             MMMMM    MMMMM                       MMMMM    MMMMM
             MMMMM    MMMMM                       MMMMM    MMMMM
             MMMMMMMMMMMMMM                       MMMMMMMMMMMMMM
          PPPMMMMMMMMMMMMMMPPP                    MMMMMMMMMMMMMM ← épaulement
PPPPPPPPPPPPPPPMMMMMMMMMMPPPPPPPPPPPPPPP            MMMMMMMMMM   ← gorge
PPPPPPPPPPPPPPMMMMMMMMMMMMPPPPPPPPPPPPPP           MMMMMMMMMMMM  ← talon
PPP·········PP············PP·········PPP
PPP·········PP············PP·········PPP
PPPPPPPPPPPPPP············PPPPPPPPPPPPPP

M = inox    P = plastique    · = évidement

Vue de dessous du talon

         ╭───────╮
      ╭──╯       ╰──╮
      │      +      │
      │             │
      ╰──╮       ╭──╯
         ╰───────╯
      ↑             ↑
   méplat        méplat
```

En coupe, la matière injectée du porte-satellites remplit une **gorge périphérique** entre deux épaulements du pied. Les flancs de la gorge arrêtent la translation axiale dans les deux sens. En vue de dessous, le talon inférieur présente **deux méplats parallèles opposés**. Le plastique prend appui sur ces méplats pour transmettre le couple sans rotation relative. La vue de dessous montre le contour du talon seul, sans la denture située derrière.

## Activité 3 — Choisir un matériau pour satisfaire à l’association produit-matériau-procédé

### Q3.1

#### Solution

La contrainte maximale de von Mises retenue au pied de dent du corps du réducteur est de 64 MPa. La relation $\sigma_e=s\,\sigma_{\max}$ donne, pour les deux facteurs de sécurité limites,

$$
\sigma_{e,\min}=2\times64\ \text{MPa}
$$

$$
\sigma_{e,\max}=3\times64\ \text{MPa}.
$$

**La limite élastique recherchée est comprise entre 128 et 192 MPa inclus.**

### Q3.2

#### Solution

Sur le premier diagramme du DT10, les trois familles de matières injectables qui atteignent l’intervalle retenu en abscisse sont

- le **TPU chargé de 30 % de fibres de verre longues**,
- le **PA66 chargé de 30 à 33 % de fibres de verre**,
- le **PARA chargé de 30 % de fibres de verre**.

### Q3.3

#### Solution

**Le choix est un TPU à 30 % de fibres de verre longues, dans une nuance dépassant 70 MPa en fatigue à $10^7$ cycles.** Le PA66 coûte moins cher, mais reste sous le seuil de fatigue et dépasse le plafond de 6 kg de CO₂ par kg. Le PARA atteint environ 70 MPa et coûte plus cher que le TPU. L’empreinte du TPU reste entièrement sous le plafond.

1. **Limite élastique.** L’intervalle imposé va de 128 à 192 MPa. Le domaine du TPU se lit approximativement de 128 à 140 MPa.
2. **Résistance en fatigue à $10^7$ cycles.** Elle s’étend d’environ 58 à 76 MPa.
3. **Prix.** Il varie d’environ 4,28 à 4,58 €/kg.
4. **Empreinte carbone.** Elle varie d’environ 4,3 à 4,6 kg de CO₂ par kg de matière.

La sous-zone du domaine TPU qui respecte les deux seuils mécaniques contient par exemple le point lu à environ **135 MPa en limite élastique et 74 MPa en fatigue**. Il faut vérifier ces deux propriétés sur la fiche de la nuance retenue.

## Activité 4 — Concevoir une pièce de liaison

### Q4.1

#### Solution

**DR3, détail A à l’échelle 6, sans représenter les vis.** La bague est un disque épaulé intérieurement, logé dans l’entrée du corps. Ses deux cylindres de centrage ont le même axe. Le croquis repère les passages des vis 2 et 5.

```text
                             Arbre
                               │
       MMMMMMMMMMMMMMMMMMMMMMMM│MMMMMMMMMMMMMMMMMMMMMMMM
       ───────────────────┐mmmm│mmmm┌───────────────────
     C│BBBBBBBBBBBBBBBBBBB│mmmm│mmmm│BBBBBBB   BBBBBBBB│C
2 →  ·┆·············BBBBB│mmmm│mmmm│BBBBBBB   BBBBBBBB│C
     C│BBBBBBBBBBBBBBBBB┌─┘    │    └─┐BBBBB       BBBB│C
     C│BBBBBBBBBBBBBBBBB│   ↕J │      │BBBBB       BBBB│C
     C└─────────────────┘  PPPP│PPPP  └────────────────┘C
                           PPPP│PPPP          ↑ 5
                           PPPP│PPPP

M moteur   m bossage   B bague   C corps   P pignon
```

- **Côté moteur**, la bague prend appui sur le flasque. Son alésage reçoit le bossage moteur avec l’ajustement **Ø6 H10/h8**. Deux vis axiales M2,5 × 4 se vissent dans le moteur et leurs têtes sont noyées côté réducteur.
- **Côté corps**, la face annulaire de la bague s’appuie au fond du logement. Sa portée extérieure centre le corps avec l’ajustement **Ø21 H10/h10**. Trois vis radiales autotaraudeuses Ø1,6 × 6 à 120° traversent le corps et prennent dans la bague.

Les ajustements admettent un jeu diamétral minimal nul. Côté réducteur, un dégagement coaxial entoure le pignon moteur de diamètre maximal 7,02 mm. Pour garantir un jeu radial positif, le diamètre minimal du dégagement doit dépasser 7,02 mm augmentés de deux fois le décentrage maximal.

Le jeu axial $J$ sépare l’extrémité du bossage fixe de la face du pignon qui lui fait vis-à-vis. Avec $a$ la distance du plan moteur à l’extrémité du pignon, $b$ la longueur du pignon et $h$ la saillie du bossage, on obtient

$$
J=a-b-h.
$$

$$
J_{\mathrm{nom}}=(7{,}3-5-1{,}8)\ \text{mm}
$$

$$
J_{\min}=(7{,}1-5{,}05-2{,}0)\ \text{mm}
$$

**Le jeu nominal est de 0,50 mm et le minimum de 0,05 mm.** L’élargissement de l’alésage de la bague doit commencer à moins de 2,05 mm du plan moteur. Cette cote correspond à la position extrême de la face du pignon la plus proche du moteur, donnée par $a_{\min}-b_{\max}$. On fixe la bague au moteur avant de monter le pignon sur l’arbre.

### Q4.2

#### Solution

**DR4, échelle 4, dessin non coté.** La coupe brisée B-B passe par le trou radial 2, l’axe commun et le trou axial 5. Le demi-plan passant par 5 est rabattu dans le plan du dessin.

```text
                    Face moteur                Axe 5
    ┌──────────────────┐   ┆   ┌──────────┐    ┆    ┌──────┐
    │//////////////////│   ┆   │//////////│    ┆    │//////│
    ├───────────┐//////│   ┆   │//////////│    ┆    │//////│
2 →             │////┌─┘   ┆   └─┐/////┌──┘    ┆    └──┐///│
    ├───────────┘////│     ┆     │/////│       ┆       │///│
    └────────────────┘     ┆     └─────┘       ┆       └───┘
                  Face réducteur             Lamage
```

```text
Dessous (face réducteur)
                      ───────────────
                 ╱╱────             ────╲╲ 1
              ╱╱╱╱        ·······        ╲··╲
           ╱╱╱╱     ······       ··      ·· ╲╲╲╲
         ╱╱╱    ····             ·      ··     ╲╲╲
        ╱╱       ··              ·     ·         ╲╲
      ╱╱          ··            ·    ··     ···    ╲╲
     ╱╱  ╱╱╱────╲╲ ··  ··········   ··    ··· ··    ╲╲
    ╱╱  │╱ ╱╱──╲╲╲╲  ···           ··   ···     ··   ╲╲
   ││   │  │ 4  │  │     ╱──────── ·   ··        ··   ╲│
   │    ╲  ╲╲  ╱│ ││  ╱╱╱╱╱──────╲╲╲╲   ··        ·    │
  ││    ╲╲╲ ──╱╱ ╱╱  ╱╱╱╱╱╱     ╲╲╲╲╲╲   ··       ··   ││
  │       ╲────╱╱╱  │╱╱╱           ╲╲╲╲   ··       ·    │
  │                 │ │             │ │    ·       ·    │
2 ················  ││       +       ││    ·····   ·    │
  │                 │ │             │ │         ····    │
  │           ···   ╲╲╲╲           ╱╱╱│  ╱╱╱────╲       │
  ││    ······· ··   ╲╲╲╲╲╲     ╱╱╱╱╱╱  ╱╱ ╱╱── ╲╲╲    ││
   │    ·        ··   ╲╲╲╲──────╱╱╱╱╱  ││ │╱  ╲╲  ╲    │
   │╲   ··        ···    ────────╱ ·   │  ╲  5 │  │   ││
    ╲╲   ··         ····           ··   ╲╲╲╲──╱╱ ╱│  ╱╱
     ╲╲    ··          ··········   ··   ╲╲────╱╱╱  ╱╱
      ╲╲    ···                 ·    ··            ╱╱
        ╲╲    ···               ··     ·         ╱╱
         ╲╲╲    ····             ·      ··     ╱╱╱
           ╲╲╲╲     ······       ·       ·· ╱╱╱╱
              ╲╲╲╲        ·······        ╱··╱
                 ╲╲────             ────╱╱ 3
                      ───────────────

Dessus (face moteur)
                      ───────────────
                 ╱╱────             ────╲╲ 3
              ╱╱╱╱        ───────        ╲··╲
           ╱╱╱╱     ╱─────       │       ·· ╲╲╲╲
         ╱╱╱    ╱╱╱╱             │      ··     ╲╲╲
        ╱╱    ╱╱╱               ││     ·         ╲╲
      ╱╱    ╱╱╱                 │    ··            ╲╲
     ╱╱    ╱╱          ╱╱───────│   ··              ╲╲
    ╱╱   ╱╱         ╱╱╱╱           ··     ╱╱╱──╲     ╲╲
   ││   ╱╱        ╱╱╱              ·      │  5 │      ╲│
   │    ─        ╱╱       ╱──────         ╲╲  ╱│       │
  ││    ─────── │╱     ╱╱╱╱     ╲╲╲╲       ╲──╱        ││
  │           ───     ╱╱           ╲╲                   │
  │                   │             │           ────    │
2 ················   │       +       │     ─────   │    │
  │                   │             │      │       │    │
  │                   ╲╲           ╱╱     ││       │    │
  ││        ╱──╲       ╲╲╲╲     ╱╱╱╱     ╱│       ││   ││
   │       │╱  ╲╲         ──────╱       ╱╱        │    │
   │╲      ╲ 4  │                  ·   ╲╲        ╱╱   ││
    ╲╲     ╲──╱╱╱    ╱╲╲           ··   ╲╲╲     ╱╱   ╱╱
     ╲╲            ╱╱  ╲────────│   ··    ╲╲╲ ╱╱    ╱╱
      ╲╲          ╱╱            │    ··     ╲╲╱    ╱╱
        ╲╲       ╱╱              │     ·         ╱╱
         ╲╲╲    ╱╱╲╲             │      ··     ╱╱╱
           ╲╲╲╲     ╲─────       ││      ·· ╱╱╱╱
              ╲╲╲╲        ───────        ╱··╱
                 ╲╲────             ────╱╱ 1
                      ───────────────
```

| À reporter sur le contour circulaire | Dessous, face réducteur | Dessus, face moteur |
| --- | --- | --- |
| Directions des avant-trous 1, 2 et 3 | 1 h, 9 h, 5 h | 5 h, 9 h, 1 h |
| Centres des passages 4 et 5 | 10 h et 4 h. Deux cercles par passage pour le trou et le lamage. | 8 h et 2 h. Un cercle par passage. |
| Alésage étagé | Deux cercles concentriques | Un cercle visible |
| Poches en secteurs de couronne | En haut, à droite et en bas à gauche. Contours en traits interrompus. | En haut à gauche, à droite et en bas. Contours en traits continus. |

- Les axes 1, 2 et 3 portent des avant-trous radiaux borgnes à 120°, débouchant sur la périphérie et alignés sur les trous du corps.
- Les axes 4 et 5 portent deux passages axiaux diamétralement opposés, d’entraxe nominal 14 mm. Les lamages ouverts côté réducteur reçoivent entièrement les têtes. Le trou central est étagé, petit diamètre côté moteur.
- Sur la face moteur, trois évidements en secteurs laissent une couronne périphérique, un moyeu et de la matière autour des cinq fixations. Les évidements apparaissent en traits interrompus sur l’autre face. Ces allègements assurent une **épaisseur de paroi sensiblement constante**.

## Activité 5 — Proposer une solution constructive d’un moule d’injection

### Q5.1

#### Solution

**DR5.** Entre les deux flasques du porte-satellites, chaque tiroir forme un logement de satellite et une encoche périphérique voisine. Les trois groupes se déduisent par rotations de 120°. Le tableau situe les six zones à reporter sur les vues du DR5.

```text
Tiroir   Logement de satellite en B-B   Encoche associée
Jaune    À gauche, vers 9 h             En haut à gauche, 11 h
Orange   En haut à droite, vers 1 h     À droite, 3 h
Rouge    En bas à droite, vers 5 h      En bas à gauche, 7 h
```

En vue de face, les ouvertures sont rouge, orange et orange de gauche à droite. En A-A, le logement de gauche est jaune. La petite paroi visible au milieu de la fenêtre et l’encoche de droite sont orange. La couleur couvre les faces internes opposées des flasques et les parois latérales ou de fond de chaque évidement. On conserve la même couleur sur les vues en perspective et en coupe. Les trous d’axes, la denture et les faces extérieures restent sans couleur.

### Q5.2

#### Solution

**DR6.** Le croquis superpose les contours utiles en A-A et en B-B. Le tiroir de gauche est le seul élément déplacé entre les deux positions.

```text
A–A fermé
                      PP│PP
                      PP│PP
         TTTTTTTFFFFFFFFNFFFFFFFFFFF
         TTTTTTTTTTTTTTTN
         TTTTTTTFFFFFFFFNFFFFFFFFFFF

A–A ouvert
                      PP│PP
                      PP│PP
 TTTTTTT        FFFFFFFFNFFFFFFFFFFF    ↑
 TTTTTTTTTTTTTTT        N               H
 TTTTTTT        FFFFFFFFNFFFFFFFFFFF    ↓

B–B fermé
         TTTTTTTTTTTTTTT──────╮
         TTTTTTTTTTTTTTT      ╰─╮
         TTTTTTTTTT     ╭────╮   ╲
         TTTTTTTTTTTTTT╭╯ N  ╰╮  │
         TTTTTTTTTTTTTT│  N   │  │
         TTTTTTTTTTTTTT╰╮ N  ╭╯  │
         TTTTTTTTTTTTTTT╰────╯   ╱
         TTTTTTTTTTTTT        ╭─╯
                   ╰──────────╯

B–B ouvert
 TTTTTTTTTTTTTTT   ╭──────────╮         ↑
 TTTTTTTTTTTTTTT ╭─╯          ╰─╮
 TTTTTTTTTT     ╱       ╭────╮   ╲
 TTTTTTTTTTTTTT │      ╭╯ N  ╰╮  │
 TTTTTTTTTTTTTT │      │  N   │  │      L
 TTTTTTTTTTTTTT │      ╰╮ N  ╭╯  │
 TTTTTTTTTTTTTTT╲       ╰────╯   ╱
 TTTTTTTTTTTTT   ╰─╮          ╭─╯       ↓
                   ╰──────────╯
              ╎       ╎
              ←── C ──→

T tiroir   F flasque   P pignon   N noyau
B–B montre le contour projeté des flasques.
Les pointillés repèrent les deux positions du nez.
```

Moule fermé, les deux saillies occupent les volumes repérés en jaune. Le nez concave rejoint le noyau. À l’ouverture, une translation vers la gauche libère les deux flasques.

Les cotes réelles à porter en position ouverte sont les suivantes.

- **Largeur $L$ de 12,65 mm** en B-B, sur l’ensemble des deux saillies, perpendiculairement au retrait.
- **Hauteur $H$ de 5,6 mm** en A-A, sur toute la hauteur du tiroir parallèlement à l’axe du pignon.
- **Course minimale $C_{\min}$ de 5 mm** en B-B, entre les deux positions d’un même point du nez.

### Q5.3

#### Solution

La marge imposée s’ajoute à la course géométrique.

$$
C_{\mathrm{requise}}=C_{\min}+m
$$

$$
C_{\mathrm{requise}}=(5+0{,}5)\ \text{mm}
$$

Il faut donc **au moins 5,5 mm de course**. Les deux premières unités du DT17 ne parcourent que 4,2 mm. L’unité E3310/15/15x12 parcourt 5,2 mm, soit 0,2 mm de marge. **On choisit E3310/18/18x14**, de section usinable 18 × 14 mm et de course 6,2 mm. La marge de 1,2 mm dépasse les 0,5 mm exigés.

### Q5.4

#### Solution

**DR7.** En coupe selon l’axe d’un satellite, F et M désignent les empreintes fixe et mobile, P le plastique, T le tiroir et le trait vertical une broche rapportée.

```text
        1                     2                     3
   traversante           plots usinés         broches rapportées

    FFFF│FFFF             FFFFFFFFF             FFF─┬─FFF
    PPPP│PPPP             PPPPFPPPP             PPPP│PPPP
    TTTT│TTTT             TTTTTTTTT             TTTTTTTTT  ← retrait
    PPPP│PPPP             PPPPMPPPP             PPPP│PPPP
    MMMM│MMMM             MMMMMMMMM             MMM─┴─MMM
```

La broche traversante de la solution 1 fournie immobilise le tiroir. Il faudrait d’abord dégager la broche, puis commander la translation du tiroir.

- **Solution 2, deux plots monoblocs.** Un plot usiné dans chaque empreinte vient en appui sur une face du tiroir. Le retrait est possible. L’usinage et la finition de ces petits reliefs fragiles sont difficiles et une rupture impose une reprise de l’empreinte. Solution écartée.
- **Solution 3, deux broches rapportées coaxiales.** Chacune forme le trou d’un flasque et s’arrête au contact du tiroir. Le tiroir peut coulisser et chaque broche est remplaçable. **Solution retenue**, à répéter pour les trois axes.

### Q5.5

#### Solution

**DR8, coupe C-C du moule fermé.** Le DT15 représente un porte-satellites avec pignon moulé en nylon 6/6. Le croquis montre un seul des trois tiroirs et la paire de broches qui prend appui sur lui.

```text
     Demi-moule fixe                                              Buse
     Came fixe            f           P│P                          │
             ╲            f          PP│PP                         │ carotte
Joint ─────────╲────────PPfPPPPPPPPPPPP│PPPPP      ╭───── canal ───┤
       ← retrait ╲                  NNN│NNPPP     ╱        G       A
Tiroir ━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓NNN│NNPPP   ╱          │       A
       ━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛NNN│NNPPP◄╱   seuil    │
                       PPPmPPPPPPPPPNNN│NNPPP              │
                          m         NNN│NNE                ⋮ course morte
                          m         NNN│NNE                │
     Demi-moule mobile                    E                │
     Plaque d’éjection  ══════════════════╧════════════════╧══

f et m broches coaxiales    P pièce    N noyau étagé
E éjecteur de pièce    G éjecteur de grappe    A arrache-carotte
```

- L’empreinte fixe forme la denture supérieure. Le noyau porté par la partie mobile forme le creux central et se prolonge par une broche axiale dans le pignon.
- Le nez du tiroir de gauche vient entre les flasques au contact du noyau. Les deux broches d’un même axe portent sur ses faces opposées. Les trois paires forment les portées Ø1,45 H10 réparties à 120° sur un cercle de diamètre 12,6 mm.
- La buse alimente la carotte, puis le canal au plan de joint. Une **attaque en tunnel** débouche sous ce plan sur le côté de la pièce. L’arrache-carotte retient la grappe côté mobile.
- Dès l’ouverture, les commandes inclinées font reculer les trois tiroirs radialement. Une fois les contre-dépouilles dégagées, l’éjecteur de pièce pousse sur le flasque inférieur, hors des trous. La grappe est encore retenue par l’arrache-carotte, ce qui cisaille le seuil. Un éjecteur de grappe à course retardée la libère ensuite. La pièce et la grappe sortent ainsi séparément.

## Activité 6 — Adapter une solution de découpe / emboutissage

### Q6.1

#### Solution

On néglige l’emboutissage central et l’on développe la fibre neutre à mi-épaisseur de la tôle de 0,8 mm. En haut, son rayon vaut $R_i+e/2$, soit 3,4 mm. Au pied, il vaut $R_{\mathrm{ext}}-e/2$, soit 0,9 mm. Chaque pli à 90° développe un arc de longueur $\pi R_n/2$.

Sur une demi-bride, le parcours de la fibre neutre du milieu au bord donne cinq longueurs.

1. Le **demi-plateau** mesure $(27/2-3)\ \text{mm}$ jusqu’à la première tangence, soit **10,50 mm**.
2. Le **grand pli** développe $\pi\times3{,}4/2$ mm, soit **5,34 mm**.
3. Le **montant droit** mesure $(15-3-1{,}3)\ \text{mm}$ entre les deux arrondis, soit **10,70 mm**.
4. Le **petit pli** développe $\pi\times0{,}9/2$ mm, soit **1,41 mm**.
5. La partie plane de la **patte** mesure $(41/2-27/2-1{,}3)\ \text{mm}$ jusqu’au bord, soit **5,70 mm**.

Par symétrie, la longueur développée est le double de la somme de ces cinq longueurs.

$$
L_d=2(10{,}5+5{,}34+10{,}7+1{,}41+5{,}7)\ \text{mm}
$$

$$
\boxed{L_d\simeq67{,}3\ \text{mm}}
$$

### Q6.2

#### Solution

La bande initiale de 44 mm accueille un flan de 37,5 mm. On conserve les 6,5 mm de réserve pour les deux rives réunies.

$$
B_U=L_d+(B_{\mathrm{plate}}-L_{\mathrm{plate}})
$$

$$
B_U=(67{,}3+6{,}5)\ \text{mm}
$$

Les 73,8 mm nécessaires conduisent à **une bande de 74 mm de large**, au pas inchangé de 14 mm.

### Q6.3

#### Solution

La modification des trous et les échancrures sont négligées. Pour l’inox 304L, la résistance à la rupture est $R_m=550\ \text{MPa}$. La résistance au cisaillement estimée à $0{,}8R_m$ vaut **440 N/mm²**. L’allongement affecte deux bords.

$$
\Delta P=2(L_d-L_{\mathrm{plate}})
$$

$$
\Delta P=59{,}6\ \text{mm}
$$

L’effort supplémentaire de découpe s’écrit

$$
\Delta F_d=\Delta P\,e\,R_g.
$$

$$
\Delta F_d=59{,}6\times0{,}8\times440\ \text{N}
$$

On obtient **20,98 kN supplémentaires**, soit environ 21 kN. Avec les 43 kN de la bride plate, **la découpe demande environ 64 kN**.

Quatre plis de 9,5 mm donnent une longueur cumulée $P_c$ de 38 mm. L’effort de cambrage vaut 10 % de l’effort de découpe équivalent.

$$
F_c=0{,}10\,P_c\,e\,R_g
$$

$$
F_c=0{,}10\times38\times0{,}8\times440\ \text{N}
$$

$$
\boxed{F_c\simeq1{,}34\ \text{kN}}
$$

### Q6.4

#### Solution

L’emboutissage reste à 26 kN. Avec les efforts arrondis de la Q6.3, la charge de l’outil vaut

$$
F_{\mathrm{total}}=F_d+F_{\mathrm{emb}}+F_c.
$$

$$
F_{\mathrm{total}}=(64+26+1{,}34)\ \text{kN}
$$

On obtient **91,34 kN**, soit environ 9,31 tonnes-force. La charge admissible est limitée à 80 % de la capacité nominale.

$$
F_{\mathrm{adm}}=0{,}80\,F_{\mathrm{nom}}
$$

$$
F_{\mathrm{adm}}=12\ \text{tonnes-force}
$$

**La presse de 15 tonnes convient** puisque les 91,34 kN demandés restent inférieurs aux 117,7 kN admissibles.

### Q6.5

#### Solution

**DR9.** La tôle est en trait double. La matrice d’appui, de profil mâle, reste fixe en bas. Le poinçon de cambrage, de profil femelle, descend de part et d’autre de la matrice.

```text
PMH — avant cambrage
       ┌─────────────────────────────────┐
       │                                 │
       │           ╭─────────╮           │
       │        ╭──╯         ╰──╮        │
       │       ╭╯               ╰╮       │
       │       │                 │       │
       │       │                 │       │
       │       │                 │       │
    ║  ╰───────╯    ╔═══════╗    ╰───────╯  ║
    ╚═══════════════╝       ╚═══════════════╝
                   ╭─────────╮
                 ╭─╯         ╰─╮
                 │             │
                 │             │
                 │             │
                 └─────────────┘

PMB — après cambrage
       ┌─────────────────────────────────┐
       │                                 │
       │           ╭─────────╮           │
       │        ╭──╯         ╰──╮        │
       │       ╭╯   ╔═══════╗   ╰╮       │
       │       │  ╔═╝       ╚═╗  │       │
       │       │╔═╝╭─────────╮╚═╗│       │
       │       │║╭─╯         ╰─╮║│       │
       ╰───────╯║│             │║╰───────╯
                ║│             │║
          ══════╝│             │╚══════
                 └─────────────┘
```

- **Au point mort haut (PMH)**, la zone centrale repose sur la forme inférieure. Les extrémités déjà relevées se trouvent à l’extérieur des deux joues de l’outil haut. Le dégagement central préserve l’embouti.
- **Au point mort bas (PMB)**, les joues ont rabattu les deux montants. Les rayons intérieurs de 3 mm épousent les angles de la forme inférieure de largeur 27 mm. Le profil extérieur suit un rayon de 3,8 mm. L’intervalle nominal entre profils correspond à l’épaisseur de 0,8 mm. La largeur du creux du poinçon vaut donc $27+2\times0{,}8$ mm, soit 28,6 mm. Les joues s’arrêtent au-dessus des petits plis déjà formés. Les deux pattes percées restent libres et horizontales vers l’extérieur.

## Bilan

L’amélioration des porte-satellites s’amortit en **21 mois**. Le surmoulage associe une gorge et deux méplats. Le corps du réducteur requiert une nuance de **TPU renforcé** qualifiée en fatigue. La bague démontable centre le moteur et le corps. Les **trois tiroirs de course 6,2 mm** et les broches opposées permettent l’ouverture du moule. La bride en U demande une **bande de 74 mm** et reste compatible avec la presse existante.
