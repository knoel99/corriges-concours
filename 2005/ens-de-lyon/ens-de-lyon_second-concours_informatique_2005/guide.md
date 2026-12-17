# ENS de Lyon Second concours — Informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure trois heures et comporte huit questions. Le problème est de calculer le terme $v_n$ de la suite obtenue en appliquant successivement les matrices $A(j)$ au vecteur initial $v_0$. Les préliminaires traitent les cas scalaire et matriciel constant, puis le calcul direct dans le cas affine. La deuxième partie regroupe les facteurs du produit en blocs pour accélérer le calcul de $v_n$. La troisième établit le coût de l’évaluation multipoint qui rend ce gain possible.

Les matrices dépendent de l’indice par la loi affine suivante.

$$A(x)=A_1x+A_0$$

La relation de récurrence est

$$v_{j+1}=A(j)v_j$$

On reprend le modèle du sujet, qui compte les opérations arithmétiques sur $\mathbb C$. Le pseudo-code suit la syntaxe de Python et suppose une arithmétique exacte. Un polynôme est représenté par ses coefficients en ordre croissant, zéros compris. `MulPoly(a, b)` reçoit deux listes de même longueur $d$ et renvoie $2d-1$ coefficients. `EvalPoly(a, points)` renvoie les valeurs dans l’ordre des points. On note $\log$ le logarithme en base $2$.

**Organisation des trois heures.** Les calculs directs de Q1.1, Q2.1, Q2.2, Q3.1 et Q7 sont accessibles avec les seules définitions. Compter environ 45 minutes pour Q1 à Q3, une heure pour Q4 à Q6 et 45 minutes pour Q7 et Q8 laisse 30 minutes pour relire les analyses de coût. Q5.2 et Q8.3 demandent les justifications les plus longues. On peut aborder Q7 et Q8 dès qu’on maîtrise la division euclidienne, puis revenir à Q6.4 pour y utiliser la borne obtenue.

## 1 — Préliminaires

**Rappels de cours.** Une suite définie par un produit se calcule en appliquant d’abord le facteur situé le plus à droite. Le développement de Taylor d’un polynôme en un point est exact. Enfin, élever une matrice au carré double l’exposant si la matrice est déjà une puissance d’une matrice fixée.

### Q1

> [!INDICATION]
> Pour 1.1 et 1.2, écrire le quotient entre deux termes successifs et repérer le produit d’entiers qui se forme. Réutiliser le terme déjà calculé pour obtenir le suivant.

> [!INDICATION]
> Pour 1.3, distinguer la dérivée évaluée en $\alpha$ du coefficient de Taylor d’ordre $j$. Chercher quel facteur relie les deux.

> [!INDICATION]
> Dans la convolution fournie par l’énoncé, repérer quel terme du second polynôme peut se combiner avec le terme d’indice $\ell$ du premier. Compter séparément la préparation des deux listes et le traitement après le produit.

#### Solution

**1.1.** Ici $A(j)$ vaut $j+1$. L’égalité $v_{j+1}=(j+1)v_j$ et l’initialisation à $1$ donnent

$$\boxed{v_n=n!}$$

**1.2.** La boucle calcule les factorielles successives à partir de $0!$. Elle utilise $n-1$ multiplications, soit $O(n)$ opérations.

```python
def factorielles(n):
    f = [1] * n
    for j in range(1, n):
        f[j] = j * f[j - 1]
    return f
```

**1.3.** Formons les deux polynômes de l’identité donnée.

$$R(x)=\sum_{j=0}^{n-1} j!\,a_jx^{n-1-j}$$

$$S(x)=\sum_{j=0}^{n-1}\frac{\alpha^j}{j!}x^j$$

Dans leur produit, le terme de $R$ d’indice $\ell$ contribue au coefficient en $x^{n-1-j}$ avec le terme de $S$ d’indice $\ell-j$, pour $\ell\ge j$. On obtient

$$[x^{n-1-j}](RS)=\sum_{\ell=j}^{n-1}\frac{\ell!}{(\ell-j)!}a_\ell\alpha^{\ell-j}$$

Cette somme est $a^{(j)}(\alpha)$. La formule de Taylor polynomiale donne

$$\boxed{\widetilde a_j=\frac{[x^{n-1-j}](RS)}{j!}}$$

Pour voir le rôle des indices, prenons un polynôme de degré au plus $2$, représenté par trois coefficients. Pour $j=1$, on cherche le coefficient de $x^1$ de $RS$. Il reçoit une contribution du terme de degré $1$ de $R$ et une du terme constant de $R$.

$$[x^1](RS)=a_1+2a_2\alpha$$

Cet exemple retrouve la valeur de la dérivée première en $\alpha$. Pour un ordre $j$ quelconque, l’extraction se fait à l’indice $n-1-j$ et la division par $j!$ fournit le bon coefficient de Taylor.

```python
def translater(a, alpha):
    n = len(a)
    f = factorielles(n)
    renverse = [0] * n
    poids = [1] * n
    renverse[n - 1] = a[0]
    puissance = 1
    for j in range(1, n):
        puissance = puissance * alpha
        renverse[n - 1 - j] = f[j] * a[j]
        poids[j] = puissance / f[j]
    produit = MulPoly(renverse, poids)
    resultat = [produit[n - 1]]
    for j in range(1, n):
        resultat.append(produit[n - 1 - j] / f[j])
    return resultat
```

Les factorielles, les puissances de $\alpha$, la préparation de $R$, celle de $S$ et les divisions finales coûtent chacune $n-1$ opérations. Avec la multiplication, le coût est

$$T_{\mathrm{translation}}(n)\le M(n)+5(n-1)$$

Il est **au plus $M(n)+5n$**.

> [!METHODE]
> Quand un calcul comporte de nombreuses sommes de produits, chercher une convolution. Ici, la pondération par les factorielles sépare la dépendance en $\ell$ de la dépendance en $\ell-j$. Le renversement permet d’encoder cette différence d’indices dans le produit ordinaire.

### Q2

> [!INDICATION]
> Pour 2.1, remplacer chaque facteur du produit initial par sa valeur dans le cas constant. Pour 2.2, compter le coût d’une entrée du résultat avant de le multiplier par le nombre d’entrées.

> [!INDICATION]
> Pour 2.3, suivre l’exposant après chaque mise au carré. Exploiter l’hypothèse sur $n$ et repérer à quel moment intervient le vecteur.

#### Solution

**2.1.** Les $n$ facteurs valent tous $A_0$, donc

$$\boxed{v_n=A_0^n v_0}$$

**2.2.** Un coefficient de chaque produit est la somme de $m$ produits. En initialisant la somme au premier produit, on fait $m$ multiplications et $m-1$ additions.

```python
def somme_produits(ligne, colonne):
    total = ligne[0] * colonne[0]
    for j in range(1, len(ligne)):
        total = total + ligne[j] * colonne[j]
    return total


def produit_matrice_vecteur(P, v):
    return [somme_produits(ligne, v) for ligne in P]


def produit_matrices(P, Q):
    colonnes = list(zip(*Q))
    return [[somme_produits(ligne, col) for col in colonnes] for ligne in P]
```

Le produit matrice-vecteur comporte $m$ coefficients et le produit matrice-matrice en comporte $m^2$. Les deux coûts valent respectivement

$$\boxed{T_{\mathrm{mv}}(m)=2m^2-m}$$

$$\boxed{T_{\mathrm{mm}}(m)=2m^3-m^2}$$

Les bornes strictes demandées suivent pour $m\ge1$, comme dans les hypothèses générales. Si l’on inclut $m=0$ dans la formulation locale de Q2, les deux produits vides coûtent zéro et les inégalités deviennent larges.

**2.3.** Puisque $n$ est une puissance de $2$, on effectue $\log n$ mises au carré à partir de $A_0$. Après $s$ mises au carré, l’exposant est $2^s$. On applique à la fin la matrice obtenue à $v_0$.

```python
def terme_constant(A0, v0, n):
    puissance = A0
    while n > 1:
        puissance = produit_matrices(puissance, puissance)
        n //= 2
    return produit_matrice_vecteur(puissance, v0)
```

$$\boxed{T_2(m,n)=(2m^3-m^2)\log n+2m^2-m}$$

Le coût est $O(m^3\log n)$ pour $n>1$. La constante devant le terme $m^3\log n$ vaut **$2$**. À $m$ fixé, le coefficient de $\log n$ est $2m^3-m^2$. Pour $n=1$, il reste un produit matrice-vecteur.

> [!PIEGE]
> Pour les bornes strictes de 2.2, le point de départ de la somme compte. Une accumulation initialisée à zéro exécute une addition supplémentaire par entrée. Partir du premier produit donne le nombre d’additions requis.

### Q3

> [!INDICATION]
> Décomposer une itération du calcul direct en évaluation de la matrice et application au vecteur. Écrire l’invariant au début de l’itération.

> [!INDICATION]
> Pour comparer les coûts, former leur quotient avant la substitution numérique. Conserver la dépendance en $m$ jusqu’à la fin du calcul.

#### Solution

**3.1.** Pour chaque coefficient, on effectue une multiplication par $\alpha$ suivie d’une addition.

```python
def evaluer_affine(A0, A1, alpha):
    m = len(A0)
    return [
        [A1[r][c] * alpha + A0[r][c] for c in range(m)]
        for r in range(m)
    ]
```

Le coût est **exactement $2m^2$ opérations**.

**3.2.** La boucle applique les facteurs de droite à gauche. Avant l’itération d’indice $j$, le vecteur vaut $v_j$. La mise à jour le multiplie à gauche par $A(j)$ et donne $v_{j+1}$.

```python
def terme_direct(A0, A1, v0, n):
    v = v0
    for j in range(n):
        v = produit_matrice_vecteur(evaluer_affine(A0, A1, j), v)
    return v
```

Une itération combine une évaluation et un produit matrice-vecteur.

$$\boxed{T_3(m,n)=(4m^2-m)n}$$

Le coût est $O(m^2n)$, avec **$4$** devant le terme $m^2n$. À $m$ fixé, le coefficient de $n$ est $4m^2-m$.

**3.3.** En comparant les nombres d’opérations précédents, on trouve

$$\frac{T_3(m,n)}{T_2(m,n)}=\frac{(4m^2-m)n}{(2m^3-m^2)\log n+2m^2-m}$$

Le facteur est d’ordre $n/(m\log n)$. Pour $m$ fixé, il croît comme $n/\log n$.

$$\frac{2^{14}}{\log(2^{14})}\approx 1{,}17\cdot 10^3$$

Le facteur est de **l’ordre du millier pour les petites dimensions**. Il vaut environ $3{,}28\cdot10^3$ pour $m=1$ avec les comptes exacts.

Dans le cas constant, les mises au carré regroupent l’effet de plusieurs étapes, puisque toutes les matrices sont égales. Dans le cas affine général, chaque étape du calcul direct utilise une valeur différente de $A$. La suite de l’épreuve cherche comment regrouper aussi ces étapes.

## 2 — Calcul de $v_n$ via les matrices de polynômes

Pour une puissance de $2$ notée $i$, on regroupe $i$ facteurs successifs dans la matrice polynomiale

$$N_i(x)=A(x+i-1)\cdots A(x)$$

**Rappels de cours.** Le produit matriciel est associatif et l’ordre des facteurs doit être conservé. L’évaluation en un scalaire préserve les sommes et les produits de polynômes. Dans un arbre binaire de produits, on obtient le coût d’un niveau en multipliant le nombre de nœuds par le coût d’une fusion.

### Q4

> [!INDICATION]
> Pour 4.1 et 4.2, reprendre la formule du coefficient d’un produit matriciel avec des entrées polynomiales. Suivre à la fois le nombre de coefficients à additionner et le degré maximal.

> [!INDICATION]
> Pour 4.3, comparer directement $A(x+j+1)$ et $A(x+j)$. Pour 4.4, utiliser l’associativité pour regrouper d’abord les facteurs voisins et poursuivre par paires équilibrées.

> [!INDICATION]
> Indexer les niveaux par le nombre de facteurs contenus dans un bloc. Mettre en regard le nombre de fusions au niveau courant et la majoration de leur coût par l’inégalité de l’énoncé sur $M$.

#### Solution

**4.1.** Chaque entrée du résultat est une somme de $m$ produits.

$$(PQ)_{r,c}=\sum_{t=1}^{m}P_{r,t}Q_{t,c}$$

```python
def completer(a, d):
    return a + [0] * (d - len(a))


def produit_matrices_polynomiales(P, Q, d):
    m = len(P)
    resultat = []
    for r in range(m):
        ligne = []
        for c in range(m):
            total = MulPoly(completer(P[r][0], d), completer(Q[0][c], d))
            for t in range(1, m):
                terme = MulPoly(completer(P[r][t], d), completer(Q[t][c], d))
                total = [a + b for a, b in zip(total, terme)]
            ligne.append(total)
        resultat.append(ligne)
    return resultat
```

Il y a $m^3$ multiplications polynomiales de coût $M(d)$ et $m^2(m-1)$ additions de listes de $2d-1$ coefficients. Pour des entrées génériques, les $2d-1$ coefficients du produit de deux polynômes scalaires sont des valeurs différentes les unes des autres, des entrées et des constantes déjà disponibles. Chaque coefficient requiert alors une opération qui produit sa valeur. Ainsi $M(d)\ge 2d-1$.

$$\boxed{T_{\mathrm{produit}}(m,d)<2m^3M(d)}$$

**4.2.** Chaque entrée d’un produit est une somme de produits d’entrées. Les bornes sur les degrés s’additionnent donc à chaque multiplication. Il y a $i$ facteurs de degré au plus $1$.

$$\boxed{\deg N_i\le i}$$

La borne signifie que chaque coefficient de degré supérieur à $i$ est nul. Elle couvre ainsi le cas où $N_i$ est la matrice nulle.

**4.3.** Le coefficient en $x$ est toujours $A_1$. En notant $C_j$ le coefficient constant de $A(x+j)$, on a $C_0=A_0$ puis

$$C_{j+1}=C_j+A_1$$

```python
def matrice_affine(C, D):
    m = len(C)
    return [[[C[r][c], D[r][c]] for c in range(m)] for r in range(m)]


def facteurs_affines(A0, A1, i):
    m = len(A0)
    C = A0
    facteurs = [matrice_affine(C, A1)]
    for _ in range(1, i):
        C = [[C[r][c] + A1[r][c] for c in range(m)] for r in range(m)]
        facteurs.append(matrice_affine(C, A1))
    return facteurs
```

La liste contient aussi le facteur initial $A(x)$. Les $i-1$ additions matricielles coûtent **$(i-1)m^2$ opérations**.

**4.4.** On range les facteurs par décalage croissant et on fusionne les blocs adjacents. Dans chaque paire, on multiplie le bloc de droite par le bloc de gauche, dans cet ordre. Le résultat est le produit des facteurs de ce bloc, par décalage décroissant.

```python
def bloc_par_arbre(A0, A1, i):
    blocs = facteurs_affines(A0, A1, i)
    taille = 1
    while len(blocs) > 1:
        taille *= 2
        suivants = []
        for j in range(0, len(blocs), 2):
            produit = produit_matrices_polynomiales(blocs[j + 1], blocs[j], taille)
            suivants.append([[a[:taille + 1] for a in ligne] for ligne in produit])
        blocs = suivants
    return blocs[0]
```

Avec quatre facteurs, les deux premiers blocs de la liste représentent respectivement les indices $0,1$ et les indices $2,3$. Le second bloc devient le facteur de gauche au dernier niveau.

$$N_4(x)=\bigl(A(x+3)A(x+2)\bigr)\bigl(A(x+1)A(x)\bigr)$$

Cette écriture fournit l’invariant de la boucle. À chaque niveau, le bloc correspondant à un intervalle d’indices contient leur produit en ordre décroissant.

Au niveau $\ell$, il y a $i/2^\ell$ produits d’opérandes de degrés au plus $2^{\ell-1}$. On peut compléter les listes des opérandes à $2^\ell$ coefficients. Le coût du niveau est majoré par $2m^3(i/2^\ell)M(2^\ell)$. Par l’hypothèse de décroissance lors d’une division par deux,

$$M(2^\ell)\le \frac{2^\ell}{i}M(i)$$

Chaque niveau coûte donc au plus $2m^3M(i)$. Avec les $\log i$ niveaux et la préparation des facteurs, on obtient **$O(m^3M(i)\log i)$ opérations** pour $i>1$. Si $i=1$, le résultat est donné par les coefficients de $A$.

> [!METHODE]
> Une borne en degrés se traduit en longueur de liste en comptant le terme constant. Au niveau $\ell$, le résultat peut avoir $2^\ell+1$ coefficients, alors que ses deux opérandes en ont au plus $2^{\ell-1}+1$. Les tailles de multiplication se choisissent à partir des opérandes.

### Q5

> [!INDICATION]
> Pour 5.1, voir la translation comme une opération sur chacune des entrées. Pour absorber le coût linéaire supplémentaire, reprendre le raisonnement sur le nombre de coefficients à produire.

> [!INDICATION]
> Dans 5.2, comparer les deux moitiés de la liste des facteurs selon le décalage de leur argument. Chercher quelle donnée calculée dans la première moitié peut être réutilisée dans la seconde.

#### Solution

**5.1.** On applique `translater` à chacune des $m^2$ entrées. On fournit la longueur $n$ des listes de coefficients dans la fonction.

```python
def translater_matrice(P, alpha, n):
    return [
        [translater(completer(a, n), alpha) for a in ligne]
        for ligne in P
    ]
```

Le coût est au plus $m^2(M(n)+5n)$. La borne $M(n)\ge 2n-1$ de Q4.1 permet d’obtenir **$O(m^2M(n))$ opérations**.

**5.2.** Le cas de base est $N_1(x)=A(x)$. Pour $i>1$, posons $r=i/2$. En séparant les $i$ facteurs au milieu, on obtient

$$\boxed{N_i(x)=N_r(x+r)N_r(x)}$$

On calcule $N_r$ une fois, puis sa translation. Les deux facteurs ont degré au plus $r$, donc $i$ coefficients par entrée suffisent pour fournir les opérandes aux fonctions de translation et de produit.

```python
def matrice_bloc(A0, A1, i):
    if i == 1:
        return matrice_affine(A0, A1)
    r = i // 2
    droite = matrice_bloc(A0, A1, r)
    gauche = translater_matrice(droite, r, i)
    produit = produit_matrices_polynomiales(gauche, droite, i)
    return [[a[:i + 1] for a in ligne] for ligne in produit]
```

La translation coûte $O(m^2M(i))$ et la multiplication $O(m^3M(i))$. Pour une constante $C$, le coût vérifie

$$T(i)\le T(i/2)+Cm^3M(i)$$

L’inégalité admise sur $M$ borne la somme des coûts par une série géométrique de raison $1/2$. Avec un coût arithmétique nul pour $i=1$, on obtient **$T(i)=O(m^3M(i))$**.

En développant la récurrence, le travail au rang $j$ est dominé par $Cm^3M(i/2^j)$. La même inégalité sur $M$ s’applique à chaque division par deux.

$$T(i)\le Cm^3M(i)\sum_{j=0}^{\log i-1} 2^{-j}$$

La somme est inférieure à $2$. Dans Q4.4, la réduction du coût d’une fusion à mesure que les blocs raccourcissent était compensée par le nombre de fusions. Ici, il y a un seul appel de demi-taille, dont le résultat sert aux deux facteurs.

### Q6

> [!INDICATION]
> Écrire le premier bloc, puis celui qui commence à l’indice $i$. Identifier dans chacun les arguments de $A$ et la valeur de $x$ qui produit cette liste dans $N_i(x)$.

> [!INDICATION]
> Pour 6.2 et 6.3, établir les coûts de la construction, des évaluations et des applications au vecteur. La borne placée au premier argument de $E$ est stricte.

> [!INDICATION]
> Pour utiliser la borne au cas carré en 6.4, rapprocher la taille d’un bloc du nombre de blocs. Examiner comment compléter à la fois les listes de coefficients et la liste des points.

#### Solution

**6.1.** Le bloc commençant à l’indice $ji$ agit par $N_i(ji)$ sur $v_{ji}$.

$$v_{(j+1)i}=N_i(ji)v_{ji}$$

En appliquant les $k$ blocs dans cet ordre, il vient

$$\boxed{v_n=N_i((k-1)i)\cdots N_i(i)N_i(0)v_0}$$

Pour $k=1$, le seul facteur est $N_i(0)$.

Pour $n=16$ et $i=4$, les évaluations se font en $0$, $4$, $8$ et $12$. Le vecteur passe successivement par les états $v_4$, $v_8$ et $v_{12}$ avant d’atteindre $v_{16}$. La même matrice polynomiale représente le motif de quatre facteurs dans chacun des blocs.

**6.2.** On calcule $N_i$ par Q5.2. Pour chacune de ses entrées, on utilise l’évaluation multipoint sur la même liste de points. On applique ensuite les matrices évaluées au vecteur dans l’ordre croissant des indices.

```python
def terme_par_blocs(A0, A1, v0, n, i, evaluer=EvalPoly):
    k = n // i
    N = matrice_bloc(A0, A1, i)
    points = [j * i for j in range(k)]
    m = len(A0)
    valeurs = [[evaluer(N[r][c], points) for c in range(m)] for r in range(m)]
    v = v0
    for j in range(k):
        B = [[valeurs[r][c][j] for c in range(m)] for r in range(m)]
        v = produit_matrice_vecteur(B, v)
    return v
```

Pour $i=1$, chaque bloc correspond à un seul facteur $A(j)$. En évaluant ces facteurs par Q3.1 à mesure qu’on en a besoin, on retrouve exactement Q3.2.

**6.3.** La construction coûte $O(m^3M(i))$. Chaque entrée de $N_i$ a un degré strictement inférieur à $i+1$. Les $k$ produits matrice-vecteur coûtent $k(2m^2-m)$ opérations et la préparation des points coûte au plus $O(k)$.

$$\boxed{T_{\mathrm{blocs}}=O\bigl(m^3M(i)+m^2E(i+1,k)+km^2\bigr)}$$

**6.4.** Pour $n=4^q$, on prend $i=2^q$. Le nombre de blocs $k$ vaut alors aussi $\sqrt n$. Soit $s$ la plus petite puissance de $4$ supérieure ou égale à $i+1$. Elle vérifie $i<s\le 4i$. On complète chaque liste de coefficients et la liste des points jusqu’à la longueur $s$ avec des zéros. Les $k$ premières valeurs donnent les évaluations cherchées.

Le choix $i=\sqrt n$ garde de l’ordre de $\sqrt n$ à la fois le nombre de points et le degré maximal. Par exemple, un bloc de longueur $8$ peut donner une entrée à neuf coefficients. Avec huit points, on peut alors passer à seize coefficients et seize points pour appliquer la borne au cas carré. Les huit premières composantes du résultat donnent alors les valeurs aux points d’origine.

```python
def evaluer_apres_remplissage(a, points):
    s = 1
    while s < max(len(a), len(points)):
        s *= 4
    valeurs = EvalPoly(completer(a, s), completer(points, s))
    return valeurs[:len(points)]


def terme_sous_lineaire(A0, A1, v0, n):
    if n == 1:
        return produit_matrice_vecteur(A0, v0)
    i = 1
    while i * i < n:
        i *= 2
    return terme_par_blocs(A0, A1, v0, n, i, evaluer_apres_remplissage)
```

L’évaluation de chaque entrée coûte $O(M(s)\log s)$. Avec $s=O(\sqrt n)$ et $M(s)=O(s\log s)$, le coût total pour $n>1$ est majoré par

$$\boxed{T_{\mathrm{blocs}}=O\bigl(m^3\sqrt n\,\log n+m^2\sqrt n\,(\log n)^2\bigr)}$$

À $m$ fixé, le rapport à $n$ tend vers zéro, puisque $(\log n)^2/\sqrt n$ tend vers zéro. L’algorithme est donc **sous-linéaire en $n$**.

> [!PIEGE]
> Le second argument de $E$ compte les points. Le premier est une longueur de liste qui doit être strictement supérieure au degré. En particulier, la borne $\deg N_i\le i$ permet le coût $E(i+1,k)$ dans Q6.3. Le remplissage de Q6.4 garantit ensuite les deux longueurs requises.

## 3 — Évaluation rapide d’un polynôme en plusieurs points

**Rappels de cours.** La division euclidienne de $a$ par $b$ donne un reste de degré strictement inférieur à celui de $b$. En une racine de $b$, le terme contenant le quotient s’annule. Cette propriété permet de garder des polynômes de plus en plus courts en descendant vers des groupes de points de plus en plus petits.

### Q7

> [!INDICATION]
> Regrouper les termes de $a$ sous forme emboîtée en partant du coefficient de plus haut degré. Pour plusieurs points, comparer le coût de la répétition avec le nombre de coefficients et le nombre de valeurs à produire.

#### Solution

**7.1.** On applique la méthode de Horner. Après le traitement de l’indice $j$, l’accumulateur représente la valeur en $\alpha_1$ de $\sum_{\ell=j}^{n-1}a_\ell x^{\ell-j}$.

```python
def horner(a, alpha):
    valeur = a[-1]
    for j in range(len(a) - 2, -1, -1):
        valeur = valeur * alpha + a[j]
    return valeur
```

Chaque étape coûte deux opérations. Le coût est **$2(n-1)$**, avec **$2$** comme constante devant $n$.

Par exemple, pour quatre coefficients, on peut écrire l’expression suivante.

$$a(\alpha_1)=\bigl((a_3\alpha_1+a_2)\alpha_1+a_1\bigr)\alpha_1+a_0$$

Chaque paire de parenthèses correspond à l’état de l’accumulateur avant la multiplication suivante. Cette structure élimine le calcul séparé des puissances.

**7.2.** En répétant Horner indépendamment pour chaque point, on obtient

$$\boxed{E(n,p)\le 2p(n-1)}$$

Pour $p=1$, le coût est linéaire en la taille de l’entrée. Au point $1$, par exemple, on doit combiner les $n$ coefficients par des opérations binaires, ce qui en requiert au moins $n-1$. Quand $p=n$, la répétition de Horner a un coût quadratique. La Q8 construit une évaluation de l’ordre de $O(n(\log n)^2)$ sous l’hypothèse sur $M$.

Pour justifier la borne inférieure au point $1$, on peut représenter le calcul arithmétique par un graphe de dépendances. Les sommets qui contribuent à la sortie forment un graphe connexe avec au moins les $n$ coefficients d’entrée et les $t$ opérations utiles. Les opérations étant binaires, il possède au plus $2t$ arêtes. La connexité impose au moins $n+t-1$ arêtes, d’où $t\ge n-1$.

### Q8

> [!INDICATION]
> Lier un sous-ensemble de points à un polynôme qui s’y annule. Construire ces polynômes par fusions de groupes voisins.

> [!INDICATION]
> Pour 8.2, borner le degré du quotient et repérer la partie du diviseur qui peut contribuer aux coefficients cherchés du reste. Pour 8.3, comparer les valeurs du dividende et du reste aux racines du diviseur.

> [!INDICATION]
> Pendant la descente, écrire le nombre de restes à calculer à une profondeur donnée et la taille de chacun. Réutiliser les produits préparés avant la descente et sommer les coûts par profondeur.

#### Solution

**8.1.** Pour $n\ge2$, le nombre $p=n/2$ est une puissance de $2$. On construit un arbre de produits sur une liste de $p$ points. À chaque feuille correspond $x-\alpha_j$. À chaque nœud, le polynôme stocké est le produit des polynômes de ses fils.

```python
def arbre_produits(points):
    h = len(points)
    if h == 1:
        return ([0 - points[0], 1], None, None)
    milieu = h // 2
    gauche = arbre_produits(points[:milieu])
    droite = arbre_produits(points[milieu:])
    produit = MulPoly(completer(gauche[0], h), completer(droite[0], h))
    return (produit[:h + 1], gauche, droite)
```

Pour $b$, on lance `arbre_produits` sur les $p=n/2$ premiers points et on prend le polynôme à la racine. Au niveau $\ell$ au-dessus des feuilles, les opérandes ont degré $2^{\ell-1}$ et on emploie $M(2^\ell)$ opérations par fusion. Il y a $p/2^\ell$ fusions. Le coût du niveau est au plus $M(p)$ par l’hypothèse sur $M$. Les feuilles coûtent au plus $p$ opérations. Le coût total est donc **$O(M(n/2)\log n)$** pour $n\ge2$.

**8.2.** Posons $h=n/2$. Le diviseur $b$ est unitaire de degré $h$. Comme $\deg a<2h$, le quotient $q$ a degré strictement inférieur à $h$, ou est nul. Pour les coefficients de degré inférieur à $h$, on peut remplacer $b$ par le polynôme $b_{<h}$ obtenu en supprimant son terme en $x^h$. On a alors

$$r_j=a_j-[x^j](b_{<h}q)$$

Ce calcul vaut pour $0\le j<h$. Le produit des deux listes de longueur $h$ coûte $M(h)$ et les $h$ soustractions donnent le coût demandé.

$$\boxed{T_{\mathrm{reste}}\le M(n/2)+n/2}$$

Pour $n=4$, les deux coefficients du reste dépendent seulement des termes de degré $0$ et $1$ du produit. Si $b(x)$ vaut $x^2+b_1x+b_0$ et $q(x)$ vaut $q_1x+q_0$, le coefficient de degré $1$ du reste s’écrit

$$r_1=a_1-b_0q_1-b_1q_0$$

Le terme unitaire de degré $2$ du diviseur contribuerait seulement aux degrés $2$ et suivants. C’est ce qui autorise un seul appel à `MulPoly` avec deux entrées de longueur $h$.

**8.3.** On construit une seule fois l’arbre de produits pour les $n$ points. On descend avec le polynôme courant, initialement $a$. Pour chaque fils, on transmet le reste de la division par le produit stocké chez ce fils. Ce produit s’annule en chacun des points du sous-arbre. Le reste et le polynôme courant y ont donc les mêmes valeurs. À la feuille, le polynôme courant est constant et son coefficient est la valeur cherchée.

Dans le code, `QuotientRapide` désigne l’algorithme de quotient admis dans la question. Les listes courantes ont la longueur égale au nombre de feuilles sous leur nœud.

```python
def reste_rapide(a, b):
    h = len(b) - 1
    q = completer(QuotientRapide(a, b), h)
    produit = MulPoly(b[:h], q)
    return [a[j] - produit[j] for j in range(h)]


def descendre_restes(a, arbre):
    _, gauche, droite = arbre
    if gauche is None:
        return [a[0]]
    a_gauche = reste_rapide(a, gauche[0])
    a_droite = reste_rapide(a, droite[0])
    return descendre_restes(a_gauche, gauche) + descendre_restes(a_droite, droite)


def evaluer_multipoint(a, points):
    n = len(points)
    a = completer(a, n)
    if n == 1:
        return a
    return descendre_restes(a, arbre_produits(points))
```

L’invariant de descente comporte deux propriétés. Le degré du polynôme courant est inférieur au nombre de feuilles du sous-arbre. De plus, en chacun des points de ce sous-arbre, sa valeur coïncide avec celle du polynôme initial. La division propage la première propriété par la borne sur le reste et la seconde par annulation du diviseur. Des points égaux peuvent correspondre à plusieurs feuilles, puisque cet argument vaut pour chaque feuille prise séparément.

Pour un fils de taille $h$, le quotient coûte $O(M(h))$ et le reste coûte $M(h)+h$. Le terme $h$ est absorbé par $M(h)$. À la profondeur $j$, il y a $2^j$ fils de taille $n/2^j$. Le coût $D(n)$ de la descente vérifie, pour une constante $C$,

$$D(n)\le C\sum_{j=1}^{\log n}2^jM(n/2^j)$$

Chaque terme est au plus $M(n)$. En ajoutant la construction de l’arbre, qui coûte $O(M(n)\log n)$ pour $n>1$, le **coût total est $O(M(n)\log n)$**.

**8.4.** L’algorithme vaut pour les puissances de $2$, donc pour les tailles de l’énoncé. Pour $n=1$, on renvoie le coefficient constant directement. On conclut

$$\boxed{E(n,n)=O(M(n)\log n)}$$

C’est la borne utilisée en Q6.4.

> [!METHODE]
> Le même arbre sert dans deux sens. La remontée construit les diviseurs à partir des facteurs linéaires. La descente applique ces diviseurs aux polynômes courants jusqu’à obtenir des constantes. On comptabilise séparément les deux parcours, car les objets traités et les opérations diffèrent.

## Bilan

Le calcul de $v_n$ s’accélère en construisant une seule matrice de polynômes pour des blocs de même taille. Le décalage d’un demi-bloc fournit l’autre moitié dans la construction de $N_i$. L’arbre de produits et la descente des restes rendent ensuite l’évaluation des blocs sous-linéaire en $n$ à dimension fixée.

- **Prérequis à revoir.** La formule de Taylor polynomiale et l’extraction d’un coefficient de produit pour Q1.3, l’exponentiation par mises au carré pour Q2.3, la division euclidienne pour Q8.2 et Q8.3.
- **Méthodes transposables.** En Q4.4 et Q8.1, compter les fusions d’un arbre par niveau en suivant ensemble la taille et le nombre des produits. En Q5.2, lire dans le code le nombre d’appels récursifs avant d’écrire une récurrence de coût.
- **Vérification de la borne finale.** Pour Q6, écrire les coûts de construction, d’évaluation et d’application des blocs avant de choisir leur taille. Pour prouver le petit $o$, diviser le coût majoré par $n$ et préciser que la dimension matricielle est fixée.
