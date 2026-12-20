# BTS STI — sous e51 notice de calculs sujet 2 — u51 2015 sujet 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fd86f6e4e561f76fefa6884402cdf83c7898c95a#diff-bb064af8cd4a028f4fc5de200c14eac2f21821d25794d9d92d229402d82d6024) |

## Présentation du sujet

La notice de calculs du BTS Aménagement finition, session 2015, porte sur la **pose d’un caisson suspendu** à une cloison à ossature métallique M48. Le caisson en MDF contient 24 bidons d’huile. Les 15 questions portent sur les charges, les deux fixations hautes, les efforts dans un montant, sa résistance en flexion et sa déformée. L’épreuve dure 2 h, calculatrice autorisée.

## 1 – Étude de la charge du caisson

### Q1

#### Solution

Le volume de MDF est de $0{,}12\,\mathrm{m^3}$ (DT1.A). Pour des panneaux de 30 mm, la colonne 22 à 30 mm du DT2 donne une masse volumique moyenne de $710\,\mathrm{kg/m^3}$.

$$P_p=\rho_{\mathrm{MDF}}V_{\mathrm{MDF}}g$$

$$P_p=710\times0{,}12\times10\,\mathrm{N}$$

$$\boxed{P_p=85{,}2\,\mathrm{daN}}$$

### Q2

#### Solution

Le poids des emballages est négligé. Pour $n$ bidons pleins de capacité $v$, le volume d’huile vaut

$$V_{\mathrm{huile}}=nv$$

Les 24 bidons de 5 L contiennent donc 120 L, soit $0{,}120\,\mathrm{m^3}$ d’huile.

$$P_e=\rho_{\mathrm{huile}}V_{\mathrm{huile}}g$$

$$P_e=920\times0{,}120\times10\,\mathrm{N}$$

$$\boxed{P_e=110{,}4\,\mathrm{daN}}$$

### Q3

#### Solution

Les deux poids sont verticaux et de même sens.

$$P_t=P_p+P_e$$

$$P_t=(85{,}2+110{,}4)\,\mathrm{daN}$$

$$\boxed{P_t=195{,}6\,\mathrm{daN}}$$

Le caisson chargé pèse donc **1 956 N**.

## 2 – Choix des fixations du caisson

### Q4

#### Solution

Le schéma de cette partie fixe le poids à **1 920 N**. Les deux fixations du DT1.B se partagent l’effort par symétrie. On note $F_x$ l’intensité de la traction pour une fixation.

Au point de contact inférieur $O$, la réaction d’appui et les composantes verticales des fixations ont un moment nul dans la vue de côté. Le poids agit à $e=0{,}20\,\mathrm{m}$ de la cloison. Les tractions agissent à $H=0{,}70\,\mathrm{m}$ au-dessus de $O$. Le principe fondamental de la statique donne, en comptant positivement le sens antihoraire,

$$2F_xH-P_t e=0$$

$$F_x=\frac{P_t e}{2H}$$

$$F_x=\frac{1\,920\times0{,}20}{2\times0{,}70}\,\mathrm{N}$$

$$\boxed{F_x\simeq274{,}3\,\mathrm{N}}$$

L’arrachement vaut **27,4 daN par fixation**. La traction est dirigée vers la cloison sur le caisson et vers le caisson sur la fixation. L’équilibre des forces donne la réaction horizontale totale au pied du meuble et l’effort vertical par patte.

$$R_{O,\mathrm{total}}=2F_x$$

$$F_y=\frac{P_t}{2}$$

Avec les 1 956 N de Q3, on obtiendrait **27,9 daN d’arrachement par fixation**, valeur prescrite pour l’étude du montant.

### Q5

#### Solution

Je retiens une **cheville métallique à expansion HM 5** pour le support creux envisagé (DT3.A). En traction axiale sur BA13, le DT3.B indique 35 daN de rupture moyenne pour la HM 4 et 65 daN pour les HM 5, 6 et 8. La HM 5 offre donc, dès ce diamètre, la plus grande valeur du tableau pour un effort d’arrachement d’environ 28 daN. La HM 4 ne donne qu’un rapport d’environ 1,25 entre sa rupture moyenne (35 daN) et 27,9 daN, contre environ 2,3 pour la HM 5 (65 daN).

Une **HM 5 × 37 S** convient géométriquement si l’épaisseur serrée est comprise entre 6 et 15 mm, si la patte à fixer fait au plus 19 mm et si le dégagement permet l’expansion. Le DT3.B indique un perçage de 10 mm de diamètre et 47 mm de profondeur minimale.

Les essais se terminent par rupture de la plaque. **Le choix reste conditionnel.** La fiche ne donne ni la charge admissible sur le support réel ni la tenue sous traction et cisaillement combinés. La composante verticale par fixation vaut $P_t/2$, soit 96 daN avec le schéma de Q4.

## 3 – Vérification de la résistance d’un montant

### Q6

#### Solution

On isole le montant $AB$ et on mesure $s$ depuis le plafond $A$ vers le sol $B$. On note $C$ la fixation haute et $D$ l’appui bas du caisson. Le DT4 donne trois longueurs successives de 0,80 m, 0,70 m et 1,00 m.

$$L=AC+CD+DB$$

$$L=2{,}50\,\mathrm{m}$$

L’axe $x$ est dirigé vers le caisson, l’axe $y$ vers le plafond. Sur le DR1, le sens positif de $x$ est donc vers le haut de la feuille. Le caisson tire le montant en $C$ et le repousse en $D$. On retient les deux efforts transversaux imposés de 27,9 daN et on néglige les charges axiales dans ce modèle de flexion.

| Point | $s$ (m) | Action sur le montant |
|---|---:|---|
| A | 0 | Appui simple, réaction transversale $A_x$ |
| C | 0,80 | Arrachement vers le caisson, $+27{,}9\,\mathrm{daN}$ |
| D | 1,50 | Pression vers la cloison, $-27{,}9\,\mathrm{daN}$ |
| B | 2,50 | Pivot, réactions $B_x$ et $B_y$ |

**Bilan sur le DR1**, avec les sens retenus pour les réactions et sans couple aux liaisons.

```text
              27,9 daN                            B_x
                 ↑                                 ↑
 A ──────────────C─────────────D───────────────────B ← B_y
 ↓                             ↓
 A_x                           27,9 daN
 0             0,80          1,50                2,50  s (m)
```

### Q7

#### Solution

On pose $F=27{,}9\,\mathrm{daN}$. L’équilibre des moments en $A$ s’écrit

$$LB_x+F\,AC-F\,AD=0$$

$$B_x=\frac{F\,CD}{L}$$

$$B_x=\frac{27{,}9\times0{,}70}{2{,}50}\,\mathrm{daN}$$

$$\boxed{B_x=+7{,}812\,\mathrm{daN}}$$

Les actions du caisson se compensent en résultante. L’équilibre transversal impose $A_x+B_x=0$. Il n’y a pas de charge axiale dans le modèle retenu.

$$\boxed{A_x=-7{,}812\,\mathrm{daN}}$$

$$\boxed{B_y=0}$$

La réaction en **A est dirigée à l’opposé du caisson**, celle en **B vers le caisson**.

### Q8

#### Solution

Sur le tronçon de gauche du DR1, le tranchant $V$ est positif vers le haut de la feuille et le moment $M$ positif dans le sens antihoraire. Ainsi $V$ est l’opposé de la somme des forces transversales à gauche de la coupe.

$$\frac{\mathrm d M}{\mathrm d s}=-V$$

À droite de A, le tranchant vaut $-A_x$. Il subit un saut de $-F$ en C et de $+F$ en D. Le moment est nul en A. Sur chaque intervalle de longueur $\Delta s$ à tranchant constant, sa variation vaut

$$\Delta M=-V\Delta s$$

On obtient les trois tronçons suivants, avec $s$ en mètres.

| Tronçon | $V$ (daN) | $M(s)$ (daN·m) |
|---|---:|---|
| AC | $+7{,}812$ | $-7{,}812s$ |
| CD | $-20{,}088$ | $-6{,}2496+20{,}088(s-0{,}80)$ |
| DB | $+7{,}812$ | $7{,}812(2{,}50-s)$ |

```text
V (daN)    A               C             D                   B
  +7,812   ┌───────────────┐             ┌───────────────────┐
       0 ──┘               │             │                   └──
                           │             │
 −20,088                   └─────────────┘
           0             0,80          1,50                2,50  s (m)

M (daN·m)  A               C             D                   B
  +7,812                                 ●
                                        ╱  ╲
                                       ╱     ╲
                                      ╱         ╲
                                     ╱            ╲
                                    ╱                ╲
                                   ╱                   ╲
                                  ╱                       ╲
       0   ●─────────────────────×───────────────────────────●
              ╲                 ╱
                ╲              ╱
                   ╲          ╱
                      ╲      ╱
                        ╲   ╱
 −6,2496                   ●
           0             0,80          1,50                2,50  s (m)
```

Le moment est continu en l’absence de couple ponctuel. Il passe par **−6,2496 daN·m en C** et **+7,812 daN·m en D**. Il s’annule aux appuis et à la croix sur CD, d’abscisse

$$s_0=AC+\frac{\lvert M_C\rvert}{\lvert V_{CD}\rvert}$$

$$s_0\simeq1{,}111\,\mathrm{m}$$

Le tranchant revient à zéro après B. Les aires algébriques des paliers se compensent, conformément à la nullité du moment aux deux appuis.

$$7{,}812\times0{,}80-20{,}088\times0{,}70+7{,}812\times1{,}00=0$$

### Q9

#### Solution

Le moment est affine sur chaque tronçon. Il suffit de comparer les modules aux extrémités. Le plus grand vaut **7,812 daN·m en D**, à 1,50 m de A. La majoration de 35 % donne

$$M_{f,\max}=1{,}35\,\lvert M_D\rvert$$

$$\boxed{M_{f,\max}=10{,}5462\,\mathrm{daN\,m}}$$

## 4 – Vérification d’un montant à la contrainte de flexion

### Q10

#### Solution

Dans le repère du DR2, $O$ est à mi-hauteur, sur la face extérieure de l’âme. L’axe $Z$ est dirigé vers l’ouverture du profilé. La symétrie par rapport à cet axe donne

$$\boxed{Y_G=0}$$

D’après le DT5, l’épaisseur est $t=0{,}59\,\mathrm{mm}$. On modélise la coupe à angles vifs par cinq rectangles sans recouvrement. Les deux ailes occupent toute la largeur de 36 mm. La hauteur libre de l’âme est $46{,}5-2t$, soit 45,32 mm. Chaque retour mesure $6-t$, soit 5,41 mm.

Pour chaque rectangle de largeur $b_i$ suivant $Z$ et de hauteur $h_i$ suivant $Y$, on note $z_i$ l’abscisse de son centre selon $Z$ et $d_z$ sa distance à l’axe $Gz$.

$$S_i=b_i h_i$$

$$I_{iz}=\frac{b_i h_i^3}{12}$$

Les distances de l’aile et du retour à l’axe de symétrie se calculent à partir de la hauteur extérieure $h$ et de la cote extérieure du retour $c=6\,\mathrm{mm}$.

$$d_{\mathrm{aile}}=\frac{h-t}{2}$$

$$d_{\mathrm{retour}}=\frac{h}{2}-t-\frac{c-t}{2}$$

**Tableau du DR2** complété par la coordonnée $z_i$. Les totaux sont calculés avant arrondi.

| Élément | $I_{iz}$ (mm⁴) | $d_z$ (mm) | $S_i$ (mm²) | $S_i d_z^2$ (mm⁴) | $z_i$ (mm) |
|---|---:|---:|---:|---:|---:|
| Âme | 4 576,574 | 0 | 26,7388 | 0 | 0,295 |
| Aile haute | 0,616 | 22,955 | 21,2400 | 11 192,036 | 18 |
| Aile basse | 0,616 | 22,955 | 21,2400 | 11 192,036 | 18 |
| Retour haut | 7,785 | 19,955 | 3,1919 | 1 271,021 | 35,705 |
| Retour bas | 7,785 | 19,955 | 3,1919 | 1 271,021 | 35,705 |
| **Totaux** | **4 593,376** | | **75,6026** | **24 926,115** | |

Le moment statique par rapport à $OY$ se déduit des aires et des coordonnées des centres.

$$Q_Y=\sum_i S_i z_i$$

$$Q_Y\simeq1\,000{,}4615\,\mathrm{mm^3}$$

Par barycentre,

$$Z_G=\frac{\sum_i S_i z_i}{\sum_i S_i}$$

$$\boxed{Z_G\simeq13{,}23\,\mathrm{mm}}$$

Le théorème de Huygens donne

$$I_{Gz}=\sum_i\left(I_{iz}+S_i d_z^2\right)$$

$$\boxed{I_{Gz}\simeq29\,519{,}49\,\mathrm{mm^4}}$$

Cette valeur géométrique diffère de celle prescrite à la question suivante.

### Q11

#### Solution

On prend ici $I_{Gz}=25\,520\,\mathrm{mm^4}$ comme demandé. La distance à la fibre extrême est la demi-hauteur de la coupe.

$$\nu=\frac{h}{2}$$

$$\nu=23{,}25\,\mathrm{mm}$$

Le passage des daN·m aux N·mm introduit un facteur $10\times1\,000$.

$$M_{f,\max}=105\,462\,\mathrm{N\,mm}$$

Sur la fibre de coordonnée $+\nu$ en D,

$$\sigma_m=-\frac{M_{f,\max}\nu}{I_{Gz}}$$

$$\sigma_m=-\frac{105\,462\times23{,}25}{25\,520}\,\mathrm{N/mm^2}$$

$$\boxed{\sigma_m\simeq-96{,}1\,\mathrm{MPa}}$$

Sur la fibre opposée, la contrainte est de **+96,1 MPa**.

### Q12

#### Solution

On compare la contrainte maximale en valeur absolue à la limite admissible.

$$96{,}1\,\mathrm{MPa}<235\,\mathrm{MPa}$$

**Le montant vérifie le critère de résistance en flexion**, avec la majoration de 35 %.

## 5 – Vérification de la déformée du montant

### Q13

#### Solution

La déformée du DT6 est en S. Le déplacement transversal est nul aux deux appuis. Le montant se déplace légèrement vers le caisson dans la partie haute, puis davantage en sens inverse dans la partie basse.

**La flèche maximale vaut 6,37 mm en valeur absolue**, à environ 0,848 m au-dessus de B, soit à 1,652 m de A, entre D et B.

### Q14

#### Solution

La portée entre les appuis est de 2 500 mm.

$$f_{\mathrm{adm}}=\frac{L}{300}$$

$$f_{\mathrm{adm}}\simeq8{,}33\,\mathrm{mm}$$

$$6{,}37\,\mathrm{mm}<8{,}33\,\mathrm{mm}$$

**Le montant respecte la flèche admissible** avec une marge de 1,96 mm.

### Q15

#### Solution

**Doubler le montant M48 sur toute sa hauteur, de A à B**, en solidarisant les deux profilés dos à dos et en répartissant l’effort de la fixation entre eux. Un renfort limité au droit de la fixation haute n’agirait guère sur la zone de flèche maximale, à 1,65 m de A. L’augmentation de la rigidité de flexion $EI_{Gz}$ réduit la flèche sous le même chargement.

## Bilan

Le caisson chargé pèse **195,6 daN**. Sous les efforts de 27,9 daN prescrits pour le montant, les deux critères sont satisfaits, avec **96,1 MPa** en flexion majorée et **6,37 mm** de flèche. Le choix d’une HM 5 pour l’arrachement reste soumis à la vérification de la fixation sur le support réel sous les deux composantes de charge.
