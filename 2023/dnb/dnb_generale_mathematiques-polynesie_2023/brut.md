# DNB Générale — Mathématiques — Polynésie 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70a69c05ae2e65825c9da71895fa08925c69dd5e#diff-016c262b84624feebdb84b916dcf5202301deb5d634b5d8d87040af7b9fb91e3) |

## Présentation du sujet

L’épreuve dure 2 heures et est notée sur 100 points. Elle comporte cinq exercices indépendants sur les fonctions et le calcul littéral, la géométrie d’un support de panneaux photovoltaïques, les probabilités, un programme de calcul et une piste de karting. La calculatrice conforme aux consignes est autorisée. Les repères Q1 à Q26 suivent l’ordre de l’énoncé, dont les numéros sont rappelés dans chaque exercice.

## Exercice 1 — Questionnaire à choix multiples (16 points)

### Q1

*Question 1.*

#### Solution

**Réponse B.** La droite est décroissante et coupe l’axe des ordonnées en $3$.

### Q2

*Question 2.*

#### Solution

**Réponse A.** Le point $C$ du graphique, d’abscisse $1$, a pour ordonnée $2$. L’image de $1$ est donc **2**.

### Q3

*Question 3.*

#### Solution

**Réponse C.** La formule à saisir est **`=-B1+1`**.

### Q4

*Question 4.*

#### Solution

**Réponse B.**

$$
\boxed{(3x-7)^2=9x^2-42x+49}
$$

## Exercice 2 — Support de panneaux photovoltaïques (22 points)

### Q5

*Question 1.a.*

#### Solution

Le triangle $HPS$ est rectangle en $P$. D’après le théorème de Pythagore,

$$
HS^2=PH^2+PS^2
$$

$$
HS=\sqrt{90^2+140^2}\ \mathrm{cm}
$$

La longueur obtenue est d’environ $166{,}433\ \mathrm{cm}$. **Au millimètre près, $HS$ mesure $166{,}4\ \mathrm{cm}$.**

### Q6

*Question 1.b.*

#### Solution

La longueur minimale conseillée est

$$
\frac{95}{100}\times 1\,700\ \mathrm{mm}=1\,615\ \mathrm{mm}
$$

$HS$ mesure environ $1\,664\ \mathrm{mm}$, ce qui dépasse $1\,615\ \mathrm{mm}$. **Le support est conforme au conseil du fabricant.**

### Q7

*Question 2.*

#### Solution

Dans le triangle $HPS$ rectangle en $P$, les côtés opposé et adjacent à $\widehat{HSP}$ sont respectivement $[PH]$ et $[PS]$. On a donc

$$
\tan(\widehat{HSP})=\frac{PH}{PS}
$$

À la calculatrice, en mode degrés, l’angle mesure environ **$32{,}7^\circ$**. Il est compris entre $30^\circ$ et $35^\circ$. **L’inclinaison convient au fonctionnement optimal.**

### Q8

*Question 3.*

#### Solution

Les points $U$ et $T$ appartiennent respectivement à $[SH]$ et $[SP]$. Les droites $(UT)$ et $(PH)$ sont toutes deux perpendiculaires à $(PS)$, donc parallèles. D’après le théorème de Thalès dans le triangle $SPH$,

$$
\frac{ST}{SP}=\frac{UT}{PH}
$$

$$
ST=\frac{50\times 140}{90}\ \mathrm{cm}
$$

**Au millimètre près, $ST$ mesure $77{,}8\ \mathrm{cm}$.**

### Q9

*Question 4.*

#### Solution

Une équerre nécessite les trois côtés du triangle et une barre de renfort.

$$
L_{\text{équerre}}=PH+PS+HS+UT
$$

Les valeurs numériques sont exprimées en mètres dans les deux calculs suivants.

$$
L_{\text{équerre}}=0{,}90+1{,}40+\frac{\sqrt{27\,700}}{100}+0{,}50
$$

Elle vaut environ $4{,}464\ \mathrm{m}$. Avec les trois barres latérales, la longueur totale de tube nécessaire est

$$
L_{\text{total}}=3L_{\text{équerre}}+3\times 4
$$

Il faut donc environ $25{,}39\ \mathrm{m}$, alors que cinq tubes ne fournissent que $22{,}5\ \mathrm{m}$. Il en faut au moins six. Six suffisent en découpant chaque équerre dans un tube et chaque barre latérale de $4\ \mathrm{m}$ dans un autre tube.

$$
\boxed{6\times 37\ \text{€}=222\ \text{€}}
$$

## Exercice 3 — Probabilités de gain (18 points)

### Q10

*Partie A, question 1.*

#### Solution

Les cinq boules ont la même probabilité d’être tirées et deux portent la lettre G. La probabilité de gagner au jeu 1 est donc **$\dfrac{2}{5}$**.

### Q11

*Partie A, question 2.*

#### Solution

Les six secteurs sont équiprobables. Les numéros premiers sont $2$, $3$ et $5$, soit trois secteurs favorables.

$$
P(\text{gain au jeu 2})=\frac{3}{6}
$$

La probabilité de gagner au jeu 2 est **$\dfrac12$**.

### Q12

*Partie A, question 3.a.*

#### Solution

Les probabilités du jeu 1 et du jeu 2 valent respectivement $\frac{4}{10}$ et $\frac{5}{10}$. On a donc

$$
\frac25<\frac12
$$

**Le jeu 1 présente la plus faible probabilité de gagner.**

### Q13

*Partie A, question 3.b.*

#### Solution

On peut ajouter **une boule N et deux boules P**. Le sac contiendra alors huit boules, dont deux boules G. La probabilité de gagner sera bien $\dfrac28$, soit **$\dfrac14$**.

### Q14

*Partie B, question unique.*

#### Solution

On reprend le sac du jeu 1 décrit au début de l’exercice, avec cinq boules. Chaque boule a la même chance d’être tirée et, quelle que soit la boule tirée, les six secteurs de la roue restent équiprobables. Les $5\times 6$ couples sont donc équiprobables. Pour gagner, il faut l’une des deux boules G et l’un des trois secteurs portant un nombre premier, soit $2\times 3$ couples favorables.

$$
P(\text{gain})=\frac{2\times 3}{5\times 6}
$$

$$
\boxed{P(\text{gain})=\frac15}
$$

## Exercice 4 — Programme de calcul (22 points)

### Q15

*Question 1.a.*

#### Solution

On applique au nombre $4$ les opérations du programme dans l’ordre.

$$
\boxed{2\times 4^2+4-66=-30}
$$

### Q16

*Question 1.b.*

#### Solution

Le carré de $-3$ vaut $9$. On obtient

$$
\boxed{2\times(-3)^2+(-3)-66=-51}
$$

### Q17

*Question 2.a.*

#### Solution

- **A** contient la variable **« nombre choisi »**.
- **B** contient le nombre **2**.

### Q18

*Question 2.b.*

#### Solution

Le script affiche la variable « nombre choisi » lorsque « Résultat » vaut $0$. **$5{,}5$ est un nombre de départ qui donne un résultat nul.**

$$
2\times(5{,}5)^2+5{,}5-66=0
$$

### Q19

*Question 3.a.*

#### Solution

Le carré de $x$ est $x^2$. On le multiplie par deux, on ajoute $x$, puis on soustrait $66$. La notation $R(x)$ désigne le résultat.

$$
\boxed{R(x)=2x^2+x-66}
$$

### Q20

*Question 3.b.*

#### Solution

Il s’agit de résoudre

$$
(2x-11)(x+6)=0
$$

Un produit est nul si et seulement si l’un au moins de ses facteurs est nul. L’équation $2x-11=0$ donne $x=\frac{11}{2}$, soit $5{,}5$. L’équation $x+6=0$ donne $x=-6$.

**Les nombres de départ qui donnent $0$ sont $5{,}5$ et $-6$.**

## Exercice 5 — Piste de karting (22 points)

### Q21

*Question 1.*

#### Solution

La piste compte six segments droits. Le codage donne $120\ \mathrm{m}$ pour $[BC]$, $90\ \mathrm{m}$ chacun pour $[DE]$ et $[HI]$, et $60\ \mathrm{m}$ chacun pour $[FG]$, $[JK]$ et $[LA]$. Les longueurs sont exprimées en mètres dans les calculs suivants.

$$
L_{\text{segments}}=120+2\times 90+3\times 60
$$

$$
L_{\text{segments}}=480
$$

Les demi-cercles de diamètres $[CD]$ et $[IJ]$ ont chacun pour rayon $60\ \mathrm{m}$. Leur longueur cumulée est celle d’un cercle de rayon $60\ \mathrm{m}$. Les quatre quarts de cercle $AB$, $EF$, $GH$ et $KL$ ont chacun pour rayon $30\ \mathrm{m}$. Leur longueur cumulée est celle d’un cercle de rayon $30\ \mathrm{m}$.

$$
L_{\text{arcs}}=2\pi\times 60+2\pi\times 30
$$

$$
L_{\text{arcs}}=180\pi
$$

$$
L_{\text{piste}}=480+180\pi
$$

La longueur obtenue est d’environ $1\,045{,}487\ \mathrm{m}$. **Au mètre près, la piste mesure $1\,045\ \mathrm{m}$.**

### Q22

*Question 2.*

#### Solution

La vitesse moyenne est la distance parcourue divisée par la durée. Le professionnel fait un tour en $60\ \mathrm{s}$.

$$
v_{\text{pro}}=\frac{480+180\pi}{60}\ \mathrm{m/s}
$$

$$
\boxed{v_{\text{pro}}\approx 17{,}42\ \mathrm{m/s}}
$$

### Q23

*Question 3.*

#### Solution

L’amateur fait un tour en $72\ \mathrm{s}$. On multiplie sa vitesse exprimée en mètres par seconde par $3{,}6$ pour l’exprimer en kilomètres par heure.

$$
v_{\text{amateur}}=3{,}6\times\frac{480+180\pi}{72}\ \mathrm{km/h}
$$

$$
v_{\text{amateur}}\approx 52{,}27\ \mathrm{km/h}
$$

Sa vitesse moyenne est inférieure à $60\ \mathrm{km/h}$. **Il respecte la règle de sécurité.**

### Q24

*Question 4.a.*

#### Solution

Les décompositions en produit de facteurs premiers sont

$$
\boxed{60=2^2\times 3\times 5}
$$

$$
\boxed{72=2^3\times 3^2}
$$

### Q25

*Question 4.b.*

#### Solution

Les deux pilotes se retrouvent sur la ligne de départ quand il s’est écoulé un multiple de $60$ et de $72$ secondes. Le premier retour commun correspond au plus petit multiple commun strictement positif. Il faut prendre la plus grande puissance de chaque facteur premier présent dans les deux décompositions prises ensemble.

$$
\operatorname{PPCM}(60;72)=2^3\times 3^2\times 5
$$

$$
\operatorname{PPCM}(60;72)=360
$$

**Ils se retrouvent sur la ligne de départ après $360\ \mathrm{s}$, soit 6 minutes.**

### Q26

*Question 4.c.*

#### Solution

Le professionnel boucle un tour toutes les $60\ \mathrm{s}$.

$$
360\div 60=6
$$

L’amateur boucle un tour toutes les $72\ \mathrm{s}$.

$$
360\div 72=5
$$

**Le professionnel a effectué 6 tours et l’amateur 5 tours.**

## Bilan

Les résultats s’appuient sur la lecture des fonctions et du tableur, les théorèmes de Pythagore et de Thalès, le dénombrement d’issues équiprobables, le produit nul, les longueurs d’arcs et les multiples communs. Dans les applications numériques, la conversion des unités précède la comparaison, et l’arrondi intervient à la fin du calcul.
