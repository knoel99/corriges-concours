# Bac général Terminale — NSI (spécialité) — jour 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/680a1b7ba99b58789083563416734a8be1580454#diff-47df92067896164f420498325d916069ec9a6377fb69ed0bd56f8d6427f0459e) |

## Présentation du sujet

L’épreuve du 21 mars 2023 dure 3 h 30 et se déroule sans calculatrice. Les trois exercices sont obligatoires.

- **Exercice 1 (3 points).** Calculer le nombre de sauts pour RIP et comparer des chemins pondérés pour OSPF.
- **Exercice 2 (3 points).** Manipuler les clés primaires, les sélections, les insertions et les jointures sur une base de vols spatiaux.
- **Exercice 3 (6 points).** Rechercher des identifiants dans un arbre binaire, puis gérer un historique à l’aide d’une file.

Les requêtes sur une seule table et les premières questions sur l’arbre et la file sont courtes. Garder du temps pour justifier le chemin OSPF et vérifier la restauration des files. En cas de blocage, lire une indication puis réessayer avant de consulter la solution.

## Exercice 1 (3 points)

**Rappel de cours.** Les routeurs sont les sommets du graphe et les liaisons en sont les arêtes. Un saut franchit une liaison. Avec RIP, chaque liaison compte pour un saut. Dans le graphe pondéré utilisé pour OSPF, chaque liaison apporte son propre coût au total.

### Q1

> [!INDICATION]
> Pour chaque origine, relever sur la figure 2 les voisins directement reliés. Cela donne la première couche de destinations.

> [!INDICATION]
> Construire chaque couche en visitant les voisins de la précédente. Inscrire un routeur lors de sa première découverte.

#### Solution

Pour B, la première couche contient A et G. Leurs voisins donnent la deuxième couche, formée de D, E, F et H. C apparaît ensuite, via D ou H. On procède de même depuis F en partant de ses voisins A et E.

**Tables de coûts RIP**

| Destination | Depuis B | Depuis F |
| --- | ---: | ---: |
| A | 1 | 1 |
| B | — | 2 |
| C | 3 | 3 |
| D | 2 | 2 |
| E | 2 | 1 |
| F | 2 | — |
| G | 1 | 2 |
| H | 2 | 3 |

> [!METHODE]
> Cette exploration par couches est un parcours en largeur. À la couche de rang k, on découvre exactement les sommets dont la distance minimale à l’origine vaut k.

### Q2

> [!INDICATION]
> Partir du coût lu dans la table de F et examiner les voisins de H pour repérer les derniers sauts possibles.

> [!INDICATION]
> Pour chaque voisin de H assez proche de F, remonter par des liaisons qui diminuent la distance à F d’un saut à chaque étape.

#### Solution

Il faut **trois sauts** pour atteindre H depuis F. G et C sont les voisins de H. Seul G est à deux sauts de F, via A ou E. Passer par C prendrait au moins quatre sauts. Les deux chemins minimaux sont donc **F → A → G → H** et **F → E → G → H**.

> [!METHODE]
> Pour énumérer tous les chemins minimaux, conserver tous les prédécesseurs possibles à chaque couche. Ici A et E permettent tous les deux d’atteindre G en deux sauts.

### Q3

> [!INDICATION]
> Dans une table RIP, quel coût caractérise un voisin direct ? L’utiliser pour placer les liaisons de Z.

> [!INDICATION]
> Pour vérifier chaque ligne de la table, considérer les premiers sauts possibles depuis Z puis compter les sauts restants dans le graphe initial.

#### Solution

Le coût 1 désigne un voisin direct de Z. On ajoute **Z–C et Z–H** au graphe initial.

```text
      B
     / \
    A---G---------------H
    | \  \              |\
    |  F--E             | Z
    |                   |/
    D-------------------C
```

On note $d_0$ la distance en sauts dans le graphe initial. Un chemin minimal effectue un saut vers C ou H puis poursuit dans ce graphe, car revenir vers Z ajouterait un détour.

$$
d(Z,X) = 1 + \min\{d_0(C,X), d_0(H,X)\}
$$

| Destination X | Depuis C dans le graphe initial | Depuis H dans le graphe initial | Depuis Z |
| --- | ---: | ---: | ---: |
| A | 2 | 2 | 3 |
| B | 3 | 2 | 3 |
| C | 0 | 1 | 1 |
| D | 1 | 2 | 2 |
| E | 3 | 2 | 3 |
| F | 3 | 3 | 4 |
| G | 2 | 1 | 2 |
| H | 1 | 0 | 1 |

Par exemple, après le premier saut, l’accès à F coûte trois sauts depuis C par D et A, ou trois sauts depuis H par G et E. Le coût total est donc 4. La dernière colonne reproduit toute la table de Z.

### Q4

> [!INDICATION]
> Sur la figure 3, commencer par les liaisons qui arrivent à H. Repérer celle dont le seul coût donne déjà une borne sur le coût du trajet.

> [!INDICATION]
> Pour l’autre arrivée, remonter par les liaisons imposées jusqu’au premier routeur que l’on peut atteindre par plusieurs chemins depuis B.

#### Solution

Sur la figure 3, les coûts sont positifs. Supprimer une boucle réduit le coût, donc on examine les chemins qui visitent chaque routeur au plus une fois.

- **Arrivée par G.** La dernière liaison G–H coûte 100. Le trajet B → G → H coûte 101 et tout trajet par cette dernière liaison coûte au moins 101.
- **Arrivée par C.** La fin A → D → C → H est imposée, car D et C ont chacun deux liaisons. Cette fin coûte 30. Il reste à atteindre A depuis B.

Depuis B, on atteint A directement ou par G. Depuis G, les deux choix passent directement vers A ou continuent par E et F.

| Chemin de B à A | Coût |
| --- | ---: |
| B → A | 10 |
| B → G → A | 11 |
| B → G → E → F → A | 4 |

En prolongeant le préfixe de coût 4 par les trois liaisons de coût 10, on obtient **B → G → E → F → A → D → C → H**, de **coût 34**.

> [!PIEGE]
> Compter les sauts donne le coût RIP. Pour OSPF, relever le poids de chaque liaison empruntée, puis additionner ces poids.

## Exercice 2 (3 points)

**Rappel de cours.** Plusieurs lignes peuvent partager une valeur de clé étrangère, comme les équipiers d’un vol. En SQL, `WHERE` filtre les lignes, `SELECT` indique les valeurs à renvoyer et `JOIN ... ON ...` associe les lignes selon la condition de jointure.

### Q1

> [!INDICATION]
> Formuler la propriété qui permet de retrouver une ligne par sa clé. Vérifier cette propriété dans `Astronaute` après l’insertion proposée.

> [!INDICATION]
> Pour `Fusee`, s’appuyer sur l’ordre des colonnes et sur le type des valeurs affichées pour chacune.

#### Solution

**a.** Une **clé primaire** est un attribut ou un ensemble d’attributs renseignés qui identifient chaque ligne de manière unique. Pour une clé composée, l’unicité porte sur la combinaison des valeurs.

**b.** La ligne de Mathias Maurer a déjà pour identifiant **3**. L’insertion avec `id_astronaute = 3` crée un doublon de la clé primaire, même avec un autre nom et un autre prénom.

**c.** Le schéma est `Fusee (id_fusee : INT, modele : TEXT, constructeur : TEXT, nb_places : INT)`. **`id_fusee`** est la clé primaire.

### Q2

> [!INDICATION]
> Pour la première requête, faire le filtre sur la colonne `constructeur` avant de compter les lignes.

> [!INDICATION]
> Pour les deux requêtes à écrire, distinguer les colonnes à renvoyer, la condition sur le nombre de places et la colonne qui fixe l’ordre des résultats.

#### Solution

**a.** La condition sur `constructeur` retient Falcon 9 et Starship. `COUNT(*)` compte les lignes retenues et renvoie **2**.

**b.** « Au moins quatre » inclut quatre. La condition porte sur `nb_places` et la requête renvoie les deux colonnes demandées.

```sql
SELECT modele, constructeur
FROM Fusee
WHERE nb_places >= 4;
```

**c.** Le tri alphabétique se fait sur le nom. `ORDER BY nom` utilise par défaut l’ordre croissant.

```sql
SELECT nom, prenom
FROM Astronaute
ORDER BY nom;
```

### Q3

> [!INDICATION]
> Pour les insertions, relever les identifiants de la fusée et des astronautes, puis identifier la valeur commune aux lignes du nouvel équipage.

> [!INDICATION]
> Pour la recherche, partir de la table qui porte la date et suivre les colonnes qui relient un vol à son équipage, puis un équipier à son nom.

#### Solution

**a.** Le vol 5 utilise la fusée 3, Soyouz. Dans `Equipe`, on associe le vol 5 à l’astronaute 1, Thomas Pesquet, puis à l’astronaute 4, Megan McArthur.

```sql
INSERT INTO Vol VALUES (5, 3, '12/04/2023');
INSERT INTO Equipe VALUES (5, 1);
INSERT INTO Equipe VALUES (5, 4);
```

On insère le vol avant les lignes qui y sont rattachées. La table imprimée contient déjà plusieurs lignes ayant le même `id_vol`. Le soulignement de cette colonne seule est donc incompatible avec les données. Pour identifier chaque affectation, on retient la clé composée **`(id_vol, id_astronaute)`**.

**b.** La date demandée désigne le vol 2 dans `Vol`. La jointure sur `id_vol` retient ses lignes d’équipage, qui portent les identifiants d’astronautes 1 et 3. La seconde jointure utilise `id_astronaute` pour retrouver leurs noms et prénoms.

```sql
SELECT Astronaute.nom, Astronaute.prenom
FROM Vol
JOIN Equipe ON Vol.id_vol = Equipe.id_vol
JOIN Astronaute ON Equipe.id_astronaute = Astronaute.id_astronaute
WHERE Vol.Date = '25/10/2022';
```

La requête renvoie **PESQUET Thomas** et **MAURER Mathias**.

> [!METHODE]
> Avant d’écrire une jointure, repérer la table qui contient le filtre, celle qui contient les colonnes à afficher et les identifiants communs. La table `Equipe` permet ici de parcourir les associations entre vols et astronautes.

## Exercice 3 (6 points) — Partie 1

**Rappel de cours.** Dans un arbre binaire de recherche, toutes les clés d’un sous-arbre gauche sont plus petites que celle du nœud, et toutes celles du sous-arbre droit sont plus grandes. On compare ici les chaînes selon l’ordre lexicographique, en regardant le premier caractère où elles diffèrent.

### Q1

> [!INDICATION]
> Compter les nœuds de l’arbre entier pour une grandeur, puis les nœuds sur un plus long trajet de la racine à une feuille pour l’autre.

#### Solution

L’arbre contient cinq nœuds, donc sa **taille est 5**. Les chemins les plus longs passent par `annieji`. Celui qui se termine en `celine` comporte trois nœuds, donc la **hauteur est 3**.

> [!PIEGE]
> L’énoncé mesure la hauteur en nœuds. Il faut donc compter la racine et la feuille, ce qui donne trois nœuds pour un chemin de deux arêtes.

### Q2

> [!INDICATION]
> Repartir de la racine pour chaque insertion. À chaque comparaison, descendre vers le côté où la valeur pourrait se trouver et s’arrêter au premier emplacement vide.

#### Solution

`davidbg` précède `dfifi`, car leurs deuxièmes lettres diffèrent et `a` précède `f`. On descend à gauche, puis à droite de `annieji` et à droite de `celine`, où l’on insère `davidbg`.

`papicoeur` suit `dfifi` et `helene`, d’après le premier caractère. On descend deux fois à droite pour insérer `papicoeur` comme fils droit de `helene`.

```text
dfifi
├── gauche : annieji
│   ├── gauche : aalice
│   └── droite : celine
│       └── droite : davidbg
└── droite : helene
    └── droite : papicoeur
```

### Q3

> [!INDICATION]
> Pour que les clés apparaissent dans l’ordre croissant, déterminer quand visiter la racine par rapport aux clés plus petites et plus grandes.

#### Solution

**C — Parcours en profondeur dans l’ordre infixe.** Sur chaque sous-arbre, on visite le côté gauche, puis on lit la racine, puis on visite le côté droit. En répétant le même raisonnement à chaque nœud, on lit les valeurs dans l’ordre croissant.

Après les deux insertions, ce parcours lit successivement `aalice`, `annieji`, `celine`, `davidbg`, `dfifi`, `helene` et `papicoeur`.

### Q4

> [!INDICATION]
> Repérer l’issue du test d’égalité à la racine, puis utiliser l’ordre des clés pour choisir un seul sous-arbre à chaque appel.

> [!INDICATION]
> Relire la valeur que `sg()` ou `sd()` renvoie lorsque le sous-arbre manque. Prévoir une issue pour ce cas avant l’appel récursif.

#### Solution

À la ligne 5, la racine porte l’identifiant, donc on renvoie `True`. On cherche à droite si l’identifiant dépasse la racine, et à gauche s’il lui est inférieur. Si la branche choisie manque, on renvoie `False`.

```python
def present(self, identifiant):
    if self.est_vide():
        return False
    elif self.racine() == identifiant:
        return True
    elif self.racine() < identifiant:
        return self.sd().present(identifiant) if self.sd() is not None else False
    else:
        return self.sg().present(identifiant) if self.sg() is not None else False
```

Python évalue d’abord la condition de l’expression `... if ... else ...`. L’appel récursif a donc lieu uniquement s’il existe un sous-arbre.

> [!METHODE]
> Tester une recherche sur la racine, sur un identifiant placé plus bas et sur un identifiant absent. Ce dernier cas doit pouvoir aboutir à une branche manquante.

## Exercice 3 — Partie 2

**Rappel de cours.** Dans une file, le premier élément entré est le premier sorti. Ici, la queue est à gauche et la tête à droite. On enfile à gauche et on défile à droite.

### Q5

> [!INDICATION]
> Repartir de la file donnée pour chaque sous-question. Repérer le côté de la tête avant de simuler un défilement.

> [!INDICATION]
> Pour construire `f2`, suivre les valeurs dans l’ordre de la liste et placer chaque nouvelle arrivée du côté de la queue.

#### Solution

**a.** `f1` contient quatre chaînes. `est_vide(f1)` renvoie **`False`**.

**b.** `defiler(f1)` retire `'file'`. `'2023'` devient la tête à droite.

```text
'bac' 'nsi' '2023'
```

**c.** `'castor'`, arrivé en premier, occupe la tête. `'poule'`, arrivé en dernier, occupe la queue.

```text
'poule' 'python' 'castor'
```

### Q6

> [!INDICATION]
> Examiner ce que la ligne 5 exige de `f`, puis choisir quand la première boucle doit continuer.

> [!INDICATION]
> Un élément retiré doit être compté une fois et conservé pour le second transfert. Regarder la file que parcourt la deuxième boucle.

#### Solution

Tant que `f` contient des éléments, on retire sa tête, on ajoute 1 au compteur et on enfile l’élément dans `g`. Ensuite on retire successivement les têtes de `g` et on les enfile dans `f`.

```python
def longueur(f):
    resultat = 0
    g = creer_file()
    while not est_vide(f):
        elt = defiler(f)
        resultat = resultat + 1
        enfiler(g, elt)
    while not est_vide(g):
        enfiler(f, defiler(g))
    return resultat
```

La file `g` restitue les éléments dans leur ordre de sortie de `f`. On les réinsère donc dans l’ordre initial. Pour `f1`, les sorties sont `'file'`, `'2023'`, `'nsi'`, `'bac'` pendant chacun des deux transferts. Le compteur vaut **4**. Pour une file vide, les deux boucles sont sautées et la fonction renvoie **0**.

### Q7

> [!INDICATION]
> Pour chaque chaîne, vérifier d’abord le test sur sa longueur. Si le code entre dans la boucle, chercher un caractère de la liste donnée.

#### Solution

La fonction exige au moins huit caractères et la présence d’au moins un caractère parmi `!`, `#`, `@`, `;` et `:`.

| Chaîne | Longueur | Issue du programme |
| --- | ---: | --- |
| `'best@'` | 5 | Le premier test renvoie `False`. |
| `'paptap23'` | 8 | La boucle se termine sans trouver de caractère de la liste et la fonction renvoie `False`. |
| `'2!@59fgds'` | 9 | La boucle trouve `!` et renvoie `True`. |

La réponse est **C — `'2!@59fgds'`**.

### Q8

> [!INDICATION]
> Comparer les tailles des deux files initiales. Déterminer dans quel cas l’enfilage ferait dépasser la capacité.

> [!INDICATION]
> La tête porte l’élément arrivé le plus tôt. Choisir l’opération qui libère cette place dans la file pleine.

#### Solution

Avec trois éléments au départ, on retire d’abord la tête. On enfile ensuite le nouveau mot, que la file ait été pleine ou non.

```python
def ajouter_mot(f, mdp):
    if longueur(f) == 3:
        defiler(f)
    enfiler(f, mdp)
```

On obtient `'super' 'bac' 'nsi'` dans le premier exemple après avoir retiré `'2023'`. Dans le second, la place libre permet d’obtenir directement `'super' 'test' 'info'`.

### Q9

> [!INDICATION]
> Identifier la variable qui reçoit l’élément retiré de `f`. Quel test permet de savoir si cet élément est le mot recherché ?

> [!INDICATION]
> Garder un indicateur du résultat tant que les transferts nécessaires à la restauration se poursuivent.

#### Solution

À la ligne 7, on compare `elt` à `mdp`. À la ligne 8, on mémorise une égalité en affectant `True` à `present`.

```python
def mot_file(f, mdp):
    g = creer_file()
    present = False
    while not est_vide(f):
        elt = defiler(f)
        enfiler(g, elt)
        if elt == mdp:
            present = True
    while not est_vide(g):
        enfiler(f, defiler(g))
    return present
```

Pendant le premier transfert, `present` mémorise si l’un des éléments déjà inspectés correspond. Le second transfert restaure `f` avant le retour du résultat.

> [!PIEGE]
> Un `return True` dans la première boucle laisserait une partie des éléments dans `g`. Le retour doit suivre la restauration.

### Q10

> [!INDICATION]
> Écrire les deux conditions d’acceptation dans une même expression booléenne, en lisant le sens de la réponse renvoyée par `mot_file`.

#### Solution

Le mot doit passer `est_valide` et être absent de la file. L’absence est testée par `not mot_file(f, nv_mdp)`.

```python
def modification(f, nv_mdp):
    if est_valide(nv_mdp) and not mot_file(f, nv_mdp):
        ajouter_mot(f, nv_mdp)
        return True
    return False
```

Si le premier test échoue, `and` termine l’évaluation et la file reste dans son état initial. Si le mot est valide mais déjà présent, la recherche restaure la file avant le retour `False`.

## Bilan

- **Routage.** Construire les couches de distance, puis remonter par tous les prédécesseurs possibles pour énumérer les chemins RIP. Pour un graphe pondéré, calculer le coût des chemins et justifier la borne minimale.
- **SQL.** Distinguer les colonnes à afficher, la condition de filtre et les identifiants de jointure. Une table d’équipage représente une ligne par affectation d’un astronaute à un vol.
- **Arbres.** Comparer la clé à la racine pour choisir la branche, prévoir une fin sur une branche absente et utiliser l’infixe pour lire les clés dans l’ordre croissant.
- **Files.** Suivre la tête et la queue selon la convention de l’énoncé. Pour une fonction de consultation, vérifier le résultat renvoyé et l’ordre des éléments après restauration. Pour une mise à jour, tester les cas où la file est vide, partiellement remplie et pleine.
