# DNB Professionnelle — Mathématiques (décembre) 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5d68709b90c73d86e3a072648d935ec0761dcb05#diff-85aaef416be86aa07d0277b34a8a1500ad55951f3eccbc6486c56fee0cea1586) |

## Présentation du sujet

L’épreuve dure 2 heures et compte pour 100 points. Les cinq exercices portent sur les tarifs d’installations solaires, la lecture d’une courbe de production, une loterie, la géométrie d’un support de panneaux et le tracé de motifs dans Scratch. La calculatrice est autorisée dans les conditions indiquées en première page du sujet.

## Exercice 1 — Devis d’une installation solaire

### Partie 1

### Q1

#### Solution

**Olivier veut installer des panneaux solaires pour réduire ses factures face à la hausse du prix de l’électricité.**

### Q2

#### Solution

Le coefficient qui permet de passer de la puissance au coût est le quotient du coût par la puissance. Avec la première colonne, on obtient

$$
\frac{500\,000}{3} \approx 166\,666{,}67.
$$

Le coefficient arrondi à l’unité vaut **166 667 francs CFP par kW**.

### Q3

#### Solution

Placer les quatre points suivants dans le repère, avec la puissance en abscisse et le coût en ordonnée. Une petite subdivision représente 1 kW sur l’axe horizontal et 500 000 francs CFP sur l’axe vertical.

| Abscisse (kW) | 3 | 6 | 9 | 36 |
| --- | ---: | ---: | ---: | ---: |
| Ordonnée (francs CFP) | 500 000 | 1 000 000 | 1 500 000 | 6 000 000 |

```text
Coût (francs CFP)
6 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ●
5 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
5 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
4 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
4 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
3 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
3 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
2 500 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
2 000 000 │  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
1 500 000 │  ·  ·  ●  ·  ·  ·  ·  ·  ·  ·  ·  ·
1 000 000 │  ·  ●  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
  500 000 │  ●  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·  ·
        0 └┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┼┬┬┤
          0  3  6  9 12 15 18 21 24 27 30 33 36
                                 Puissance (kW)
```

### Partie 2

### Q4

#### Solution

On multiplie le tarif par kW par la puissance $x$, puis on ajoute le prix fixe de la pose. L’expression à entourer est

$$
\boxed{140\,000x + 100\,000}.
$$

### Q5

#### Solution

Pour une puissance de 6 kW, le coût total avec pose, en francs CFP, est

$$
140\,000 \times 6 + 100\,000 = 840\,000 + 100\,000
$$

$$
840\,000 + 100\,000 = 940\,000.
$$

**Le deuxième commerçant facture 940 000 francs CFP.**

### Partie 3

### Q6

#### Solution

| Case à compléter | Valeur |
| --- | ---: |
| Prix unitaire d’un panneau photovoltaïque | **25 000 francs CFP** |
| Quantité de câbles de 6 m | **5** |
| Total avant remise | **1 085 000 francs CFP** |
| Remise de 10 % | **108 500 francs CFP** |

Le prix à payer inscrit sur le devis est de **976 500 francs CFP**.

### Q7

#### Solution

**Olivier devrait choisir le deuxième commerçant**, qui demande 940 000 francs CFP, contre 1 000 000 pour le premier et 976 500 pour le troisième.

## Exercice 2 — Production solaire

### Q1

#### Solution

La courbe décolle de l’axe horizontal à 5 h et le rejoint à 18 h. **On observe une production de 5 h à 18 h**, avec une puissance nulle aux deux bornes.

### Q2

#### Solution

On monte verticalement depuis l’heure jusqu’à la courbe, puis on lit la puissance sur l’axe des ordonnées.

- **a)** À 7 h, la puissance est d’environ **1 600 W**.
- **b)** À 16 h 30, elle est d’environ **1 000 W**.

### Q3

#### Solution

La courbe atteint 4 600 W vers 10 h en montant. **La puissance dépasse donc 4 600 W juste après 10 h environ.**

### Q4

#### Solution

Le palier au sommet de la courbe donne une **puissance maximale d’environ 5 000 W, atteinte de 11 h à 12 h environ**.

### Q5

#### Solution

Le creux lié au passage nuageux s’étend environ de 13 h à 14 h 30.

$$
14\,\text{h}\,30 - 13\,\text{h} = 1\,\text{h}\,30.
$$

**Le passage nuageux a duré environ 1 h 30.**

## Exercice 3 — Loterie

### Partie 1 — La roue de la fortune

### Q1

#### Solution

Les issues gagnantes sont **un porte-clé, un panneau, deux panneaux, une remise de 5 % et une remise de 10 %**.

### Q2

#### Solution

Deux des seize secteurs de même taille portent la mention « 2 panneaux ». La probabilité de gagner deux panneaux vaut

$$
\frac{2}{16} = \frac18
$$

soit **12,5 %**.

### Q3

#### Solution

Le porte-clé figure sur quatre secteurs parmi seize.

$$
\frac{4}{16} = 25\,\%.
$$

**Le porte-clé est le seul gain de probabilité 25 %.** L’issue « PERDU » occupe aussi quatre secteurs et ne rapporte aucun lot.

### Partie 2 — Résultats des tirages du salon de l’habitat

### Q4

#### Solution

La fréquence de chaque résultat est son effectif divisé par le total de 25 tirages.

| Gain | PERDU | Porte-clé | 1 panneau | 2 panneaux | Remise 5 % | Remise 10 % | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Effectif** | **10** | **6** | **3** | **2** | **2** | **2** | **25** |
| **Fréquence** | 10/25 | 6/25 | 3/25 | 2/25 | 2/25 | 2/25 | 25/25 |

## Exercice 4 — Vrai ou faux : fixation de panneaux solaires

### Q1

#### Solution

**Affirmation n° 1 — Fausse.** Dans le document 2, le rendement à 35° d’inclinaison est de 95 % au sud-ouest. La valeur maximale du tableau est de **100 %, au sud avec une inclinaison de 35°**.

### Q2

#### Solution

**Affirmation n° 2 — Fausse.** L’aire d’un rectangle est le produit de sa longueur par sa largeur. En multipliant les deux mesures données en centimètres, on trouve

$$
200 \times 100 = 20\,000.
$$

**L’aire est de 20 000 cm².**

### Q3

#### Solution

Le document 3 indique $AB = 160\,\mathrm{cm}$, $BC = 120\,\mathrm{cm}$ et $AC = 200\,\mathrm{cm}$. Le plus long côté est $[AC]$. Avec les longueurs en centimètres,

$$
AB^2 + BC^2 = 160^2 + 120^2
$$

$$
160^2 + 120^2 = 40\,000
$$

$$
AC^2 = 200^2
$$

$$
200^2 = 40\,000.
$$

D’après la réciproque du théorème de Pythagore, **le triangle $ABC$ est rectangle en $B$**. L’affirmation n° 3 est **vraie**.

### Q4

#### Solution

L’angle $\alpha$ est en $A$. Le côté opposé est $[BC]$ et le côté adjacent est $[AB]$.

$$
\tan(\alpha) = \frac{BC}{AB}
$$

$$
\tan(\alpha) = \frac{120}{160}.
$$

La calculatrice donne $\alpha \approx 36{,}87^\circ$. **Affirmation n° 4 — Vraie. L’angle mesure 37° à l’unité près.**

## Exercice 5 — Stickers auto

### Q1

#### Solution

**L’étoile possède cinq branches.**

### Q2

#### Solution

Chaque passage dans la boucle dessine une branche. Les programmes A, B et C répètent le motif respectivement 5, 6 et 8 fois.

| Programme | Nombre de branches | Dessin |
| --- | ---: | ---: |
| A | 5 | **2** |
| B | 6 | **3** |
| C | 8 | **1** |

### Q3

#### Solution

Depuis le point de départ, le stylo trace cinq segments noirs avec des rotations de 45° à gauche. Il trace ensuite six segments gris clair avec des rotations de 45° à droite.

| Lettre | Terme à inscrire |
| --- | --- |
| A | **noir** |
| B | **5** |
| C | **gris clair** |
| D | **6** |
| E | **45°** |

## Bilan

Pour 6 kW, le deuxième devis est le moins cher. Le graphique donne un pic de production d’environ 5 000 W. La roue comporte seize secteurs et le tableau de fréquences porte sur vingt-cinq tirages. Le support forme un triangle rectangle avec un angle d’environ 37° au pied du panneau. Dans Scratch, le nombre d’itérations fixe le nombre de motifs ou de segments répétés.
