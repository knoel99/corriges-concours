# Mines-Ponts MP — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de trois heures, sans calculatrice, porte sur les séries entières
$$S_{r,p}(z)=\sum_{n=1}^{\infty}\frac{(pn)^r}{(pn)!}z^{pn},$$
où $p$ est un entier strictement positif et $r$ un réel. On note $(H_{r,p})$ l'assertion $S_{r,p}(x)\sim x^r e^x/p$ lorsque $x\to+\infty$. La partie A compare les pas $p$ et $1$. La partie B établit l'équivalent à l'aide de la loi de Poisson, puis l'étend à tout exposant réel. La partie C en déduit le comportement d'une solution de l'équation d'Airy.

## Question préliminaire

### Q1
#### Solution
Posons $c_n=(pn)^r/(pn)!$ pour $n\ge1$. On a
$$\frac{c_{n+1}}{c_n}=\frac{(1+1/n)^r}{\prod_{j=1}^p(pn+j)}\longrightarrow 0.$$
Par le critère de d'Alembert, $\sum_{n\ge1}c_n w^n$ converge absolument pour tout $w\in\mathbb C$. En prenant $w=z^p$, on obtient aussi la convergence absolue de la série en $z^{pn}$ pour tout $z\in\mathbb C$. **Les deux rayons de convergence sont infinis.**

## Partie A — Équivalence entre $(H_{r,p})$ et $(H_{r,1})$ lorsque $r>0$

### Q2
#### Solution
La fonction $g(t)=t(1-1/t)^r$ est continue sur $[1,+\infty[$, nulle en $1$ et strictement croissante : ses deux facteurs sont positifs et strictement croissants sur $]1,+\infty[$. Comme $g(t)\sim t$ à l'infini, $\varphi_x=g-x$ admet un unique zéro $t_x>1$. Elle est négative avant $t_x$ et positive après.

Avec $u_n(x)=n^rx^n/n!$, on a $u_0(x)=0$ et, pour $n\ge1$,
$$\frac{u_{n-1}(x)}{u_n(x)}=\frac{g(n)}{x}.$$
Ainsi $u_{n-1}(x)\le u_n(x)$ pour $n\le t_x$, et l'inégalité est inversée pour $n\ge t_x$. **La suite croît jusqu'au rang $\lfloor t_x\rfloor$, puis décroît ; son maximum est $M_x=u_{\lfloor t_x\rfloor}(x)$.**

### Q3
#### Solution
Le développement de $(1-1/t)^r$ à l'ordre un donne $g(t)=t-r+O(t^{-1})$. Pour tout $\alpha\in\mathbb R$ fixé,
$$\boxed{\lim_{x\to+\infty}\varphi_x(x+\alpha)=\alpha-r}$$
Pour $\varepsilon>0$, les valeurs de $\varphi_x$ en $x+r-\varepsilon$ et $x+r+\varepsilon$ sont donc respectivement négative et positive pour $x$ assez grand. Elles encadrent le changement de signe, d'où $|t_x-x-r|<\varepsilon$. Ainsi
$$\boxed{t_x=x+r+o(1)}$$

### Q4
#### Solution
Posons $m=\lfloor x\rfloor$. Pour tout entier relatif $j$ fixé, $g(m+j)\sim x$. Le quotient de Q2 appliqué en $m+j$ tend donc vers $1$. Par produit d'un nombre fini de ces quotients ou de leurs inverses,
$$\boxed{u_{m+k}(x)\sim u_m(x)\qquad(k\in\mathbb Z\text{ fixé})}$$
À $n\in\mathbb N$ fixé, la somme des quotients $u_{m-j}(x)/u_m(x)$ pour $0\le j\le n$ tend vers $n+1$. Par conséquent, pour $x$ assez grand,
$$\sum_{i=m-n}^{m}u_i(x)>n\,u_m(x).$$

### Q5
#### Solution
Pour $m-n\le i\le m$ et $x$ assez grand, on a $i^r\le x^r$. La somme de Q4 est donc majorée par $x^r e^x$, d'après la série exponentielle. Pour chaque entier $n\ge1$, il vient
$$\limsup_{x\to+\infty}\frac{u_m(x)}{x^r e^x}\le\frac1n.$$
Le quotient étant positif, il tend vers zéro. Par Q4,
$$\boxed{u_{\lfloor x\rfloor+k}(x)=o(x^r e^x)\qquad(k\in\mathbb Z\text{ fixé})}$$
D'après Q3, $\lfloor t_x\rfloor-m=\lfloor x-m+r+o(1)\rfloor$ appartient, pour $x$ assez grand, à l'ensemble fini des entiers de $\lfloor r\rfloor-1$ à $\lfloor r\rfloor+2$. Le maximum des quotients $u_{m+k}(x)/(x^r e^x)$ pour ces décalages tend vers zéro. En particulier,
$$\boxed{M_x=o(x^r e^x)}$$

### Q6
#### Solution
Abrégeons $u_n(x)$ en $u_n$. La somme géométrique $D_n=(1-z^n)/(1-z)$ est majorée en module par $2/|1-z|$. En utilisant $D_{n+1}-D_n=z^n$, on obtient
$$\sum_{n=1}^{N}D_n(u_{n-1}-u_n)=\sum_{n=0}^{N-1}z^nu_n-D_Nu_N.$$
Or $u_N\to0$ à $x$ fixé. De plus, par les variations établies en Q2, la somme des $|u_{n-1}-u_n|$ vaut $2M_x$ : la suite monte de $0$ à $M_x$ puis redescend à $0$. La série du membre de gauche converge donc absolument et
$$S_{r,1}(zx)=\sum_{n=1}^{\infty}D_n\bigl(u_{n-1}(x)-u_n(x)\bigr).$$
Il s'ensuit que $|S_{r,1}(zx)|\le 4M_x/|1-z|$ pour tout $x>0$. Par Q5, pour $z$ fixé sur le cercle unité et distinct de $1$,
$$\boxed{S_{r,1}(zx)=o(x^r e^x)}$$

### Q7
#### Solution
Posons $\lambda=\exp(2i\pi/p)$. La somme des $\lambda^{kn}$ pour $0\le k<p$ vaut $p$ si $p$ divise $n$, et $0$ sinon, par sommation géométrique. En sommant les séries de rayon infini de Q1, il reste donc, pour tout $x\in\mathbb R$,
$$\boxed{\sum_{k=0}^{p-1}S_{r,1}(\lambda^k x)=pS_{r,p}(x)}$$
Pour $1\le k<p$, on a $\lambda^k\ne1$. La Q6 appliquée à ces $p-1$ termes donne
$$pS_{r,p}(x)-S_{r,1}(x)=o(x^r e^x).$$
Après division par $x^r e^x$, les deux quantités comparées ont simultanément pour limite $1$. **Les assertions $(H_{r,p})$ et $(H_{r,1})$ sont équivalentes.**

## Partie B — Une démonstration probabiliste

On suppose $r>0$ jusqu'à Q12. On note $X_x$ une variable de loi de Poisson de paramètre $x>0$ et $Z_x=X_x/x$.

### Q8
#### Solution
L'espérance et la variance de $X_x$ valent $x$. Pour tout $\alpha>0$, l'inégalité de Bienaymé-Tchebychev donne
$$\mathbb P\bigl(|X_x-x|>\alpha x^{2/3}\bigr)\le\frac{1}{\alpha^2x^{1/3}}.$$
**La probabilité demandée tend vers zéro.**

### Q9
#### Solution
Posons $\delta=x^{-1/3}$ et $C_x=\{|Z_x-1|\le\delta\}$. Pour $x>1$, on a $0\le A_x\le\mathbf 1_{C_x^c}$ et $0\le B_x\le(1+\delta)^r$ ; ces variables sont donc d'espérance finie. Or $\mathbb P(C_x)\to1$ par Q8 appliquée avec $\alpha=1$. De plus,
$$(1-\delta)^r\mathbb P(C_x)\le\mathbb E(B_x)\le(1+\delta)^r\mathbb P(C_x).$$
Comme $\delta\to0$, on conclut que **$\mathbb E(A_x)\to0$ et $\mathbb E(B_x)\to1$.**

### Q10
#### Solution
Notons $h_x=x+x^{2/3}$ et $P_N(T)=\prod_{k=0}^{N-1}(T-k)$. Pour un entier $m\ge0$, $P_N(m)$ est nul si $m<N$ et vaut $m!/(m-N)!$ sinon. La variable $Y_{N,x}$ est positive ou nulle et
$$
\begin{aligned}
\mathbb E(Y_{N,x})
&=\sum_{\substack{m\ge N\\m>h_x}}\frac{e^{-x}x^m}{(m-N)!}\\
&=x^N\mathbb P(X_x>h_x-N).
\end{aligned}
$$
Cette espérance est finie car elle est majorée par $x^N$. À $N$ fixé, $h_x-N\ge x+\tfrac12x^{2/3}$ pour $x$ assez grand. La probabilité du membre de droite tend donc vers zéro par Q8 avec $\alpha=1/2$. Ainsi
$$\boxed{\mathbb E(Y_{N,x})=o(x^N)}$$

### Q11
#### Solution
Les polynômes $P_1,\ldots,P_N$ sont unitaires de degrés respectifs $1,\ldots,N$ et s'annulent en zéro. Ils forment une base de l'espace de dimension $N$ des polynômes de degré au plus $N$ sans terme constant. Il existe donc des réels $a_k$ tels que $T^N=\sum_{k=1}^N a_kP_k(T)$. En évaluant en $X_x$ puis en multipliant par l'indicatrice, on obtient
$$\mathbf 1_{\{X_x>h_x\}}X_x^N=\sum_{k=1}^N a_kY_{k,x}.$$
Après division par $x^N$ et passage à l'espérance, chaque terme tend vers zéro car $\mathbb E(Y_{k,x})=o(x^k)$ et $k\le N$. Ainsi
$$\boxed{\mathbb E\bigl(\mathbf 1_{\{Z_x>1+x^{-1/3}\}}Z_x^N\bigr)\longrightarrow0}$$

### Q12
#### Solution
Choisissons un entier $N\ge r$. Sur $\{Z_x>1+x^{-1/3}\}$, on a $Z_x^r\le Z_x^N$. Par positivité et par Q11,
$$\mathbb E\bigl(\mathbf 1_{\{Z_x>1+x^{-1/3}\}}Z_x^r\bigr)\longrightarrow0.$$
Les trois événements intervenant dans $A_x$, $B_x$ et cette dernière espérance forment une partition. Par Q9, **$\mathbb E(Z_x^r)\to1$.** La loi de Poisson donne, puisque $0^r=0$,
$$\mathbb E(Z_x^r)=\frac{e^{-x}}{x^r}S_{r,1}(x).$$
**L'assertion $(H_{r,1})$ est établie pour $r>0$**, et Q7 donne $(H_{r,p})$ pour tout $p\ge1$ dans ce cas.

### Q13
#### Solution
Soit désormais $r\in\mathbb R$. En la variable $y=x^p$, les coefficients de $x^{-p}S_{r,p}(x)$ sont $c_n=(p(n+1))^r/(p(n+1))!$ pour $n\ge0$. Ceux de $S_{r-p,p}(x)$ sont $b_0=0$ et $b_n=(pn)^{r-p}/(pn)!$ pour $n\ge1$. Pour $n\ge1$,
$$\frac{c_n}{b_n}=\left(1+\frac1n\right)^r\prod_{j=1}^p\frac{pn}{pn+j}\longrightarrow1.$$
Les $b_n$ sont strictement positifs à partir de $n=1$ et $\sum b_n y^n$ a un rayon infini par Q1. Le lemme de comparaison appliqué lorsque $y\to+\infty$ donne
$$\boxed{S_{r,p}(x)\sim x^p S_{r-p,p}(x)}$$
Si $(H_{r,p})$ est vraie, on en déduit $S_{r-p,p}(x)\sim x^{r-p}e^x/p$, soit $(H_{r-p,p})$. Pour tout réel $r$, il existe $m\in\mathbb N$ tel que $r+mp>0$. En partant de $(H_{r+mp,p})$ et en descendant $m$ fois, on obtient **$(H_{r,p})$ pour tout $r\in\mathbb R$ et tout entier $p\ge1$.**

## Partie C — Application à l'équation d'Airy

### Q14
#### Solution
Fixons $x>0$. Pour $n\ge2$, la différence de deux termes de la suite donnée s'écrit
$$
\begin{aligned}
v_n-v_{n-1}
&=-\ln(1+x/n)-x\ln(1-1/n)\\
&=\frac{x(x+1)}{2n^2}+O(n^{-3}).
\end{aligned}
$$
La série des différences converge absolument. Par télescopage, $v_n$ converge vers un réel $\ell_x$. Posons $\Gamma(x)=e^{\ell_x}>0$. Par définition de $v_n$, le quotient $n^x n!/\prod_{k=0}^n(x+k)$ converge vers $\Gamma(x)$. Ainsi
$$\boxed{\prod_{k=0}^n(x+k)\sim\frac{n^x n!}{\Gamma(x)}}$$

### Q15
#### Solution
L'équation et les conditions initiales équivalent au système $U'=A(t)U$, avec $U=(f,f')^{\mathsf T}$,
$$A(t)=\begin{pmatrix}0&1\\t&0\end{pmatrix}$$
et $U(0)=(1,0)^{\mathsf T}$. La matrice $A$ est continue sur $\mathbb R$. Le théorème de Cauchy pour les systèmes linéaires assure l'existence et l'unicité de $U$ sur $\mathbb R$, donc **l'existence et l'unicité de la solution $f$ demandée.**

### Q16
#### Solution
Cherchons une solution en série entière. Les données initiales imposent $a_0=1$ et $a_1=0$. La comparaison du coefficient constant dans $f''=tf$ donne $a_2=0$, et celle des coefficients de degré $n+1$ donne
$$(n+3)(n+2)a_{n+3}=a_n\qquad(n\ge0).$$
Ainsi $a_{3n+1}$ et $a_{3n+2}$ sont nuls pour tout $n\ge0$. En multipliant les facteurs $(3j)(3j-1)$ pour $1\le j\le n$, on obtient
$$\boxed{a_{3n}=\frac{1}{9^n n!\displaystyle\prod_{k=0}^{n-1}(k+2/3)}}$$
avec la convention du produit vide pour $n=0$. À $t\ne0$ fixé, le quotient de deux termes non nuls successifs en valeur absolue est $|t|^3/((3n+3)(3n+2))$ et tend vers zéro. La série a donc un rayon infini. Par dérivation terme à terme et par la récurrence, sa somme vérifie l'équation et les conditions initiales. Par Q15, **$f(t)=\sum_{n\ge0}a_{3n}t^{3n}$ pour tout $t\in\mathbb R$.**

### Q17
#### Solution
Appliquons Q14 au rang $n-1$ avec $x=2/3$. Comme $(n-1)^{2/3}\sim n^{2/3}$, on obtient
$$\prod_{k=0}^{n-1}(k+2/3)\sim\frac{n^{-1/3}n!}{\Gamma(2/3)}.$$
La formule de Q16 donne donc
$$\boxed{a_{3n}\sim\frac{\Gamma(2/3)n^{1/3}}{9^n(n!)^2}}$$
La formule de Stirling donne $\binom{2n}{n}\sim 4^n/\sqrt{\pi n}$. En écrivant $1/(n!)^2=\binom{2n}{n}/(2n)!$, il vient
$$\boxed{a_{3n}\sim\frac{\Gamma(2/3)}{\sqrt{\pi}}\,n^{-1/6}\left(\frac23\right)^{2n}\frac{1}{(2n)!}}$$

### Q18
#### Solution
Posons $K=\Gamma(2/3)/\sqrt{\pi}$ et, pour $n\ge1$, $b_n=K n^{-1/6}(2/3)^{2n}/(2n)!$. Complétons par $b_0=0$. Les $b_n$ sont strictement positifs pour $n\ge1$ et la série $\sum b_n y^n$ a un rayon infini par le critère de d'Alembert. Par Q17 et le lemme de comparaison appliqué en $y=t^3$, on a $f(t)\sim\sum_{n\ge1}b_n t^{3n}$ lorsque $t\to+\infty$.

Avec $s=\frac23t^{3/2}$, cette dernière somme vaut $2^{1/6}K S_{-1/6,2}(s)$, car $n^{-1/6}=2^{1/6}(2n)^{-1/6}$. D'après Q13, $S_{-1/6,2}(s)\sim s^{-1/6}e^s/2$. En revenant à $t$, on obtient
$$\boxed{f(t)\sim C\,t^{-1/4}\exp\!\left(\frac23t^{3/2}\right)}$$
avec
$$\boxed{C=\frac{3^{1/6}\Gamma(2/3)}{2\sqrt{\pi}}}$$

## Bilan

La loi de Poisson donne l'équivalent à pas $1$ ; la somme sur les racines de l'unité et le décalage des coefficients l'étendent à tous les couples $(r,p)$. Dans l'application à l'équation d'Airy, c'est la factorielle $(2n)!$ dans l'équivalent de $a_{3n}$ qui conduit à utiliser le pas $2$ et l'argument $\frac23t^{3/2}$.
