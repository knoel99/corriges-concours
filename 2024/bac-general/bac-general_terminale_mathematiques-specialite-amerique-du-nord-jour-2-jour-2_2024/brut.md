# Bac général Terminale — Mathématiques (spécialité) — Amérique du Nord, jour 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/89aae1febbb3d0b8cce79f560c4adf3255a828c4#diff-d6262344d40f1b16100c8d2328e0328dee9d49bc41dfa33eafcd2e546364015d) |

## Présentation du sujet

L’épreuve de quatre heures comprend quatre exercices. Le premier mobilise les probabilités conditionnelles, la loi binomiale et une recherche de seuil (5 points). Le deuxième porte sur la géométrie repérée dans l’espace (5 points). Le troisième étudie une suite récurrente, sa limite et le calcul d’un rang en Python (6 points). Le dernier utilise le logarithme, une intégrale et une tangente (4 points).

## Exercice 1 — Partie A

### Q1

#### Solution

Dans l’arbre, « non N » et « non R » désignent respectivement $\overline{N}$ et $\overline{R}$. Les poids des deux branches issues d’un même nœud ont pour somme $1$.

```text
Véhicule
├── 0,2286 → N
│   ├── 0,0808 → R
│   └── 0,9192 → non R
└── 0,7714 → non N
    ├── 0,0127 → R
    └── 0,9873 → non R
```

### Q2

#### Solution

On multiplie les poids des branches du chemin qui passe par $N$ et aboutit à $R$.

$$
\begin{aligned}
p(N\cap R) &= p(N)\,p_N(R) \\
           &= 0{,}2286\times 0{,}0808 \\
           &= 0{,}01847088
\end{aligned}
$$

$$
\boxed{p(N\cap R)\approx 0{,}0185}
$$

### Q3

#### Solution

Les événements $N$ et $\overline{N}$ forment une partition. D’après la formule des probabilités totales,

$$
\begin{aligned}
p(R) &= p(N\cap R)+p(\overline{N}\cap R) \\
     &= 0{,}01847088+0{,}7714\times 0{,}0127 \\
     &= 0{,}02826766
\end{aligned}
$$

$$
\boxed{p(R)\approx 0{,}0283}
$$

### Q4

#### Solution

On utilise les valeurs exactes des deux probabilités.

$$
\begin{aligned}
p_R(N) &= \frac{p(N\cap R)}{p(R)} \\
       &= \frac{0{,}01847088}{0{,}02826766}
\end{aligned}
$$

$$
\boxed{p_R(N)\approx 0{,}6534}
$$

## Exercice 1 — Partie B

### Q1

#### Solution

Le tirage avec remise fournit $500$ épreuves de Bernoulli indépendantes. Le succès est « le véhicule choisi est neuf » et sa probabilité vaut $0{,}65$. Ainsi,

$$
\boxed{X\sim\mathcal B(500\,;0{,}65)}
$$

### Q2

#### Solution

$$
p(X=325)=\binom{500}{325}0{,}65^{325}0{,}35^{175}
$$

**La probabilité d’obtenir exactement 325 véhicules neufs vaut environ $0{,}0374$.**

### Q3

#### Solution

$$
p(X\ge 325)=\sum_{k=325}^{500}\binom{500}{k}0{,}65^k0{,}35^{500-k}
$$

La calculatrice donne l’arrondi suivant.

$$
\boxed{p(X\ge 325)\approx 0{,}5206}
$$

Le tirage de 500 véhicules hybrides rechargeables a donc environ **52,06 % de chances de compter au moins 325 véhicules neufs**.

## Exercice 1 — Partie C

### Q1

#### Solution

Un véhicule hybride rechargeable tiré a une probabilité $0{,}35$ d’être d’occasion. Les $n$ tirages sont indépendants, d’où

$$
\boxed{p_n=0{,}35^n}
$$

### Q2

#### Solution

L’événement « au moins un véhicule est neuf » est le contraire de « tous les véhicules sont d’occasion ». On obtient

$$
q_n=1-0{,}35^n
$$

La condition $q_n\ge 0{,}9999$ équivaut à

$$
0{,}35^n\le 0{,}0001
$$

Le logarithme est croissant, donc cette dernière inégalité équivaut à

$$
n\ln(0{,}35)\le \ln(0{,}0001)
$$

Comme $\ln(0{,}35)<0$, on divise en inversant le sens de l’inégalité.

$$
n\ge \frac{\ln(0{,}0001)}{\ln(0{,}35)}
$$

Le quotient vaut environ $8{,}7732$. **La plus petite valeur de $n$ est $9$.**

## Exercice 2

### Q1

#### Solution

**Les coordonnées sont $F(3\,;0\,;1)$, $H(0\,;1\,;1)$ et $M(\frac32\,;1\,;0)$.**

### Q2.a

#### Solution

À partir des coordonnées des points, on obtient

$$
\overrightarrow{HM}=\begin{pmatrix}\frac32\\0\\-1\end{pmatrix}
$$

$$
\overrightarrow{HF}=\begin{pmatrix}3\\-1\\0\end{pmatrix}
$$

Les deux vecteurs sont non colinéaires, car seul $\overrightarrow{HM}$ a une troisième coordonnée non nulle. Dans le repère orthonormé, leurs produits scalaires avec $\vec n$ se réduisent respectivement à $3-3$ et à $6-6$.

$$
\begin{aligned}
\vec n\cdot\overrightarrow{HM} &= 0 \\
\vec n\cdot\overrightarrow{HF} &= 0
\end{aligned}
$$

**Le vecteur $\vec n$ est donc normal au plan $(HMF)$.**

### Q2.b

#### Solution

Une équation du plan est de la forme $2x+6y+3z+d=0$. Le point $H$ appartient à ce plan, donc $6+3+d=0$, ce qui donne $d=-9$.

$$
\boxed{2x+6y+3z-9=0}
$$

### Q2.c

#### Solution

Le plan $\mathcal P$ a pour vecteur normal

$$
\vec m=\begin{pmatrix}5\\15\\-3\end{pmatrix}
$$

Les rapports des premières et des troisièmes coordonnées de $\vec m$ et $\vec n$ valent respectivement $\frac52$ et $-1$. Les vecteurs normaux sont donc non colinéaires. **Les plans sont sécants.**

### Q3

#### Solution

La droite passe par $D(0\,;1\,;0)$ et par $G(3\,;1\,;1)$. Elle a pour vecteur directeur

$$
\overrightarrow{DG}=\begin{pmatrix}3\\0\\1\end{pmatrix}
$$

Une représentation paramétrique de $(DG)$, pour $t\in\mathbb R$, est

$$
\boxed{\begin{cases}
x=3t\\
y=1\\
z=t
\end{cases}}
$$

### Q4

#### Solution

On remplace $x$, $y$ et $z$ dans l’équation du plan par les expressions de la droite.

$$
2(3t)+6+3t-9=0
$$

Cette équation donne la valeur unique $t=\frac13$. On obtient **$N(1\,;1\,;\frac13)$**.

### Q5

#### Solution

Le point $R$ appartient au plan, car

$$
2\times 3+6\times\frac14+3\times\frac12-9=0
$$

On calcule le vecteur qui joint $G$ à $R$.

$$
\overrightarrow{GR}=\begin{pmatrix}0\\-\frac34\\-\frac12\end{pmatrix}
$$

Ce vecteur est non nul et sa première coordonnée vaut zéro. Une colinéarité avec $\vec n$ imposerait un coefficient nul puisque la première coordonnée de $\vec n$ vaut $2$. **Le projeté orthogonal de $G$ sur $(HMF)$ est donc distinct de $R$.**

## Exercice 3

### Q1

#### Solution

La fonction polynôme $g$ est dérivable et

$$
g'(x)=2(1-x)
$$

La dérivée est strictement positive pour $0\le x<1$ et s’annule en $1$. **La fonction $g$ est strictement croissante sur $[0\,;1]$.** Aux bornes, on obtient

$$
\begin{aligned}
g(0)&=0 \\
g(1)&=1
\end{aligned}
$$

### Q2

#### Solution

$$
g\left(\frac12\right)=2\times\frac12-\left(\frac12\right)^2
$$

$$
\boxed{u_1=\frac34}
$$

$$
g\left(\frac34\right)=2\times\frac34-\left(\frac34\right)^2
$$

$$
\boxed{u_2=\frac{15}{16}}
$$

### Q3

#### Solution

Montrons par récurrence que $u_n$ et $u_{n+1}$ appartiennent à $]0\,;1[$ et que $u_n<u_{n+1}$.

Au rang zéro, les valeurs $u_0=\frac12$ et $u_1=\frac34$ vérifient ces conditions.

Supposons la propriété vraie au rang $n$. La stricte croissance de $g$ et ses valeurs aux bornes donnent

$$
\begin{aligned}
0&<g(u_n)\\
g(u_n)&<g(u_{n+1})\\
g(u_{n+1})&<1
\end{aligned}
$$

Comme $g(u_n)=u_{n+1}$ et $g(u_{n+1})=u_{n+2}$, on obtient la propriété au rang $n+1$. **Les trois inégalités demandées sont donc vraies pour tout entier naturel $n$.**

### Q4

#### Solution

D’après Q3, la suite est croissante et majorée par $1$. **Elle converge** par le théorème de convergence des suites monotones.

### Q5

#### Solution

La limite $\ell$ appartient à $[\frac12\,;1]$, car la suite croît à partir de $u_0=\frac12$ et est majorée par $1$. Par continuité de $g$, la relation de récurrence donne

$$
\ell=g(\ell)
$$

En substituant l’expression de $g$, on obtient

$$
\ell(1-\ell)=0
$$

Comme $\ell\ge\frac12$, seule la racine $1$ convient.

$$
\boxed{\ell=1}
$$

### Q6

#### Solution

Pour tout entier naturel $n$, on a $1-u_n>0$ et

$$
1-u_{n+1}=1-2u_n+u_n^2
$$

Ainsi,

$$
1-u_{n+1}=(1-u_n)^2
$$

En prenant le logarithme, on obtient $v_{n+1}=2v_n$. De plus, $v_0=\ln(\frac12)$.

**La suite $(v_n)$ est géométrique de raison $2$ et de premier terme $v_0=-\ln 2$.**

### Q7

#### Solution

Pour tout entier naturel $n$, on a $v_n=v_0\,2^n$, d’où

$$
\boxed{v_n=-2^n\ln 2}
$$

### Q8

#### Solution

En appliquant l’exponentielle à la définition de $v_n$, on obtient

$$
\begin{aligned}
1-u_n &= \exp(v_n) \\
      &= 2^{-2^n}
\end{aligned}
$$

$$
\boxed{u_n=1-2^{-2^n}}
$$

Comme $2^n\to+\infty$ et $\ln 2>0$, on a $v_n\to-\infty$. Par conséquent, $\exp(v_n)\to 0$, ce qui redonne **$\lim_{n\to+\infty}u_n=1$**.

### Q9

#### Solution

```python
def seuil():
    n = 0
    u = 0.5
    while u < 0.95:
        n = n + 1
        u = 2 * u - u**2
    return n
```

À chaque test de la boucle, la variable « u » contient $u_n$. On a $u_2=\frac{15}{16}$, inférieur à $0{,}95$, et $u_3=\frac{255}{256}$, supérieur à $0{,}95$. Comme la suite croît, **le script renvoie $3$, premier rang où le seuil est dépassé.**

## Exercice 4

### Q1

#### Solution

Comme $a>0$, résoudre $f(x)=0$ revient à résoudre $\ln(x)=0$. **L’unique abscisse d’intersection est $1$.**

### Q2

#### Solution

Pour $x>0$, la dérivée du produit $x\ln(x)$ vaut $\ln(x)+x\cdot\frac1x$. Ainsi,

$$
\begin{aligned}
F'(x)&=a\left(\ln(x)+x\cdot\frac1x-1\right)\\
     &=a\ln(x)
\end{aligned}
$$

**On a $F'=f$ sur $]0\,;+\infty[$, donc $F$ est une primitive de $f$.**

### Q3

#### Solution

Le domaine grisé est compris entre la courbe et l’axe des abscisses, de $1$ à $x_0$. Sur cet intervalle, $\ln(x)\ge 0$ et $a>0$. Son aire $\mathcal A$ vaut donc

$$
\begin{aligned}
\mathcal A &= \int_1^{x_0}f(x)\,\mathrm{d}x\\
           &= F(x_0)-F(1)
\end{aligned}
$$

Comme $F(1)=-a$, on obtient, en unités d’aire,

$$
\boxed{\mathcal A=a\bigl(x_0\ln(x_0)-x_0+1\bigr)}
$$

### Q4

#### Solution

L’ordonnée de $M$ vaut $a\ln(x_0)$ et la pente de la tangente vaut $f'(x_0)=\frac{a}{x_0}$. La tangente a pour équation

$$
y=a\ln(x_0)+\frac{a}{x_0}(x-x_0)
$$

En prenant $x=0$, on trouve $A(0\,;a\ln(x_0)-a)$. Le projeté orthogonal de $M$ sur l’axe des ordonnées est $B(0\,;a\ln(x_0))$. Comme ces deux points sont sur le même axe, leur distance est la valeur absolue de la différence de leurs ordonnées.

$$
\begin{aligned}
AB &= \bigl|a\ln(x_0)-\bigl(a\ln(x_0)-a\bigr)\bigr|\\
   &= |a|
\end{aligned}
$$

Puisque $a>0$, **la longueur $AB$ vaut $a$ pour tout $x_0>1$.**

## Bilan

- La probabilité qu’un véhicule hybride rechargeable soit neuf vaut environ $0{,}6534$. Avec la probabilité de succès $0{,}65$ admise pour les tirages, neuf choix suffisent pour atteindre le seuil demandé en partie C.
- Le plan $(HMF)$ coupe $(DG)$ en $N(1\,;1\,;\frac13)$ et $R$ ne vérifie pas la condition de projection orthogonale.
- La suite $(u_n)$ converge vers $1$. Le premier terme au-dessus de $0{,}95$ est $u_3$.
- L’aire grisée vaut $a(x_0\ln(x_0)-x_0+1)$ unités d’aire et le segment $[AB]$ a pour longueur $a$.
