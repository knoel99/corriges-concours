# CCINP TSI — Informatique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Format.** Épreuve de 4 heures, calculatrice interdite. Quatre parties indépendantes : localisation d'obstacles par la focale (I), traitement d'image et image-intégrale, Viola-Jones (II), classification KNN (III), requêtes SQL (IV). Langage : Python (listes ou numpy au choix), 27 questions Q1–Q27.

**Notions mobilisées.** Dictionnaires et listes ; formule de la focale ; conversion RVB → niveaux de gris (luminance) ; image-intégrale et somme de section en O(1) ; complexité ; normalisation affine, distance euclidienne, tri, vote majoritaire ; matrice de confusion ; SQL (SELECT, JOIN, GROUP BY, HAVING, ORDER BY).

**Conseils de rédaction.** Signatures de fonctions à recopier telles quelles dans le document réponse ; complexité demandée en Q11 et Q17 ; en SQL, bien poser les jointures et les agrégats avant le filtre HAVING.

---

### Q1

> [!INDICATION]
> Créer un dictionnaire littéral avec les 5 clés demandées, valeurs : listes vides.


#### Solution

```python
dico = {'adulte': [], 'enfant': [], 'animaux': [], 'véhicule': [], 'indéterminé': []}
```

### Q2

> [!INDICATION]
> Associer à chaque clé une liste [moyenne*0.8, moyenne*1.2] ; pour 'indéterminé', [0, 50*0.8].


#### Solution

Intervalle à ±20 % autour de la hauteur moyenne :

```python
dico['adulte']      = [175*0.8, 175*1.2]   # [140.0, 210.0]
dico['enfant']      = [110*0.8, 110*1.2]   # [88.0, 132.0]
dico['animaux']     = [50*0.8,  50*1.2]    # [40.0, 60.0]
dico['véhicule']    = [200*0.8, 200*1.2]   # [160.0, 240.0]
dico['indéterminé'] = [0, 50*0.8]         # [0, 40.0]
```

### Q3

> [!INDICATION]
> Parcourir dico.items() ; retenir la clé si bas <= hauteur <= haut ; renvoyer la liste (vide si rien).


#### Solution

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

> [!INDICATION]
> Isoler f dans l'équation (1) ; la hauteur en pixels du contour est h du quadruplet (x, y, h, w).


#### Solution

D'après l'équation (1), $D_{réelle} = f \cdot \frac{H_{objet}}{H_{image}}$, donc $f = D_r \cdot \frac{H_{image}}{H_r}$. La hauteur en pixels du contour est `h` :

```python
def focale(faces_detec: list, Dr: float, Hr: float) -> list:
    return [Dr * h / Hr for (x, y, h, w) in faces_detec]
```

### Q5

> [!INDICATION]
> Somme des éléments divisée par l'effectif.


#### Solution

```python
def moy(L: list) -> float:
    return sum(L) / len(L)
```

# Partie II — Traitement de l'image

### Q6

> [!INDICATION]
> 1 composante = 8 bits ; 1 pixel = 3 octets ; multiplier par 8 000 × 6 000 et convertir en Mo (10^6 octets).


#### Solution

Un pixel = 3 composantes sur 8 bits = 24 bits = 3 octets.

Image 8 000 × 6 000 = 48·10${6}$ pixels, soit $48\cdot10^6 \times 3 = 144\cdot10^6$ octets :

$$\boxed{144\ \text{Mo}}$$

### Q7

> [!INDICATION]
> Appliquer la définition par morceaux de C_lin (seuil 0,04045 sur C/255).


#### Solution

```python
def Clinear(C: int) -> float:
    C1 = C / 255
    if C1 <= 0.04045:
        return C1 / 12.92
    return ((C1 + 0.055) / 1.055) ** 2.4
```

### Q8

> [!INDICATION]
> Combiner les C_lin avec les poids 0,2126 / 0,7152 / 0,0722, puis la seconde formule par morceaux (seuil 0,0031308) ; renvoyer la partie entière.


#### Solution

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

> [!INDICATION]
> List comprehension de h listes de w zéros — ne pas écrire [[0]*w]*h (lignes partagées).


#### Solution

```python
def init(h: int, w: int) -> list:
    return [[0] * w for _ in range(h)]
```

(`[[0]*w]*h` serait incorrect : toutes les lignes pointeraient vers la même liste.)

### Q10

> [!INDICATION]
> Double compréhension : Intensite(pix) pour chaque pixel de chaque ligne.


#### Solution

```python
def NiveauxGris(I: list) -> list:
    return [[Intensite(pix) for pix in ligne] for ligne in I]
```

### Q11

> [!INDICATION]
> Un pixel = un nombre constant d'opérations ; sommer sur h·w pixels.


#### Solution

Chaque pixel subit un nombre constant d'opérations (Q8) : la complexité est

$$\boxed{\Theta(h \cdot w)}$$

### Q12

> [!INDICATION]
> Ligne 1 : balayage et sommes cumulées I(x,y) ; ligne 2 : assemblage de M_int. Le pré-calcul en Θ(h·w) rend la somme d'une section lisible en O(1) via 4 coefficients.


#### Solution

Les deux lignes du document réponse construisent l'image-intégrale : la première balaye la matrice `M` pour calculer chaque somme cumulée `I(x, y)` (fonction `coef_integral`), la seconde assemble la matrice `M_int` dont le coefficient `[x][y]` vaut `I(x, y)`. Ce pré-calcul en $\Theta(h\cdot w)$ permet ensuite de lire n'importe quelle somme de section en temps constant grâce à la formule (3).

### Q13

> [!INDICATION]
> Double boucle sur [0..x]×[0..y], somme des M[j][k].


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
> Compréhension imbriquée appelant coef_integral pour chaque (x, y).


#### Solution

```python
h, w = len(M), len(M[0])
M_int = [[coef_integral(M, x, y) for y in range(w)] for x in range(h)]
```

### Q15

> [!INDICATION]
> Réécrire la formule (3) avec les quatre coins de la section, diviser par n·p.


#### Solution

```python
def lumi_section(M_int: list, x: int, y: int, n: int, p: int) -> float:
    haut = M_int[x + n][y + p] - M_int[x + n][y] - M_int[x][y + p] + M_int[x][y]
    return haut / (n * p)
```

### Q16

> [!INDICATION]
> Double parcours des sections ; moyennes gauche (largeur p//2+1) et droite (largeur p-p//2) via lumi_section ; C_obs = |m̄d − m̄g| ; retenir (x, y) si C_obs/C_ref > seuil.


#### Solution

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

> [!INDICATION]
> Parcours unique en gardant mini et maxi courants ; interdiction de min/max natifs ici.


#### Solution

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

> [!INDICATION]
> Appliquer (5) à chaque vecteur X de data via min_max ; cas maxi == mini à prévoir.


#### Solution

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

> [!INDICATION]
> Distance euclidienne entre Z et chaque ligne X de data ; renvoyer la liste des N distances.


#### Solution

```python
def distance(Z: list, data: list) -> list:
    return [sum((z - x) ** 2 for z, x in zip(Z, X)) ** 0.5 for X in data]
```

(Version numpy : `np.linalg.norm(np.array(data) - np.array(Z), axis=1)`.)

### Q20–Q21

> [!INDICATION]
> Assembler KNN en trois parties : distances, tri des couples [distance, type], vote majoritaire sur les K premiers.


#### Solution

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

> [!INDICATION]
> Partie 1 = distances (dist, T) ; partie 2 = tri + sélection des K plus proches (select) ; partie 3 = vote majoritaire (ind).


#### Solution

- **Partie 1** : calcul des distances euclidiennes entre l'obstacle à classer `z` et toutes les données connues (`dist` : liste des distances) ; `T` : liste des couples `[distance, type]`.
- **Partie 2** : tri de `T` par distance croissante et extraction des K premiers (`select`) = les K plus proches voisins.
- **Partie 3** : vote majoritaire sur les types de `select` (`ind` : compteurs par type) ; la classe retenue est celle d'indice maximal.

### Q23

> [!INDICATION]
> Nommer la matrice (confusion) ; diagonale = succès ; première ligne = recall de la classe 'adulte' ; efficacité = trace / 200.


#### Solution

C'est la **matrice de confusion** (200 obstacles de test, K = 8).

- La **diagonale** compte les bonnes classifications : $27+18+40+36+19 = 140$.
- **Première ligne** (classe réelle « adulte », 41 individus) : 27 bien classés, 4 pris pour des enfants, 3 pour des animaux, 5 pour des véhicules, 2 indéterminés → taux de réussite sur cette classe $\frac{27}{41} \approx 66\,\%$.
- **Efficacité globale** : $\frac{140}{200} = \boxed{70\,\%}$.

# Partie IV — Gestion dans la base de données

### Q24

> [!INDICATION]
> Traduire la requête : dates où le bus 3 a fonctionné = False.


#### Solution

La requête renvoie les **dates distinctes auxquelles le bus n°3 était en panne** (`fonctionnement` faux) : `SELECT DISTINCT date_jour FROM Passagers WHERE numero_bus = 3 AND NOT(fonctionnement)`.

### Q25

> [!INDICATION]
> COUNT(*) par date avec GROUP BY date_jour et filtre numero_bus = 1.


#### Solution

```sql
SELECT date_jour, COUNT(*) AS nb_passagers
FROM Passagers
WHERE numero_bus = 1
GROUP BY date_jour;
```

### Q26

> [!INDICATION]
> Jointure Acquisition × Passagers sur Id_bus = Id1, filtre Defaillance = 'Perte de signal' et date fixée.


#### Solution

```sql
SELECT a.Id_bus, a.Capteurs
FROM Acquisition a
JOIN Passagers p ON a.Id_bus = p.Id1
WHERE a.Defaillance = 'Perte de signal'
  AND p.Date_jour = '02_01_2024';
```

### Q27

> [!INDICATION]
> GROUP BY Id_bus, SUM(Reparations), HAVING > 10, ORDER BY DESC.


#### Solution

```sql
SELECT Id_bus, SUM(Reparations) AS total_reparations
FROM Acquisition
GROUP BY Id_bus
HAVING SUM(Reparations) > 10
ORDER BY total_reparations DESC;
```

**FIN**


---

## Bilan

- **Localisation** : isoler la focale dans (1) ; un contour (x, y, h, w) a pour hauteur en pixels h.
- **Image** : luminance = combinaison pondérée des composantes linéarisées (sRGB) ; l'image-intégrale échange un pré-calcul en Θ(h·w) contre des sommes de section en O(1).
- **KNN** : normaliser (5), calculer les distances, trier, voter parmi les K plus proches ; la matrice de confusion se lit diagonale = succès, efficacité = trace/effectif total.
- **SQL** : GROUP BY pour les agrégats, HAVING pour filtrer sur l'agrégat, JOIN pour croiser les tables, ORDER BY DESC pour le classement.

