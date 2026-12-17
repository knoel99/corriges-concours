# CCINP MP — Mathématiques 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Un problème en quatre parties, 25 questions, sur le calcul approché d'intégrales. **Partie I** : intégrale de Gauss $I=\int_0^1e^{-x^2}dx$ par série entière (Q1–Q2), questions Python (Q3–Q4), puis par la suite de fonctions $f_n=(1-x^2/n)^n$ et convergence dominée (Q5–Q6). **Partie II** : polynômes interpolateurs de Lagrange (existence/unicité Q7, calcul Python et matrice de Vandermonde Q8–Q9, erreur d'interpolation Q10–Q14, convergence pour $\sin$ Q15, phénomène de Runge Q16). **Partie III** : polynômes de Legendre (Q17–Q20, $n$ racines simples). **Partie IV** : méthodes de quadrature — réduction à $[-1,1]$ (Q21), exactitude sur $\mathbb R_n[X]$ (Q22), méthode des trapèzes (Q23), quadrature de Gauss d'ordre $2n+1$ (Q24–Q25). Questions les plus accessibles : Q1–Q4, Q7, Q10, Q17, Q21–Q23. Durée : la partie I ~ 45 min, les parties II–III ~ 1 h 30 chacune, la partie IV ~ 45 min.

---

# Partie I — « Permutation limite-intégrale » et intégrale de Gauss

## I.1 — Série entière

### Q1

> [!INDICATION]
> Développer $e^{-x^2}$ en série entière ; la convergence est normale sur $[0,1]$ (Weierstrass avec $\sum 1/n!$), donc intégration terme à terme licite.

> [!METHODE]
> Sur un segment, convergence normale de la série de fonctions $\sum u_n$ avec $\sum\|u_n\|_\infty<+\infty$ ⇒ on peut intégrer terme à terme.

#### Solution

$I=\sum\limits_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)n!}$.

### Q2

> [!INDICATION]
> Reconnaître une série alternée à termes décroissants vers 0 : le reste est majoré par le premier terme omis.

> [!METHODE]
> Pour $\sum(-1)^nu_n$ avec $u_n\downarrow0$, $|\sum_{k>n}(-1)^ku_k|\le u_{n+1}$.

#### Solution

$|I-s_n|\le\frac{1}{(2n+3)(n+1)!}$.

### Q3

> [!INDICATION]
> Récurrence : $0!=1$ et $n!=n\cdot(n-1)!$. Penser au cas de base.

#### Solution

```python
def factorielle(n):
    if n == 0:
        return 1
    return n * factorielle(n - 1)
```

### Q4

> [!INDICATION]
> Boucler sur $N$ avec la majoration de Q2 jusqu'à passer sous $10^{-6}$. Ne pas oublier d'utiliser la fonction de Q3.

> [!PIEGE]
> La majoration de Q2 est une condition suffisante, pas une équivalence : le $N$ trouvé convient, même s'il n'est pas optimal.

#### Solution

```python
def seuil(eps):
    N = 0
    while 1 / ((2 * N + 3) * factorielle(N + 1)) > eps:
        N += 1
    return N
```

`seuil(1e-6)` renvoie $N=8$.

## I.2 — Suite de fonctions $f_n=(1-x^2/n)^n$

### Q5

> [!INDICATION]
> Pour $x$ fixé, passer au logarithme : $n\ln(1-x^2/n)\to-x^2$ par l'équivalent $\ln(1-u)\sim-u$.

#### Solution

Limite simple : $f_n(x)\to e^{-x^2}$ sur $[0,+\infty[$.

### Q6

> [!INDICATION]
> Inégalité $\ln(1-u)\le-u$ pour $u\in[0,1[$, appliquée à $u=x^2/n$ : on obtient $0\le f_n(x)\le e^{-x^2}$ sur $[0,1]$. Conclure par convergence dominée, puis développer $f_n$ par le binôme de Newton.

> [!METHODE]
> Binôme de Newton : $(1-u)^n=\sum_{k=0}^n\binom nk(-u)^k$ ; poser $u=x^2/n$ et intégrer $x^{2k}$ de 0 à 1.

> [!PIEGE]
> La domination $e^{-x^2}$ n'est valable que sur $[0,1]$ (c'est pour cela que l'intégrale va de 0 à 1).

#### Solution

$I=\lim\limits_{n\to+\infty}\sum\limits_{k=0}^n\frac{(-1)^k\binom nk}{n^k(2k+1)}$, avec $\binom nk/n^k\to1/k!$ à $k$ fixé.

---

# Partie II — Polynômes interpolateurs de Lagrange

## II.1 — Existence et unicité

### Q7

> [!INDICATION]
> Vérifier $l_i(x_j)=\delta_{ij}$ (un facteur du produit s'annule si $j\neq i$). Pour l'unicité : un polynôme de degré $\le n$ avec $n+1$ racines est nul.

> [!METHODE]
> Degré $\le n$ + $n+1$ racines distinctes ⇒ polynôme nul : c'est le lemme fondamental de l'interpolation.

#### Solution

$L_n(f)=\sum f(x_i)l_i$ convient ; l'unicité vient de $\deg(P-Q)\le n$ et $n+1$ racines.

## II.2 — Calcul effectif

### Q8

> [!INDICATION]
> Double boucle : pour chaque $i$, calculer $l_i(a)=\prod_{k\neq i}\frac{a-x_k}{x_i-x_k}$, puis sommer $y_il_i(a)$.

> [!PIEGE]
> Ne pas oublier de sauter l'indice $k=i$ dans le produit, et forêts de parenthèses : $(a-x_k)/(x_i-x_k)$.

#### Solution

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

### Q9

> [!INDICATION]
> La ligne $i$ du système est $\sum_j a_jx_i^j=f(x_i)$ : c'est la matrice de Vandermonde. Pour la complexité, compter les opérations du pivot de Gauss.

#### Solution

$V=(x_i^{\,j})_{0\le i,j\le n}$ ; pivot de Gauss en $O(n^3)$.

## II.3 — Erreur d'interpolation

### Q10

> [!INDICATION]
> Rolle itéré : entre deux zéros de $\varphi$, un zéro de $\varphi'$ ; compter les zéros à chaque dérivation successive.

> [!METHODE]
> Si $\varphi$ a $p+1$ zéros, $\varphi'$ en a au moins $p$, $\varphi''$ au moins $p-1$, …, $\varphi^{(p)}$ au moins un : c'est le lemme de Rolle généralisé.

#### Solution

$\varphi^{(p)}$ s'annule au moins une fois dans $]a,b[$.

### Q11

> [!INDICATION]
> Si $x\in\sigma$, les deux membres de $P_x$ sont nuls (car $\pi_\sigma(x)=0$).

#### Solution

$P_x$ est vraie trivialement pour $x\in\sigma$.

### Q12

> [!INDICATION]
> Choisir $\lambda$ pour tuer le terme constant de $F$ en $x$ : $\lambda=\frac{f(x)-L_n(f)(x)}{\pi_\sigma(x)}$.

#### Solution

$\lambda=\dfrac{f(x)-L_n(f)(x)}{\pi_\sigma(x)}$, licite car $\pi_\sigma(x)\neq0$.

### Q13

> [!INDICATION]
> $F$ s'annule $n+2$ fois (les $n+1$ points $x_i$ plus $x$) ; appliquer Q10 avec $p=n+1$. Dériver $\pi_\sigma$ (unitaire de degré $n+1$) : sa dérivée $(n+1)$-ème vaut $(n+1)!$.

> [!METHODE]
> L'astuce classique : introduire $F(t)=f(t)-L_n(f)(t)-\lambda\pi_\sigma(t)$ avec $\lambda$ choisi pour que $F(x)=0$, afin d'obtenir $n+2$ zéros.

> [!PIEGE]
> $L_n(f)$ étant un polynôme de degré $\le n$, sa dérivée $(n+1)$-ème est nulle.

#### Solution

$F^{(n+1)}(c_x)=f^{(n+1)}(c_x)-\lambda(n+1)!=0$, d'où $f(x)-L_n(f)(x)=\frac{f^{(n+1)}(c_x)}{(n+1)!}\pi_\sigma(x)$.

### Q14

> [!INDICATION]
> $f^{(n+1)}$ continue sur le compact $[a,b]$ donc bornée. Majorer $|\pi_\sigma(x)|=\prod|x-x_i|$ par $(b-a)^{n+1}$.

#### Solution

$K=b-a$ : $\|f-L_n(f)\|_\infty\le\frac{K^{n+1}}{(n+1)!}\|f^{(n+1)}\|_\infty$.

### Q15

> [!INDICATION]
> Pour $\sin$, toutes les dérivées sont majorées par 1 ; utiliser Q14 avec $K=2\pi$ et conclure par croissance comparée $(2\pi)^{n+1}/(n+1)!\to0$.

> [!METHODE]
> Croissance comparée : pour tout $a>0$, $\frac{a^n}{n!}\to0$ (par exemple $u_{n+1}/u_n=a/(n+1)\to0<1$, règle de d'Alembert).

#### Solution

$L_n(\sin)\to\sin$ uniformément sur $[0,2\pi]$.

### Q16

> [!INDICATION]
> Série géométrique $\frac1{1+x^2}=\sum(-1)^kx^{2k}$ pour $|x|<1$ ; unicité du DSE : $f^{(2k)}(0)=(-1)^k(2k)!$. Conclure par minoration de la norme infinie.

#### Solution

$\|f^{(2k)}\|_\infty\ge|f^{(2k)}(0)|=(2k)!$.

---

# Partie III — Polynômes de Legendre

### Q17

> [!INDICATION]
> Gram-Schmidt : $P_0=\frac{1}{\|1\|}$ avec $\|1\|^2=\int_{-1}^1dt=2$ ; $X$ est déjà orthogonal à 1, donc $P_1=\frac{X}{\|X\|}$ avec $\|X\|^2=\frac23$.

#### Solution

$P_0=\frac1{\sqrt2}$, $P_1=\sqrt{\frac32}\,X$.

### Q18

> [!INDICATION]
> Par construction $\operatorname{Vect}\{P_0,\dots,P_n\}=\operatorname{Vect}\{1,\dots,X^n\}$ et $P_n\perp P_0,\dots,P_{n-1}$. La liberté de la famille orthonormée donne le degré exact.

#### Solution

$P_n\perp\mathbb R_{n-1}[X]$ et $\deg P_n=n$.

### Q19

> [!INDICATION]
> $\int P_n=\sqrt2\langle P_n,P_0\rangle=0$. Si $P_n$ ne s'annulait pas sur $[-1,1]$, il serait de signe constant, d'intégrale non nulle.

#### Solution

$P_n$ admet au moins une racine dans $[-1,1]$.

### Q20

> [!INDICATION]
> $\int H=\langle P_n,Q\rangle=0$ car $\deg Q=p<n$. Toutes les racines de $H$ dans $[-1,1]$ sont de multiplicité paire : $H$ est de signe constant, d'intégrale nulle, donc nul — contradiction avec $\deg H\ge1$.

> [!PIEGE]
> L'argument par l'absurde porte sur le nombre de racines de multiplicité impaire, pas sur toutes les racines.

#### Solution

$P_n$ a $n$ racines simples dans $[-1,1]$.

---

# Partie IV — Méthodes de quadrature

### Q21

> [!INDICATION]
> Changement affine envoyant $[-1,1]$ sur $[x_k,x_{k+1}]$ : $x=x_k+\frac{t+1}{2}(x_{k+1}-x_k)$.

#### Solution

$\int_{x_k}^{x_{k+1}}f(x)dx=\frac{x_{k+1}-x_k}{2}\int_{-1}^1g(t)dt$.

### Q22

> [!INDICATION]
> Si $P\in\mathbb R_n[X]$, son interpolateur aux $n+1$ points est $P$ lui-même (unicité) : $L_n(P)=P$.

#### Solution

$J(P)=\int_{-1}^1P$ : ordre au moins $n$.

### Q23

> [!INDICATION]
> Calculer $l_0,l_1$ puis $\alpha_i=\int l_i$. Interprétation graphique : aire du trapèze.

> [!METHODE]
> $l_0(t)=\frac{1-t}{2}$, $l_1(t)=\frac{t+1}{2}$ ; leurs intégrales sur $[-1,1]$ valent chacune 1. L'aire du trapèze de bases $g(-1),g(1)$ et de hauteur 2 est bien $g(-1)+g(1)$.

#### Solution

$\alpha_0=\alpha_1=1$, $J(g)=g(-1)+g(1)$ : méthode des trapèzes.

### Q24

> [!INDICATION]
> $J(QP_{n+1})=\sum\alpha_iQ(t_i)P_{n+1}(t_i)=0$ car les $t_i$ sont racines de $P_{n+1}$. Et $\int QP_{n+1}=\langle P_{n+1},Q\rangle=0$ car $\deg Q\le n$. Conclure avec la division euclidienne $P=QP_{n+1}+R$, $\deg R\le n$, et Q22.

> [!METHODE]
> C'est l'orthogonalité de $P_{n+1}$ à $\mathbb R_n[X]$ (Q18) qui fait marcher la quadrature de Gauss.

#### Solution

$J(P)=\int_{-1}^1P$ pour tout $P\in\mathbb R_{2n+1}[X]$ : ordre $\ge2n+1$.

### Q25

> [!INDICATION]
> Appliquer Q24 au polynôme $l_i^2\in\mathbb R_{2n}[X]$ : $\alpha_i=J(l_i^2)=\int l_i^2>0$. La somme s'obtient en appliquant J au polynôme constant 1.

#### Solution

$\alpha_i=\int_{-1}^1l_i(t)^2dt>0$ et $\sum\alpha_i=J(1)=2$.

---

## Bilan

- Partie I : deux évaluations de l'intégrale de Gauss — série alternée (Q1–Q2, erreur $\le\frac{1}{(2n+3)(n+1)!}$) et convergence dominée avec $f_n=(1-x^2/n)^n\to e^{-x^2}$ (Q5–Q6). Q3–Q4 : Python récursif et recherche de seuil ($N=8$ pour $10^{-6}$).
- Partie II : interpolateur de Lagrange $L_n(f)=\sum f(x_i)l_i$, unicité (Q7), calcul par double boucle ou Vandermonde $O(n^3)$ (Q8–Q9), formule d'erreur $f(x)-L_n(f)(x)=\frac{f^{(n+1)}(c_x)}{(n+1)!}\pi_\sigma(x)$ (Q10–Q13), borne $\frac{K^{n+1}}{(n+1)!}\|f^{(n+1)}\|_\infty$ (Q14), convergence uniforme pour $\sin$ (Q15), contre-exemple de Runge $f=\frac1{1+x^2}$ (Q16).
- Partie III : Legendre — $P_0=\frac1{\sqrt2}$, $P_1=\sqrt{\frac32}X$ (Q17), $P_n\perp\mathbb R_{n-1}[X]$, $\deg P_n=n$ (Q18), $n$ racines simples dans $[-1,1]$ (Q19–Q20).
- Partie IV : quadrature sur $[-1,1]$ (Q21), exactitude sur $\mathbb R_n[X]$ (Q22), trapèzes $\alpha_0=\alpha_1=1$ (Q23), Gauss d'ordre $2n+1$ par orthogonalité (Q24), poids $>0$ de somme $2$ (Q25).
- Pièges relevés par le jury : interversion limite/intégrale à justifier (convergence normale ou dominée), places des valeurs absolues dans les majorations, complexité du pivot de Gauss, le cas $x\in\sigma$ dans l'erreur d'interpolation.
- Formules à retenir : $I=\sum\frac{(-1)^n}{(2n+1)n!}$ (Q1) ; $|I-s_n|\le\frac{1}{(2n+3)(n+1)!}$ (Q2) ; erreur d'interpolation $f(x)-L_n(f)(x)=\frac{f^{(n+1)}(c_x)}{(n+1)!}\pi_\sigma(x)$ (Q13) ; $\|f-L_n(f)\|_\infty\le\frac{K^{n+1}}{(n+1)!}\|f^{(n+1)}\|_\infty$ (Q14) ; $J(P)=\int P$ pour $P\in\mathbb R_{2n+1}[X]$ en quadrature de Gauss (Q24) ; poids de Gauss $>0$, somme $2$ (Q25).
- Conseils de rédaction du jury : justifier systématiquement les interversions (série/intégrale, limite/intégrale) en citant le théorème utilisé avec ses hypothèses, soigner les majorations avec les valeurs absolues, et souligner les résultats.
