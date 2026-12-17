# Bac général Terminale — NSI (spécialité) — jour 2 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c55f1462fc943efd7df1355108df7e848e8955b5#diff-6b09cd10cea2186c0d7527435c28e5357b5446c1cbf76c8240bfaa9449706427) |

## Présentation du sujet

L’épreuve du 17 juin 2026 dure **3 h 30**, sans calculatrice. Les **37 questions** se répartissent en trois exercices indépendants, tous obligatoires. Le premier porte sur l’adressage IPv4, le routage et la programmation objet. Le deuxième étudie la représentation et le mélange d’une grille de taquin. Le troisième associe requêtes SQL et parcours de graphe dans une application de covoiturage.

## Exercice 1 (6 points)

### Q1

#### Solution

Le préfixe `/16` conserve les deux premiers octets, `172.16`. Les deux derniers octets sont mis à zéro. L’adresse du réseau est **`172.16.0.0`**.

### Q2

#### Solution

Les 16 bits de la partie machine valent tous 1 à l’adresse de diffusion. Les deux derniers octets valent donc chacun 255. L’adresse de diffusion est **`172.16.255.255`**.

### Q3

#### Solution

Il reste 16 bits pour la partie machine. On retire l’adresse du réseau et celle de diffusion pour calculer le nombre maximal de machines, y compris celles déjà présentes.

$$
\boxed{2^{16}-2=65\,534}
$$

### Q4

#### Solution

R1 est directement relié à R3 et à R4. R2 est à deux sauts par R3 et R5 à deux sauts par R4. **La table RIP de R1 est la suivante.**

| Destination | Passe par | Nombre de sauts |
|---|---|---:|
| R2 | R3 | 2 |
| R3 | R3 | 1 |
| R4 | R4 | 1 |
| R5 | R4 | 2 |

### Q5

#### Solution

Le chemin entre routeurs qui minimise le nombre de sauts est **R1 → R3 → R2**, en deux sauts. Le parcours de bout en bout est **PC A01 → commutateur A → R1 → R3 → R2 → commutateur B → PC B01**.

### Q6

#### Solution

Une fois R3 retiré, R1 a pour seul voisin R4. De là, il faut passer par R5 pour atteindre R2. La route est **R1 → R4 → R5 → R2**, en **trois sauts**.

### Q7

#### Solution

Pour chaque type, on divise $10^8$ par le débit en bit/s.

| Type de connexion | Débit (bit/s) | Coût |
|---|---:|---:|
| Ethernet | $10^7$ | **10** |
| Fast Ethernet | $10^8$ | **1** |
| Fibre | $10^9$ | **0,1** |

### Q8

#### Solution

Tous les coûts étant strictement positifs, un détour qui repasse par un routeur augmente le coût. R1 peut rejoindre directement R4 ou passer par R3. Depuis R3, les deux possibilités sans répétition sont de rejoindre R4 ou d’y parvenir par R2 et R5.

| Chemin | Addition des coûts | Coût total |
|---|---|---:|
| R1 → R4 | $10$ | 10 |
| R1 → R3 → R4 | $0{,}1+1$ | 1,1 |
| R1 → R3 → R2 → R5 → R4 | $0{,}1+10+1+1$ | 12,1 |

OSPF choisit **R1 → R3 → R4**, de coût minimal **1,1**.

### Q9

#### Solution

**L’ajout est inconditionnel.** `ajouter_route` appelle `liste_routes.append(route)` sans consulter `MAX_ROUTES` ni la longueur de la liste. Un sixième appel ajoute donc une sixième route.

### Q10

#### Solution

La méthode ajoute la route lorsque la longueur de la liste est **strictement inférieure** à la capacité.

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

### Q11

#### Solution

Dans la classe `Routage`, on parcourt les routeurs de chaque route, puis on affiche **un séparateur après chaque route**.

```python
    def afficher(self):
        for route in self.routes:
            for routeur in route:
                print(routeur)
            print("---")
```

## Exercice 2 (6 points)

### Partie A — Mélange aléatoire

### Q1

#### Solution

Dans la grille de droite de la figure 1 (PDF, page 6), la troisième ligne est `[2, 10, 9, 4]`. La case demandée est son deuxième élément. **`melangee[2][1]` vaut 10.**

### Q2

#### Solution

La borne supérieure de `range` est exclue. Les bornes 1 et 17 produisent les entiers de 1 à 16.

```python
valeurs = [k for k in range(1, 17)]
```

### Q3

#### Solution

`shuffle` modifie la liste en place et renvoie `None`. On appelle donc la fonction **sans réaffecter** `valeurs`.

```python
shuffle(valeurs)
```

### Q4

#### Solution

Il faut **`n * n` éléments** pour remplir `n` lignes de `n` cases.

```python
assert len(valeurs) == n * n
```

### Q5

#### Solution

Les `i` lignes précédentes occupent `i * n` positions dans la liste aplatie. On ajoute l’indice de colonne `j`.

```python
grille[i][j] = valeurs[i * n + j]
```

### Partie B — Grille résoluble

### Q6

#### Solution

Les trois inversions concernent les couples de valeurs $(16,15)$, $(16,14)$ et $(15,14)$. La tuile vide est dans la dernière ligne, à deux colonnes du coin inférieur droit. On calcule la somme.

$$
3+2=5
$$

La somme étant impaire, **la grille est insoluble**.

### Q7

#### Solution

Dans `[2, 3, 1, 4]`, 2 et 3 précèdent 1. Ce sont les deux seules inversions.

```python
assert compte_inversions([2, 3, 1, 4]) == 2
```

### Q8

#### Solution

La fonction initiale compare les valeurs dans les deux ordres pour toute paire d’indices. Pour respecter la définition d’une inversion, on se limite, pour chaque `i`, aux indices `j` **strictement supérieurs** à `i`.

```python
def compte_inversions(valeurs):
    total = 0
    for i in range(len(valeurs)):
        for j in range(i + 1, len(valeurs)):
            if valeurs[i] > valeurs[j]:
                total = total + 1
    return total
```

### Q9

#### Solution

La case finale a pour indices `(n - 1, n - 1)`. Dans la double boucle, on repère la valeur `num_tuile_vide` et on additionne les écarts de ligne et de colonne.

```python
def distance_tuile_vide(grille, n):
    num_tuile_vide = n * n
    for i in range(n):
        for j in range(n):
            if grille[i][j] == num_tuile_vide:
                return (n - 1 - i) + (n - 1 - j)
```

### Q10

#### Solution

Le nombre d’inversions se calcule sur la **liste aplatie**, et la distance sur la **grille**. La fonction renvoie le test de parité de la somme.

```python
def est_resoluble(valeurs, n):
    grille = en_grille(valeurs, n)
    inv = compte_inversions(valeurs)
    dis = distance_tuile_vide(grille, n)
    return (inv + dis) % 2 == 0
```

### Partie C — Mélange réaliste

### Q11

#### Solution

L’indice 9 correspond à la ligne d’indice 2 et à la colonne d’indice 1. Les indices au-dessus, à gauche, à droite et en dessous sont respectivement 5, 8, 10 et 13. On peut écrire **`[5, 8, 10, 13]`**.

### Q12

#### Solution

Aux lignes 7 à 10, on répète `nb_dep` fois le choix dans `graphe[actuelle]`, puis on copie la tuile voisine dans l’ancienne case vide et on place le vide à l’indice choisi. **La ligne 4 comporte aussi une coquille**. Pour partir de la grille rangée, il faut créer les valeurs de 1 à `n * n`.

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

Chaque échange est autorisé et peut s’annuler. En les annulant dans l’ordre inverse, on retrouve la grille rangée.

## Exercice 3 (8 points)

### Partie A

### Q1

#### Solution

**Deux utilisateurs peuvent avoir le même nom et le même prénom.** Le couple `(nom, prenom)` ne garantit donc pas l’unicité requise pour une clé primaire. L’identifiant `id_utilisateur` distingue les utilisateurs.

### Q2

#### Solution

`inscription.trajet` référence `trajet.id_trajet` et `inscription.passager` référence `utilisateur.id_utilisateur`. Ces attributs référencés étant entiers, **les deux clés étrangères sont entières**.

### Q3

#### Solution

```sql
SELECT COUNT(*)
FROM inscription
WHERE trajet = 1291;
```

Le résultat est **3**, pour les passagers 4, 15 et 38.

### Q4

#### Solution

Le champ `arrivee` donne la destination. Comme `heure` indique seulement la date et l’heure de départ, on suppose que chaque trajet se termine le jour de son départ.

```sql
SELECT *
FROM trajet
WHERE arrivee = 'Nancy'
  AND heure >= '2026-06-19 00:00:00'
  AND heure < '2026-06-20 00:00:00'
ORDER BY heure ASC;
```

Dans l’extrait, on obtient **1292, puis 1293**.

### Q5

#### Solution

```sql
INSERT INTO trajet (id_trajet, depart, arrivee, heure, nb_places, conducteur)
VALUES (1295, 'Nancy', 'Allain', '2026-06-19 17:45:00', 3, 25);
```

### Q6

#### Solution

```sql
UPDATE trajet
SET heure = '2026-06-19 18:40:00'
WHERE id_trajet = 1294;
```

### Q7

#### Solution

**L’inscription du passager 18 référence encore le trajet 1296.** La colonne `inscription.trajet` est une clé étrangère vers `trajet.id_trajet`. Supprimer la ligne du trajet ferait disparaître la ligne référencée par cette inscription. Le gestionnaire refuse donc la suppression pour préserver l’intégrité référentielle.

### Q8

#### Solution

On filtre sur **`trajet.conducteur = 25`** et on relie les inscriptions aux utilisateurs du côté des passagers.

```sql
SELECT DISTINCT utilisateur.nom, utilisateur.prenom
FROM trajet
JOIN inscription ON inscription.trajet = trajet.id_trajet
JOIN utilisateur ON utilisateur.id_utilisateur = inscription.passager
WHERE trajet.conducteur = 25;
```

`DISTINCT` évite de répéter un couple nom-prénom lorsqu’il apparaît pour plusieurs trajets. Sur l’extrait, les couples obtenus sont **Mizab Yasmine, Rey Maxime et Fabre Clément**.

### Partie B

### Q9

#### Solution

On relève les huit arêtes de la figure 2 (PDF, page 14). Chacune apparaît dans **les deux listes de voisinage** de ses extrémités.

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

#### Solution

Une file fonctionne selon le principe **premier entré, premier sorti**. On insère un élément en queue et on extrait en tête le plus ancien des éléments encore présents.

### Q11

#### Solution

Avec les listes de Q9, P1 découvre C, puis A. C fait découvrir P2 et A fait découvrir P3. P2 découvre ensuite M, qui fait découvrir V. Un ordre d’insertion est **P1, C, A, P2, P3, M, V**.

### Q12

#### Solution

La fonction effectue un **parcours en largeur**. La file fait explorer les sommets par distance croissante au départ.

### Q13

#### Solution

On conserve **la plus grande distance rencontrée** dans le dictionnaire. La valeur initiale 0 est la distance du sommet de départ à lui-même.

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

#### Solution

On minimise le plus grand nombre d’arêtes à parcourir par l’une des quatre personnes. On obtient les distances aux domiciles par un parcours en largeur depuis chacun des trois points.

| Rendez-vous | A | M | V | C | Plus grande distance |
|---|---:|---:|---:|---:|---:|
| P1 | 1 | 3 | 4 | 1 | 4 |
| P2 | 1 | 1 | 2 | 1 | 2 |
| P3 | 1 | 1 | 2 | 3 | 3 |

Ces maxima sont aussi les excentricités des trois points, car leurs distances aux autres points de rendez-vous sont au plus égales à 2. **P2 est le meilleur rendez-vous**, avec un trajet d’au plus **deux arêtes** pour chaque personne.

## Bilan

RIP minimise les sauts et OSPF minimise le coût cumulé. Dans le taquin, le critère de parité décide de la résolubilité et les échanges successifs avec une case voisine la garantissent en partant de la grille rangée. Les requêtes de covoiturage exploitent les liens entre clés. Dans le graphe des rendez-vous, le parcours en largeur donne les distances et le minimum des excentricités des trois points est atteint en P2.
