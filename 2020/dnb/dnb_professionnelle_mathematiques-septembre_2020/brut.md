# DNB Professionnelle — Mathématiques (septembre) 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0710150addfefde90bafc0ae8ad5ad3e845defb8#diff-31da0c7f2eeb78bbcb48ac9dff2f5c27f805bb491b76ab2799be8986c0b12849) |

## Présentation du sujet

L’épreuve 20PROMATMEAG1 dure 2 heures et vaut 100 points. Elle comporte cinq exercices sur le calcul, la géométrie, la lecture graphique, les probabilités et la programmation avec Scratch. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée.

L’annexe de la page 5 est à rendre avec la copie. Elle contient le QCM de l’exercice 1 et le script à compléter à la question 2 de l’exercice 5.

## Exercice 1 (20 points)

### Q1
#### Solution

On remplace $x$ par $-2$ dans l’expression de $f$.

$$f(-2) = -7\times(-2)+10$$

Le produit des deux nombres négatifs vaut $14$. La réponse à cocher est

$$\boxed{f(-2) = 24}$$

### Q2
#### Solution

Le triangle $DNB$ est rectangle en $B$. **DN est l’hypoténuse**, car $[DN]$ est le côté opposé à l’angle droit.

### Q3
#### Solution

On soustrait $4x$ et on ajoute $12$ aux deux membres de l’équation $7x-12=4x+12$.

$$3x = 24$$

On divise les deux membres par $3$.

$$\boxed{x = 8}$$

### Q4
#### Solution

Dans une équation de droite de la forme $y=ax+b$, le coefficient directeur est le coefficient de $x$. **5 est le coefficient directeur.**

### Q5
#### Solution

Dans l’ordre croissant, les salaires sont 1 369, 1 456, 1 628, 1 749 et 2 427. Le troisième salaire, **1 628**, est la médiane.

## Exercice 2 (16 points)

### Q1
#### Solution

Le schéma indique un angle droit en $B$ et un angle de $45^\circ$ en $C$. La somme des angles du triangle vaut $180^\circ$.

$$\widehat{BAC} = 180^\circ-90^\circ-45^\circ$$

$$\boxed{\widehat{BAC} = 45^\circ}$$

### Q2
#### Solution

Les angles en $A$ et en $C$ ont la même mesure. Leurs côtés opposés, $[BC]$ et $[AB]$, ont donc la même longueur. Le schéma donne $AB=35{,}5$.

$$\boxed{BC = 35{,}5}$$

### Q3
#### Solution

D’après le théorème de Pythagore dans le triangle $ABC$ rectangle en $B$,

$$AC^2 = AB^2+BC^2$$

$$AC = \sqrt{35{,}5^2+35{,}5^2}$$

On obtient au dixième près

$$\boxed{AC\approx 50{,}2}$$

## Exercice 3 (24 points)

Les réponses se lisent sur le graphique de la page 2.

### Q1
#### Solution

L’abscisse du point le plus haut de la courbe se lit **à 16 h**.

### Q2
#### Solution

À l’abscisse 11 h 30, on lit sur l’axe vertical un temps d’attente d’**environ 40 minutes**.

### Q3.1
#### Solution

La courbe est sous le niveau de 20 minutes au début et à la fin de la plage représentée. Le temps d’attente est faible **de 9 h à 10 h 45 environ, puis de 18 h 30 environ à 19 h**, avec exclusion des deux instants où il vaut 20 minutes.

### Q3.2
#### Solution

La courbe franchit le niveau de 50 minutes à la montée vers 15 h et à la descente vers 16 h 45. Le temps d’attente est fort **entre 15 h et 16 h 45 environ**, avec exclusion des deux instants où il vaut 50 minutes.

## Exercice 4 (20 points)

### Q1
#### Solution

Chaque bouée a la même probabilité d’être distribuée. À l’ouverture, on rapporte les 12 bouées rouges au total de 30 bouées disponibles.

$$P(\text{rouge}) = \frac{12}{8+12+10}$$

On simplifie la fraction en divisant le numérateur et le dénominateur par 6.

$$\boxed{P(\text{rouge}) = \frac{2}{5}}$$

### Q2
#### Solution

Il reste 5 bouées jaunes, 9 bouées rouges et 8 bouées bleues, soit 22 bouées disponibles.

$$P(\text{rouge}) = \frac{12-3}{(8-3)+(12-3)+(10-2)}$$

$$P(\text{rouge}) = \frac{9}{22}$$

Au centième près, la probabilité demandée vaut **0,41**.

## Exercice 5 (20 points)

### Q1
#### Solution

Le script enregistre les nombres d’enfants, d’adultes et de jours saisis. Dans la branche « 1 jour », il calcule **le prix total de l’entrée pour une journée**, à raison de 99 € par adulte et de 92 € par enfant. Avec $A$ adultes et $E$ enfants, la valeur en euros stockée dans `Tarif` est

$$T = 99A+92E$$

### Q2
#### Solution

Les trois cases de l’annexe se complètent ainsi.

| Emplacement | Valeur à inscrire |
|---|---:|
| Durée dans le premier test de l’annexe | **2** |
| Coefficient de `Adultes` dans la branche « 3 jours » | **185** |
| Coefficient de `Enfants` dans la branche « 3 jours » | **166** |

Les tarifs de 150 € et 133 € déjà inscrits dans la première branche sont ceux du billet de deux jours. Les tarifs de trois jours sont de 185 € par adulte et de 166 € par enfant.

### Q3
#### Solution

Pour deux jours, le total en euros est calculé en multipliant chaque tarif par l’effectif correspondant.

$$T = 2\times 150+3\times 133$$

$$T = 300+399$$

Après le message, le programme affiche **699**, soit **699 € à régler**.

## Bilan

Reporter les cinq choix du QCM et les trois nombres du script sur l’annexe. Sur la copie, accompagner les résultats des calculs, des justifications ou des lectures graphiques correspondantes.
