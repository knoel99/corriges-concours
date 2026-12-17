# Centrale-Supélec MP-PC-PSI-TSI — Informatique commune 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve dure 3 heures, calculatrice autorisée. Ses 24 questions portent sur la relation entre force de traction et allongement d'un brin d'ADN : fonctions statistiques, traitement d'images, ajustement du modèle du ver et simulation d'une chaine librement jointe. On utilise Python avec les importations du sujet :

```python
import math
import numpy as np
import random
```

La fonction `prendre_photo` et la constante `K_B` sont fournies.

## Partie I — Fonctions utilitaires

### Q1
#### Solution

La moyenne est la somme des valeurs divisée par leur nombre. `math.fsum` effectue une sommation en virgule flottante sans modifier la séquence.

```python
def moyenne(X):
    if len(X) == 0:
        raise ValueError("moyenne non définie pour une séquence vide")
    return math.fsum(X) / len(X)
```

### Q2
#### Solution

On calcule la moyenne une seule fois. Le diviseur est l'effectif entier, et non l'effectif diminué de un.

```python
def variance(X):
    m = moyenne(X)
    return math.fsum((float(x) - m)**2 for x in X) / len(X)
```

L'entrée est inchangée. Sur l'exemple de l'énoncé, la somme des carrés des écarts vaut 5, donc la variance vaut **1,25**.

### Q3
#### Solution

Une feuille numérique contribue pour sa valeur ; une séquence contribue pour la somme des contributions de ses enfants. Le test `numbers.Number` inclut notamment les scalaires réels de l'énoncé.

```python
import numbers

def somme(M):
    if isinstance(M, numbers.Number):
        return M
    return sum(somme(element) for element in M)
```

La récurrence sur la structure donne la somme de toutes les feuilles, chacune étant comptée une fois. Une séquence vide contribue pour zéro.

## Partie II — Mesures expérimentales

### II.A — Position de la bille

### Q4
#### Solution

```python
def seuillage(A, seuil):
    return (A < seuil).astype(int)
```

La comparaison s'effectue pixel par pixel. Le résultat est un nouveau tableau d'entiers de même forme que `A` ; un pixel égal au seuil reçoit **0**.

### Q5
#### Solution

On additionne séparément les deux indices des pixels blancs. Le carré de la distance au barycentre étant une somme de deux carrés, un pixel le plus proche s'obtient en arrondissant chaque coordonnée indépendamment.

```python
def pixel_centre_bille(A):
    nombre = somme_i = somme_j = 0
    for (i, j), valeur in np.ndenumerate(A):
        if valeur == 1:
            nombre += 1
            somme_i += i
            somme_j += j
    if nombre == 0:
        raise ValueError("aucun pixel blanc")
    return round(somme_i / nombre), round(somme_j / nombre)
```

En cas d'ex æquo, `round` sélectionne l'un des indices les plus proches. L'ordre du résultat est **ligne, colonne**.

### Q6
#### Solution

```python
def positions(n, seuil):
    return [pixel_centre_bille(seuillage(prendre_photo(), seuil))
            for _ in range(n)]
```

Il y a un appel à `prendre_photo` par élément de la liste, soit **$n$ clichés distinctement acquis**.

### Q7
#### Solution

Pour les positions $(i_s,j_s)$, le carré de la distance à la position moyenne est $t^2((i_s-\bar i)^2+(j_s-\bar j)^2)$. Par linéarité de la moyenne :

$$\boxed{\text{fluctuations}=t^2\big(\operatorname{Var}(i)+\operatorname{Var}(j)\big)}$$

```python
def fluctuations(P, t):
    lignes = [i for i, j in P]
    colonnes = [j for i, j in P]
    return t**2 * (variance(lignes) + variance(colonnes))
```

Il faut au moins une position. Le résultat s'exprime dans l'unité de longueur de $t$ au carré.

### II.B — Allongement du brin d'ADN

### Q8
#### Solution

On prend pour centre le pixel de Q5. Pour répartir **toute l'image**, on choisit des bandes de même largeur radiale jusqu'à la distance $R$ du centre au centre de pixel le plus éloigné, situé à un coin. Les anneaux sont intersectés avec l'image. Pour une distance $d$ et $R>0$, l'indice est :

$$\boxed{a=\min\left(n-1,\left\lfloor\frac{nd}{R}\right\rfloor\right)}$$

La borne extérieure est ainsi incluse dans la dernière bande. On divise le nombre de pixels blancs de chaque bande par le nombre de pixels qu'elle contient.

```python
def profil(A, n):
    if n < 1:
        raise ValueError("il faut au moins un anneau")
    hauteur, largeur = A.shape
    ic, jc = pixel_centre_bille(A)
    R = math.hypot(max(ic, hauteur - 1 - ic),
                   max(jc, largeur - 1 - jc))
    total = [0] * n
    blancs = [0] * n
    for (i, j), valeur in np.ndenumerate(A):
        d = math.hypot(i - ic, j - jc)
        a = min(n - 1, int(n * d / R)) if R > 0 else 0
        total[a] += 1
        blancs[a] += int(valeur)
    return [blancs[a] / total[a] if total[a] else 0.0
            for a in range(n)]
```

Pour un seul pixel, la distance est nulle et il est classé dans la bande 0. Un anneau sans centre de pixel n'a pas de proportion mesurable : **on code ici un anneau vide par `0.0` par convention**. Pour un profil entièrement mesuré, on choisit $n$ de sorte que chaque anneau soit peuplé.

### Q9
#### Solution

Q5 visite les $p^2$ pixels. Le classement les visite une deuxième fois et prend un temps constant par pixel. L'initialisation des compteurs et la normalisation prennent un temps proportionnel à $n$.

$$\boxed{T(p,n)=\Theta(p^2+n)}$$

La mémoire utilisée en plus de l'image est en $\Theta(n)$.

### II.C — Synthèse

Pour une configuration des aimants, les fluctuations renseignent sur la force et le profil radial, avec la calibration, sur la cote de la bille. Répéter l'expérience pour plusieurs tractions fournit les couples $(F,z)$ de la partie III.

## Partie III — Modèle du ver

### III.A — Calcul des paramètres

### Q10
#### Solution

```python
def force(z, Lp, L0, T):
    u = z / L0
    return (K_B * T / Lp) * (1 / (4 * (1 - u)**2) - 0.25 + u)
```

Les opérations sont composante par composante. Dans le domaine physique, $L_p>0$ et les allongements sont inférieurs à $L_0$.

### Q11
#### Solution

`curve_fit` doit faire varier $L_p$ et $L_0$, mais pas $T$. On fixe donc `T` dans une fonction locale. L'abscisse est la **deuxième** colonne, la force mesurée la **première**.

```python
from scipy.optimize import curve_fit

def ajusteWLC(Fz, T):
    def modele(z, Lp, L0):
        return force(z, Lp, L0, T)

    popt, _ = curve_fit(modele, Fz[:, 1], Fz[:, 0])
    return float(popt[0]), float(popt[1])
```

Le couple renvoyé est dans l'ordre **$(L_p,L_0)$**. L'appel utilise l'interface d'ajustement de l'énoncé et suppose l'ajustement convergent sur la branche physique.

### III.B — Algorithme de minimum local

### III.B.1) Implantation d'un algorithme de minimisation 1D

### Q12
#### Solution

Un flottant normalisé comporte 52 bits de fraction et un bit de tête implicite, soit **53 bits de précision**. Comme $53\log_{10}2\simeq15{,}95$, on dispose **d'environ 16 chiffres significatifs décimaux**, dont 15 garantis pour la précision décimale usuelle dans la plage normalisée. Le signe et l'exposant n'ajoutent pas de chiffres significatifs.

### Q13
#### Solution

Pour $x\ne0$, avec $h=1$, la sécante utilise les abscisses $0$ et $2x$ : elle n'est pas en général une approximation locale de la tangente. Avec $h=10^{-16}$, `1.0 + h` s'arrondit à `1.0` en double précision ; de plus, la soustraction de valeurs de $\phi$ presque égales amplifie l'effet des arrondis.

À échelles fixées, pour une fonction suffisamment régulière, l'erreur de troncature est en $O(h^2)$ et la contribution usuelle des arrondis en $O(\varepsilon_{\rm mach}/h)$, avec $\varepsilon_{\rm mach}=2^{-52}$. L'équilibre suggère $h$ de l'ordre de $\varepsilon_{\rm mach}^{1/3}$. **On peut prendre $h=10^{-5}$** pour une première dérivée de grandeurs bien mises à l'échelle.

### Q14
#### Solution

`demi_pas` fournit la distance positive de chaque abscisse d'évaluation au point central. Pour $x\ne0$, prendre $|x|h$ au lieu de $xh$ laisse le quotient centré inchangé. À $x=0$, (III.2) est indéfinie : on prolonge la méthode par un pas absolu $h$ dans l'unité choisie pour $x$.

```python
def demi_pas(x, h):
    if h <= 0:
        raise ValueError("h doit être strictement positif")
    return abs(x) * h if x != 0 else h

def derive(phi, x, h):
    d = demi_pas(x, h)
    return (phi(x + d) - phi(x - d)) / (2 * d)
```

### Q15
#### Solution

L'addition des développements de Taylor en $x+d$ et $x-d$ élimine le terme en dérivée première :

$$\phi(x+d)-2\phi(x)+\phi(x-d)=d^2\phi''(x)+o(d^2).$$

```python
def derive_seconde(phi, x, h):
    d = demi_pas(x, h)
    centre = phi(x)
    return ((phi(x + d) - centre) + (phi(x - d) - centre)) / d**2
```

### Q16
#### Solution

On applique Newton à **$\phi'$**, dont la dérivée est $\phi''$ :

$$\boxed{x_{\rm suivant}=x-\frac{\phi'(x)}{\phi''(x)}}$$

```python
def min_local(phi, x0, h):
    x = float(x0)
    for _ in range(100):
        g = derive(phi, x, h)
        a = derive_seconde(phi, x, h)
        if abs(g) < 1e-7:
            if a > 0:
                return x
            raise ValueError("minimum non dégénéré non confirmé")
        if a == 0:
            raise ArithmeticError("courbure nulle pour le pas de Newton")
        x -= g / a
    raise RuntimeError("Newton n'a pas convergé dans la limite fixée")
```

Le test de seuil porte sur la dérivée **approchée**. On vise un minimum non dégénéré, avec un départ dans son voisinage de convergence ; un zéro de $\phi'$ peut aussi être un maximum. La limite de 100 tours est une sécurité de calcul, non un critère d'acceptation.

### III.B.2) Implantation d'un algorithme de minimisation 2D

### Q17
#### Solution

Notons $a=(x_0,y_0)^{\mathsf T}$ et $X_1=(x_1,y_1)^{\mathsf T}$. Pour $g$ égale à $g_x$ puis à $g_y$, l'équation du plan tangent, évaluée à l'intersection avec $z=0$, donne

$$0=g(a)+\partial_x g(a)(x_1-x_0)+\partial_y g(a)(y_1-y_0).$$

En superposant ces deux équations, on obtient

$$J(a)=\begin{pmatrix}\partial_x g_x(a)&\partial_y g_x(a)\\\partial_x g_y(a)&\partial_y g_y(a)\end{pmatrix},$$

$$\boxed{J(a)(X_1-a)=-\nabla G(a)}$$

$J$ est la jacobienne du gradient, donc la hessienne de $G$. Si $J(a)$ est inversible, le système détermine un unique $X_1$.

### Q18
#### Solution

On applique Q14 à chaque fonction d'une seule coordonnée, l'autre restant fixe.

```python
def grad(G, X, h):
    x, y = X
    gx = derive(lambda u: G(np.array([u, y])), x, h)
    gy = derive(lambda v: G(np.array([x, v])), y, h)
    return np.array([gx, gy])
```

### Q19
#### Solution

La fonction `hessienne` construit les deux dérivées secondes pures par Q15 et la dérivée mixte par différences centrées successives suivant les deux axes. Les deux éléments hors diagonale sont égaux car $G$ est de classe $C^2$.

```python
def hessienne(G, X, h):
    x, y = X
    dx, dy = demi_pas(x, h), demi_pas(y, h)

    def f(u, v):
        return G(np.array([u, v]))

    xx = derive_seconde(lambda u: f(u, y), x, h)
    yy = derive_seconde(lambda v: f(x, v), y, h)
    xy = ((f(x + dx, y + dy) - f(x + dx, y - dy))
          - (f(x - dx, y + dy) - f(x - dx, y - dy))) / (4 * dx * dy)
    return np.array([[xx, xy], [xy, yy]])

def min_local_2D(G, X0, h):
    X = np.array(X0, dtype=float)
    for _ in range(100):
        g = grad(G, X, h)
        H = hessienne(G, X, h)
        if max(abs(g[0]), abs(g[1])) < 1e-7:
            if H[0, 0] > 0 and np.linalg.det(H) > 0:
                return X
            raise ValueError("minimum non dégénéré non confirmé")
        X = X - np.linalg.solve(H, g)
    raise RuntimeError("Newton n'a pas convergé dans la limite fixée")
```

Résoudre $Hs=g$ et soustraire $s$ applique la relation de Q17 sans former l'inverse. Le test d'arrêt impose le seuil aux **deux** composantes du gradient estimé. À l'arrêt, on contrôle que la hessienne estimée est définie positive. Comme en Q16, Newton est local ; une hessienne singulière peut empêcher le calcul du pas.

## Partie IV — Modèle de la chaine librement jointe

### IV.A — Modélisation plane

### Q20
#### Solution

L'orientation initiale de chaque segment est tirée indépendamment et uniformément dans $[-\pi,\pi[$.

```python
def conformation(n):
    return [math.pi * (2 * random.random() - 1) for _ in range(n)]
```

### Q21
#### Solution

L'allongement est la somme des projections **signées** sur la direction de traction :

$$\boxed{z=l\sum_{i=0}^{n-1}\cos\theta_i}$$

```python
def allongement(theta, l):
    return l * math.fsum(math.cos(angle) for angle in theta)
```

### Q22
#### Solution

Pour une chaine linéaire de $n$ segments, le premier indice du bloc peut aller de 0 à $n-k$ inclus. On travaille sur une copie pour conserver le précurseur en cas de rejet.

```python
def nouvelle_conformation(theta, k):
    n = len(theta)
    if not 0 <= k <= n:
        raise ValueError("longueur de bloc invalide")
    debut = random.randrange(0, n - k + 1)
    proposition = list(theta)
    proposition[debut:debut + k] = conformation(k)
    return proposition
```

### IV.B — Critère de Metropolis Monte Carlo (MMC)

### Q23
#### Solution

Notons $\Delta E=E_B-E_A$. La relation $E=-Fz$ donne **$\Delta E=F(z_A-z_B)$**. `accepte` décide le passage à l'état proposé à partir de cette différence d'énergie et de la température absolue $T>0$.

```python
def accepte(delta_E, T):
    if delta_E <= 0:
        return True
    return random.random() < math.exp(-delta_E / (K_B * T))

def selection_conformation(thetaA, thetaB, F, l, T):
    zA = allongement(thetaA, l)
    zB = allongement(thetaB, l)
    return thetaB if accepte(F * (zA - zB), T) else thetaA
```

À égalité d'énergie, la probabilité d'acceptation vaut 1.

### IV.C — Implantation de la simulation

### Q24
#### Solution

On conserve le couple formé de la conformation courante et de son allongement. On réutilise la décision de Q23 sans recalculer l'allongement courant. Une file de capacité 500 contient les allongements **après sélection**, un par itération, rejets compris.

```python
from collections import deque

def monte_carlo(F, n, l, T, k, epsilon):
    if epsilon <= 0:
        raise ValueError("epsilon doit être strictement positif")
    theta = conformation(n)
    z = allongement(theta, l)
    derniers = deque(maxlen=500)
    while True:
        proposition = nouvelle_conformation(theta, k)
        zp = allongement(proposition, l)
        if accepte(F * (z - zp), T):
            theta, z = proposition, zp
        derniers.append(z)
        if len(derniers) == 500 and variance(derniers) < epsilon:
            return moyenne(derniers)
```

Une fois la file pleine, chaque ajout évince la valeur la plus ancienne. **Le résultat est la moyenne de la fenêtre de 500 valeurs qui satisfait le critère strict de variance.** La mémoire est en $O(n+500)$, indépendamment de la durée de la simulation. L'arrêt dépend de la réalisation aléatoire et du seuil choisi.

## Bilan

L'analyse des images produit deux observables distinctes : une fluctuation de position dans le plan et un profil radial pour l'estimation de la cote. Le modèle du ver exploite les couples force-allongement par moindres carrés ; Newton en recherche un minimum local en annulant le gradient de l'écart quadratique. La chaine librement jointe fournit, dans l'autre sens, un allongement moyen à force fixée par échantillonnage de conformations.
