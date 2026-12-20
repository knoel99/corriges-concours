# Bac général Terminale — NSI (spécialité) — jour 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aa16536867e7d4293d81a05583c2ca8a54a71001#diff-5d335d9d5aa41ccb670bc04f808e9b61336f44132abfaa8b65e35e53b6690f51) |

## Présentation du sujet

L’épreuve dure 3 h 30, sans calculatrice ni dictionnaire. Le candidat choisit trois exercices parmi les cinq, tous notés sur 4 points. Les cinq sont corrigés ici.

- **Exercice 1.** La base de données d’un CDI sert à lire des contraintes et à écrire des requêtes SQL. Les premières questions vérifient les clés et le filtrage, puis les jointures relient élèves, livres et emprunts.
- **Exercice 2.** Il faut suivre l’état de processus dans une file, reporter les changements sur la frise de l’annexe et analyser l’acquisition de deux verrous.
- **Exercice 3.** Les premières questions se traitent sur un dessin d’arbre. Les dernières combinent des méthodes récursives et un raisonnement sur la hauteur minimale.
- **Exercice 4.** On suit le mélange d’une liste avec des tirages donnés, puis on transforme un algorithme récursif en boucle.
- **Exercice 5.** On compare le parcours de toutes les sous-séquences à un calcul qui réutilise une somme déjà obtenue à l’indice précédent.

La lecture des cinq exercices aide à choisir ceux où les premières questions sont immédiatement accessibles. Avec environ une heure par exercice choisi, il reste une demi-heure pour la lecture et la vérification. Pour l’exercice 2, prévoir le temps de reporter les instants calculés sur l’annexe à rendre.

## Exercice 1 (4 points)

**Rappel de cours.** Une clé primaire identifie une ligne de façon unique. Une clé étrangère relie une ligne à une table référencée. Dans une requête de sélection, `WHERE` filtre les lignes et `SELECT` indique les colonnes ou les valeurs à renvoyer.

### Q1

> [!INDICATION]
> Repérer la colonne qui sert d’identifiant dans le schéma. Suivre sa valeur dans l’ordre des trois insertions.

#### Solution

La clé primaire est `Eleves.idEleve`. Les deux premières lignes ont pour identifiants `128` et `200`. La base accepte des élèves portant les mêmes nom et prénom tant que leurs identifiants sont distincts. **La troisième insertion échoue**, puisqu’elle tente de créer une nouvelle ligne de clé `128`.

### Q2

> [!INDICATION]
> Dans le schéma d’`Emprunts`, suivre la flèche qui part de l’attribut représentant l’élève.

#### Solution

**La clé étrangère `Emprunts.idEleve` référence la clé primaire `Eleves.idEleve`.** Quand un emprunt est enregistré pour un élève identifié, le système vérifie qu’une ligne de `Eleves` porte cet identifiant. Cette contrainte d’intégrité référentielle empêche l’enregistrement d’un emprunt lié à un élève inconnu.

### Q3

> [!INDICATION]
> Repérer la table où figurent à la fois le titre et l’auteur. Déterminer quelle colonne afficher et sur laquelle filtrer.

#### Solution

Dans `Livres`, `titre` est la colonne à afficher et `auteur` porte la condition. Une seule table suffit.

```sql
SELECT titre
FROM Livres
WHERE auteur = 'Molière';
```

### Q4

> [!INDICATION]
> Imaginer les lignes qui restent après le filtre. Quel calcul `COUNT(*)` effectue-t-il sur ce résultat ?

#### Solution

Le filtre garde les lignes pour lesquelles la classe vaut `'T2'`. La requête renvoie une seule valeur, **l’effectif de la classe T2**. Cet effectif vaut zéro si aucune ligne ne satisfait la condition.

### Q5

> [!INDICATION]
> Distinguer l’attribut à modifier et la condition qui sélectionne l’emprunt concerné.

> [!INDICATION]
> Retrouver dans l’insertion la valeur de la clé primaire et reprendre le format de date employé par le sujet.

#### Solution

La ligne créée porte l’identifiant d’emprunt `640`. Sa date de retour, initialement à `NULL`, prend la valeur `'2020-09-30'`.

```sql
UPDATE Emprunts
SET dateRetour = '2020-09-30'
WHERE idEmprunt = 640;
```

> [!METHODE]
> Pour une modification qui concerne un enregistrement précis, cibler la clé primaire. Un élève peut effectuer plusieurs emprunts et le même ISBN peut figurer dans plusieurs lignes d’`Emprunts`.

### Q6

> [!INDICATION]
> Déterminer quels couples de lignes peuvent satisfaire à la fois la condition sur les identifiants et celle sur la classe.

> [!INDICATION]
> Imaginer qu’un même élève figure dans deux lignes d’`Emprunts`. Observer quelles colonnes sont concernées par `DISTINCT`.

#### Solution

Le test d’égalité entre les identifiants associe chaque emprunt à l’élève correspondant. Le filtre sur la classe retient les emprunts des élèves de T2. Le résultat est donc **l’ensemble des couples distincts de nom et de prénom des élèves de T2 ayant fait au moins un emprunt**. Les emprunts déjà rendus y contribuent aussi.

`DISTINCT` s’applique aux colonnes affichées. Si deux élèves de T2 portent les mêmes nom et prénom et ont chacun emprunté un ouvrage, ils contribuent au même couple de valeurs.

### Q7

> [!INDICATION]
> Repérer où se trouvent le nom, le prénom et le titre. Chercher une relation qui permette de les réunir.

> [!INDICATION]
> Suivre les deux clés étrangères du schéma pour écrire les conditions de jointure. Placer le filtre sur la table qui contient le titre.

#### Solution

Un emprunt fournit l’identifiant de l’élève et l’ISBN de l’ouvrage. La première jointure retrouve le nom et le prénom de l’emprunteur. La seconde donne accès au titre. Le filtre retient le titre demandé et `DISTINCT` regroupe les occurrences répétées d’un même couple de nom et de prénom.

```sql
SELECT DISTINCT Eleves.nom, Eleves.prenom
FROM Eleves
JOIN Emprunts ON Eleves.idEleve = Emprunts.idEleve
JOIN Livres ON Emprunts.isbn = Livres.isbn
WHERE Livres.titre = 'Les misérables';
```

La condition sur le titre couvre les lignes de `Livres` qui portent ce titre, quel que soit leur ISBN.

## Exercice 2 (4 points)

**Rappel de cours.** Un processus prêt peut s’exécuter dès que l’ordonnanceur le choisit. Un processus bloqué attend un événement, par exemple la fin d’une opération d’entrée-sortie. Dans une file, l’ajout se fait à une extrémité et le retrait à l’autre.

### Q1

> [!INDICATION]
> **a.** Identifier la ressource qu’obtient un processus quand l’ordonnanceur le choisit.
>
> **b.** Partir de chacun des états et chercher un événement qui justifie le passage à un autre état.

#### Solution

**a.** Un processus **élu** détient le processeur et ses instructions sont en cours d’exécution.

**b.** Le schéma se lit ligne par ligne : chaque ligne ci-dessous est une flèche, c’est-à-dire un passage possible d’un état à un autre. Le retour d’« élu » à « prêt » peut se produire, par exemple, à la fin d’un quantum de temps dans un système préemptif.

```text
prêt    → élu       choix par l’ordonnanceur
élu     → prêt      retrait du processeur par l’ordonnanceur
élu     → bloqué    attente d’un événement
bloqué  → prêt      événement attendu survenu
élu     → terminé   fin de l’exécution
```

### Q2

> [!INDICATION]
> **a.** Imaginer une file d’attente où chaque nouvel arrivant se place à l’arrière.
>
> **b.** Se servir de la ligne de C₂ pour commencer la simulation. Quand le processus élu quitte le processeur, regarder quel processus se trouve en tête de file.

> [!INDICATION]
> Pour chacun des processus qui écrit sur le disque, calculer deux valeurs distinctes. Déterminer quand il redevient prêt et combien de millisecondes de processeur il lui reste.

#### Solution

**a.** La réponse est **ii. Premier entré, premier sorti**.

**b.** Dans la frise, chaque processus élu garde le processeur jusqu’à la fin de son exécution ou jusqu’à son blocage. On applique la durée d’écriture donnée à partir de la demande du processus. À la fin de l’écriture, le processus est ajouté en queue de file.

1. À 0 ms, C₁ est élu. Il exécute 40 ms, puis se bloque jusqu’à 240 ms. Il lui reste 60 ms de processeur.
2. À 40 ms, C₂ passe en tête et commence ses 150 ms d’exécution. Il termine à 190 ms, comme sur l’annexe.
3. À 190 ms, C₃ devient élu. Après 20 ms d’exécution, il se bloque de 210 à 220 ms. Il lui reste 60 ms de processeur.
4. À 210 ms, C₄ prend le processeur pour 60 ms. C₃ rejoint la file à 220 ms et C₁ l’y rejoint à 240 ms.
5. À 270 ms, C₄ termine. C₃ est le premier dans la file et termine à 330 ms. C₁ reprend ensuite et termine à 390 ms.

On reporte les intervalles suivants sur l’annexe. Les temps sont en millisecondes et chaque état débute à la borne de gauche.

| Processus | Prêt | Élu | Bloqué | Terminé à partir de |
|---|---|---|---|---:|
| C₁ | 240–330 | 0–40 puis 330–390 | 40–240 | 390 |
| C₂ | 0–40 | 40–190 | — | 190 |
| C₃ | 0–190 puis 220–270 | 190–210 puis 270–330 | 210–220 | 330 |
| C₄ | 0–210 | 210–270 | — | 270 |

> [!METHODE]
> Sur une frise, comparer la durée d’exécution annoncée à la somme des segments « élu ». Pour savoir qui reprend le processeur, noter l’ordre des retours dans la file pendant que celui-ci est occupé.

### Q3

> [!INDICATION]
> **a.** Examiner ce qui se passe si chaque programme a déjà exécuté son premier verrouillage.
>
> **b.** Chercher un ordre d’accès aux ressources qui empêche cette situation.

#### Solution

**a.** Supposons que le programme 1 verrouille `fichier_1` et que le programme 2 verrouille `fichier_2` à son tour. Quand le programme 1 demande `fichier_2`, il doit attendre le programme 2. Celui-ci attend `fichier_1` pour poursuivre. Chaque programme garde un verrou dont l’autre a besoin. **Les deux sont en interblocage.**

**b.** On modifie le programme 2 pour qu’il demande `fichier_1` avant `fichier_2`, comme le programme 1.

```text
Verrouiller fichier_1
Verrouiller fichier_2
Calculs sur fichier_1
Calculs sur fichier_2
Déverrouiller fichier_2
Déverrouiller fichier_1
```

Le processus qui obtient le premier fichier peut obtenir le second. Pour demander le second fichier, l’autre processus doit d’abord attendre la libération du premier. Cet ordre commun d’acquisition supprime l’attente circulaire.

## Exercice 3 (4 points)

**Rappel de cours.** La taille compte les nœuds. La hauteur compte les nœuds sur un chemin maximal de la racine à une feuille. Dans un arbre binaire de recherche, la comparaison avec la clé d’un nœud permet de choisir un sous-arbre entier. Dans les classes du sujet, une référence à `None` indique un sous-arbre absent.

### Q1

> [!INDICATION]
> Pour la taille, compter tous les nœuds, niveau par niveau. Pour la hauteur, choisir une feuille la plus éloignée de la racine et compter les nœuds de son chemin.

#### Solution

**a.** Les niveaux contiennent respectivement un, deux, deux puis deux nœuds. **La taille est 7.**

**b.** Les feuilles 4 et 8 sont sur le niveau le plus bas. Le trajet de 12 à 4 passe successivement par 12, 10, 5 et 4. **La hauteur est 4.**

### Q2

> [!INDICATION]
> Écrire les clés par ordre croissant. Chercher une racine qui laisse suffisamment de place de chaque côté.

> [!INDICATION]
> Après avoir réparti les clés autour de la racine, appliquer le même principe de choix à chacun des deux sous-arbres.

#### Solution

Dans l’ordre croissant, les clés sont 4, 5, 8, 10, 12, 15 et 20. La clé du milieu, 10, laisse trois clés à placer de chaque côté. On prend alors 5 à gauche et 15 à droite comme racines des sous-arbres.

```text
        10
       /  \
      5    15
     / \   / \
    4   8 12 20
```

Cet arbre respecte l’ordre des clés à chaque nœud et a **une hauteur de 3**. Trois niveaux sont nécessaires, car deux niveaux offrent au plus trois places.

### Q3

> [!INDICATION]
> Tracer l’arbre en respectant l’ordre exact des appels à `insere`. Pour chaque clé, reprendre la comparaison depuis la racine et s’arrêter au premier lien vide sur le trajet.

#### Solution

20 devient le fils droit de 10 et 15 se place à gauche de 20. Pour insérer 12, on va à droite depuis 10, à gauche depuis 20 puis à gauche depuis 15. Du côté gauche de la racine, 8 est inséré avant 4, puis 5 est placé à droite de 4.

```text
        10
       /  \
      8    20
     /     /
    4     15
     \    /
      5  12
```

### Q4

> [!INDICATION]
> Repérer l’attribut de `Arbre` qui est un objet de la classe `Noeud`. Quelle méthode de cet objet résout déjà la question ?

#### Solution

L’objet `self.racine` donne accès à l’ensemble de l’arbre. Il possède la méthode `hauteur` fournie dans l’énoncé. Dans la classe `Arbre`, on renvoie donc son résultat.

```python
def hauteur(self):
    return self.racine.hauteur()
```

### Q5

> [!INDICATION]
> Décomposer les nœuds à compter en trois groupes. Déterminer la contribution d’un sous-arbre absent et celle d’une feuille.

#### Solution

Dans la classe `Noeud`, on commence par compter le nœud courant. Pour chacun des sous-arbres présents, un appel récursif donne le nombre de nœuds à ajouter. Sur une feuille, la méthode renvoie directement 1, car les deux tests sont faux.

```python
def taille(self):
    total = 1
    if self.gauche is not None:
        total += self.gauche.taille()
    if self.droit is not None:
        total += self.droit.taille()
    return total
```

Dans la classe `Arbre`, le comptage commence à la racine.

```python
def taille(self):
    return self.racine.taille()
```

> [!METHODE]
> Pour un calcul récursif sur un arbre, déterminer d’abord la contribution locale et la façon de combiner les résultats des enfants. Pour la taille, on ajoute les deux résultats. Pour la hauteur, on retient le plus grand.

### Q6

> [!INDICATION]
> **a.** Calculer combien de nœuds peuvent tenir avec un niveau de moins. À partir de quelle taille un niveau supplémentaire devient-il indispensable ?
>
> **b.** Mettre en relation ce seuil avec les deux méthodes précédentes.

#### Solution

**a.** Si un arbre de hauteur $h$ est bien construit, ses clés doivent être trop nombreuses pour tenir sur $h-1$ niveaux. La capacité de ces niveaux est $2^{h-1}-1$.

Avec un nombre de clés inférieur ou égal à cette capacité, on peut les placer sur $h-1$ niveaux au plus. On construit d’abord une forme d’arbre en remplissant les niveaux depuis la racine. Puis on lui attribue les clés triées dans l’ordre du parcours infixe, c’est-à-dire sous-arbre gauche, racine, sous-arbre droit. Les comparaisons de l’arbre binaire de recherche sont alors satisfaites. Le seuil est le premier entier au-delà de la capacité.

$$\boxed{t_{\min}=2^{h-1}}$$

Pour une hauteur de 3, ce seuil vaut 4. Les sept clés de Q1 peuvent ainsi tenir sur trois niveaux, comme le montre Q2.

**b.** On calcule la hauteur réelle de l’arbre et on vérifie que sa taille rend cette hauteur nécessaire. Le test de comparaison est déjà un booléen.

```python
def bien_construit(self):
    h = self.hauteur()
    return self.taille() >= 2 ** (h - 1)
```

> [!PIEGE]
> La définition porte sur la hauteur minimale possible pour les clés de l’arbre. Un arbre de hauteur 3 peut donc être « bien construit » dès quatre nœuds, même avec des places libres sur son dernier niveau.

## Exercice 4 (4 points)

**Rappel de cours.** Une affectation à une case modifie immédiatement la liste. Pour suivre un appel récursif, relever ce qui change d’un appel au suivant et identifier le cas où la fonction cesse de s’appeler.

### Q1

> [!INDICATION]
> Suivre deux cases contenant des valeurs distinctes. Repérer quelle valeur devient inaccessible dès la première affectation.

#### Solution

Après `lst[i2] = lst[i1]`, la valeur qui occupait la case `i2` a été écrasée. La seconde affectation lit dans `i2` la valeur que la première vient d’y copier. Par exemple, en partant de `[7, 2]` avec les indices 0 et 1, la fonction donnée laisse `[7, 7]`.

Pour obtenir l’échange, on sauvegarde la valeur de la case `i1`, on y copie celle de `i2`, puis on place la valeur sauvegardée en `i2`.

```python
def echange(lst, i1, i2):
    temporaire = lst[i1]
    lst[i1] = lst[i2]
    lst[i2] = temporaire
```

### Q2

> [!INDICATION]
> Vérifier dans la documentation le type du résultat et la façon dont sont traitées les deux bornes.

#### Solution

Les entiers **0, 1, 9 et 10** sont possibles. Les deux bornes sont incluses. `3.5` est exclu parce qu’il n’est pas entier et `11` dépasse la borne supérieure.

### Q3

> [!INDICATION]
> **a.** Regarder l’évolution de `ind` entre deux appels consécutifs et le test qui autorise un nouvel appel.
>
> **b.** Lister les indices des appels, depuis le plus grand indice de la liste jusqu’au cas d’arrêt.

> [!INDICATION]
> **c.** Pour chaque tirage, noter l’indice courant et refaire une copie de la liste après l’échange. Placer chaque affichage à son moment exact.

> [!INDICATION]
> **d.** Remplacer les appels par un parcours décroissant des indices. Repérer l’affichage qui relève du cas d’arrêt.

#### Solution

**a.** Pour `ind > 0`, l’appel suivant reçoit `ind - 1`. Les indices entiers positifs diminuent jusqu’à 0, auquel cas le test est faux. Si l’indice initial est déjà nul ou négatif, l’appel se termine après l’affichage.

**b.** Une liste non vide de longueur $n$ a pour dernier indice $n-1$. Chaque appel supplémentaire correspond à un pas vers 0. Il y a **$n-1$ appels récursifs sans compter l’appel initial**. Avec un seul élément, l’appel initial est déjà le cas d’arrêt.

**c.** Après les deux premiers affichages, `ind` vaut 3 et la liste est `[0, 1, 4, 3, 2]`. Le tirage suivant vaut 1. L’échange place 3 dans la case 1 et 1 dans la case 3. Puis le tirage 2 mène à un échange de la case 2 avec elle-même. Enfin, avec `ind` valant 1 et un tirage de 0, les deux premières cases sont échangées. Le dernier affichage est celui de l’appel d’indice 0.

```text
[0, 3, 4, 1, 2]
[0, 3, 4, 1, 2]
[3, 0, 4, 1, 2]
```

**d.** Dans cette version du mélange de Fisher–Yates, la boucle effectue les tirages et les échanges pour les indices de `ind` à 1. Le `print` hors boucle correspond à l’affichage de l’appel terminal.

```python
from random import randint


def melange_iteratif(lst, ind):
    for i in range(ind, 0, -1):
        print(lst)
        j = randint(0, i)
        echange(lst, i, j)
    print(lst)
```

L’appel `melange_iteratif(lst, len(lst) - 1)` traite toute la liste. Une fois la case `i` traitée, les échanges suivants portent sur les indices plus petits. La valeur à cette position est donc définitive.

## Exercice 5 (4 points)

**Rappel de cours.** Dans cet exercice, une sous-séquence est un intervalle contigu non vide du tableau. Deux indices inclus suffisent à la décrire. Pour réutiliser un résultat intermédiaire, préciser l’ensemble des sous-séquences sur lequel il a été calculé.

### Q1

> [!INDICATION]
> Examiner l’effet d’ajouter une case à un intervalle ou d’en retirer une. Tenir compte du signe commun des valeurs et de l’obligation de conserver au moins un élément.

#### Solution

**a.** Si tous les éléments sont positifs, prolonger une sous-séquence jusqu’aux extrémités du tableau conserve ou augmente sa somme. On choisit **le tableau entier**. Des éléments nuls peuvent donner d’autres sous-séquences de même somme.

**b.** Si tous les éléments sont négatifs, la somme de toute sous-séquence est au plus égale à chacun de ses éléments, puisque les autres termes ont une contribution négative ou nulle. Elle est donc au plus égale au plus grand élément du tableau. **La sous-séquence réduite à ce plus grand élément** réalise cette borne.

### Q2

> [!INDICATION]
> **a.** Les deux bornes doivent être visitées. Vérifier la borne d’arrêt de `range`.
>
> **b.** Pour une valeur fixée de `i`, compter combien de valeurs de `j` déclenchent le test.

> [!INDICATION]
> **c.** Avec chaque nouveau maximum, mémoriser les informations qui permettent de retrouver la sous-séquence. Initialiser ces informations avec l’intervalle dont la somme est déjà mémorisée.

#### Solution

**a.** La boucle part de `i`. Elle s’arrête au terme qui précède `j + 1`, donc après avoir ajouté `lst[j]`. Lorsque `i` et `j` coïncident, elle additionne exactement un élément.

```python
def somme_sous_sequence(lst, i, j):
    somme = 0
    for k in range(i, j + 1):
        somme += lst[k]
    return somme
```

**b.** À chaque couple d’indices visité correspond un test `s > somme_max`. Pour `i` valant 0, il y a dix valeurs de `j`, de 0 à 9. Pour `i` valant 1, il en reste neuf. En continuant jusqu’à `i` valant 9, on obtient

$$\boxed{10+9+\cdots+1=55}$$

**c.** On initialise les bornes mémorisées à 0, ce qui correspond à la somme initiale `lst[0]`. Une amélioration stricte entraîne trois mises à jour. En cas d’égalité, le premier intervalle rencontré dans le parcours est conservé.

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

Pour le tableau exemple, le triplet renvoyé est **`(18, 2, 5)`**.

> [!PIEGE]
> Le triplet initial doit correspondre à une sous-séquence réelle. La somme du premier élément convient même quand tout le tableau est négatif et donne les bornes à stocker dès le départ.

### Q3

> [!INDICATION]
> **a.** Remplir le tableau de gauche à droite. Pour chaque colonne, examiner si la somme précédente permet d’améliorer celle de l’élément seul.

> [!INDICATION]
> **b.** Identifier où se trouve déjà, dans `sommes_max`, le terme utilisé pour calculer celui de l’indice courant.
>
> **c.** Comparer le nombre de valeurs à construire au nombre de couples de bornes parcourus en Q2.b.

#### Solution

**a.** Une sous-séquence qui se termine à l’indice $i$ est soit réduite à l’élément courant, soit obtenue en prolongeant une sous-séquence qui se termine à l’indice précédent. Dans ce second cas, la meilleure extension utilise la plus grande somme de ces sous-séquences. Pour $i$ strictement positif, les deux cas se regroupent en

$$S(i)=\texttt{lst}[i]+\max\bigl(0,S(i-1)\bigr)$$

Le premier terme vaut −8. À l’indice 2, la somme précédente vaut −4, donc on repart de l’élément 6. À l’indice 4, le terme précédent vaut 14 et l’élément courant vaut −6. Il est avantageux de prolonger la sous-séquence et d’obtenir 8.

| Indice $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `lst[i]` | −8 | −4 | 6 | 8 | −6 | 10 | −4 | −4 |
| $S(i)$ | −8 | −4 | 6 | 14 | 8 | **18** | 14 | 10 |

**b.** Avant l’itération d’indice `i`, la liste contient déjà les sommes optimales jusqu’à l’indice `i - 1`. On ajoute la valeur calculée, puis on prend le maximum de la liste complète. Toute sous-séquence a un dernier indice, ce qui justifie ce dernier calcul.

```python
def pgsp2(lst):
    sommes_max = [lst[0]]
    for i in range(1, len(lst)):
        sommes_max.append(lst[i] + max(0, sommes_max[i - 1]))
    return max(sommes_max)
```

**c.** Pour une liste de longueur $n$, on calcule $n-1$ nouveaux termes avec un nombre constant d’opérations par terme, puis on parcourt la liste des sommes pour obtenir le maximum. Le temps total est **linéaire**. La fonction conserve $n$ sommes, comme demandé.

La double boucle de Q2.b effectue un nombre quadratique de comparaisons. Le coût vient aussi des appels à `somme_sous_sequence`. Pour une longueur $k$, il y a $n-k+1$ sous-séquences et chacune demande $k$ additions avec le code de Q2.a. Si $A(n)$ est le nombre d’additions de ce code sur l’ensemble des sous-séquences, on obtient

$$A(n)=1\cdot n+2\cdot(n-1)+\cdots+n\cdot 1$$

$$A(n)=\frac{n(n+1)(n+2)}{6}$$

Le temps de la méthode exhaustive avec ce calcul de somme est donc **cubique**.

## Bilan

- **SQL.** Partir de ce qui identifie une ligne, puis lire les correspondances entre tables. Pour vérifier une jointure, imaginer deux emprunts pour un même élève et observer la multiplicité des lignes obtenues.
- **Processus.** Poser les instants où le processeur se libère et ceux où les attentes prennent fin. Pour un verrouillage, relever les fichiers détenus et les fichiers demandés par chaque programme.
- **Arbres et récursivité.** Revoir le parcours infixe et les cas de sous-arbres absents. Dans une trace d’appels, noter ce que chaque appel reçoit et à quel moment il agit sur l’objet partagé.
- **Parcours de listes.** Vérifier les bornes sur un intervalle d’un seul élément. Pour analyser le coût d’un algorithme, compter les étapes et le travail effectué à chacune, y compris les parcours effectués par les fonctions appelées.
