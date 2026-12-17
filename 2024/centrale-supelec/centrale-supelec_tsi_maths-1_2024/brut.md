# Centrale-Supélec TSI — Maths 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/ebada86a9ffdb1f3b77879c59a85621abd52ae3c#diff-e08e9ff1298e37f09e407dffff091a76d1a0d1aa9c80967777eeeb01431c4127) |

## Présentation du sujet

L’épreuve comporte 38 questions en quatre parties (4 heures, calculatrice autorisée). Une famille de séries entières permet d’exprimer les nombres de Fubini, qui dénombrent les partitions ordonnées. L’étude de ces nombres conduit à un équivalent par comparaison série-intégrale, puis à la construction d’une base orthonormée de polynômes. On note $L=\ln 2$.

## Partie I — Préliminaires

### Q1
#### Solution

Comme $G_0=1$ et $G'_0=0$, la récurrence donne **$G_1=X$**. Alors $G'_1=1$, d’où $G_2=X(X+1+X)$, soit

$$\boxed{G_2=2X^2+X}$$

### Q2
#### Solution

Le rayon est **$R_0=1$**. Pour $|x|<1$,

$$\boxed{D_0(x)=\frac{1}{1-x}}$$

### Q3
#### Solution

Fixons $n\ge 1$. Pour $x\ne 0$, le quotient des valeurs absolues de deux termes consécutifs est
$$|x|\left(1+\frac{1}{k}\right)^n\xrightarrow[k\to\infty]{}|x|.$$

La série converge absolument pour $|x|<1$ (y compris en $0$) et diverge pour $|x|>1$ d’après le critère de d’Alembert. Compte tenu de Q2,

$$\boxed{\forall n\in\mathbb N,\quad R_n=1}$$

### Q4
#### Solution

Sur $]-1,1[$, la dérivation terme à terme est licite. Pour $k\ge 1$, dériver le terme $k^n x^k$ puis multiplier par $x$ donne $k^{n+1}x^k$. Au rang $n=0$, le terme constant de $D_0$ disparaît à la dérivation. Ainsi,

$$\boxed{D_{n+1}(x)=xD'_n(x)}$$

### Q5
#### Solution

Posons $u=x/(1-x)$, de sorte que $1+u=1/(1-x)$. La formule est vraie au rang $0$ par Q2 et $G_0=1$. Supposons $D_n(x)=(1+u)G_n(u)$ sur $]-1,1[$. Comme $u'(x)=(1-x)^{-2}$, on a $xu'(x)=u(1+u)$. D’après Q4,
$$\begin{aligned}
D_{n+1}(x)
&=xu'(x)\bigl(G_n(u)+(1+u)G'_n(u)\bigr)\\
&=(1+u)G_{n+1}(u).
\end{aligned}$$

La récurrence établit, pour tout $n\in\mathbb N$ et tout $|x|<1$,

$$\boxed{D_n(x)=\frac{1}{1-x}\,G_n\!\left(\frac{x}{1-x}\right)}$$

## Partie II — Nombres de Fubini

### II.A — Dénombrement

### Q6
#### Solution

La récurrence donne $F_1=F_0$, puis $F_2=F_0+2F_1$ et $F_3=F_0+3F_1+3F_2$. Comme $F_0=1$,

$$\boxed{(F_1,F_2,F_3)=(1,3,13)}$$

### Q7
#### Solution

Séparons les blocs par une barre : $23\mid 1$ désigne par exemple $(\{2,3\},\{1\})$. Les partitions ordonnées sont :

- à un bloc : $123$ ;
- à deux blocs : $1\mid 23,\;2\mid 13,\;3\mid 12,\;23\mid 1,\;13\mid 2,\;12\mid 3$ ;
- à trois blocs : $1\mid 2\mid 3,\;1\mid 3\mid 2,\;2\mid 1\mid 3,\;2\mid 3\mid 1,\;3\mid 1\mid 2,\;3\mid 2\mid 1$.

Il y en a donc **$1+6+6=13$**.

### Q8
#### Solution

Posons $u_0=1$. Si le premier bloc contient $k$ éléments, on peut le choisir de $\binom nk$ façons.

En renumérotant les éléments restants de $1$ à $n-k$, on voit qu’il y a $u_{n-k}$ partitions ordonnées du complémentaire. Chaque partition ordonnée est obtenue une seule fois. Ainsi, pour $n\ge 1$,

$$\boxed{u_n=\sum_{k=1}^n\binom nk u_{n-k}}$$

En posant $j=n-k$ et en utilisant la symétrie des coefficients binomiaux, on obtient $u_n=\sum_{j=0}^{n-1}\binom nj u_j$. La valeur initiale et la récurrence sont celles de $(F_n)$, donc **$u_n=F_n$ pour tout $n$**.

### II.B — Majoration des nombres de Fubini

### Q9
#### Solution

Pour tout $z\in\mathbb C$,

$$e^z=\sum_{k=0}^{\infty}\frac{z^k}{k!}.$$

En $z=L$, la somme vaut $2$ et le terme d’indice $0$ vaut $1$. Les termes suivants sont positifs, donc, pour $n\ge 1$,

$$\boxed{\sum_{k=1}^n\frac{L^k}{k!}\le 1}$$

### Q10
#### Solution

Le seul indice à vérifier est $k=0$. Or $F_0/0!=1$ et $L^{-0}=1$. **$\mathcal P(0)$ est vraie.**

### Q11
#### Solution

Notons $A_k=F_k/k!$. En divisant la récurrence par $n!$ et en posant $j=n-k$, on obtient
$$A_n=\sum_{j=1}^n\frac{A_{n-j}}{j!}.$$

Sous l’hypothèse $\mathcal P(n-1)$, tous les termes sont positifs ou nuls et $A_{n-j}\le L^{-(n-j)}$. Ainsi,
$$0\le A_n\le L^{-n}\sum_{j=1}^n\frac{L^j}{j!}.$$

Q9 donne **$0\le F_n/n!\le L^{-n}$**. Les inégalités aux rangs précédents étant acquises, **$\mathcal P(n)$ est vraie**.

### Q12
#### Solution

Pour $|z|<L$, la valeur absolue du terme de rang $n$ est majorée par $(|z|/L)^n$, terme d’une série géométrique convergente. Par comparaison,

$$\boxed{R\ge \ln 2}$$

### II.C — Interprétation probabiliste et minoration des nombres de Fubini

### Q13
#### Solution

Le coefficient de $x^n$ dans la série de $f$ est $f^{(n)}(0)/n!$. Il en résulte que $f^{(n)}(0)=F_n$. Comme $f(0)=1$, la formule admise évaluée en $0$ donne $F_n=G_n(1)$. Or Q5 en $x=1/2$ donne $D_n(1/2)=2G_n(1)$. Par définition de $D_n$,

$$\boxed{F_n=\frac12\sum_{k=0}^{\infty}\frac{k^n}{2^k}}$$

Pour $n\ge 1$, le terme en $k=0$ est nul ; pour $n=0$, on lit $k^0=1$ aussi en $k=0$, conformément à la série de $D_0$.

### Q14
#### Solution

Par définition de la loi géométrique de paramètre $p$, on a **$X(\Omega)=\mathbb N^*$** et $\mathbb P(X=k)=p(1-p)^{k-1}$ pour $k\ge 1$. En prenant $p=1/2$, on obtient

$$\boxed{\mathbb P(X=k)=2^{-k}}$$

### Q15
#### Solution

Pour $n\ge 1$, la série $\sum_{k\ge 1}k^n2^{-k}$ converge d’après Q3. Le **théorème de transfert** assure donc l’intégrabilité de $X^n$ et donne, par Q13,

$$\boxed{\mathbb E(X^n)=\sum_{k=1}^{\infty}k^n2^{-k}=2F_n}$$

### Q16
#### Solution

Pour $a>0$ non entier, $\{X\ge a\}=\{X\ge\lfloor a\rfloor+1\}$. La somme des probabilités est celle d’une série géométrique de premier terme $2^{-(\lfloor a\rfloor+1)}$ et de raison $1/2$. Ainsi,

$$\boxed{\mathbb P(X\ge a)=2^{-\lfloor a\rfloor}}$$

### Q17
#### Solution

Pour $t>0$,
$$g'_n(t)=t^{n-1}e^{-Lt}(n-Lt).$$

Posons $t_n=n/L$. Le signe de la dérivée est celui de $n-Lt$. La fonction est continue sur $[0,+\infty[$ et $g_n(0)=0$. Par croissance comparée, elle tend vers zéro en $+\infty$. On obtient le tableau de variations suivant.

$$\begin{array}{c|ccccc}
t & 0 && t_n && +\infty\\
\hline
g'_n(t) && + & 0 & - &\\
g_n(t) & 0 & \nearrow & g_n(t_n) & \searrow & 0
\end{array}$$

Le maximum est atteint en $t_n$ et vaut

$$\boxed{M_n=\left(\frac{n}{eL}\right)^n}$$

### Q18
#### Solution

Pour $a>0$, on a $X^n\ge a^n\mathbf 1_{\{X\ge a\}}$ sur tout $\Omega$. Par croissance de l’espérance,

$$\boxed{\mathbb E(X^n)\ge a^n\mathbb P(X\ge a)}$$

### Q19
#### Solution

Choisissons $a=n/L$ pour $n\ge 1$. Ce réel n’est pas entier, sinon $L=n/a$ serait rationnel. Par Q15, Q16 et Q18,
$$2F_n\ge a^n2^{-\lfloor a\rfloor}\ge a^n2^{-a}.$$

Le dernier membre vaut $g_n(a)$, c’est-à-dire $M_n$ d’après Q17. Ainsi,

$$\boxed{F_n\ge \frac12\left(\frac{n}{e\ln 2}\right)^n}$$

## Partie III — Équivalent de $F_n$

### III.A — Valeur d’une intégrale

### Q20
#### Solution

La fonction $g_n$ est positive et continue sur $[0,+\infty[$. Par croissance comparée, $t^ne^{-Lt/2}\to 0$ en $+\infty$.

Ainsi, pour $t$ assez grand, $g_n(t)\le e^{-Lt/2}$ et cette exponentielle est intégrable sur $[0,+\infty[$. **L’intégrale $I_n=\int_0^\infty g_n(t)\,dt$ converge** pour tout $n\ge 0$.

Sur $[0,A]$, une intégration par parties donne
$$\int_0^A t^{n+1}e^{-Lt}\,dt
=\left[-\frac{t^{n+1}e^{-Lt}}{L}\right]_0^A+\frac{n+1}{L}\int_0^A t^ne^{-Lt}\,dt.$$

Le crochet est nul à la borne $0$. À la borne $A$, il tend vers $0$ par croissance comparée. Par conséquent,

$$\boxed{I_{n+1}=\frac{n+1}{L}I_n}$$

### Q21
#### Solution

Pour $A>0$, on calcule
$$\begin{aligned}
\int_0^A e^{-Lt}\,dt
&=\left[-\frac{e^{-Lt}}{L}\right]_0^A\\
&=\frac{1-e^{-LA}}{L}.
\end{aligned}$$

En faisant tendre $A$ vers $+\infty$, on obtient $I_0=1/L$. En itérant la relation de Q20, on trouve pour tout $n\in\mathbb N$,

$$\boxed{\int_0^\infty g_n(t)\,dt=\frac{n!}{L^{n+1}}}$$

### III.B — Comparaison série/intégrale

### Q22
#### Solution

Prenons **$N=\lfloor n/L\rfloor$**. Comme $n\ge 1$ et $0<L<1$, on a $N\ge 1$. Le maximum est atteint entre $N$ et $N+1$ ; les variations établies en Q17 donnent la **croissance sur $[0,N]$ et la décroissance sur $[N+1,+\infty[$**.

### Q23
#### Solution

Pour $0\le k<N$ et $k\le t\le k+1$, la croissance donne $g_n(k)\le g_n(t)\le g_n(k+1)$. En intégrant sur chaque intervalle de longueur $1$ puis en sommant,

$$\boxed{\sum_{k=0}^{N-1}g_n(k)\le \int_0^N g_n(t)\,dt\le \sum_{k=1}^N g_n(k)}$$

### Q24
#### Solution

Comme $g_n(k)=k^n2^{-k}$, la série converge par Q3. Pour $k\ge N+1$, la décroissance donne
$$g_n(k+1)\le\int_k^{k+1}g_n(t)\,dt\le g_n(k).$$

En sommant de $N+1$ à $K$ puis en faisant tendre $K$ vers $+\infty$, on obtient

$$\boxed{\sum_{k=N+2}^{\infty}g_n(k)\le \int_{N+1}^{\infty}g_n(t)\,dt\le \sum_{k=N+1}^{\infty}g_n(k)}$$

### Q25
#### Solution

Notons $S=\sum_{k=0}^\infty g_n(k)=2F_n$ d’après (II.1), et $J=\int_N^{N+1}g_n(t)\,dt$. Additionnons les encadrements de Q23 et Q24. Dans le minorant, seuls les termes d’indices $N$ et $N+1$ manquent à $S$. Dans le majorant, seul manque $g_n(0)$, qui est nul. D’où
$$S-g_n(N)-g_n(N+1)\le I_n-J\le S.$$

En réordonnant et en appliquant Q21,

$$\boxed{-J\le 2F_n-\frac{n!}{L^{n+1}}\le g_n(N)+g_n(N+1)-J}$$

### Q26
#### Solution

Puisque $0\le J\le M_n$ et $g_n(N)+g_n(N+1)\le 2M_n$, Q25 donne

$$\boxed{-\frac{M_n}{2}\le F_n-\frac{n!}{2L^{n+1}}\le M_n}$$

Par la formule de Stirling,
$$\begin{aligned}
\frac{M_n}{I_n/2}&=\frac{2L(n/e)^n}{n!}\\
&\sim\frac{2L}{\sqrt{2\pi n}}.
\end{aligned}$$

Ce rapport tend vers $0$, donc

$$\boxed{F_n\underset{n\to\infty}{\sim}\frac{n!}{2(\ln 2)^{n+1}}}$$

## Partie IV — Une suite d’Appell

### IV.A — Étude d’un endomorphisme

### Q27
#### Solution

La substitution $T:P\mapsto P(X+1)$ est linéaire et conserve $\mathbb R_n[X]$, car elle n’augmente pas le degré. Ainsi $\varphi_n=2\operatorname{Id}-T$ est **un endomorphisme de $\mathbb R_n[X]$**.

### Q28
#### Solution

Soit $P\ne 0$ un vecteur propre de valeur propre $\lambda$. Notons $d$ son degré et $c$ son coefficient dominant. Le coefficient de $X^d$ dans $\varphi_n(P)$ est $2c-c=c$, alors que dans $\lambda P$ il vaut $\lambda c$. D’où **$\lambda=1$**. Cette valeur est effectivement propre car $\varphi_n(1)=1$. En particulier $0$ n’est pas valeur propre, donc **$\varphi_n$ est injectif**.

### Q29
#### Solution

Si $n=0$, $\varphi_0$ est l’identité sur les constantes, donc **diagonalisable**. Si $n\ge 1$, une base propre ne pourrait contenir que des vecteurs propres de valeur propre $1$, sur lesquels $\varphi_n$ agirait comme l’identité. Or $\varphi_n(X)=X-1\ne X$. Donc **$\varphi_n$ n’est pas diagonalisable pour $n\ge 1$**.

### Q30
#### Solution

Un endomorphisme injectif d’un espace de dimension finie est bijectif. Le monôme $X^n$ a donc **un unique antécédent** dans $\mathbb R_n[X]$ :

$$\boxed{P_n=\varphi_n^{-1}(X^n)}$$

### IV.B — Premières propriétés

### Q31
#### Solution

Le calcul du coefficient dominant en Q28 montre que $\varphi_n$ conserve le degré et le coefficient dominant de tout polynôme non nul. Comme $\varphi_n(P_n)=X^n$, **$P_n$ est unitaire de degré $n$**.

### Q32
#### Solution

En évaluant l’identité définissant $P_n$ en $k$ puis en divisant par $2^k$, on trouve

$$\boxed{\frac{k^n}{2^k}=\frac{P_n(k)}{2^{k-1}}-\frac{P_n(k+1)}{2^k}}$$

Pour $k$ allant de $0$ à $K$, la somme est télescopique :
$$\sum_{k=0}^K\frac{k^n}{2^k}=2P_n(0)-\frac{P_n(K+1)}{2^K}.$$

Le dernier terme tend vers $0$ par croissance comparée d’un polynôme et d’une exponentielle. Le membre de gauche tend vers $2F_n$ par (II.1), avec la convention de Q13 au rang $n=0$. Ainsi,

$$\boxed{P_n(0)=F_n}$$

### Q33
#### Solution

En dérivant l’équation définissant $P_{n+1}$, on obtient
$$2P'_{n+1}(X)-P'_{n+1}(X+1)=(n+1)X^n.$$

Le polynôme $P'_{n+1}/(n+1)$ appartient à $\mathbb R_n[X]$ et a pour image $X^n$ par $\varphi_n$. Par unicité en Q30,

$$\boxed{P'_{n+1}=(n+1)P_n}$$

### Q34
#### Solution

En itérant Q33, pour $0\le k\le n$,
$$P_n^{(k)}=\frac{n!}{(n-k)!}P_{n-k}.$$

Par Q32, la valeur en $0$ du membre de droite est $\frac{n!}{(n-k)!}F_{n-k}$. En reportant dans la formule de Taylor exacte en $0$ pour $P_n$, on obtient

$$\boxed{P_n=\sum_{k=0}^n\binom nk F_{n-k}X^k}$$

### IV.C — Structure euclidienne

### Q35
#### Solution

Les degrés des $P_k$ sont distincts : dans une combinaison linéaire non triviale, le terme de plus haut degré ne peut s’annuler. La famille $(P_0,\ldots,P_n)$ est donc libre. Son cardinal est $n+1=\dim\mathbb R_n[X]$ ; c’est une base. Ainsi **tout $P\in\mathbb R_n[X]$ s’écrit de façon unique sous la forme $\sum_{k=0}^n a_kP_k$**.

### Q36
#### Solution

La dérivation commute avec $P(X)\mapsto P(X+1)$ puisque $(X+1)'=1$. Par itération, pour tout $j\ge 0$,

$$\boxed{\varphi_n(P^{(j)})=(\varphi_n(P))^{(j)}}$$

Notons $\ell_j(P)$ le coefficient de $X^j$ dans $\varphi_n(P)$. Par Taylor et la commutation précédente,
$$\begin{aligned}
\ell_j(P)&=\frac{(\varphi_n(P))^{(j)}(0)}{j!}\\
&=\frac{2P^{(j)}(0)-P^{(j)}(1)}{j!}.
\end{aligned}$$

Ainsi $\langle P,Q\rangle=\sum_{j=0}^n\ell_j(P)\ell_j(Q)$. Les $\ell_j$ étant linéaires, cette forme est bilinéaire et symétrique. Elle est positive comme somme de carrés lorsque $Q=P$. Si $\langle P,P\rangle=0$, tous les $\ell_j(P)$ sont nuls, donc $\varphi_n(P)=0$, puis $P=0$ par injectivité. C’est donc **un produit scalaire**.

### Q37
#### Solution

Pour tous $j,k\in\mathbb N$, dérivons $j$ fois l’identité $2P_k(X)-P_k(X+1)=X^k$, puis évaluons en $0$. La dérivée de $X^k$ en question y vaut $k!$ si $j=k$, et $0$ sinon. Avec le symbole de Kronecker $\delta_{jk}$,

$$\boxed{2P_k^{(j)}(0)-P_k^{(j)}(1)=k!\,\delta_{jk}}$$

Ainsi, pour $0\le j,k\le n$, $\ell_j(P_k)=\delta_{jk}$. D’où $\langle P_k,P_m\rangle=\delta_{km}$ pour $0\le k,m\le n$. La base de Q35 est donc **orthonormée**.

### Q38
#### Solution

Dans cette base orthonormée, la coordonnée de $P$ sur $P_k$ est $\langle P,P_k\rangle$. D’après Q36 et Q37, ce produit scalaire vaut $\ell_k(P)$. Par conséquent,

$$\boxed{P=\sum_{k=0}^n\frac{(\varphi_n(P))^{(k)}(0)}{k!}\,P_k}$$

## Bilan

Les $F_n$ comptent les partitions ordonnées et, pour $n\ge 1$, sont les demi-moments $\mathbb E(X^n)/2$ de la loi géométrique de paramètre $1/2$. Leur équivalent provient de l’intégrale de $t^n2^{-t}$, l’erreur de comparaison étant négligeable devant cette intégrale. Les mêmes nombres sont les termes constants des polynômes d’Appell $P_n$, dont les images par $\varphi_n$ sont les monômes.
