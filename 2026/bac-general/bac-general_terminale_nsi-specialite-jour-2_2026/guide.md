# Bac général Terminale — NSI (spécialité) — jour 2 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c55f1462fc943efd7df1355108df7e848e8955b5#diff-4a963fc3ac01b69e14f52db5edc911b23899e31873a97893a3490dfdc0040662) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure **3 h 30**, sans calculatrice. Les **37 questions** sont réparties en trois exercices indépendants, tous obligatoires.

- **Exercice 1 (6 points).** Lire un préfixe IPv4, comparer les critères de RIP et d’OSPF sur un même réseau, puis écrire une classe qui contrôle la capacité d’une table de routage.
- **Exercice 2 (6 points).** Passer d’une liste aplatie à une grille de taquin, tester sa résolubilité par un calcul de parité et programmer un mélange par déplacements autorisés.
- **Exercice 3 (8 points).** Interroger et modifier une base de covoiturage, puis calculer et exploiter des distances par un parcours de graphe.

Les calculs d’adresses IPv4, les premières corrections du taquin et les requêtes SQL à une seule table permettent d’avancer rapidement. Prévoir environ une heure par exercice de 6 points et 1 h 20 pour le dernier laisse dix minutes de relecture. Les figures sont lues dans le PDF du sujet.

## Exercice 1 (6 points)

Dans une adresse IPv4, chaque octet regroupe huit bits. Le préfixe indique le nombre de bits de la partie réseau, en partant de la gauche. Pour le routage, on représente les routeurs par les sommets d’un graphe et leurs liaisons par ses arêtes.

### Q1

> [!INDICATION]
> Convertir la longueur du préfixe en nombre d’octets entiers. Appliquer ensuite la règle de l’énoncé aux bits restants pour obtenir l’adresse de réseau.

#### Solution

Un préfixe `/16` fixe les deux premiers octets. On recopie donc `172.16` et on met à zéro les 16 bits restants. **L’adresse du réseau local est `172.16.0.0`**, avec le préfixe `/16`.

### Q2

> [!INDICATION]
> Conserver la même partie réseau. Quelle est la valeur décimale d’un octet dont tous les bits sont à 1 ?

#### Solution

Pour la diffusion, les 16 bits de la partie machine valent tous 1. Chacun des deux derniers octets vaut $2^8-1$, soit 255. **L’adresse de diffusion est `172.16.255.255`**.

### Q3

> [!INDICATION]
> Compter les suites binaires possibles dans la partie machine, puis retirer les adresses réservées décrites dans l’énoncé.

#### Solution

Chacun des 16 bits de la partie machine offre deux choix. On retire l’adresse du réseau et celle de diffusion parmi les $2^{16}$ combinaisons. On obtient le nombre maximal de machines, y compris celles déjà présentes.

$$
\boxed{2^{16}-2=65\,534}
$$

### Q4

> [!INDICATION]
> Relever d’abord les routeurs accessibles en un saut à partir de R1. Examiner ensuite leurs voisins pour atteindre les destinations restantes.

#### Solution

Au premier saut, on peut atteindre **R3 ou R4**. Parmi les routeurs encore à atteindre, R2 est voisin de R3 et R5 est voisin de R4. Ils sont donc accessibles en deux sauts. La colonne « Passe par » retient le premier voisin de R1 sur le chemin.

| Destination | Passe par | Nombre de sauts |
|---|---|---:|
| R2 | R3 | 2 |
| R3 | R3 | 1 |
| R4 | R4 | 1 |
| R5 | R4 | 2 |

### Q5

> [!INDICATION]
> Lire l’entrée de R2 dans la table de R1. Ajouter les accès aux deux réseaux locaux, tels qu’ils figurent sur le schéma.

#### Solution

R1 envoie le paquet à R3. R2 est un voisin direct de R3, qui lui transmet le paquet. Le chemin retenu par RIP est **R1 → R3 → R2**, en **deux sauts entre routeurs**. Le parcours complet est **PC A01 → commutateur A → R1 → R3 → R2 → commutateur B → PC B01**.

### Q6

> [!INDICATION]
> Effacer du graphe le routeur en panne et toutes ses liaisons. Repartir de R1 dans le graphe ainsi obtenu.

#### Solution

R1 a désormais pour seul voisin R4. À partir de R4, on peut atteindre R5, puis R2, qui lui est directement relié. La nouvelle route RIP est donc **R1 → R4 → R5 → R2**, en **trois sauts**.

### Q7

> [!INDICATION]
> Substituer le débit de chaque liaison dans la formule. Utiliser la différence des exposants pour diviser deux puissances de dix.

#### Solution

Le débit est déjà donné en bit/s, donc on peut l’utiliser directement au dénominateur.

| Type de connexion | Débit (bit/s) | Calcul | Coût |
|---|---:|---:|---:|
| Ethernet | $10^7$ | $10^8/10^7$ | **10** |
| Fast Ethernet | $10^8$ | $10^8/10^8$ | **1** |
| Fibre | $10^9$ | $10^8/10^9$ | **0,1** |

Avec la formule de l’énoncé, le coût diminue quand le débit augmente. Il est sans unité.

### Q8

> [!INDICATION]
> Reporter les coûts de Q7 sur les arêtes. Pour chaque trajet, additionner les coûts des liaisons empruntées.

> [!INDICATION]
> Examiner les deux sorties de R1. Sur une route de coût minimal, chaque routeur est visité au plus une fois, puisque toute boucle ajoute un coût positif.

#### Solution

Depuis R1, on peut rejoindre directement R4 ou passer d’abord par R3. À partir de R3, on peut choisir R4, ou poursuivre par R2 puis R5 pour atteindre R4 sans revenir sur ses pas. On compare ces trois possibilités.

| Chemin | Addition des coûts | Coût total |
|---|---|---:|
| R1 → R4 | $10$ | 10 |
| R1 → R3 → R4 | $0{,}1+1$ | **1,1** |
| R1 → R3 → R2 → R5 → R4 | $0{,}1+10+1+1$ | 12,1 |

**OSPF retient R1 → R3 → R4**. Le coût très faible de la fibre entre R1 et R3 rend ce trajet à deux sauts moins coûteux que la liaison directe.

### Q9

> [!INDICATION]
> Simuler l’appel à `ajouter_route` lorsque la liste contient déjà cinq routes. Chercher à quel endroit le programme lit la capacité.

#### Solution

À chaque appel, `append` ajoute un élément en fin de liste. `MAX_ROUTES` est défini mais sa valeur ne participe à aucune condition. **À partir d’une liste de cinq routes, un nouvel appel porte donc sa longueur à six.**

### Q10

> [!INDICATION]
> Dans le constructeur, enregistrer le paramètre sur l’objet. Dans la méthode d’ajout, comparer le nombre de routes déjà stockées à cette capacité, en pensant au cas où la dernière place vient d’être occupée.

#### Solution

`self.capacite` mémorise la valeur fournie au constructeur, qui vaut 5 par défaut. La liste vide créée dans le constructeur appartient à l’instance. Chaque appel à `ajouter` vérifie le nombre de places occupées avant d’ajouter la route.

```python
class Routage:
    def __init__(self, capacite=5):
        self.capacite = capacite
        self.routes = []

    def ajouter(self, route):
        if len(self.routes) < self.capacite:
            self.routes.append(route)
        else:
            print("La capacité maximale est atteinte.")
```

> [!PIEGE]
> Avec `<=`, une table qui contient déjà exactement le nombre maximal de routes accepterait encore un ajout.

### Q11

> [!INDICATION]
> Une liste contient les routes et chaque route contient des routeurs. Repérer quelle boucle doit être terminée au moment où le séparateur s’affiche.

#### Solution

La boucle extérieure sélectionne la route à afficher et la boucle intérieure écrit un routeur par ligne. **Le séparateur est placé dans la boucle extérieure, après la boucle intérieure**, ce qui l’affiche aussi après la dernière route, comme dans l’exemple.

```python
    def afficher(self):
        for route in self.routes:
            for routeur in route:
                print(routeur)
            print("---")
```

## Exercice 2 (6 points)

### Partie A — Mélange aléatoire

Le premier indice désigne une ligne, le second une colonne. On obtient la liste aplatie en lisant chaque ligne de gauche à droite. Un exemple sur deux lignes suffit souvent à repérer une erreur d’indice.

### Q1

> [!INDICATION]
> Lire les deux indices dans l’ordre en numérotant les lignes et les colonnes à partir de zéro.

#### Solution

`melangee[2]` désigne la troisième ligne de la grille de droite (PDF, page 6), `[2, 10, 9, 4]`. L’indice 1 sélectionne son deuxième élément. **`melangee[2][1]` vaut 10.**

### Q2

> [!INDICATION]
> Choisir la première valeur produite par `range` et tenir compte de l’exclusion de la borne de fin.

#### Solution

`range(16)` commence à 0 et s’arrête à 15. Pour commencer à 1 et inclure 16 dans le résultat, il faut donner 1 comme début et 17 comme borne exclue.

```python
valeurs = [k for k in range(1, 17)]
```

### Q3

> [!INDICATION]
> La documentation dit que la liste est mélangée en place. Distinguer l’effet de l’appel sur cette liste de la valeur renvoyée par l’appel.

#### Solution

`shuffle(valeurs)` réordonne les éléments dans la liste passée en argument et renvoie `None`. L’affectation initiale associe donc le nom `valeurs` à `None` après le mélange. **Il suffit d’appeler `shuffle` sans affectation.**

```python
shuffle(valeurs)
```

### Q4

> [!INDICATION]
> Traduire « `n` lignes de `n` cases » en un nombre total d’éléments et le comparer à la longueur de l’argument.

#### Solution

La taille attendue est **`n * n`**. L’assertion vérifie cette taille avant la création de la grille. Si la condition est fausse, l’appel s’arrête en levant une exception.

```python
assert len(valeurs) == n * n
```

### Q5

> [!INDICATION]
> Dans la liste aplatie, compter les éléments des lignes qui précèdent la ligne `i`. Il reste à se déplacer jusqu’à la colonne `j` dans cette ligne.

#### Solution

La ligne `i` commence à l’indice `i * n`, car chacune des `i` lignes précédentes utilise `n` valeurs. La case cherchée se trouve à l’**indice `i * n + j`**. Par exemple, pour `n == 2`, la case `grille[1][0]` prend la valeur à l’indice 2, qui est 3 dans l’exemple. Avec l’assertion de Q4, la fonction est la suivante.

```python
def en_grille(valeurs, n):
    assert len(valeurs) == n * n
    grille = [[0 for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            grille[i][j] = valeurs[i * n + j]
    return grille
```

Ainsi, l’appel de l’énoncé renvoie **`[[1, 2], [3, 4]]`**.

### Partie B — Grille résoluble

Une inversion est une paire de positions prise dans l’ordre de lecture, avec une valeur plus grande à la première position. Pour calculer une distance de déplacement sur la grille, on additionne les nombres de pas horizontaux et verticaux.

### Q6

> [!INDICATION]
> Chercher les inversions dans l’ordre de la liste aplatie en comptant la valeur qui code le vide. Repérer séparément les mouvements nécessaires pour amener le vide en bas à droite.

#### Solution

Les valeurs 1 à 13 sont dans l’ordre et inférieures à toutes les valeurs qui les suivent. Les trois inversions sont donc les couples d’indices **$(13,14)$, $(13,15)$ et $(14,15)$**. Les couples de valeurs correspondants sont respectivement `(16, 15)`, `(16, 14)` et `(15, 14)`.

La tuile vide passe de la colonne d’indice 1 à celle d’indice 3 dans la dernière ligne. On additionne les trois inversions et les deux pas horizontaux.

$$
3+2=5
$$

Le critère de l’énoncé donne une grille **insoluble**, car la somme est impaire.

### Q7

> [!INDICATION]
> Construire une liste où une petite valeur est précédée de deux valeurs plus grandes. Vérifier les autres couples d’indices.

#### Solution

Dans `[2, 3, 1, 4]`, les deux paires d’indices qui conviennent sont $(0,2)$ et $(1,2)$. On attend **2**.

```python
assert compte_inversions([2, 3, 1, 4]) == 2
```

### Q8

> [!INDICATION]
> Comparer les deux conditions de la définition d’une inversion avec celles du code. Pour un indice `i` fixé, déterminer le premier `j` à examiner.

#### Solution

Pour deux valeurs distinctes, le code initial teste les deux ordres et trouve toujours une inégalité vraie. Il renvoie donc 6 avec quatre valeurs distinctes, même pour une liste rangée. On rétablit la contrainte **`i < j`** en commençant la boucle interne à `i + 1`.

```python
def compte_inversions(valeurs):
    total = 0
    for i in range(len(valeurs)):
        for j in range(i + 1, len(valeurs)):
            if valeurs[i] > valeurs[j]:
                total = total + 1
    return total
```

Les deux tests distinguent maintenant une liste ordonnée, de résultat 0, et celle de Q7, de résultat 2.

### Q9

> [!INDICATION]
> Trouver d’abord la case qui contient le code de la tuile vide. Écrire ensuite l’indice de la dernière ligne et celui de la dernière colonne avec `n`.

#### Solution

La double boucle parcourt la grille ligne par ligne jusqu’à la tuile vide. Lorsque `grille[i][j]` vaut `n * n`, on a trouvé le vide. Pour atteindre le coin inférieur droit, la ligne doit passer de `i` à `n - 1` et la colonne de `j` à `n - 1`. Les deux écarts sont positifs ou nuls. On peut retourner leur somme dès que la tuile vide est repérée, puisqu’elle est unique.

```python
def distance_tuile_vide(grille, n):
    num_tuile_vide = n * n
    for i in range(n):
        for j in range(n):
            if grille[i][j] == num_tuile_vide:
                return (n - 1 - i) + (n - 1 - j)
```

### Q10

> [!INDICATION]
> Choisir pour chaque calcul la représentation attendue en paramètre. Traduire ensuite le test « la somme est paire » avec l’opérateur de reste.

#### Solution

Le comptage se fait sur `valeurs` et la distance se calcule sur `grille`. Le reste de la division de la somme par deux doit être nul. La comparaison fournit directement le booléen à renvoyer.

```python
def est_resoluble(valeurs, n):
    grille = en_grille(valeurs, n)
    inv = compte_inversions(valeurs)
    dis = distance_tuile_vide(grille, n)
    return (inv + dis) % 2 == 0
```

Une grille rangée donne `True`, car les deux quantités valent zéro. La grille de Q6 donne `False`.

### Partie C — Mélange réaliste

Un sommet du graphe représente une case. Sa liste d’adjacence contient les indices des cases que la tuile vide peut atteindre en un glissement.

### Q11

> [!INDICATION]
> Retrouver la ligne et la colonne d’une case avec le quotient et le reste de la division de son indice par la largeur. Examiner ensuite les voisins horizontaux et verticaux.

#### Solution

La division de 9 par 4 donne un quotient de 2 et un reste de 1. La case est donc en troisième ligne et deuxième colonne. Ses quatre voisines ont pour indices 5 au-dessus, 8 à gauche, 10 à droite et 13 en dessous. Une liste possible est **`[5, 8, 10, 13]`**. L’ordre est libre.

### Q12

> [!INDICATION]
> À chaque étape, choisir une case uniquement parmi les voisines de la position actuelle du vide.

> [!INDICATION]
> Suivre les deux cases avant et après un glissement, puis déterminer quand mettre à jour l’indice courant. Tester aussi l’initialisation avec une grille de côté deux et zéro déplacement.

#### Solution

La boucle s’exécute `nb_dep` fois. Dans la liste `graphe[actuelle]`, `choice` prélève un indice voisin. Après les deux écritures, `actuelle = prochaine` mémorise la nouvelle position du vide.

**La ligne 4 du sujet doit aussi être corrigée.** `range(n * n)` produit des valeurs de 0 à `n * n - 1` et omet le code du vide. La liste rangée doit aller de 1 à `n * n` inclus, comme en Q2 pour une grille de taille 4. Voici la fonction avec les lignes 7 à 10 complétées et l’initialisation corrigée.

```python
from random import choice

def melange_graphe(nb_dep, n, graphe):
    valeurs = [i for i in range(1, n * n + 1)]
    num_tuile_vide = n * n
    actuelle = num_tuile_vide - 1
    for k in range(nb_dep):
        prochaine = choice(graphe[actuelle])
        valeurs[actuelle] = valeurs[prochaine]
        valeurs[prochaine] = num_tuile_vide
        actuelle = prochaine
    return en_grille(valeurs, n)
```

> [!METHODE]
> Vérifier que `valeurs[actuelle]` désigne le vide avant et après chaque tour. Les échanges suivent les arêtes du graphe et chacun est réversible. Les rejouer en ordre inverse ramène donc à la grille rangée, quel que soit le tirage.

## Exercice 3 (8 points)

L’application relie des personnes et des trajets par des inscriptions. Dans la seconde partie, on compare des points de rendez-vous avec des distances mesurées en nombre d’arêtes.

### Partie A

Une clé primaire identifie une ligne de manière unique. Une clé étrangère a le type de la clé qu’elle référence et permet de vérifier l’existence de la ligne associée. En SQL, une jointure met en correspondance les lignes selon la condition donnée après `ON`.

### Q1

> [!INDICATION]
> Imaginer deux salariés différents dont les deux attributs proposés ont les mêmes valeurs.

#### Solution

Deux personnes distinctes peuvent être homonymes, y compris sur le couple **`(nom, prenom)`**. Le couple ne peut donc pas servir d’identifiant unique garanti pour une ligne de `utilisateur`. La table utilise **`id_utilisateur`** comme clé primaire.

### Q2

> [!INDICATION]
> Suivre les deux flèches qui partent des attributs de `inscription` et relever le type des clés pointées.

#### Solution

Dans le schéma de la figure 1, `inscription.trajet` référence `trajet.id_trajet`. Pour chaque inscription, cette valeur doit être l’identifiant entier d’un trajet existant. De même, `inscription.passager` référence `utilisateur.id_utilisateur`, l’identifiant entier d’une personne. **Les deux attributs de `inscription` sont donc entiers.**

### Q3

> [!INDICATION]
> Choisir la table où chaque ligne représente l’inscription d’un passager à un trajet. Filtrer sur l’identifiant du trajet avant de compter.

#### Solution

On compte les lignes de `inscription` après sélection de celles où la colonne `trajet` vaut 1291.

```sql
SELECT COUNT(*)
FROM inscription
WHERE trajet = 1291;
```

Les passagers concernés sont 4, 15 et 38. La requête renvoie **3**.

### Q4

> [!INDICATION]
> Choisir la colonne de la ville d’arrivée. Pour la date de départ, prendre un intervalle allant du début de la journée au début du lendemain. Terminer par le tri.

#### Solution

La colonne `heure` indique le départ et la base ne fournit aucun horaire d’arrivée. On suppose donc que chaque trajet se termine le jour de son départ.

On impose la destination Nancy et on filtre la colonne `heure` du 19 juin à minuit inclus au 20 juin à minuit exclu. Ce choix inclut un départ le 19 à `00:00:00`. `ORDER BY heure ASC` classe le résultat de l’heure la plus matinale à la plus tardive sur cette journée.

```sql
SELECT *
FROM trajet
WHERE arrivee = 'Nancy'
  AND heure >= '2026-06-19 00:00:00'
  AND heure < '2026-06-20 00:00:00'
ORDER BY heure ASC;
```

Dans l’extrait, le trajet **1292** part à 7 h 45 et le trajet **1293** à 8 h. Ils apparaissent dans cet ordre.

### Q5

> [!INDICATION]
> Relever toutes les valeurs de la ligne 1295 dans `trajet`. Respecter l’ordre des colonnes annoncé dans l’insertion.

#### Solution

Le trajet 1295 part de Nancy à destination d’Allain le 19 juin à 17 h 45. Il propose trois places et la conductrice a pour identifiant 25. On insère une ligne dans **`trajet`**, en associant chaque valeur à sa colonne.

```sql
INSERT INTO trajet (id_trajet, depart, arrivee, heure, nb_places, conducteur)
VALUES (1295, 'Nancy', 'Allain', '2026-06-19 17:45:00', 3, 25);
```

### Q6

> [!INDICATION]
> Dans la clause `SET`, écrire la date et la nouvelle heure au format de l’extrait. Utiliser la clé primaire pour cibler la ligne à modifier.

#### Solution

Le départ du trajet 1294 est le 19 juin. On donne à `heure` la date complète et **la nouvelle heure 18 h 40**, en limitant l’opération à cet identifiant.

```sql
UPDATE trajet
SET heure = '2026-06-19 18:40:00'
WHERE id_trajet = 1294;
```

> [!PIEGE]
> Une requête `UPDATE` sans clause `WHERE` appliquerait la modification à toutes les lignes de la table.

### Q7

> [!INDICATION]
> Chercher dans la table `inscription` une ligne qui utilise encore l’identifiant 1296. Quel élément du schéma impose que cet identifiant existe dans `trajet` ?

#### Solution

La ligne **`(1296, 18)`** de `inscription` associe le passager 18 au trajet 1296. La colonne `inscription.trajet` est une clé étrangère vers `trajet.id_trajet`. La suppression du trajet laisserait l’inscription avec une référence vers une ligne inexistante. **La contrainte d’intégrité référentielle entraîne donc le refus de la suppression** signalé par l’erreur 1451.

### Q8

> [!INDICATION]
> Partir des trajets de la conductrice recherchée. Suivre la jointure vers les inscriptions, puis celle vers les fiches des passagers.

> [!INDICATION]
> Une personne peut avoir été inscrite à plusieurs trajets. Chercher la clause SQL adaptée à une liste de couples nom et prénom sans répétition.

#### Solution

`trajet.conducteur` sert à sélectionner les trajets de l’utilisatrice 25. La jointure avec `inscription` retrouve les passagers inscrits sur ces trajets. Pour obtenir leur identité, on joint `utilisateur` en utilisant `inscription.passager`. `DISTINCT` retire les répétitions de couples nom et prénom dans le résultat.

```sql
SELECT DISTINCT utilisateur.nom, utilisateur.prenom
FROM trajet
JOIN inscription ON inscription.trajet = trajet.id_trajet
JOIN utilisateur ON utilisateur.id_utilisateur = inscription.passager
WHERE trajet.conducteur = 25;
```

Par exemple, le passager 4 est inscrit aux trajets 1291 et 1295. Son nom apparaît une seule fois dans le résultat. Les couples obtenus sur l’extrait sont **Mizab Yasmine, Rey Maxime et Fabre Clément**.

### Partie B

Dans un graphe non orienté, les deux extrémités d’une arête sont voisines l’une de l’autre. La distance entre deux sommets est le nombre d’arêtes d’un plus court chemin. Les lieux du sujet ont des liaisons aux conditions de parcours comparables, ce qui permet de comparer les déplacements en comptant les arêtes.

### Q9

> [!INDICATION]
> Pour chaque sommet, suivre les traits qui en partent jusqu’à l’autre extrémité et relever les sommets atteints. Vérifier la symétrie des voisinages.

#### Solution

La figure 2 (PDF, page 14) donne les voisinages. **Une arête est inscrite dans les deux sens**. Par exemple, le trait entre V et M donne M dans la liste de V et V dans celle de M.

```python
graphe = {
    "A": ["P1", "P2", "P3"],
    "M": ["P2", "P3", "V"],
    "C": ["P1", "P2"],
    "V": ["M"],
    "P1": ["C", "A"],
    "P2": ["C", "A", "M"],
    "P3": ["A", "M"],
}
```

### Q10

> [!INDICATION]
> Imaginer une file d’attente et se demander qui est servi après deux arrivées successives.

#### Solution

**Le premier entré est le premier sorti**. Une insertion ajoute l’élément en queue. Une extraction retire et renvoie l’élément de tête, qui attend depuis le plus longtemps. La méthode `consulter` permet de lire cette tête en la laissant dans la file.

### Q11

> [!INDICATION]
> Initialiser la file et le dictionnaire avec le sommet de départ. Reprendre l’ordre des listes de Q9 pour examiner les voisins.

> [!INDICATION]
> Marquer chaque voisin dès qu’il reçoit une distance. À l’étape suivante, extraire le plus ancien sommet encore dans la file.

#### Solution

On insère d’abord P1. Les voisins de chaque sommet sont examinés dans l’ordre de sa liste en Q9. La tête de la file est à gauche.

| Sommet extrait | Nouvelles insertions | File après l’étape |
|---|---|---|
| P1 | C, A | C, A |
| C | P2 | A, P2 |
| A | P3 | P2, P3 |
| P2 | M | P3, M |
| P3 | Aucune | M |
| M | V | V |
| V | Aucune | Vide |

On lit donc l’ordre d’insertion **P1, C, A, P2, P3, M, V**. Par exemple, P2 est déjà enregistré au moment où A l’examine, même si P2 attend encore d’être extrait.

### Q12

> [!INDICATION]
> Observer l’ordre dans lequel arrivent les sommets à distance un, puis ceux à distance deux. Identifier le parcours qui procède par couches.

#### Solution

C’est un **parcours en largeur**. Le départ reçoit la distance 0. Quand on extrait un sommet, chacun de ses nouveaux voisins reçoit une distance supérieure de 1 et est inséré en fin de file. La file laisse donc se terminer l’exploration d’une couche avant de traiter la suivante. La première distance enregistrée pour un sommet est celle d’un plus court chemin en nombre d’arêtes.

### Q13

> [!INDICATION]
> Conserver une valeur candidate et la comparer à chaque distance rencontrée. S’appuyer sur la distance d’un sommet à lui-même pour initialiser la variable.

#### Solution

Le graphe de l’exercice est connexe, donc `dico_distance` fournit les distances à tous les sommets. On initialise la plus grande distance à 0, puis on la remplace chaque fois qu’on lit une distance plus grande. Après la dernière comparaison, elle est **l’excentricité** du sommet.

```python
def excentricite(graphe, sommet):
    dico = dico_distance(graphe, sommet)
    distance_maximale = 0
    for distance in dico.values():
        if distance > distance_maximale:
            distance_maximale = distance
    return distance_maximale
```

### Q14

> [!INDICATION]
> Lancer le parcours en largeur depuis chacun des points de rendez-vous. Garder les distances aux quatre domiciles.

> [!INDICATION]
> Si l’on veut limiter le trajet de la personne qui doit parcourir le plus d’arêtes, quelle valeur faut-il comparer entre les trois candidats ?

#### Solution

L’indicateur choisi est **le maximum des quatre distances aux domiciles**. Pour P1, Valérie est à quatre arêtes par un plus court chemin tel que P1 → C → P2 → M → V. Depuis P2, A, M et C sont voisins directs, et V s’atteint en deux arêtes via M. Depuis P3, le domicile le plus éloigné est celui de Clément, à trois arêtes par exemple via A puis P1.

| Rendez-vous | A | M | V | C | Plus grande distance |
|---|---:|---:|---:|---:|---:|
| P1 | 1 | 3 | 4 | 1 | 4 |
| P2 | 1 | 1 | 2 | 1 | **2** |
| P3 | 1 | 1 | 2 | 3 | 3 |

Les points de rendez-vous sont à deux arêtes les uns des autres, donc les maxima du tableau donnent aussi les excentricités du graphe. Le plus petit de ces maxima vaut 2. **Il faut choisir P2**, qui garantit à chacun un trajet d’au plus deux arêtes.

## Bilan

- Pour un routage, identifier la quantité à minimiser avant d’examiner les chemins. Un nombre de sauts se compte, alors qu’un coût de chemin s’obtient en additionnant les poids des liaisons.
- Pour une liste représentant une grille, déterminer la position de début de chaque ligne et vérifier l’accès avec un petit exemple. Dans une boucle qui déplace la tuile vide, suivre à la fois sa valeur dans la liste et la variable qui mémorise son indice.
- Pour une requête SQL, repérer la table qui fournit les lignes à compter ou à modifier. Pour une jointure, relier explicitement chaque clé étrangère à sa clé référencée et vérifier ce qui détermine les doublons du résultat.
- Pour trouver des plus courts chemins en nombre d’arêtes, tenir à jour la file et le dictionnaire des sommets découverts. Pour décider d’un rendez-vous à partir de ces distances, préciser la quantité qu’on cherche à minimiser.
