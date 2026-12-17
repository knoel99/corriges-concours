# DNB Professionnelle — Mathématiques — Métropole Antilles-Guyane 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/13c9b695d8a71ec1e0f71ac4b745438477c5ed4d#diff-5d958a7a8cedce62785790dc9ad1e0acb6176dc9f93349599f173dc301367add) |

## Présentation du sujet

Cette épreuve de deux heures est notée sur 100 points. Le QCM de l’annexe 1 mobilise les fractions, le volume du cube, les fréquences et la trigonométrie. Les quatre autres exercices portent sur l’agrandissement de cylindres, les statistiques d’une association, la géométrie d’un poulailler et les programmes de calcul dans Scratch. Les deux annexes sont à rendre avec la copie.

## Exercice 1 (20 points)

### Q1

#### Solution

**Troisième case** ($\frac{8}{30}$).

### Q2

#### Solution

**Deuxième case** ($7 \times 100 \div 28$).

### Q3

#### Solution

**Première case** ($1\,\text{cm}^3$).

### Q4

#### Solution

**Deuxième case** ($0{,}30$).

### Q5

#### Solution

**Deuxième case** ($\frac{BC}{AC}$).

## Exercice 2 (20 points)

### Q1

#### Solution

Le rayon du petit pot est la moitié de son diamètre.

$$
R_1 = \frac{D_1}{2}
$$

Avec un diamètre de $10\,\text{cm}$, **le rayon est de 5 cm.**

### Q2

#### Solution

$$
V_1 = \pi R_1^2 h_1
$$

$$
V_1 = 3{,}14 \times 5^2 \times 15\,\text{cm}^3
$$

$$
V_1 = 3{,}14 \times 375\,\text{cm}^3
$$

$$
\boxed{V_1 = 1\,177{,}5\,\text{cm}^3}
$$

### Q3

#### Solution

L’agrandissement de coefficient 3 triple le rayon.

$$
R_2 = 3R_1
$$

Avec $R_1 = 5\,\text{cm}$, **le rayon du grand pot est de 15 cm.**

### Q4

#### Solution

$$
h_2 = 3h_1
$$

Le triple de $15\,\text{cm}$ donne **une hauteur de 45 cm.**

### Q5

#### Solution

$$
V_2 = \pi R_2^2 h_2
$$

$$
V_2 = 3{,}14 \times 15^2 \times 45\,\text{cm}^3
$$

$$
\boxed{V_2 = 31\,792{,}5\,\text{cm}^3}
$$

### Q6

#### Solution

L’affirmation est **exacte**. Le rayon intervient au carré et la hauteur intervient une fois. Le facteur qui multiplie le volume est donc

$$
\frac{V_2}{V_1} = 3^2 \times 3
$$

$$
\boxed{V_2 = 27V_1}
$$

## Exercice 3 (20 points)

### Q1

#### Solution

La barre de l’objectif 3 atteint la graduation 12. **12 membres ont adhéré pour agir pour l’environnement.**

### Q2

#### Solution

L’objectif 5 correspond à 30 membres sur les 60 de l’association.

$$
\boxed{\frac{30}{60} \times 100\,\% = 50\,\%}
$$

### Q3

#### Solution

**a.** On soustrait de l’effectif total les deux effectifs connus, 12 et 29.

$$
60 - (12 + 29) = 19
$$

Écrire **19 en B4**.

**b.** Cocher **la deuxième formule**, `=B5-(B2+B3)`.

**c.** Le secteur inférieur gris foncé, qui est le plus grand, correspond aux 29 membres **de 20 à 60 ans inclus**. Le secteur supérieur gauche gris clair correspond aux 19 membres de **plus de 60 ans**.

**d.** Un quart des 60 membres représente 15 personnes.

$$
\frac{60}{4} = 15
$$

Les moins de 20 ans sont 12. **L’affirmation est fausse.**

## Exercice 4 (20 points)

### Q1

#### Solution

La vue éclatée comprend **deux triangles isocèles et trois rectangles**.

### Q2

#### Solution

**a.** Dans le triangle $PRL$, rectangle en $R$, $PL$ est l’hypoténuse. D’après le théorème de Pythagore,

$$
RL^2 = PL^2 - PR^2
$$

$$
RL^2 = (1{,}75^2 - 1{,}6^2)\,\text{m}^2
$$

$$
RL^2 = 0{,}5025\,\text{m}^2
$$

$$
RL = \sqrt{0{,}5025}\,\text{m}
$$

$$
\boxed{RL \approx 0{,}71\,\text{m}}
$$

**b.** $R$ est le milieu de $[TL]$, d’après les marques de la figure.

$$
TL = 2RL
$$

La largeur du cadre au sol est **d’environ 1,42 m**.

**c.** Le cadre au sol est un rectangle de longueur $2{,}50\,\text{m}$ et de largeur calculée $TL$.

$$
\mathcal{A} = 2{,}50\,\text{m} \times TL
$$

$$
\mathcal{A} \approx 2{,}50 \times 1{,}42\,\text{m}^2
$$

Avec la largeur arrondie de la question b, **l’aire obtenue est d’environ 3,55 m²**.

### Q3

#### Solution

Le côté horizontal du plan représente les $7\,\text{m}$ du terrain. On place en haut deux poulaillers avec leur côté de $2{,}50\,\text{m}$ à l’horizontale. On place au-dessous quatre poulaillers tournés, avec leur côté de $1{,}42\,\text{m}$ à l’horizontale.

```text
┌────────────┬───────────┬─────────┐
│     1      │     2     │         │
│            │           │         │
├──────┬─────┴┬──────┬───┴──┐      │
│      │      │      │      │      │
│  3   │  4   │  5   │  6   │      │
│      │      │      │      │      │
├──────┴──────┴──────┴──────┘      │
└──────────────────────────────────┘
```

La première rangée occupe $2 \times 2{,}50\,\text{m}$, soit $5\,\text{m}$ sur les $7\,\text{m}$ disponibles. La seconde occupe $4 \times 1{,}42\,\text{m}$, soit $5{,}68\,\text{m}$ sur ces mêmes $7\,\text{m}$.

$$
1{,}42\,\text{m} + 2{,}50\,\text{m} = 3{,}92\,\text{m}
$$

Les deux rangées tiennent dans les $4\,\text{m}$ de largeur du terrain. **Il est possible de placer les six poulaillers.**

## Exercice 5 (20 points)

### Q1

#### Solution

Le programme A multiplie la saisie par 6.

$$
5 \times 6 = 30
$$

Le programme A affiche **30**.

### Q2

#### Solution

Le programme B multiplie la saisie par 2, puis ajoute 26.

$$
4 \times 2 + 26 = 34
$$

Le programme B affiche **34**.

### Q3

#### Solution

**Proposition 4**. Le bloc « mettre $x$ à » reçoit $(x \times 2) + 26$.

### Q4

#### Solution

Le programme A multiplie $x$ par 6. Son expression est **$6x$**.

### Q5

#### Solution

On cherche $x$ tel que les résultats des deux programmes soient égaux.

$$
6x = 2x + 26
$$

En soustrayant $2x$ aux deux membres, on obtient

$$
4x = 26
$$

On divise par 4.

$$
\boxed{x = 6{,}5}
$$

Pour cette saisie, **les deux programmes affichent 39**.

## Bilan

Les calculs reposent sur la formule du volume du cylindre, le rapport d’un effectif au total, le théorème de Pythagore et une équation du premier degré. Pour l’implantation, le schéma et les dimensions des rangées établissent que les six rectangles tiennent dans le terrain.
