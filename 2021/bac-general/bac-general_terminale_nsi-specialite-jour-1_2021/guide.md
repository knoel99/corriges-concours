# Bac général Terminale — NSI (spécialité) — jour 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/960bbe415c315d60b316ae1a2dfd7dffbf2df895#diff-f112aca32403d151d7ccb43b8b1fdef4db50fca1b95c59d595ba2c8ba49fc358) |

## Présentation du sujet

L’épreuve dure 3 h 30. Le candidat choisit trois des cinq exercices, qui valent chacun 4 points. Le corrigé traite les cinq dans l’ordre du sujet.

- Exercice 1 — Clés étrangères, sélections, agrégation et jointures en SQL.
- Exercice 2 — Traces et manipulations de piles à travers les méthodes d’une classe.
- Exercice 3 — Lecture d’un tableau de processus et comparaison de deux métriques de routage.
- Exercice 4 — Parcours d’une grille en Python avec retour sur ses pas.
- Exercice 5 — Comptage d’inversions par itération puis par division en moitiés.

Les requêtes à une table, la lecture des états de processus et les tests de coordonnées se traitent rapidement. Gardez du temps pour tracer le parcours du labyrinthe et vérifier le cas de base de la fonction récursive.

## Exercice 1 — Bases de données

Une clé primaire identifie une ligne. Une clé étrangère référence une ligne d’une autre table. Une jointure exploite cette correspondance et `WHERE` filtre les lignes obtenues.

### Q1

> [!INDICATION]
> Suivez les deux symboles `#` dans le schéma de `Role`. Cherchez pour chacun la ligne à laquelle la valeur insérée doit faire référence.

#### Solution

`Role` doit renseigner ses deux identifiants, qui appartiennent à sa clé primaire. Aucun identifiant de `Piece` ou d’`Acteur` n’est disponible. **Les contraintes des clés étrangères bloquent donc l’insertion.**

### Q2

> [!INDICATION]
> Écrivez la liste des colonnes de `Role`, puis associez à chacune la valeur que l’énoncé donne. Repérez la valeur de type chaîne.

#### Solution

```sql
INSERT INTO Role (idPiece, idActeur, nomRole)
VALUES (46721, 389761, 'Tartuffe');
```

> [!METHODE]
> En listant les colonnes après le nom de la table, vous rendez explicite la correspondance entre chaque colonne et sa valeur dans `VALUES`.

### Q3

> [!INDICATION]
> Lisez d’abord la condition `WHERE` pour déterminer les lignes ciblées. Lisez ensuite `SET` pour déterminer la modification.

#### Solution

`WHERE` sélectionne les lignes de `Piece` dont la langue vaut `Américain` ou `Britannique`. Pour chaque ligne sélectionnée, `SET` affecte la valeur **`Anglais`** à la colonne `langue`.

### Q4

> [!INDICATION]
> a et b. Repérez la colonne où figure l’année de naissance. Pour trouver le plus jeune artiste, demandez-vous à quelle extrémité de la liste des années se trouve la naissance la plus récente.

> [!INDICATION]
> c. Le nom du rôle et le nom de l’acteur figurent dans deux tables. Cherchez l’identifiant qui permet de passer de l’une à l’autre.

> [!INDICATION]
> d. Repérez où se trouvent le titre, la langue, le nom et le prénom. Remontez les clés étrangères entre ces données, puis combinez les critères de sélection.

#### Solution

**a. Nom et prénom des artistes nés après 1990**

Les colonnes à afficher et la colonne à tester sont toutes dans `Acteur`. Le mot « après » impose le seuil strict `> 1990`.

```sql
SELECT nom, prenom
FROM Acteur
WHERE anneeNaiss > 1990;
```

**b. Année de naissance du plus jeune artiste**

Une naissance plus récente correspond à une année plus grande, que renvoie `MAX`.

```sql
SELECT MAX(anneeNaiss)
FROM Acteur;
```

**c. Noms des rôles de Vincent Macaigne**

La jointure rattache chaque rôle à son acteur. Le filtre vérifie le nom et le prénom de celui-ci.

```sql
SELECT Role.nomRole
FROM Role
JOIN Acteur ON Role.idActeur = Acteur.idActeur
WHERE Acteur.nom = 'Macaigne' AND Acteur.prenom = 'Vincent';
```

**d. Titres des pièces écrites en russe dans lesquelles a joué Jeanne Balibar**

`Role` relie les pièces aux acteurs. La première jointure associe la pièce à un rôle et la deuxième à l’acteur de ce rôle. Le filtre vérifie les trois critères ensemble.

```sql
SELECT Piece.titre
FROM Piece
JOIN Role ON Piece.idPiece = Role.idPiece
JOIN Acteur ON Role.idActeur = Acteur.idActeur
WHERE Piece.langue = 'Russe'
  AND Acteur.nom = 'Balibar'
  AND Acteur.prenom = 'Jeanne';
```

> [!METHODE]
> Pour préparer une jointure, partez des tables contenant les colonnes à afficher et celles à filtrer. Notez le chemin des clés étrangères qui relie ces tables.

## Exercice 2 — Piles et programmation orientée objet

Une pile suit la règle « dernier entré, premier sorti ». `depiler` retire le sommet et renvoie sa valeur. Dans les traces de l’énoncé, le sommet figure à droite.

### Q1

> [!INDICATION]
> Partez d’une instance vide. Pour la deuxième trace, gardez à part la valeur renvoyée par `depiler` jusqu’à sa réinsertion.

#### Solution

**a. Création de la pile**

```python
pile1 = Pile()
pile1.empiler(7)
pile1.empiler(5)
pile1.empiler(2)
```

**b. Affichage**

Le retrait met `2` dans `element1` et laisse `7, 5`. Empiler `5` puis `2` donne **`7, 5, 5, 2`**.

### Q2

> [!INDICATION]
> Dessinez la pile donnée et la pile créée par la fonction. Suivez, à chaque tour, le retrait d’un côté puis l’ajout de l’autre.

> [!INDICATION]
> Comparez la position du test d’égalité à celle de l’empilement. Comptez les tours possibles lorsque le test échoue toujours ou que la pile est vide.

#### Solution

**a. Affichages**

| Cas | Affichage de la pile renvoyée | Pile de départ après l’appel |
| --- | --- | --- |
| 1 | `3, 2` | `7, 5` |
| 2 | `3, 2, 5, 7` | `pile vide` |
| 3 | `3` | `7, 5, 2` |
| 4 | `pile vide` | `pile vide` |

**b. Rôle de `mystere`**

Le test vient après le transfert du sommet. La première occurrence rencontrée de `element` est donc incluse. En son absence, les transferts vident la pile initiale. **La fonction renvoie les éléments retirés, dans l’ordre inverse de leur disposition initiale du fond vers le sommet.**

### Q3

> [!INDICATION]
> Dans quel ordre `pile2` livre-t-elle ses éléments quand on la dépile ? Identifiez la méthode qui permet de poursuivre le transfert tant que le retrait est possible.

#### Solution

```python
def etendre(pile1, pile2):
    while not pile2.est_vide():
        pile1.empiler(pile2.depiler())
```

Dans l’exemple, on empile successivement `4`, `3` et `1` au-dessus du sommet initial de `pile1`. On obtient **`7, 5, 2, 3, 4, 3, 1`** et les retraits épuisent `pile2`, qui est une pile distincte.

### Q4

> [!INDICATION]
> À chaque retrait, séparez le cas d’une valeur à supprimer et celui d’une valeur à conserver. Utilisez une pile auxiliaire pour conserver les valeurs utiles.

> [!INDICATION]
> Regardez l’ordre des éléments dans la pile auxiliaire après le premier parcours. Quel effet un nouveau transfert a-t-il sur cet ordre ?

#### Solution

```python
def supprime_toutes_occurences(pile, element):
    elements_conserves = Pile()
    while not pile.est_vide():
        sommet = pile.depiler()
        if sommet != element:
            elements_conserves.empiler(sommet)
    etendre(pile, elements_conserves)
```

La pile auxiliaire reçoit `3`, `2` puis `7`. `etendre` les transfère dans l’ordre inverse et rétablit **`7, 2, 3`** dans la pile passée en paramètre. Si tous les éléments sont supprimés, la pile auxiliaire est vide et le transfert n’effectue aucun ajout.

> [!METHODE]
> Deux transferts successifs entre piles préservent l’ordre relatif. Ce procédé permet de filtrer en gardant la disposition des éléments restants.

## Exercice 3 · Partie A — Processus

Le PID identifie un processus et le PPID identifie son parent. La colonne `STAT` rapporte l’état observé à l’instant du relevé.

### Q1

> [!INDICATION]
> Identifiez la ligne du processus initial dans la colonne `PID`, puis lisez sa commande.

#### Solution

Le PID 1 est celui du processus initial de l’extrait. Son PPID vaut 0 et sa commande est **`/sbin/init`**.

### Q2

> [!INDICATION]
> Appliquez la définition de l’état actif donnée dans l’énoncé au premier caractère de `STAT`. Pensez à examiner aussi la ligne de `ps`.

#### Solution

`STAT` commence par `R` pour **5440** et **5450**, les deux processus actifs visibles. Le suffixe `+` de `R+` indique l’appartenance au groupe de processus de premier plan.

### Q3

> [!INDICATION]
> Relevez le PPID de la ligne de `ps`. Retrouvez ensuite la ligne dont le PID a cette valeur, puis cherchez les autres enfants directs de ce processus.

#### Solution

Le PPID de `ps` vaut 1912, celui du **`Bash`** qui l’a lancé. Les autres enfants directs de ce processus dans l’extrait sont **`Bash`** (PID 2014 et 2013) et **`python programme1.py`** (PID 5437). `python programme2.py` est un descendant indirect via le `Bash` de PID 2013.

> [!METHODE]
> Pour remonter d’une génération, reportez un PPID dans la colonne des PID. Pour descendre d’une génération, recherchez toutes les lignes qui ont ce PID comme PPID.

### Q4

> [!INDICATION]
> Comparez les PID des deux commandes dans l’hypothèse d’une attribution croissante sur la période considérée. Distinguez le moment du lancement et l’état indiqué par `STAT`.

#### Solution

En supposant une attribution croissante des PID sur la période, **`python programme1.py` a été lancé en premier**, puisque 5437 est inférieur à 5440. Sur un système réel, la réutilisation des PID peut imposer de consulter les heures de lancement. Les états `Sl` et `R` décrivent l’activité observée.

### Q5

> [!INDICATION]
> Demandez-vous ce qu’il faudrait connaître sur le travail restant, les attentes et le temps de processeur de chacun des deux programmes.

#### Solution

**L’ordre de fin est indéterminable.** Le processus endormi peut se réveiller et terminer avant le processus actif. Le cliché laisse inconnus le travail restant, les mises en attente à venir et les choix futurs de l’ordonnanceur.

## Exercice 3 · Partie B — Routage

Le prochain saut est le voisin auquel le routeur transmet le paquet. RIP compte les liaisons traversées et OSPF additionne leurs coûts.

Le schéma de la page 7 indique 100 Mbit/s sur A–B, B–C, C–E et E–F. Les liaisons A–D, C–D et D–E sont à 10 Mbit/s.

### Q1

> [!INDICATION]
> Partez de F et classez les routeurs par couches successives. Pour chaque routeur, cherchez un voisin déjà placé dans la couche précédente.

#### Solution

On part de F. E est à un saut. C et D sont à deux sauts par E. A et B sont à trois sauts en passant respectivement par D et C.

| Machine | Prochain saut | Distance |
| --- | --- | ---: |
| A | D | 3 |
| B | C | 3 |
| C | E | 2 |
| D | E | 2 |
| E | F | 1 |

### Q2

> [!INDICATION]
> Convertissez les deux débits du schéma en bit/s avant d’appliquer la formule du coût.

> [!INDICATION]
> Partez de F avec un coût nul. Pour chaque voisin d’une machine déjà atteinte, additionnez le coût de la liaison et celui du chemin restant. Comparez notamment les trois sorties possibles de D.

#### Solution

Avec $d$ en bit/s, la formule est

$$
c(d) = \frac{10^8}{d}
$$

Les débits de 100 Mbit/s et de 10 Mbit/s valent respectivement $10^8$ bit/s et $10^7$ bit/s. On obtient les coûts suivants.

$$
c(10^8) = 1
$$

$$
c(10^7) = 10
$$

Depuis F, on atteint E, C, B puis A par des liaisons de coût 1, aux coûts cumulés 1, 2, 3 et 4. Les sorties de D coûtent chacune 10. En poursuivant par E, C ou A, on obtient respectivement 11, 12 et 14. D choisit E.

| Machine | Prochain saut | Distance |
| --- | --- | ---: |
| A | B | 4 |
| B | C | 3 |
| C | E | 2 |
| D | E | 11 |
| E | F | 1 |

### Q3

> [!INDICATION]
> Reconstituez chaque trajet de A à F en enchaînant les prochains sauts de sa table. Repérez la liaison qui limite le débit sur chacun des deux trajets.

#### Solution

| Protocole | Route de A à F | Plus petit débit de liaison |
| --- | --- | ---: |
| RIP | A → D → E → F | 10 Mbit/s |
| OSPF | A → B → C → E → F | 100 Mbit/s |

Le débit est limité par la liaison la plus lente du trajet. A–D et D–E limitent celui de la route RIP à 10 Mbit/s. **OSPF fournit ici le meilleur débit.**

> [!PIEGE]
> Gardez trois grandeurs distinctes sur votre brouillon. Le nombre de sauts se compte, le coût OSPF s’additionne et le débit du trajet se lit au minimum des débits de liaison.

## Exercice 4 · Partie A — Représentation d’un labyrinthe

Le premier indice choisit la ligne et le second la colonne. Les deux indices commencent à zéro.

### Q1

> [!INDICATION]
> Localisez la lettre D sur le dessin et convertissez sa position en indices. Le premier couple du chemin de `lab2` donné plus loin constitue aussi un repère.

#### Solution

Le départ est sur le bord gauche, en deuxième ligne. Le premier couple du chemin donné en partie B, `(1, 0)`, le confirme.

```python
lab2[1][0] = 2
```

### Q2

> [!INDICATION]
> Établissez séparément les valeurs autorisées pour l’indice de ligne et pour l’indice de colonne. Les deux contraintes doivent être satisfaites.

#### Solution

L’indice de ligne va de $0$ à $n-1$ et l’indice de colonne de $0$ à $m-1$.

```python
def est_valide(i, j, n, m):
    return 0 <= i < n and 0 <= j < m
```

> [!PIEGE]
> Testez les bornes inférieures aussi. Python interprète par exemple `lab[-1]` comme la dernière ligne, alors que l’indice `-1` est hors du labyrinthe.

### Q3

> [!INDICATION]
> Associez une boucle aux lignes et une aux colonnes. Déterminez le test qui permet de renvoyer immédiatement le couple d’indices.

#### Solution

```python
def depart(lab):
    n = len(lab)
    m = len(lab[0])
    for i in range(n):
        for j in range(m):
            if lab[i][j] == 2:
                return (i, j)
```

Le `return` met fin à la recherche dès la rencontre du `2`, présent par hypothèse. Dans `lab1`, il est en **`(5, 0)`**.

### Q4

> [!INDICATION]
> Reprenez le codage des cases et listez celles qui doivent faire avancer le compteur. Ici, seules les valeurs vous intéressent.

#### Solution

```python
def nb_cases_vides(lab):
    nombre = 0
    for ligne in lab:
        for case in ligne:
            if case in (0, 2, 3):
                nombre += 1
    return nombre
```

Les valeurs `2` et `3` incluent le départ et l’arrivée dans le comptage. `lab2` contient 18 cases libres dans le tableau imprimé. Corriger le départ porte le résultat à **19**.

## Exercice 4 · Partie B — Recherche d’une solution dans un labyrinthe

Les cases libres forment un graphe dont les arêtes relient les voisines par un côté. La liste `chemin` sert de pile pour revenir à une case et essayer une autre direction.

### Q1

> [!INDICATION]
> Énumérez les quatre positions dont une seule coordonnée varie de 1. Vérifiez les limites de la grille avant de consulter le contenu d’une case.

#### Solution

| Direction depuis `(1, 2)` | Coordonnées | Résultat du test |
| --- | --- | --- |
| Haut | `(0, 2)` | Déjà visitée, valeur `4` |
| Bas | `(2, 2)` | Libre |
| Gauche | `(1, 1)` | Libre |
| Droite | `(1, 3)` | Hors de la grille |

Les deux cases libres constituent la liste **`[(2, 2), (1, 1)]`**. L’ordre inverse convient aussi.

### Q2

> [!INDICATION]
> a. À partir de `(2, 3)`, poursuivez la trace en gardant les marques sur la grille. En revenant d’une impasse, regardez si la case précédente possède encore un voisin libre.

> [!INDICATION]
> b. Quelle position de la liste donne la case courante après un ajout et après un retrait ? Placez le test d’arrivée avant l’écriture de la marque de visite.

#### Solution

**a. Suite des opérations sur `chemin`**

On avance jusqu’à `(3, 4)` par `(3, 3)`. Cette branche se termine en impasse. Trois retraits ramènent à `(1, 3)`, où le voisin de droite est encore libre.

```python
chemin.append((3, 3))
chemin.append((3, 4))
chemin.pop()
chemin.pop()
chemin.pop()
chemin.append((1, 4))
chemin.append((1, 5))
```

Le chemin final est **`[(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5)]`**.

**b. Fonction de recherche du chemin**

```python
def solution(lab):
    chemin = [depart(lab)]
    case = chemin[0]
    i = case[0]
    j = case[1]
    while lab[i][j] != 3:
        lab[i][j] = 4
        cases_libres = voisines(i, j, lab)
        if cases_libres:
            chemin.append(cases_libres[0])
        else:
            chemin.pop()
        i, j = chemin[-1]
    return chemin
```

`chemin[-1]` donne l’extrémité du chemin courant. Une avancée ajoute une case inexplorée. Un retour enlève l’impasse du chemin en gardant sa marque dans `lab`. La grille finie contient un chemin vers l’arrivée, donc on atteint celle-ci avant d’épuiser les embranchements. Le test de boucle conserve la valeur `3` et le chemin renvoyé se termine sur cette case.

Pour `lab2` corrigé en partie A, la fonction renvoie le chemin suivant.

```python
[(1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (1, 5),
 (2, 5), (3, 5), (4, 5), (5, 5), (6, 5)]
```

> [!METHODE]
> Sur le brouillon, tracez la liste courante et les marques dans deux espaces. La liste décrit le trajet retenu à cet instant. Les marques mémorisent aussi les branches déjà explorées dont vous êtes revenu.

## Exercice 5 — Questions préliminaires

Une inversion est un couple d’indices strictement croissants dont les valeurs sont strictement décroissantes.

### Q1

> [!INDICATION]
> Vérifiez l’ordre des indices, puis relevez les deux valeurs correspondantes dans le tableau.

#### Solution

Dans le couple `(1, 3)`, on a $1<3$. La valeur d’indice 1 est 8 et celle d’indice 3 est 7. Comme $8>7$, **`(1, 3)` forme une inversion**.

### Q2

> [!INDICATION]
> Appliquez le même test à chacun des deux critères de la définition pour les indices 2 et 3.

#### Solution

Les indices sont bien dans l’ordre croissant. La valeur d’indice 2 vaut 3 et celle d’indice 3 vaut 7. L’ordre croissant des valeurs exclut donc **`(2, 3)`** des inversions.

## Exercice 5 · Partie A — Méthode itérative

En fixant successivement le premier indice, on répartit les couples en groupes que l’on compte séparément.

### Q1

> [!INDICATION]
> a. Pour chaque cas, commencez la lecture à l’indice suivant `i` et comparez les valeurs à `tab[i]`.

> [!INDICATION]
> b. Reformulez ce que caractérise un tour de boucle qui augmente `cpt`. Quel indice reste fixé pendant tout l’appel ?

#### Solution

**a. Valeurs renvoyées**

| Cas | Valeurs examinées à droite de `i` | Valeurs strictement inférieures à `tab[i]` | Résultat |
| --- | --- | --- | ---: |
| 1 | `5, 3, 7` | Aucune | 0 |
| 2 | `3, 7` | `3` | 1 |
| 3 | `2, 6, 4` | `2, 4` | 2 |

**b. Rôle de `fonction1`**

La boucle parcourt les indices à droite de `i` et compte ceux dont la valeur est strictement plus petite. Elle dénombre **les inversions ayant `i` comme premier indice**.

### Q2

> [!INDICATION]
> Dès que le premier indice d’une inversion est connu, `fonction1` sait compter tous les seconds indices qui conviennent. Comment faire varier ce premier indice ?

#### Solution

```python
def nombre_inversion(tab):
    total = 0
    for i in range(len(tab)):
        total += fonction1(tab, i)
    return total


nombre_inversions = nombre_inversion
```

Chaque inversion contribue exactement une fois à `total`, par son premier indice. Au dernier indice, il reste zéro case à examiner. Pour un tableau vide, le total vaut zéro. L’alias reprend le nom au pluriel des exemples.

### Q3

> [!INDICATION]
> Comptez pour chaque `i` combien de valeurs sont à sa droite. Observez comment évolue ce nombre au fil de la boucle externe.

#### Solution

Le coût est **quadratique**, d’ordre $\Theta(n^2)$. Pour $n$ éléments, on fait $n-1$ comparaisons au premier indice, puis une de moins à chaque étape.

$$
N(n) = \frac{n(n-1)}{2}
$$

## Exercice 5 · Partie B — Méthode récursive

« Diviser pour régner » combine des résultats obtenus sur des entrées plus petites. Le cas de base répond directement aux plus petites tailles.

### Q1

> [!INDICATION]
> Pensez à un tri qui découpe le tableau et reconstruit un résultat ordonné en parcourant deux sous-tableaux déjà triés.

#### Solution

Le **tri fusion** est d’ordre $\Theta(n\log n)$ dans le pire cas. À chaque niveau de découpage, les fusions parcourent au total un nombre linéaire d’éléments. Les divisions en deux donnent un nombre de niveaux logarithmique.

### Q2

> [!INDICATION]
> Calculez la taille attendue de la moitié gauche pour des longueurs de 0, 3 et 4. Cherchez une expression qui donne le bon entier dans les trois cas.

#### Solution

```python
def moitie_gauche(tab):
    indice_coupure = (len(tab) + 1) // 2
    return tab[:indice_coupure]
```

La division entière donne la moitié pour une longueur paire. Pour une longueur impaire, l’ajout de 1 fait entrer l’élément central dans la tranche. À longueur zéro, la tranche est vide.

### Q3

> [!INDICATION]
> Quelle valeur peut-on renvoyer directement si le tableau contient moins de deux éléments ?

> [!INDICATION]
> Sur un dessin des deux moitiés, placez les deux indices d’une inversion. Repérez quels couples sont gérés par les appels récursifs et à quels couples sert `nb_inv_tab`.

> [!INDICATION]
> Quand faut-il trier les moitiés pour garder leur ordre d’origine lors des appels récursifs tout en respectant la précondition de `nb_inv_tab` ?

#### Solution

```python
def nb_inversions_rec(tab):
    if len(tab) <= 1:
        return 0

    gauche = moitie_gauche(tab)
    droite = moitie_droite(tab)
    inversions_gauche = nb_inversions_rec(gauche)
    inversions_droite = nb_inversions_rec(droite)

    gauche_triee = tri(gauche)
    droite_triee = tri(droite)
    inversions_croisees = nb_inv_tab(gauche_triee, droite_triee)
    return inversions_gauche + inversions_droite + inversions_croisees
```

Le cas de base couvre les tailles 0 et 1. Au-delà, les moitiés sont strictement plus courtes et les appels récursifs donnent les comptes internes. Trier séparément conserve les inversions croisées puisque les indices de gauche précèdent toujours ceux de droite, et les valeurs présentes dans chaque moitié restent les mêmes. Sur ces moitiés triées, `nb_inv_tab` compte les inversions croisées. **La somme compte chaque inversion une fois.**

Par exemple, pour `[8, 4, 7, 3]`, l’ordre initial donne une inversion interne à gauche et une à droite. Les moitiés triées `[4, 8]` et `[3, 7]` donnent trois inversions croisées. Le total est **5**.

> [!PIEGE]
> Faites le décompte récursif des inversions internes sur les sous-tableaux dans leur ordre d’origine. Le tri intervient au moment de préparer les arguments de `nb_inv_tab`.

## Bilan

- En SQL, tracez les clés utiles avant d’écrire les jointures. Repérez les colonnes à afficher et celles à filtrer.
- Pour tracer des opérations sur une pile, notez le sommet et la valeur renvoyée par chaque retrait.
- Pour les processus, reconstituez la parenté avec les PID et PPID. En routage, calculez les distances selon la métrique demandée.
- Dans un parcours, distinguez les marques de visite et le chemin courant. Dans un comptage récursif, vérifiez le cas de base et la répartition des couples entre les sous-problèmes.
