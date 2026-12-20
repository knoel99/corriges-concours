# DNB Professionnelle — Mathématiques (septembre) 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0710150addfefde90bafc0ae8ad5ad3e845defb8#diff-319bc0c40f07a58872843cc6b80119446c7e6bf1535db386cd9ce88c6b5d89b6) |

## Présentation du sujet

L’épreuve 20PROMATMEAG1 dure 2 heures et vaut 100 points. L’annexe de la page 5, qui contient le QCM et le script Scratch à compléter, est à rendre avec la copie. La calculatrice avec mode examen actif ou la calculatrice sans mémoire de type collège est autorisée.

Les cinq exercices portent sur le calcul et les statistiques, la géométrie du triangle, la lecture graphique, les probabilités et la programmation. Notions mobilisées : somme des angles d’un triangle, triangle isocèle, théorème de Pythagore, médiane, coefficient directeur d’une droite, probabilité en situation d’équiprobabilité, instruction « si » de Scratch. Difficulté : niveau du DNB professionnel, 17 questions ; les plus délicates sont la lecture du graphique (exercice 3) et le décompte des bouées restantes (exercice 4, question 2).

Le QCM et le premier tirage de bouée sont rapides à traiter. Prévoir du temps pour justifier les étapes de géométrie et lire les seuils sur le graphique. L’énoncé demande de laisser une trace de toute recherche, même inachevée. Pour utiliser le guidé, chercher seul, ouvrir l’indication si nécessaire et réessayer avant de lire la solution.

## Exercice 1 (20 points)

Chaque question du QCM a une seule réponse exacte à cocher.

### Q1

> [!INDICATION]
> Remplacer $x$ par $-2$ en gardant les parenthèses. Examiner le signe du produit avant d’ajouter 10.

#### Solution

On remplace $x$ par $-2$ dans la formule.

$$f(-2) = -7\times(-2)+10$$

Le produit de deux nombres négatifs est positif.

$$f(-2) = 14+10$$

$$\boxed{f(-2) = 24}$$

### Q2

> [!INDICATION]
> Faire un croquis en plaçant l’angle droit au sommet indiqué. Repérer le côté situé en face.

#### Solution

Dans un triangle rectangle, l’hypoténuse est le côté opposé à l’angle droit. Ici, l’angle droit est en $B$. On coche donc **« DN est l’hypoténuse »**.

> [!METHODE]
> Le sommet d’un angle nommé par trois lettres est la lettre du milieu. L’angle droit du triangle s’écrit ici $\widehat{DBN}$.

### Q3

> [!INDICATION]
> Regrouper les termes en $x$ dans un membre et les nombres dans l’autre en effectuant les mêmes opérations sur les deux membres.

#### Solution

$$7x-12 = 4x+12$$

On soustrait $4x$ aux deux membres.

$$3x-12 = 12$$

On ajoute $12$ aux deux membres.

$$3x = 24$$

On divise ensuite les deux membres par $3$.

$$\boxed{x = 8}$$

On peut vérifier ce choix en évaluant séparément les deux membres de départ.

$$7\times8-12 = 44$$

$$4\times8+12 = 44$$

### Q4

> [!INDICATION]
> Comparer l’équation donnée avec la forme $y=ax+b$.

#### Solution

Dans $y=ax+b$, le coefficient directeur $a$ multiplie $x$. Il donne la variation de $y$ quand $x$ augmente d’une unité. Le terme $b$ est l’ordonnée à l’origine. **5 est le coefficient directeur.**

### Q5

> [!INDICATION]
> Ranger les salaires dans l’ordre croissant, puis chercher le rang du terme qui partage la liste en deux groupes de même effectif.

#### Solution

La série ordonnée est 1 369, 1 456, 1 628, 1 749 et 2 427. Avec cinq termes, la médiane est le troisième salaire, **1 628**, qui laisse deux valeurs de chaque côté.

## Exercice 2 (16 points)

Les angles servent d’abord à déterminer la forme du triangle, puis les longueurs permettent de calculer son hypoténuse. Le schéma se lit à partir de ses cotes et de ses marques d’angle.

### Q1

> [!INDICATION]
> Relever l’angle donné en $C$ et interpréter le petit carré en $B$. Quelle est la somme des trois angles d’un triangle ?

#### Solution

Le carré en $B$ indique un angle droit. On retranche les mesures des angles en $B$ et en $C$ aux $180^\circ$ que totalisent les angles du triangle.

$$\widehat{BAC} = 180^\circ-90^\circ-45^\circ$$

$$\boxed{\widehat{BAC} = 45^\circ}$$

### Q2

> [!INDICATION]
> Comparer les angles en $A$ et en $C$, puis repérer les côtés opposés à ces deux angles.

#### Solution

Les angles en $A$ et en $C$ valent chacun $45^\circ$. Le triangle est donc isocèle en $B$. Les côtés opposés aux deux angles égaux ont la même longueur.

$$BC = AB$$

La cote portée par le schéma donne $AB=35{,}5$.

$$\boxed{BC = 35{,}5}$$

### Q3

> [!INDICATION]
> Repérer l’hypoténuse, puis écrire le théorème de Pythagore.

> [!INDICATION]
> Une fois le carré de la longueur calculé, prendre la racine carrée avant d’arrondir.

#### Solution

Dans le triangle $ABC$ rectangle en $B$, l’hypoténuse est $[AC]$. D’après le théorème de Pythagore,

$$AC^2 = AB^2+BC^2$$

On prend la racine carrée pour obtenir la longueur.

$$AC = \sqrt{35{,}5^2+35{,}5^2}$$

$$AC = \sqrt{2\,520{,}5}$$

$$AC\approx 50{,}2046$$

Le chiffre des centièmes est $0$. On conserve donc le chiffre $2$ des dixièmes.

$$\boxed{AC\approx 50{,}2}$$

## Exercice 3 (24 points)

Sur le graphique de la page 2, l’abscisse est l’heure et l’ordonnée, le temps d’attente moyen en minutes.

### Q1

> [!INDICATION]
> Comparer les hauteurs des sommets visibles sur toute la courbe. Lire ensuite l’heure sous le sommet retenu.

#### Solution

Le sommet de l’après-midi est le plus haut. On le projette verticalement sur l’axe des horaires pour lire **16 h**.

### Q2

> [!INDICATION]
> Placer 11 h 30 à mi-distance de 11 h et de 12 h. Rejoindre la courbe verticalement, puis lire la durée sur l’autre axe.

#### Solution

On suit la verticale d’abscisse 11 h 30 jusqu’à la courbe. À cette hauteur, l’axe des ordonnées indique **environ 40 minutes**.

### Q3.1

> [!INDICATION]
> Imaginer une horizontale à la hauteur de 20 minutes. Chercher toutes les portions de courbe situées en dessous.

> [!INDICATION]
> Lire les abscisses des intersections avec cette horizontale. Relire le mot « inférieur » pour décider si les instants de franchissement sont inclus.

#### Solution

La courbe est sous l’horizontale de 20 minutes avant la première intersection et après la seconde, sur la plage représentée.

**Le temps d’attente est faible de 9 h à 10 h 45 environ, puis de 18 h 30 environ à 19 h, en excluant les deux instants où il atteint 20 minutes.**

### Q3.2

> [!INDICATION]
> Cette fois, comparer la courbe à l’horizontale de 50 minutes et repérer les portions où la courbe est au-dessus.

#### Solution

La courbe est au-dessus de l’horizontale de 50 minutes entre les deux intersections.

**Le temps d’attente est fort entre 15 h et 16 h 45 environ, en excluant les deux instants où il atteint 50 minutes.**

> [!METHODE]
> Les mots « inférieur » et « supérieur » désignent ici des inégalités strictes. Dans un énoncé qui précise « ou égal », les points sur l’horizontale du seuil sont aussi compris dans la réponse.

## Exercice 4 (20 points)

Chaque bouée disponible est une issue équiprobable. La probabilité d’un événement est alors le nombre d’issues favorables divisé par le nombre d’issues possibles.

### Q1

> [!INDICATION]
> Compter toutes les bouées disponibles à l’ouverture, puis compter celles qui réalisent l’événement demandé. Simplifier avec un diviseur commun.

#### Solution

À l’ouverture, le nombre total de bouées disponibles est

$$8+12+10 = 30$$

Parmi ces bouées, $12$ sont rouges.

$$P(\text{rouge}) = \frac{12}{30}$$

On divise le numérateur et le dénominateur par $6$. Les deux nombres obtenus sont premiers entre eux.

$$\boxed{P(\text{rouge}) = \frac{2}{5}}$$

### Q2

> [!INDICATION]
> Faire l’inventaire des bouées encore disponibles pour chaque couleur. En déduire les deux effectifs à utiliser dans la fraction.

#### Solution

Pour chaque couleur, on retranche les bouées déjà sur la rivière du nombre de bouées au départ.

| Couleur | Au départ | Sur la rivière | Disponibles |
|---|---:|---:|---:|
| Jaune | 8 | 3 | 5 |
| Rouge | 12 | 3 | 9 |
| Bleue | 10 | 2 | 8 |
| Total | 30 | 8 | 22 |

Il reste $9$ bouées rouges sur $22$ bouées distribuables.

$$P(\text{rouge}) = \frac{9}{22}$$

$$P(\text{rouge})\approx 0{,}4091$$

Le chiffre des millièmes est $9$, donc on augmente d’une unité le chiffre des centièmes. **La probabilité arrondie à 0,01 vaut 0,41.**

## Exercice 5 (20 points)

Dans Scratch, un bloc « si » exécute ses instructions lorsque son test est vrai. Le nombre de jours permet de choisir une ligne du tableau de tarifs et les deux effectifs servent à calculer le prix du groupe.

### Q1

> [!INDICATION]
> Repérer ce que la condition teste, puis identifier ce que multiplie chacun des deux tarifs de la formule.

#### Solution

Le script mémorise les réponses dans `Enfants`, `Adultes` et `Nombre de jours`.

Pour une journée, il multiplie 99 € par le nombre d’adultes $A$ et 92 € par le nombre d’enfants $E$, puis additionne les deux produits.

$$T = 99A+92E$$

La variable `Tarif` contient **le prix total du groupe pour une journée**, en euros.

### Q2

> [!INDICATION]
> Dans le premier bloc de l’annexe, chercher dans le tableau la ligne qui contient les deux tarifs déjà écrits.

> [!INDICATION]
> Dans le second bloc, partir de la durée indiquée et respecter l’ordre adulte, puis enfant.

#### Solution

Les tarifs 150 € et 133 € correspondent au billet de **2 jours**. On inscrit cette durée dans le premier test.

Pour trois jours, on inscrit **185** devant `Adultes` et **166** devant `Enfants` dans le calcul.

```text
si <(Nombre de jours) = (2)> alors
    mettre [Tarif] à ((150 × Adultes) + (133 × Enfants))
fin

si <(Nombre de jours) = (3)> alors
    mettre [Tarif] à ((185 × Adultes) + (166 × Enfants))
fin
```

### Q3

> [!INDICATION]
> Suivre la branche dont le test est vrai pour ce séjour. Calculer séparément le sous-total des adultes et celui des enfants.

#### Solution

Les tarifs de 150 € par adulte et de 133 € par enfant couvrent les deux jours. On multiplie chacun par l’effectif correspondant.

$$T = 2\times 150+3\times 133$$

$$T = 300+399$$

Le dernier bloc « dire » affiche **699**, soit **699 € à régler**.

## Bilan

- Pour contrôler un calcul, refaire une substitution dans la formule ou dans les deux membres de l’équation. En géométrie, justifier chaque longueur à partir des angles ou des cotes avant de l’utiliser dans Pythagore.
- En lecture graphique, préciser l’unité qui répond à la question et vérifier chaque borne de la plage lue, notamment en cas de seuil strict.
- Pour un tirage ou un programme à plusieurs cas, dresser d’abord l’inventaire des données applicables à la situation. Ce repérage fixe le dénominateur de la probabilité ou les tarifs à multiplier.
- Prérequis à revoir : théorème de Pythagore et triangle isocèle (exercice 2), coefficient directeur et médiane (exercice 1), probabilité en situation d’équiprobabilité (exercice 4), test « si » de Scratch (exercice 5).
