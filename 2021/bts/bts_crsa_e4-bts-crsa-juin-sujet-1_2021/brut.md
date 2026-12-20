# BTS CRSA — e4 bts crsa juin sujet 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/dd4be4bc1d4491475008854053201c98a2908d0e#diff-3ad6f402bcf23933d48694a282585136d0f69703442f8fe849aeda8ba0aeb43b) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système automatique (4 h 30, coefficient 3) porte sur une assembleuse de trappes de visite pour combles. Les quatre parties traitent des procédés d’assemblage, de la cadence de trois processus, de la manutention au poste de préparation des rehausses, puis du dimensionnement et de la sécurité de l’assemblage et de la palettisation. La production visée est d’au moins 23 275 trappes par an.

## Partie 1 — Procédés d’assemblages

### Q1

#### Solution

Dans le document réponse 1, « Oui » indique la présence de la propriété ou du phénomène nommé dans la colonne. La comparaison porte sur des dispositifs usuels, avec fixation mécanique apparente et dépôt de colle entre les pièces.

| Procédé | Dispositif d’assemblage visible | Étanchéité à l’air | Projection | Perforation ou piqûre | Risque chimique |
|---|---|---|---|---|---|
| Agrafage | Oui | Non | Oui | Oui | Non |
| Clouage | Oui | Non | Oui | Oui | Non |
| Collage par cordon continu | Non | Oui | Non | Non | Oui |
| Vissage | Oui | Non | Non | Oui | Non |

Les agrafes, les clous et les vis réalisent des fixations ponctuelles. L’agrafage et le clouage peuvent projeter un élément pointu. Au vissage, la pointe de la vis ou l’embout peut blesser. Le cordon continu masque la colle dans le joint et obture le passage d’air. Son application expose au produit de collage.

### Q2

#### Solution

**Coller la rehausse sur le couvre-joint par un cordon continu.** Le cordon se trouve entre les deux pièces et assure l’étanchéité de leur jonction. Le couvre-joint de 5 mm conserve une face apparente sans tête de fixation. Le maintien en pression réalise le contact sur les quatre côtés pendant le collage.

## Partie 2 — Processus de fabrication

### Q3

#### Solution

Sur le document réponse 1, de haut en bas dans la colonne gauche, puis dans la colonne droite, inscrire la séquence suivante.

1. **T1** — Positionner les éléments de rehausse.
2. **T2** — Assembler les éléments de rehausse par agrafage.
3. **T6** — Positionner le couvre-joint à assembler à la rehausse.
4. **T4** — Transférer la rehausse de Z1 vers Z2.
5. **T9** — Assembler la rehausse et le couvre-joint.
6. **T7** — Transférer le cadre de Z2 vers Z3.
7. **T8** — Déposer le fond dans le cadre.
8. **T5** — Assembler l’isolant sur le fond.
9. **T3** — Palettiser la trappe de visite.

Le couvre-joint est prêt à recevoir la rehausse à son arrivée en Z2.

### Q4

#### Solution

Avec $t_i$ la durée de la tâche Ti, les neuf tâches successives donnent

$$
T_{\mathrm{cy1}}=\sum_{i=1}^{9}t_i
$$

$$
T_{\mathrm{cy1}}=(30+40+40+8+20+10+10+10+50)\,\mathrm{s}
$$

$$
\boxed{T_{\mathrm{cy1}}=218\,\mathrm{s}}
$$

### Q5

#### Solution

Le temps de production annuel planifié est

$$
T_a=47\times 35\times 3\,600\,\mathrm{s}
$$

$$
T_a=5\,922\,000\,\mathrm{s}
$$

On compte des trappes entières avec le taux de rendement synthétique $\mathrm{TRS}$.

$$
N_1=\left\lfloor\frac{\mathrm{TRS}\,T_a}{T_{\mathrm{cy1}}}\right\rfloor
$$

$$
N_1=\left\lfloor\frac{0{,}82\times5\,922\,000}{218}\right\rfloor
$$

$$
\boxed{N_1=22\,275}
$$

**Il manque 1 000 trappes par an pour atteindre l’objectif de 23 275.**

### Q6

#### Solution

Sur le chronogramme du document ressource 1, la séquence T1, T2 en Z1 se déroule en même temps que T8, T5, T3 en Z3. Ces deux séquences durent chacune 70 s. On lit ensuite successivement T6, T4, T9 et T7 avant le début de la T1 suivante.

$$
T_{\mathrm{cy2}}=\max(t_1+t_2,\,t_8+t_5+t_3)+t_6+t_4+t_9+t_7
$$

$$
T_{\mathrm{cy2}}=(70+10+8+50+10)\,\mathrm{s}
$$

$$
\boxed{T_{\mathrm{cy2}}=148\,\mathrm{s}}
$$

### Q7

#### Solution

$$
N_2=\left\lfloor\frac{\mathrm{TRS}\,T_a}{T_{\mathrm{cy2}}}\right\rfloor
$$

$$
N_2=\left\lfloor\frac{0{,}82\times5\,922\,000}{148}\right\rfloor
$$

$$
\boxed{N_2=32\,811}
$$

**La production annuelle dépasse l’objectif de 9 536 trappes.**

### Q8

#### Solution

De 0 à 30 s, **T1 se déroule en même temps que T8 (0 à 10 s), puis T5 (10 à 30 s)**. Ces tâches sont manuelles et se font sur deux postes. Deux opérateurs sont donc nécessaires au minimum. Comme l’opérateur 1 réalise T1, l’opérateur 2 doit réaliser T8 et T5. Les deux opérateurs sont disponibles pour T3 de 30 à 70 s et pour T6 de 70 à 80 s. Chacune de ces deux affectations est libre.

| Solution | Opérateur 1 | Opérateur 2 |
|---|---|---|
| 1 | T1 | T8, T5, T3, T6 |
| 2 | T1, T3 | T8, T5, T6 |
| 3 | T1, T6 | T8, T5, T3 |
| 4 | T1, T3, T6 | T8, T5 |

La solution 3 fixe l’opérateur 1 en Z1 et Z2 et l’opérateur 2 en Z3, comme le prévoit le processus suivant.

### Q9

#### Solution

Sur la ligne T1 du Gantt du document réponse 3, tracer une flèche du début de A au début de A + 1. La flèche couvre 15 petites cases de 5 s. La zone Z1 est libérée après T1, T2 et T41.

$$
T_{\mathrm{cy3}}=t_1+t_2+t_{41}
$$

$$
\boxed{T_{\mathrm{cy3}}=75\,\mathrm{s}}
$$

### Q10

#### Solution

Sur le Gantt, suivre la rehausse A jusqu’en ZT, puis le cadre et la trappe jusqu’à la palettisation. Pour entrer en Z2 par T42, A attend que son couvre-joint soit positionné par T6. Les créneaux à noircir sont les suivants, avec l’origine au début de T1 de A.

| Tâche pour A | Début (s) | Fin (s) |
|---|---:|---:|
| T1, déjà noircie | 0 | 30 |
| T2, déjà noircie | 30 | 70 |
| T41 | 70 | 75 |
| T6 | 105 | 115 |
| T42 | 115 | 120 |
| T9 | 120 | 170 |
| T7 | 170 | 180 |
| T8 | 180 | 190 |
| T5 | 190 | 210 |
| T3 | 210 | 250 |

La grille s’arrête à 240 s. Noircir le créneau visible de T3 de 210 à 240 s et prolonger sa lecture de 10 s puisque T3 dure 40 s. **En suivant le planning fourni, la trappe A est palettisée 250 s après le lancement de sa fabrication.** Le diagramme du document ressource 2 subordonne aussi T7 à la fin du T3 de la trappe précédente, qui occupe 135 à 175 s sur le tracé. T7 de A, placé à 170 s, devance donc cette fin de 5 s : une lecture stricte décale T7 à 175 s et donne 255 s. Dans un démarrage à vide replanifié, avec T6 réalisée pendant T2 et les zones aval disponibles, T42 pourrait démarrer dès 75 s et T3 finir à 210 s.

### Q11

#### Solution

À volumes vendus égaux aux volumes indiqués dans l’énoncé, la marge annuelle $M_i$ est le produit du nombre $N_i$ de trappes par la marge unitaire $m_u$ de 7,69 € HT.

$$
M_i=N_i\,m_u
$$

$$
\boxed{M_2=252\,316{,}59\,\text{€ HT}}
$$

$$
\boxed{M_3=497\,904{,}43\,\text{€ HT}}
$$

$$
\Delta M=M_3-M_2
$$

$$
\boxed{\Delta M=245\,587{,}84\,\text{€ HT par an}}
$$

## Partie 3 — Ergonomie du poste d’assemblage des rehausses

### Q12

#### Solution

Pour une planche d’aggloméré de longueur $L$, de hauteur $h$ et d’épaisseur $e$, la masse vaut

$$
m=\rho_{\mathrm{agglo}}Lhe
$$

Avec $h=0{,}500\,\mathrm{m}$, $e=0{,}015\,\mathrm{m}$ et $\rho_{\mathrm{agglo}}=600\,\mathrm{kg\,m^{-3}}$, les résultats sont

$$
m_{550}=600\times0{,}550\times0{,}500\times0{,}015\,\mathrm{kg}
$$

$$
\boxed{m_{550}=2{,}475\,\mathrm{kg}}
$$

$$
m_{420}=600\times0{,}420\times0{,}500\times0{,}015\,\mathrm{kg}
$$

$$
\boxed{m_{420}=1{,}890\,\mathrm{kg}}
$$

Chaque trappe nécessite deux éléments de chaque longueur. La masse totale soulevée en une journée est

$$
M_{\mathrm{jour}}=275(2m_{550}+2m_{420})
$$

$$
\boxed{M_{\mathrm{jour}}=2\,400{,}75\,\mathrm{kg}}
$$

À hauteur de tête et à bout de bras, le document ressource 3 donne 5 kg pour les hommes et 3 kg pour les femmes. Les deux planches sont sous ces limites. Sur l’abaque de tonnage journalier, le point à 2,40 t/j et 2,475 kg par prise appartient à la zone acceptable pour les femmes et pour les hommes. Le point correspondant à la planche courte est également dans les zones acceptables. **Les deux critères du document ressource 3 sont satisfaits.**

## Partie 4 — Procédés d’assemblages et palettisation

### Q13

#### Solution

Pour une hauteur $H$ et $n$ agrafes, la distance entre les centres des deux agrafes extrêmes vaut $H-2DA$. Il y a $n-1$ intervalles entre ces centres.

$$
EA=\frac{H-2DA}{n-1}
$$

| Hauteur de rehausse (mm) | $DA$ (mm) | $EA$ (mm) | Nombre d’agrafes |
|---:|---:|---:|---:|
| 200 | 20 | 160 | 2 |
| 300 | 20 | 130 | 3 |
| 400 | 20 | 180 | 3 |
| 500 | 20 | $460/3\approx153{,}33$ | 4 |

La position du centre de l’agrafe de rang $k$, mesurée depuis le bas, est

$$
z_k=DA+(k-1)EA
$$

| Hauteur de rehausse (mm) | 1re agrafe (mm) | 2e agrafe (mm) | 3e agrafe (mm) | 4e agrafe (mm) |
|---:|---:|---:|---:|---:|
| 200 | 20 | 180 | — | — |
| 300 | 20 | 150 | 280 | — |
| 400 | 20 | 200 | 380 | — |
| 500 | 20 | 173,33 | 326,67 | 480 |

### Q14

#### Solution

Les hauteurs d’agrafage différentes à couvrir sont 20, 150, 173,33, 180, 200, 280, 326,67, 380 et 480 mm, en arrondissant les valeurs fractionnaires. La position 20 mm est commune aux quatre formats. Il faut donc **neuf agrafeuses fixes par angle**.

Parmi les écarts successifs des positions triées, le plus petit sépare la deuxième agrafe du format 500 mm de la deuxième du format 200 mm.

$$
d_{\min}=\left(180-\left(20+\frac{460}{3}\right)\right)\,\mathrm{mm}
$$

$$
\boxed{d_{\min}\approx6{,}67\,\mathrm{mm}}
$$

La plus petite des trois dimensions de l’agrafeuse vaut 70 mm. Les corps des agrafeuses fixes, alignées sur le même angle, se gêneraient à un tel écart. **La solution 1 est écartée.**

### Q15

#### Solution

En notant $p_a$, $p_d$, $p_r$ et $p_x$ les prix unitaires de l’agrafeuse, du distributeur, du réglage manuel et de l’axe numérique, les coûts sont

$$
C_2=16p_a+4p_d+4p_r
$$

$$
C_2=(16\times570+4\times85+4\times350)\,\text{€ HT}
$$

$$
\boxed{C_2=10\,860\,\text{€ HT}}
$$

$$
C_3=4p_a+p_d+p_x
$$

$$
C_3=(4\times570+85+2\,530)\,\text{€ HT}
$$

$$
\boxed{C_3=4\,895\,\text{€ HT}}
$$

**Retenir la solution 3, qui économise 5 965 € HT sur les composants et positionne simultanément les quatre agrafeuses.**

### Q16

#### Solution

La surface de collage est la somme des quatre surfaces d’appui au bas des planches, chacune de largeur égale à l’épaisseur $e$ de l’aggloméré.

$$
S=2e(L_{\mathrm{long}}+L_{\mathrm{court}})
$$

$$
S=2\times15\times(550+420)\,\mathrm{mm^2}
$$

$$
\boxed{S=0{,}0291\,\mathrm{m^2}}
$$

La pression nominale $p$ de $1\,000\,\mathrm{daN\,m^{-2}}$ vaut $10\,000\,\mathrm{N\,m^{-2}}$. L’effort de pressage est

$$
F=pS
$$

$$
\boxed{F_{\mathrm{nom}}=291\,\mathrm{N}}
$$

La tolérance de 5 % donne un effort compris entre 276,45 N et 305,55 N. La pression moyenne nominale sur le joint vaut $1\,\mathrm{N\,cm^{-2}}$. Même au bas de la tolérance, l’effort dépasse 75 N. **Le pressage en Z2 présente un risque d’écrasement.**

### Q17

#### Solution

L’énergie cinétique en translation horizontale vaut

$$
E_c=\frac12 mv^2
$$

$$
E_c=\frac12\times36\times0{,}5^2\,\mathrm{J}
$$

$$
\boxed{E_c=4{,}5\,\mathrm{J}}
$$

Cette énergie dépasse le seuil de 4 J donné par l’énoncé. **Le déplacement horizontal présente un risque de choc, notamment à l’approche de Z2.**

### Q18

#### Solution

Cocher les cases suivantes, en comptant le choc horizontal dans la ligne « Transfert », y compris à l’arrivée en Z2.

| Zone ou phase | Écrasement | Choc | Projection | Coupure | Happement |
|---|:---:|:---:|:---:|:---:|:---:|
| ZT | × | | | | |
| Transfert de ZT vers Z2 | | × | | | |
| Z2 | × | | | | |

En ZT, une main peut être prise entre le préhenseur descendant et la rehausse au moment de la prise. En transfert, l’énergie de translation dépasse le seuil de choc. En Z2, la descente et le pressage créent un point d’écrasement. La présence d’un point de coincement pendant la translation ou d’un élément susceptible de happer dépend de l’implantation et du détail du préhenseur.

### Q19

#### Solution

La page 5 impose un jeu de $20^{+1}_{0}\,\mathrm{mm}$ entre deux rehausses voisines. On compare ce jeu à l’encombrement latéral du préhenseur lorsqu’il se trouve entre deux trappes.

| Solution du document ressource 5 | Avantages | Inconvénients pour la palettisation |
|---|---|---|
| **S1 — Ventouse(s)** | Une seule face extérieure suffit pour la prise. | Encombrement de 125 mm du côté saisi, incompatible avec le passage entre trappes. La tenue dépend de l’état de surface et du maintien du vide. |
| **S2 — Pincement par pince** | Prise par le haut d’une paroi. L’encombrement extérieur de 14 mm tient dans le jeu. | Une seule planche porte la trappe sur le schéma. La prise est excentrée et sollicite les angles. |
| **S3 — Pince par l’extérieur** | Prise centrée sur deux parois. Les 18 mm par côté tiennent dans le jeu nominal. | Marge nominale de 2 mm du côté d’une trappe voisine. Vérifier le passage des mors ouverts et l’effort appliqué au cadre. |
| **S4 — Pince par l’intérieur** | Prise par le haut, entièrement entre les parois de rehausse. Le jeu extérieur reste disponible. | La pression des mors tend à écarter les parois. Le dégagement au-dessus de l’isolant est à contrôler. |
| **S5 — Pincement par vérins à l’extérieur** | Deux parois pincées localement, avec une prise répartie. | Les vérins dépassent de 90 mm sur les côtés et ne passent pas dans le jeu entre trappes. |
| **S6 — Pincement par vérins à l’intérieur** | Deux parois pincées localement. Le débord extérieur de 14 mm laisse 6 mm de marge nominale. | L’outil doit entrer au-dessus de l’isolant. Les mors et leur course doivent être adaptés au cadre. |

### Q20

#### Solution

Sur la vue de dessus du document réponse 5, les grandes planches portent les faces 1/5 et 3/7. Les petites planches portent les faces 2/6 et 4/8. Les pattes des agrafes traversent les grandes planches vers les extrémités des petites. Les contacts s’analysent ainsi.

| Solution | Surfaces de prise et effet du serrage |
|---|---|
| **S1** | **Aucune.** La ventouse agit sur une seule face, sans réaction opposée. Sur 1 ou 3, elle tire la grande planche dans l’axe des pattes (arrachement). Sur 2 ou 4, elle tire la petite planche transversalement (cisaillement). La prise sur une seule planche laisse aussi les angles transmettre le poids du reste de la trappe. |
| **S2** | Les deux faces d’une même planche. **Convient : 1 et 5 ou 3 et 7**, le serrage se faisant dans l’axe des pattes. Sur 2 et 6 ou 4 et 8, le serrage cisaille les agrafes, comme en S3. Le pincement est local, mais les angles restent sollicités par la prise excentrée. |
| **S3** | Prendre les faces **1 et 3** pour resserrer les grandes planches contre les chants des petites. Un serrage sur 2 et 4 solliciterait les agrafes en cisaillement. |
| **S4** | **Aucune.** Les faces 5 et 7 donnent un effort d’écartement qui favorise l’arrachement. Les faces 6 et 8 écartent les petites planches et sollicitent les pattes en cisaillement. |
| **S5** | Pincer simultanément les couples **1/5 et 3/7**. Un outil orienté et réglé pour les petites planches pince les couples **2/6 et 4/8**, qui cisaillent les agrafes. Le serrage se referme dans l’épaisseur de chaque planche. L’encombrement écarte S5. |
| **S6** | Les mêmes couples de faces qu’en S5. Les appuis extérieurs reprennent la poussée des vérins placés à l’intérieur, ce qui évite d’écarter les planches au serrage. |

**Retenir S6**, par exemple en pinçant simultanément les couples 1/5 et 3/7. Cette prise répartit la charge sur deux côtés et respecte le jeu de palettisation. S2 serre les mêmes faces, mais sur une seule planche avec une prise excentrée : elle est écartée. **S3 sur 1 et 3 est une autre possibilité** si le dégagement des mors et l’effort de serrage sont vérifiés. Pour ces deux solutions, la résistance des assemblages aux efforts de levage reste à vérifier.

### Q21

#### Solution

Chaque couche ajoute la hauteur de la rehausse $h_r$ et l’épaisseur du couvre-joint $e_c$. Le fond et l’isolant occupent l’intérieur de la rehausse. Avec la palette d’épaisseur $h_p$ posée au sol et $n$ couches, on obtient

$$
H=h_p+n(h_r+e_c)
$$

$$
H=\bigl(130+5(500+5)\bigr)\,\mathrm{mm}
$$

$$
\boxed{H=2\,655\,\mathrm{mm}}
$$

**Le chargement est sous la limite de transport de 3 000 mm.**

### Q22

#### Solution

Dans le plan du document réponse 6, $y=0$. À l’échelle 1/40, placer **A1 à 40 mm à droite de l’origine** (l’axe $X$ positif pointe à gauche) et **75 mm au-dessus du sol**. A1 est au-dessus de l’enveloppe sur la verticale d’abscisse $-1\,600\,\mathrm{mm}$. L’altitude maximale de l’enveloppe, $3\,021\,\mathrm{mm}$, est atteinte à une autre abscisse. **Le point de dépose demandé est hors de portée dans l’implantation donnée.**

On peut monter le robot sur un socle ou abaisser la palette pendant le chargement avec une table de hauteur réglable. Il faut vérifier que les points de prise et de dépose des couches hautes et basses et leurs trajectoires restent accessibles avec l’implantation modifiée.

### Q23

#### Solution

| Zone | Parois fixes | Accès des opérateurs |
|---|---|---|
| **Z1 — Agrafage** | **Parois pleines** pour contenir les projections. | **Porte pleine surveillée**. L’agrafage est autorisé porte fermée. L’ouverture donne accès au poste à l’arrêt sûr. |
| **Z2 — Dépose du couvre-joint et pressage** | **Parois grillagées**, avec mailles et recul évitant d’atteindre le transfert ou le pressage. | **Accès avec barrière immatérielle**. Le franchissement commande l’arrêt sûr avant que l’opérateur puisse atteindre les parties mobiles. |
| **Z3 — Robot et palettes** | **Parois grillagées** à distance de l’enveloppe dangereuse, avec protection des passages de convoyeurs. | **Porte grillagée avec interverrouillage**, condamnée tant que le robot présente un mouvement dangereux. L’accès pour l’échange de palettes se fait après l’arrêt sûr. |

Le réarmement est volontaire depuis l’extérieur après vérification que la zone est libre. La remise en place d’une protection ou la libération d’un faisceau laisse la machine à l’arrêt jusqu’à une commande de redémarrage.

## Bilan

Les cycles successifs sont de **218 s**, **148 s** et **75 s**. À TRS identique, les processus 2 et 3 atteignent la cible de production et le troisième augmente la marge annuelle de **245 587,84 € HT** si toutes les trappes sont vendues. L’axe numérique réduit le coût de l’agrafage et le préhenseur S6 tient dans le jeu nominal entre les trappes. Le transfert et le pressage imposent des protections. L’implantation du robot doit être revue pour atteindre le point de dépose de la couche supérieure.
