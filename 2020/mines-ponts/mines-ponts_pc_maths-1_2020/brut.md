# Mines-Ponts PC — Maths 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème caractérise les sous-espaces vectoriels nilpotents de dimension maximale. Le théorème A, admis, donne la borne $\dim V\le n(n-1)/2$ pour $n=\dim E>0$. Il s’agit de prouver que, dans le cas d’égalité, une **même base réelle** représente tous les éléments de $V$ par des matrices triangulaires supérieures strictes.

Les deux premières parties étudient les chaînes d’un endomorphisme nilpotent et les endomorphismes d’image contenue dans une droite. La troisième établit deux lemmes ; la quatrième les utilise pour construire la base par récurrence. On note $\nu(u)$ le nilindice de $u$ et $\mathbb R x$ la droite engendrée par un vecteur non nul $x$.

## Partie I — Généralités sur les endomorphismes nilpotents

### Q1
#### Solution

Sur $\mathbb C$, le polynôme caractéristique de $M$ est scindé, donc $M$ est semblable à une matrice triangulaire supérieure $T$. Pour un entier $r\ge 1$ tel que $M^r=0$, on a aussi $T^r=0$. Or le coefficient diagonal d’indice $i$ de $T^r$ est $T_{ii}^r$. Ainsi tous les $T_{ii}$ sont nuls.

Pour tout $k\ge 1$, la diagonale de $T^k$ est donc nulle. Par invariance de la trace par similitude,

$$\boxed{\operatorname{tr}(u^k)=0\qquad(k\ge 1).}$$

### Q2
#### Solution

La représentation matricielle dans $\mathcal B$ est un isomorphisme de $\mathcal L(E)$ sur $\mathcal M_n(\mathbb R)$. L’image réciproque de $T_n^{++}(\mathbb R)$ est donc un sous-espace vectoriel $N_{\mathcal B}$ de dimension

$$\boxed{\dim N_{\mathcal B}=\frac{n(n-1)}2.}$$

Le décalage $d$ défini par $d(e_1)=0$ et $d(e_i)=e_{i-1}$ pour $2\le i\le n$ appartient à $N_{\mathcal B}$. Sa puissance $n$ annule toute la base, tandis que $d^{n-1}(e_n)=e_1\ne 0$. Ainsi **$\nu(d)=n$**.

### Q3
#### Solution

Dans une relation non triviale entre les $u^i(x)$, pour $0\le i<p$, soit $r$ le plus petit indice dont le coefficient $c_r$ est non nul. En appliquant $u^{p-1-r}$, il reste $c_r u^{p-1}(x)=0$, ce qui est impossible. **La première chaîne est libre.**

Pour les deux chaînes, attribuons à $u^i(x)$ la hauteur $p-i$, et à $u^j(y)$ la hauteur $q-j$. Dans une relation non triviale, soit $h$ la plus grande hauteur d’un terme à coefficient non nul. L’application de $u^{h-1}$ annule les termes de hauteur strictement inférieure. Chaque chaîne fournit au plus un terme de hauteur $h$ ; celui-ci devient son vecteur terminal, avec son coefficient initial. On obtient ainsi une relation non triviale entre $u^{p-1}(x)$ et $u^{q-1}(y)$. Si ces deux vecteurs sont indépendants, c’est impossible : **la famille réunissant les deux chaînes est libre**.

### Q4
#### Solution

Par minimalité de $p$, il existe $a\in E$ tel que $w=u^{p-1}(a)\ne 0$. Sa chaîne est libre d’après Q3, donc **$p\le n$**.

Supposons $p\ge n-1$ et $p\ge 2$. L’image de $u^{p-1}$ est contenue dans $\operatorname{Im}u\cap\ker u$, car $u^p=0$. Si cette intersection contenait un vecteur $z$ indépendant de $w$, on pourrait écrire $z=u(b)$ avec $u^2(b)=0$. Les chaînes issues de $a$ et $b$, de longueurs $p$ et $2$, auraient des vecteurs terminaux indépendants. Q3 donnerait $p+2$ vecteurs libres, alors que $p+2>n$. L’intersection est donc la droite $\mathbb R w$, déjà contenue dans l’image de $u^{p-1}$. Ainsi

$$\boxed{\operatorname{Im}u^{p-1}=\operatorname{Im}u\cap\ker u,}$$

et **cet espace est de dimension $1$**.

## Partie II — Endomorphismes de rang 1 d’un espace euclidien

### Q5
#### Solution

Une forme linéaire est déterminée par ses valeurs, arbitraires, sur une base de $E$. Ainsi $\dim\mathcal L(E,\mathbb R)=\dim E$. La bilinéarité du produit scalaire assure la linéarité de l’application $a\mapsto\varphi_a$, où $\varphi_a(z)=(a\mid z)$. Si $\varphi_a=0$, l’évaluation en $a$ donne $\|a\|^2=0$, donc $a=0$. Par égalité des dimensions, **$a\mapsto\varphi_a$ est un isomorphisme de $E$ sur $\mathcal L(E,\mathbb R)$**.

### Q6
#### Solution

Fixons $x\ne 0$ et posons $\Phi_x(a)=a\otimes x$, avec $(a\otimes x)(z)=(a\mid z)x$. Cette application est linéaire et son image est contenue dans l’espace $F_x$ des endomorphismes d’image incluse dans $\mathbb R x$. Si $\Phi_x(a)=0$, alors $\varphi_a=0$ car $x\ne 0$ ; ainsi $a=0$.

Pour $w\in F_x$, il existe pour chaque $z$ un unique scalaire $f(z)$ tel que $w(z)=f(z)x$. L’unicité de ce coefficient et la linéarité de $w$ rendent $f$ linéaire. D’après Q5, $f=\varphi_a$ pour un certain $a$, donc $w=\Phi_x(a)$. **$\Phi_x$ est un isomorphisme de $E$ sur $F_x$.**

### Q7
#### Solution

Dans une base de premier vecteur $x$, seule la première ligne de la matrice de $a\otimes x$ peut être non nulle. Son premier coefficient vaut $(a\mid x)$ puisque $(a\otimes x)(x)=(a\mid x)x$. Ainsi

$$\boxed{\operatorname{tr}(a\otimes x)=(a\mid x).}$$

La formule reste vraie pour $x=0$, les deux membres étant alors nuls.

## Partie III — Deux lemmes

Ici $V$ est un sous-espace nilpotent non nul. Son nilindice générique est $p=\max_{w\in V}\nu(w)\ge 2$. On note $V^\bullet$ la réunion des images des $w^{p-1}$ pour $w\in V$, et $K(V)$ le sous-espace engendré par cette réunion.

### Q8
#### Solution

Dans le produit de $k$ facteurs $u+tv$, développons par distributivité sans changer l’ordre des facteurs. Notons $f_i^{(k)}$ la somme des produits ayant exactement $i$ facteurs $v$ et $k-i$ facteurs $u$, sur tous les choix de leurs positions. Alors

$$(u+tv)^k=\sum_{i=0}^k t^i f_i^{(k)}.$$

Dans une base, deux tels développements ont, entrée par entrée, des polynômes égaux sur $\mathbb R$, donc de mêmes coefficients. Cela prouve **l’unicité**. En distinguant le produit sans $v$ et les positions possibles d’un unique $v$, on obtient

$$\boxed{f_0^{(k)}=u^k,}$$

$$\boxed{f_1^{(k)}=\sum_{i=0}^{k-1}u^i v u^{k-1-i}.}$$

### Q9
#### Solution

Pour tout réel $t$, l’endomorphisme $u+tv$ appartient à $V$, donc $(u+tv)^p=0$. Par unicité en Q8, le coefficient de $t$ est nul :

$$\boxed{\sum_{i=0}^{p-1}u^i v u^{p-1-i}=0.}$$

### Q10
#### Solution

Pour $0\le i\le k$, la cyclicité de la trace donne $\operatorname{tr}(u^i v u^{k-i})=\operatorname{tr}(u^k v)$. Ainsi

$$\boxed{\operatorname{tr}\bigl(f_1^{(k+1)}\bigr)=(k+1)\operatorname{tr}(u^k v).}$$

Par Q1, le polynôme $t\mapsto\operatorname{tr}((u+tv)^{k+1})$ est nul. Son coefficient linéaire, égal par linéarité de la trace au membre de gauche, est donc nul. On obtient le **lemme C** :

$$\boxed{\operatorname{tr}(u^k v)=0\qquad(k\ge 0).}$$

### Q11
#### Solution

Pour $a\in K(V)^\perp$ et $y\in E$, le polynôme $t\mapsto(a\mid (u+tv)^{p-1}(y))$ est nul : le vecteur testé appartient à $V^\bullet$ pour tout $t$. Son coefficient linéaire est donc nul. Ainsi $f_1^{(p-1)}(y)$ est orthogonal à tout $K(V)^\perp$, d’où

$$\boxed{f_1^{(p-1)}(y)\in K(V).}$$

En séparant le terme d’indice zéro dans Q9, on trouve

$$v u^{p-1}+u f_1^{(p-1)}=0.$$

Pour $x=u^{p-1}(y)$, cela donne $v(x)=-u(f_1^{(p-1)}(y))$. Ainsi **$v(x)\in u(K(V))$ pour tout $x\in\operatorname{Im}u^{p-1}$**.

### Q12
#### Solution

Notons $K=K(V)$. Comme $x\in\operatorname{Im}u^{p-1}$, on a $u(x)=0$. Par Q11, $Vx\subset u(K)$ ; l’hypothèse donne donc $K\subset\mathbb R x+u(K)$.

Pour $y\in K$, l’écriture demandée au rang $0$ s’obtient avec $\lambda_0=0$ et $y_0=y$. Au rang $1$, elle découle de la dernière inclusion. Si $y=\lambda_k x+u^k(y_k)$ avec $y_k\in K$ et $k\ge 1$, écrivons $y_k=\mu x+u(z)$ avec $z\in K$. Puisque $u^k(x)=0$, on trouve $y=\lambda_k x+u^{k+1}(z)$. L’écriture est donc établie pour tout $k$.

Au rang $p$, il reste $y=\lambda_p x$. Ainsi $K\subset\mathbb R x$, et même $K=\mathbb R x$ puisque $x\in K$. Q11 donne désormais $Vx\subset u(\mathbb R x)=\{0\}$. C’est le **lemme D** :

$$\boxed{v(x)=0\qquad\text{pour tout }v\in V.}$$

## Partie IV — Démonstration du théorème B

On se place à l’étape $n\ge 2$ de la récurrence, avec $\dim V=n(n-1)/2$. Pour $x\ne 0$, on pose $H=(\mathbb R x)^\perp$ et on note $\pi$ la projection orthogonale sur $H$. Pour $u\in W$, on écrit $\bar u=\pi\circ u|_H$ et on désigne par $\bar V$ l’espace des endomorphismes ainsi obtenus sur $H$.

### Q13
#### Solution

L’évaluation $v\mapsto v(x)$ de $V$ dans $E$ est linéaire ; son image est $Vx$ et son noyau est $W$. L’application $u\mapsto\bar u$ de $W$ dans $\mathcal L(H)$ est linéaire ; son image est $\bar V$ et son noyau est $Z$. **Les quatre ensembles sont donc des sous-espaces** de leurs espaces respectifs, $Z$ étant en particulier contenu dans $W\subset V$.

### Q14
#### Solution

Le théorème du rang appliqué aux deux applications de Q13 donne $\dim V=\dim(Vx)+\dim W$, puis $\dim W=\dim Z+\dim\bar V$. Ainsi

$$\boxed{\dim V=\dim(Vx)+\dim Z+\dim\bar V.}$$

### Q15
#### Solution

Pour $w\in Z$, on a $w(x)=0$ et $w(H)\subset\ker\pi=\mathbb R x$. Comme $E=\mathbb R x\oplus H$, l’image de $w$ est contenue dans $\mathbb R x$. On peut donc prendre $L=\Phi_x^{-1}(Z)$ avec l’isomorphisme de Q6. C’est un sous-espace de $E$ et sa restriction par $\Phi_x$ sur $Z$ est bijective, d’où

$$\boxed{Z=\{a\otimes x:a\in L\},\qquad \dim L=\dim Z.}$$

Pour $a\in L$, l’endomorphisme $a\otimes x$ appartient à $W$, donc $(a\mid x)x=0$. Comme $x\ne 0$, on obtient **$x\in L^\perp$**.

### Q16
#### Solution

Soient $u\in V$, $a\in L$ et $k\ge 0$. Le composé $u^k(a\otimes x)$ est $a\otimes u^k(x)$. Par Q7, sa trace est $(a\mid u^k(x))$. Or $a\otimes x\in V$, donc cette trace est nulle par le lemme C. Par conséquent,

$$\boxed{u^k(x)\in L^\perp\qquad(u\in V,\ k\ge 0).}$$

Le cas $k=1$ donne $Vx\subset L^\perp$.

### Q17
#### Solution

Si $v(x)=\lambda x$ avec $\lambda\ne 0$, alors $v^r(x)=\lambda^r x\ne 0$ pour tout $r\ge 1$, ce qui contredit la nilpotence de $v$. Aucun multiple non nul de $x$ n’appartient donc à $Vx$. La somme $D_x=\mathbb R x\oplus Vx$ est directe et, par Q15 et Q16, contenue dans $L^\perp$. Il vient $1+\dim(Vx)\le n-\dim L$, soit

$$\boxed{\dim(Vx)+\dim L\le n-1.}$$

### Q18
#### Solution

Pour $u\in W$, on a $u\circ\pi=u$, car tout vecteur diffère de sa projection par un multiple de $x$, annulé par $u$. Pour $z\in H$, la formule demandée est vraie au rang $0$ puisque $\pi(z)=z$. Si elle est vraie au rang $k$, alors

$$
\begin{aligned}
\bar u^{k+1}(z)&=\pi\bigl(u(\pi(u^k(z)))\bigr)\\
&=\pi(u^{k+1}(z)).
\end{aligned}
$$

Ainsi **$\bar u^k(z)=\pi(u^k(z))$ pour tout $k\ge 0$**. Une puissance nulle de $u$ fournit une puissance nulle de $\bar u$ ; par Q13, **$\bar V$ est un sous-espace vectoriel nilpotent de $\mathcal L(H)$**.

### Q19
#### Solution

Le théorème A appliqué dans $H$ donne $\dim\bar V\le (n-1)(n-2)/2$. D’après Q14 et Q15, il faut ajouter à $\dim\bar V$ la quantité $\dim(Vx)+\dim L$ pour retrouver $\dim V$. Or la somme des deux majorants, celui du théorème A et celui de Q17, vaut précisément $n(n-1)/2$. Les deux bornes sont donc atteintes :

$$\boxed{\dim\bar V=\frac{(n-1)(n-2)}2,}$$

$$\boxed{\dim D_x+\dim L=n.}$$

L’inclusion $D_x\subset L^\perp$ de Q17 est ainsi une égalité de sous-espaces de même dimension :

$$\boxed{L^\perp=\mathbb R x\oplus Vx.}$$

Par Q16, **$v^k(x)\in D_x$ pour tout $v\in V$ et tout $k\ge 0$**.

### Q20
#### Solution

Par Q18, Q19 et l’hypothèse de récurrence en dimension $n-1$, il existe une base $\mathcal C$ de $H$ telle que $\bar V\subset N_{\mathcal C}$. Les dimensions étant égales par Q2 et Q19, on a $\bar V=N_{\mathcal C}$. Q2 fournit donc dans $\bar V$ un élément $\bar u$ de nilindice $n-1$. Choisissons un antécédent $u\in W$. Par Q18, $\nu(\bar u)\le\nu(u)$, d’où

$$\boxed{p=\max_{v\in V}\nu(v)\ge n-1.}$$

Si $Vx=\{0\}$, alors $W=V$. Dans la base de $E$ formée de $x$ puis de $\mathcal C$, la matrice de chaque $v\in V$ est de la forme

$$\begin{pmatrix}0&\ell_v\\0&\operatorname{Mat}_{\mathcal C}(\bar v)\end{pmatrix}.$$

Le bloc inférieur droit est triangulaire supérieur strict, donc **cette base convient à tout $V$**.

### Q21
#### Solution

Choisissons désormais $x\in V^\bullet\setminus\{0\}$, ce qui est possible puisqu’un élément de nilindice $p$ a une puissance $p-1$ non nulle. Soit $v\in V$ tel que $v(x)\ne 0$. Si $\nu(v)<p$, l’image de $v^{p-1}$ est nulle. Sinon $\nu(v)=p$ ; comme $p\ge n-1$ et $p\ge 2$, Q4 identifie $\operatorname{Im}v^{p-1}$ à la droite $\operatorname{Im}v\cap\ker v$.

Soit $s$ le plus grand entier tel que $v^s(x)\ne 0$. On a $s\ge 1$, donc ce vecteur appartient à $\operatorname{Im}v\cap\ker v$ et en engendre la droite. Or il appartient à $D_x$ par Q19. Dans les deux cas,

$$\boxed{\operatorname{Im}v^{p-1}\subset D_x.}$$

### Q22
#### Solution

Supposons $v_0(x)\ne 0$ et fixons $v\in V$. L’équation $v(x)+t v_0(x)=0$ a au plus une solution réelle. Ainsi, sauf peut-être pour une valeur de $t$, Q21 s’applique à $v+tv_0\in V$.

Pour tout $z\in E$ et tout $a\in D_x^\perp$, le polynôme

$$t\longmapsto (a\mid(v+tv_0)^{p-1}(z))$$

s’annule donc pour une infinité de valeurs de $t$. Il est nul, en particulier en $0$. En faisant varier $a$, on obtient $v^{p-1}(z)\in(D_x^\perp)^\perp=D_x$. Comme $z$ était arbitraire,

$$\boxed{\operatorname{Im}v^{p-1}\subset D_x\qquad(v\in V).}$$

### Q23
#### Solution

S’il existait $v_0\in V$ tel que $v_0(x)\ne 0$, Q22 placerait $V^\bullet$, puis son espace engendré $K(V)$, dans $D_x=\mathbb R x\oplus Vx$. Le lemme D donnerait alors $v_0(x)=0$, contradiction. Ainsi **$Vx=\{0\}$**.

Q20 fournit la base commune cherchée. L’étape de récurrence est établie, et le cas $n=1$ est immédiat. **Le théorème B est démontré.**

## Bilan

Dans la base $\mathcal B$ obtenue, l’inclusion $V\subset N_{\mathcal B}$ est une égalité par dimension. Réciproquement, les éléments de $N_{\mathcal B}$ envoient l’espace engendré par les $j$ premiers vecteurs de la base dans celui engendré par les $j-1$ premiers ; leur puissance $n$ est donc nulle. **Les espaces cherchés sont exactement les $N_{\mathcal B}$**, de dimension $n(n-1)/2$.
