# CCINP MP — Maths 2 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Mathématiques 2 du concours CCINP, filière MP, session 2016 (jeudi 5 mai 2016, 8 h – 12 h, calculatrices autorisées). Le sujet comporte deux exercices et un problème, tous indépendants, soit 31 questions :

- **Exercice I — Informatique (Q I.1 à Q I.5)** : deux algorithmes Python de calcul du pgcd (balayage des diviseurs, algorithme d'Euclide impératif puis récursif), comparaison de leurs coûts sur les nombres de Fibonacci consécutifs, pgcd de trois entiers ;
- **Exercice II (Q II.1 à Q II.3)** : spectre, diagonalisabilité et déterminant d'une matrice réelle $A$ vérifiant $A^3 + A^2 + A = 0$ ;
- **Problème III (Q III.1 à Q III.10)** : questions préliminaires sur les polynômes (théorème de Gauss, dérivée logarithmique), interpolation de Hermite (existence, unicité, exemple, formule explicite), puis polynômes de Hermite définis par $H_{n+1} = XH_n - H_n'$ : produit scalaire gaussien, base orthogonale, racines réelles distinctes.

Notions mobilisées : algorithmique Python (boucle, récursivité, division euclidienne) ; polynômes à coefficients complexes (d'Alembert-Gauss, théorème de Gauss, formule de Taylor) ; réduction en dimension finie (polynôme annulateur scindé à racines simples) ; produits scalaires sur $\mathbb{R}[X]$, intégration par parties, familles orthogonales, distance à un sous-espace.

**Limite de la source** : l'extraction texte de l'énoncé laisse quelques caractères de contrôle à la place d'exposants (notamment dans la définition de $Q_i$ en III.5) ; la lecture retenue ($Q_i$ carré du polynôme de Lagrange) est imposée par les questions III.5.a à III.5.c et signalée dans la revue.

## Exercice I — Informatique : deux algorithmes de pgcd

### Q I.1
#### Solution
```python
def gcd(a, b):
    """Données : a et b deux entiers naturels non nuls.
    Résultat : le pgcd de a et b, en parcourant les entiers de 1 à min(a, b)
    et en retenant le dernier qui divise à la fois a et b."""
    pgcd = 1
    for k in range(1, min(a, b) + 1):
        if a % k == 0 and b % k == 0:
            pgcd = k
    return pgcd
```
Tout diviseur commun de $a$ et $b$ est inférieur ou égal à $\min(a,b)$, donc a été examiné : le dernier entier retenu est bien le plus grand diviseur commun. `gcd(3705, 513)` renvoie $57$ (car $3705 = 57 \times 65$ et $513 = 57 \times 9$).

### Q I.2
#### Solution
```python
def euclide_rec(a, b):
    """Données : a et b deux entiers naturels.
    Résultat : le pgcd de a et b, par l'algorithme d'Euclide récursif."""
    if b == 0:
        return a
    return euclide_rec(b, a % b)
```
L'invariant est $\operatorname{pgcd}(a,b) = \operatorname{pgcd}(b, a \bmod b)$ (les diviseurs communs de $a$ et $b$ sont exactement ceux de $b$ et de $a \bmod b$) ; la suite des restes est strictement décroissante, donc les appels récursifs terminent.

### Q I.3.a
#### Solution
`euclide(8, 5)` déroule les couples $(u,v) = (8,5)$, puis $(5,3)$, $(3,2)$, $(2,1)$, $(1,0)$. Les divisions euclidiennes successives sont :

$$8 = 1 \times 5 + 3$$
$$5 = 1 \times 3 + 2$$
$$3 = 1 \times 2 + 1$$
$$2 = 2 \times 1 + 0$$

La fonction renvoie alors $u = 1$ :

$$\boxed{\operatorname{pgcd}(F_6, F_5) = \operatorname{pgcd}(8, 5) = 1 \text{, en 4 divisions}}$$

### Q I.3.b
#### Solution
Pour $n \geq 2$ : $F_{n+2} = F_{n+1} + F_n$ avec $0 < F_n < F_{n+1}$ (la suite est strictement croissante à partir du rang 2), donc la division euclidienne de $F_{n+2}$ par $F_{n+1}$ a pour quotient $1$ et pour reste $F_n$ :

$$F_{n+2} = 1 \times F_{n+1} + F_n$$

Chaque tour de boucle de `euclide` remplace $(F_{k+2}, F_{k+1})$ par $(F_{k+1}, F_k)$ au prix d'une division ; on descend ainsi de $(F_{n+2}, F_{n+1})$ jusqu'à $(F_3, F_2) = (2, 1)$, qui exige encore une division ($2 = 2 \times 1 + 0$). Au total :

$$\boxed{u_n = n}$$

### Q I.3.c
#### Solution
La fonction `gcd` examine tous les entiers $k$ de $1$ à $\min(F_{n+2}, F_{n+1}) = F_{n+1}$ (un test de divisibilité par entier ; si l'on compte séparément les deux restes $a \bmod k$ et $b \bmod k$, on obtient $2F_{n+1}$, et la conclusion est inchangée) :

$$v_n = F_{n+1} \underset{+\infty}{\sim} \frac{\varphi^{n+1}}{\sqrt{5}}$$

où $\varphi = \frac{1+\sqrt5}{2}$. Par conséquent :

$$\frac{u_n}{v_n} = \frac{n}{F_{n+1}} \underset{+\infty}{\sim} \frac{n\sqrt5}{\varphi^{n+1}} \xrightarrow[n \to +\infty]{} 0$$

$$\boxed{u_n = o(v_n)}$$

L'algorithme d'Euclide demande $n$ divisions là où le balayage naïf en demande environ $\varphi^{n+1}/\sqrt5$ : son avantage est exponentiel.

### Q I.4
#### Solution
```python
def fibo(n):
    """Donnée : n un entier naturel.
    Résultat : le nombre de Fibonacci F_n."""
    if n == 0:
        return 0
    a, b = 0, 1
    for k in range(2, n + 1):
        a, b = b, a + b
    return b
```
`fibo(6)` renvoie $8$. (La version récursive naïve, avec les cas $n=0$ et $n=1$ puis `fibo(n-1) + fibo(n-2)`, convient aussi mais a un coût exponentiel.)

### Q I.5
#### Solution
```python
def gcd_trois(a, b, c):
    """Résultat : le pgcd de trois entiers naturels non nuls."""
    return euclide(euclide(a, b), c)
```
Les diviseurs communs à $a$, $b$ et $c$ sont exactement les diviseurs communs à $\operatorname{pgcd}(a,b)$ et à $c$, donc $\operatorname{pgcd}(a,b,c) = \operatorname{pgcd}(\operatorname{pgcd}(a,b), c)$. Ainsi `gcd_trois(18, 30, 12)` renvoie `euclide(euclide(18, 30), 12) = euclide(6, 12) = 6`.

## Exercice II — Une matrice annulée par $X^3 + X^2 + X$

### Q II.1
#### Solution
Soit $\lambda \in \mathbb{C}$ une valeur propre de $A$ et $v \neq 0$ un vecteur propre associé. En appliquant $A^3 + A^2 + A = 0$ à $v$ :

$$(\lambda^3 + \lambda^2 + \lambda)\, v = 0$$

Comme $v \neq 0$, on a $\lambda^3 + \lambda^2 + \lambda = 0$, soit $\lambda(\lambda^2 + \lambda + 1) = 0$. Les racines sont $0$ et les deux racines de $X^2 + X + 1$ :

$$j = -\frac{1}{2} + i\frac{\sqrt3}{2}$$
$$\boxed{\operatorname{Sp}(A) \subset \left\{0,\ j,\ \bar j\right\}}$$

### Q II.2
#### Solution
Le polynôme $P(X) = X^3 + X^2 + X = X(X - j)(X - \bar j)$ est scindé à racines simples et annule $A$. Un endomorphisme qui admet un polynôme annulateur scindé à racines simples est diagonalisable, donc :

$$\boxed{A \text{ est diagonalisable dans } M_n(\mathbb{C})}$$

### Q II.3
#### Solution
$A$ étant inversible, on factorise $A(A^2 + A + I_n) = 0$ et on multiplie par $A^{-1}$ :

$$A^2 + A + I_n = 0$$

Alors $(A - I_n)(A^2 + A + I_n) = 0$, c'est-à-dire :

$$A^3 - I_n = 0$$

Donc $A^3 = I_n$, d'où $(\det A)^3 = \det(A^3) = 1$. Comme $A$ est réelle, $\det A \in \mathbb{R}$, et la seule racine réelle de $X^3 = 1$ est $1$ :

$$\boxed{\det A = 1}$$

## Problème III — Interpolation de Hermite et polynômes de Hermite

**Première partie — questions préliminaires.**

### Q III.1.a
#### Solution
Raisonnons par l'absurde : si $P$ et $Q$ ne sont pas premiers entre eux, il existe $D \in \mathbb{C}[X]$ de degré $\geq 1$ divisant à la fois $P$ et $Q$. Par le théorème de d'Alembert-Gauss, $D$ admet une racine $\alpha \in \mathbb{C}$, et $\alpha$ est racine commune de $P$ et $Q$ — contradiction. Donc $P \wedge Q = 1$.

### Q III.1.b
#### Solution
$P \mid R$ s'écrit $R = P S$. Alors $Q \mid PS$ avec $P \wedge Q = 1$ : par le théorème de Gauss, $Q \mid S$, soit $S = Q T$ et $R = P Q T$. Donc :

$$\boxed{PQ \mid R}$$

### Q III.2
#### Solution
Récurrence sur $n$. Pour $n = 1$ : $P = P_1$ et $Q = P'/P = P_1'/P_1$. Hérédité : si la formule est vraie au rang $n - 1$, écrivons $P = P_n R$ avec $R = \prod_{i=1}^{n-1} P_i$. En dérivant le produit :

$$P' = P_n' R + P_n R'$$

$$Q = \frac{P'}{P} = \frac{P_n'}{P_n} + \frac{R'}{R}$$

Par hypothèse de récurrence appliquée à $R$ (dont les facteurs sont non nuls), $\frac{R'}{R} = \sum_{i=1}^{n-1} \frac{P_i'}{P_i}$, d'où :

$$\boxed{Q = \frac{P'}{P} = \sum_{i=1}^{n} \frac{P_i'}{P_i}}$$

**Deuxième partie — interpolation de Hermite.**

### Q III.3.a
#### Solution
La formule de Taylor en $a$ s'écrit $P(X) = \sum_{k \geq 0} \frac{P^{(k)}(a)}{k!}(X - a)^k$. Si $P(a) = P'(a) = 0$, il existe $S \in \mathbb{R}[X]$ tel que :

$$P(X) = (X - a)^2 S(X)$$

c'est-à-dire $(X - a)^2 \mid P$.

### Q III.3.b
#### Solution
$\phi$ est linéaire car l'évaluation en un point et la dérivation sont des applications linéaires. De plus $\dim \mathbb{R}_{2p-1}[X] = 2p = \dim \mathbb{R}^{2p}$. Soit $P \in \ker \phi$ : pour tout $i$, $P(x_i) = P'(x_i) = 0$, donc $(X - x_i)^2 \mid P$ d'après III.3.a. Les $x_i$ étant distincts deux à deux, les polynômes $(X - x_i)^2$ sont deux à deux premiers entre eux (III.1.a : ils n'ont aucune racine commune), donc par III.1.b itéré, leur produit divise $P$ :

$$\prod_{i=1}^{p} (X - x_i)^2 \ \Big|\ P$$

Ce produit est de degré $2p$ et $\deg P \leq 2p - 1$, donc $P = 0$ : $\phi$ est injective, et entre deux espaces de même dimension finie, elle est bijective.

### Q III.3.c
#### Solution
Le vecteur $(a_1, \dots, a_p, b_1, \dots, b_p) \in \mathbb{R}^{2p}$ admet un unique antécédent par $\phi$, qui est bijective (III.3.b) : il existe un unique polynôme $H \in \mathbb{R}_{2p-1}[X]$ tel que $H(x_i) = a_i$ et $H'(x_i) = b_i$ pour tout $i \in \{1, \dots, p\}$.

### Q III.4
#### Solution
Cherchons $H = aX^3 + bX^2 + cX + d \in \mathbb{R}_3[X]$. Les quatre conditions $H(-1) = 1$, $H(1) = 0$, $H'(-1) = -1$, $H'(1) = 2$ donnent le système (inversion de la matrice à la calculatrice, autorisée par l'énoncé) :

$$
\begin{pmatrix}
-1 & 1 & -1 & 1 \\
1 & 1 & 1 & 1 \\
3 & -2 & 1 & 0 \\
3 & 2 & 1 & 0
\end{pmatrix}
\begin{pmatrix} a \\ b \\ c \\ d \end{pmatrix}
=
\begin{pmatrix} 1 \\ 0 \\ -1 \\ 2 \end{pmatrix}
$$

La résolution donne $b = \frac34$ (différence des deux dernières équations), puis $a = \frac12$ et $c = -1$ (combinaisons des équations 1, 2 et 3), enfin $d = -\frac14$ (équation 2) :

$$\boxed{H(X) = \frac{1}{2}X^3 + \frac{3}{4}X^2 - X - \frac{1}{4}}$$

### Q III.5.a
#### Solution
Posons $L_i(X) = \prod_{\substack{j=1\\ j\neq i}}^{p} \frac{X - x_j}{x_i - x_j}$, de sorte que $Q_i = L_i^{\,2}$. Alors $L_i(x_k) = \delta_{ik}$, donc :

$$Q_i(x_k) = \delta_{ik}$$

Pour la dérivée, appliquons III.2 à $L_i = \prod_{j \neq i} P_j$ avec $P_j = \frac{X - x_j}{x_i - x_j}$, qui vérifie $\frac{P_j'}{P_j} = \frac{1}{X - x_j}$ :

$$\frac{L_i'}{L_i} = \sum_{\substack{j=1\\ j\neq i}}^{p} \frac{1}{X - x_j}$$

Comme $Q_i' = 2 L_i L_i'$, pour $k \neq i$ on a $L_i(x_k) = 0$, donc :

$$Q_i'(x_k) = 0 \qquad (k \neq i)$$

et en $x_i$, où $L_i(x_i) = 1$ :

$$\boxed{Q_i'(x_i) = 2 \sum_{\substack{j=1\\ j\neq i}}^{p} \frac{1}{x_i - x_j}}$$

### Q III.5.b
#### Solution
Posons $A_i(X) = \bigl(1 - Q_i'(x_i)(X - x_i)\bigr) a_i + (X - x_i) b_i$, de sorte que $P = \sum_{i=1}^{p} A_i Q_i$. On a $\deg P \leq 2p - 1$, $A_i(x_i) = a_i$ et $A_i'(X) = b_i - a_i Q_i'(x_i)$. En évaluant en $x_k$, seul le terme $i = k$ contribue puisque $Q_i(x_k) = \delta_{ik}$ :

$$P(x_k) = A_k(x_k)$$
$$P(x_k) = a_k$$

Pour la dérivée, $P' = \sum_{i} (A_i' Q_i + A_i Q_i')$ ; en $x_k$, les termes $i \neq k$ s'annulent car $Q_i(x_k) = Q_i'(x_k) = 0$ (III.5.a), et il reste :

$$P'(x_k) = A_k'(x_k) Q_k(x_k) + A_k(x_k) Q_k'(x_k)$$
$$P'(x_k) = b_k - a_k Q_k'(x_k) + a_k Q_k'(x_k)$$
$$P'(x_k) = b_k$$

$P$ satisfait donc les $2p$ conditions d'interpolation ; par unicité (III.3.c), $P$ est le polynôme d'interpolation de Hermite.

### Q III.5.c
#### Solution
Ici $p = 2$, $x_1 = -1$, $x_2 = 1$ : $L_1 = \frac{1-X}{2}$, $L_2 = \frac{X+1}{2}$, donc $Q_1 = \frac{(1-X)^2}{4}$, $Q_2 = \frac{(X+1)^2}{4}$, et d'après III.5.a, $Q_1'(x_1) = \frac{2}{x_1 - x_2} = -1$ et $Q_2'(x_2) = \frac{2}{x_2 - x_1} = 1$. La formule de III.5.b donne :

$$P = \bigl[(1 + (X+1)) \times 1 - (X+1)\bigr] Q_1 + 2(X-1) Q_2$$
$$P = Q_1 + 2(X-1) Q_2$$
$$P = \frac{(1-X)^2}{4} + \frac{(X-1)(X+1)^2}{2}$$
$$P = \frac{2X^3 + 3X^2 - 4X - 1}{4}$$

$$\boxed{P(X) = \frac{1}{2}X^3 + \frac{3}{4}X^2 - X - \frac{1}{4}}$$

On retrouve bien le polynôme de la question III.4.

**Troisième partie — polynômes de Hermite.**

### Q III.6
#### Solution
Récurrence sur $n$. Initialisation : $H_0 = 1$ est unitaire de degré $0$. Hérédité : si $H_n$ est unitaire de degré $n$, alors $X H_n$ est unitaire de degré $n + 1$ et $H_n'$ est de degré $\leq n - 1$, donc $H_{n+1} = X H_n - H_n'$ est unitaire de degré $n + 1$.

### Q III.7
#### Solution
Récurrence sur $n$. Initialisation : $H_1 = X H_0 - H_0' = X$, donc $H_1' = 1 = 1 \times H_0$. Hérédité : si $H_{n+1}' = (n+1) H_n$, alors en dérivant $H_{n+2} = X H_{n+1} - H_{n+1}'$ et en utilisant $H_{n+1}'' = (n+1) H_n'$ :

$$H_{n+2}' = H_{n+1} + X H_{n+1}' - H_{n+1}''$$
$$H_{n+2}' = H_{n+1} + (n+1)\bigl(X H_n - H_n'\bigr)$$
$$H_{n+2}' = (n+2) H_{n+1}$$

$$\boxed{H_{n+1}' = (n+1) H_n \quad \text{pour tout } n \in \mathbb{N}}$$

### Q III.8.a
#### Solution
$P Q$ est un polynôme, donc $|P(x)Q(x)| \leq C e^{x^2/4}$ pour $|x|$ assez grand (croissance comparée), d'où $|P(x)Q(x)| f(x) \leq C' e^{-x^2/4}$ au voisinage de $\pm\infty$. Comme $x \mapsto e^{-x^2/4}$ est intégrable sur $\mathbb{R}$ et que $P Q f$ est continue, l'intégrale définissant $\langle P \mid Q \rangle$ converge.

### Q III.8.b
#### Solution
La linéarité et la symétrie de $\langle P \mid Q \rangle = \int_{-\infty}^{+\infty} P Q f$ sont immédiates. Positivité : $\langle P \mid P \rangle = \int P^2 f \geq 0$. Si $\langle P \mid P \rangle = 0$, la fonction continue positive $P^2 f$ est d'intégrale nulle, donc identiquement nulle ; comme $f > 0$ sur $\mathbb{R}$, on obtient $P^2 = 0$ puis $P = 0$. C'est bien un produit scalaire sur $\mathbb{R}[X]$.

### Q III.9.a
#### Solution
Montrons d'abord que pour tous $P \in \mathbb{R}[X]$ et $n \in \mathbb{N}$ :

$$\langle P \mid H_{n+1} \rangle = \langle P' \mid H_n \rangle$$

En effet, avec $f'(x) = -x f(x)$ et une intégration par parties dont les termes de bord sont nuls (car $f$ décroît exponentiellement et $P$, $H_n$ sont polynomiaux) :

$$\langle P \mid H_n' \rangle = -\langle P' \mid H_n \rangle + \langle XP \mid H_n \rangle$$

Comme $H_{n+1} = X H_n - H_n'$, on en déduit $\langle P \mid H_{n+1} \rangle = \langle XP \mid H_n \rangle - \langle P \mid H_n' \rangle = \langle P' \mid H_n \rangle$. Par récurrence sur $n$ :

$$\boxed{\langle P \mid H_n \rangle = \langle P^{(n)} \mid H_0 \rangle = \int_{-\infty}^{+\infty} P^{(n)}(x) f(x)\, \mathrm{d}x}$$

### Q III.9.b
#### Solution
Pour $0 \leq i < j \leq n$, III.9.a donne $\langle H_i \mid H_j \rangle = \langle H_i^{(j)} \mid H_0 \rangle = 0$ car $\deg H_i = i < j$ (III.6). La famille $(H_0, \dots, H_n)$ est donc orthogonale ; ses vecteurs sont non nuls (unitaires), donc elle est libre, et elle compte $n+1$ vecteurs dans $\mathbb{R}_n[X]$ qui est de dimension $n+1$ : c'est une base orthogonale de $\mathbb{R}_n[X]$.

### Q III.9.c
#### Solution
$H_n$ étant unitaire de degré $n$, on a $H_n^{(n)} = n!$, donc :

$$\|H_n\|^2 = \langle H_n \mid H_n \rangle = \langle H_n^{(n)} \mid H_0 \rangle = n! \int_{-\infty}^{+\infty} f(x)\, \mathrm{d}x$$
$$\|H_n\|^2 = n!$$

$$\boxed{\|H_n\| = \sqrt{n!}}$$

### Q III.9.d
#### Solution
$H_1 = X$, $H_2 = X^2 - 1$, $H_3 = X^3 - 3X$. En identifiant les coefficients de $P = X^3 + X^2 + X + 1$ de degré décroissant :

$$P = 2 H_0 + 4 H_1 + H_2 + H_3$$

La distance de $P$ à $\mathbb{R}_0[X] = \mathrm{Vect}(H_0)$ est la norme de la composante de $P$ orthogonale à $\mathbb{R}_0[X]$ (la base étant orthogonale) :

$$d^2 = 4^2 \|H_1\|^2 + 1^2 \|H_2\|^2 + 1^2 \|H_3\|^2$$
$$d^2 = 16 \times 1! + 2! + 3! = 24$$

$$\boxed{d = \sqrt{24} = 2\sqrt{6}}$$

### Q III.10.a
#### Solution
Si $p < n$, alors $\deg S = p < n$, donc $S^{(n)} = 0$, et III.9.a appliquée à $P = S$ donne :

$$\langle S \mid H_n \rangle = \langle S^{(n)} \mid H_0 \rangle = 0$$

### Q III.10.b
#### Solution
Factorisons $H_n$ sur $\mathbb{R}$ : $H_n = \prod_{i=1}^{p} (X - a_i)^{m_i} \times W(X)$, où les $m_i$ sont impairs et où $W$ est le produit des $(X-a)^m$ pour les racines réelles de multiplicité paire $m$ et des facteurs quadratiques irréductibles (strictement positifs sur $\mathbb{R}$). Comme $H_n$ est unitaire, il existe $V \in \mathbb{R}[X]$ tel que $H_n = S V$ avec $V(x) \geq 0$ pour tout $x \in \mathbb{R}$ (produit de puissances paires et de quadratiques positifs). Alors :

$$S(x) H_n(x) = S(x)^2 V(x) \geq 0 \quad \text{pour tout } x \in \mathbb{R}$$

### Q III.10.c
#### Solution
Supposons $p < n$. Alors $\langle S \mid H_n \rangle = 0$ (III.10.a), soit :

$$\int_{-\infty}^{+\infty} S(x) H_n(x) f(x)\, \mathrm{d}x = 0$$

Or d'après III.10.b, l'intégrande est continu et positif, et il n'est pas identiquement nul ($S H_n$ est un polynôme non nul, strictement positif en dehors de ses racines isolées, et $f > 0$) : son intégrale est strictement positive, contradiction. Donc $p = n$, et comme $\deg H_n = n$, toutes les racines de $H_n$ sont réelles et simples :

$$\boxed{H_n \text{ admet } n \text{ racines réelles distinctes}}$$

## Bilan

- **Exercice I** : l'algorithme d'Euclide repose sur l'invariant $\operatorname{pgcd}(a,b) = \operatorname{pgcd}(b, a \bmod b)$ ; sa version récursive termine car les restes décroissent strictement. Sur les nombres de Fibonacci consécutifs (pire cas), il coûte $u_n = n$ divisions, contre $v_n \sim \varphi^{n+1}/\sqrt5$ pour le balayage naïf : $u_n = o(v_n)$.
- **Exercice II** : si $\lambda$ est valeur propre de $A$, alors $P(\lambda)$ est valeur propre de $P(A)$ ; un polynôme annulateur scindé à racines simples caractérise la diagonalisabilité ; ici $A$ inversible et $A^3 + A^2 + A = 0$ donnent $A^3 = I_n$, donc $\det A = 1$.
- **Problème III** : théorème de Gauss et dérivée logarithmique $\frac{(\prod P_i)'}{\prod P_i} = \sum \frac{P_i'}{P_i}$ ; interpolation de Hermite = bijection entre $\mathbb{R}_{2p-1}[X]$ et $\mathbb{R}^{2p}$ (noyau trivial grâce à $(X-x_i)^2 \mid P$) ; formule explicite avec $Q_i = L_i^2$ ; polynômes de Hermite : $H_{n+1}' = (n+1)H_n$, orthogonalité via $\langle P \mid H_n \rangle = \langle P^{(n)} \mid H_0 \rangle$ (intégration par parties avec $f' = -xf$), $\|H_n\|^2 = n!$, et $n$ racines réelles distinctes par l'absurde ($\langle S \mid H_n \rangle = 0$ contredit $S H_n \geq 0$ non identiquement nul).
