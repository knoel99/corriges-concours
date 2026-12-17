# Mines-Ponts PSI — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 3 heures sans calculatrice, porte sur les fonctions
$$S_{r,p}(z)=\sum_{n=1}^{\infty}\frac{(pn)^r}{(pn)!}z^{pn}.$$

Il s'agit de prouver l'équivalent $H_{r,p}$ : pour $r>0$ et $p$ entier strictement positif,
$$S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{1}{p}x^r e^x.$$

Après deux cas élémentaires, la partie II traite le cas $p=1$ par la loi de Poisson. La partie III sélectionne les indices multiples de $p$ à l'aide des racines de l'unité. La partie IV applique l'équivalent à une solution de l'équation $tf''-f=0$.

## Partie I — Généralités, cas particuliers

### Q1
#### Solution

Posons $a_n=(pn)^r/(pn)!$ pour $n\ge 1$. Le quotient
$$\frac{a_{n+1}}{a_n}=\frac{(1+1/n)^r}{\prod_{j=1}^{p}(pn+j)}$$
tend vers zéro. Le critère de d'Alembert donne la convergence absolue de $\sum_{n\ge1}a_n w^n$ pour tout $w\in\mathbb C$. En prenant $w=z^p$, on obtient aussi la convergence absolue de $\sum_{n\ge1}a_n z^{pn}$ pour tout $z\in\mathbb C$.

**Les deux rayons de convergence valent $+\infty$.**

### Q2
#### Solution

Les sommes commencent à $n=1$. Le développement de l'exponentielle et sa partie paire donnent, pour tout $x\in\mathbb R$,
$$\boxed{S_{0,1}(x)=e^x-1}$$
et
$$\boxed{S_{0,2}(x)=\cosh x-1}.$$

Comme $\cosh x=(e^x+e^{-x})/2$, la première expression est équivalente à $e^x$ et la seconde à $e^x/2$ lorsque $x\to+\infty$. **Ainsi $H_{0,1}$ et $H_{0,2}$ sont vérifiés.**

## Partie II — Une démonstration probabiliste de $H_{r,1}$

Pour $x>0$, la variable $X_x$ suit la loi de Poisson de paramètre $x$ et l'on pose $Z_x=X_x/x$. On fixe $r>0$.

### Q3
#### Solution

Par la formule de transfert, puisque $0^r=0$,
$$\mathbb E(Z_x^r)=\sum_{n=1}^{\infty}\left(\frac{n}{x}\right)^r e^{-x}\frac{x^n}{n!}.$$

La série est finie en somme d'après Q1. Ainsi $Z_x^r$ est intégrable et
$$\boxed{\mathbb E(Z_x^r)=\frac{S_{r,1}(x)}{x^r e^x}}.$$

### Q4
#### Solution

L'espérance et la variance de $X_x$ valent toutes deux $x$. Par conséquent, $Z_x$ a pour espérance $1$ et pour variance $1/x$. L'inégalité de Bienaymé-Tchebychev donne
$$\mathbb P\bigl(|Z_x-1|\ge x^{-1/3}\bigr)\le \frac{1/x}{(x^{-1/3})^2}.$$

**Cette probabilité tend vers zéro**, car le majorant vaut $x^{-1/3}$.

### Q5
#### Solution

Pour $x>1$, posons $a_x=1-x^{-1/3}>0$ et $A_x=\{Z_x\ge a_x\}$. La variable $Z_x^r$ est positive ou nulle et vaut au moins $a_x^r$ sur $A_x$. En prenant l'espérance,
$$\boxed{(1-x^{-1/3})^r\,\mathbb P(Z_x\ge 1-x^{-1/3})\le\mathbb E(Z_x^r)}.$$

Le complémentaire de $A_x$ est inclus dans $\{|Z_x-1|\ge x^{-1/3}\}$. D'après Q4, $\mathbb P(A_x)\to1$. Comme $a_x^r\to1$, **le membre de gauche tend vers $1$.**

### Q6
#### Solution

Sur $\{X_x=n\}$, le produit $Y_{x,N}=\prod_{k=0}^{N-1}(X_x-k)$ est nul si $n<N$ et vaut $n!/(n-N)!$ si $n\ge N$. Il est donc positif ou nul et
$$\begin{aligned}
\mathbb E(Y_{x,N})
&=e^{-x}\sum_{n=N}^{\infty}\frac{x^n}{(n-N)!}\\
&=e^{-x}x^N\sum_{j=0}^{\infty}\frac{x^j}{j!}.
\end{aligned}$$

L'espérance est finie et vaut
$$\boxed{\mathbb E(Y_{x,N})=x^N}.$$

### Q7
#### Solution

Les polynômes $H_0=1$ et $H_j=\prod_{i=0}^{j-1}(T-i)$ pour $1\le j\le N$ sont unitaires de degrés respectifs $0,\ldots,N$. Ils forment une base de $\mathbb R_N[T]$. Dans la décomposition de $T^N$ sur cette base, le coefficient de $H_N$ vaut $1$ par identification du terme dominant. Celui de $H_0$ est nul par évaluation en $0$, car $N\ge1$ et $H_j(0)=0$ pour $j\ge1$.

En évaluant l'identité en $X_x$, il vient donc, avec $a_N=1$ et des coefficients indépendants de $x$,
$$\boxed{X_x^N=\sum_{k=1}^{N}a_kY_{x,k}}.$$

D'après Q6,
$$\mathbb E(Z_x^N)=1+\sum_{k=1}^{N-1}a_k x^{k-N}.$$

**Pour tout entier $N\ge1$, cette espérance tend vers $1$ lorsque $x\to+\infty$.**

### Q8
#### Solution

Posons $N=\lfloor r\rfloor$ et $s=r-N$. Si $s=0$, l'inégalité demandée est une égalité, y compris en zéro avec la convention $0^0=1$. Si $0<s<1$, la fonction $t\mapsto t^s$ est concave sur $]0,+\infty[$. Elle est sous sa tangente en $1$, et la majoration s'étend en zéro par continuité. Ainsi,
$$\boxed{\forall t\ge0,\qquad t^s\le 1+s(t-1)}.$$

En multipliant par $t^N$ puis en prenant $t=Z_x$, on obtient
$$\boxed{Z_x^r\le (1-s)Z_x^N+sZ_x^{N+1}}.$$

### Q9
#### Solution

D'après Q5, $\mathbb E(Z_x^r)$ est minorée, pour $x>1$, par une quantité qui tend vers $1$. D'après Q8, elle est majorée par
$$(1-s)\mathbb E(Z_x^N)+s\mathbb E(Z_x^{N+1}).$$

Cette quantité tend vers $1$ par Q7, avec $\mathbb E(Z_x^0)=1$ si $N=0$. Par encadrement,
$$\boxed{\mathbb E(Z_x^r)\underset{x\to+\infty}{\longrightarrow}1}.$$

La formule de Q3 donne alors
$$\boxed{S_{r,1}(x)\underset{x\to+\infty}{\sim} x^r e^x}.$$

## Partie III — Démonstration de $H_{r,p}$ pour $p\ge 2$

On fixe $r>0$ et $p\ge2$. Pour $x>0$, on note $u_n(x)=n^r x^n/n!$, avec $u_0(x)=0$. Posons $B(x)=x^r e^x$.

### Q10
#### Solution

La fonction $g:t\mapsto t(1-1/t)^r$ est continue et strictement croissante sur $[1,+\infty[$ : ses deux facteurs sont croissants et strictement positifs pour $t>1$, et le premier est strictement croissant. Elle vaut zéro en $1$ et tend vers $+\infty$. Ainsi $\varphi_x=g-x$ s'annule en un unique $t_x>1$ ; **elle est négative avant $t_x$ et positive après $t_x$.**

Pour $n\ge2$,
$$\frac{u_n(x)}{u_{n-1}(x)}=\frac{x}{g(n)}.$$

Il y a donc croissance de $u_{n-1}(x)$ à $u_n(x)$ si $n\le t_x$, et décroissance si $n>t_x$. De plus, $u_1(x)>u_0(x)$. La suite est croissante au sens large jusqu'à l'indice $\lfloor t_x\rfloor$, puis décroissante. En particulier,
$$\boxed{M_x=u_{\lfloor t_x\rfloor}(x)}.$$

### Q11
#### Solution

Le développement $(1-1/t)^r=1-r/t+o(1/t)$ donne $g(t)=t-r+o(1)$ à l'infini. Ainsi, pour tout $\alpha\in\mathbb R$ fixé,
$$\boxed{\lim_{x\to+\infty}\varphi_x(x+\alpha)=\alpha-r}.$$

Pour $\varepsilon>0$, les limites correspondant à $\alpha=r-\varepsilon$ et à $\alpha=r+\varepsilon$ sont de signes strictement opposés. Par croissance de $\varphi_x$, on a donc, pour $x$ assez grand,
$$x+r-\varepsilon<t_x<x+r+\varepsilon.$$

Par conséquent,
$$\boxed{t_x-x-r\underset{x\to+\infty}{\longrightarrow}0}.$$

### Q12
#### Solution

Écrivons $q=\lfloor x\rfloor$. Pour tout entier relatif $j$ fixé et $x$ suffisamment grand,
$$\frac{u_{q+j+1}(x)}{u_{q+j}(x)}
=\frac{x}{q+j+1}\left(1+\frac{1}{q+j}\right)^r.$$

Ce quotient tend vers $1$, car $q=x+O(1)$. Pour $k>0$, le quotient $u_{q+k}(x)/u_q(x)$ est un produit de $k$ tels facteurs. Pour $k<0$, c'est l'inverse d'un produit de $-k$ facteurs. Le cas $k=0$ est immédiat. Ainsi,
$$\boxed{u_{\lfloor x\rfloor+k}(x)\underset{x\to+\infty}{\sim}u_{\lfloor x\rfloor}(x)}.$$

### Q13
#### Solution

Pour $m\ge1$ fixé, Q12 appliquée aux $m+1$ décalages $-m,\ldots,0$ donne
$$\frac{\sum_{i=q-m}^{q}u_i(x)}{u_q(x)}\underset{x\to+\infty}{\longrightarrow}m+1.$$

Ainsi, pour $x$ assez grand,
$$\boxed{\sum_{i=q-m}^{q}u_i(x)\ge m u_q(x)}.$$

En appliquant cette minoration avec $m+1$ à la place de $m$, puis en majorant la somme partielle par la somme totale, on obtient $(m+1)u_q(x)\le S_{r,1}(x)$. Or Q9 donne $S_{r,1}(x)\le (1+1/m)B(x)$ pour $x$ assez grand. Il vient
$$\boxed{u_{\lfloor x\rfloor}(x)\le\frac{x^r e^x}{m}}.$$

### Q14
#### Solution

Pour tout $m\ge1$, le quotient $u_q(x)/B(x)$ est compris entre $0$ et $1/m$ pour $x$ assez grand. Il tend donc vers zéro. Par Q12, pour tout entier relatif $k$ fixé,
$$\boxed{u_{\lfloor x\rfloor+k}(x)=o(x^r e^x)}\qquad(x\to+\infty).$$

Posons $a=\lfloor r\rfloor$. Par Q11, pour $x$ assez grand, $x+r-1<t_x<x+r+1$. Comme $q\le x<q+1$, on en déduit
$$a-1\le\lfloor t_x\rfloor-q\le a+2.$$

D'après Q10, $M_x$ est donc l'un des $u_{q+j}(x)$ avec $a-1\le j\le a+2$. Leur somme, qui majore $M_x$, est un $o(B(x))$ car le nombre de décalages est fini. Ainsi,
$$\boxed{M_x=o(x^r e^x)}\qquad(x\to+\infty).$$

### Q15
#### Solution

Pour $|z|=1$ et $z\ne1$, la somme géométrique vaut $D_n=(1-z^n)/(1-z)$. Son numérateur est de module au plus $2$, donc
$$\boxed{|D_n|\le\frac{2}{|1-z|}}.$$

À $x>0$ fixé, les séries de termes positifs ou nuls $\sum_{n\ge1}u_n(x)$ et $\sum_{n\ge1}u_{n-1}(x)$ convergent par Q1. Puisque $(D_n)$ est bornée, **les deux séries $\sum_{n\ge1}D_nu_{n-1}(x)$ et $\sum_{n\ge1}D_nu_n(x)$ convergent absolument.**

### Q16
#### Solution

À $x>0$ fixé, notons $u_n=u_n(x)$. Par convergence absolue et par décalage d'indice,
$$\begin{aligned}
\sum_{n=1}^{\infty}D_n(u_{n-1}-u_n)
&=D_1u_0+\sum_{n=1}^{\infty}(D_{n+1}-D_n)u_n\\
&=\sum_{n=1}^{\infty}z^n u_n\\
&=S_{r,1}(zx).
\end{aligned}$$

La suite $(u_n)$ part de zéro, croît jusqu'à $M_x$, puis décroît vers zéro puisque $\sum u_n$ converge. Par télescopage sur les deux intervalles de monotonie,
$$\sum_{n=1}^{\infty}|u_{n-1}-u_n|=2M_x.$$

La borne de Q15 donne donc, pour tout $x>0$,
$$\boxed{|S_{r,1}(zx)|\le\frac{4M_x}{|1-z|}}.$$

Pour $z$ fixé, Q14 permet de conclure :
$$\boxed{S_{r,1}(zx)=o(x^r e^x)}\qquad(x\to+\infty).$$

### Q17
#### Solution

Posons $\xi=e^{2\pi i/p}$. Pour tout entier $n\ge1$, la somme géométrique vérifie
$$\sum_{k=0}^{p-1}\xi^{kn}=
\begin{cases}
p & \text{si }p\mid n,\\
0 & \text{sinon}.
\end{cases}$$

En effet, si $\xi^n\ne1$, le numérateur de la somme géométrique vaut $1-\xi^{np}=0$. Pour tout réel $x$, on peut sommer les séries absolument convergentes de Q1 :
$$\sum_{k=0}^{p-1}S_{r,1}(\xi^k x)
=\sum_{n=1}^{\infty}\frac{n^r x^n}{n!}\sum_{k=0}^{p-1}\xi^{kn}.$$

Seuls subsistent les indices multiples de $p$, d'où
$$\boxed{\sum_{k=0}^{p-1}S_{r,1}(\xi^k x)=pS_{r,p}(x)}.$$

À $+\infty$, le terme $k=0$ est équivalent à $B(x)$ par Q9. Chacun des $p-1$ autres termes est un $o(B(x))$ par Q16. En divisant par $p$, on obtient
$$\boxed{S_{r,p}(x)\underset{x\to+\infty}{\sim}\frac{1}{p}x^r e^x}.$$

## Partie IV — Application à une équation différentielle

### Q18
#### Solution

Si $f(t)=\sum_{n\ge0}c_nt^n$ est une solution en série entière, la dérivation terme à terme donne
$$tf''(t)-f(t)=-c_0+\sum_{n=1}^{\infty}\bigl(n(n+1)c_{n+1}-c_n\bigr)t^n.$$

Par unicité des coefficients, $c_0=0$ et $n(n+1)c_{n+1}=c_n$ pour $n\ge1$. La condition $f'(0)=1$ impose $c_1=1$. Par récurrence,
$$\boxed{c_n=\frac{1}{(n-1)!\,n!}\quad(n\ge1),\qquad c_0=0}.$$

Réciproquement, le quotient $c_{n+1}/c_n=1/(n(n+1))$ tend vers zéro. La série de ces coefficients a donc un rayon infini. Sa somme sur $\mathbb R$ vérifie l'équation par le calcul précédent et sa dérivée en zéro vaut $1$. **Cela établit l'existence et l'unicité dans la classe demandée.**

### Q19
#### Solution

Pour $n\ge1$,
$$c_n=\frac{n}{(2n)!}\binom{2n}{n}.$$

La formule de Stirling donne
$$\begin{aligned}
\binom{2n}{n}
&\sim\frac{\sqrt{4\pi n}\,(2n/e)^{2n}}{2\pi n\,(n/e)^{2n}}\\
&=\frac{4^n}{\sqrt{\pi n}}.
\end{aligned}$$

Par conséquent,
$$\boxed{c_n\underset{n\to\infty}{\sim}\frac{\sqrt n\,4^n}{\sqrt\pi\,(2n)!}}.$$

### Q20
#### Solution

Posons $b_0=0$ et $b_n=\sqrt n\,4^n/(\sqrt\pi\,(2n)!)$ pour $n\ge1$. Ces coefficients sont strictement positifs dès le rang $1$. Le quotient
$$\frac{b_{n+1}}{b_n}=\frac{4\sqrt{1+1/n}}{(2n+2)(2n+1)}$$
tend vers zéro, donc la série entière de coefficients $b_n$ a un rayon infini. Comme $c_n\sim b_n$ par Q19, le lemme admis donne
$$f(t)\underset{t\to+\infty}{\sim}\sum_{n=1}^{\infty}b_nt^n.$$

Pour $t\ge0$, on reconnaît
$$\sum_{n=1}^{\infty}b_nt^n=\frac{1}{\sqrt{2\pi}}S_{1/2,2}(2\sqrt t).$$

L'énoncé $H_{1/2,2}$ appliqué en $2\sqrt t$ donne donc
$$\boxed{f(t)\underset{t\to+\infty}{\sim}\frac{t^{1/4}}{2\sqrt\pi}\,e^{2\sqrt t}}.$$

## Bilan

Pour tout $r>0$, la normalisation de $S_{r,1}(x)$ par $x^r e^x$ en fait un moment qui tend vers $1$. La négligeabilité du terme maximal permet ensuite d'isoler la contribution des multiples de $p$, avec le facteur $1/p$. L'application à l'équation différentielle repose sur le cas précis $r=1/2$, $p=2$ et sur la comparaison des coefficients donnée par la formule de Stirling.
