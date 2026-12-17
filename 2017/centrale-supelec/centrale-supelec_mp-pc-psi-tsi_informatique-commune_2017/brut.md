# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 3 heures et autorise les calculatrices. Elle porte sur la planification des déplacements d’un robot martien : constitution d’une exploration en Python et en SQL, comparaison de la recherche exhaustive et du plus proche voisin, puis construction d’un algorithme génétique. Le trajet commence à la position du robot et **ne comporte pas de retour imposé au départ**.

Les 26 réponses suivent les repères de l’énoncé, en distinguant les questions a) et b) de I.A.1. On dispose de `position_robot()` et des importations suivantes :

```python
import math
import numpy as np
import random
```

## Partie I — Création d’une exploration et gestion des points d’intérêt

**I.A – Génération d’une exploration d’essai**

### Q1
#### Solution

**I.A.1) a) — Choix de points au hasard.** On prend pour zone le carré fermé de coordonnées entières de 0 à `cmax` inclus. En notant $b=\mathrm{cmax}+1$, le numéro $bx+y$ identifie la case $(x,y)$ de manière unique. On tire des numéros sans remise.

```python
def générer_PI(n: int, cmax: int) -> np.ndarray:
    b = cmax + 1
    if cmax < 0 or not (0 <= n <= b*b):
        raise ValueError("Dimensions incompatibles")
    PI = np.empty((n, 2), dtype=int)
    for i, k in enumerate(random.sample(range(b*b), n)):
        PI[i] = divmod(k, b)
    return PI
```

`divmod` restitue le quotient et le reste, donc les deux coordonnées. Les $n$ lignes sont deux à deux distinctes.

### Q2
#### Solution

**I.A.1) b).** Les arguments sont des entiers. Chaque axe comporte `cmax + 1` positions, d’où les conditions :

$$\boxed{\mathrm{cmax}\geq 0 \quad\text{et}\quad 0\leq n\leq(\mathrm{cmax}+1)^2}$$

Si « largeur » désigne plutôt un **nombre de positions** par axe, les coordonnées vont de 0 à `cmax - 1` ; il faut alors prendre `b = cmax` en Q1 et la borne supérieure devient $\mathrm{cmax}^2$.

### Q3
#### Solution

**I.A.2) — Calcul des distances.** On ajoute la position initiale en dernière ligne d’un tableau de travail. La distance euclidienne est symétrique et la diagonale est nulle.

```python
def calculer_distances(PI: np.ndarray) -> np.ndarray:
    n = len(PI)
    points = np.empty((n + 1, 2), dtype=float)
    points[:n] = PI
    points[n] = position_robot()
    d = np.zeros((n + 1, n + 1), dtype=float)
    for i in range(1, n + 1):
        x, y = points[i]
        for j in range(i):
            dx = x - points[j, 0]
            dy = y - points[j, 1]
            d[i, j] = d[j, i] = math.sqrt(dx*dx + dy*dy)
    return d
```

L’indice $n$ désigne le robot ; les distances sont en millimètres.

**I.B – Traitement d’image**

### Q4
#### Solution

**I.B.1) — Analyse d’une image.** Pour une photo non vide, `n` et `b` sont respectivement les intensités minimale et maximale. `F1` construit **l’histogramme des intensités** : c’est un vecteur de `b - n + 1` compteurs de type `np.int64`. Pour tout indice $k$ de ce vecteur,

$$h[k]=\#\{(x,y)\mid \mathrm{photo}[x,y]=n+k\}.$$

Un niveau absent entre les deux extrêmes a un compteur nul. La somme des compteurs vaut `photo.size`.

### Q5
#### Solution

**I.B.2) — Sélection de points d’intérêts.** On conserve les coordonnées qui vérifient les deux inégalités larges.

```python
def sélectionner_PI(photo: np.ndarray, imin: int, imax: int) -> np.ndarray:
    masque = (photo >= imin) & (photo <= imax)
    return np.argwhere(masque)
```

Chaque ligne du résultat contient les indices $(x,y)$ d’un pixel sélectionné. Si aucun ne convient, la forme du tableau est `(0, 2)`.

**I.C – Base de données**

### Q6
#### Solution

**I.C.1).** L’exploration en cours est commencée et non terminée.

```sql
SELECT EX_NUM
FROM EXPLO
WHERE EX_DEB IS NOT NULL AND EX_FIN IS NULL;
```

En l’absence d’exploration en cours, le résultat est vide.

### Q7
#### Solution

**I.C.2).** `:numero` désigne le paramètre contenant le numéro d’exploration connu.

```sql
SELECT PI_NUM, PI_X, PI_Y
FROM PI
WHERE EX_NUM = :numero
ORDER BY PI_NUM;
```

### Q8
#### Solution

**I.C.3).** Pour chaque exploration terminée, les longueurs des côtés du rectangle sont les écarts entre coordonnées extrêmes. On convertit chacun des côtés de millimètres en mètres.

```sql
SELECT e.EX_NUM,
       ((MAX(p.PI_X) - MIN(p.PI_X)) / 1000.0)
       * ((MAX(p.PI_Y) - MIN(p.PI_Y)) / 1000.0) AS surface_m2
FROM EXPLO AS e
LEFT JOIN PI AS p ON p.EX_NUM = e.EX_NUM
WHERE e.EX_FIN IS NOT NULL
GROUP BY e.EX_NUM;
```

Un seul PI donne une aire nulle. Pour une éventuelle exploration sans aucun PI, la jointure conserve le numéro et la surface est `NULL`, faute d’extrêmes définis.

### Q9
#### Solution

**I.C.4).** Soit $M$ la plus grande valeur représentable dans une colonne de coordonnées, en millimètres. Les coordonnées étant positives ou nulles, chaque côté mesure au plus $M$ millimètres. Les deux PI $(0,0)$ et $(M,M)$ atteignent la borne :

$$\boxed{S_{\max}=\left(\frac{M}{1000}\right)^2\,\mathrm{m}^2}$$

**Le schéma ne précise pas la capacité de `integer`.** Dans le cas usuel d’un entier signé sur 32 bits, $M=2^{31}-1$ et la surface maximale vaut environ **$4{,}61\times 10^{12}\,\mathrm{m}^2$**.

### Q10
#### Solution

**I.C.5).** Une ligne de `ANALY` associée à une ligne de `INTYP` de même `TY_NUM` donne une utilisation de l’instrument correspondant. On garde tous les instruments, y compris ceux dont le nombre d’utilisations est nul.

```sql
SELECT e.EX_NUM, i.IN_NUM, i.IN_NOM,
       COUNT(u.IN_NUM) AS nb_utilisations,
       COALESCE(SUM(u.IT_DUR), 0.0) AS duree_jours
FROM EXPLO AS e
CROSS JOIN INSTR AS i
LEFT JOIN (
    SELECT a.EX_NUM, a.PI_NUM, a.TY_NUM, t.IN_NUM, t.IT_DUR
    FROM ANALY AS a
    JOIN INTYP AS t ON t.TY_NUM = a.TY_NUM
) AS u ON u.EX_NUM = e.EX_NUM AND u.IN_NUM = i.IN_NUM
WHERE e.EX_DEB IS NOT NULL AND e.EX_FIN IS NULL
GROUP BY e.EX_NUM, i.IN_NUM, i.IN_NOM;
```

`COUNT(u.IN_NUM)` ne compte que les utilisations effectives dans le programme d’analyses. Il n’y a **pas de filtre sur `AN_DAT`**, puisque la prévision concerne la totalité de l’exploration. La somme des durées standards est en jours martiens.

## Partie II — Planification d’une exploration : première approche

**II.A – Quelques fonctions utilitaires**

### Q11
#### Solution

**II.A.1) — Longueur d’un chemin.** On part de la dernière ligne de `d` et on ajoute une distance par PI visité.

```python
def longueur_chemin(chemin: list, d: np.ndarray) -> float:
    précédent = len(d) - 1
    total = 0.0
    for j in chemin:
        total += d[précédent, j]
        précédent = j
    return float(total)
```

Le chemin vide a pour longueur `0.0`.

### Q12
#### Solution

**II.A.2) — Normalisation d’un chemin.** On retient la première occurrence de chaque indice valide, puis on complète par les indices absents en ordre croissant.

```python
def normaliser_chemin(chemin: list, n: int) -> list:
    vu = [False] * n
    résultat = []
    for j in chemin:
        if 0 <= j < n and not vu[j]:
            résultat.append(j)
            vu[j] = True
    for j in range(n):
        if not vu[j]:
            résultat.append(j)
    return résultat
```

La liste renvoyée est une permutation de `range(n)`. La borne inférieure du test écarte aussi les éventuels entiers négatifs.

**II.B – Force brute**

### Q13
#### Solution

**II.B.1).** Il y a $n$ choix pour le premier PI, puis $n-1$ pour le deuxième, et ainsi de suite jusqu’à un choix pour le dernier. Le départ du robot est fixé. Le nombre de chemins est donc :

$$\boxed{N(n)=n!}$$

### Q14
#### Solution

**II.B.2).** La recherche exhaustive évalue $n!$ chemins de $n$ déplacements chacun, soit un coût en $\Theta(n\,n!)$ en utilisant `longueur_chemin`. Pour 20 PI :

$$20!=2\,432\,902\,008\,176\,640\,000.$$

Même au débit hypothétique d’un milliard de **chemins entiers** évalués par seconde, il faudrait $20!/10^9$ secondes, soit environ **77 ans**. La méthode n’est pas utilisable pour planifier cette exploration.

**II.C – Algorithme du plus proche voisin**

### Q15
#### Solution

**II.C.1).** À chaque étape, on minimise la distance depuis la position courante parmi les PI non visités.

```python
def plus_proche_voisin(d: np.ndarray) -> list:
    n = len(d) - 1
    visité = [False] * n
    courant = n
    chemin = []
    for _ in range(n):
        meilleur = None
        for j in range(n):
            if not visité[j]:
                if meilleur is None or d[courant, j] < d[courant, meilleur]:
                    meilleur = j
        chemin.append(meilleur)
        visité[meilleur] = True
        courant = meilleur
    return chemin
```

Le test strict départage les ex æquo en gardant le plus petit indice. Chaque tour marque un nouveau PI ; tous sont donc visités exactement une fois.

### Q16
#### Solution

**II.C.2).** La matrice nécessite $n(n+1)/2$ calculs de distances entre positions distinctes par leur indice. Le plus proche voisin effectue $n$ parcours de $n$ indices avec un test de visite en temps constant. Les deux temps s’additionnent :

$$\boxed{T(n)=\Theta(n^2)}$$

### Q17
#### Solution

**II.C.3).** Notons $A$, $B$ et $C$ les trois PI dans l’ordre donné et choisissons le départ $R=(0,4000)$, en millimètres. Le PI le plus proche de $R$ est $B$. Depuis $B$, le robot choisit $A$, à 3000 mm, plutôt que $C$, à 4000 mm.

| Chemin | Longueur en mm |
|---|---:|
| $R,B,A,C$ (plus proche voisin) | $1000+3000+7000=11000$ |
| $R,C,B,A$ | $3000+4000+3000=10000$ |

Le second chemin est strictement plus court : **le choix du plus proche voisin n’est pas toujours optimal**.

## Partie III — Deuxième approche : algorithme génétique

**III.A – Initialisation et évaluation**

### Q18
#### Solution

On tire pour chaque individu une permutation des $n$ PI, puis on l’évalue. On centralise la construction d’un couple dans `individu` pour employer la même notation après chaque modification de chemin.

```python
def individu(c: list, d: np.ndarray) -> tuple:
    L = longueur_chemin(c, d)
    return (L, c)

def créer_population(m: int, d: np.ndarray) -> list:
    n = len(d) - 1
    p = []
    for _ in range(m):
        c = random.sample(range(n), n)
        p.append(individu(c, d))
    return p
```

**Convention de précision.** III.A annonce un entier, alors que la longueur euclidienne de II.A.1 est en général non entière et que III.E demande un flottant. Le code conserve le flottant pour classer les chemins par leur longueur non arrondie. Pour appliquer littéralement la convention d’une **note entière** en millimètres arrondis, remplacer `return (L, c)` par `return (round(L), c)` ; cela peut créer des ex æquo entre chemins de longueurs différentes.

**III.B – Sélection**

### Q19
#### Solution

```python
def réduire(p: list) -> None:
    p.sort(key=lambda ind: ind[0])
    del p[(len(p) + 1) // 2:]
```

Le tri est par longueur croissante et la suppression modifie `p` en place. Pour un effectif impair, on convient de conserver la moitié **arrondie au supérieur**.

**III.C – Mutation**

### Q20
#### Solution

**III.C.1).** Une transposition de deux positions distinctes préserve la validité du chemin.

```python
def muter_chemin(c: list) -> None:
    if len(c) >= 2:
        i, j = random.sample(range(len(c)), 2)
        c[i], c[j] = c[j], c[i]
```

### Q21
#### Solution

**III.C.2).** Chaque individu subit une épreuve de mutation de probabilité `proba`. Si son chemin change, sa note est recalculée.

```python
def muter_population(p: list, proba: float, d: np.ndarray) -> None:
    for i in range(len(p)):
        if random.random() < proba:
            c = p[i][1][:]
            muter_chemin(c)
            p[i] = individu(c, d)
```

La copie de la liste empêche la mutation de modifier le chemin d’un autre individu par partage de référence.

**III.D – Croisement**

### Q22
#### Solution

**III.D.1).** On coupe les deux chemins, de même longueur $n$, au même indice. Pour $n$ impair, la seconde partie a un élément de plus.

```python
def croiser(c1: list, c2: list) -> list:
    n = len(c1)
    k = n // 2
    return normaliser_chemin(c1[:k] + c2[k:], n)
```

### Q23
#### Solution

**III.D.2).** On mémorise l’effectif avant tout ajout. Le calcul modulo cet effectif forme aussi le couple du dernier parent et du premier.

```python
def nouvelle_génération(p: list, d: np.ndarray) -> None:
    m = len(p)
    for i in range(m):
        c = croiser(p[i][1], p[(i + 1) % m][1])
        p.append(individu(c, d))
```

Les $m$ parents restent aux indices initiaux et produisent exactement $m$ enfants.

**III.E – Algorithme complet**

### Q24
#### Solution

**III.E.1).** On calcule les distances une seule fois. Chaque génération enchaîne sélection, croisement, puis mutation. L’annotation Python `-> tuple` désigne ici le couple `(longueur, chemin)`.

```python
def algo_génétique(PI: np.ndarray, m: int, proba: float, g: int) -> tuple:
    if m < 1 or g < 0 or not (0 <= proba <= 1):
        raise ValueError("Paramètres de population invalides")
    d = calculer_distances(PI)
    p = créer_population(m, d)
    for _ in range(g):
        réduire(p)
        nouvelle_génération(p, d)
        del p[m:]
        muter_population(p, proba, d)
    return min(p, key=lambda ind: ind[0])
```

Si $m$ est pair, `del p[m:]` ne supprime rien. Si $m$ est impair, le doublement après sélection donne $m+1$ individus ; seul le dernier enfant est retiré. Le résultat est le meilleur individu **de la population finale**, ou de la population initiale si $g=0$.

Dans la variante à notes entières de Q18, la dernière instruction devient `return min((longueur_chemin(c, d), c) for _, c in p)` pour départager les chemins finaux par leur longueur non arrondie et renvoyer un flottant.

### Q25
#### Solution

**III.E.2). Oui.** Les meilleurs parents survivent à la sélection, mais peuvent ensuite tous muter. Par exemple, pour le robot en $(0,0)$ et les PI en $(1,0)$ et $(3,0)$, le chemin `[0, 1]` mesure 3 mm et `[1, 0]` mesure 5 mm. Si tous les individus suivent le premier chemin, leurs enfants aussi. Avec `proba = 1`, toutes les mutations les font passer au second chemin.

Pour garantir la non-dégradation, on applique un **élitisme** : après `réduire`, le meilleur parent est `p[0]` ; le croisement le laisse en place. En Q24, on remplace l’appel à `muter_population(p, proba, d)` par :

```python
        autres = p[1:]
        muter_population(autres, proba, d)
        p[1:] = autres
```

L’ancien meilleur chemin reste alors dans la population : le minimum des longueurs ne peut plus augmenter.

### Q26
#### Solution

**III.E.3).** On peut comparer les critères suivants :

| Condition d’arrêt | Avantage | Inconvénient |
|---|---|---|
| Nombre de générations fixé | Effort planifiable à tailles fixées | Ignore les progrès réellement obtenus |
| Budget de temps ou d’évaluations épuisé | Tient compte des ressources du robot | Aucune qualité minimale assurée |
| Meilleure longueur inférieure ou égale à une cible | Traduit directement l’objectif de mission | La cible peut être inaccessible |
| Aucun nouveau record depuis $k$ générations | Arrêt anticipé sur un palier | Une amélioration peut survenir après le palier |
| Trop peu de chemins distincts | Détecte une perte de diversité | Une mutation pourrait encore relancer la recherche |

On peut s’arrêter au **premier** d’un critère de qualité, d’un critère de stagnation et d’un budget maximal. Atteindre une cible ne certifie l’optimalité que si cette cible est aussi une borne inférieure prouvée de l’optimum.

## Bilan

Les clés de la base permettent de compter une utilisation par couple analyse–instrument. Pour les parcours, la force brute garantit le minimum mais évalue $n!$ ordres ; le plus proche voisin ramène le temps à $\Theta(n^2)$ sans garantir l’optimum. L’algorithme génétique explore plusieurs ordres à la fois. La normalisation garantit leur validité, la réévaluation garantit la cohérence des notes et l’élitisme empêche la perte du meilleur résultat.
