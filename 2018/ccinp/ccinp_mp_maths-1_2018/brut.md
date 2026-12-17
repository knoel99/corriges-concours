# CCINP MP — Mathématiques 1 2018 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Un problème en quatre parties sur les estimations numériques d'intégrales : intégrale de Gauss par série entière puis par une suite de fonctions, polynômes interpolateurs de Lagrange et erreur d'interpolation, polynômes de Legendre, méthodes de quadrature (Newton-Cotes, trapèzes, Gauss). Quatre questions d'informatique (Python). Les 25 questions sont traitées dans l'ordre du sujet.

---

# Partie I — « Permutation limite-intégrale » et intégrale de Gauss

$I=\displaystyle\int_0^1 e^{-x^2}\,dx$.

## I.1 — Utilisation d'une série entière

### Q1

Sur $[0,1]$, $e^{-x^2}=\sum\limits_{n=0}^{+\infty}\frac{(-1)^n x^{2n}}{n!}$ avec convergence normale (car $\sum 1/n!$ converge et $|x^{2n}|\le1$). On peut donc intégrer terme à terme :
$$I=\sum_{n=0}^{+\infty}\frac{(-1)^n}{n!}\int_0^1x^{2n}\,dx=\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)\,n!}.$$

### Q2

La série $\sum\frac{(-1)^n}{(2n+1)n!}$ est alternée, à termes décroissants en valeur absolue vers $0$ (car $\frac{1}{(2n+3)(n+1)!}\le\frac{1}{(2n+1)n!}$). Par le critère spécial des séries alternées, le reste est majoré par la valeur absolue du premier terme omis :
$$|I-s_n|\le\frac{1}{(2(n+1)+1)\,(n+1)!}=\frac{1}{(2n+3)(n+1)!}.$$

### Q3

```python
def factorielle(n):
    if n == 0:
        return 1
    return n * factorielle(n - 1)
```

### Q4

D'après Q2, il suffit de trouver $N$ tel que $\frac{1}{(2N+3)(N+1)!}\le10^{-6}$ :

```python
def seuil(eps):
    N = 0
    while 1 / ((2 * N + 3) * factorielle(N + 1)) > eps:
        N += 1
    return N
```

`seuil(1e-6)` renvoie $N=8$ (car $\frac{1}{19\cdot 9!}\approx1{,}45\cdot10^{-7}\le10^{-6}$).

## I.2 — Utilisation d'une autre suite de fonctions

$f_n(x)=\left(1-\frac{x^2}{n}\right)^n$ sur $[0,+\infty[$.

### Q5

Pour $x$ fixé, à partir du rang $n>x^2$, $\ln f_n(x)=n\ln\left(1-\frac{x^2}{n}\right)\xrightarrow[n\to+\infty]{}-x^2$ (car $\ln(1-u)\sim-u$ en $0$). Donc $f_n(x)\to e^{-x^2}$. **Limite simple : $x\mapsto e^{-x^2}$.**

### Q6

Pour $u\in[0,1[$, $\ln(1-u)\le-u$ (concavité de $\ln$). Pour $x\in[0,1]$ et $n\ge1$, $u=x^2/n\in[0,1[$, donc :
$$\ln f_n(x)=n\ln\left(1-\frac{x^2}{n}\right)\le-x^2,$$
d'où $0\le f_n(x)\le e^{-x^2}$ sur $[0,1]$. La fonction $e^{-x^2}$ est intégrable sur $[0,1]$, et $f_n\to e^{-x^2}$ simplement (Q5) : par **convergence dominée**,
$$I=\lim_{n\to+\infty}\int_0^1f_n(x)\,dx.$$
Par ailleurs, par la formule du binôme, $f_n(x)=\sum\limits_{k=0}^n\binom nk\frac{(-1)^kx^{2k}}{n^k}$, donc :
$$\int_0^1f_n(x)\,dx=\sum_{k=0}^n\binom nk\frac{(-1)^k}{n^k(2k+1)},$$
et finalement $I=\lim\limits_{n\to+\infty}\sum\limits_{k=0}^n\frac{(-1)^k\binom nk}{n^k(2k+1)}$ (avec $\frac{\binom nk}{n^k}=\frac1{k!}\prod_{j=0}^{k-1}\left(1-\frac jn\right)\to\frac1{k!}$ à $k$ fixé).

---

# Partie II — Polynômes interpolateurs de Lagrange

## II.1 — Existence et unicité

### Q7

Pour tout $i$, $l_i(x_j)=\delta_{ij}$ (produit vide ou nul selon les facteurs). Donc $L_n(f)(x_j)=\sum_i f(x_i)l_i(x_j)=f(x_j)$ : **$L_n(f)$ est un polynôme interpolateur**, et $\deg L_n(f)\le n$.

**Unicité** : si $P,Q\in\mathbb R_n[X]$ coïncident en les $n+1$ points $x_i$ deux à deux distincts, alors $P-Q$ est de degré $\le n$ avec $n+1$ racines, donc $P-Q=0$.

## II.2 — Calcul effectif

### Q8

```python
def lagrange(x, y, a):
    n = len(x) - 1
    s = 0.0
    for i in range(n + 1):
        li = 1.0
        for k in range(n + 1):
            if k != i:
                li *= (a - x[k]) / (x[i] - x[k])
        s += y[i] * li
    return s
```

Avec `x = [-1, 0, 1]`, `y = [4, 0, 4]`, on trouve bien $P=4X^2$ et `lagrange(x, y, 3)` renvoie `36`.

### Q9

Le système $P(x_i)=f(x_i)$ s'écrit $V\mathbf a=\mathbf f$ avec $V$ la **matrice de Vandermonde** $V_{i,j}=x_i^{\,j}$ ($0\le i,j\le n$). La résolution par pivot de Gauss coûte **$O(n^3)$** opérations (triangularisation en $\frac{2}{3}n^3+O(n^2)$).

## II.3 — Erreur d'interpolation

### Q10

Si $\varphi$ s'annule en $a_0<a_1<\dots<a_p$ ($p+1$ zéros), le théorème de Rolle appliqué $p$ fois donne : $\varphi'$ s'annule au moins $p$ fois, $\varphi''$ au moins $p-1$ fois, …, $\varphi^{(p)}$ au moins une fois. Donc il existe $c\in\,]a,b[$ avec $\varphi^{(p)}(c)=0$.

### Q11

Si $x\in\sigma$, alors $f(x)-L_n(f)(x)=0$ et $\pi_\sigma(x)=\prod(x-x_i)=0$, donc $P_x$ est vraie (avec n'importe quel $c$).

### Q12

On prend $\lambda=\dfrac{f(x)-L_n(f)(x)}{\pi_\sigma(x)}$ (licite car $x\notin\sigma$ donc $\pi_\sigma(x)\neq0$). Alors $F(x)=0$.

### Q13

$F$ s'annule en $x_0,\dots,x_n$ (car $f-L_n(f)$ et $\pi_\sigma$ y sont nuls) et en $x$ : **$n+2$ zéros distincts**. $F$ est de classe $C^{n+1}$ sur $[a,b]$ (car $f$ l'est, $L_n(f)$ et $\pi_\sigma$ sont polynomiaux). Par Q10 appliqué à $p=n+1$, il existe $c_x\in\,]a,b[$ tel que $F^{(n+1)}(c_x)=0$. Or $F^{(n+1)}(t)=f^{(n+1)}(t)-\lambda(n+1)!$ (car $\pi_\sigma$ est unitaire de degré $n+1$), donc $\lambda=\frac{f^{(n+1)}(c_x)}{(n+1)!}$, ce qui donne exactement $P_x$ :
$$f(x)-L_n(f)(x)=\frac{f^{(n+1)}(c_x)}{(n+1)!}\,\pi_\sigma(x).$$

### Q14

$f^{(n+1)}$ est continue sur le segment $[a,b]$, donc bornée. Pour $x\in[a,b]$, $|\pi_\sigma(x)|=\prod_i|x-x_i|\le(b-a)^{n+1}$. Avec $K=b-a$, Q13 donne :
$$\|f-L_n(f)\|_\infty\le\frac{K^{n+1}}{(n+1)!}\,\|f^{(n+1)}\|_\infty.$$

### Q15

Pour $f=\sin$ sur $[0,2\pi]$ : $\|f^{(n+1)}\|_\infty\le1$ et $K=2\pi$, donc $\|\sin-L_n(\sin)\|_\infty\le\frac{(2\pi)^{n+1}}{(n+1)!}\xrightarrow[n\to+\infty]{}0$ (la factorielle l'emporte sur toute exponentielle). **Convergence uniforme** de $(L_n(\sin))$ vers $\sin$ sur $[0,2\pi]$.

### Q16

Pour $|x|<1$, $f(x)=\frac1{1+x^2}=\sum\limits_{k=0}^{+\infty}(-1)^kx^{2k}$ (série géométrique). Par unicité du développement en série entière, $f^{(2k)}(0)=(-1)^k(2k)!$. Donc $\|f^{(2k)}\|_\infty\ge|f^{(2k)}(0)|=(2k)!$.

---

# Partie III — Polynômes de Legendre

Produit scalaire $\langle P,Q\rangle=\int_{-1}^1P(t)Q(t)\,dt$ ; $(P_n)$ famille orthonormée obtenue par Gram-Schmidt sur $(1,X,X^2,\dots)$.

### Q17

$\langle1,1\rangle=\int_{-1}^1dt=2$, donc $P_0=\dfrac1{\sqrt2}$. Ensuite $\langle X,1\rangle=0$, $\langle X,X\rangle=\int_{-1}^1t^2dt=\dfrac23$, donc $P_1=\sqrt{\dfrac32}\,X$.

### Q18

Par construction, $P_n\in\operatorname{Vect}\{P_0,\dots,P_n\}=\operatorname{Vect}\{1,\dots,X^n\}$ et $P_n$ est orthogonal à $P_0,\dots,P_{n-1}$, donc à $\operatorname{Vect}\{P_0,\dots,P_{n-1}\}=\mathbb R_{n-1}[X]$. Comme la famille $(P_k)$ est orthonormée (donc libre), $P_n\notin\operatorname{Vect}\{P_0,\dots,P_{n-1}\}=\mathbb R_{n-1}[X]$ : **$\deg P_n=n$**.

### Q19

$\int_{-1}^1P_n(t)\,dt=\sqrt2\,\langle P_n,P_0\rangle=0$ pour $n\ge1$ (orthogonalité). Si $P_n$ ne s'annulait pas sur $[-1,1]$, il serait de signe constant (continu, sans racine), d'intégrale strictement positive ou négative : contradiction. Donc **$P_n$ admet au moins une racine dans $[-1,1]$**.

### Q20

$H=QP_n$ avec $\deg Q=p<n$, donc $Q\in\mathbb R_{n-1}[X]$ et par orthogonalité (Q18) :
$$\int_{-1}^1H(t)\,dt=\langle P_n,Q\rangle=0.$$
Toutes les racines de $H$ dans $[-1,1]$ sont de multiplicité paire (celles de $P_n$ de multiplicité impaire sont « absorbées » par $Q$), donc $H$ est de signe constant sur $[-1,1]$. Son intégrale nulle force $H\equiv0$ sur $[-1,1]$, donc $H$ est le polynôme nul — absurde car $\deg H=p+n\ge n\ge1$. Contradiction : $P_n$ admet au moins $n$ racines de multiplicité impaire, donc (degré $n$) **$n$ racines simples** dans $[-1,1]$.

---

# Partie IV — Méthodes de quadrature

### Q21

Changement affine $x=x_k+\frac{t+1}{2}(x_{k+1}-x_k)$, $t\in[-1,1]$, $dx=\frac{x_{k+1}-x_k}{2}dt$. Avec $g(t)=f\left(x_k+\frac{t+1}{2}(x_{k+1}-x_k)\right)$ :
$$\int_{x_k}^{x_{k+1}}f(x)\,dx=\frac{x_{k+1}-x_k}{2}\int_{-1}^1g(t)\,dt.$$

### Q22

Si $P\in\mathbb R_n[X]$, son interpolateur aux $n+1$ points $t_i$ est $P$ lui-même (unicité, Q7), donc $L_n(P)=P$ et $J(P)=\int_{-1}^1L_n(P)(t)\,dt=\int_{-1}^1P(t)\,dt$. **La méthode est d'ordre au moins $n$.**

### Q23

$n=1$, $t_0=-1$, $t_1=1$ : $l_0(t)=\frac{t-1}{-2}=\frac{1-t}2$, $l_1(t)=\frac{t+1}2$. Donc $\alpha_0=\int_{-1}^1l_0=1$, $\alpha_1=\int_{-1}^1l_1=1$, et $J(g)=g(-1)+g(1)$. Graphiquement, pour $g\ge0$, $J(g)$ est l'aire du trapèze de bases $g(-1)$, $g(1)$ et de hauteur $2$ : $\frac{g(-1)+g(1)}2\times2$. **Méthode des trapèzes.**

### Q24

Les $t_i$ sont les racines de $P_{n+1}$, donc $P_{n+1}(t_i)=0$ et $J(QP_{n+1})=\sum_i\alpha_iQ(t_i)P_{n+1}(t_i)=0$. D'autre part, $\deg Q\le n$ (car $P\in\mathbb R_{2n+1}[X]$ divisé par $P_{n+1}$ de degré $n+1$), donc $QP_{n+1}$ est orthogonal à... précisément $\int_{-1}^1Q(t)P_{n+1}(t)\,dt=\langle P_{n+1},Q\rangle=0$ (Q18). Ainsi $J(QP_{n+1})=0=\int_{-1}^1QP_{n+1}$. Avec $P=QP_{n+1}+R$, $\deg R\le n$ : $J(P)=J(R)=\int R$ (Q22) et $\int P=\int R+0$. Donc $J(P)=\int_{-1}^1P(t)\,dt$ : **la quadrature de Gauss est d'ordre au moins $2n+1$.**

### Q25

$l_i^2\in\mathbb R_{2n}[X]$, donc par Q24, $J(l_i^2)=\int_{-1}^1l_i(t)^2\,dt$. Or $J(l_i^2)=\sum_j\alpha_jl_i(t_j)^2=\alpha_i$ (car $l_i(t_j)=\delta_{ij}$). Donc $\alpha_i=\int_{-1}^1l_i^2>0$ ($l_i$ continue, non nulle, $l_i^2\ge0$ non identiquement nulle) : **poids strictement positifs**. Somme : $\sum_i\alpha_i=J(1)=\int_{-1}^11\,dt=\boxed{2}$ (car $1\in\mathbb R_n[X]$, Q22).
