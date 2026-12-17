# HEC Option générale — Mathématiques I 1993 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème porte sur les puissances d'une matrice stochastique, c'est-à-dire d'une matrice à coefficients réels positifs ou nuls dont chaque ligne a pour somme $1$. Les trois parties sont indépendantes : les deux premières calculent ces puissances sur des exemples ; la troisième étudie leur convergence, notamment dans le cas diagonalisable.

Dans chaque partie, on note $T=f-\mathrm{Id}$, $F=\ker T$ et $G=\operatorname{Im}T$. On désigne par $E_\lambda$ le sous-espace propre de $f$ associé à $\lambda$. Les repères du sujet sont indiqués dans chacune des 28 solutions.

## Partie I : un premier exemple

### Q1
#### Solution

**I.1 (a).** Comme $a-1=-b$, on a
$$T(x,y,z)=\bigl(0,b(x-y),b(y-z)\bigr).$$
Puisque $b\ne0$, ce vecteur est nul si et seulement si $x=y=z$. Ainsi,
$$\boxed{F=\mathbb R v_1}$$
et $(v_1)$ en est une base, avec $v_1=(1,1,1)$.

### Q2
#### Solution

**I.1 (b).** La première coordonnée de toute image par $T$ est nulle. Réciproquement, $T(e_1)=b e_2$ et $T(e_3)=-b e_3$. Comme $b\ne0$, le plan engendré par $e_2,e_3$ est donc contenu dans $G$. Par double inclusion et par indépendance de ces deux vecteurs, **$(e_2,e_3)$ est une base de $G$.**

### Q3
#### Solution

**I.1 (c).** Tout vecteur admet la décomposition
$$(x,y,z)=xv_1+(y-x)e_2+(z-x)e_3.$$
Le premier terme appartient à $F$, les deux derniers ont leur somme dans $G$. La première coordonnée impose le coefficient de $v_1$, donc aussi le terme restant. Ainsi,
$$\boxed{\mathbb R^3=F\oplus G}.$$

### Q4
#### Solution

**I.1 (d).** Le projecteur fixe $v_1$ et annule $e_3$ et $e_2$. Comme $e_1=v_1-e_2-e_3$, on a $p(e_1)=v_1$. Sa matrice dans la base canonique est donc
$$P=\begin{pmatrix}1&0&0\\1&0&0\\1&0&0\end{pmatrix}.$$

### Q5
#### Solution

**I.2.** La matrice étant triangulaire, ses valeurs propres sont $1$ et $a$, distinctes. On a déjà $E_1=\mathbb R v_1$. Pour l'autre valeur propre,
$$(f-a\mathrm{Id})(x,y,z)=\bigl((1-a)x,bx,by\bigr).$$
L'annulation équivaut à $x=y=0$, donc $E_a=\mathbb R e_3$. Les deux sous-espaces propres sont des droites ; leur somme est de dimension $2<3$. **L'endomorphisme $f$ n'est pas diagonalisable.**

### Q6
#### Solution

**I.3 (a).** Les images des vecteurs de $\mathcal B'=(v_1,e_2,e_3)$ sont respectivement $v_1$, $a e_2+b e_3$ et $a e_3$. D'où
$$M'=\begin{pmatrix}1&0&0\\0&a&0\\0&b&a\end{pmatrix}.$$

### Q7
#### Solution

**I.3 (b).** Posons $h_k=kb a^{k-1}$ pour $k\ge1$. Dans la base $\mathcal B'$, on obtient
$$(M')^k=\begin{pmatrix}1&0&0\\0&a^k&0\\0&h_k&a^k\end{pmatrix}.$$
En effet, la formule est vraie pour $k=1$. En multipliant à droite par $M'$, les deux derniers termes diagonaux deviennent $a^{k+1}$ et le coefficient de position $(3,2)$ devient
$$a h_k+b a^k=(k+1)b a^k.$$
C'est bien $h_{k+1}$ ; les autres coefficients restent inchangés, ce qui établit la récurrence.

### Q8
#### Solution

**I.3 (c).** La matrice de passage $C$ a pour colonnes les coordonnées des vecteurs de $\mathcal B'$ dans $\mathcal B$ :
$$C=\begin{pmatrix}1&0&0\\1&1&0\\1&0&1\end{pmatrix}.$$
Elle vérifie $[v]_{\mathcal B}=C[v]_{\mathcal B'}$. Les coordonnées de $(x,y,z)$ dans $\mathcal B'$ étant $(x,y-x,z-x)$, on en déduit
$$C^{-1}=\begin{pmatrix}1&0&0\\-1&1&0\\-1&0&1\end{pmatrix}.$$

### Q9
#### Solution

**I.3 (d).** Par changement de base, $M^k=C(M')^k C^{-1}$. Le produit donne, avec $h_k=kb a^{k-1}$,
$$M^k=\begin{pmatrix}
1&0&0\\
1-a^k&a^k&0\\
1-a^k-h_k&h_k&a^k
\end{pmatrix}.$$
Comme $0<a<1$, on a $a^k\to0$. De plus, $h_{k+1}/h_k=a(1+1/k)$ tend vers $a<1$, donc $h_k$ tend aussi vers $0$ par comparaison à une suite géométrique. Il reste la première colonne de $P$, les autres colonnes étant nulles :
$$\boxed{\lim_{k\to\infty}M^k=P}.$$

## Partie II : un second exemple

### Q10
#### Solution

**II.1 (a).** Notons $s(x)=\sum_{j=1}^n x_j$. La ligne $i$ de $M$ donne la coordonnée $(s(x)-x_i)/(n-1)$ de $f(x)$. Ainsi,
$$T(x)=\frac{s(x)v_1-nx}{n-1}.$$
L'équation $T(x)=0$ impose que $x$ soit constant, et tout vecteur constant la vérifie. **Une base de $F$ est $(v_1)$.**

### Q11
#### Solution

**II.1 (b).** Posons $H=\{x:s(x)=0\}$. D'après l'expression de $T$, on a $s(T(x))=0$, d'où $G\subset H$. Pour $2\le j\le n$, posons $u_j=e_1-e_j$. Comme $s(u_j)=0$,
$$T(u_j)=-\frac{n}{n-1}u_j.$$
Chaque $u_j$ appartient donc à $G$. Dans une relation $\sum_{j=2}^n c_j u_j=0$, la coordonnée $j\ge2$ donne $-c_j=0$ : la famille est libre. Enfin, tout $x\in H$ s'écrit
$$x=-\sum_{j=2}^n x_j u_j,$$
puisque $x_1=-\sum_{j=2}^n x_j$. Par conséquent **$G=H$, de base $(e_1-e_2,\ldots,e_1-e_n)$.**

### Q12
#### Solution

**II.1 (c).** La somme des coordonnées de $c v_1$ vaut $nc$ ; ainsi $F\cap H=\{0\}$. En posant $\bar x=s(x)/n$, on a la décomposition
$$x=\bar x v_1+(x-\bar x v_1),$$
dont le second terme appartient à $H$. Comme $H=G$,
$$\boxed{\mathbb R^n=F\oplus G}.$$

### Q13
#### Solution

**II.1 (d).** La décomposition précédente donne $p(x)=\bar x v_1$. En particulier $p(v_1)=v_1$ et, pour tout $j$, $p(e_j)=v_1/n$. En notant $J$ la matrice d'ordre $n$ dont tous les coefficients valent $1$, on obtient
$$\boxed{P=\frac1n J}.$$

### Q14
#### Solution

**II.1 (e).** Si $x=u+w$ avec $u\in F$ et $w\in G$, alors $p(x)=u$ et $q(x)=w$. Donc $p+q=\mathrm{Id}$. De plus, $p$ annule $G$ et $q$ annule $F$ : **$p\circ q$ et $q\circ p$ sont nuls.** Ainsi,
$$\boxed{Q=I_n-\frac1n J}.$$
Ses coefficients diagonaux valent $(n-1)/n$ et ses coefficients hors diagonale valent $-1/n$.

### Q15
#### Solution

**II.2.** Sur $F$, l'endomorphisme $f$ est l'identité. Sur $G$, la somme des coordonnées est nulle, donc $f(x)=-x/(n-1)$. Les deux scalaires sont distincts et les deux espaces sont supplémentaires. Les seuls couples valeur propre, sous-espace propre sont donc
$$\left(1,\mathbb R v_1\right)\qquad\text{et}\qquad
\left(-\frac1{n-1},H\right).$$
La famille $(v_1,e_1-e_2,\ldots,e_1-e_n)$ est une base propre : **$f$ est diagonalisable.**

### Q16
#### Solution

**II.3.** Posons $\alpha=-1/(n-1)$. L'action de $f$ sur $F$ et $G$ donne
$$\boxed{M=P+\alpha Q}.$$
Les matrices $P$ et $Q$ sont idempotentes et leurs produits croisés sont nuls. Par récurrence, pour $k\ge1$,
$$\boxed{M^k=P+\alpha^k Q}.$$
Comme $|\alpha|<1$, on a $\displaystyle\lim_{k\to\infty}M^k=P$. Enfin, le produit de $P+\alpha Q$ par $P+\alpha^{-1}Q$, dans chaque ordre, est $P+Q=I_n$. Par conséquent,
$$\boxed{M^{-1}=P-(n-1)Q}.$$

## Partie III : étude du cas général

### Q17
#### Solution

**III.1 (a).** Pour chaque $i$, on a $(MV_1)_i=\sum_{j=1}^n m_{ij}$. Sous l'hypothèse de coefficients réels positifs ou nuls, la condition restante de stochasticité est donc exactement
$$\boxed{MV_1=V_1}.$$

### Q18
#### Solution

**III.1 (b).** Si $A,B\in S_n$, chaque coefficient $(AB)_{ij}=\sum_\ell a_{i\ell}b_{\ell j}$ est réel positif ou nul. De plus, $B$ puis $A$ fixent $V_1$, donc $(AB)V_1=V_1$. Par III.1 (a), **$AB\in S_n$**. En appliquant cette stabilité par récurrence, on obtient $A^k,B^k\in S_n$ pour tout $k\ge1$.

### Q19
#### Solution

**III.2.** Posons $d=\dim\ker u$ et complétons une base $(e_1,\ldots,e_d)$ de $\ker u$ en une base de $E$. Ce sont les images **des vecteurs ajoutés** qu'il faut retenir : les $u(e_j)$ d'indice $j\le d$ sont nuls.

En décomposant tout vecteur de $E$ sur la base complétée puis en appliquant $u$, on voit que $(u(e_{d+1}),\ldots,u(e_n))$ engendre $\operatorname{Im}u$. Si une combinaison linéaire de ces images est nulle, le vecteur $\sum_{j=d+1}^n c_j e_j$ correspondant appartient à $\ker u$. Par unicité des coordonnées dans la base complétée, tous les $c_j$ sont nuls. La famille est donc une base de l'image, vide si $d=n$. Elle compte $n-d$ vecteurs, d'où
$$\boxed{\dim\operatorname{Im}u+\dim\ker u=n}.$$

### Q20
#### Solution

**III.3 (a).** Avec $|x|=\max_j|x_j|$, l'inégalité triangulaire donne, pour chaque $i$,
$$\begin{aligned}
|(f(x))_i|&\le\sum_{j=1}^n m_{ij}|x_j|\\
&\le |x|\sum_{j=1}^n m_{ij}\\
&=|x|.
\end{aligned}$$
En prenant le maximum sur $i$, il vient $\boxed{|f(x)|\le |x|}$.

### Q21
#### Solution

**III.3 (b).** Si $v\ne0$ est propre pour $\lambda$, l'inégalité précédente donne $|\lambda|\,|v|\le|v|$. Donc **toute valeur propre est de module inférieur ou égal à $1$**. Par III.1 (a), $f(v_1)=v_1$ ; comme $v_1\ne0$, **$1$ est valeur propre.**

### Q22
#### Solution

**III.4 (a).** Soit $y\in G\cap F$, avec $y=f(x)-x$. On a $f(y)=y$. Partant de $f(x)=x+y$, l'égalité $f(x+ky)=x+(k+1)y$ donne par récurrence
$$\boxed{f^k(x)=x+ky}.$$
En itérant III.3 (a), on a $|f^k(x)|\le|x|$. Par conséquent,
$$\begin{aligned}
k|y|&=|f^k(x)-x|\\
&\le |f^k(x)|+|x|\\
&\le 2|x|.
\end{aligned}$$
Cette borne vaut pour tout $k\ge1$, ce qui impose $y=0$.

### Q23
#### Solution

**III.4 (b).** D'après III.4 (a), $F\cap G=\{0\}$. Le théorème du rang appliqué à $T$ donne $\dim F+\dim G=n$. Leur somme est donc directe et de dimension $n$, d'où
$$\boxed{\mathbb C^n=F\oplus G}.$$

### Q24
#### Solution

**III.4 (c).** Si $x=T(z)$, alors $f(x)=T(f(z))$, car $f$ commute avec $f-\mathrm{Id}$. Donc **$G$ est stable par $f$.** Pour $v\in E_\lambda$ avec $\lambda\ne1$, on a
$$v=T\left(\frac{v}{\lambda-1}\right).$$
Ainsi, $\boxed{E_\lambda\subset G}$ pour chaque valeur propre différente de $1$.

### Q25
#### Solution

**III.5 (a).** Supposons désormais $f$ diagonalisable. La somme des $E_\lambda$ pour $\lambda\ne1$ est directe et contenue dans $G$ d'après III.4 (c). Puisque les sous-espaces propres engendrent $\mathbb C^n$, cette somme est de dimension $n-\dim E_1$, qui est aussi $\dim G$ par le théorème du rang. Donc, en sommant sur les valeurs propres distinctes de $1$,
$$\boxed{G=\bigoplus_{\lambda\ne1}E_\lambda}.$$

### Q26
#### Solution

**III.5 (b).** Soit $S$ la matrice dont les colonnes sont les coordonnées des $v_j$ dans $\mathcal B$. Dans la base propre, $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$. Pour tout $k\ge1$,
$$\begin{aligned}
M^k&=S D^k S^{-1},\\
D^k&=S^{-1}M^k S.
\end{aligned}$$
Chaque coefficient d'un produit à gauche et à droite par deux matrices fixes est une combinaison linéaire finie des coefficients de la matrice centrale. Chacune de ces égalités transmet donc la convergence : **$(M^k)$ converge si et seulement si $(D^k)$ converge.**

### Q27
#### Solution

**III.5 (c).** La convergence de $D^k$ équivaut à celle de chacune des suites $(\lambda_j^k)$. Pour $|\lambda_j|<1$, la limite est nulle. Pour $\lambda_j=1$, la suite est constante. Si $|\lambda_j|=1$ et si $\lambda_j^k\to L$, alors $|L|=1$. La suite décalée $(\lambda_j^{k+1})$ a aussi pour limite $L$, d'où $\lambda_j L=L$ et donc $\lambda_j=1$.

Comme il n'y a pas de valeur propre de module supérieur à $1$, on obtient, sous l'hypothèse de diagonalisabilité,
$$\boxed{(M^k)\text{ converge }\ \Longleftrightarrow\
\{\lambda\in\operatorname{Sp}(M):|\lambda|=1\}=\{1\}}.$$

### Q28
#### Solution

**III.5 (d).** Dans ces conditions, $D^k$ tend vers la matrice diagonale $\Delta$ dont les $p=\dim F$ premiers coefficients diagonaux valent $1$ et les autres $0$. Ainsi $M^k$ tend vers $S\Delta S^{-1}$. L'endomorphisme associé fixe $F$ et annule la somme des autres sous-espaces propres, égale à $G$ d'après III.5 (a). Donc
$$\boxed{\lim_{k\to\infty}M^k=\operatorname{Mat}_{\mathcal B}(\pi_{F\parallel G})},$$
où $\pi_{F\parallel G}$ désigne le projecteur sur $F$ de direction $G$.

Dans la partie I, $f$ n'est pas diagonalisable, et pourtant les puissances convergent vers ce même type de projecteur. **La diagonalisabilité n'est donc pas nécessaire à cette convergence.**

## Bilan

Dans le premier exemple, le projecteur limite envoie $(x,y,z)$ sur $xv_1$ ; dans le second, il envoie $x$ sur $\bar x v_1$. La différence tient à la direction de projection. Dans le cas général, les espaces $\ker(f-\mathrm{Id})$ et $\operatorname{Im}(f-\mathrm{Id})$ sont supplémentaires sans hypothèse de diagonalisabilité. Dans le cas diagonalisable, la présence d'une valeur propre de module $1$ autre que $1$ est exactement l'obstacle à la convergence.
