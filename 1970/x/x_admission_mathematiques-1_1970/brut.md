# École polytechnique — Première composition de mathématiques 1970 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## I — Nœuds réels distincts

### Question I.1 — Valeurs aux nœuds et interpolation

Les $m+1$ nœuds $a_0,\ldots,a_m$ sont deux à deux distincts. Avec $P(T)=\prod_{\ell=0}^m(T-a_\ell)$, on a $Q_i(T)=\prod_{\ell\ne i}(T-a_\ell)$. Ainsi $Q_i(a_j)=0$ pour $j\ne i$. En dérivant $P(T)=(T-a_i)Q_i(T)$ puis en évaluant en $a_i$, il vient
$$Q_i(a_i)=P'(a_i)=\prod_{\ell\ne i}(a_i-a_\ell)\ne0.$$
Si $\sum_i c_i Q_i$ est le polynôme nul, l'évaluation en $a_j$ donne $c_jP'(a_j)=0$. Chaque $c_j$ est nul, ce qui prouve l’indépendance.
Pour tout réel $X$ et tout $k\in\{0,\ldots,m\}$, les deux expressions
$$(T-X)^k\quad\text{et}\quad \sum_{i=0}^m(a_i-X)^k\frac{Q_i(T)}{P'(a_i)}$$
sont des polynômes en $T$ de degré au plus $m$. Ils prennent la même valeur en chacun des $m+1$ nœuds. Leur différence est identiquement nulle. L’égalité vaut pour tout $X$, donc comme identité de polynômes en $T,X$.

### Question I.2 — Sommes de puissances

Dans l’identité de I.1 avec $k=h$, le coefficient de $T^m$ vaut $0$ à gauche pour $0\le h<m$, et $1$ pour $h=m$. À droite, chaque $Q_i$ est unitaire de degré $m$. Par conséquent
$$\sum_{i=0}^m\frac{(a_i-X)^h}{P'(a_i)}
=\begin{cases}0&0\le h<m,\\1&h=m.\end{cases}$$
En prenant $X=0$, on obtient successivement $\sum_i 1/P'(a_i)=0$, $\sum_i a_i^k/P'(a_i)=0$ pour $1\le k\le m-1$, et $\sum_i a_i^m/P'(a_i)=1$.

### Question I.3.a — Annulation à l’extérieur des nœuds

Posons $t_+=\max(t,0)$ et $f(x)=\sum_{i=0}^m (a_i-x)_+^{m-1}/P'(a_i)$. Si $x\ge\max_i a_i$, tous les termes sont nuls puisque $m-1\ge1$. Si $x\le\min_i a_i$, on peut enlever chacune des parties positives. Il reste exactement la somme de I.2, avec $h=m-1$ et $X=x$, qui est nulle. Le support de $f$ est donc contenu dans $[\min_i a_i,\max_i a_i]$.

### Question I.3.b — Régularité aux nœuds

Soit $d=m-1\ge1$. Pour $0\le r\le d-1$, la dérivée d’ordre $r$ de $(a-x)_+^d$ est
$$(-1)^r\frac{d!}{(d-r)!}(a-x)_+^{d-r}.$$
On vérifie la formule sur chaque demi-droite. Au nœud, les deux limites valent zéro car $d-r\ge1$ et, pour chaque dérivation jusqu’à cet ordre, les dérivées unilatérales de l’expression précédente coïncident. Les termes sont donc de classe $C^{m-2}$ et leur somme finie $f$ l’est également. Lorsque $m=2$, il s’agit simplement de continuité.

### Question I.3.c — Intégrale

Fixons $A\le\min_i a_i$. D’après I.3.a, on peut intégrer depuis $A$. Chaque terme s’annule à droite de $a_i$, donc
$$\int_{\mathbb R} f(x)\,dx
=\frac1m\sum_{i=0}^m\frac{(a_i-A)^m}{P'(a_i)}
=\boxed{\frac1m}$$
par I.2 avec $h=m$. La compacité du support et la continuité assurent l’existence de l’intégrale.

## II — Nœuds entiers et translatées

### Question II.1 — Translation et indépendance

Ici $a_i=i+j$ et $P_j(T)=\prod_{\ell=0}^m(T-j-\ell)$. On a
$$P'_j(j+i)=\prod_{\ell\ne i}(i-\ell)=(-1)^{m-i}i!(m-i)!.$$
Ces poids ne dépendent pas de $j$. Par la définition de $f_j$,
$$f_j(x)=f_0(x-j)=f_{j+1}(x+1),\qquad \operatorname{supp}f_j\subset[j,j+m].$$
Sur $j+m-1<x<j+m$, seul le terme $i=m$ est présent, et $f_j(x)=(j+m-x)^{m-1}/m!>0$. Dans une relation linéaire finie non triviale, soit $J$ le plus grand indice dont le coefficient $c_J$ est non nul. Sur $(J+m-1,J+m)$, toutes les translatées d’indice inférieur sont nulles. La relation imposerait $c_Jf_J=0$ sur cet intervalle, une contradiction. La famille indexée par $\mathbb Z$ est libre.

### Question II.2 — Étude et graphe pour $m=3$

Pour $m=3$, les quatre poids $1/P'_0(i)$ sont $-1/6,1/2,-1/2,1/6$. En retenant les puissances tronquées actives sur chaque intervalle, il vient
$$f_0(x)=\begin{cases}
0&x\le0,\\
x^2/6&0\le x\le1,\\
(-2x^2+6x-3)/6&1\le x\le2,\\
(3-x)^2/6&2\le x\le3,\\
0&x\ge3 .
\end{cases}$$
Les formules coïncident aux raccords. Le graphe est symétrique par rapport à $x=3/2$. La dérivée vaut successivement $x/3$, $1-2x/3$ et $(x-3)/3$ sur les trois intervalles intérieurs, et zéro sur les deux demi-droites extérieures. La fonction croît strictement de $0$ à $3/2$, décroît strictement de $3/2$ à $3$, et vaut $1/6$ aux deux nœuds intérieurs. Son maximum vaut $1/4$. Le graphe de $f_j$ est le translaté de celui de $f_0$ par le vecteur $(j,0)$.

![Figure 1 — Graphe de la fonction étudiée pour trois intervalles unitaires. Les points indiquent les raccords et le maximum.](figures/spline-quadratique.svg)

### Question II.3 — Convergence de la série pondérée

Pour $x$ fixé, seuls les entiers $n\ge0$ appartenant à $[x-m,x]$ peuvent contribuer à $\sum_{n\ge0}c_nf_n(x)$. Au plus $m+1$ termes sont concernés, si bien que la suite des sommes partielles est stationnaire en chaque point. La série converge simplement pour toute suite réelle $(c_n)$.
Posons $M=\|f_0\|_\infty$, fini par continuité et support compact, strictement positif d’après II.1. Si $c_n\to0$, pour $q\ge p$ et pour tout $x$ on a
$$\left|\sum_{n=p}^q c_n f_n(x)\right|
\le (m+1)M\sup_{n\ge p}|c_n|.$$
Le membre de droite tend vers zéro. Le critère de Cauchy uniforme donne la convergence uniforme sur $\mathbb R$. Réciproquement, la convergence uniforme des sommes partielles impose que la norme uniforme de leur différence consécutive tende vers zéro. Or $\|c_n f_n\|_\infty=|c_n|M$, car $f_n$ est un translaté de $f_0$. Il faut et il suffit donc que $c_n\to0$.

### Question II.4 — Sommes bilatérales et périodicité

Posons $s_n=\sum_{j=-n}^n f_j$. Pour $x$ fixé, seuls les indices de $\mathbb Z\cap[x-m,x]$ peuvent intervenir. La somme est donc stationnaire à partir d’un certain rang. Pour $x$ dans un intervalle borné $[A,B]$, tous ces indices appartiennent à $[A-m,B]$. Un même rang suffit pour chaque $x\in[A,B]$, si bien que la convergence est uniforme sur tout intervalle borné.
Elle ne l’est pas sur $\mathbb R$. En effet $s_{n+1}-s_n=f_{n+1}+f_{-n-1}$. Pour $2n+2>m$, leurs supports sont disjoints, et la norme uniforme de cette différence vaut $M>0$. Elle devrait tendre vers zéro si $(s_n)$ convergeait uniformément.
La limite est $s(x)=\sum_{j\in\mathbb Z}f_j(x)$, somme finie pour tout $x$. Comme $f_j(x+1)=f_{j-1}(x)$, un changement d’indice donne $s(x+1)=s(x)$. Le nombre $1$ est donc une période.

### Question II.5 — Somme constante

La somme des translatées est localement finie et chaque terme est $C^{m-2}$ d’après I.3.b. Il en résulte que $s\in C^{m-2}(\mathbb R)$. Posons $d=m-1$. Sur $(0,1)$, chaque terme actif est un polynôme de degré au plus $d$, puisque tous les nœuds sont entiers. Ainsi $s$ y coïncide avec un certain polynôme $G$ de degré au plus $d$. La continuité et la périodicité des dérivées de $s$ donnent
$$G^{(r)}(0)=G^{(r)}(1)\qquad(0\le r\le d-1).$$
Si $G$ avait un degré $e\ge1$, prendre $r=e-1$ imposerait à un polynôme affine de pente non nulle de prendre la même valeur en $0$ et en $1$. Ainsi $G$ est constant. La continuité et la périodicité étendent cette constante à toute la droite.
Enfin, seuls un nombre fini d’indices ont un support qui rencontre $[0,1]$. Par le changement de variable $u=x-j$,
$$\int_0^1s(x)\,dx
=\sum_{j\in\mathbb Z}\int_{-j}^{\,1-j}f_0(u)\,du
=\int_{\mathbb R} f_0(u)\,du=\frac1m.$$
Les intervalles intégrés recouvrent la droite et leurs intérieurs sont disjoints. Comme $[0,1]$ a longueur un, $\boxed{s(x)=1/m}$ pour tout réel $x$.
