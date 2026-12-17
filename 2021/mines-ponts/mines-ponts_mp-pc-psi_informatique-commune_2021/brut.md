# Mines-Ponts MP-PC-PSI — Informatique commune 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7f9b39fce35314490995bec006a6a17e05089374#diff-489e33328108b7cc366c49ccfb307323eab5b9baf24912d808e1941e34b4eda3) |

## Présentation du sujet

L’épreuve dure 2 heures, sans calculatrice. Ses 23 questions se répartissent en trois parties indépendantes : interroger une base de randonnées puis exploiter un relevé GPS (Q1 à Q9), simuler un mouvement brownien par la méthode d’Euler (Q10 à Q12), enfin construire des chemins auto-évitants sur une grille carrée (Q13 à Q23).

## Partie I — Randonnée

### Q1
#### Solution

```sql
SELECT COUNT(*) AS nb_participants
FROM Participant
WHERE ne BETWEEN 1999 AND 2003;
```

### Q2
#### Solution

```sql
SELECT diff, AVG(duree) AS duree_moyenne
FROM Rando
GROUP BY diff;
```

La durée moyenne est exprimée en minutes, pour chaque niveau représenté.

### Q3
#### Solution

```sql
SELECT p.pnom
FROM Participant AS p
WHERE p.diff_max < (
    SELECT r.diff
    FROM Rando AS r
    WHERE r.rid = 42
);
```

La comparaison est stricte : un niveau égal au maximum du participant reste admissible.

### Q4
#### Solution

```sql
SELECT DISTINCT a.rid
FROM Rando AS a
JOIN Rando AS b
  ON a.rnom = b.rnom AND a.rid <> b.rid;
```

Chaque ligne `b` appariée témoigne d’une homonymie pour `a`. `DISTINCT` élimine les répétitions de `a.rid` s’il existe plusieurs témoins.

### Q5
#### Solution

```python
def importe_rando(nom_fichier):
    coords = []
    with open(nom_fichier, "r") as fichier:
        fichier.readline()
        for ligne in fichier:
            champs = ligne.strip().split(",")
            coords.append([float(champ) for champ in champs])
    return coords
```

L’en-tête est consommé avant la boucle. L’appel `importe_rando("suivi_rando.csv")` renvoie les quadruplets dans l’ordre du fichier.

### Q6
#### Solution

```python
def plus_haut(coords):
    sommet = coords[0]
    for point in coords:
        if point[2] > sommet[2]:
            sommet = point
    return sommet[:2]
```

En cas d’égalité, la fonction retient le premier point d’altitude maximale.

### Q7
#### Solution

```python
def deniveles(coords):
    positif, negatif = 0.0, 0.0
    for i in range(1, len(coords)):
        dz = coords[i][2] - coords[i - 1][2]
        if dz > 0:
            positif += dz
        else:
            negatif += dz
    return [positif, negatif]
```

Le second cumul est **signé**, donc négatif ou nul.

### Q8
#### Solution

On calcule l’arc à un rayon égal au rayon terrestre en mètres augmenté de l’altitude moyenne. La distance cherchée est l’hypoténuse dont les côtés sont cet arc et la variation d’altitude en valeur absolue.

```python
from math import asin, cos, radians, sin, sqrt

RT = 6371  # km

def distance(c1, c2):
    phi1 = radians(c1[0])
    phi2 = radians(c2[0])
    demi_phi = (phi2 - phi1) / 2
    demi_lambda = radians(c2[1] - c1[1]) / 2

    terme_lat = sin(demi_phi) ** 2
    terme_lon = cos(phi1) * cos(phi2) * sin(demi_lambda) ** 2
    u = min(1.0, max(0.0, terme_lat + terme_lon))

    rayon = 1000 * RT + (c1[2] + c2[2]) / 2
    arc = 2 * rayon * asin(sqrt(u))
    dz = c2[2] - c1[2]
    return sqrt(arc ** 2 + dz ** 2)
```

Le bornage de `u` protège le calcul contre un dépassement dû aux arrondis. Pour les deux premiers points, on obtient environ **16,23 m**.

### Q9
#### Solution

```python
def distance_totale(coords):
    total = 0.0
    for i in range(1, len(coords)):
        total += distance(coords[i - 1], coords[i])
    return total
```

## Partie II — Mouvement brownien d’une petite particule

### Q10
#### Solution

```python
def vma(v1, a, v2):
    assert len(v1) == len(v2)
    return [v1[i] + a * v2[i] for i in range(len(v1))]
```

### Q11
#### Solution

```python
from math import cos, pi, sin
from random import gauss, uniform

MU = 0.0
SIGMA = 1e-8
M = 1e-6
ALPHA = 1e-5
assert MU >= 0 and SIGMA > 0 and M > 0 and ALPHA > 0

def derive(E):
    vx, vy = E[2], E[3]
    theta = uniform(0.0, 2 * pi)
    norme = abs(gauss(MU, SIGMA))
    fx = norme * cos(theta)
    fy = norme * sin(theta)
    ax = (-ALPHA * vx + fx) / M
    ay = (-ALPHA * vy + fy) / M
    return [vx, vy, ax, ay]
```

Les deux composantes de la force aléatoire proviennent de la **même** norme et du **même** angle.

### Q12
#### Solution

La mise à jour d’Euler explicite utilise la dérivée évaluée à l’état courant, une fois par pas.

```python
def euler(E0, dt, n):
    Es = [E0]
    for k in range(n):
        E = Es[-1]
        Es.append(vma(E, dt, derive(E)))
    return Es
```

La liste contient l’état initial et les $n$ nouveaux états, soit **$n+1$ vecteurs**.

## Partie III — Marche auto-évitante

### Q13
#### Solution

```python
def positions_possibles(p, atteints):
    possibles = []
    x, y = p
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        q = [x + dx, y + dy]
        if q not in atteints:
            possibles.append(q)
    return possibles
```

### Q14
#### Solution

Voici un chemin, numéroté dans l’ordre des visites, avec $P_0=(0,0)$. Les traits représentent les pas effectués.

```text
1---2---3
|       |
0   7   4
    |   |
    6---5
```

Au point 7, les quatre voisins sont les points 0, 2, 4 et 6 : aucun prolongement n’est possible.

Colorions la grille en damier. Les quatre voisins du point final sont de la couleur opposée à la sienne. Leurs distances au point final, **comptées en pas le long du chemin**, sont donc quatre entiers impairs positifs distincts. Le plus grand vaut au moins 7. L’exemple atteint cette borne : **la longueur minimale du chemin bloqué est de 7 pas**.

À cette longueur, les quatre voisins sont nécessairement visités aux indices 0, 2, 4 et 6. Deux voisins successifs dans cet ordre ne peuvent être diamétralement opposés : les relier en deux pas imposerait de passer par le point final avant la fin. Ils se succèdent donc autour du point final, dans un sens ou dans l’autre, et les points intermédiaires sont imposés. Depuis l’origine fixée, il y a quatre choix du point final voisin de l’origine et deux sens de parcours : **8 chemins orientés, soit un seul à rotations et réflexions près**.

### Q15
#### Solution

```python
from random import choice

def genere_chemin_naif(n):
    chemin = [[0, 0]]
    for k in range(n):
        possibles = positions_possibles(chemin[-1], chemin)
        if not possibles:
            return None
        chemin.append(choice(possibles))
    return chemin
```

On ne demande pas de prolongement après le $n$-ième pas : le chemin de Q14 est un succès si la longueur demandée est 7.

### Q16
#### Solution

Au moment de choisir le $k$-ième pas, pour $1\le k\le n$, `chemin` contient $k$ points. Les quatre recherches séquentielles coûtent au total $O(k)$. Comme le pas réussit, au moins un voisin est absent : **la recherche de ce voisin examine les $k$ points**. Le coût des recherches est donc aussi minoré par un coût proportionnel à $k$. Le choix parmi au plus quatre voisins est à coût constant, et les ajouts en fin de liste sont à coût constant amorti.

En sommant les coûts proportionnels à $k$ pour les $n$ pas, on obtient :

$$\boxed{T(n)=\Theta(n^2)}$$

### Q17
#### Solution

En abscisse figure la longueur demandée $n$, de 1 à 350. En ordonnée figure **la fréquence d’échec** : le nombre d’appels renvoyant `None`, divisé par 10 000, pour cette longueur.

La probabilité d’échec est nulle jusqu’à $n=7$ inclus et ne peut que croître au sens large : atteindre $n+1$ pas exige d’avoir atteint $n$ pas. Les fréquences mesurées peuvent fluctuer. Sur le graphique, la fréquence d’échec augmente globalement, atteint environ $0{,}8$ vers 100 pas et est proche de 1 vers 250 pas. Lorsque cette proportion est proche de 1, il faut généralement recommencer de nombreuses fois pour obtenir un seul chemin. **La construction gloutonne est mal adaptée aux grandes longueurs.**

### Q18
#### Solution

Pour une liste de $m$ éléments, la complexité optimale dans le pire cas d’un tri par comparaisons est **$\Theta(m\log m)$**. Le **tri fusion** réalise cette complexité.

### Q19
#### Solution

Les points égaux sont consécutifs dans l’ordre lexicographique. On vérifie aussi, dans l’ordre initial, la condition de pas unitaire, déjà garantie pour les chemins produits par pivot.

```python
def est_CAE(chemin):
    if not chemin:
        return False
    for i in range(1, len(chemin)):
        x, y = chemin[i - 1]
        u, v = chemin[i]
        if abs(u - x) + abs(v - y) != 1:
            return False

    tries = sorted(chemin)
    for i in range(1, len(tries)):
        if tries[i] == tries[i - 1]:
            return False
    return True
```

Pour $m$ points à deux coordonnées entières, les deux parcours sont en $O(m)$ et le tri est en $O(m\log m)$. Le coût total dans le pire cas est donc **$O(m\log m)$**, pas supérieur en ordre de grandeur à celui du tri.

### Q20
#### Solution

```python
def rot(p, q, a):
    assert a in (0, 1, 2)
    x, y = p
    dx, dy = q[0] - x, q[1] - y
    if a == 0:
        return [x - dx, y - dy]
    if a == 1:
        return [x - dy, y + dx]
    return [x + dy, y - dx]
```

### Q21
#### Solution

```python
def rotation(chemin, i_pivot, a):
    pivot = chemin[i_pivot]
    nouveau = [p[:] for p in chemin[:i_pivot + 1]]
    for j in range(i_pivot + 1, len(chemin)):
        nouveau.append(rot(pivot, chemin[j], a))
    return nouveau
```

Le préfixe, pivot compris, est copié ; le chemin initial n’est pas modifié.

### Q22
#### Solution

```python
from random import randrange

def genere_chemin_pivot(n, n_rot):
    assert n >= 0 and n_rot >= 0
    assert n_rot == 0 or n >= 2
    chemin = [[k, 0] for k in range(n + 1)]
    for k in range(n_rot):
        while True:
            i_pivot = randrange(1, n)
            a = randrange(0, 3)
            candidat = rotation(chemin, i_pivot, a)
            if est_CAE(candidat):
                chemin = candidat
                break
    return chemin
```

Les pivots ont pour indices 1 à $n-1$ inclus. Un rejet ne modifie pas le chemin et ne compte pas parmi les `n_rot` rotations acceptées.

### Q23
#### Solution

Les trois rotations non nulles envoient le point suivant sur les trois voisins du pivot autres que ce point suivant. L’un de ces voisins est le point précédent. **Exactement un angle sur trois entraîne donc à coup sûr une collision locale** : le demi-tour si les trois points sont alignés, l’un des quarts de tour s’ils forment un coude.

On peut tirer uniformément l’angle parmi les deux codes `a` tels que `rot(pivot, suivant, a) != precedent`, avant de construire le chemin candidat. Les deux angles restants ne sont pas nécessairement admissibles : le test global reste indispensable.

## Bilan

Le relevé GPS se traite segment par segment et l’intégration d’Euler état par état. Pour les chemins auto-évitants, les recherches séquentielles rendent quadratique une génération gloutonne réussie. Le pivot conserve la longueur et les pas unitaires ; la validation d’une proposition coûte au plus $O(n\log n)$, mais une rotation acceptée peut demander plusieurs propositions.
