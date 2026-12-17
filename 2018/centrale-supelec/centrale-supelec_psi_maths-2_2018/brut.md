# Centrale-Supélec PSI — Maths 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrices autorisées. La partie I (Q1 à Q13) relie les moments d’une variable aléatoire discrète à l’espérance de son exponentielle. Les parties II (Q14 à Q31) et III (Q32 à Q38) construisent respectivement une suite réelle et une fonction réelle, non nulles, dont tous les moments sont nuls. Le préambule autorise les sommations par lignes, colonnes et diagonales d’une famille absolument sommable.

## Partie I — Moments d’une variable aléatoire

### Q1
#### Solution
Soient $1\le k\le n$ et $x=X(\omega)$. Si $0<x\le1$, alors $x^k\le1$. Si $x\ge1$, alors $x^k\le x^n$. Dans les deux cas,
$$\boxed{0\le X^k\le1+X^n.}$$

### Q2
#### Solution
La variable $1+X^n$ admet pour espérance $1+m_n(X)$. Par comparaison des séries à termes positifs définissant les espérances, Q1 donne $m_k(X)\le1+m_n(X)$ pour $1\le k<n$. **Tous les moments demandés existent.**

### I.A – Fonction génératrice des moments

### Q3
#### Solution
La série entière définissant $M_X$ se dérive terme à terme sur son intervalle ouvert de convergence. En évaluant sa dérivée d’ordre $n$ en zéro, on obtient
$$\boxed{m_n(X)=M_X^{(n)}(0)\qquad(n\in\mathbb N).}$$
La suite des moments est donc déterminée de manière unique.

### Q4
#### Solution
Notons $x_j$ les valeurs de $X$ et $\pi_j=\mathbb P(X=x_j)$. Pour $|t|<R_X$, posons $u_{n,j}=\pi_j(tx_j)^n/n!$. Pour chaque $n$, la somme sur $j$ des $|u_{n,j}|$ vaut $m_n(X)|t|^n/n!$. La somme de ces quantités sur $n$ est finie, puisque $|t|<R_X$. Le préambule permet donc l’échange :
$$\begin{aligned}
M_X(t)&=\sum_j\pi_j\sum_{n=0}^{\infty}\frac{(tx_j)^n}{n!}\\
&=\sum_j\pi_j e^{tx_j}.
\end{aligned}$$
Cette dernière série de termes positifs converge : $e^{tX}$ admet une espérance et
$$\boxed{M_X(t)=\mathbb E(e^{tX}).}$$

### Q5
#### Solution
Fixons $0<s<R$. Pour tout $n$, la variable $(sX)^n/n!$ est positive et majorée par $e^{sX}$, d’espérance finie. Ainsi tous les $m_n(X)$ existent. Pour tout $N$,
$$\sum_{n=0}^N m_n(X)\frac{s^n}{n!}
=\mathbb E\left(\sum_{n=0}^N\frac{(sX)^n}{n!}\right)
\le\mathbb E(e^{sX}).$$
Ces sommes partielles positives et croissantes sont bornées. La série converge donc en tout $s\in]0,R[$, d’où **$R_X\ge R$**. Q4 donne alors
$$\boxed{M_X(t)=\mathbb E(e^{tX})\qquad(|t|<R).}$$

### Q6
#### Solution
Posons $\rho=\min(R_X,R_Y)$. Pour $|t|<\rho$, les variables $e^{tX}$ et $e^{tY}$ sont indépendantes et intégrables d’après Q4. Leur produit est intégrable et son espérance est le produit de leurs espérances. Comme ce produit de variables vaut $e^{t(X+Y)}$, Q5 appliquée à $X+Y$ assure **l’existence des moments de tous ordres** et donne
$$\boxed{M_{X+Y}(t)=M_X(t)M_Y(t)\qquad(|t|<\rho).}$$

### I.B – Exemples

Les preuves de Q1 à Q6 valent aussi pour des variables à valeurs dans $[0,+\infty[$, avec la convention $X^0=1$.

### I.B.1) Loi de Poisson

### Q7
#### Solution
Pour $\lambda>0$ et $p\in\mathbb N$, le terme d’indice $k\ge1$ de la série du moment est $u_k=e^{-\lambda}k^p\lambda^k/k!$. Or
$$\frac{u_{k+1}}{u_k}=\frac{\lambda}{k+1}\left(1+\frac1k\right)^p\xrightarrow[k\to\infty]{}0.$$
Le critère de d’Alembert donne la convergence. **$Z$ admet des moments de tous ordres.** Si l’on autorise le paramètre $\lambda=0$, alors $Z=0$ presque sûrement et la conclusion subsiste.

### Q8
#### Solution
Pour tout $t\in\mathbb R$, la formule de transfert donne
$$\begin{aligned}
\mathbb E(e^{tZ})&=e^{-\lambda}\sum_{k=0}^\infty\frac{(\lambda e^t)^k}{k!}\\
&=\exp\bigl(\lambda(e^t-1)\bigr).
\end{aligned}$$
Par Q5, $R_Z=+\infty$ et
$$\boxed{M_Z(t)=\exp\bigl(\lambda(e^t-1)\bigr).}$$
Puisque $M_Z'(t)=\lambda e^t M_Z(t)$ et $M_Z(0)=1$, une seconde dérivation et Q3 donnent
$$\boxed{m_1(Z)=\lambda,\qquad m_2(Z)=\lambda+\lambda^2.}$$

### I.B.2) Somme de variables de Bernoulli

### Q9
#### Solution
Le paramètre vérifie $0\le\lambda/n\le1$. Pour chaque $i$, l’espérance de $e^{tX_i}$ vaut $1-\lambda/n+(\lambda/n)e^t$. Par indépendance mutuelle et puisque $S_n$ est à support fini,
$$\boxed{M_{S_n}(t)=\left(1+\frac{\lambda}{n}(e^t-1)\right)^n\qquad(t\in\mathbb R).}$$

### Q10
#### Solution
À $t$ fixé, posons $c=\lambda(e^t-1)$. On a $n\ln(1+c/n)\to c$ par développement du logarithme en zéro. Par continuité de l’exponentielle,
$$\boxed{\lim_{n\to\infty}M_{S_n}(t)=\exp\bigl(\lambda(e^t-1)\bigr).}$$

### Q11
#### Solution
D’après Q8, **la limite est exactement $M_Z(t)$ pour tout $t$ réel** : on retrouve la génératrice de la loi de Poisson de paramètre $\lambda$. Les deux premiers moments se comparent aussi directement : $S_n$ a pour espérance $\lambda$ et pour variance $\lambda(1-\lambda/n)$, par indépendance. Son moment d’ordre deux tend donc vers $\lambda+\lambda^2=m_2(Z)$.

### I.B.3) Loi uniforme discrète

### Q12
#### Solution
$Y_n$ prend les valeurs $k/n$, pour $1\le k\le n$, avec probabilité $1/n$. Ainsi
$$M_{Y_n}(t)=\frac1n\sum_{k=1}^n e^{tk/n}.$$
On a **$M_{Y_n}(0)=1$**. Pour $t\ne0$, la somme géométrique de raison $e^{t/n}$ donne
$$\boxed{M_{Y_n}(t)=\frac{e^t-1}{n(1-e^{-t/n})}.}$$

### Q13
#### Solution
La somme de Q12 est une somme de Riemann de la fonction continue $u\mapsto e^{tu}$ sur $[0,1]$. Sa limite est $\int_0^1 e^{tu}\,du$. Elle vaut **$1$ pour $t=0$** et
$$\boxed{\lim_{n\to\infty}M_{Y_n}(t)=\frac{e^t-1}{t}\qquad(t\ne0).}$$

## Partie II — Moments d’une suite numérique

### II.A – Étude d’une fonction

### Q14
#### Solution
Sur $]-\infty,1[$, posons $s=\sqrt{1-x}$. L’exposant de $\varphi(x)$ s’écrit $s-1/s$, qui tend vers $-\infty$ quand $x\to1^-$. Ainsi $\varphi(x)\to0=\varphi(1)$. La branche de gauche est de classe $C^\infty$ par composition et celle de droite est constante. **$\varphi$ est continue sur $\mathbb R$ et $C^\infty$ sur $\mathbb R\setminus\{1\}$.**

### Q15
#### Solution
Comme $ds/dx=-1/(2s)$, pour $x<1$,
$$\varphi'(x)=-\frac{1+s^2}{2s^3}e^{s-1/s}.$$
L’exponentielle $e^{-1/s}$ l’emporte sur toute puissance de $1/s$ quand $s\to0^+$, d’où **$\lim_{x\to1^-}\varphi'(x)=0$**. À droite, la dérivée est nulle. La continuité en $1$ et le théorème de la limite de la dérivée donnent $\varphi'(1)=0$ et **$\varphi\in C^1(\mathbb R)$**.

### Q16
#### Solution
Posons $R_0(s)=1$. Si $\varphi^{(p)}(x)=R_p(s)e^{s-1/s}$ sur $x<1$, la dérivation donne la même forme à l’ordre suivant avec
$$R_{p+1}(s)=-\frac{1}{2s}\left(R_p'(s)+(1+s^{-2})R_p(s)\right).$$
Par récurrence, $R_p$ est une somme finie de puissances entières de $s$, à coefficients réels. Il s’écrit donc $P_p/Q_p$ avec $P_p,Q_p\in\mathbb R[X]$ et $Q_p$ une puissance de $X$, non nulle pour $s>0$. Ainsi
$$\boxed{\varphi^{(p)}(x)=\frac{P_p(\sqrt{1-x})}{Q_p(\sqrt{1-x})}\exp\left(\frac{-x}{\sqrt{1-x}}\right)\qquad(x<1).}$$

### Q17
#### Solution
Il existe $d\in\mathbb N$ tel que $R_p(s)=O(s^{-d})$ au voisinage de $0^+$. Or $s^{-d}e^{-1/s}\to0$ et $e^s\to1$. Ainsi
$$\boxed{\lim_{x\to1^-}\varphi^{(p)}(x)=0\qquad(p\ge1).}$$

### Q18
#### Solution
Supposons $\varphi$ de classe $C^{p-1}$ sur $\mathbb R$, pour $p\ge1$. La dérivée de $\varphi^{(p-1)}$ sur chaque côté de $1$ tend vers zéro en $1$, par Q17 à gauche et par constance à droite. Le théorème de la limite de la dérivée assure le raccord $C^p$ avec $\varphi^{(p)}(1)=0$. Par récurrence à partir de Q14,
$$\boxed{\varphi\in C^\infty(\mathbb R),\qquad \varphi^{(p)}(1)=0\quad(p\ge1).}$$

### II.B – Développements en série

### Q19
#### Solution
En substituant $-x/\sqrt{1-x}$ dans la série de l’exponentielle, convergente en tout réel, on obtient
$$\boxed{\varphi(x)=\sum_{q=0}^\infty\frac{(-1)^q}{q!}x^q(1-x)^{-q/2}\qquad(|x|<1).}$$

### Q20
#### Solution
Posons $a=q/2>0$. Dans le développement du binôme de $(1-x)^{-a}$ pour $|x|<1$, le coefficient de $x^p$ est $a(a+1)\cdots(a+p-1)/p!$ pour $p\ge1$, et vaut $1$ pour $p=0$. C’est précisément $H_p(a+p-1)$, d’où
$$\boxed{(1-x)^{-q/2}=\sum_{p=0}^\infty H_p\left(\frac q2+p-1\right)x^p.}$$

### Q21
#### Solution
Le terme $q=0$ de Q19 vaut $1$. Dans les autres termes, appliquons Q20 et posons $i=q-1$, $j=p$. Le terme obtenu est
$$a_{i,j}(x)=\frac{(-1)^{i+1}}{(i+1)!}H_j\left(\frac{i-1}{2}+j\right)x^{i+j+1}.$$
Sans changer l’ordre des sommes, on a donc
$$\boxed{\varphi(x)=1+\sum_{i=0}^{\infty}\left(\sum_{j=0}^{\infty}a_{i,j}(x)\right)\qquad(|x|<1).}$$

### Q22
#### Solution
Posons $r=|x|$. Le coefficient de Hilbert de Q21 est positif car, dans Q20, $a=(i+1)/2>0$. En appliquant Q20 à $r$, on obtient
$$\sum_{j=0}^\infty |a_{i,j}(x)|=\frac{r^{i+1}}{(i+1)!}(1-r)^{-(i+1)/2}.$$
La somme sur $i$ est la série de l’exponentielle privée de son terme constant :
$$\boxed{\sum_{i=0}^\infty\sum_{j=0}^\infty |a_{i,j}(x)|=\exp\left(\frac{|x|}{\sqrt{1-|x|}}\right)-1.}$$

### Q23
#### Solution
Q22 justifie la sommation par diagonales du préambule. Pour obtenir le coefficient de $x^n$, $n\ge1$, on doit prendre $i+j=n-1$. Si $j=k$, alors $i=n-1-k$ et $(i-1)/2+j=(n+k)/2-1$. Ainsi $\varphi(x)=\sum_{n=0}^\infty a_nx^n$ sur $]-1,1[$, avec **$a_0=1$** et
$$\boxed{a_n=\sum_{k=0}^{n-1}\frac{(-1)^{n-k}}{(n-k)!}H_k\left(\frac{n+k}{2}-1\right)\qquad(n\ge1).}$$

### II.C – Un prolongement dans $\mathbb C$

### Q24
#### Solution
Pour $r=|z|<1$, l’inégalité triangulaire appliquée à chaque diagonale donne
$$\sum_{n=0}^\infty |a_n|r^n\le1+\sum_{i=0}^\infty\sum_{j=0}^\infty |a_{i,j}(r)|.$$
Le majorant est fini par Q22. **La série converge absolument en tout $z\in\mathcal D$.**

### Q25
#### Solution
La série dérivée formellement $p$ fois a le même rayon de convergence que la série initiale, donc un rayon au moins égal à $1$. Son coefficient de degré $n$ est $b_{n,p}=\frac{(n+p)!}{n!}a_{n+p}$. **La série définissant $\Phi_p$ converge sur $\mathcal D$** et, par dérivation terme à terme de l’égalité de Q23 sur l’intervalle réel,
$$\boxed{\Phi_p(x)=\varphi^{(p)}(x)\qquad(-1<x<1).}$$

### Q26
#### Solution
D’après Q18, $\varphi^{(p)}$ est continue sur le segment $[-1,1]$ pour tout $p\in\mathbb N$. **Elle est donc bornée sur $]-1,1[$.** La bornitude de $\Phi_p$ sur tout le disque est admise séparément.

### Q27
#### Solution
À $0<r<1$ fixé, $\sum_k|b_{k,p}|r^k$ converge par Q25. La série de terme $b_{k,p}r^k e^{i(k-n)\theta}$ converge donc normalement sur $[0,2\pi]$. Son intégration terme à terme est licite. La moyenne de $e^{i(k-n)\theta}$ sur cet intervalle est nulle pour $k\ne n$, égale à $1$ pour $k=n$. Il reste
$$\boxed{\frac1{2\pi}\int_0^{2\pi}\Phi_p(re^{i\theta})e^{-in\theta}\,d\theta=\frac{(n+p)!}{n!}a_{n+p}r^n.}$$

### Q28
#### Solution
Posons $B_p=\sup_{z\in\mathcal D}|\Phi_p(z)|<\infty$. Pour $p,n\ge1$, Q27 donne $|b_{n,p}|r^n\le B_p$. À indices fixés, faisons tendre $r$ vers $1$ : $|b_{n,p}|\le B_p$. Pour $m=n+p\ge2p$, chacun des $p$ facteurs de $m!/(m-p)!$ est au moins $m/2$. Il vient
$$\boxed{|a_m|\le\frac{2^p B_p}{m^p}\qquad(m\ge 2p,\ p\ge1).}$$
On peut prendre $N_p=2p$ et $K_p=2^pB_p$ pour $p\ge1$. Pour $p=0$, la borne à l’ordre $1$ suffit, avec $N_0=2$ et $K_0=K_1$.

### Q29
#### Solution
La norme uniforme de $x\mapsto a_nx^n$ sur $[0,1]$ vaut $|a_n|$. Ces normes sont sommables par Q28 à l’ordre $2$. Il y a donc **convergence normale sur $[0,1]$**. La somme est continue sur ce segment et coïncide avec $\varphi$ sur $[0,1[$. Par continuité en $1$,
$$\boxed{\sum_{n=0}^\infty a_n=\varphi(1)=0.}$$

### Q30
#### Solution
Pour $p\ge1$ fixé et $n$ assez grand, Q28 à l’ordre $p+2$ donne
$$|b_{n,p}|\le(n+p)^p\frac{K_{p+2}}{(n+p)^{p+2}}=\frac{K_{p+2}}{(n+p)^2}.$$
Cette borne sommable majore $|b_{n,p}x^n|$ sur $[0,1]$, d’où la **convergence normale**. La somme continue coïncide sur $[0,1[$ avec $\varphi^{(p)}$ par Q25. À la limite en $1$, Q18 donne
$$\boxed{\sum_{n=0}^\infty\frac{(n+p)!}{n!}a_{n+p}=0.}$$

### Q31
#### Solution
Par Q28 à l’ordre $p+2$, la série $\sum_n n^p a_n$ converge absolument. Posons $F_0(T)=1$ et $F_j(T)=T(T-1)\cdots(T-j+1)$ pour $j\ge1$. Q29 donne $\sum_n F_0(n)a_n=0$. Pour $j\ge1$, Q30 réindexée donne $\sum_n F_j(n)a_n=0$, puisque $F_j(n)=0$ pour $0\le n<j$.

Les $F_0,\ldots,F_p$, de degrés respectifs $0,\ldots,p$ et unitaires, forment une base des polynômes de degré au plus $p$. En décomposant $T^p$ dans cette base puis en sommant, on obtient
$$\boxed{\sum_{n=0}^\infty n^p a_n=0\qquad(p\in\mathbb N).}$$
**La suite n’est pas nulle**, car $a_0=1$.

## Partie III — Moments d’une fonction

### III.A – Étude d’une fonction à valeurs dans $\mathbb C$

### Q32
#### Solution
Pour $x>0$, $|\theta(x)|=\exp(-(\ln x)^2/(4\pi^2))$. Comme $\ln x\to-\infty$ lorsque $x\to0^+$,
$$\boxed{\lim_{x\to0^+}|\theta(x)|=0.}$$

### Q33
#### Solution
Posons $h(T)=-T^2/(4\pi^2)+iT/(2\pi)$. Sur $]0,+\infty[$, $\theta(x)=e^{h(\ln x)}$ est $C^\infty$ par composition et $\theta'(x)=x^{-1}h'(\ln x)\theta(x)$. Prenons $P_0=1$. En dérivant $x^{-n}P_n(\ln x)\theta(x)$, on obtient la formule à l’ordre $n+1$ avec
$$P_{n+1}=P_n'+(h'-n)P_n.$$
Cette récurrence définit des polynômes complexes, d’où
$$\boxed{\theta^{(n)}(x)=x^{-n}P_n(\ln x)\theta(x)\qquad(x>0).}$$

### Q34
#### Solution
Avec $y=-\ln x$, on a $y\to+\infty$ et
$$|\theta^{(n)}(e^{-y})|=|P_n(-y)|\exp\left(ny-\frac{y^2}{4\pi^2}\right).$$
Pour $y$ assez grand, l’exposant est au plus $-y^2/(8\pi^2)$ ; l’exponentielle domine donc la croissance polynomiale. Ainsi **$|\theta^{(n)}(x)|\to0$ quand $x\to0^+$.**

### Q35
#### Solution
$\theta$ est continue en zéro par Q32 et identiquement nulle à gauche de zéro. À chaque ordre, les dérivées de la branche de droite tendent vers zéro d’après Q34. En appliquant par récurrence le théorème de la limite de la dérivée aux parties réelle et imaginaire, on obtient
$$\boxed{\theta\in C^\infty(\mathbb R,\mathbb C),\qquad \theta^{(n)}(0)=0\quad(n\in\mathbb N).}$$

### III.B – Étude d’une intégrale

### Q36
#### Solution
La valeur absolue de l’intégrande est majorée par $e^{-(t-p\pi)^2}$, intégrable sur $\mathbb R$. En posant $u=t-p\pi$ et en utilisant $\sin(u+p\pi)=(-1)^p\sin u$, on obtient
$$I_p=(-1)^p\int_{-\infty}^{+\infty}e^{-u^2}\sin u\,du.$$
L’intégrande est impair et intégrable. **L’intégrale est absolument convergente et $I_p=0$.**

### Q37
#### Solution
Le changement de variable $t=(\ln x)/(2\pi)$ est une bijection croissante de $]0,+\infty[$ sur $\mathbb R$, de différentielle $dt=dx/(2\pi x)$. On a
$$-(t-p\pi)^2=-\frac{(\ln x)^2}{4\pi^2}+p\ln x-p^2\pi^2.$$
Par substitution dans l’intégrale absolument convergente,
$$\boxed{I_p=\frac{e^{-p^2\pi^2}}{2\pi}\int_0^{+\infty}x^{p-1}\exp\left(-\frac{(\ln x)^2}{4\pi^2}\right)\sin\left(\frac{\ln x}{2\pi}\right)\,dx.}$$

### Q38
#### Solution
Prenons **$f=\operatorname{Im}\theta$**. Cette fonction réelle est $C^\infty$ par Q35, nulle pour $x\le0$ et non identiquement nulle car $f(e^{\pi^2})=e^{-\pi^2/4}>0$. Pour $k\in\mathbb N$, appliquons Q37 avec $p=k+1$. Le même changement de variable en valeur absolue et Q36 assurent l’intégrabilité de $x^kf(x)$. Puis
$$\boxed{\mu_k(f)=2\pi e^{(k+1)^2\pi^2}I_{k+1}=0\qquad(k\in\mathbb N).}$$

## Bilan

La génératrice exponentielle d’une variable aléatoire donne ses moments par dérivation en zéro et transforme la somme indépendante en produit. Pour la suite $(a_n)$, ce sont les dérivées en **$1$** qui donnent les sommes pondérées par les factorielles décroissantes ; leur annulation entraîne celle des moments ordinaires. Pour $f$, l’annulation vient de l’imparité d’une intégrande après changement de variable. Dans les deux constructions, les moments existent absolument et leur nullité n’impose pas celle de l’objet signé.
