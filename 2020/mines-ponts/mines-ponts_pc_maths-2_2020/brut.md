# Mines-Ponts PC — Maths 2 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème « Approximation par des exponentielles-polynômes » comporte 23 questions, pour une durée de 3 heures sans calculatrice. La partie I établit une formule de sommation et une identité de projection orthogonale. La partie II construit les polynômes de Laguerre pour le poids $x^\alpha e^{-x}$. La partie III combine ces résultats pour approcher des fonctions sur la demi-droite, puis des fonctions paires à support compact sur $\mathbb R$.

## Partie I — Résultats préliminaires

**I.1. Étude d’une série entière**

### Q1
#### Solution

Pour $x>0$, la fonction $t\mapsto t^{x-1}e^{-t}$ est continue sur $]0,+\infty[$. En $0^+$, elle est équivalente à $t^{x-1}$, intégrable puisque $x-1>-1$. En $+\infty$, elle est un $o(e^{-t/2})$ par comparaison des croissances. L’intégrale converge donc aux deux bornes. L’intégrande étant strictement positif, notamment sur $[1,2]$, on a
$$\boxed{0<\Gamma(x)<+\infty\qquad(x>0).}$$

### Q2
#### Solution

Pour $0<a<b$, une intégration par parties sur $[a,b]$ donne
$$\int_a^b t^x e^{-t}\,dt
=\big[-t^xe^{-t}\big]_a^b+x\int_a^b t^{x-1}e^{-t}\,dt.$$
Le terme $t^xe^{-t}$ tend vers zéro en $0^+$ puisque $x>0$, et en $+\infty$ par croissance comparée. Les deux intégrales impropres convergent d’après Q1. En passant aux limites, on obtient
$$\boxed{\Gamma(x+1)=x\Gamma(x).}$$

### Q3
#### Solution

Les coefficients $a_n=\Gamma(n+\alpha+1)/n!$ sont strictement positifs. Par Q2,
$$\frac{a_{n+1}}{a_n}=\frac{n+\alpha+1}{n+1}\longrightarrow 1.$$
La règle de d’Alembert appliquée aux termes $a_n|x|^n$ donne la convergence si $|x|<1$ et la divergence si $|x|>1$. Ainsi $\boxed{R=1}$.

### Q4
#### Solution

Fixons $|x|<1$. La somme partielle jusqu’au rang $N$ est l’intégrale sur $]0,+\infty[$ de la fonction
$$S_N(t)=t^\alpha e^{-t}\sum_{n=0}^N\frac{(xt)^n}{n!}.$$
Celle-ci converge simplement vers $t^\alpha e^{-(1-x)t}$ et vérifie
$$|S_N(t)|\le t^\alpha e^{-(1-|x|)t}.$$
Ce majorant est intégrable par Q1 et le changement de variable $u=(1-|x|)t$. Le théorème de convergence dominée donne donc
$$\sum_{n=0}^{\infty}a_nx^n=\int_0^\infty t^\alpha e^{-(1-x)t}\,dt.$$
Le changement de variable $u=(1-x)t$ fournit
$$\boxed{\sum_{n=0}^{\infty}a_nx^n=\frac{\Gamma(\alpha+1)}{(1-x)^{\alpha+1}}\qquad(-1<x<1).}$$

**I.2. Projections orthogonales**

### Q5
#### Solution

Puisque $F$ est de dimension finie, $E=F\oplus F^\perp$. **La projection orthogonale $\pi_F$ sur $F$ associe à $x\in E$ l’unique vecteur $y\in F$ tel que $x-y\in F^\perp$.**

### Q6
#### Solution

Posons $y=\sum_{i=1}^n\langle x,e_i\rangle e_i$. Ce vecteur appartient à $F$. Par orthonormalité, pour tout $j$ de $1$ à $n$,
$$\langle x-y,e_j\rangle
=\langle x,e_j\rangle-\sum_{i=1}^n\langle x,e_i\rangle\delta_{ij}=0.$$
Ainsi $x-y$ est orthogonal à une base de $F$, donc à $F$. Par Q5,
$$\boxed{\pi_F(x)=\sum_{i=1}^n\langle x,e_i\rangle e_i.}$$

### Q7
#### Solution

Les vecteurs $\pi_F(x)$ et $x-\pi_F(x)$ sont orthogonaux et de somme $x$. Le théorème de Pythagore s’applique. Or, par Q6 et l’orthonormalité de la base, $\|\pi_F(x)\|^2=\sum_{i=1}^n\langle x,e_i\rangle^2$. D’où
$$\boxed{\|x-\pi_F(x)\|^2=\|x\|^2-\sum_{i=1}^n\langle x,e_i\rangle^2.}$$

## Partie II — Polynômes de Laguerre

On fixe $\alpha>-1$ et l’on écrit $w_\alpha(x)=x^\alpha e^{-x}$ pour $x>0$.

### Q8
#### Solution

En développant l’inégalité $(|a|-|b|)^2\ge 0$, on obtient
$$\boxed{|ab|\le\frac{a^2+b^2}{2}.}$$

### Q9
#### Solution

Pour $f,g\in E_\alpha$, Q8 donne
$$w_\alpha(x)|f(x)g(x)|\le\frac{w_\alpha(x)}2\big(f(x)^2+g(x)^2\big).$$
Le majorant est intégrable par définition de $E_\alpha$. **L’intégrale de $w_\alpha fg$ est donc absolument convergente.**

### Q10
#### Solution

La fonction nulle appartient à $E_\alpha$. Soient $f,g\in E_\alpha$ et $\lambda,\mu\in\mathbb R$. La fonction $\lambda f+\mu g$ est continue et
$$w_\alpha(\lambda f+\mu g)^2
=\lambda^2w_\alpha f^2+2\lambda\mu w_\alpha fg+\mu^2w_\alpha g^2.$$
Les trois termes sont intégrables par définition de $E_\alpha$ et par Q9. **Ainsi $E_\alpha$ est un sous-espace vectoriel de $C([0,+\infty[,\mathbb R)$.**

### Q11
#### Solution

Pour tout $j\in\mathbb N$, le monôme $x\mapsto x^j$ est continu et
$$\int_0^\infty w_\alpha(x)x^{2j}\,dx=\Gamma(2j+\alpha+1)<+\infty,$$
puisque $2j+\alpha+1>0$. Par Q10, toute combinaison linéaire finie de ces monômes appartient à $E_\alpha$ : **toutes les fonctions polynomiales sont donc dans $E_\alpha$.**

### Q12
#### Solution

On a $\varphi_n(x)=x^{n+\alpha}e^{-x}$ et $\psi_n(x)=x^{-\alpha}e^x\varphi_n^{(n)}(x)$. En utilisant $(ue^{-x})'=(u'-u)e^{-x}$ et $(ue^{-x})''=(u''-2u'+u)e^{-x}$, on trouve successivement
$$\boxed{\psi_0(x)=1,}$$
$$\boxed{\psi_1(x)=\alpha+1-x,}$$
$$\boxed{\psi_2(x)=x^2-2(\alpha+2)x+(\alpha+2)(\alpha+1).}$$

### Q13
#### Solution

Notons $c_{n,j}=\prod_{\ell=0}^{j-1}(n+\alpha-\ell)$, avec $c_{n,0}=1$. En dérivant $j$ fois la puissance et $n-j$ fois l’exponentielle dans la formule de Leibniz, il vient, après multiplication par $x^{-\alpha}e^x$,
$$\psi_n(x)=\sum_{j=0}^n\binom nj c_{n,j}(-1)^{n-j}x^{n-j}.$$
C’est un polynôme. Seul le terme $j=0$ contient $x^n$ : **$\psi_n$ est de degré $n$ et de coefficient dominant $(-1)^n$.** L’expression donne son prolongement polynomial en zéro.

### Q14
#### Solution

L’intégrale définissant $\langle f,g\rangle$ existe par Q9. Elle est symétrique, bilinéaire par linéarité de l’intégrale, et $\langle f,f\rangle\ge 0$. Si $\langle f,f\rangle=0$, la fonction $w_\alpha f^2$, continue et positive ou nulle sur $]0,+\infty[$, y est identiquement nulle. Comme $w_\alpha(x)>0$ pour $x>0$, $f$ est nulle sur cet intervalle, puis aussi en zéro par continuité. **La forme $\langle\cdot,\cdot\rangle$ est donc un produit scalaire.**

### Q15
#### Solution

Pour $0\le k\le n-1$, la formule de Leibniz donne
$$\varphi_n^{(k)}(x)=e^{-x}\sum_{j=0}^k\binom kj(-1)^{k-j}c_{n,j}x^{n+\alpha-j}.$$
Tous les exposants des puissances de $x$ sont supérieurs ou égaux à $n+\alpha-k\ge\alpha+1>0$. Chaque terme tend donc vers zéro en $0^+$. En divisant par $e^{-x/2}$, chaque terme devient, à une constante près, une puissance de $x$ multipliée par $e^{-x/2}$, de limite nulle en $+\infty$. Ainsi
$$\boxed{\lim_{x\to0^+}\varphi_n^{(k)}(x)=0,}$$
$$\boxed{\varphi_n^{(k)}(x)=o(e^{-x/2})\quad(x\to+\infty).}$$

### Q16
#### Solution

L’identité $w_\alpha\psi_n=\varphi_n^{(n)}$ ramène le produit scalaire à l’intégrale de $\psi_m\varphi_n^{(n)}$. Sur un segment $[a,b]\subset ]0,+\infty[$, intégrons par parties $n$ fois. Les termes de bord sont, au signe près,
$$\big[\psi_m^{(j)}\varphi_n^{(n-1-j)}\big]_a^b\qquad(0\le j<n).$$
Ils tendent vers zéro aux deux bornes par Q15 : chaque $\psi_m^{(j)}$ est polynomiale, donc bornée près de zéro et de croissance au plus polynomiale à l’infini. L’intégrale restante converge absolument, son intégrande étant le produit d’un polynôme par $x^{n+\alpha}e^{-x}$, avec $n+\alpha>-1$. D’où, également pour $n=0$ sans intégration par parties,
$$\boxed{\langle\psi_m,\psi_n\rangle=(-1)^n\int_0^\infty\psi_m^{(n)}(x)\varphi_n(x)\,dx.}$$
Si $m<n$, la dérivée $\psi_m^{(n)}$ est nulle par Q13. Le cas $m>n$ suit par symétrie. **La famille $(\psi_n)_{n\in\mathbb N}$ est orthogonale.**

### Q17
#### Solution

Par Q13, $\psi_n^{(n)}=(-1)^n n!$. La formule de Q16 avec $m=n$ donne
$$\|\psi_n\|_\alpha^2=n!\int_0^\infty x^{n+\alpha}e^{-x}\,dx.$$
Ainsi,
$$\boxed{\|\psi_n\|_\alpha^2=n!\,\Gamma(n+\alpha+1).}$$

## Partie III — Approximation

### Q18
#### Solution

Soit $f_k(x)=e^{-kx}$. Ses dérivées sont bornées sur la demi-droite, y compris pour $k=0$. Les intégrations par parties de Q16 s’appliquent donc avec $f_k$ à la place de $\psi_m$ : les termes de bord sont nuls par Q15. En posant $b_{k,n}=\langle f_k,\psi_n\rangle$, on obtient
$$
\begin{aligned}
b_{k,n}
&=(-1)^n\int_0^\infty f_k^{(n)}(x)\varphi_n(x)\,dx\\
&=k^n\int_0^\infty x^{n+\alpha}e^{-(k+1)x}\,dx\\
&=\frac{k^n\Gamma(n+\alpha+1)}{(k+1)^{n+\alpha+1}},
\end{aligned}
$$
par le changement de variable $u=(k+1)x$. Au rang $n=0$, le facteur $k^0$ vaut $1$.

Posons $r_k=(k/(k+1))^2$. Par Q17, le terme à sommer est
$$\frac{b_{k,n}^2}{\|\psi_n\|_\alpha^2}
=\frac{a_n r_k^n}{(k+1)^{2(\alpha+1)}}.$$
Comme $0\le r_k<1$, la série converge par Q3. Sa somme est donnée par Q4. En utilisant $(k+1)^2(1-r_k)=2k+1$, on trouve
$$\boxed{\sum_{n=0}^\infty\frac{\langle f_k,\psi_n\rangle^2}{\|\psi_n\|_\alpha^2}
=\frac{\Gamma(\alpha+1)}{(2k+1)^{\alpha+1}}.}$$

### Q19
#### Solution

Les $\psi_n/\|\psi_n\|_\alpha$, pour $0\le n\le N$, forment une base orthonormale de $V_N$. Par Q7,
$$\|f_k-\pi_N(f_k)\|_\alpha^2
=\|f_k\|_\alpha^2-\sum_{n=0}^N\frac{\langle f_k,\psi_n\rangle^2}{\|\psi_n\|_\alpha^2}.$$
Or, par le changement de variable $u=(2k+1)x$,
$$\int_0^\infty x^\alpha e^{-(2k+1)x}\,dx=\frac{\Gamma(\alpha+1)}{(2k+1)^{\alpha+1}}.$$
Le membre de gauche est $\|f_k\|_\alpha^2$ et le membre de droite est la somme de Q18. L’erreur au carré tend donc vers zéro, d’où
$$\boxed{\lim_{N\to\infty}\|f_k-\pi_N(f_k)\|_\alpha=0.}$$

### Q20
#### Solution

Pour $\varepsilon>0$, choisissons par Q19 un entier $N$ tel que $\|f_k-\pi_N(f_k)\|_\alpha\le\varepsilon$. Puisque $V_N$ est engendré par des polynômes, **$p=\pi_N(f_k)$ est un élément de $\mathcal P$ qui convient.**

### Q21
#### Solution

La fonction $g(t)=f(-\ln t)$ est continue sur $]0,1]$. Puisque $f$ tend vers zéro à l’infini, elle se prolonge continûment par $g(0)=0$. Posons $\delta=\varepsilon/\sqrt{\Gamma(\alpha+1)}$. Par le théorème d’approximation admis, il existe un polynôme $q(t)=\sum_{k=0}^n\lambda_k t^k$ tel que $|g(t)-q(t)|\le\delta$ sur $[0,1]$.

En prenant $t=e^{-x}$, on obtient, pour tout $x\ge0$,
$$\left|f(x)-\sum_{k=0}^n\lambda_k f_k(x)\right|\le\delta.$$
Le poids $w_\alpha$ a pour intégrale $\Gamma(\alpha+1)$. L’intégration de l’inégalité au carré contre ce poids, puis la prise de la racine carrée, donnent
$$\boxed{\left\|f-\sum_{k=0}^n\lambda_k f_k\right\|_\alpha\le\varepsilon.}$$

### Q22
#### Solution

Par Q21, choisissons $F=\sum_{k=0}^n\lambda_k f_k$ tel que $\|f-F\|_\alpha\le\varepsilon/2$. Posons $S=\sum_{k=0}^n|\lambda_k|$. Par Q20, pour chaque $k\le n$, il existe $p_k\in\mathcal P$ tel que
$$\|f_k-p_k\|_\alpha\le\frac{\varepsilon}{2(1+S)}.$$
Alors $p=\sum_{k=0}^n\lambda_k p_k$ est polynomial et l’inégalité triangulaire donne
$$
\begin{aligned}
\|f-p\|_\alpha
&\le\|f-F\|_\alpha+\sum_{k=0}^n|\lambda_k|\,\|f_k-p_k\|_\alpha\\
&\le\frac{\varepsilon}{2}+\frac{S\varepsilon}{2(1+S)}
\le\varepsilon.
\end{aligned}
$$
**Ce polynôme $p$ réalise l’approximation demandée.**

### Q23
#### Solution

La fonction $f(t)=h(\sqrt t)e^{t/2}$ est continue sur $[0,+\infty[$ et nulle pour $t>A^2$. Appliquons Q22 avec $\alpha=-1/2>-1$ : il existe un polynôme $q$ tel que $\|f-q\|_{-1/2}\le\sqrt{\varepsilon}$. Posons $p(x)=q(x^2)$ sur $\mathbb R$. Par parité puis par le changement de variable $t=x^2$ sur la demi-droite,
$$
\begin{aligned}
\int_{\mathbb R}\big(h(x)-p(x)e^{-x^2/2}\big)^2\,dx
&=2\int_0^\infty\big(h(x)-q(x^2)e^{-x^2/2}\big)^2\,dx\\
&=\int_0^\infty t^{-1/2}e^{-t}\big(f(t)-q(t)\big)^2\,dt\\
&=\|f-q\|_{-1/2}^2.
\end{aligned}
$$
Ainsi, **le polynôme pair $p(x)=q(x^2)$ vérifie bien**
$$\boxed{\int_{-\infty}^{+\infty}\big(h(x)-p(x)e^{-x^2/2}\big)^2\,dx\le\varepsilon.}$$

## Bilan

L’identité de Q18 fait coïncider, pour chaque $f_k$, la somme des carrés des coefficients dans la famille normalisée de Laguerre avec la norme au carré. Elle fournit l’approximation polynomiale des exponentielles. Le passage par $t=e^{-x}$ étend cette approximation en norme pondérée aux fonctions continues de limite nulle ; le passage par $t=x^2$ donne l’approximation gaussienne de Q23.
