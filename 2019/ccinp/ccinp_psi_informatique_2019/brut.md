# CCINP PSI — Informatique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/caed23cd48e0b02e729e3fb1246a477fe4f7d78d#diff-ff6634db6cc8368229c8d162e1c4ffb9f3e8f826e0b8fac23572365a8d1ef309) |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière PSI, session 2019 (épreuve PSIIN07, vendredi 3 mai, 8 h–11 h, calculatrices interdites). Le sujet comporte **trois parties indépendantes** et porte sur une application d'intelligence artificielle en médecine : à partir d'une base de données décrivant des patients par six attributs biomécaniques du bassin et du rachis lombaire, il s'agit de prédire l'état du patient (« normal », « hernie discale », « spondylolisthésis »).

- **Partie I — Présentation** : mise en situation (base PATIENT/MEDICAL, labels 0/1/2), aucune question ;
- **Partie II — Analyse des données (Q1 à Q8)** : requêtes SQL (SELECT, JOIN, GROUP BY), intérêt et occupation mémoire de Numpy, séparation des données par groupe et matrice de visualisation (scatter/histogrammes) avec matplotlib ;
- **Partie III — Apprentissage et prédiction** : méthode KNN (Q9 à Q16 : normalisation min-max, distance euclidienne, tri fusion, K plus proches voisins, matrice de confusion) puis classifieur naïf bayésien gaussien (Q17 à Q23 : moyenne/variance, synthèse par groupe, probabilité de groupe, prédiction, passage au logarithme).

Langages imposés : **Python** (modules numpy et matplotlib.pyplot supposés importés) et **SQL** pour les questions de bases de données. Annexe page 12 : rappels de syntaxe Python/numpy.

**Lecture des figures** : les figures 1 à 3 illustrent les données ; la figure 4 (taux de réussite en fonction de K), sur laquelle porte Q16, est lue sur le PDF du sujet, à environ 0,5 point près.

## Partie I — Présentation

Aucun questionnement dans cette partie : elle définit le modèle de données (tables PATIENT et MEDICAL, attributs biomécaniques, labels `etat` ∈ {0, 1, 2}) et les deux méthodes de classification étudiées ensuite.

## Partie II — Analyse des données

### Q1
#### Solution
C'est la table MEDICAL qui porte l'attribut `etat` et la clé étrangère `idpatient` :

```sql
SELECT idpatient
FROM MEDICAL
WHERE etat = 'hernie discale';
```

### Q2
#### Solution
Jointure entre PATIENT et MEDICAL sur la clé primaire `id` = clé étrangère `idpatient` :

```sql
SELECT PATIENT.nom, PATIENT.prenom
FROM PATIENT
JOIN MEDICAL ON PATIENT.id = MEDICAL.idpatient
WHERE MEDICAL.etat = 'spondylolisthésis';
```

Équivalent avec sous-requête : `SELECT nom, prenom FROM PATIENT WHERE id IN (SELECT idpatient FROM MEDICAL WHERE etat = 'spondylolisthésis');`

### Q3
#### Solution
Regroupement par état. Comme un même patient peut posséder plusieurs relevés médicaux (plusieurs lignes dans MEDICAL), on compte les **patients distincts** :

```sql
SELECT etat, COUNT(DISTINCT idpatient) AS nb_patients
FROM MEDICAL
GROUP BY etat;
```

(`COUNT(*)` compterait les relevés médicaux et non les patients.)

### Q4
#### Solution
Pour des tableaux de grande taille, Numpy stocke les données dans un **bloc mémoire contigu de type homogène** (par exemple float32 : 4 octets par élément, contre un objet Python par élément dans une liste) et exécute les opérations **en boucle compilée (C)**, sans interpréteur Python par élément : le calcul est vectorisé, donc beaucoup plus rapide et la mémoire plus compacte. S'y ajoutent le broadcasting et les routines d'algèbre linéaire.

### Q5
#### Solution
`data` : N lignes × 6 colonnes de flottants codés sur 32 bits (norme IEEE 754), soit 4 octets par élément ; `etat` : N entiers codés sur 8 bits, soit 1 octet par élément. Avec N = 100 000 :

$$M_{data} = 100\,000 \times 6 \times 4 = 2\,400\,000\ \text{octets}$$

$$M_{etat} = 100\,000 \times 1 = 100\,000\ \text{octets}$$

$$\boxed{M_{totale} = 2\,500\,000\ \text{octets} = 2{,}5\ \text{Mo}}$$

### Q6
#### Solution
```python
def separationParGroupe(data, etat):
    groupes = [[], [], []]
    for i in range(len(data)):
        groupes[etat[i]].append(data[i])
    return groupes
```

La fonction renvoie une liste de 3 sous-tableaux (listes de lignes), chaque patient étant rangé dans le groupe correspondant à `etat[i]` ∈ {0, 1, 2}.

### Q7
#### Solution
Avec `n = len(data[0]) = 6` (nombre d'attributs) :

- **ARGS1** = `(n, n, i*n + j + 1)` : sous-figure (i, j) d'une matrice n×n, numérotée de 1 à n² en partant du haut gauche, de gauche à droite puis de haut en bas ;
- **TEST** = `(i != j)` : hors diagonale → nuage de points (scatter), diagonale → histogramme ;
- **ARGS2** = `(groupes[k][:, i], groupes[k][:, j], marker=mark[k])` : attribut i en abscisse, attribut j en ordonnée, un symbole par groupe k ;
- **ARGS3** = `(data[:, i],)` : histogramme de l'attribut i sur l'ensemble des patients.

### Q8
#### Solution
- **Diagonale** : histogramme des fréquences de chaque attribut pris isolément → distribution de chaque attribut (centre, dispersion, forme), et donc pertinence éventuelle d'une normalisation avant classification ;
- **Hors diagonale** : nuage de points de l'attribut i en fonction de l'attribut j, avec un symbole par état → lisibilité de la **séparation des classes** dans chaque projection 2D et mise en évidence d'attributs redondants (corrélés).

## Partie III.1 — Méthode KNN

### Q9
#### Solution
On ramène min(X) à 0 et max(X) à 1 par la transformation affine (min-max) :

$$\boxed{x_{norm,j} = \frac{x_j - \min(X)}{\max(X) - \min(X)}}$$

### Q10
#### Solution
```python
def min_max(X):
    mini = X[0]
    maxi = X[0]
    for x in X:
        if x < mini:
            mini = x
        if x > maxi:
            maxi = x
    return mini, maxi
```

Un seul parcours du vecteur : complexité **linéaire** O(len(X)).

### Q11
#### Solution
```python
def distance(z, data):
    dist = []
    for x in data:                       # x = ligne (n-uplet) de data
        s = 0
        for i in range(len(z)):
            s += (x[i] - z[i]) ** 2
        dist.append(s ** 0.5)            # norme euclidienne
    return dist
```

La fonction renvoie une liste de N distances euclidiennes entre z et chaque ligne de `data`. Variante vectorisée avec numpy : `return list(np.sqrt(((data - z) ** 2).sum(axis=1)))`.

### Q12
#### Solution
C'est le **tri fusion** (*merge sort*). Par rapport au tri par insertion (O(N²) au pire et en moyenne sur un ordre aléatoire), il garantit une complexité **O(N log N) dans tous les cas**. Inconvénient du programme proposé : il n'est **pas en place** — chaque appel construit de nouvelles listes (`tmp1`, `tmp2`, tranches `T1[1:]`, concaténations `[T1[0]] + fct(...)`), d'où une consommation mémoire importante et des copies coûteuses. Pour fusionner deux listes de longueur totale m, chaque appel de `fct` recopie une tranche et concatène des listes, soit jusqu'à O(m) opérations pour placer un seul élément : la fusion coûte O(m²), et le tri entier O(N²), comme le tri par insertion. De plus, `fct` s'appelle récursivement une fois par élément placé : pour une grande liste (N = 100 000 en Q5), la profondeur de récursion dépasse la limite de Python (1 000 appels par défaut) et le programme s'arrête sur une erreur.

### Q13
#### Solution
```python
def fct(T1, T2):
    if T1 == []:
        return T2                          # ligne 1
    if T2 == []:
        return T1                          # ligne 2
    if T1[0][0] < T2[0][0]:
        return [T1[0]] + fct(T1[1:], T2)
    else:
        return [T2[0]] + fct(T1, T2[1:])   # ligne 3
```

### Q14
#### Solution
- **Partie 1 (lignes 3–7)** : `dist = distance(z, data)` calcule les N distances euclidiennes entre z et chaque échantillon connu ; on construit la liste T des couples `[distance, indice i]` et on la trie par distance croissante. **Remarque** : `tri` renvoie une nouvelle liste, il faut donc écrire `T = tri(T)` — l'appel `tri(T)` seul (ligne 7) ne modifie pas T.
- **Partie 2 (lignes 10–12)** : `select` est un compteur par classe, initialisé à 0 ; pour chacun des K plus proches voisins (les K premières lignes de T trié), on incrémente `select[etat[T[i][1]]]`.
- **Partie 3 (lignes 15–21)** : on détermine l'indice `ind` du maximum de `select`, c'est-à-dire la **classe majoritaire** parmi les K voisins, et on le renvoie.
- Variables locales : `T` = couples [distance, indice de l'échantillon] triés par distance croissante ; `dist` = liste des distances de z à chaque échantillon connu ; `select` = histogramme des classes parmi les K plus proches voisins ; `ind` = indice de la classe majoritaire (classe prédite).

### Q15
#### Solution
Matrice de confusion pour K = 8 (ligne = état réel `etattest`, colonne = état prédit, d'après `mat[etattest[i], etatpredit[i]] += 1`) :

$$\begin{pmatrix} 23 & 4 & 7 \\ 7 & 11 & 1 \\ 5 & 2 & 40 \end{pmatrix}$$

- **Diagonale** : nombre de patients **bien classés** pour chaque état (vrais positifs) ; la trace donne le total de succès : 23 + 11 + 40 = 74, soit **74 % de réussite**.
- **Première ligne** (état réel 0 « normal ») : 34 patients réellement normaux, dont 23 bien classés (≈ 67,6 %), 4 prédits « hernie discale » et 7 prédits « spondylolisthésis ».
- **Première colonne** (prédit 0) : 35 patients prédits « normal », dont 23 le sont réellement (précision ≈ 23/35 ≈ 65,7 %) ; 7 étaient des hernies discales et 5 des spondylolisthésis (erreurs de la classe 0).

**Rôle** : la matrice de confusion évalue finement le classifieur — taux de succès global, erreurs par classe, précision et rappel de chaque classe.

### Q16
#### Solution
**Lecture de la courbe** (figure 4, à environ 0,5 point près) : le taux de réussite reste compris entre 69 % et 75 %. Il vaut environ 70 % pour K = 1 et 2, passe par son minimum (≈ 69 %) pour K = 3, croît ensuite irrégulièrement jusqu'à ≈ 74 % pour K = 8 (valeur retenue en Q15, dont la matrice donne bien 74 %) et K = 11, puis redescend vers ≈ 71 % pour K = 18 et 19.

**Interprétation** : pour K petit, la décision ne dépend que de quelques voisins et reste sensible au bruit et aux points atypiques ; pour K grand, le voisinage déborde sur les autres classes et le vote favorise la classe la plus représentée. Le meilleur compromis se situe vers K = 8 à 11 : le taux passe par un **maximum pour une valeur intermédiaire de K**.

**Critique** : l'efficacité reste moyenne. Au mieux, environ un patient sur quatre est mal classé, ce qui ne suffit pas pour poser seul un diagnostic médical. Le réglage de K ne fait gagner qu'environ 5 points, et sur 100 patients test des écarts de 1 à 2 points entre valeurs voisines de K ne sont pas significatifs (courbe en dents de scie). Choisir K d'après ce même jeu test rend le taux affiché optimiste : il faudrait régler K par **validation croisée** sur les données d'apprentissage et garder le jeu test pour l'évaluation finale. Avec trois classes, le vote peut donner des égalités dès que K ≥ 2, que K soit pair ou impair ; le code les tranche en faveur du plus petit numéro d'état (comparaison stricte, ligne 18) : « normal » l'emporte dès qu'il est à égalité. Enfin, chaque prédiction recalcule N distances et trie N couples : le coût croît avec la taille de la base.

## Partie III.2 — Classifieur naïf bayésien

### Q17
#### Solution
```python
def moyenne(x):
    n = len(x)
    s = 0
    for xi in x:
        s += xi
    return s / n

def variance(x):
    n = len(x)
    m = moyenne(x)
    s = 0
    for xi in x:
        s += (xi - m) ** 2
    return s / n
```

Complexité linéaire O(n) dans tous les cas : un parcours pour la somme, un second pour la variance, qui n'appelle `moyenne` qu'une fois, hors de la boucle (variance « population », divisée par n, comme rappelé dans l'énoncé).

### Q18
#### Solution
```python
def synthese(data, etat):
    groupes = separationParGroupe(data, etat)
    res = []
    for g in groupes:
        g = array(g)                       # conversion en array (colonnes faciles à extraire)
        ligne = []
        for j in range(len(g[0])):         # parcours des 6 attributs (colonnes)
            colonne = g[:, j]
            ligne.append([moyenne(colonne), variance(colonne)])
        res.append(ligne)
    return res
```

Renvoie une liste de 3 listes de 6 doublets `[moyenne, variance]`, regroupés par valeur de `etat` (0, 1, 2).

**Incohérence de l'énoncé à signaler** : la question demande la variance, mais le modèle de liste écrit σ et le tableau donné ensuite contient des écarts-types. Lues comme variances, ses valeurs donneraient pour le patient de Q21 une probabilité du groupe 0 de l'ordre de 10⁻⁵² au lieu de 1,1·10⁻¹⁵ ; lues comme écarts-types, on retrouve ≈ 3,5·10⁻¹⁵ avant multiplication par P(Y = y₀). La fonction renvoie bien la variance demandée, celle qu'attend `gaussienne(a, moy, v)` : pour réutiliser le tableau, il faut élever au carré sa seconde valeur.

### Q19
#### Solution
```python
from numpy import pi, exp, sqrt

def gaussienne(a, moy, v):
    return (1 / sqrt(2 * pi * v)) * exp(-(a - moy) ** 2 / (2 * v))
```

### Q20
#### Solution
```python
def probabiliteGroupe(z, data, etat):
    stats = synthese(data, etat)
    N = len(data)
    n = len(z)
    nb = len(stats)                        # 3 groupes
    probas = []
    for j in range(nb):
        p = list(etat).count(j) / N        # a priori P(Y = yj) = fréquence de la classe
        for i in range(n):
            moy, var = stats[j][i]
            p = p * gaussienne(z[i], moy, var)
        probas.append(p)
    return probas
```

`etat` est un array numpy, qui n'a pas de méthode `count` : `list(etat)` le convertit d'abord en liste (on peut aussi écrire `(etat == j).sum()`). La fonction renvoie la liste des 3 probabilités d'appartenance (numérateur de Bayes sous hypothèse d'indépendance : a priori × produit des gaussiennes).

### Q21
#### Solution
```python
def prediction(z, data, etat):
    probas = probabiliteGroupe(z, data, etat)
    ind = 0
    for k in range(1, len(probas)):
        if probas[k] > probas[ind]:
            ind = k
    return ind
```

`prediction(z, data, etat)` renvoie le **numéro du groupe** auquel appartient le plus probablement z (argmax des probabilités de groupe). Pour le patient test de l'énoncé (48,26 ; 16,42 ; 36,33 ; 31,84 ; 94,88 ; 28,34), les probabilités données (1,1·10⁻¹⁵ ; 7,4·10⁻¹⁶ ; 5,4·10⁻¹³) conduisent au groupe **2** (spondylolisthésis), ce qui est cohérent avec la valeur élevée de glissement (28,34 mm) et la table de synthèse.

### Q22
#### Solution
Le produit de nombreuses probabilités strictement inférieures à 1 devient très vite inférieur à la plus petite valeur positive représentable en virgule flottante (sous-flot, *underflow*) : avec 6 attributs, les probabilités de l'exemple sont déjà de l'ordre de 10⁻¹³ à 10⁻¹⁵, et un produit plus long peut descendre sous 10⁻³⁰⁸, valeur ramenée à 0. En passant au logarithme, les produits deviennent des **sommes** :

$$\log\!\Bigl(P(Y=y_j)\prod_i P(X_i=z_i \mid Y=y_j)\Bigr) = \log P(Y=y_j) + \sum_i \log P(X_i=z_i \mid Y=y_j)$$

Le logarithme étant une fonction croissante, l'argmax est conservé : on retient le groupe qui maximise cette somme, avec des calculs numériquement stables (et comparables en ordre de grandeur).

### Q23
#### Solution
Le taux de réussite est la trace de la matrice de confusion (patients bien classés) divisée par la somme de tous ses coefficients (patients testés).

KNN (K = 8), matrice de la page 8, effectif 34 + 19 + 47 = 100 :

$$\begin{pmatrix} 23 & 4 & 7 \\ 7 & 11 & 1 \\ 5 & 2 & 40 \end{pmatrix} \qquad \text{trace} = 23 + 11 + 40 = 74$$

$$\boxed{\text{taux de réussite KNN} = \frac{74}{100} = 74\ \%}$$

Classifieur naïf bayésien, matrice de l'énoncé, effectif 40 + 20 + 60 = 120 :

$$\begin{pmatrix} 23 & 9 & 8 \\ 9 & 10 & 1 \\ 10 & 1 & 49 \end{pmatrix} \qquad \text{trace} = 23 + 10 + 49 = 82$$

$$\boxed{\text{taux de réussite naïf bayésien} = \frac{82}{120} \approx 68{,}3\ \%}$$

**Erreur d'énoncé à signaler** : l'énoncé annonce le même jeu de 100 données test que pour KNN, mais cette matrice totalise 120 patients, dont 40, 20 et 60 par état réel (34, 19 et 47 pour KNN) : ce n'est pas le même jeu test. Le taux se calcule sur l'effectif de la matrice ; diviser 82 par 100 donnerait 82 %, valeur incompatible avec la matrice.

**Discussion** : sur cet exemple, KNN (74 %) fait un peu mieux que le classifieur naïf bayésien (≈ 68 %), sur des jeux test différents toutefois. Les deux méthodes reconnaissent bien le spondylolisthésis (40/47 ≈ 85 % et 49/60 ≈ 82 %), mais séparent mal les patients normaux des hernies discales (23/34 ≈ 68 % et 11/19 ≈ 58 % pour KNN, 23/40 ≈ 57,5 % et 10/20 = 50 % pour le bayésien) : sur la figure 3, ronds et croix se mêlent. L'hypothèse d'indépendance est fausse ici : le tableau 1 vérifie incidence_bassin = orientation_bassin + pente_sacrum (63,03 = 22,55 + 40,48, et de même, à l'arrondi près, sur les autres lignes), et la figure 2 montre des nuages allongés, donc des attributs corrélés (incidence et angle de lordose, par exemple) ; le bayésien naïf en pâtit. Il a en revanche un coût de prédiction faible : une fois `synthese` calculée, classer un patient demande O(n) opérations par groupe, alors que KNN recalcule N distances et trie à chaque patient. À environ 70 % de réussite, aucune des deux méthodes ne suffit pour poser seule un diagnostic ; pour les départager, il faudrait les évaluer sur le même jeu test, idéalement par validation croisée.

## Bilan

- **SQL** : `SELECT ... WHERE` (Q1), jointure ou sous-requête `IN` (Q2), `GROUP BY` avec `COUNT(DISTINCT ...)` pour compter des patients et non des relevés (Q3).
- **Numpy** : tableaux homogènes en mémoire contiguë, calculs vectorisés en C (Q4) ; tailles : float32 = 4 o, uint8 = 1 o → 2,5 Mo pour N = 100 000 patients × 6 attributs (Q5).
- **Visualisation** : séparation par groupe (Q6) ; matrice n×n de sous-figures `subplot(n, n, i*n+j+1)`, scatter hors diagonale avec un marqueur par classe, histogramme sur la diagonale (Q7–Q8).
- **KNN** : normalisation min-max (Q9), min/max en O(n) (Q10), distance euclidienne (Q11), tri fusion O(N log N) en principe, mais O(N²) et non en place dans le programme proposé (Q12–Q13), vote majoritaire sur les K voisins (Q14), matrice de confusion — ligne = réel, colonne = prédit, trace = succès (Q15), taux de 69 % à 74 % selon K, choix de K par validation croisée (Q16).
- **Naïf bayésien gaussien** : moyenne et variance en O(n) (Q17), synthèse [moyenne, variance] par attribut et par classe (Q18), densité gaussienne (Q19), probabilité de groupe = a priori × produit des conditionnelles (Q20), prédiction par argmax (Q21), passage au logarithme contre le sous-flot (Q22), taux de réussite = trace / effectif de la matrice : 74 % pour KNN, 82/120 ≈ 68 % pour le bayésien (Q23).
- **Erreurs d'énoncé à signaler** : le tableau de Q18 donne des écarts-types et non des variances ; la matrice du bayésien (Q23) totalise 120 patients et non 100 ; la ligne 7 de `KNN` doit être `T = tri(T)` (Q14). Les valeurs de la figure 4 (Q16) sont lues à environ 0,5 point près.
