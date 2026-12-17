# B/L · Mathématiques · 26 juin 2023 · Planche 1 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · La dérivée seconde sur trois fonctions

L’espace $E$ est engendré par les trois fonctions $1$, $x\mapsto\sin x$ et $x\mapsto\sin^2x$. Pour $g(x)=a+b\sin x+c\sin^2x$, on travaille sur les coordonnées $(a,b,c)$.

### Question 1.1

Aux points $0,\pi/2,-\pi/2$, les valeurs sont $a$, $a+b+c$, $a-b+c$. Si $g=0$, alors $a=0$, puis la différence des deux dernières équations donne $2b=0$, et enfin $c=0$. Les trois fonctions sont donc libres.

### Question 1.2

L’application $(a,b,c)\mapsto(2c,-b,-4c)$ a pour matrice
$$
T=\begin{pmatrix}0&0&2\\0&-1&0\\0&0&-4\end{pmatrix}.
$$
Elle présente trois valeurs propres distinctes $0,-1,-4$. Les vecteurs $(1,0,0)$, $(0,1,0)$ et $(1,0,-2)$ sont respectivement propres pour ces valeurs et forment une base. La matrice est donc diagonalisable.

### Question 1.3

La formule $\sin^2 x=(1-\cos(2x))/2$ donne $(\sin^2x)''=2\cos(2x)=2-4\sin^2x$. Ainsi $g''(x)=2c-b\sin x-4c\sin^2x$, qui appartient encore à $E$.

### Question 1.4

Les coefficients de $g''+2g$ sont $(2a+2c,b,-2c)$. Par liberté de la base ils sont tous nuls, ce qui impose $c=0$, $b=0$ puis $a=0$. La seule solution dans $E$ est la fonction nulle.

### Question 1.5

L’application $g\mapsto g''$ a précisément pour matrice $T$ dans la base $(1,\sin,\sin^2)$. Les fonctions propres correspondantes sont $1$, $\sin x$ et $1-2\sin^2x=\cos(2x)$. La question 4 cherche le noyau de $T+2I$, qui se réduit à $\{0\}$ puisque $-2$ n’est pas valeur propre.

## Exercice 2 · Un polynôme cubique et une récurrence

Fixons un réel $b$ entre $0$ et $1$ strictement. Le polynôme est $p(x)=x(x-b)(1-x)$. Dans ce second exercice, $\alpha$ et $\beta$ désignent ses deux points critiques.

### Question 2.1

La dérivée d’un polynôme de degré trois est de degré deux et possède donc au plus deux zéros réels. Comme $p(0)=p(b)=p(1)=0$, le théorème de Rolle appliqué sur $[0,b]$ puis sur $[b,1]$ fournit deux zéros distincts $\alpha\in(0,b)$ et $\beta\in(b,1)$, qui sont donc les seuls.

### Question 2.2

La dérivée a pour coefficient dominant $-3$ et pour seules racines $\alpha<\beta$. Elle est négative hors $[\alpha,\beta]$ et positive entre les deux. Ainsi la courbe descend depuis $+\infty$ jusqu’au minimum $p(\alpha)<0$, monte jusqu’au maximum $p(\beta)>0$, puis redescend vers $-\infty$. Elle coupe l’axe en $0,b,1$.

![Pour b égal à 1/2, la courbe présente un minimum en α et un maximum en β, séparés par la racine b.](figures/polynome-cubique.svg)

### Question 2.3

Pour $p(\alpha)<u<p(\beta)$, la continuité et la stricte monotonie donnent exactement une racine sur chacun de $(-\infty,\alpha)$, $(\alpha,\beta)$ et $(\beta,+\infty)$. En les appelant $x_1<x_2<x_3$, les positions précises sont les suivantes.

- Pour $u<0$, $0<x_1<\alpha<x_2<b$ et $1<x_3$.
- Pour $u=0$, $(x_1,x_2,x_3)=(0,b,1)$.
- Pour $u>0$, $x_1<0$ et $b<x_2<\beta<x_3<1$.

### Question 2.4

Pour $0<y<b$, on a $y+p(y)=y[1-(b-y)(1-y)]$. Les facteurs $b-y$ et $1-y$ sont tous deux dans $(0,1)$, donc $0<y+p(y)<y<b$. Cette implication, appliquée d’abord à $y_0\in(0,b)$ puis de proche en proche, prouve $0<y_{n+1}<y_n<b$ pour tout $n$.

### Question 2.5

La suite décroissante et minorée par $0$ converge vers $\ell\in[0,y_0]$. La suite décalée a la même limite. Comme $p$ est continue, le passage à la limite donne $\ell=\ell+p(\ell)$, donc $\ell\in\{0,b,1\}$. Puisque $y_0<b<1$, il reste $\ell=0$.
