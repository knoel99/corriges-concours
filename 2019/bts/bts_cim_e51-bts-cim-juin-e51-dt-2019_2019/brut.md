# BTS CIM — e51 bts cim juin — e51 dt 2019 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c3bc5f5db4da6e43676a5ab1cc558f28e8e0f2d1#diff-16bc6e606a8e808b5c57e7b6163b6cb5a4ff7bea0f0fc717d8f19ad402c95227) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et pré-industrialisation du BTS CIM (session 2019, 4 h, coefficient 2) porte sur un minidrone. Le support A du système « Smart Block » reçoit quatre plots de connexion. Pour une série de 100 000 supports, l’entreprise envisage de mouler huit supports en ABS par cycle, puis de poser les plots avant soudage de la carte.

Les questions 1.1 à 5.4 portent sur la rentabilité, la presse, le remplissage et l’outillage du support. Les questions 6.1 à 7.2 concernent le choix du matériau et le cambrage d’une lame ressort. Les 19 questions suivent le fascicule « Travail demandé » (TD). Les renvois DT et DC désignent le dossier technique et la proposition de corrigé de la session. Les croquis de principe sont accompagnés des cotes à reporter sur les documents réponses (DR).

## Partie 1 — Estimer le coût de production du support

### Q1.1
#### Solution

**La grappe comporte huit empreintes identiques autour d’une carotte centrale O.** On reproduit le motif complet du DR1, canal et seuil compris, par sept rotations successives autour du point O. Pour $n$ empreintes, le pas angulaire vaut

$$
\begin{aligned}
\theta &= \frac{360^\circ}{n} \\
\theta &= \frac{360^\circ}{8} \\
\theta &= 45^\circ.
\end{aligned}
$$

```text
                        ┌───────────┐
                        │           │
                        │     3     │
             ╱ ╲        │           │        ╱ ╲
           ╱     ╲      └─────┬─────┘      ╱     ╲
         ╱         ╲          │          ╱         ╲
       ╱     4     ╱          │          ╲     2     ╲
       ╲         ╱            │            ╲         ╱
         ╲     ╱╲             │             ╱╲     ╱
           ╲ ╱    ╲           │           ╱    ╲ ╱
                    ╲         │         ╱
                      ╲       │       ╱
┌───────┐               ╲     │     ╱               ┌───────┐
│       │                 ╲   │   ╱                 │       │
│       │                   ╲ │ ╱                   │       │
│   5   ├─────────────────────O─────────────────────┤   1   │
│       │                   ╱ │ ╲                   │       │
│       │                 ╱   │   ╲                 │       │
└───────┘               ╱     │     ╲               └───────┘
                      ╱       │       ╲
                    ╱         │         ╲
           ╱ ╲    ╱           │           ╲    ╱ ╲
         ╱     ╲╱             │             ╲╱     ╲
       ╱         ╲            │            ╱         ╲
       ╲     6     ╲          │          ╱     8     ╱
         ╲         ╱          │          ╲         ╱
           ╲     ╱      ┌─────┴─────┐      ╲     ╱
             ╲ ╱        │           │        ╲ ╱
                        │     7     │
                        │           │
                        └───────────┘
```

Chaque rectangle mesure 16 mm dans la direction radiale et 24 mm dans la direction tangentielle. La branche de 38 mm arrive au milieu du grand côté, avec un seuil de 1 mm (DC1). La rotation conserve les longueurs et les sections des huit chemins d’alimentation.

### Q1.2
#### Solution

L’écart le plus faible se mesure entre les deux sommets intérieurs en vis-à-vis de deux empreintes consécutives. Cette distance se répète huit fois par symétrie. On lit 11,50 mm sur la grappe cotée (DC1).

$$
\begin{aligned}
m &= d_{\min}-d_{\text{imposé}} \\
m &= 11{,}50-8 \\
m &= 3{,}50\ \mathrm{mm}.
\end{aligned}
$$

**La mise en grappe est validée avec 3,50 mm de marge.**

### Q1.3
#### Solution

**Matière.** Il y a une seule carotte par cycle et un canal avec seuil par support. La masse volumique de l’ABS vaut $1{,}05\ \mathrm{g/cm^3}$. On prend la masse unitaire de 0,8 g indiquée au DT4 et on impute toute l’alimentation à la grappe.

$$
\begin{aligned}
V_{\mathrm{alim}} &= V_{\mathrm{carotte}}+nV_{\mathrm{canal+seuil}} \\
V_{\mathrm{alim}} &= 3\,000+8\times450 \\
V_{\mathrm{alim}} &= 6\,600\ \mathrm{mm^3} \\
m_{\mathrm{alim}} &= \rho V_{\mathrm{alim}} \\
m_{\mathrm{alim}} &= 1{,}05\times6{,}6 \\
m_{\mathrm{alim}} &= 6{,}93\ \mathrm{g}.
\end{aligned}
$$

$$
\begin{aligned}
m_{\mathrm{grappe}} &= m_{\mathrm{alim}}+nm_{\text{pièce}} \\
m_{\mathrm{grappe}} &= 6{,}93+8\times0{,}8 \\
m_{\mathrm{grappe}} &= 13{,}33\ \mathrm{g} \\
m_{\text{imputée}} &= \frac{m_{\mathrm{grappe}}}{n} \\
m_{\text{imputée}} &= 1{,}66625\ \mathrm{g}.
\end{aligned}
$$

**Temps de presse.** Pour le lot mensuel de $N_L$ supports, on ajoute à l’injection une heure de montage, réglage et démontage. Le taux de 60 €/h est appliqué à toute l’occupation de la presse, comme au DC2. Le dossier ne donne ce taux que pour le montage du moule : son application à l’injection est une hypothèse de calcul.

$$
\begin{aligned}
n_{\mathrm{cycles}} &= \frac{N_L}{n} \\
n_{\mathrm{cycles}} &= \frac{8\,000}{8} \\
n_{\mathrm{cycles}} &= 1\,000 \\
t_{\mathrm{inj}} &= n_{\mathrm{cycles}}t_{\mathrm{cycle}} \\
t_{\mathrm{inj}} &= 1\,000\times 12\ \mathrm{s} \\
t_{\mathrm{inj}} &= 3\ \mathrm{h}\ 20\ \mathrm{min} \\
t_{\mathrm{presse}} &= t_{\mathrm{inj}}+t_{\text{préparation}} \\
t_{\mathrm{presse}} &= 4\ \mathrm{h}\ 20\ \mathrm{min}.
\end{aligned}
$$

**Coût de réalisation hors achat du moule (DR2).** Les 10 s de montage couvrent les quatre plots d’un support. L’entretien est effectué une fois par lot.

| Poste | Principe du calcul | Calcul en euros | Coût par support |
|---|---|---|---:|
| ABS à 2 000 €/t | Masse imputée en tonnes × prix à la tonne | $1{,}66625\times2\,000/10^6$ | 0,0033325 € |
| Presse, 260 € par lot | Durée d’occupation × taux horaire / effectif du lot | $60(1+12\,000/3\,600)/8\,000$ | 0,0325 € |
| Pose des plots | Durée par support × taux horaire | $40\times10/3\,600$ | 0,111111… € |
| Entretien, 80 € par lot | Durée d’entretien × taux horaire / effectif du lot | $40\times2/8\,000$ | 0,0100 € |

$$
\begin{aligned}
c &= c_{\mathrm{ABS}}+c_{\mathrm{presse}}+c_{\mathrm{pose}}+c_{\mathrm{entretien}} \\
c &= 0{,}0033325+0{,}0325+\frac{40\times10}{3\,600}+0{,}01 \\
c &\approx 0{,}156944\ \text{euro par support}.
\end{aligned}
$$

Le lot revient à **1 255,55 €**, soit environ **0,157 € par support**. Avec les montants intermédiaires du DC2, notamment 0,11 € pour la pose et 0,00332 € pour l’ABS, on retrouve **0,15582 €**. La suite conserve les valeurs non arrondies et indique les repères correspondants du DC.

## Partie 2 — Valider la solution pour la production des supports

### Q2.1
#### Solution

L’ancien moule est amorti. Le nouveau coûte 5 000 € une seule fois. Pour $g$ groupes de huit supports, les coûts cumulés, en euros, sont

$$
\begin{aligned}
C_1(8g) &= 8g\times0{,}50 \\
C_1(8g) &= 4g \\
C_2(8g) &= 5\,000+8cg \\
C_2(8g) &\approx 5\,000+1{,}25555g.
\end{aligned}
$$

Chaque groupe de huit ajoute donc **4 € en production actuelle** et **environ 1,256 € en production envisagée**. Pour le tracé du DR3, l’abscisse $N$ compte les supports. Avec $N=8g$, on obtient

$$
\boxed{C_1(N)=0{,}50N}
$$

$$
\boxed{C_2(N)=5\,000+cN}
$$

Pour huit pièces, les deux totaux sont donc de 4 € et d’environ 5 001,26 € si l’on impute tout l’achat du moule au démarrage. Le modèle répartit les frais de chaque lot mensuel sur 8 000 supports. Avec la valeur du DC2, la seconde droite s’écrit $C_2(N)=5\,000+0{,}15582N$.

### Q2.2
#### Solution

Sur le DR3, on porte **1 000 pièces par centimètre** en abscisse et **1 000 € par centimètre** en ordonnée. Les deux droites passent par les points du tableau. La dernière colonne donne les repères du tracé avec le coût unitaire du DC2.

| Nombre de supports | $C_1$ en € | $C_2$ en € | $C_2$ en € avec 0,15582 €/pièce |
|---:|---:|---:|---:|
| 0 | 0 | 5 000,00 | 5 000,00 |
| 8 000 | 4 000 | 6 255,55 | 6 246,56 |
| 10 000 | 5 000 | 6 569,44 | 6 558,20 |
| 16 000 | 8 000 | 7 511,10 | 7 493,12 |

```text
Coût cumulé en milliers d’euros
8 │                                                / C1
  │                                            ×/··· C2
7 │                                  ········/·
  │                        ··········     /
6 │               ·········            /
  │     ··········                  /
5 │·····                         /
  │                           /
4 │                        /
  │                     /
3 │                  /
  │               /
2 │            /
  │         /
1 │      /
  │   /
0 │/
  └┬───────────┬───────────┬───────────┬───────────┬──→
   0           4           8          12          16
                         Milliers de supports
```

**Les deux droites se croisent vers 14 600 pièces et 7 300 €.** À droite de ce point, le projet est le moins coûteux.

### Q2.3
#### Solution

À l’intersection des droites, l’économie cumulée sur les supports couvre le prix du moule.

$$
\begin{aligned}
C_1(N_*) &= C_2(N_*) \\
(0{,}50-c)N_* &= 5\,000 \\
N_* &= \frac{5\,000}{0{,}50-c} \\
N_* &\approx 14\,574{,}86.
\end{aligned}
$$

Le seuil théorique correspond à **14 575 supports à l’unité supérieure**, soit **14 576 supports par grappes entières**. Au rythme de 8 000 supports par mois, le délai moyen vaut

$$
\begin{aligned}
T &= \frac{N_*}{N_L}\times 1\ \text{mois} \\
T &\approx 1{,}82\ \text{mois}.
\end{aligned}
$$

Avec le coût de 0,15582 € du DC2, l’intersection est à **14 527,28 pièces** environ, soit 14 528 pièces par grappes entières. Les deux calculs donnent un **retour sur investissement au deuxième mois**.

### Q2.4
#### Solution

Au terme du deuxième lot, l’économie nette, achat du moule compris, vaut

$$
\begin{aligned}
G(2N_L) &= 2N_L(0{,}50-c)-5\,000 \\
G(16\,000) &\approx 488{,}90\ \text{euros}.
\end{aligned}
$$

**La solution à huit empreintes est validée économiquement.** Le deuxième lot suffit à couvrir l’investissement, dans la limite demandée de six mois. La série de 100 000 pièces dépasse largement le seuil.

## Partie 3 — Choisir un moyen de production

### Q3.1
#### Solution

La pression agit sur la surface projetée de la grappe dans le plan de joint. La carotte est commune aux huit empreintes.

$$
\begin{aligned}
S &= S_{\mathrm{carotte}}+n(S_{\mathrm{canal+seuil}}+S_{\text{pièce}}) \\
S &= 450+8(150+358) \\
S &= 4\,514\ \mathrm{mm^2}.
\end{aligned}
$$

La pression d’injection de 1 000 bars correspond à $100\ \mathrm{N/mm^2}$. L’effort tendant à ouvrir le moule vaut

$$
\begin{aligned}
F_{\mathrm{ouv}} &= pS \\
F_{\mathrm{ouv}} &= 100\times4\,514\ \mathrm{N} \\
F_{\mathrm{ouv}} &= 451{,}4\ \mathrm{kN}.
\end{aligned}
$$

**L’effort de verrouillage doit dépasser 451,4 kN**, soit 45 140 daN.

### Q3.2
#### Solution

Le support modifié occupe 773 mm³. On ajoute le volume de l’alimentation à celui des huit pièces.

$$
\begin{aligned}
V_{\mathrm{grappe}} &= V_{\mathrm{carotte}}+n(V_{\mathrm{canal+seuil}}+V_{\text{pièce}}) \\
V_{\mathrm{grappe}} &= 3\,000+8(450+773) \\
V_{\mathrm{grappe}} &= 12\,784\ \mathrm{mm^3}.
\end{aligned}
$$

**La presse doit injecter 12,784 cm³ par cycle.** Le tableau de choix du DR4 se complète avec les capacités du DT4.

| Critère | Besoin | DEMAG 500 | ARBURG 170S | BABYPLAST 6/12 |
|---|---:|---:|---:|---:|
| Verrouillage (daN) | plus de 45 140 | 150 000 | 15 000 | 6 200 |
| Volume (cm³) | 12,784 | 231 | 15 | 15 |
| Pression (bar) | 1 000 | 1 855 | 2 000 | 1 100 |

### Q3.3
#### Solution

Les trois presses ont un volume injectable et une pression maximale suffisants. L’ARBURG et la BABYPLAST ne développent respectivement que 150 et 62 kN au verrouillage. **Seule la DEMAG 500 convient** avec ses 1 500 kN disponibles pour un effort d’ouverture de 451,4 kN.

## Partie 4 — Exploiter les données rhéologiques du support

### Q4.1
#### Solution

Les valeurs hautes des légendes des DT5 à DT7 permettent de comparer les deux simulations. L’emplacement 1 est en bout de pièce. L’emplacement 2 est au milieu du grand côté.

| Grandeur lue | Emplacement 1 | Emplacement 2 | Critère retenu |
|---|---:|---:|---|
| Perte de charge maximale | 316,4 bar | 261,1 bar | La plus faible |
| Temps maximal avant éjection | 9,342 s | 5,358 s | Le plus court |
| Gaine libre maximale | 1,917 mm | 1,405 mm | La plus grande, selon le classement du DC5 |

On inscrit 1 pour l’emplacement préféré sur chaque critère et 0 pour l’autre.

| Position du seuil | Pertes de charge | Temps avant éjection | Gaine libre | Total |
|---|---:|---:|---:|---:|
| 1 | 0 | 0 | 1 | **1** |
| 2 | 1 | 1 | 0 | **2** |

### Q4.2
#### Solution

**On retient l’emplacement 2, au milieu du grand côté.** À poids égaux, il remporte deux critères sur trois. La perte de charge maximale diminue de 55,3 bar et le temps maximal avant éjection de 3,984 s. L’emplacement 1 conserve l’avantage sur la valeur maximale de gaine libre. La seconde simulation porte aussi une épaisseur modifiée (libellé des cartes du DT5 à DT7) : les cartes ne permettent donc pas d’isoler l’effet du seul déplacement du seuil.

## Partie 5 — Choisir une solution d’injection plastique

### Q5.1
#### Solution

Les quatre logements sont identiques. En coupe axiale, le plot entre par le côté emboîtement, queue vers la carte. La collerette prend appui au fond d’un lamage. Le corps cylindrique se centre dans le passage débouchant. La coupe ci-dessous passe par deux parois opposées de la partie fendue. Les hachures repèrent l’ABS et les jeux sont agrandis pour la lecture.

```text
    Côté emboîtement                    Côté carte
                 ABS du support           │
                      ┌────────────┐      │
                      │////////////│      │
                      └────┐///////│      │
                       A ↕ │///////│      │
                        ┌──┼───────┘      │
                        │  │ ↕ jeu        │
                        │  └───────┐      │
  ┌─────────────────────┤          │←─J──→│
  └─────────────────────┤          │      │
                        │          └──────┼─────────┐
  ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ ·
                        │          ┌──────┼─────────┘
  ┌─────────────────────┤          │      │ Ø 0,60
  └─────────────────────┤          │      │
                        │  ┌───────┘      │
                        │  │              │
                        └──┼───────┐      │
                           │///////│      │
                      ┌────┘///////│      │
                      │////////////│      │
                      └────────────┘      │
    Ø 1,89            Ø 2,90   Ø 2,40   carte
```

Pour le tracé à l’échelle du DR6, on prend pour origine la face de la collerette côté partie fendue et pour sens positif l’axe dirigé vers la carte. Les cotes réelles du DT3 sont en millimètres.

| Tronçon du plot | Début axial | Fin axiale | Diamètre extérieur |
|---|---:|---:|---:|
| Partie fendue | −2,20 | 0 | 1,89 |
| Collerette | 0 | 0,25 | 2,90 |
| Corps de centrage | 0,25 | 1,00 | 2,40 |
| Queue à souder | 1,00 | 2,70 | 0,60 |

La paroi de la partie fendue a une épaisseur de 0,20 mm et chacune des quatre fentes mesure 0,20 mm de large. Avec le jeu radial $A$ de 0,30 mm retenu sur le DC6, le lamage a pour diamètre

$$
\begin{aligned}
D &= d_{\mathrm{collerette}}+2A \\
D &= 2{,}90+2\times0{,}30 \\
D &= 3{,}50\ \mathrm{mm}.
\end{aligned}
$$

**Le jeu de guidage au droit du corps de 2,40 mm est limité à 0,10 mm.** Le jeu axial $J$ entre l’épaulement de la queue et la carte doit rester positif pour que **la carte repose sur le support**. La queue traverse la carte pour le soudage.

### Q5.2
#### Solution

On associe à chaque logement une broche pleine et un éjecteur tubulaire coaxiaux. Le diamètre de 3,50 mm est commun à la tige de la broche et à l’alésage de guidage du tube.

| Fonction | Série | Longueur catalogue | Référence | Nombre par support |
|---|---|---:|---|---:|
| Broche formant le logement | Éjecteur plein 628 | 160 mm | **628-3.5-160** | 4 |
| Poussée annulaire | Éjecteur tubulaire 626 | 100 mm | **626-3.5-100** | 4 |

Sur le détail C du DC7, la lecture à l’échelle donne des longueurs en place d’environ 129 mm pour la broche et 83 mm pour le tube, têtes comprises. Les longueurs de 125 et 75 mm sont trop courtes. Les premières longueurs disponibles au-dessus de ces valeurs aux DT8 et DT9 sont 160 et 100 mm, à ajuster à l’empilage. Le tube a un diamètre extérieur de 6 mm.

### Q5.3
#### Solution

**La broche B est solidaire de la semelle du demi-moule mobile. Le tube T est solidaire de la batterie d’éjection.** En coupe axiale, le montage au repos du DR7 se représente ainsi, du dos de la semelle vers l’empreinte fixe. Les signes `#` désignent les plaques et les signes `+` la matière moulée.

```text
Semelle arrière       #####BBBBBBBBB#####   tête de B
                      ###### BBBBB ######
Plaque d’appui        ###### BBBBB ######
Porte-éjecteurs       ##TTTTTBBBBBTTTTT##   tête de T
                      #####TTBBBBBTT#####
Espace de course           TTBBBBBTT        ↓ éjection
Plaque mobile         #### TTBBBBBTT ####
Guide côté empreinte  #####TTBBBBBTT#####
Support en ABS        +++++++BBBBB+++++++   lamage
                      ++++++++BBB++++++++   passage
Empreinte fixe        ###################   fermeture
```

**Détail C, agrandissement × 2.** Loger la tête de B (Ø 7 mm, épaisseur 3 mm) dans la semelle arrière. La tige traverse librement la batterie. La tête de T (Ø 12 mm, épaisseur 5 mm) est emprisonnée dans le lamage de la plaque porte-éjecteurs par la plaque d’appui.

**Détail D, agrandissement × 5.** Guider le diamètre extérieur de 6 mm du tube dans l’empreinte mobile et son alésage de 3,50 mm sur la broche, avec l’ajustement H5/g6. Au repos, la face annulaire du tube affleure la surface moulante. La broche fait saillie, avec un épaulement formant le lamage et un bout réduit qui rejoint l’empreinte opposée pour obtenir le trou débouchant.

Une fois le moule ouvert, la batterie avance par rapport à la semelle. Le tube pousse l’ABS autour du passage et dégage la pièce de la broche. Le retour de la batterie rétablit l’affleurement.

### Q5.4
#### Solution

**On réalise la broche du DT10 en deux pièces goupillées**, un corps cylindrique ouvert longitudinalement et un insert prismatique. L’ouverture du corps traverse la pièce et peut se découper au fil. L’extrémité de l’insert forme le fond du dégagement. Cette décomposition évite l’électroérosion par enfonçage.

| Phase | Machine | Opération et état obtenu |
|---|---|---|
| 1 | Tour | Dresser le rond et tourner les deux portées coaxiales. Le corps est au Ø 5,21 sur 27,50 mm et le bout au Ø 4,25 sur 2,50 mm. |
| 2 | Machine d’électroérosion à fil | Fil parallèle à l’axe, ouvrir le profil du corps par le côté C sur toute la longueur. Conserver la paroi côté B et les deux branches en bout. |
| 3 | Fraiseuse | Dresser les faces du brut d’insert et régler sa longueur pour que sa face arrière affleure celle du corps. |
| 4 | Machine d’électroérosion à fil | Découper le profil complémentaire de l’insert. Respecter l’arrondi R 1,30 du détail C et les raccordements admis au DT10. |
| 5 | Perceuse puis poste d’assemblage | Ajuster l’insert, le maintenir en position, percer et aléser transversalement les deux pièces ensemble, puis poser la goupille. |

Croquis des états successifs. Les phases 1, 3 et 5 sont vues de profil, les phases 2 et 4 en bout. En phase 5, les deux branches visibles depuis l’ouverture restent reliées par le dos du corps. Les lettres I et G repèrent l’insert et la goupille.

```text
       Avant                             Après
1   ┌────────────────┐                ┌──────────────┐
    │      rond      │     →       ┌──┘              │
    │                │             └──┐              │
    └────────────────┘                └──────────────┘

2        _____                          _____
       /  ___  \                      / _____\
      |  (   )  |          →         | (        ouverture
       \  ‾‾‾  /                      \ ‾‾‾‾‾/
         ‾‾‾‾‾                          ‾‾‾‾‾

3   ╭───────────────╮                ┌────────────┐
    │  brut insert  │      →         │   24 mm    │
    ╰───────────────╯                └────────────┘

4       ┌───────┐                        _______
        │       │          →            (___I___)
        └───────┘

5      ┌──────────────┐               ┌──────────G───┐
    ┌──┘              │            ┌──┘          G   │
    └─────────────────┘            └─────┬───────G───┤
        + IIIIIIIIIIII     →             │IIIIIIIGIII│
    ┌─────────────────┐            ┌─────┴───────G───┤
    └──┐              │            └──┐          G   │
       └──────────────┘               └──────────G───┘
```

Le retrait $a$ du fond par rapport à l’épaulement vaut 3,50 mm. Le fond est donc à 6,00 mm des pointes. L’insert occupe le reste du corps.

$$
\begin{aligned}
L_I &= L_{\mathrm{corps}}-a \\
L_I &= 27{,}50-3{,}50 \\
L_I &= 24{,}00\ \mathrm{mm}.
\end{aligned}
$$

Les rayons résiduels de découpe sont à contrôler aux endroits indiqués en B et C. Ils doivent rester dans la limite de **0,25 mm** aux raccordements concernés. Vérifier enfin le profil et le retrait de l’insert après goupillage.

## Partie 6 — Choisir un matériau

### Q6.1
#### Solution

Sur le diagramme du DT12, la limite de fatigue est portée en abscisse et la limite élastique en ordonnée. La zone admissible est à droite de la verticale de 200 MPa et au-dessus de l’horizontale de 500 MPa, frontières incluses.

$$
\begin{aligned}
\sigma_{\mathrm{D}} &\geq 200\ \mathrm{MPa} \\
R_{\mathrm{e}} &\geq 500\ \mathrm{MPa}.
\end{aligned}
$$

**On retient la famille des aciers inoxydables.** Son domaine présente une zone étendue où les deux critères sont satisfaits simultanément. Le diagramme valide la famille dans cette zone, sans préciser de nuance.

## Partie 7 — Concevoir un poste de cambrage

### Q7.1
#### Solution

L’épaisseur de la tôle est de 0,20 mm et le rayon intérieur de cambrage est de 0,20 mm. Le rapport $r/e$ vaut donc 1. Dans le tableau du DT11, pour les aciers inoxydables d’épaisseur inférieure à 0,8 mm, le cas $r\leq e$ donne une correction $\beta$ de 3,5°.

Le retour élastique ouvre l’angle. Pour l’angle final nominal de 97°, l’angle sous charge est donc

$$
\begin{aligned}
\alpha_{\mathrm{outil}} &= \alpha-\beta \\
\alpha_{\mathrm{outil}} &= 97^\circ-3{,}5^\circ \\
\alpha_{\mathrm{outil}} &= 93{,}5^\circ.
\end{aligned}
$$

**L’angle à produire est de 93,5°.**

### Q7.2
#### Solution

Sur le DR8, l’arc de cote relie la face horizontale supérieure de la matrice, vers la droite, à son flanc incliné descendant, du côté de l’angle obtus.

```text
             O────────────────→ face supérieure
            /    ⌒
           /       93,5°
          /
    flanc incliné
```

**La cote de la matrice est 93,5°.** La correction de 3,5° ramène l’angle à 97° après déchargement. La tolérance de ±0,5° est celle de la pièce finie.

## Bilan

L’injection de **huit supports par grappe** ramène le coût courant à environ **0,157 € par support** et couvre les 5 000 € d’investissement **au deuxième mois**. Le verrouillage impose la **DEMAG 500**. L’**emplacement 2** du seuil est retenu. Chaque passage de plot associe une broche de 3,50 mm à un éjecteur tubulaire. L’étude du cambrage conduit à un **acier inoxydable** et à un **angle de matrice de 93,5°**.
