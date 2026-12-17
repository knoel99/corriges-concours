# Mines-Ponts MP-PC-PSI — Informatique commune 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 1 h 30, sans calculatrice. Ses 26 questions portent sur la production de nombres premiers, leur dénombrement exact ou approché et l'exploitation de mesures de performance. Les trois premières parties utilisent Python 3 ; la dernière utilise SQL. Les imports et les fonctions définis à une question sont disponibles aux questions suivantes.

## Partie I — Préliminaires

### Q1
#### Solution

```python
from math import log, sqrt, floor, ceil

print(log(0.5))
```

### Q2
#### Solution

```python
def sont_proches(x, y):
    atol = 1e-5
    rtol = 1e-8
    return abs(x - y) <= atol + abs(y) * rtol
```

### Q3
#### Solution

Les arguments successifs sont, aux arrondis près, $1001$, $100{,}1$, $10{,}01$ puis $1{,}001$. Seul le dernier est strictement inférieur à 10. Trois appels ajoutent donc 1 au résultat du cas de base : **`mystere(1001, 10)` renvoie `3`.**

### Q4
#### Solution

Pour $b\ge 2$ et $x\ge 1$, soit $k$ l'entier tel que $b^k\le x<b^{k+1}$. Après $k$ divisions, l'argument est dans $[1,b[$ et la récursion s'arrête. Si $0<x<1$, l'arrêt est immédiat. En arithmétique exacte, le résultat pour $b\ge 2$ est donc

$$\boxed{\max\left(0,\left\lfloor\frac{\ln x}{\ln b}\right\rfloor\right)}$$

Pour **$b=1$**, la fonction renvoie `0` si $x<1$ ; si $x\ge 1$, la division ne fait pas décroître l'argument et il n'y a pas de retour normal.

### Q5
#### Solution

Le pas $10^{-5}$ n'est pas représentable exactement en virgule flottante binaire. Pour `x1`, le dernier produit de ce pas approché par $100\,000$ est arrondi à `1.0`. Pour `x2`, chacune des additions est arrondie ; les erreurs successives conduisent ici à un déficit d'environ $1{,}92\times10^{-12}$. **Les deux calculs sont équivalents en arithmétique exacte, mais pas en arithmétique flottante.**

## Partie II — Génération de nombres premiers

### II.a — Approche systématique

### Q6
#### Solution

Dans le modèle imposé, 32 bits valent 4 octets par case. En négligeant tout autre stockage et avec le Go décimal :

$$\boxed{N_{\max}\simeq\frac{4\times10^9}{4}=10^9}$$

Si les 4 Go désignent 4 Gio, on obtient $2^{30}$ cases, soit environ $1{,}07\times10^9$.

### Q7
#### Solution

Deux états se distinguent avec **un bit**. À capacité mémoire constante, passer de 32 bits à 1 bit par case **multiplie par 32** la valeur maximale de $N$.

### Q8
#### Solution

La case d'indice `m - 1` représente le nombre `m`.

```python
def erato_iter(N):
    table = [True] * N
    table[0] = False
    p = 2
    while p * p <= N:
        if table[p - 1]:
            for m in range(2 * p, N + 1, p):
                table[m - 1] = False
        p += 1
    return table
```

Tout composé inférieur ou égal à $N$ a un facteur premier inférieur ou égal à $\sqrt N$ et sera donc marqué. Aucun premier n'est rayé.

### Q9
#### Solution

Pour chaque premier $p\le\sqrt N$, la boucle marque $\lfloor N/p\rfloor-1$ multiples. Le nombre total de marquages est donc

$$\sum_{\substack{p\le\sqrt N\\p\ \mathrm{premier}}}\left(\left\lfloor\frac{N}{p}\right\rfloor-1\right).$$

Il diffère de $N$ fois la somme des inverses de ces premiers de $O(\sqrt N)$. D'après l'estimation fournie, cette somme d'inverses est équivalente à $\ln\ln\sqrt N$, qui ne diffère de $\ln\ln N$ que d'une constante. L'initialisation coûte $\Theta(N)$ et le parcours des candidats coûte $O(\sqrt N)$ hors marquages. Le temps total est donc

$$\boxed{T(N)=\Theta(N\ln\ln N)}$$

### Q10
#### Solution

En base 2, un entier à $n$ chiffres vérifie $2^{n-1}\le N<2^n$. Ainsi $N$ est de l'ordre de $2^n$, et $\ln\ln N$ est de l'ordre de $\ln n$. Dans le même modèle de coût :

$$\boxed{T=\Theta(2^n\ln n)}$$

### II.b — Génération rapide de nombres premiers

### Q11
#### Solution

Toutes les contributions d'indices 1 à $N-1$ sont présentes :

$$\boxed{A=\sum_{i=1}^{N-1}2^i=2^N-2}$$

Cette somme ne comprend pas le bit d'indice 0. Si l'on teste aussi la graine comme dans le squelette de Q12, sa contribution est `x0 % 2` en plus.

### Q12
#### Solution

```python
from time import time

def bbs(N):
    p1 = 24375763
    p2 = 28972763
    M = p1 * p2
    t = time()
    xi = round((t - int(t)) * 10**7) % (10**7)
    A = 0
    for i in range(N):
        if xi % 2 == 1:
            A += 2**i
        xi = (xi * xi) % M
    return A
```

La graine est la fraction de seconde exprimée en unités de $10^{-7}$ s, arrondie sur sept positions décimales. Au tour `i`, on teste $x_i$ avant de calculer $x_{i+1}$.

### Q13
#### Solution

On tire un décalage sur suffisamment de bits pour couvrir les `n_max - 2` candidats de 2 à `n_max - 1`. On rejette les dépassements. Les quatre petites valeurs premières sont reconnues directement ; pour un candidat supérieur à 7, on exige les quatre congruences.

```python
def premier_rapide(n_max):
    bases = (2, 3, 5, 7)
    k, capacite = 1, 2
    while capacite < n_max - 2:
        k += 1
        capacite *= 2

    while True:
        p = 2 + bbs(k)
        if p >= n_max:
            continue
        if p in bases:
            return p
        if p > 7 and all(pow(a, p - 1, p) == 1 for a in bases):
            return p
```

`pow(a, p - 1, p)` calcule la puissance modulo `p`. Un échec prouve que le candidat est composé ; **quatre succès ne prouvent pas sa primalité**.

### Q14
#### Solution

```python
def stats_bbs_fermat(N, nb):
    if N < 2:
        raise ValueError("aucun candidat premier pour N < 2")
    table = erato_iter(N)
    borne = max(13, N + 1)
    faux = []
    for _ in range(nb):
        p = premier_rapide(borne)
        while p > N:
            p = premier_rapide(borne)
        if not table[p - 1]:
            faux.append(p)
    return len(faux) / nb, faux
```

`N + 1` convertit la borne inclusive en borne exclusive. Le maximum avec 13 respecte le contrat de Q13 même pour $2\le N<12$ ; seuls les tirages admissibles sont alors comptés. Le taux est la **fraction des `nb` résultats contrôlés qui sont composés**, répétitions comprises. Pour $N=1$, le contrôle demandé sur `nb` résultats est impossible.

## Partie III — Compter les nombres premiers

### III.a — Calcul de $\pi(n)$ via un crible

### Q15
#### Solution

```python
def Pi(N):
    table = erato_iter(N)
    resultat = []
    compte = 0
    for n in range(1, N + 1):
        if table[n - 1]:
            compte += 1
        resultat.append([n, compte])
    return resultat
```

Après le test de `table[n - 1]`, `compte` vaut $\pi(n)$. Il y a **un appel au crible**, puis un parcours de coût $\Theta(N)$.

### Q16
#### Solution

Avec la borne stricte $n>5393$ du texte fourni :

```python
def verif_Pi(N):
    for n, compte in Pi(N):
        if n > 5393 and n / (log(n) - 1) >= compte:
            return False
    return True
```

Le test inclut $N$ et s'arrête au premier contre-exemple. Si $N=5393$, il n'y a aucun entier à tester.

### III.b — Calcul d'une valeur approchée de $\pi(n)$

**Estimation de li par quadrature numérique**

### Q17
#### Solution

Pour une largeur $h=\texttt{pas}$ et $m=(b-a)/h$ rectangles, il y a une évaluation de coût constant et un nombre borné d'opérations par rectangle. **Le temps est $\Theta(m)$**, soit $\Theta(1/h)$ à intervalle fixé.

### Q18
#### Solution

Les rectangles centrés demandent une évaluation par panneau ; les trapèzes en demandent au plus deux, ou $m+1$ au total en réutilisant les valeurs aux bornes communes. **Les deux temps sont $\Theta(m)$** pour $m$ panneaux.

### Q19
#### Solution

```python
def inv_ln_rect_d(a, b, pas):
    m = round((b - a) / pas)
    s = 0.0
    for j in range(1, m + 1):
        s += 1.0 / log(a + j * pas)
    return pas * s
```

Le quotient définissant `m` est entier en arithmétique exacte. Les points évalués vont de $a+h$ à $b$ ; même pour $a=0$, on n'évalue pas `log(0)`.

### Q20
#### Solution

Pour $x>1$, on somme sur $[0,1-h]$ et $[1+h,x]$. Un intervalle de longueur nulle contribue pour zéro.

```python
def li_d(x, pas):
    if x < 0 or pas <= 0:
        raise ValueError("domaine ou pas incorrect")
    if x == 0:
        return 0.0
    if x == 1:
        return -float("inf")
    if x < 1:
        return inv_ln_rect_d(0.0, x, pas)

    s = 0.0
    if 1 - pas > 0:
        s += inv_ln_rect_d(0.0, 1 - pas, pas)
    if x > 1 + pas:
        s += inv_ln_rect_d(1 + pas, x, pas)
    return s
```

**Convention en 1 :** l'extraction rend aussi des symboles d'infini par `1`. Le code retient $-\infty$, limite de li au point singulier. Pour appliquer littéralement la consigne extraite « renvoie 1 », la seule modification est `return 1` dans la branche `x == 1`.

**Analyse des résultats de `li_d`**

### Q21
#### Solution

La fonction de référence s'annule dans la région indiquée, vers $x=1{,}45$. Dans l'écart relatif, l'écart absolu est divisé par $|\mathrm{ref\_li}(x)|$. **Le pic provient du dénominateur proche de zéro** ; au zéro même, l'écart relatif n'est pas défini.

### Q22
#### Solution

Au voisinage du pôle, $1/\ln(1+u)$ a pour terme principal $1/u$. Les contributions singulières aux abscisses $1-u$ et $1+u$ sont opposées et se compensent en valeur principale. Or le dernier rectangle à gauche a pour hauteur $1/\ln(1-h)$, tandis que le premier à droite a pour hauteur $1/\ln(1+2h)$, et non $1/\ln(1+h)$.

Le terme d'aire $h/\ln(1-h)$, proche de $-1$, se retrouve sans son symétrique. **La quadrature à droite introduit ainsi un biais d'ordre un pour $x>1$ fixé**, même lorsque $h=\varepsilon$ devient petit.

### Q23
#### Solution

On peut utiliser les **rectangles centrés sur les deux intervalles tronqués**. Près du pôle, les points d'évaluation sont alors appariés : $1-3h/2$ avec $1+3h/2$, puis $1-5h/2$ avec $1+5h/2$, etc. Les termes singuliers opposés reçoivent le même poids. On élimine ainsi le biais d'ordre un, sans prétendre supprimer toute erreur de quadrature.

**Estimation de li via Ei**

### Q24
#### Solution

On pose $u=\ln x$. La série fournie s'applique pour $u>0$ et le domaine de stabilité annoncé impose $u\le 40$. Pour éviter de recalculer les factorielles, on maintient $w_k=u^k/k!$ en multipliant $w_{k-1}$ par $u/k$.

```python
def li_dev(x):
    MAXIT = 100
    if not (x > 1.0):
        return False
    u = log(x)
    if u > 40.0:
        return False

    s = 0.577215664901 + log(u)
    w = 1.0
    for k in range(1, MAXIT + 1):
        w = w * u / k
        suivant = s + w / k
        if sont_proches(s, suivant):
            return suivant
        s = suivant
    return False
```

Chaque terme demande un nombre constant d'opérations. **Le temps dans le pire cas est $O(\texttt{MAXIT})$ et l'espace auxiliaire est constant.**

## Partie IV — Analyse de performance de code

### Q25
#### Solution

Une ligne de `fonctions` représente un **test**, et plusieurs tests portent sur une même fonction. Par exemple, le nom `li` apparaît plusieurs fois. L'attribut `nom` n'est donc pas unique et ne peut pas être clé primaire.

### Q26
#### Solution

**1. Nombre d'ordinateurs et RAM moyenne en Go :**

```sql
SELECT COUNT(*) AS nb_ordinateurs, AVG(ram) AS ram_moyenne
FROM ordinateurs;
```

**2. Ordinateurs sans test de `li` par `rectangles` :**

```sql
SELECT o.nom
FROM ordinateurs AS o
WHERE NOT EXISTS (
    SELECT 1
    FROM fonctions AS f
    WHERE f.teste_sur = o.nom
      AND f.nom = 'li'
      AND f.algorithme = 'rectangles'
);
```

**3. Tests de `Ei`, par durée décroissante :**

```sql
SELECT f.algorithme, o.nom AS pc, o.gflops
FROM fonctions AS f
JOIN ordinateurs AS o ON o.nom = f.teste_sur
WHERE f.nom = 'Ei'
ORDER BY f.temps_exec DESC;
```

## Bilan

Le crible fournit une référence exacte en $\Theta(N\ln\ln N)$, à partir de laquelle un seul parcours donne tous les $\pi(n)$. Le test de Fermat fournit des candidats, non des certificats. Pour approcher li, le choix des points de quadrature est décisif au voisinage du pôle ; la série d'Ei évite cette quadrature sur son domaine d'utilisation.
