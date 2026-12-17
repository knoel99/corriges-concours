# CCINP TPC — Informatique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Quatre parties indépendantes sur la détection d’obstacles en conduite autonome. **Partie I** : dictionnaire d’obstacles et calcul de focale. **Partie II** : conversion RVB → niveaux de gris (protocole sRGB linéarisé), image intégrale et algorithme de Viola-Jones. **Partie III** : classification KNN (normalisation min-max, distances euclidiennes, tri fusion, matrice de confusion). **Partie IV** : requêtes SQL sur trois tables. Questions abordables : Q1–Q3, Q6, Q9, Q17, Q24–Q25. Le code Python est exigé avec les signatures du sujet.

---

# Partie I — Localisation dans l’espace

### Q1

> [!INDICATION]
> Un dictionnaire à 5 clés textuelles, valeurs : listes vides.

#### Solution

```python
dico = {'adulte': [], 'enfant': [], 'animaux': [], 'véhicule': [], 'indéterminé': []}
```

### Q2

> [!INDICATION]
> Intervalle = ±20 % autour de la hauteur moyenne : [0,8×moy, 1,2×moy].

#### Solution

```python
dico['adulte']      = [140.0, 210.0]
dico['enfant']      = [88.0, 132.0]
dico['animaux']     = [40.0, 60.0]
dico['véhicule']    = [160.0, 240.0]
dico['indéterminé'] = [0, 40.0]
```

### Q3

> [!INDICATION]
> Parcourir les couples (clé, intervalle) ; tester l’appartenance de la hauteur.

#### Solution

```python
def obstacles_rencontres(dico: dict, hauteur: float) -> list:
    res = []
    for cle, (bas, haut) in dico.items():
        if bas <= hauteur <= haut:
            res.append(cle)
    return res
```

### Q4

> [!INDICATION]
> Inverser l’équation (1) : f = Dr × h / Hr, où h est la hauteur du contour en pixels.

#### Solution

```python
def focale(faces_detec: list, Dr: float, Hr: float) -> list:
    return [Dr * f[2] / Hr for f in faces_detec]
```

### Q5

> [!INDICATION]
> Somme divisée par l’effectif.

#### Solution

```python
def moy(L: list) -> float:
    return sum(L) / len(L)
```

---

# Partie II — Traitement de l’image

## II.1 — Luminance

### Q6

> [!INDICATION]
> 8 bits = 1 octet par composante ; compter les pixels.

#### Solution

3 octets par pixel ; $8000\times6000\times3 = 144\cdot10^6$ octets = **144 Mo**.

### Q7

> [!INDICATION]
> Deux régimes selon que C/255 ≤ 0,04045.

#### Solution

```python
def Clinear(C: int) -> float:
    C1 = C / 255
    if C1 <= 0.04045:
        return C1 / 12.92
    return ((C + 0.055) / 1.055) ** 2.4
```

### Q8

> [!INDICATION]
> Ylin = combinaison linéaire des Clinear ; puis seuillage à 0,0031308 et partie entière.

#### Solution

```python
def Intensite(pix: tuple) -> int:
    R, V, B = pix
    Ylin = 0.2126 * Clinear(R) + 0.7152 * Clinear(V) + 0.0722 * Clinear(B)
    if Ylin <= 0.0031308:
        return int(255 * 12.92 * Ylin)
    return int(255 * (1.055 * Ylin ** (1 / 2.4) - 0.055))
```

### Q9

> [!INDICATION]
> Attention à ne pas dupliquer la même liste interne (aliasing).

#### Solution

```python
def init(h: int, w: int) -> list:
    return [[0] * w for _ in range(h)]
```

### Q10

> [!INDICATION]
> Créer la matrice de zéros puis remplir pixel par pixel.

#### Solution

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

> [!INDICATION]
> Un parcours complet de l’image, traitement constant par pixel.

#### Solution

Complexité $\mathcal O(hw)$.

## II.2 — Image intégrale

### Q12

> [!INDICATION]
> Taille (h+1)×(w+1) avec bord de zéros, puis relation de récurrence.

#### Solution

Première ligne : création de la matrice de zéros de taille $(h+1)\times(w+1)$. Seconde : remplissage par $I(x,y)=M[x-1][y-1]+I(x-1,y)+I(x,y-1)-I(x-1,y-1)$.

### Q13

> [!INDICATION]
> Double somme sur le rectangle [0..x]×[0..y].

#### Solution

```python
def coef_integral(M: list, x: int, y: int) -> int:
    s = 0
    for j in range(x + 1):
        for k in range(y + 1):
            s += M[j][k]
    return s
```

### Q14

> [!INDICATION]
> Mieux que Q13 : utiliser la récurrence pour un calcul en O(hw).

#### Solution

```python
h, w = len(M), len(M[0])
M_int = init(h + 1, w + 1)
for x in range(1, h + 1):
    for y in range(1, w + 1):
        M_int[x][y] = (M[x-1][y-1] + M_int[x-1][y]
                       + M_int[x][y-1] - M_int[x-1][y-1])
```

> [!METHODE]
> L’image intégrale se calcule par récurrence (inclusion-exclusion), jamais par double somme à chaque point.

### Q15

> [!INDICATION]
> Formule (3) avec les indices de M_int décalés de 1.

#### Solution

```python
def lumi_section(M_int: list, x: int, y: int, n: int, p: int) -> float:
    return (M_int[x+n][y+p] - M_int[x+n][y] - M_int[x][y+p]
            + M_int[x][y]) / (n * p)
```

## II.3 — Viola-Jones

### Q16

> [!INDICATION]
> Balayer toutes les sections n×p ; moyennes gauche/droite via lumi_section ; tester C_obs/C_ref > seuil.

#### Solution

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

# Partie III — KNN

### Q17

> [!INDICATION]
> Un seul parcours, sans min/max prédéfinis.

#### Solution

```python
def min_max(X: list) -> tuple:
    mini, maxi = X[0], X[0]
    for v in X:
        if v < mini: mini = v
        if v > maxi: maxi = v
    return (mini, maxi)
```

Complexité $\mathcal O(n)$.

### Q18

> [!INDICATION]
> Appliquer (5) à chaque vecteur ; prévoir le cas maxi = mini.

#### Solution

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

> [!INDICATION]
> Distance euclidienne entre Z et chaque ligne X de data.

#### Solution

```python
def distance(Z: list, data: list) -> list:
    res = []
    for X in data:
        s = sum((Z[j] - X[j]) ** 2 for j in range(len(Z)))
        res.append(s ** 0.5)
    return res
```

### Q20

> [!INDICATION]
> Cas de base : une liste vide → renvoyer l’autre ; récursion sur le plus petit premier élément.

#### Solution

Ligne 1 : `return T2` ; ligne 2 : `return T1` ; ligne 3 : `return [T2[0]] + fusion(T1, T2[1:])`.

### Q21

> [!INDICATION]
> Le slicing T[1:] recopie la liste (coût O(n)) à chaque appel.

#### Solution

Les slicings et concaténations de `fusion` recopient les éléments : $\mathcal O(N^2)$ de recopies au total, malgré $\mathcal O(N\log N)$ comparaisons.

### Q22

> [!INDICATION]
> Lire les trois blocs : distances+tri, vote des K voisins, argmax.

#### Solution

Partie 1 : `T` = couples [distance, indice] triés. Partie 2 : `select` = histogramme des classes des K voisins. Partie 3 : `ind` = indice de la classe majoritaire (argmax de `select`).

### Q23

> [!INDICATION]
> Matrice réelle/prédit ; somme diagonale sur effectif total.

#### Solution

**Matrice de confusion** ; diagonale = bien classés. Ligne 1 : 27 bien classés sur 41 objets de type 0. Efficacité = 140/200 = **70 %**.

---

# Partie IV — Base de données

### Q24

> [!INDICATION]
> Lire la requête : DISTINCT date_jour, bus 3, fonctionnement faux.

#### Solution

Dates distinctes de panne du bus n°3.

### Q25

> [!INDICATION]
> COUNT(*) groupé par date, filtré sur le bus 1.

#### Solution

```sql
SELECT date_jour, COUNT(*) AS nb_passagers
FROM Passagers WHERE numero_bus = 1 GROUP BY date_jour;
```

### Q26

> [!INDICATION]
> Jointure Acquisition/Detections sur Id_bus, filtre sur la défaillance et la date.

#### Solution

```sql
SELECT DISTINCT a.Id_bus, a.capteurs
FROM Acquisition a JOIN Detections d ON a.Id_bus = d.Id_bus
WHERE a.defaillance = 'Perte de signal' AND d.date_obs = '02_01_2024';
```

### Q27

> [!INDICATION]
> GROUP BY Id_bus, HAVING sur SUM(reparations), ORDER BY DESC.

#### Solution

```sql
SELECT Id_bus, SUM(reparations) AS total_reparations
FROM Acquisition GROUP BY Id_bus
HAVING SUM(reparations) > 10
ORDER BY total_reparations DESC;
```

---

## Bilan

- **Image intégrale** : précalcul en $\mathcal O(hw)$ par récurrence d’inclusion-exclusion, puis luminance d’une section en $\mathcal O(1)$ — c’est tout l’intérêt pour Viola-Jones.
- **Luminance sRGB** : linéarisation de chaque composante, combinaison pondérée, re-linéarisation inverse.
- **KNN** : normalisation min-max, distances euclidiennes, tri fusion (attention au coût du slicing Python), vote majoritaire, évaluation par matrice de confusion.
- **SQL** : GROUP BY/HAVING/ORDER BY et jointures pour croiser les tables.
