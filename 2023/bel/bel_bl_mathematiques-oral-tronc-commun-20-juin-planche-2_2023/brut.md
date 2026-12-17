# B/L · Mathématiques · 20 juin 2023 · Planche 2 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Exercice 1 · Deux symétries conjuguées

Dans $\mathbb R^3$, posons $p=(1,-1,0)$, $q=(0,1,-1)$, $P=\operatorname{Vect}(p,q)$ et $D=P^\perp$. La symétrie $f$ fixe $D$ et change le signe de tout vecteur de $P$. Sa matrice canonique est $M$.

### Question 1.1a

Si $sp+tq=0$, la première coordonnée donne $s=0$ et la dernière $-t=0$. Les deux générateurs sont libres, donc $\dim P=2$.

### Question 1.1b

Le vecteur $(x,y,z)$ est dans $D$ exactement si $x-y=0$ et $y-z=0$. Une base de $D$ est donc formée du seul vecteur $d=(1,1,1)$.

### Question 1.2a

Posons $\ell(x,y,z)=x-y-z$ et $b=(1,-1,1)$. La matrice donnée s’écrit sous la forme $g(v)=v-2\ell(v)b$. Puisque $\ell(b)=1$, on a $\ell(g(v))=-\ell(v)$ puis $g^2(v)=v$. Plus explicitement $g$ fixe $\ker\ell$ et envoie $b$ sur $-b$. Comme $\mathbb R^3=\ker\ell\oplus\operatorname{Vect}(b)$, il s’agit d’une symétrie.

### Question 1.2b

On a $h=gfg$ et $f^2=g^2=\mathrm{Id}$. Ainsi $h^2=gf(g^2)fg=\mathrm{Id}$. Tout endomorphisme réel involutif est une symétrie, car chaque $v$ se décompose en $(v+h(v))/2$, fixé par $h$, et $(v-h(v))/2$, changé en son opposé.

### Question 1.3a

La décomposition précédente pour $g$ donne $E=\ker(g-\mathrm{Id})=\{(x,y,z)\mid x=y+z\}$ et $F=\ker(g+\mathrm{Id})=\operatorname{Vect}(1,-1,1)$. Par exemple, $(1,1,0)$ et $(1,0,1)$ forment une base de $E$.

### Question 1.3b

Comme $h(gv)=g(fv)$, les espaces cherchés sont $E'=g(D)$ et $F'=g(P)$. Ce sont tous les espaces propres de signes respectifs $+$ et $-$ puisque $g$ est bijective. En appliquant $g$ aux bases trouvées,
$$
E'=\operatorname{Vect}(3,-1,3),\qquad
F'=\operatorname{Vect}\bigl((-3,3,-4),(0,1,-1)\bigr).
$$

## Exercice 2 · Blocs dyadiques et convergence

La suite $(u_n)_{n\ge1}$ est positive, décroissante et tend vers zéro. On regroupe ensuite les termes entre deux puissances de deux successives.

### Question 2.1

Les suites $u_n=1/n^2$ et $u_n=1/n$ conviennent. La première série converge et la seconde diverge.

### Question 2.2

Le bloc $w_k=\sum_{j=2^k}^{2^{k+1}-1}u_j$ comporte $(2^{k+1}-1)-2^k+1=2^k$ termes. Les blocs $k=0,\ldots,N-1$ partitionnent les indices de $1$ à $2^N-1$. Ainsi $p=0$, $q=N-1$ et $\sum_{n=1}^{2^N-1}u_n=\sum_{k=0}^{N-1}w_k$.

![Les quatre premiers blocs de la série contiennent successivement 1, 2, 4 et 8 termes.](figures/blocs-dyadiques.svg)

### Question 2.3

La décroissance donne $2^ku_{2^{k+1}}\le w_k\le 2^ku_{2^k}$. En sommant pour $0\le k<N$ et en posant $j=k+1$ dans la borne inférieure, on obtient
$$
\frac12\sum_{j=1}^N2^ju_{2^j}\le\sum_{n=1}^{2^N-1}u_n\le \sum_{j=0}^{N-1}2^ju_{2^j}.
$$

### Question 2.4

Pour $\beta>0$, $u_n=1/[n(\ln(2n))^\beta]$ est positive, décroissante et tend vers zéro. Or
$$
2^ku_{2^k}=(\ln 2)^{-\beta}(k+1)^{-\beta}.
$$
Si $\beta>1$, la borne supérieure de 2.3 est majorée par une série de Riemann convergente. Toutes les sommes partielles de $\sum u_n$ sont alors bornées, car elles sont croissantes et les indices $2^N-1$ tendent vers l’infini. La série converge. Si $0<\beta\le1$, la borne inférieure diverge vers $+\infty$, ce qui entraîne la divergence de $\sum u_n$. Le seuil est donc $\beta>1$.
