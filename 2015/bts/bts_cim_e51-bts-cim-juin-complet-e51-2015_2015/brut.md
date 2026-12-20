# BTS CIM — e51 bts cim juin — complet e51 2015 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8401c42cd4e0a821407d301e660e1edb374e1a49#diff-15389bbc697a58fa2789194c8495fe9bc2b90b046bd31dc95d751440aa6056ea) |

## Présentation du sujet

La sous-épreuve E51 de conception détaillée et pré-industrialisation du BTS CIM 2015 dure 4 h, coefficient 2. Le lecteur-éditeur entraîne le chèque, lit sa ligne magnétique CMC7 puis imprime le montant. La fabrication en grande série impose de concilier coût, précision et facilité de montage.

Les treize questions portent sur le contre-galet en PA 6.6, le clip en POM qui fixe la nappe électrique et la lame ressort qui porte un galet presseur. Les schémas de principe reprennent les repères des documents-réponse (DR). Les cotes sont en millimètres.

## 1. Étude de l’industrialisation du contre-galet

### Q1.1

#### Solution

À raison d’un contre-galet par lecteur, pour une cadence annuelle $n$ pendant $a$ années, on obtient la série suivante (DT 1/13).

$$
\begin{aligned}
N &= n a \\
  &= 200\,000 \times 5 \\
  &= 1\,000\,000
\end{aligned}
$$

À cette abscisse, les DT 3/13 et 4/13 donnent **0,174 € par pièce injectée** et **0,319 € par pièce usinée**. L’écart sur le programme vaut, d’après les indices indiqués,

$$
\begin{aligned}
G &= N(c_{\text{usinage}}-c_{\text{injection}}) \\
  &= 10^6(0{,}319-0{,}174) \\
  &\approx 145\,000\ \mathrm{EUR}.
\end{aligned}
$$

**L’injection est économiquement préférable.** La série permet d’amortir le moule.

### Q1.2

#### Solution

Le cylindre D roule sur le chèque. Les deux tourillons de diamètre 1,5 définissent l’axe commun A-B (DT 11/13). Sur le DR 1/5, « oui » indique une disposition favorable, « non » un risque direct de défaut sur la pièce brute.

| Spécification du DR 1/5 | Solution 1 | Solution 2 | Solution 3 |
|---|---|---|---|
| Cylindricité de D, 0,02 mm | Non | Non | Oui, dépouille très limitée |
| Coaxialité du Ø 7, zone Ø 0,02 mm par rapport à A-B | Non | Non | Oui, sous réserve du centrage précis de B |
| Ø 7 ± 0,1 mm | Non, risque à la fermeture | Non, risque au seuil | Oui |
| Absence de bavures sur D | Non | Non | Oui, surveiller l’arête |
| Solution retenue pour l’étude du moule | Non | Non | **Oui, sous conditions** |

- **Solution 1.** Le joint longitudinal coupe D suivant deux génératrices. Une mauvaise fermeture modifie le diamètre. À partir du nominal, il suffit de plus de 0,1 mm de surépaisseur pour sortir de la tolérance. Un décalage crée un ressaut et des bavures peuvent courir sur toute la piste. Les deux tiroirs ajoutent une erreur possible de position des tourillons par rapport à D.
- **Solution 2.** Le joint transversal partage D en deux tronçons. Un désalignement des empreintes décale leurs axes et ceux des tourillons. Le raccord circulaire et le vestige du seuil se trouvent en pleine piste. Même si chaque tronçon respecte le diamètre, une surépaisseur locale peut conduire à dépasser 7,1 mm avant finition.
- **Solution 3.** La partie mobile forme toute la piste et le tourillon A. Le seuil est sur le flanc, le joint en bord de piste. Le tourillon B reste dans la partie fixe. Il faut centrer précisément les deux parties, compenser le retrait et éviter une conicité excessive. La zone de coaxialité n’autorise que **0,01 mm d’écart radial** à l’axe A-B.

Pour une dépouille uniforme d’angle $\alpha$ sur la longueur $\ell$ de D, la seule variation de rayon consomme déjà $\ell\tan\alpha$ de la tolérance de cylindricité. En l’absence de tout autre défaut,

$$
\begin{aligned}
\alpha_{\max} &= \arctan\left(\frac{0{,}02}{\ell}\right) \\
              &= \arctan\left(\frac{0{,}02}{9{,}5}\right) \\
              &\approx 0{,}12^\circ .
\end{aligned}
$$

**Les solutions 1 et 2 sont écartées. Seule la solution 3 mérite un essai.** Il faut aussi préserver la rugosité $R_a$ de 1,6 µm sur D et les deux surfaces d’épaulement interdites aux traces.

### Q1.3

#### Solution

**Je retiens l’injection du PA 6.6 suivant la solution 3, sous réserve de validation dimensionnelle sur pièces stabilisées.** Le gain potentiel est de 0,145 € par pièce. Le moule doit avoir une empreinte de piste polie, une très faible dépouille extérieure et un centrage précis au joint. Les essais doivent confirmer le Ø 7, la cylindricité, la coaxialité sur A-B et l’absence de bavures.

Si ces conditions ne peuvent être tenues en série, **je retiens le tournage des portées et de D dans une même prise**. Il supprime le raccord d’empreintes et donne un axe d’usinage commun. Une reprise systématique après moulage obligerait à refaire la comparaison des coûts.

## 2. Étude de l’industrialisation du clip

### Q2.1

#### Solution

**Sur le DR 2/5, le support reçoit un trou rond central et deux ouvertures traversantes.** La nappe est découpée au droit des trois plots, hors des pistes conductrices. Elle est plaquée entre la face 1 et le support. Les passages des crochets laissent passer les têtes pendant l’encliquetage.

```text
Vue de face, barrette verticale        Détail du crochet supérieur
        bord de retenue                     ←────── H ──────→
           ╭───╮                        1   nappe   support
           │ 3 ◄── butée latérale       │     ▒    █████████┌╲   ↑
           │ ↕ │   liberté Jl           │     ▒    █████████│ ╲  R
           ╰───╯                        │     ▒    █████████│  ╲ ↓
             │                          ├───────────────────┘   ╲
            (2)  centrage, jeu J2       ├───────────────────────┘
             │                          │           ↕ Jm
           ╭───╮                        │     ▒    █████████
           │   │   passage libre
           ╰───╯
        bord de retenue

Coupe longitudinale, barrette et deux becs en prise
        dos  1  nappe  support   arrière
         ┌───┐
         │   │▒▒██████████████┌╲
         │   ├────────────────┘ ╲
         │   ├──────────────────┘
         │   │      ↕ Jm
         │   │▒▒██████████████
         │   ├────────╮     ██
         │   │   2    │↔ Jf ██
         │   ├────────╯     ██
         │   │▒▒██████████████
         │   │      ↕
         │   ├──────────────────┐
         │   ├────────────────┐ ╱
         │   │▒▒██████████████└╱
         └───┘
```

| Surface du DT 5/13 | Forme conjuguée sur le support | Mise en position |
|---|---|---|
| 1, dessous de la barrette côté plots | Plan d’appui continu sous la nappe | Appui plan, trois degrés de liberté supprimés |
| 2, pion médian | Alésage court centré, dégagé au fond | Contact linéaire annulaire, deux translations supprimées |
| 3, flanc d’une tige excentrée | Bossage localement bombé sur le flanc d’une lumière allongée suivant l’entraxe | Butée ponctuelle transversale, dernière rotation supprimée |

L’autre tige garde du jeu. Les chanfreins font fléchir les tiges vers le centre. Après franchissement, les deux becs s’écartent et accrochent l’arrière du support. On les rapproche par l’arrière pour déposer le clip.

**Conditions fonctionnelles à flécher sans valeurs.** Garder un faible jeu de centrage $J_2$ et une garde positive $J_f$ au fond du logement. Laisser la liberté longitudinale $J_l$ dans la lumière. Le jeu intérieur $J_m$ doit permettre de rentrer le bec pour effacer son recouvrement $R$, positif après encliquetage. Ajuster la hauteur sous bec $H$ à l’épaisseur serrée du support et de la nappe pour maintenir celle-ci sans l’écraser.

### Q2.2

#### Solution

Le DT 6/13 situe le seuil au milieu d’un chant longitudinal. L’échelle de température du front s’étend de 212,6 à 215,4 °C. Son étendue majore l’écart entre les températures extrêmes du front.

$$
\begin{aligned}
\Delta T_{\text{échelle}} &= T_{\text{haut}}-T_{\text{bas}} \\
                          &= (215{,}4-212{,}6)\,{}^\circ\mathrm C \\
                          &= 2{,}8\,{}^\circ\mathrm C .
\end{aligned}
$$

L’écart est strictement inférieur à 5 °C. L’échelle de gaine solide culmine à 21,2 %, en dessous des 50 % admis. **L’étude valide cet emplacement du seuil pour les deux critères.**

### Q2.3

#### Solution

**Le moule comporte deux tiroirs opposés, un par bec.** Le mouvement principal MVM suit les axes des plots. Les tiroirs reculent suivant la longueur de la barrette, vers ses extrémités (MVT, DT 12/13).

```text
Vue sans PF                        Coupe A-A, mouvement du moule ← →
           ↑ MVT                            PM                 PJ  PF
        ┌───────┐                                     ↑ MVT     ┆
        │   T   │                                  ┌─────┐      ┆
        └──╮ ╭──┘                     éjection     │  T  │    ┌─┬─┐
         ╭─┴─┴─╮                                ╭──┤     │    │ ┆ │
         │ (E) │                    E ────────► │  └─────┴────┤ ┆ │
         │     │                                ╰─────────────┤ ┆ │
         │     │                                      ╭───────┤ ┆ │
         │ (o) ├─s══════⊕           E ──────────────► o       │ ┆ │
         │     │        axe                           ╰───────┤ ┆ │
         │     │                                ╭─────────────┤ ┆ │
         │ (E) │                    E ────────► │  ┌─────┬────┤ ┆ │
         ╰─┬─┬─╯                                ╰──┤     │    │ ┆ │
        ┌──╯ ╰──┐                                  │  T  │    └─┴─┘
        │   T   │                                  └─────┘      ┆
        └───────┘                                     ↓ MVT     ┆
           ↓ MVT

Coupe B-B, axe de la carotte déporté à droite du clip
          dos du clip                      buse
PF        ┌────────┐                       ╱ ╲
PJ ───────┤        ├─s══════ canal ═══════╱   ╲─────
PM        └──┐  ┌──┘                      └─┬─┘
             ╰──╯                           Z
              ↑ E                           ↑ arrache-carotte
```

PJ désigne le plan de joint, PM la partie mobile, PF la partie fixe, T les tiroirs, E les éjecteurs, o le pion central et s le seuil. Le Z représente l’accrochage de la carotte.

- **Vue sans PF.** Tracer le joint au pourtour de la barrette, sur le chant. Relier l’axe d’alimentation situé à droite au milieu du chant par un canal terminé par un seuil rétréci. Placer les tiroirs aux deux bouts et les éjecteurs dans l’axe des plots.
- **Coupe A-A.** À droite, la PF forme le dos. À gauche, la PM forme la face 1 d’un seul tenant, les pieds des tiges et le pion. Les nez des tiroirs forment les dessous des becs. Les éjecteurs portés par la plaque d’éjection traversent la contre-plaque et la PM. Ils poussent sur les plats terminaux, hors de la face 1.
- **Coupe B-B.** Tracer dans la PF la carotte conique qui s’élargit vers le joint. En regard, côté PM, placer le puits et l’arrache-carotte solidaire de l’éjection. Le canal au joint alimente le seuil latéral. La carotte déportée est hors du plan A-A.

```text
Perspective d’un tiroir                 Coupe normale à sa course
             __________                       corps mobile
            /_________/│                       ┌──────┐
           │         │ │                bride  │      │  bride
       ____│ corps   │ /               ┌──────┐│      │┌──────┐
      /  ∪  /________│/                └───┐  └┴──────┴┘  ┌───┘
     /_____/   nez évidé                   │  patin en T  │
       vers la tige                      ──┴──────────────┴──
                                               semelle PM
```

Chaque nez comporte un évidement concave ouvert vers la tige et une portée sous le bec. Deux brides retiennent les talons du patin sur la semelle de la PM, avec jeu de glissement. L’ouverture dégage les contre-dépouilles par recul des tiroirs avant l’éjection du clip et de la grappe. **Aucune trace ni bavure sur la face 1**, marques d’éjecteurs limitées à 0,15 mm en creux ailleurs.

### Q2.4

#### Solution

**a) Modification proposée sur le DR 2/5.** Ouvrir deux encoches traversantes dans la barrette, chacune à l’aplomb de la saillie extérieure d’un bec. Côté plots, conserver le pied de chaque tige, le pion central et les crochets. Au dos, faire apparaître les deux ouvertures symétriques.

```text
Côté des plots       Côté du dos       Coupe sous un bec
  ┌─┐  ┌─┐            ┌─┐  ┌─┐             bec
  │ ╰∩─╯ │            │ ╰──╯ │             ╱───┐
  │      │            │      │            └─┐  │
  │  o   │            │      │              │  │ tige
  │      │            │      │             ↑│  └──────
  │ ╭∪─╮ │            │ ╭──╮ │             ↑└─────────
  └─┘  └─┘            └─┘  └─┘        acier venant du dos
```

Deux lames d’acier solidaires de la PF atteignent les dessous des becs par ces ouvertures. Toute leur contre-dépouille est accessible selon MVM. **Les deux tiroirs sont supprimés.**

**b) Bilan de la modification.**

| Point de vue | Avantages | Inconvénients |
|---|---|---|
| Économique | Moule plus simple, moins d’usure et d’entretien, cycle potentiellement plus court | Usinage et ajustement des lames fines, remplacement possible en cas de casse |
| Fonctionnel | Accrochage démontable conservé, suppression du décalage lié au jeu des tiroirs | Appui et rigidité de la barrette réduits, concentrations de contraintes près des tiges, risque de marquer la nappe si les arêtes bavent |

## 3. Étude de l’industrialisation de la lame

### Q3.1

#### Solution

**Former un collet sur chaque joue, vers l’extérieur du galet.** Sur la coupe A-A et le détail B du DR 3/5, prolonger les alésages par deux courtes portées cylindriques coaxiales, avec un rayon de raccordement au flanc.

```text
 extérieur     joue      galet      joue     extérieur
                 │                    │
             ────╯                    ╰────
 axe     ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─ · ─
             ────╮                    ╭────
                 │                    │
          ← collerette            collerette →
```

Un avant-trou puis un relevage de bord et un calibrage donnent un passage de Ø 1,5 sans bavure dans le palier. La longueur utile dépasse l’épaisseur de tôle de 0,3 mm, sans réduire l’espace entre joues.

### Q3.2

#### Solution

**a)** Les trois gorges du DT 7/13 dégagent les pieds des plots. Les rayons de raccordement ou de petits excès de matière ne soulèvent donc pas la lame au serrage.

**b)** Sur le DR 3/5, colorier le **dessus plan du bossage de diamètre D** autour du trou de vis, puis les **flancs utiles des trois plots** au niveau de la tôle. Laisser libres les sommets, les chanfreins, les fonds de gorge et le perçage de la vis.

**c)** Superposer les centres du trou de vis et du bossage en alignant les axes A. Ménager sur la languette deux encoches arrondies débouchant dans la découpe en U et une lumière pour le troisième plot, sur A à l’opposé du galet.

```text
                 encoche dans le bord supérieur de la languette
                                 ∪
vers galet  ←  axe A ─────────── ○ ───── (─) ───→ fond de la lame
                                 ∩        ouverture selon A
                       encoche symétrique
                      ○ = passage de la vis
```

Deux flancs d’encoche de normales non parallèles fixent les translations dans le plan. Le jeu longitudinal de la lumière évite un coincement sur l’entraxe. Ses côtés empêchent le pivotement. **La vis ST 1,8 assure le maintien sur l’appui.**

### Q3.3

#### Solution

Sur le développé du DR 3/5, les axes C et D sont verticaux. **Je privilégie un fibrage horizontal, dans la direction qui joint les deux trous de palier**, perpendiculaire aux plis. Cette orientation limite la fissuration, notamment au pli D à 90° de petit rayon.

```text
              branches du ressort
                  ╲     ╱
                   ╲ ○ ╱
                    ╲ ╱
         C      D         D      C
         │  o   │         │   o  │
         └───────────────────────┘
         ←──── sens de laminage ────→
```

La flexion de service sollicite surtout les branches du ressort dans leur longueur. Après pliage, cette longueur est la hauteur des joues, perpendiculaire aux plis : sur le développé, elle est horizontale. Le fibrage horizontal sert donc à la fois le formage du petit rayon et la tenue en fatigue des branches. Le dossier ne donne pas de courbe de fatigue : cette conclusion repose sur la règle des fibres, non sur un essai.

### Q3.4

#### Solution

**a) Métal.** Le nombre 75 de la nuance 75 Mn Si 21 indique environ 0,75 % de carbone. La teneur dépasse 0,5 %. Il faut donc lire la ligne **acier dur** du tableau 2 du DT 8/13.

**b) Fonction et cas d’utilisation.** Le Ø 2,2 laisse passer la vis autotaraudeuse ST 1,8 avec 0,4 mm de jeu diamétral nominal. Le taraudage se fait dans la platine. Le même trou sert au pilotage de la bande. **Je choisis le cas 3**, où la bavure est la plus faible du tableau 1, de 3 à 6 % de l’épaisseur. La zone lisse de 25 à 40 % fournit une portée au pilote. Un jeu plus serré augmenterait les exigences de réglage sans avantage pour le passage de la vis.

**c) Jeu de coupe.** Pour l’acier dur, cas 3, le tableau donne de 14 à 16 % de l’épaisseur $e$ en jeu diamétral. On adopte pour la fraction $k$ le milieu de l’intervalle.

$$
\begin{aligned}
J_d &= k e \\
    &= 0{,}15\times 0{,}30 \\
    &= 0{,}045\ \mathrm{mm}
\end{aligned}
$$

La plage est de 0,042 à 0,048 mm. Le jeu par côté vaut **0,0225 mm** au choix nominal.

**d) Outillage.** La partie conservée est la tôle percée. Le poinçon fixe le diamètre du trou, la matrice reçoit le jeu diamétral.

$$
\begin{aligned}
d_p &= d_{\text{trou}} \\
    &= 2{,}200\ \mathrm{mm} \\
D_m &= d_p+J_d \\
    &= 2{,}200+0{,}045 \\
    &= 2{,}245\ \mathrm{mm}
\end{aligned}
$$

**Poinçon Ø 2,20 mm et matrice Ø 2,245 mm.**

### Q3.5

#### Solution

**a) Bavure.** P est la face du côté des joues et du galet (DT 13/13). Le poinçon attaque par P. La bavure du trou se forme sur la face de sortie, **à l’opposé de P**, donc en haut sur les vues de Q3.5 du DR 3/5.

**b) Matrice.** Le plan supérieur de la matrice coïncide avec la face de sortie de la bande, hors ouverture. Sur le DR, il passe par le trait supérieur de la tôle. Les lèvres de bavure débouchent dans l’ouverture de matrice.

```text
DR 3/5, joues vers le bas, détail du trou de fixation
               matrice │             │ matrice
                       │ ▲         ▲ │   bavures, côté sortie
plan supérieur ────────┘╱│         │╲└────────────
                  tôle   ╲         ╱   tôle
face P         ──────────╯         ╰──────────────
                              ↑
                       entrée du poinçon
```

**c) et d) Sens et chronologie.** Les deux côtés sont formés symétriquement.

| Ordre | Pli | Sens à partir de la bande à plat | Sur le DR 3/5, joues en bas |
|---|---|---|---|
| 1 | C, retour de 30° aux extrémités | Vers la matrice, à l’opposé de P | Vers le haut avant relevage des joues |
| 2 | D, pli à 90° à la racine des joues | Vers P, côté poinçon | Vers le bas |

**C précède D** pour garder l’accès aux extrémités à plat. Une fois D réalisé, les deux retours C s’ouvrent vers l’extérieur, ce qui facilite l’engagement du galet.

### Q3.6

#### Solution

**a) Références proposées.** La cote L de 50 s’applique au pilote. On choisit le plus petit corps compatible et un diamètre de pilotage légèrement inférieur au trou.

| Élément | Référence | Choix |
|---|---|---|
| Pilote MTP, DT 10/13 | **2007-5-50-2,18-M2** | Corps Ø 5, tête Ø 8, longueur L de 50, partie utile LU de 7, nez de pilotage Ø 2,18 en acier M2 |
| Poinçon HSS, DT 9/13 | **713-2,2-80** | Ø 2,2, tête Ø 4 d’épaisseur 4, longueur 80 sur demande, à raccourcir au montage |

Le diamètre du pilote est choisi au pas de 0,01 mm. Avec la tolérance de 0 à +0,01 mm, la portée mesure de 2,18 à 2,19 mm. Le jeu diamétral dans un trou produit à 2,20 mm est de 0,01 à 0,02 mm. Il faut vérifier le diamètre minimal réellement poinçonné pour assurer ce passage.

**b) Coupe en position basse sur le DR 5/5.**

```text
        PILOTAGE                       POINÇONNAGE
═════════════════════════════════════════════════════  plaque de choc, 3 mm
──────┬────────┬───────────────────────┬──────┬──────
      │  tête  │                       │ tête │        porte-poinçons
      └─┐    ┌─┘                       └─┐  ┌─┘
───────A│    │A─────────────────────────A│  │A───────
        │    │                           │  │
        ╰┐  ┌╯                           │  │
────────G│  │G──────────────────────────G│  │G───────  dévêtisseur
─────────│  │────────────────────────────│  │────────
═════════│  │══════════ ← bande ═════════│  │════════  tôle, 0,3 mm
───────┐ │  │ ┌─────┬────────────┬──────┐│  │┌───────  plan de matrice
       │ │  │ │     │            ↕ 0,30 │└──┘│
       │ │  │ │     │ 1 mm              │    │         arête de coupe
       │ │  │ │     ↓                   │    │
       │ ╲  ╱ │                        ╱      ╲        dépouille
       │  ╰╯  │                       ╱   ↓    ╲
        passage libre                 évacuation

A  portée ajustée dans la plaque       G  guidage avec jeu de glissement
```

Les têtes sont encastrées et prennent appui sous la plaque de choc. Les corps sont ajustés dans le porte-poinçons. Le dévêtisseur appuie sur la bande et laisse coulisser les parties actives dans des passages guidés. Prévoir un dégagement pour le raccord du pilote, un logement libre pour son nez et le jeu de coupe de Q3.4 autour du poinçon.

Je cote **1 mm d’engagement de la portée cylindrique du pilote** sous le plan de matrice et **0,30 mm de pénétration du poinçon**. Cette dernière valeur, choisie égale à une épaisseur de tôle, assure le franchissement de l’arête sans course de frottement excessive. La portée du pilote devance le tranchant de 0,70 mm. Elle a donc traversé la tôle de 0,30 mm avant l’attaque du poinçon.

Sur le DT 10/13, la fin de portée est à 2,3 mm au-delà du repère L et le bout du nez à 6,3 mm au-delà. Avec un même plan d’appui des têtes, la hauteur fermée $H$ entre cet appui et le dessus de matrice, puis la longueur finie du poinçon $L_p$, valent nominalement

$$
\begin{aligned}
H &= L+2{,}3-p_{\text{pilote}} \\
  &= 50+2{,}3-1 \\
  &= 51{,}3\ \mathrm{mm} \\
L_p &= H+p_{\text{poinçon}} \\
    &= 51{,}3+0{,}30 \\
    &= 51{,}6\ \mathrm{mm}.
\end{aligned}
$$

Le bout arrondi descend alors à 5 mm sous le plan de matrice. Le dégagement doit être plus profond. Les longueurs se règlent sur les composants réels.

**c) Défilement de droite à gauche.** Un trou créé sous le poinçon de droite vient au pas suivant sous le pilote de gauche.

## Bilan

Le million de contre-galets favorise l’injection. La solution 3 reporte joint et seuil hors de la piste utile, avec une coaxialité à vérifier. Le seuil latéral du clip satisfait aux deux critères d’écoulement. Deux ouvertures sous les becs permettent un moule sans tiroirs. Pour la lame, le cas 3 conduit au couple **Ø 2,20 / Ø 2,245 mm**. L’orientation de P fixe celle de la bavure et le sens des plis, exécutés dans l’ordre **C puis D**.
