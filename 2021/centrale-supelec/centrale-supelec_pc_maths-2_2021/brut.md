# Centrale-Supélec PC — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5eb61471804a2fb96bfabc14a32d30509aa00465#diff-8d4a82435502f3185363e922f0be88ec755394338a9c1626c66245d76d2eda2e) |

## Présentation du sujet

L'épreuve comporte 39 questions, pour une durée de 4 heures, calculatrice autorisée. La partie I construit des formules de quadrature par interpolation et évalue l'erreur des trapèzes. La partie II détermine les nœuds qui maximisent le degré d'exactitude. La partie III établit un développement de l'erreur des trapèzes à l'aide des polynômes de Bernoulli. Les parties II et III sont indépendantes entre elles.

On conserve la convention de signe du sujet : $e(f)$ est **l'intégrale moins la somme de quadrature**.

## Partie I — Généralités sur les formules de quadrature

### I.A — Exemples élémentaires

### Q1
#### Solution

Les constantes sont intégrées exactement, mais $e(X)=1/2$ puisque le nœud est $0$. La formule est donc **d'ordre 0**.

L'erreur est l'aire algébrique $\int_0^1(f(x)-f(0))\,dx$. On trace l'horizontale passant par $(0,f(0))$ : la région entre cette droite et le graphe compte positivement là où le graphe est au-dessus, négativement là où il est au-dessous. Schéma dans le cas croissant :

```text
 y
 ↑                  ●  graphe de f
 │              /   │
 │          /   +   │
 │      /           │
 ●──────────────────┤  y = f(0)
 └──────────────────┴──→ x
 0                  1
```

### Q2
#### Solution

La formule donne $1$ sur le polynôme $1$ et $1/2$ sur $X$, comme l'intégrale. En revanche,
$$e(X^2)=\frac13-\frac14=\frac1{12}.$$
La formule est **d'ordre 1**. L'erreur est l'aire algébrique $\int_0^1(f(x)-f(1/2))\,dx$. Cette fois, l'horizontale de référence passe par le point du graphe d'abscisse $1/2$. Schéma dans le cas croissant :

```text
 y
 ↑                    ●  graphe de f
 │                 /  │
 │              /  +  │
 │──────────●─────────┤  y = f(1/2)
 │   −   /            │
 │    /               │
 ●                    │
 └──────────┴─────────┴──→ x
 0         1/2        1
```

### Q3
#### Solution

Par linéarité, il suffit d'imposer l'exactitude sur $1,X,X^2$. Le système obtenu est
$$\begin{aligned}
\lambda_0+\lambda_1+\lambda_2&=1,\\
\lambda_1/2+\lambda_2&=1/2,\\
\lambda_1/4+\lambda_2&=1/3.
\end{aligned}$$
La différence des deux dernières lignes donne $\lambda_1=2/3$, puis
$$\boxed{(\lambda_0,\lambda_1,\lambda_2)=\left(\frac16,\frac23,\frac16\right)}.$$
On a aussi $I_2(X^3)=1/4$, la valeur exacte. En revanche, $I_2(X^4)=5/24$ au lieu de $1/5$. **La formule est d'ordre 3, et non 2.**

### I.B — Construction de formules d'ordre quelconque

### Q4
#### Solution

L'évaluation en chaque $x_i$ est linéaire. Si $\varphi(P)=0$, le polynôme $P$, de degré au plus $n$, possède les $n+1$ racines distinctes $x_0,\ldots,x_n$ ; il est nul. L'application est injective entre deux espaces de même dimension finie $n+1$. **C'est un isomorphisme.**

### Q5
#### Solution

Si $u_i$ est le vecteur de la base canonique de $\mathbb R^{n+1}$ d'indice $i$ (indices de $0$ à $n$), l'unique solution est $L_i=\varphi^{-1}(u_i)$. Explicitement,
$$\boxed{L_i(X)=\prod_{\substack{0\le j\le n\\j\ne i}}\frac{X-x_j}{x_i-x_j}}.$$
Les dénominateurs sont non nuls et l'évaluation en $x_j$ donne bien $\delta_{ij}$.

### Q6
#### Solution

**La famille $(L_0,\ldots,L_n)$ est une base** de $\mathbb R_n[X]$ : c'est l'image de la base canonique par l'isomorphisme $\varphi^{-1}$.

En particulier, si $P=\sum_i c_iL_i$, l'évaluation en $x_j$ donne $c_j=P(x_j)$, d'où, pour tout $P\in\mathbb R_n[X]$,
$$P=\sum_{i=0}^n P(x_i)L_i.$$

### Q7
#### Solution

Les moments supposés finis assurent l'intégrabilité de tout produit d'un polynôme par $w$. Si la formule est exacte sur $\mathbb R_n[X]$, on l'applique à $L_j$ : sa somme de quadrature vaut $\lambda_j$. Ainsi, pour tout $j\in\{0,\ldots,n\}$,
$$\boxed{\lambda_j=\int_I L_j(x)w(x)\,dx}.$$
Réciproquement, avec ces valeurs, l'erreur est nulle sur chacun des $L_j$, donc, par linéarité et Q6, sur $\mathbb R_n[X]$.

### Q8
#### Solution

La formule de Q5 donne
$$\begin{aligned}
L_0(X)&=2X^2-3X+1,\\
L_1(X)&=4X-4X^2,\\
L_2(X)&=2X^2-X.
\end{aligned}$$
En intégrant sur $[0,1]$, on obtient respectivement $2/3-3/2+1$, $2-4/3$ et $2/3-1/2$. On retrouve **les coefficients $1/6,\ 2/3,\ 1/6$**.

### I.C — Noyau de Peano et évaluation de l'erreur

### Q9
#### Solution

La formule de Taylor en $a$ donne $f=P_m+R_m$, où
$$P_m(x)=\sum_{k=0}^m\frac{f^{(k)}(a)}{k!}(x-a)^k.$$
Dans le reste intégral, on peut étendre l'intégration de $[a,x]$ à $[a,b]$ en utilisant la puissance tronquée :
$$R_m(x)=\frac1{m!}\int_a^b\varphi_m(x,t)f^{(m+1)}(t)\,dt.$$
Comme $P_m\in\mathbb R_m[X]$, l'exactitude et la linéarité donnent $\boxed{e(f)=e(R_m)}$.

### Q10
#### Solution

Pour $m\ge1$, la fonction $(x,t)\mapsto\varphi_m(x,t)w(x)f^{(m+1)}(t)$ est continue sur $[a,b]^2$. Dans l'intégrale de $R_mw$, on peut donc intervertir les intégrations. Dans la somme de quadrature de $R_m$, on permute la somme finie et l'intégrale. Par Q9, il vient
$$\boxed{e(f)=\frac1{m!}\int_a^b K_m(t)f^{(m+1)}(t)\,dt},$$
où
$$K_m(t)=\int_a^b\varphi_m(x,t)w(x)\,dx-\sum_{j=0}^n\lambda_j\varphi_m(x_j,t).$$
C'est bien l'erreur appliquée à $x\mapsto\varphi_m(x,t)$.

### I.D — Exemple : méthode des trapèzes

### Q11
#### Solution

Pour $0\le t\le1$, l'intégrale de $\varphi_1(\cdot,t)$ vaut $(1-t)^2/2$ et sa demi-somme aux extrémités vaut $(1-t)/2$. Ainsi,
$$\boxed{K_1(t)=-\frac{t(1-t)}2}.$$
La formule $I_1$ étant d'ordre $1$, Q10 donne $e(g)=\int_0^1K_1(t)g''(t)\,dt$, donc $|e(g)|\le\sup_{[0,1]}|g''|\int_0^1|K_1(t)|\,dt$. Or $|K_1(t)|=t(1-t)/2$ et
$$\int_0^1|K_1(t)|\,dt=\frac12\left(\frac12-\frac13\right)=\frac1{12}.$$
D'où
$$\boxed{|e(g)|\le\frac1{12}\sup_{[0,1]}|g''|}.$$

### Q12
#### Solution

On place les points $P_i=(a_i,f(a_i))$, on les relie consécutivement par des segments et on mène les verticales d'abscisses $a_i$. **$T_n(f)$ est l'aire algébrique sous la ligne polygonale** : sur chaque maille, la hauteur moyenne est $(f(a_i)+f(a_{i+1}))/2$ et la largeur est $h$.

```text
                    ● P_{i+1}
                 /  │
              /     │
        P_i ●       │
            │       │
 ───────────┴───────┴────→ x
           a_i    a_{i+1}
```

### Q13
#### Solution

Posons $\boxed{g_i(t)=f(a_i+ht)}$ sur $[0,1]$. Par le changement de variable $x=a_i+ht$,
$$\int_{a_i}^{a_{i+1}}f(x)\,dx=h\int_0^1 g_i(t)\,dt.$$
Les deux valeurs de $g_i$ aux extrémités sont celles de $f$ en $a_i,a_{i+1}$. L'erreur locale est donc $h\,e(g_i)$ ; en sommant,
$$\boxed{e_n(f)=\frac{b-a}{n}\sum_{i=0}^{n-1}e(g_i)}.$$

### Q14
#### Solution

On a $g_i''(t)=h^2 f''(a_i+ht)$. D'après Q11 et Q13,
$$|e_n(f)|\le \frac{nh^3}{12}\sup_{[a,b]}|f''|.$$
Comme $h=(b-a)/n$, il vient
$$\boxed{|e_n(f)|\le\frac{(b-a)^3}{12n^2}\sup_{[a,b]}|f''|}.$$

## Partie II — Polynômes orthogonaux et applications

### II.A — Étude d'un produit scalaire

### Q15
#### Solution

De $(|a|-|b|)^2\ge0$ on tire $2|ab|\le a^2+b^2$. Par positivité de $w$,
$$|fgw|\le \tfrac12(f^2w+g^2w).$$
Le majorant est intégrable par définition de $E$. **Le produit $fgw$ est intégrable sur $I$.**

### Q16
#### Solution

La fonction nulle appartient à $E$. Pour $f,g\in E$ et $\alpha,\beta\in\mathbb R$, la fonction $\alpha f+\beta g$ est continue. Le développement de $(\alpha f+\beta g)^2w$ est une combinaison linéaire de $f^2w,fgw,g^2w$, intégrables d'après Q15. Ainsi **$E$ est un sous-espace vectoriel de $\mathcal C(I,\mathbb R)$.**

### Q17
#### Solution

La forme est bien définie par Q15, symétrique par commutativité du produit et bilinéaire par linéarité de l'intégrale. De plus, $\langle f,f\rangle=\int_I f^2w\ge0$. Une fonction continue positive ou nulle sur $I$ et d'intégrale nulle est nulle partout : sinon elle est minorée par un réel strictement positif sur un sous-intervalle de longueur non nulle. Ainsi $\langle f,f\rangle=0$ entraîne $f^2w=0$, puis $f=0$ puisque $w>0$. **Il s'agit d'un produit scalaire.**

### II.B — Polynômes orthogonaux associés à un poids

### Q18
#### Solution

Les polynômes $p_0,\ldots,p_{n-1}$, de degrés échelonnés, forment une base de $\mathbb R_{n-1}[X]$. Ainsi $p_n$ est orthogonal à cet espace.

Toutes les racines intérieures de $p_nq$ ont une multiplicité paire : le facteur $q$ ajoute une unité précisément aux multiplicités impaires. Le produit $p_nq$ est donc de signe constant sur l'intérieur de $I$, sans être identiquement nul. Puisque $w>0$, on a $\langle p_n,q\rangle\ne0$. Il s'ensuit que $\deg q\ge n$. Or $\deg q$ compte les racines intérieures distinctes de multiplicité impaire et ne peut dépasser $\deg p_n=n$. **Il y a donc $n$ racines distinctes dans l'intérieur de $I$, toutes simples.**

### II.C — Applications : méthodes de quadrature de Gauss

### Q19
#### Solution

Soit $\omega(X)=\prod_{i=0}^n(X-x_i)$. La somme de quadrature de $\omega^2$ est nulle, alors que $\int_I\omega^2w>0$. La formule échoue donc sur un polynôme de degré $2n+2$. Ainsi $\boxed{m\le2n+1}$.

### Q20
#### Solution

Si $m=2n+1$, pour tout $S\in\mathbb R_n[X]$, l'exactitude sur $\omega S$ et l'annulation aux nœuds donnent $\langle\omega,S\rangle=0$. Les polynômes unitaires $\omega$ et $p_{n+1}$ sont donc tous deux orthogonaux à $\mathbb R_n[X]$. Leur différence appartient à cet espace et est orthogonale à elle-même ; elle est nulle. Les nœuds sont donc les racines de $p_{n+1}$.

Réciproquement, ces racines sont distinctes et intérieures à $I$ par Q18. Si on les prend pour nœuds, divisons tout $P\in\mathbb R_{2n+1}[X]$ par $p_{n+1}$ :
$$P=S p_{n+1}+R,\qquad S,R\in\mathbb R_n[X].$$
Le premier terme a intégrale pondérée nulle par orthogonalité et somme de quadrature nulle par le choix des nœuds. La formule est exacte sur $R$ par Q7. Elle est donc exacte sur $P$, d'où, par Q19,
$$\boxed{m=2n+1\ \Longleftrightarrow\ \{x_0,\ldots,x_n\}\text{ est l'ensemble des racines de }p_{n+1}}.$$

### II.D — Exemple 1

### Q21
#### Solution

Sur $[-1,1]$ avec $w=1$, un polynôme pair est orthogonal à tout polynôme impair. On prend donc $p_0=1$ et $p_1=X$. Pour rendre $X^2+c$ orthogonal à $1$, il faut $2/3+2c=0$. Pour rendre $X^3+dX$ orthogonal à $X$, il faut $2/5+2d/3=0$. Les autres orthogonalités découlent de la parité. Par unicité de la famille unitaire,
$$\boxed{(p_0,p_1,p_2,p_3)=\left(1,X,X^2-\frac13,X^3-\frac35X\right)}.$$

### Q22
#### Solution

Pour trois nœuds, l'ordre maximal est 5. Par Q20 on choisit les racines de $p_3$, soit $-r,0,r$ avec $r=\sqrt{3/5}$. L'exactitude sur $X$ impose $\lambda_0=\lambda_2$. Sur $X^2$, elle impose $2r^2\lambda_0=2/3$, soit $\lambda_0=5/9$. Sur $1$, la somme des coefficients doit valoir $2$, d'où $\lambda_1=8/9$. La formule demandée, où $r=\sqrt{3/5}$, est
$$\boxed{I_2(f)=\frac59 f(-r)+\frac89 f(0)+\frac59 f(r)}.$$

### II.E — Exemple 2

### Q23
#### Solution

Sur $]-1,1[$, on a $|x|^k w(x)\le w(x)$. Une primitive de $w$ est $\arcsin$, dont les limites aux bornes sont finies ; en particulier $\int_{-1}^1 w(x)\,dx=\pi$. **Tous les moments demandés sont absolument convergents.**

### Q24
#### Solution

Posons $\theta=\arccos x$. On a $Q_0(x)=1$ et $Q_1(x)=x$. L'identité
$$\cos((n+2)\theta)+\cos(n\theta)=2\cos\theta\cos((n+1)\theta)$$
donne
$$\boxed{Q_{n+2}(x)=2xQ_{n+1}(x)-Q_n(x)}.$$

### Q25
#### Solution

La récurrence de Q24 et les deux valeurs initiales montrent que les $Q_n$ sont polynomiales. Si $Q_n$ et $Q_{n+1}$ ont pour degrés $n$ et $n+1$, le terme $2XQ_{n+1}$ est de degré $n+2$, et $-Q_n$ n'en modifie pas le coefficient dominant. Par récurrence, **$\deg Q_n=n$**. Les coefficients dominants vérifient $c_{n+2}=2c_{n+1}$, avec $c_0=1$ (à part) et $c_1=1$. D'où, pour tout $n\ge1$,
$$\boxed{c_n=2^{n-1}}.$$

### Q26
#### Solution

Le changement de variable $x=\cos\theta$ donne
$$\langle Q_i,Q_j\rangle=\int_0^\pi \cos(i\theta)\cos(j\theta)\,d\theta.$$
Si $i\ne j$, la linéarisation du produit donne des cosinus de fréquences entières non nulles $i-j$ et $i+j$, dont les intégrales sont nulles. Les $Q_n$ sont donc orthogonaux. En les divisant par leurs coefficients dominants et en utilisant l'unicité de la suite unitaire, on obtient $p_0=Q_0$ et, pour tout $n\ge1$,
$$\boxed{p_n=2^{1-n}Q_n}.$$

### Q27
#### Solution

Par Q20 il faut les racines de $Q_{n+1}$. Les angles $\theta\in]0,\pi[$ annulant $\cos((n+1)\theta)$ sont les $(2k+1)\pi/(2n+2)$ pour $0\le k\le n$. Le cosinus étant décroissant sur cet intervalle, on inverse l'ordre des angles pour obtenir les nœuds **par ordre croissant**, pour $0\le j\le n$ :
$$\boxed{x_j=-\cos\left(\frac{(2j+1)\pi}{2(n+1)}\right)}.$$

## Partie III — Accélération de la méthode des trapèzes

### III.A — Nombres $b_m$ et polynômes $B_m$

### Q28
#### Solution

Fixons $r\in]0,R[$. La suite $(\alpha_n r^n)$ tend vers zéro, donc ses modules sont majorés par un réel $M\ge1$. Pour $n\ge1$,
$$|\alpha_n|\le Mr^{-n}\le(M/r)^n.$$
Comme $|\alpha_0|=1$, **$q=M/r>0$ convient pour tout $n\in\mathbb N$.**

### Q29
#### Solution

Le produit de Cauchy des séries de $S$ et de $1/S$ vaut $1$. L'identification des coefficients donne $\beta_0=1$, puis, pour tout $n\ge1$,
$$\boxed{\beta_n=-\alpha_n-\sum_{k=1}^{n-1}\alpha_k\beta_{n-k}}.$$
La majoration est vraie au rang zéro. Si elle l'est jusqu'au rang $n-1$, la récurrence donne
$$\begin{aligned}
|\beta_n|&\le\sum_{k=1}^n q^k(2q)^{n-k}\\
&=(2q)^n\sum_{k=1}^n 2^{-k}\\
&\le(2q)^n .
\end{aligned}$$
Ainsi **$|\beta_n|\le(2q)^n$ pour tout $n$.**

### Q30
#### Solution

Définissons les $\beta_n$ par la récurrence de Q29 avec $\beta_0=1$. La même preuve de majoration s'applique, donc $\sum\beta_nz^n$ converge absolument pour $|z|<1/(2q)$. Sur le disque de rayon $\min(R,1/(2q))$, son produit avec $S$ vaut $1$ par produit de Cauchy et par construction des coefficients. **Sa somme est donc $1/S$ sur ce disque.**

### Q31
#### Solution

La série entière $\sum_{k\ge0}z^k/(k+1)!$ a un rayon infini, un terme constant égal à $1$, et sa somme est $(e^z-1)/z$ lorsque $z\ne0$. Par Q30, son inverse possède un développement $\sum_{n\ge0}\beta_nz^n$ sur un disque de rayon $r>0$. Ainsi, en posant $b_n=n!\beta_n$, on a pour $0<|z|<r$
$$\boxed{\frac{z}{e^z-1}=\sum_{n=0}^\infty\frac{b_n}{n!}z^n}.$$
La fonction se prolonge par continuité en $0$, et l'unicité des coefficients d'une série entière assure celle de la suite $(b_n)$.

### Q32
#### Solution

Multiplions la série de Q31 par $e^z-1$. Le produit vaut $z$. Pour $n\ge1$, son coefficient d'indice $n$ vaut
$$\sum_{p=0}^{n-1}\frac{b_p}{p!(n-p)!}.$$
Il vaut $1$ pour $n=1$, d'où $b_0=1$. Pour $n\ge2$, il est nul. En multipliant par $n!$, on obtient, pour tout $n\ge2$,
$$\boxed{\sum_{p=0}^{n-1}\binom np b_p=0}.$$

### Q33
#### Solution

Les relations de Q32 pour $n=2,3,4,5$ donnent successivement
$$\begin{aligned}
2b_1&=-1,\\
3b_2&=-(1+3b_1),\\
4b_3&=-(1+4b_1+6b_2),\\
5b_4&=-(1+5b_1+10b_2+10b_3).
\end{aligned}$$
Ainsi
$$\boxed{(b_1,b_2,b_3,b_4)=\left(-\frac12,\frac16,0,-\frac1{30}\right)}.$$

### Q34
#### Solution

Notons $F$ la somme de la série de Q31. Pour $z\ne0$ assez petit, $F(-z)=e^z F(z)=F(z)+z$. Cette identité se prolonge en zéro. La fonction $z\mapsto F(z)+z/2$ est donc paire. Ses coefficients de degrés impairs sont nuls et, à partir du degré 3, ce sont ceux de $F$. Ainsi, pour tout $p\ge1$,
$$\boxed{b_{2p+1}=0}.$$

### Q35
#### Solution

En substituant les valeurs précédentes dans la définition binomiale, on trouve
$$\begin{aligned}
B_0(X)&=1,\\
B_1(X)&=X-\tfrac12,\\
B_2(X)&=X^2-X+\tfrac16,\\
B_3(X)&=X^3-\tfrac32X^2+\tfrac12X.
\end{aligned}$$

### Q36
#### Solution

Pour $m\ge2$, la différence $B_m(1)-b_m$ est la somme de Q32 à l'indice $m$. Donc $\boxed{B_m(1)=b_m}$.

Pour $m\ge1$, en dérivant et en utilisant $(m-k)\binom mk=m\binom{m-1}k$, on obtient
$$B_m'(X)=m\sum_{k=0}^{m-1}\binom{m-1}k b_k X^{m-1-k}.$$
Ainsi $\boxed{B_m'=m B_{m-1}}$.

### III.B — Développement asymptotique de l'erreur dans la méthode des trapèzes

### Q37
#### Solution

Notons $\{x\}=x-\lfloor x\rfloor$. Sur la maille $[k,k+1]$, on peut remplacer $B_1(\{x\})$ dans l'intégrale par $x-k-1/2$ : ces expressions coïncident sauf à l'extrémité droite. Une intégration par parties donne
$$\int_k^{k+1}B_1(\{x\})g'(x)\,dx
=\frac{g(k+1)+g(k)}2-\int_k^{k+1}g(x)\,dx.$$
En sommant, il vient
$$\boxed{\int_0^n g(x)\,dx=\sum_{k=0}^{n-1}\frac{g(k)+g(k+1)}2-\int_0^n B_1(\{x\})g'(x)\,dx}.$$

### Q38
#### Solution

Posons $U_n(g)=\sum_{k=0}^{n-1}(g(k)+g(k+1))/2$, $D_r=g^{(r)}(n)-g^{(r)}(0)$ et
$$J_r=\int_0^n B_r(\{x\})g^{(r)}(x)\,dx.$$
Pour $p\ge2$, une primitive de $B_{p-1}(x-k)$ sur chaque maille est $B_p(x-k)/p$. Comme $B_p(1)=B_p(0)=b_p$, les termes de bord des intégrations par parties se télescopent, ce qui donne
$$J_{p-1}=\frac{b_p}{p}D_{p-1}-\frac1p J_p.$$
Partant de $\int_0^n g=U_n(g)-J_1$, on procède par récurrence sur $m\ge2$ : au rang $m-1$, le reste vaut $\frac{(-1)^{m-1}}{(m-1)!}J_{m-1}$ (c'est $-J_1$ pour $m=2$).

La relation précédente, prise pour $p=m$, remplace ce reste par
$$\frac{(-1)^{m-1}b_m}{m!}D_{m-1}+\frac{(-1)^m}{m!}J_m,$$
d'où le rang $m$ :
$$\boxed{\int_0^n g(x)\,dx=U_n(g)+\sum_{p=2}^m\frac{(-1)^{p-1}b_p}{p!}D_{p-1}+\frac{(-1)^m}{m!}J_m}.$$

### Q39
#### Solution

Posons $\ell=b-a$, $h=\ell/n$ et $g(u)=f(a+hu)$. On a $g^{(r)}(u)=h^r f^{(r)}(a+hu)$.

Multiplions la formule de Q38 au rang $2m$ par $h$. Le terme des trapèzes devient $T_n(f)$ et, dans la somme, les indices impairs $p\ge3$ disparaissent par Q34.

Pour $p=2q$, le signe $(-1)^{p-1}$ vaut $-1$ et l'on a $D_{2q-1}=h^{2q-1}\bigl(f^{(2q-1)}(b)-f^{(2q-1)}(a)\bigr)$ ; multipliée par $h$, cette différence fait apparaître $h^{2q}=\ell^{2q}/n^{2q}$. On obtient
$$\boxed{\int_a^b f(x)\,dx=T_n(f)-\sum_{p=1}^m\frac{\gamma_{2p}}{n^{2p}}+\rho_{2m}(n)},$$
avec
$$\gamma_{2p}=\frac{\ell^{2p}b_{2p}}{(2p)!}\bigl(f^{(2p-1)}(b)-f^{(2p-1)}(a)\bigr).$$
Après retour à la variable $x=a+hu$, le reste s'écrit
$$\rho_{2m}(n)=\frac{h^{2m}}{(2m)!}\int_a^b B_{2m}\left(\left\{\frac{x-a}{h}\right\}\right) f^{(2m)}(x)\,dx.$$
On peut donc prendre, dans la borne $|\rho_{2m}(n)|\le C_{2m}/n^{2m}$,
$$\boxed{C_{2m}=\frac{\ell^{2m+1}}{(2m)!}\max_{[0,1]}|B_{2m}|\ \max_{[a,b]}|f^{(2m)}|}.$$

**Cette constante est indépendante de $n$, mais elle ne peut être indépendante de $f$ comme le demande le texte.** En effet, pour $n=1$ et $f(x)=A\cos(2\pi(x-a)/\ell)$, l'intégrale et toutes les différences de dérivées aux bornes sont nulles, alors que $T_1(f)=A\ell$. Il faut donc $\rho_{2m}(1)=-A\ell$, sans borne uniforme en $A$.

Pour $f$ fixée, en appliquant le résultat au rang $2(m+1)$, le terme en $\gamma_{2m+2}$ et le reste sont tous deux en $O(n^{-2m-2})$. On en déduit bien
$$\boxed{T_n(f)=\int_a^b f(x)\,dx+\sum_{p=1}^m\frac{\gamma_{2p}}{n^{2p}}+O(n^{-2m-2})}.$$

## Bilan

Pour $n+1$ nœuds fixés, les poids intégrés de Lagrange assurent l'exactitude jusqu'au degré $n$. Le choix des racines de $p_{n+1}$ porte cet ordre à la valeur maximale $2n+1$. Pour les trapèzes composés, l'erreur est en $O(n^{-2})$ dès que $f$ est de classe $\mathcal C^2$ ; si $f$ est de classe $\mathcal C^\infty$, elle admet un développement en puissances paires de $1/n$.
