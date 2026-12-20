# Bac général Terminale — NSI (spécialité) — jour 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aa16536867e7d4293d81a05583c2ca8a54a71001#diff-ca2c223f181767bda281cc982291ff1d63d914e990ddf2e9487d36f81a0f914f) |

## Présentation du sujet

L’épreuve dure 3 h 30. Le candidat choisit trois exercices parmi les cinq proposés, chacun sur 4 points. Le corrigé traite les cinq exercices dans l’ordre du sujet.

Ils portent successivement sur les bases de données relationnelles et SQL, l’ordonnancement des processus, les arbres binaires de recherche, le mélange récursif d’une liste et la recherche d’une sous-séquence contiguë de somme maximale. La frise à compléter pour l’exercice 2 figure en annexe.

## Exercice 1 (4 points)

### Q1

#### Solution

`idEleve` est la clé primaire de la table `Eleves`. La **troisième insertion** provoque une erreur, car l’identifiant `128` a déjà été inséré par la première. Les deux lignes portant le nom Dupont et le prénom Jean ont des identifiants différents.

### Q2

#### Solution

`Emprunts.idEleve` est une **clé étrangère** qui référence `Eleves.idEleve`. Tout identifiant d’élève renseigné dans un emprunt doit donc correspondre à une ligne de `Eleves`.

### Q3

#### Solution

```sql
SELECT titre
FROM Livres
WHERE auteur = 'Molière';
```

### Q4

#### Solution

La clause `WHERE` sélectionne les lignes d’`Eleves` correspondant à la classe `T2`. `COUNT(*)` renvoie **le nombre d’élèves de cette classe**.

### Q5

#### Solution

```sql
UPDATE Emprunts
SET dateRetour = '2020-09-30'
WHERE idEmprunt = 640;
```

### Q6

#### Solution

La requête renvoie **les couples distincts de nom et de prénom des élèves de T2 ayant effectué au moins un emprunt**. La jointure sélectionne les élèves présents dans `Emprunts`, y compris quand le livre a été rendu. `DISTINCT` ne conserve qu’une occurrence de chaque couple.

### Q7

#### Solution

```sql
SELECT DISTINCT Eleves.nom, Eleves.prenom
FROM Eleves
JOIN Emprunts ON Eleves.idEleve = Emprunts.idEleve
JOIN Livres ON Emprunts.isbn = Livres.isbn
WHERE Livres.titre = 'Les misérables';
```

## Exercice 2 (4 points)

### Q1

#### Solution

**a.** Un processus **élu** est le processus auquel l’ordonnanceur a attribué le processeur. Ses instructions sont en cours d’exécution.

**b.** Passages possibles entre les états.

```text
prêt    → élu       si l’ordonnanceur sélectionne le processus
élu     → prêt      si l’ordonnanceur lui retire le processeur
élu     → bloqué    s’il doit attendre un événement
bloqué  → prêt      quand l’événement attendu survient
élu     → terminé   quand son exécution s’achève
```

### Q2

#### Solution

**a.** Proposition **ii. Premier entré, premier sorti**.

**b.** Pour établir la frise, on retire le premier processus prêt chaque fois que le processeur se libère. Les durées d’écriture données sont comptées à partir des demandes. Au terme de son blocage, chaque processus revient en fin de file.

C₁ se bloque à 40 ms et redevient prêt à 240 ms. C₂ s’exécute de 40 à 190 ms. C₃ se bloque à 210 ms et redevient prêt à 220 ms. C₄ s’exécute de 210 à 270 ms. Après C₄, C₃ passe avant C₁, car il est revenu le premier dans la file. Il reste 60 ms d’exécution à chacun.

Les bornes sont en millisecondes. À une borne commune, le nouvel état s’applique immédiatement.

| Processus | Prêt | Élu | Bloqué | Terminé à partir de |
|---|---|---|---|---:|
| C₁ | 240–330 | 0–40 puis 330–390 | 40–240 | 390 |
| C₂ | 0–40 | 40–190 | — | 190 |
| C₃ | 0–190 puis 220–270 | 190–210 puis 270–330 | 210–220 | 330 |
| C₄ | 0–210 | 210–270 | — | 270 |

### Q3

#### Solution

**a.** Il peut se produire un **interblocage**. Le programme 1 peut obtenir `fichier_1` et le programme 2 obtenir `fichier_2` avant que l’un des deux demande son second verrou. Chacun attend alors le fichier verrouillé par l’autre. Aucun des deux ne peut atteindre les instructions de déverrouillage.

**b.** On fait acquérir les verrous **dans le même ordre** par les deux programmes. Voici le programme 2 modifié.

```text
Verrouiller fichier_1
Verrouiller fichier_2
Calculs sur fichier_1
Calculs sur fichier_2
Déverrouiller fichier_2
Déverrouiller fichier_1
```

Le processus qui attend `fichier_1` ne détient encore aucun verrou. Celui qui l’a obtenu peut donc aussi acquérir `fichier_2` et terminer ses calculs.

## Exercice 3 (4 points)

### Q1

#### Solution

**a.** **La taille est 7**, car l’arbre contient les clés 12, 10, 15, 5, 20, 4 et 8.

**b.** **La hauteur est 4.** Le chemin de la racine 12 à la feuille 4 passe par 10 et 5, soit quatre nœuds. Aucun chemin ne descend plus bas.

### Q2

#### Solution

Un arbre de **hauteur 3** qui contient les sept mêmes clés est le suivant.

```text
        10
       /  \
      5    15
     / \   / \
    4   8 12 20
```

Les clés du sous-arbre gauche de 10 sont inférieures à 10 et celles du sous-arbre droit sont supérieures à 10. La même propriété est vérifiée aux nœuds 5 et 15.

### Q3

#### Solution

Les insertions donnent l’arbre suivant.

```text
        10
       /  \
      8    20
     /     /
    4     15
     \    /
      5  12
```

En particulier, 12 descend à droite de 10, puis à gauche de 20 et de 15. La clé 5 descend à gauche de 10 et de 8, puis à droite de 4.

### Q4

#### Solution

La racine représente l’arbre entier. La méthode de la classe `Arbre` délègue donc le calcul à la méthode de la classe `Noeud`.

```python
def hauteur(self):
    return self.racine.hauteur()
```

### Q5

#### Solution

La taille d’un arbre enraciné en un nœud vaut **un plus la somme des tailles de ses sous-arbres**. Un sous-arbre absent compte pour zéro. Dans la classe `Noeud`, on écrit la méthode suivante.

```python
def taille(self):
    total = 1
    if self.gauche is not None:
        total += self.gauche.taille()
    if self.droit is not None:
        total += self.droit.taille()
    return total
```

Dans la classe `Arbre`, on appelle cette méthode sur la racine.

```python
def taille(self):
    return self.racine.taille()
```

### Q6

#### Solution

**a.** Un arbre de hauteur au plus $h-1$ peut contenir au maximum $2^{h-1}-1$ nœuds. Tout effectif inférieur ou égal à cette capacité tient dans un arbre de cette hauteur au plus. On peut remplir les niveaux dans l’ordre depuis la racine, puis affecter les clés dans l’ordre croissant en suivant le parcours infixe. Il faut donc dépasser cette capacité pour rendre la hauteur $h$ nécessaire.

$$\boxed{t_{\min}=2^{h-1}}$$

**b.** Dans la classe `Arbre`, on compare la taille à ce seuil.

```python
def bien_construit(self):
    h = self.hauteur()
    return self.taille() >= 2 ** (h - 1)
```

## Exercice 4 (4 points)

### Q1

#### Solution

La première affectation écrase la valeur initiale de `lst[i2]`. La seconde lit alors dans `lst[i2]` la valeur qui vient d’y être copiée et la réécrit dans `lst[i1]`. Les deux cases contiennent la valeur initiale de `lst[i1]`. Pour effectuer l’échange, on mémorise une valeur avant de l’écraser.

```python
def echange(lst, i1, i2):
    temporaire = lst[i1]
    lst[i1] = lst[i2]
    lst[i2] = temporaire
```

### Q2

#### Solution

Les valeurs possibles parmi celles proposées sont **0, 1, 9 et 10**. `randint(0, 10)` renvoie un entier compris entre 0 et 10, bornes incluses.

### Q3

#### Solution

**a.** Un nouvel appel a lieu seulement si `ind > 0`. À chaque appel récursif, cet entier diminue de 1 et finit par atteindre 0. À cet indice, l’appel affiche la liste, puis s’achève sans appel supplémentaire.

**b.** Pour une liste non vide de longueur $n$, l’appel initial reçoit l’indice $n-1$. Chaque décrément jusqu’à 0 donne un appel récursif. **Il y a donc $n-1$ appels récursifs**, en plus de l’appel initial.

**c.** Aux indices 3, 2 et 1, on échange respectivement les cases d’indices 3 et 1, 2 et 2, puis 1 et 0. Les trois affichages suivants sont donc les suivants.

```text
[0, 3, 4, 1, 2]
[0, 3, 4, 1, 2]
[3, 0, 4, 1, 2]
```

**d.** Dans la version itérative du mélange de Fisher–Yates, on parcourt les indices dans l’ordre décroissant et on conserve les affichages de la fonction donnée : le `print` de la boucle correspond à chaque appel d’indice non nul, et le dernier, placé hors de la boucle, à l’appel d’indice 0.

```python
from random import randint


def melange_iteratif(lst, ind):
    for i in range(ind, 0, -1):
        print(lst)
        j = randint(0, i)
        echange(lst, i, j)
    print(lst)
```

Pour mélanger toute la liste, on appelle `melange_iteratif(lst, len(lst) - 1)`.

## Exercice 5 (4 points)

### Q1

#### Solution

**a.** **La somme de tout le tableau** est maximale, car ajouter des éléments positifs ou nuls ne peut pas diminuer la somme.

**b.** **Le plus grand élément du tableau**, pris seul, donne la somme maximale. Dans toute sous-séquence, ajouter des termes négatifs ou nuls à un élément ne peut pas augmenter sa valeur.

### Q2

#### Solution

**a.** On additionne les éléments d’indices `i` à `j` inclus.

```python
def somme_sous_sequence(lst, i, j):
    somme = 0
    for k in range(i, j + 1):
        somme += lst[k]
    return somme
```

**b.** Pour dix éléments, l’indice `i` prend les valeurs de 0 à 9. Le nombre de valeurs possibles de `j` passe de 10 à 1. Le test `s > somme_max` est effectué une fois par couple. Le nombre de comparaisons est donc donné par

$$\boxed{10+9+\cdots+1=55}$$

**c.** On enregistre les deux bornes chaque fois que la somme maximale est dépassée. Le triplet initial représente la sous-séquence réduite au premier élément.

```python
def pgsp(lst):
    n = len(lst)
    somme_max = lst[0]
    i_max = 0
    j_max = 0
    for i in range(n):
        for j in range(i, n):
            s = somme_sous_sequence(lst, i, j)
            if s > somme_max:
                somme_max = s
                i_max = i
                j_max = j
    return (somme_max, i_max, j_max)
```

### Q3

#### Solution

**a.** La somme maximale $S(i)$ d’une sous-séquence finissant en $i$ s’obtient en ajoutant à l’élément courant la meilleure somme précédente si elle est positive.

| Indice $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `lst[i]` | −8 | −4 | 6 | 8 | −6 | 10 | −4 | −4 |
| $S(i)$ | −8 | −4 | 6 | 14 | 8 | **18** | 14 | 10 |

**b.** La valeur courante est celle de la sous-séquence réduite à `lst[i]`, augmentée de `sommes_max[i - 1]` si ce terme est positif.

```python
def pgsp2(lst):
    sommes_max = [lst[0]]
    for i in range(1, len(lst)):
        sommes_max.append(lst[i] + max(0, sommes_max[i - 1]))
    return max(sommes_max)
```

**c.** Le calcul des valeurs $S(i)$ et leur lecture finale prennent un **temps linéaire** en la taille du tableau. La méthode de Q2.b examine un nombre quadratique de couples de bornes. Avec le calcul de somme de Q2.a, le temps total de cette première méthode est cubique, car la somme de chaque sous-séquence est recalculée en parcourant ses éléments.

## Bilan

Les clés relient les tables du CDI et permettent de cibler précisément une modification. La file des processus prêts et l’ordre d’acquisition des verrous rendent compte des deux situations de l’exercice 2. Dans les exercices d’algorithmique, la propriété à suivre est la branche choisie dans l’arbre, l’indice courant du mélange ou la meilleure somme pour une borne droite fixée.
