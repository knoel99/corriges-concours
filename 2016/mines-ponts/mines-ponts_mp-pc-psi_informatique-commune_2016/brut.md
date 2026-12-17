# Mines-Ponts MP-PC-PSI — Informatique commune 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 1 h 30, sans ordinateur ni calculatrice. Ses 25 questions portent sur trois aspects de la modélisation d’une épidémie : l’exploitation de données annuelles par pays, l’intégration numérique d’un modèle à compartiments et la simulation d’un automate sur une grille. Les trois parties sont indépendantes. En Python, `np` désigne `numpy` et `rd` désigne `random`, conformément aux imports du sujet.

## Partie I — Tri et bases de données

### Q1
#### Solution

| Indice `i` | `L` à la fin de l’itération |
|---:|---|
| 1 | `[2, 5, 3, 1, 4]` |
| 2 | `[2, 3, 5, 1, 4]` |
| 3 | `[1, 2, 3, 5, 4]` |
| 4 | `[1, 2, 3, 4, 5]` |

### Q2
#### Solution

Avant la première itération, le préfixe `L[0:1]`, réduit à un élément, est trié.

Supposons `L[0:i]` trié au début de l’itération `i`. La valeur `x = L[i]` est sauvegardée. La boucle `while` décale d’une case vers la droite, sans changer leur ordre relatif, les éléments de la fin du préfixe strictement supérieurs à `x`. Elle termine car `j` décroît et reste positif ou nul. À l’arrêt, soit `j == 0`, soit `L[j-1] <= x`. L’écriture `L[j] = x` place donc `x` après des éléments inférieurs ou égaux et avant les éléments décalés. **Le préfixe `L[0:i+1]` est trié** et contient exactement les mêmes valeurs, avec leurs multiplicités, qu’avant l’itération.

L’invariant est ainsi établi. Pour `i = n-1`, le préfixe est la liste entière : **`tri(L)` trie `L` en place**. Si `n = 1`, la liste est déjà triée et aucune itération n’est nécessaire.

### Q3
#### Solution

- **Meilleur cas : $\Theta(n)$.** Pour une liste déjà triée, le corps du `while` n’est jamais exécuté ; il reste les $n-1$ itérations du `for`.
- **Pire cas : $\Theta(n^2)$.** Pour une liste strictement décroissante, il y a $i$ décalages à l’itération $i$, soit au total
  $$\sum_{i=1}^{n-1}i=\frac{n(n-1)}{2}$$

Le **tri fusion classique** est en **$\Theta(n\log n)$ dans le meilleur comme dans le pire cas** : il découpe systématiquement la liste en deux et les fusions traitent un volume total linéaire par niveau, sur un nombre logarithmique de niveaux.

### Q4
#### Solution

On compare les secondes composantes, mais on déplace les couples entiers.

```python
def tri_chaine(L):
    for i in range(1, len(L)):
        x = L[i]
        j = i
        while j > 0 and x[1] < L[j-1][1]:
            L[j] = L[j-1]
            j -= 1
        L[j] = x
```

### Q5
#### Solution

**Aucun des trois attributs ne convient seul.** Le nom `Bresil` et le code `BR` apparaissent sur deux années, et l’année 2010 concerne plusieurs pays. À raison d’une ligne par pays et par année, **le couple `(iso, annee)` peut servir de clé primaire** : `iso` identifie le pays et `annee` son relevé annuel.

### Q6
#### Solution

```sql
SELECT *
FROM palu
WHERE annee = 2010 AND deces >= 1000;
```

### Q7
#### Solution

```sql
SELECT p.nom, 100000.0 * p.cas / d.pop AS incidence
FROM palu AS p
JOIN demographie AS d
  ON d.pays = p.iso AND d.periode = p.annee
WHERE p.annee = 2011;
```

La jointure associe les cas à la population **du même pays et de la même année**. Le facteur `100000.0` donne un résultat pour 100 000 personnes et évite une division entière.

### Q8
#### Solution

```sql
SELECT nom
FROM palu
WHERE annee = 2010
ORDER BY cas DESC
LIMIT 1 OFFSET 1;
```

Après classement décroissant, `OFFSET 1` écarte le premier pays et `LIMIT 1` ne conserve que le suivant. Il n’y a pas d’ex æquo.

### Q9
#### Solution

La projection fournit des couples `(nom, deces)`. L’instruction de tri en place est :

```python
tri_chaine(deces2010)
```

## Partie II — Modèle à compartiments

### Q10
#### Solution

On choisit le vecteur d’état

$$X(t)=\begin{pmatrix}S(t)\\I(t)\\R(t)\\D(t)\end{pmatrix}$$

et la fonction polynomiale $f:\mathbb R^4\to\mathbb R^4$ définie par

$$f(S,I,R,D)=\begin{pmatrix}-rSI\\rSI-(a+b)I\\aI\\bI\end{pmatrix}$$

Alors $\boxed{X'(t)=f(X(t))}$. Les états physiques sont des vecteurs à composantes positives ou nulles de somme 1.

### Q11
#### Solution

Ligne 4, dans le corps de `f` :

```python
    return np.array([-r*X[0]*X[1],
                     r*X[0]*X[1] - (a+b)*X[1],
                     a*X[1], b*X[1]])
```

### Q12
#### Solution

À durée fixée, le pas vaut $\Delta t=t_{\max}/N$. Il est de $25/7\simeq 3{,}57$ pour les points et de $25/250=0{,}1$ pour les courbes. Avec sept pas, Euler utilise la pente de début de pas sur de grands intervalles : l’approximation est grossière et peut même donner des fractions négatives. Avec 250 pas, l’évolution est mieux approchée.

**La simulation à 250 pas est la plus longue** : elle demande 250 évaluations de `f` contre 7, à coût identique par pas.

### Q13
#### Solution

La ligne 7 se complète de la façon suivante :

```python
    S, I = X[0], X[1]
    c = r * S * Itau
    return np.array([-c, c - (a+b)*I, a*I, b*I])
```

Seul le terme de contagion fait intervenir la valeur retardée. À la ligne 28 :

```python
    Itau = XX[max(0, i-p)][1]
    X = X + dt * f(X, Itau)
```

Avant cette mise à jour, `X` est l’état d’indice `i`. Si `i >= p`, il faut donc lire l’état d’indice `i-p` ; sinon, l’histoire constante donne `XX[0][1]`.

### Q14
#### Solution

On conserve `f(X, Itau)` de Q13 en lui passant, comme second argument, l’intégrale approchée au lieu d’une seule valeur retardée. Après l’initialisation de `tt` et `XX`, on écrit :

```python
poids = [dt * h(j * dt) for j in range(p)]

for i in range(N):
    J = 0.0
    for j in range(p):
        J += poids[j] * XX[max(0, i-j)][1]
    X = X + dt * f(X, J)
    t = t + dt
    tt.append(t)
    XX.append(X)
```

Le rectangle d’indice `j` a pour largeur `dt` et pour abscisse gauche `j*dt`. Le terme infecté s’évalue à l’indice `i-j`, ou dans l’histoire initiale si cet indice est négatif.

## Partie III — Modélisation dans des grilles

### Q15
#### Solution

**`grille(n)` renvoie une liste de `n` lignes distinctes, chacune constituée de `n` zéros.** C’est une grille de taille $n\times n$ entièrement saine. Une nouvelle liste `L` est créée à chaque passage dans la boucle extérieure.

### Q16
#### Solution

```python
def init(n):
    G = grille(n)
    i = rd.randrange(n)
    j = rd.randrange(n)
    G[i][j] = 1
    return G
```

Les deux coordonnées sont tirées indépendamment et uniformément : chacune des $n^2$ cases a la même probabilité d’être choisie.

### Q17
#### Solution

```python
def compte(G):
    effectifs = [0, 0, 0, 0]
    for ligne in G:
        for etat in ligne:
            effectifs[etat] += 1
    return effectifs
```

### Q18
#### Solution

Le résultat est **de type `bool`**. Le produit des facteurs `etat - 1` est nul si et seulement si au moins un voisin est dans l’état `1`. Le test d’égalité renvoie donc `True` si la case est exposée, `False` sinon.

### Q19
#### Solution

Le test d’annulation du produit équivaut à chercher `1` parmi les voisins. Ligne 12, pour le bord supérieur hors coins :

```python
        return 1 in (G[0][j-1], G[0][j+1],
                     G[1][j-1], G[1][j], G[1][j+1])
```

Ligne 20, pour une case intérieure :

```python
        return 1 in (G[i-1][j-1], G[i-1][j], G[i-1][j+1],
                     G[i][j-1],               G[i][j+1],
                     G[i+1][j-1], G[i+1][j], G[i+1][j+1])
```

Pour couvrir aussi `n = 1`, autorisé dans le sujet, il faut ajouter juste après `n = len(G)`, **avant** le premier test de coin :

```python
    if n == 1:
        return False
```

La case unique n’a aucun voisin.

### Q20
#### Solution

```python
def suivant(G, p1, p2):
    n = len(G)
    H = grille(n)
    for i in range(n):
        for j in range(n):
            e = G[i][j]
            if e == 1:
                H[i][j] = 3 if rd.random() < p1 else 2
            elif e == 0:
                if est_exposee(G, i, j) and rd.random() < p2:
                    H[i][j] = 1
            else:
                H[i][j] = e
    return H
```

Une case saine non infectée par la transition garde le zéro initial de `H`. Toutes les expositions sont testées sur **l’ancienne grille `G`**, de sorte que la mise à jour est simultanée.

### Q21
#### Solution

```python
def simulation(n, p1, p2):
    G = init(n)
    c = compte(G)
    while c[1] != 0:
        G = suivant(G, p1, p2)
        c = compte(G)
    return [k / (n*n) for k in c]
```

Sans case infectée, aucun changement n’est possible. À chaque passage dans la boucle, au moins une case infectée devient définitivement rétablie ou décédée ; le nombre de ces cases définitives est majoré par $n^2$. La boucle termine donc.

### Q22
#### Solution

À l’arrêt, **$x_1=0$**. Les quatre états forment une partition, donc

$$\boxed{x_0+x_1+x_2+x_3=1}$$

Dans cette simulation sans vaccination, une case qui a été infectée ne redevient jamais saine. La proportion atteinte est donc

$$\boxed{x_{\mathrm{atteinte}}=1-x_0}$$

Elle vaut aussi **$x_2+x_3$** à l’arrêt.

### Q23
#### Solution

```python
def seuil(Lp2, Lxa):
    g, d = 0, len(Lp2) - 1
    if Lxa[g] > 0.5:
        return [Lp2[g], Lp2[g]]
    if Lxa[d] <= 0.5:
        raise ValueError("Seuil non franchi")
    while d - g > 1:
        m = (g + d) // 2
        if Lxa[m] > 0.5:
            d = m
        else:
            g = m
    return [Lp2[g], Lp2[d]]
```

Dans le cas d’un franchissement entre deux mesures, on conserve `Lxa[g] <= 0.5 < Lxa[d]`. Par croissance de `Lxa`, le test au milieu permet d’éliminer une moitié de l’intervalle d’indices. À l’arrêt, les indices sont consécutifs : **aucun encadrement plus fin ne se déduit des échantillons seuls**. Une valeur égale à `0.5` n’est pas un dépassement.

### Q24
#### Solution

**Non.** Sans le test, on pourrait vacciner la case initialement infectée, ou compter plusieurs vaccinations d’une même case. Le compteur `k` doit augmenter seulement lorsqu’une **nouvelle case saine** est immunisée. La boucle suppose en outre que `nvac <= n*n - 1`, puisqu’une case est déjà infectée.

### Q25
#### Solution

La grille contient $5^2=25$ cases, dont `int(0.2 * 25)`, soit **5**, sont vaccinées. L’appel renvoie **une grille aléatoire de taille $5\times5$ contenant 19 zéros, un `1`, cinq `2` et aucun `3`**. Les positions ne sont pas déterminées ; pour la grille renvoyée `G`, on a `compte(G) == [19, 1, 5, 0]`.

## Bilan

L’unité d’observation de la base est le couple pays-année. Dans le modèle à compartiments, les quatre dérivées ont une somme nulle et les termes retardés se lisent dans l’historique. Dans l’automate, les $n^2$ cases sont conservées et l’absence de case infectée caractérise l’état final.
