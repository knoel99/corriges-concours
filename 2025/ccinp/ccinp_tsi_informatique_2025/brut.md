# CCINP TSI — Informatique 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures. Quatre parties indépendantes : localisation (I), traitement d'image (II), KNN (III), SQL (IV).

---

# Partie I — Localisation dans l'espace

### Q1

```python
dico = {'adulte': [], 'enfant': [], 'animaux': [], 'véhicule': [], 'indéterminé': []}
```

### Q2

Intervalle à ±20 % autour de la hauteur moyenne :

```python
dico['adulte']      = [175*0.8, 175*1.2]   # [140.0, 210.0]
dico['enfant']      = [110*0.8, 110*1.2]   # [88.0, 132.0]
dico['animaux']     = [50*0.8,  50*1.2]    # [40.0, 60.0]
dico['véhicule']    = [200*0.8, 200*1.2]   # [160.0, 240.0]
dico['indéterminé'] = [0, 50*0.8]         # [0, 40.0]
```

### Q3

```python
def obstacles_rencontres(dico: dict, hauteur: float) -> list:
    res = []
    for cle, (bas, haut) in dico.items():
        if bas <= hauteur <= haut:
            res.append(cle)
    return res
```

Pour 170 cm : adulte ([140, 210]) et véhicule ([160, 240]) → `['adulte', 'véhicule']`.

### Q4

D'après l'équation (1), $D_{réelle} = f \cdot \frac{H_{objet}}{H_{image}}$, donc $f = D_r \cdot \frac{H_{image}}{H_r}$. La hauteur en pixels du contour est `h` :

```python
def focale(faces_detec: list, Dr: float, Hr: float) -> list:
    return [Dr * h / Hr for (x, y, h, w) in faces_detec]
```

### Q5

```python
def moy(L: list) -> float:
    return sum(L) / len(L)
```

# Partie II — Traitement de l'image

### Q6

Un pixel = 3 composantes sur 8 bits = 24 bits = 3 octets.

Image 8 000 × 6 000 = 48·10${6}$ pixels, soit $48\cdot10^6 \times 3 = 144\cdot10^6$ octets :

$$\boxed{144\ \text{Mo}}$$

### Q7

```python
def Clinear(C: int) -> float:
    C1 = C / 255
    if C1 <= 0.04045:
        return C1 / 12.92
    return ((C1 + 0.055) / 1.055) ** 2.4
```

### Q8

```python
def Intensite(pix: tuple) -> int:
    Ylin = (0.2126 * Clinear(pix[0])
            + 0.7152 * Clinear(pix[1])
            + 0.0722 * Clinear(pix[2]))
    if Ylin <= 0.0031308:
        return int(255 * 12.92 * Ylin)
    return int(255 * (1.055 * Ylin ** (1 / 2.4) - 0.055))
```

### Q9

```python
def init(h: int, w: int) -> list:
    return [[0] * w for _ in range(h)]
```

(`[[0]*w]*h` serait incorrect : toutes les lignes pointeraient vers la même liste.)

### Q10

```python
def NiveauxGris(I: list) -> list:
    return [[Intensite(pix) for pix in ligne] for ligne in I]
```

### Q11

Chaque pixel subit un nombre constant d'opérations (Q8) : la complexité est

$$\boxed{\Theta(h \cdot w)}$$

### Q12

Les deux lignes du document réponse construisent l'image-intégrale : la première balaye la matrice `M` pour calculer chaque somme cumulée `I(x, y)` (fonction `coef_integral`), la seconde assemble la matrice `M_int` dont le coefficient `[x][y]` vaut `I(x, y)`. Ce pré-calcul en $\Theta(h\cdot w)$ permet ensuite de lire n'importe quelle somme de section en temps constant grâce à la formule (3).

### Q13

```python
def coef_integral(M: list, x: int, y: int) -> int:
    s = 0
    for j in range(x + 1):
        for k in range(y + 1):
            s += M[j][k]
    return s
```

### Q14

```python
h, w = len(M), len(M[0])
M_int = [[coef_integral(M, x, y) for y in range(w)] for x in range(h)]
```

### Q15

```python
def lumi_section(M_int: list, x: int, y: int, n: int, p: int) -> float:
    haut = M_int[x + n][y + p] - M_int[x + n][y] - M_int[x][y + p] + M_int[x][y]
    return haut / (n * p)
```

### Q16

Moyenne gauche de `y` à `y + ⌊p/2⌋` inclus (largeur `p//2 + 1`), moyenne droite de `y + ⌊p/2⌋` à `y + p` (largeur `p - p//2`) :

```python
def detection(M_int: list, n: int, p: int, C_ref: int, seuil: float) -> list:
    h, w = len(M_int), len(M_int[0])
    res = []
    for x in range(h - n):
        for y in range(w - p):
            mg = lumi_section(M_int, x, y, n, p // 2 + 1)
            md = lumi_section(M_int, x, y + p // 2, n, p - p // 2)
            Cobs = max(mg, md) - min(mg, md)
            if Cobs / C_ref > seuil:
                res.append((x, y))
    return res
```

# Partie III — Optimisation — Méthode KNN

### Q17

```python
def min_max(X: list) -> tuple:
    mini = maxi = X[0]
    for v in X[1:]:
        if v < mini:
            mini = v
        if v > maxi:
            maxi = v
    return (mini, maxi)
```

Un seul parcours : complexité linéaire $\Theta(n)$, sans `min`/`max` natifs.

### Q18

Normalisation (5) appliquée vecteur par vecteur :

```python
def coeff_normalise(data: list) -> list:
    data_norm = []
    for X in data:
        mini, maxi = min_max(X)
        if maxi == mini:
            data_norm.append([0.0 for _ in X])
        else:
            data_norm.append([(x - mini) / (maxi - mini) for x in X])
    return data_norm
```

### Q19

```python
def distance(Z: list, data: list) -> list:
    return [sum((z - x) ** 2 for z, x in zip(Z, X)) ** 0.5 for X in data]
```

(Version numpy : `np.linalg.norm(np.array(data) - np.array(Z), axis=1)`.)

### Q20–Q21 (algorithme KNN, parties 1–3)

```python
def KNN(data, typeObs, z, K, nb):
    # partie 1 : distances entre z et chaque obstacle connu
    dist = distance(z, data)
    T = [[dist[i], typeObs[i]] for i in range(len(data))]
    # partie 2 : tri croissant et sélection des K plus proches
    T.sort(key=lambda t: t[0])
    select = T[:K]
    # partie 3 : vote majoritaire
    ind = [0] * nb
    for d, t in select:
        ind[t] += 1
    return ind.index(max(ind))
```

### Q22

- **Partie 1** : calcul des distances euclidiennes entre l'obstacle à classer `z` et toutes les données connues (`dist` : liste des distances) ; `T` : liste des couples `[distance, type]`.
- **Partie 2** : tri de `T` par distance croissante et extraction des K premiers (`select`) = les K plus proches voisins.
- **Partie 3** : vote majoritaire sur les types de `select` (`ind` : compteurs par type) ; la classe retenue est celle d'indice maximal.

### Q23

C'est la **matrice de confusion** (200 obstacles de test, K = 8).

- La **diagonale** compte les bonnes classifications : $27+18+40+36+19 = 140$.
- **Première ligne** (classe réelle « adulte », 41 individus) : 27 bien classés, 4 pris pour des enfants, 3 pour des animaux, 5 pour des véhicules, 2 indéterminés → taux de réussite sur cette classe $\frac{27}{41} \approx 66\,\%$.
- **Efficacité globale** : $\frac{140}{200} = \boxed{70\,\%}$.

# Partie IV — Gestion dans la base de données

### Q24

La requête renvoie les **dates distinctes auxquelles le bus n°3 était en panne** (`fonctionnement` faux) : `SELECT DISTINCT date_jour FROM Passagers WHERE numero_bus = 3 AND NOT(fonctionnement)`.

### Q25

```sql
SELECT date_jour, COUNT(*) AS nb_passagers
FROM Passagers
WHERE numero_bus = 1
GROUP BY date_jour;
```

### Q26

```sql
SELECT a.Id_bus, a.Capteurs
FROM Acquisition a
JOIN Passagers p ON a.Id_bus = p.Id1
WHERE a.Defaillance = 'Perte de signal'
  AND p.Date_jour = '02_01_2024';
```

### Q27

```sql
SELECT Id_bus, SUM(Reparations) AS total_reparations
FROM Acquisition
GROUP BY Id_bus
HAVING SUM(Reparations) > 10
ORDER BY total_reparations DESC;
```

**FIN**
