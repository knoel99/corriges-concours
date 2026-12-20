# BTS CIM — e51 bts cim juin — sujet e51 2021 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b8dfe372154b449e2d9bfbce1e8dfbadf162b788#diff-f0556539ae6147e87a1ec7ea9d74d39ebadd70889d59c97af8af454e4cb23b2b) |

## Présentation du sujet

La sous-épreuve E51 « Conception détaillée : pré-industrialisation » dure quatre heures et porte sur l’imprimante de cartes plastiques Primacy. Les sept activités étudient le frein du ruban, le coût de l’arrêt axial d’une roue, le choix d’un polymère, le jeu du poste de retournement, la conception du moule des paliers, le choix de la presse et le prix de revient d’un palier.

## Activité 1 — Concevoir le dispositif de freinage du ruban

### Q1

#### Solution

**Axe épaulé en plastique, verrouillé par baïonnette et manœuvré du côté accessible.** Compléter la coupe B–B du DR1 par l’empilement ci-dessous. La roue pivote sur la portée cylindrique de l’axe. La feutrine arrière est immobilisée dans un logement du châssis. Un plateau presseur en plastique coulisse sur une portion à méplats de l’axe. Il porte la feutrine avant et la bloque en rotation par rapport à l’axe fixe. Les deux feutrines serrent les faces latérales de la roue sous l’action du ressort comprimé entre l’épaulement de tête et le plateau.

```text
Coupe B–B de principe, dans l’axe de la roue

Côté accessible                                        Zone inaccessible
[tête] [ressort] [plateau] |F1| [roue dentée] |F2| [châssis] [ergots]
   └──────────── axe épaulé ──── portée ─────────────┴─────────┘
```

Introduire l’axe à travers l’empilement. Les deux ergots franchissent les encoches débouchantes du châssis. Enfoncer la tête, tourner d’un quart de tour et relâcher. Le ressort plaque alors les ergots dans deux logements arrière arrêtant l’axe en translation et en rotation. Le démontage se fait à la main par la manœuvre inverse depuis la tête. L’encombrement des ergots permet leur passage dans l’alésage de la roue.

```text
Perspective de principe de l’axe seul

    Tête épaulée       Méplats   Portée cylindrique      Ergots opposés
         ↓                ↓               ↓                    ↓
       .----._______    _____ .-------------------.____    ┌──┐
      /     /|      \__/     /                     \   \___│  │
     |     | |      |  |     |                      |   |  └──┤
     |     | /______|__|_____\                     /___/ _____│
      \____\/                 '-------------------'      └──┘
```

La tête est mince et nervurée et les changements de section sont raccordés. Les ergots extérieurs sont formés au joint du moule de l’axe, dans un plan passant par l’axe et les ergots. Les encoches de passage et les logements d’appui du châssis débouchent dans la direction de moulage du bossage. Les formes sont ainsi réalisables avec des dépouilles et sans tiroir.

## Activité 2 — Estimer le coût de la fonction « Arrêt en translation de la roue de traction du film »

### Q2

#### Solution

Avec $t_m$ en minutes, le coût de main-d’œuvre par roue vaut

$$c_{\mathrm{MO}}=\frac{25t_m}{60}.$$

| Poste du DR1 | S1 | S2 | S3 |
|---|---:|---:|---:|
| Vis par roue | 0,042 € | 0 € | 0 € |
| Rondelle par roue | 0,005 € | 0 € | 0 € |
| Rivet sapin par roue | 0 € | 0,024 € | 0 € |
| Surcoût fixe | 660 € | 0 € | 6 000 € |
| Coût horaire de la main-d’œuvre | 25 €/h | 25 €/h | 25 €/h |
| Temps de montage par roue | 0,33 min | 0,22 min | 0,11 min |
| Main-d’œuvre par roue | 0,1375 € | 0,09167 € | 0,04583 € |
| **Assemblage par roue** | **0,1845 €** | **0,11567 €** | **0,04583 €** |

### Q3

#### Solution

Pour $n$ roues assemblées, le coût global en euros est la somme du surcoût fixe et du coût des $n$ assemblages. Les coefficients gardent les valeurs de Q2 avant arrondi.

$$\boxed{C_1(n)=660+0{,}1845n}$$

$$\boxed{C_2(n)=\frac{347}{3\,000}n}$$

$$\boxed{C_3(n)=6\,000+\frac{11}{240}n}$$

### Q4

#### Solution

Sur le DR2, placer pour chaque droite l’ordonnée à l’origine et le point correspondant à 50 000 assemblages.

| Nombre de roues | S1 | S2 | S3 |
|---:|---:|---:|---:|
| 0 | 660 € | 0 € | 6 000 € |
| 50 000 | 9 885 € | 5 783,33 € | 8 291,67 € |
| 100 000 | 19 110 € | 11 566,67 € | 10 583,33 € |
| 150 000 | 28 335 € | 17 350 € | 12 875 € |

Tracé dans la fenêtre du DR2. Les chiffres désignent les solutions et l’astérisque signale deux tracés dans la même maille.

```text
Coût global (k€)
  14 |.                   .        1          .       22          .
13,5 |.                   .       1           .     22            .
  13 |.                   .      1            .    2             33
12,5 |.                   .     1             .  22          3333 .
  12 |.                   .    1              .22        3333     .
11,5 |.                   .  11              22     33333         .
  11 |.                   . 1               2 . 3333              .
10,5 |.                   .1              223333                  .
  10 |.                   1            3**33  .                   .
 9,5 |.                  1.        333*2      .                   .
   9 |.                 1 .   33333  2        .                   .
 8,5 |.                1  3333     22         .                   .
   8 |.               *333.      22           .                   .
 7,5 |.          3333*    .     2             .                   .
   7 |.      3333   1     .   22              .                   .
 6,5 |.  3333      1      . 22                .                   .
   6 |333         1       22                  .                   .
 5,5 |.         11       2.                   .                   .
   5 |.        1       22 .                   .                   .
 4,5 |.       1      22   .                   .                   .
   4 |.      1     22     .                   .                   .
 3,5 |.     1     2       .                   .                   .
   3 |.    1    22        .                   .                   .
 2,5 |.   1   22          .                   .                   .
   2 |.  1   2            .                   .                   .
 1,5 |. 1  22             .                   .                   .
   1 |.1 22               .                   .                   .
 0,5 |122                 .                   .                   .
   0 |2                   .                   .                   .
     ++-------------------+-------------------+-------------------+
      0                  50 000             100 000            150 000
                                  Nombre de roues assemblées
```

### Q5

#### Solution

Les seuils sont les abscisses des intersections des droites. Face à S1,

$$n_{3/1}=\frac{6\,000-660}{0{,}1845-\frac{11}{240}}$$

$$n_{3/1}\simeq 38\,509{,}62.$$

Face à S2,

$$n_{3/2}=\frac{6\,000}{\frac{347}{3\,000}-\frac{11}{240}}$$

$$n_{3/2}\simeq 85\,918{,}85.$$

**S3 devient moins chère que S1 à partir de 38 510 roues et moins chère que S2 à partir de 85 919 roues.** S2 coûte moins cher que S1 pour tout volume positif ou nul, car son coût fixe et son coût unitaire sont inférieurs. À 50 000 assemblages, S2 vaut 5 783,33 €, contre 8 291,67 € pour S3 et 9 885 € pour S1. **Retenir S2 pour la série annuelle.** Sur les séries renouvelées, S3 devient la moins chère dès 85 919 assemblages cumulés pour une même modification du moule. Sur les 500 000 imprimantes du programme à dix ans (DT10), S3 coûte 28 916,67 €, contre 57 833,33 € pour S2 et 92 910 € pour S1 : sur toute la série, S3 serait donc la moins chère. L’entreprise retient pourtant S2, car son délai de retour impose une solution sans modification de moule (Q6).

### Q6

#### Solution

Face à S2, les économies d’assemblage de S3 à la cadence annuelle de 50 000 roues valent

$$G_{\mathrm{an}}=50\,000\left(\frac{347}{3\,000}-\frac{11}{240}\right)$$

$$G_{\mathrm{an}}\simeq 3\,491{,}67\ \text{euros par an}.$$

En supposant la production régulière, le délai de retour sur la modification du moule est

$$T_{\mathrm{retour}}=\frac{6\,000}{G_{\mathrm{an}}}$$

$$T_{\mathrm{retour}}\simeq 1{,}72\ \text{an}.$$

**S2 est la moins chère la première année et son surcoût fixe est nul.** La modification du moule pour S3 dépasse le délai imposé d’un an.

## Activité 3 — Définir l’association Produit – Matériau – Procédé pour la fonction « Clipsage des roues dentées »

### Q7

#### Solution

Tracer la verticale de module d’Young à $2\ \mathrm{GPa}$ sur le premier graphe du DR3. Conserver à droite de cette limite les nuances dont la limite élastique $R_e$ atteint au moins la contrainte maximale de von Mises du DT4. Le seuil de $R_e$ dépend de chaque matériau.

| Famille | Contrainte maximale | Résultat du filtre mécanique |
|---|---:|---|
| POM | 60 MPa | Admissible pour les nuances de limite élastique d’au moins 60 MPa dans la plage 44–68 MPa |
| ABS | 48 MPa | Admissible pour les nuances de limite élastique d’au moins 48 MPa dans la plage 27–51 MPa et de module suffisant |
| PA | 64 MPa | Admissible, limite élastique de 138–140 MPa et module suffisant |
| PC | 59 MPa | Admissible, limite élastique de 64–76 MPa et module suffisant |
| PET | 74 MPa | Éliminé, sa limite élastique atteint au plus 55 MPa |
| PP | 21 MPa | Éliminé, son module d’Young est inférieur à 2 GPa |

Tracer ensuite la verticale à 6 €/kg et l’horizontale à $0{,}5\,\%$ d’absorption d’eau à 24 h. Le POM se trouve dans la zone admissible, le PC dépasse le prix et le PA dépasse le prix ainsi que le plafond d’absorption. Une frange de la bulle ABS satisfait les deux seuils. Les graphes par famille laissent à vérifier qu’une même nuance d’ABS passe aussi le premier filtre.

Sur le troisième graphe, le domaine POM se situe autour de 15 MJ/kg de mise en forme et de 4 kg de CO₂ par kilogramme de matière. Le domaine ABS est autour de 19 MJ/kg et légèrement plus haut en empreinte carbone. **Retenir un POM injectable de module au moins égal à 2 GPa et de limite élastique d’au moins 60 MPa, avec une marge pour le clipsage.**

## Activité 4 — Vérifier la validité du guidage en rotation du tambour du poste de retournement (Flip) avec le procédé retenu

### Q8

#### Solution

Sur la coupe A–A, orienter $J$ vers la droite, de la face de butée du palier gauche à la face gauche du tambour. Le tambour est représenté en butée à droite.

Depuis l’origine du jeu, rejoindre la référence du châssis à gauche par $J_{2a}$, orientée vers la gauche. Porter $J_0$ vers la droite jusqu’à la référence opposée.

Revenir vers la gauche par $J_{2b}$ jusqu’à la face droite du tambour. Fermer la chaîne par $J_1$ vers la gauche, jusqu’à l’extrémité du jeu.

```text
Côté gauche                                        Côté droit
Châssis    Palier 2a   Tambour                 Tambour      Châssis
   ●           ●          ●                       ●            ●
   |←─ J2a ────|                                  |←─ J2b ─────|
   |───────────────────── J0 ─────────────────────────────────→|
               |── J ────→|←────────── J1 ────────|
```

$$\boxed{J=J_0-J_1-J_{2a}-J_{2b}}$$

La cote fonctionnelle de chaque palier est la distance axiale de sa face de référence côté châssis à l’épaulement au pied du tourillon. Elle vaut 5,55 mm au DT7.

### Q9

#### Solution

Le DT6 donne les écarts de la classe réduite suivants.

| Cote | Nominal | Écart symétrique | Minimum | Maximum |
|---|---:|---:|---:|---:|
| $J_0$ | 104,70 mm | ± 0,41 mm | 104,29 mm | 105,11 mm |
| $J_1$ | 93,20 mm | ± 0,41 mm | 92,79 mm | 93,61 mm |
| $J_{2a}$ ou $J_{2b}$ | 5,55 mm | ± 0,10 mm | 5,45 mm | 5,65 mm |

$$J_{\mathrm{nom}}=104{,}70-93{,}20-2(5{,}55)$$

$$J_{\mathrm{nom}}=0{,}40\ \mathrm{mm}.$$

$$J_{\min}=J_{0,\min}-J_{1,\max}-J_{2a,\max}-J_{2b,\max}$$

$$J_{\min}=104{,}29-93{,}61-2(5{,}65)$$

$$\boxed{J_{\min}=-0{,}62\ \mathrm{mm}}$$

$$J_{\max}=J_{0,\max}-J_{1,\min}-J_{2a,\min}-J_{2b,\min}$$

$$J_{\max}=105{,}11-92{,}79-2(5{,}45)$$

$$\boxed{J_{\max}=1{,}42\ \mathrm{mm}}$$

### Q10

#### Solution

La plage imposée est $[0{,}20\,;0{,}80]\ \mathrm{mm}$. Le jeu minimal calculé est négatif, ce qui correspond à une interférence axiale pouvant serrer le tambour. Le jeu maximal dépasse 0,80 mm, ce qui autorise un débattement trop grand. **La classe réduite ne garantit pas la conformité du guidage en rotation.**

## Activité 5 — Industrialiser la production d’un palier de guidage du poste de retournement (Flip)

### Q11

#### Solution

Le seuil choisi au DT8 débouche sur une zone de la collerette qui participe aux appuis de montage du DT7. Un vestige saillant à cet endroit peut empêcher l’appui du palier sur le châssis ou gêner sa rotation lors du verrouillage. **Ménager une zone en retrait au bord de la collerette et y faire déboucher le seuil.** La trace de séparation doit rester sous le plan des appuis préservés. Le dégagement s’ouvre vers le bord et se démoule axialement.

```text
                         Plan des appuis du palier
                   ───────────────────────────────────
Face conservée     ──────────┐                 ┌──────
                             └── • ────────────┘
                                 ↑
                Seuil et vestige sous le plan des appuis
```

### Q12

#### Solution

**a)** Sur le DT8 les surépaisseurs se concentrent en particulier aux trois ergots de baïonnette. Ces zones refroidissent le plus lentement, jusqu’à environ 12,2 s pour atteindre la température d’éjection. Le retrait local peut provoquer **des retassures aux ergots et des déformations par retrait différentiel**. La prévision classe 5,29 % de la pièce en qualité moyenne, notamment au niveau des ergots.

**b)** Sur le DR4, creuser chacun des trois ergots du côté libre en laissant une peau continue aux surfaces d’appui et de verrouillage. Donner aux évidements une ouverture axiale et des dépouilles. Une nervure amincie et raccordée peut relier la peau au voile du palier là où la rigidité l’exige. Conserver le diamètre du tourillon, le centrage et les portées de la baïonnette. Le croquis en coupe d’un ergot est à reporter sur les trois positions.

```text
       Face fonctionnelle conservée
       ┌──────────────────────┐
       │     peau d’appui     │
       │  ┌──────┬─────────┐  │
       │  │      │ nervure │  │
          ↓       Évidement ouvert du côté libre
          Retrait du noyau suivant l’axe du palier
```

### Q13

#### Solution

**Ajouter deux ailettes diamétralement opposées sur la face accessible, côté languette du capteur.** Les disposer dans les secteurs libres, à distance de l’axe pour permettre un effort tangentiel confortable. Les garder en retrait des appuis, de la trajectoire des ergots et du circuit imprimé. Les dessiner comme deux voiles radiaux axiaux, dépouillés et raccordés au palier par des congés et de fins goussets afin de reprendre l’effort sans créer de masse épaisse.

```text
Vue axiale de principe, côté accessible

                   ailette
                     ║        ← effort de la main
          ┌──────────╫──────────┐
          │       axe ●         │   Laisser libre le secteur
          │                     │   de la languette du capteur
          └──────────╫──────────┘
                     ║        → effort de la main
                   ailette
```

### Q14

#### Solution

**Convention de coloriage du DR5** — bleu pour la partie fixe PF à gauche de la coupe, rouge pour la partie mobile PM à droite, côté tourillon. Le déplacement d’ouverture est axial, perpendiculaire au plan de joint indiqué.

| Couleur | Surfaces à repérer sur les deux vues 3D |
|---|---|
| Bleu (PF) | Dos de la collerette et surfaces de sa tranche jusqu’au joint, fond et flancs des logements ouverts côté clip, faces de la languette accessibles depuis ce côté. Les faces arrière des ergots visibles à travers les échancrures sont aussi moulées depuis ce côté. |
| Rouge (PM) | Face de la collerette tournée vers le tourillon, surfaces du bossage et des ergots accessibles depuis l’avant, face d’extrémité et extérieur du tourillon. L’alésage axial et la face de retenue du crochet sont formés par des broches de PM, celle du crochet passant par la lumière rectangulaire. |

Reporter la même couleur sur une surface visible dans les deux vues. Au voisinage des échancrures, attribuer la face selon le côté d’accès de l’acier suivant l’axe d’ouverture.

### Q15

#### Solution

En coupe A–A du DR5, reprendre **PF en bleu côté languette et PM en rouge côté tourillon**. Du côté fixe, une empreinte et ses reliefs axiaux forment l’arrière du palier. Du côté mobile, une broche axiale forme l’alésage de diamètre 4 mm et une broche rectangulaire traverse la lumière pour former le retour du crochet. Placer les éjecteurs dans PM, répartis autour de l’axe, en appui sur des plages du voile aptes à reprendre l’effort d’éjection, hors des surfaces fonctionnelles. La pièce reste du côté mobile à l’ouverture grâce au serrage sur la broche centrale.

Sur l’axe inférieur repéré au DR5, tracer la carotte conique dans PF, grande section vers le plan de joint, et l’arrache-carotte dans PM dans son prolongement. Tracer le canal au plan de joint jusqu’au **seuil capillaire au plan de joint** qui débouche dans le dégagement de Q11. Répéter la branche pour les quatre empreintes de la grappe.

```text
Coupe de principe, une branche représentée

                PF (bleu)          │          PM (rouge) → ouverture
      Empreinte côté languette     │     Empreinte côté tourillon
                                   │
              Crochet et palier ←─┼── broche de crochet via la lumière
              Alésage Ø4          ─┼── broche centrale
              Voile du palier     ←┼── éjecteurs dans PM
                          Seuil  ←─┤
                                   │ canal au plan de joint
          Buse → carotte conique ──┼── arrache-carotte dans PM
                                   │
                               Plan de joint
```

À l’ouverture, l’arrache-carotte maintient la carotte du côté mobile. L’action des éjecteurs dégage ensuite les pièces et le système d’alimentation.

## Activité 6 — Valider le choix du moyen de production

### Q16

#### Solution

Pour quatre pièces identiques, de volume unitaire $V_p$, on calcule

$$V=4V_p.$$

$$S=4\frac{\pi}{4}\left(D_{\mathrm{ext}}^2-D_{\mathrm{int}}^2\right).$$

| Grandeur du DR6 | Calcul | Résultat |
|---|---|---:|
| Volume des quatre pièces $V$ | $4\times1{,}73\ \mathrm{cm^3}$ | 6,92 cm³ |
| Volume d’alimentation | $0{,}25V$ | 1,73 cm³ |
| **Volume de la moulée $V_{\mathrm{tm}}$** | $1{,}25V$ | **8,65 cm³** |
| Surface projetée des quatre pièces $S$ | $\pi(27^2-4^2)\ \mathrm{mm^2}$ | 2 239,96 mm² |
| Surface d’alimentation | $0{,}20S$ | 447,99 mm² |
| **Surface totale $S_t$** | $1{,}20S$ | **2 687,95 mm²** |

La force de fermeture minimale correspond à une pression estimée à $p=85\ \mathrm{MPa}$, soit $85\ \mathrm{N/mm^2}$ (DT10).

$$F_{\mathrm{fm}}=pS_t$$

$$F_{\mathrm{fm}}\simeq 85\times2\,687{,}95\ \mathrm{N}$$

$$\boxed{F_{\mathrm{fm}}\simeq 228{,}5\ \mathrm{kN}}$$

### Q17

#### Solution

| Critère | Besoin pour quatre pièces | Capacité de l’Arburg 220S |
|---|---:|---:|
| Force de fermeture | 228,5 kN | 250 kN |
| Volume de matière par moulée | 8,65 cm³ | 54 cm³ théoriques |
| Pression d’injection en service | 85 MPa, soit 850 bar | 1 250 bar |

**La presse satisfait les trois critères du dimensionnement demandé.** La force de fermeture disponible dépasse la force estimée d’environ 21,5 kN.

## Activité 7 — Estimer les coûts de production

### Q18

#### Solution

La série de 500 000 imprimantes exige deux paliers par imprimante et une moulée livre quatre paliers. Le cycle complet du DT11 dure 14 s. En comptant les pièces et l’alimentation dans la masse de grappe, celle-ci vaut $1{,}25$ fois la masse des quatre pièces.

| Donnée du DR6 | Calcul ou lecture | Valeur |
|---|---|---:|
| Investissement $I_o$ | DT10 | 14 300 € |
| Entretien $E$ | DT10 | 1 500 € |
| Nombre total de fermetures $N$ | $500\,000\times2/4$ | **250 000** |
| Frais de lancement $F_{\mathrm{la}}$ | DT10 | 150 € |
| Fermetures par lancement $N_l$ | DT10 | 10 000 |
| Temps de cycle ramené à un palier $t$ | $14/4$ | **3,50 s** |
| Taux horaire $T_H$ | DT10 | 30 €/h |
| Masse des quatre pièces seules | $4\times2{,}45\ \mathrm{g}$ | 0,00980 kg |
| Masse de grappe, alimentation comprise | $1{,}25\times0{,}00980\ \mathrm{kg}$ | **0,01225 kg** |
| Prix matière | $6\,000/1\,000$ | **6 €/kg** |
| Coût matière par palier $C_m$ | $0{,}01225\times6/4$ | **0,018375 €** |

### Q19

#### Solution

L’investissement, l’entretien et les frais de lancement se répartissent sur quatre paliers par fermeture. Avec $t$ exprimé en secondes par palier et $T_H$ en euros par heure, on obtient

$$C=\frac{I_o+E}{4N}+\frac{F_{\mathrm{la}}}{4N_l}+\frac{tT_H}{3\,600}+C_m$$

$$C=\frac{14\,300+1\,500}{1\,000\,000}+\frac{150}{40\,000}+\frac{3{,}50\times30}{3\,600}+0{,}018375$$

$$\boxed{C\simeq 0{,}0671\ \text{euro par palier}}$$

L’application littérale de la formule imprimée du DT10 avec $N$ et $N_l$ en fermetures donnerait 0,1257 €. Elle impute à chaque palier les frais fixes et de lancement d’une moulée entière. **Le prix de revient estimé par palier est inférieur au plafond de 0,20 €.**

## Bilan

Pour 50 000 roues à assembler, le rivet sapin S2 est la solution la moins coûteuse. Le POM satisfaisant les seuils mécaniques est retenu pour les roues clipsées. La dispersion des cotes du Flip dépasse la plage de jeu admissible. Le dimensionnement de la moulée valide les trois critères de choix de la presse et l’estimation du prix de revient du palier respecte le plafond fixé.
