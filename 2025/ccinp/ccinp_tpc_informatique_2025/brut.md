# CCINP TPC — Informatique 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Quatre parties indépendantes : localisation dans l’espace, traitement de l’image (luminance, image intégrale, Viola-Jones), classification KNN, requêtes SQL.

---

# Partie I — Localisation dans l’espace

### Q1

```python
dico = {'adulte': [], 'enfant': [], 'animaux': [], 'véhicule': [], 'indéterminé': []}
```

### Q2

```python
dico['adulte']      = [175*0.8, 175*1.2]    # [140.0, 210.0]
dico['enfant']      = [110*0.8, 110*1.2]    # [88.0, 132.0]
dico['animaux']     = [50*0.8,  50*1.2]     # [40.0, 60.0]
dico['véhicule']    = [200*0.8, 200*1.2]    # [160.0, 240.0]
dico['indéterminé'] = [0, 50*0.8]           # [0, 40.0]
```

### Q3

```python
def obstacles_rencontres(dico: dict, hauteur: float) -> list:
    res = []
    for cle, intervalle in dico.items():
        bas, haut = intervalle
        if bas <= hauteur <= haut:
            res.append(cle)
    return res
```

Pour 170 cm : `['adulte', 'véhicule']` (140 ≤ 170 ≤ 210 et 160 ≤ 170 ≤ 240).

### Q4

D’après l’équation (1) : $D_r = f\cdot\dfrac{H_r}{\|A'B'\|}$, donc $f = \dfrac{D_r\times h}{H_r}$ pour chaque contour $(x,y,h,w)$ :

```python
def focale(faces_detec: list, Dr: float, Hr: float) -> list:
    return [Dr * f[2] / Hr for f in faces_detec]
```

### Q5

```python
def moy(L: list) -> float:
    return sum(L) / len(L)
```

---

# Partie II — Traitement de l’image

## II.1 — Calcul de luminance

### Q6

Un pixel = 3 composantes (R, V, B) de 8 bits chacune = $3\times8=24$ bits = **3 octets**.
Image de $8000\times6000 = 48\cdot10^6$ pixels : $48\cdot10^6\times3 = 144\cdot10^6$ octets = $\boxed{144\ \text{Mo}}$.

### Q7

```python
def Clinear(C: int) -> float:
    C1 = C / 255
    if C1 <= 0.04045:
        return C1 / 12.92
    return ((C + 0.055) / 1.055) ** 2.4
```

### Q8

```python
def Intensite(pix: tuple) -> int:
    R, V, B = pix
    Ylin = 0.2126 * Clinear(R) + 0.7152 * Clinear(V) + 0.0722 * Clinear(B)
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
    h, w = len(I), len(I[0])
    G = init(h, w)
    for x in range(h):
        for y in range(w):
            G[x][y] = Intensite(I[x][y])
    return G
```

### Q11

Chaque pixel est traité une fois, en temps constant (Q8) : complexité $\boxed{\mathcal O(h\times w)}$.

## II.2 — Image intégrale

### Q12

Les deux lignes du DR construisent l’image-intégrale : la première crée une matrice de zéros de taille $(h+1)\times(w+1)$ (le bord de zéros simplifie la formule (3)), la seconde remplit chaque coefficient par la récurrence
$$I(x,y)=M[x-1][y-1]+I(x-1,y)+I(x,y-1)-I(x-1,y-1).$$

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
M_int = init(h + 1, w + 1)          # matrice (h+1) x (w+1), bord de zéros
for x in range(1, h + 1):
    for y in range(1, w + 1):
        M_int[x][y] = (M[x-1][y-1] + M_int[x-1][y]
                       + M_int[x][y-1] - M_int[x-1][y-1])
```

### Q15

Formule (3), avec les indices décalés de 1 :

```python
def lumi_section(M_int: list, x: int, y: int, n: int, p: int) -> float:
    return (M_int[x+n][y+p] - M_int[x+n][y] - M_int[x][y+p]
            + M_int[x][y]) / (n * p)
```

## II.3 — Détection (Viola-Jones)

### Q16

```python
def detection(M_int: list, n: int, p: int, C_ref: float, seuil: float) -> list:
    res = []
    h, w = len(M_int) - 1, len(M_int[0]) - 1
    demi = p // 2
    for x in range(h - n + 1):
        for y in range(w - p + 1):
            m_gauche = lumi_section(M_int, x, y, n, demi)
            m_droite = lumi_section(M_int, x, y + demi, n, p - demi)
            C_obs = m_droite - m_gauche
            if C_obs / C_ref > seuil:
                res.append((x, y))
    return res
```

---

# Partie III — Méthode KNN

### Q17

```python
def min_max(X: list) -> tuple:
    mini, maxi = X[0], X[0]
    for v in X:
        if v < mini:
            mini = v
        if v > maxi:
            maxi = v
    return (mini, maxi)
```

Un seul parcours : complexité linéaire $\mathcal O(n)$.

### Q18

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
    res = []
    for X in data:
        s = 0
        for j in range(len(Z)):
            s += (Z[j] - X[j]) ** 2
        res.append(s ** 0.5)
    return res
```

### Q20

```python
def fusion(T1, T2):
    if T1 == []:
        return T2                                   # ligne 1
    if T2 == []:
        return T1                                   # ligne 2
    if T1[0][0] < T2[0][0]:
        return [T1[0]] + fusion(T1[1:], T2)
    else:
        return [T2[0]] + fusion(T1, T2[1:])         # ligne 3
```

### Q21

Le tri fusion a $\mathcal O(N\log N)$ comparaisons, mais chaque appel de `fusion` utilise les *slicings* `T1[1:]` et `T2[1:]` (et la concaténation `[T1[0]] + ...`), qui recopient les éléments : coût $\mathcal O(n)$ par appel, soit au total $\mathcal O(N^2)$ en recopies. C’est ce coût du slicing (et des concaténations) qui dégrade les performances.

### Q22

- **Partie 1** : calcule les distances entre $Z$ et chaque ligne de `data`, construit la liste `T` des couples `[distance, indice]`, puis la trie (`L = tri(T)`).
- **Partie 2** : pour les $K$ premiers éléments de `L`, incrémente `select[classe]` : c’est l’histogramme des classes parmi les $K$ plus proches voisins.
- **Partie 3** : renvoie l’indice de la classe majoritaire (`argmax` de `select`).

`T` : couples distance/indice ; `dist` : liste des distances ; `select` : histogramme des classes des $K$ voisins ; `ind` : indice de la classe majoritaire.

### Q23

C’est la **matrice de confusion**. La diagonale compte les objets bien classés (vrais positifs de chaque classe). Première ligne $[27, 4, 3, 5, 2]$ : parmi les 41 objets réellement de type 0, 27 sont classés 0 (bien classés), 4 classés 1, 3 classés 2, 5 classés 3, 2 classés 4. Efficacité = $\dfrac{\text{somme diagonale}}{\text{total}}=\dfrac{27+18+40+36+19}{200}=\dfrac{140}{200}=\boxed{70\ \%}$.

---

# Partie IV — Base de données

### Q24

La requête renvoie les **dates distinctes auxquelles le bus n°3 était en panne** (`fonctionnement` faux) :
```sql
SELECT DISTINCT date_jour FROM Passagers
WHERE numero_bus = 3 AND NOT fonctionnement;
```

### Q25

```sql
SELECT date_jour, COUNT(*) AS nb_passagers
FROM Passagers
WHERE numero_bus = 1
GROUP BY date_jour;
```

### Q26

```sql
SELECT DISTINCT a.Id_bus, a.capteurs
FROM Acquisition a
JOIN Detections d ON a.Id_bus = d.Id_bus
WHERE a.defaillance = 'Perte de signal'
  AND d.date_obs = '02_01_2024';
```

### Q27

```sql
SELECT Id_bus, SUM(reparations) AS total_reparations
FROM Acquisition
GROUP BY Id_bus
HAVING SUM(reparations) > 10
ORDER BY total_reparations DESC;
```
