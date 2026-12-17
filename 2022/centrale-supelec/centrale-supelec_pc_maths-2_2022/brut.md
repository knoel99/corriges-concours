# Centrale-Supélec PC — Maths 2 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9b6e4f3f5fe2f1f4f3d33cd1733b0a442624552e#diff-759d73812042ddd21737aca2ea97e10d3225cdf72c12387aed5f70876f269954) |

## Présentation du sujet

Cette épreuve de quatre heures, calculatrice autorisée, comporte 40 questions. La partie I établit les propriétés des polynômes de Lagrange et une propriété extrémale des polynômes de Tchebychev. La partie II en tire des estimations de l’erreur d’interpolation. La partie III construit un exemple où cette erreur tend en valeur absolue vers l’infini en une extrémité du segment. On note $\|u\|_\infty$ la norme uniforme sur le segment considéré.

## Partie I — Étude de deux familles de polynômes

### I.A — Polynômes de Lagrange

### Q1
#### Solution

Les évaluations $P\mapsto P(a_k)$ sont linéaires. La somme des produits $P(a_k)Q(a_k)$ définit donc une forme bilinéaire symétrique. De plus,
$$\langle P,P\rangle=\sum_{k=1}^n P(a_k)^2\ge 0.$$
Si cette somme est nulle, $P$ s’annule aux $n$ points distincts $a_k$. Son degré étant au plus $n-1$, il est nul. La forme est ainsi définie positive : **c’est un produit scalaire sur $\mathbb R_{n-1}[X]$.**

### Q2
#### Solution

Les dénominateurs de $L_i$ sont non nuls. En $a_i$, chaque facteur du produit vaut $1$. En $a_k$ pour $k\ne i$, le facteur d’indice $j=k$ est nul. Ainsi, avec le symbole de Kronecker,
$$\boxed{L_i(a_k)=\delta_{ik}}.$$

### Q3
#### Solution

Dans la somme $\sum_{k=1}^n L_i(a_k)P(a_k)$, seul le terme d’indice $i$ peut être non nul, et $L_i(a_i)=1$. Donc
$$\boxed{\langle L_i,P\rangle=P(a_i)}.$$

### Q4
#### Solution

En prenant $P=L_j$ dans Q3, on obtient $\langle L_i,L_j\rangle=\delta_{ij}$. La famille est orthonormée, donc libre. Elle possède $n$ éléments dans l’espace $\mathbb R_{n-1}[X]$ de dimension $n$ : **c’en est une base orthonormée.**

### Q5
#### Solution

Dans cette base orthonormée, la coordonnée de $P$ suivant $L_i$ est $\langle L_i,P\rangle$. Par Q3,
$$\boxed{P=\sum_{i=1}^n P(a_i)L_i}.$$

### Q6
#### Solution

Le coefficient de $X^{n-1}$ dans $L_i$ est l’inverse de $\prod_{j\ne i}(a_i-a_j)$, puisque son numérateur est unitaire de degré $n-1$. Si $\deg P\le n-2$, le coefficient de $X^{n-1}$ dans $P$ est nul. L’identification dans Q5 donne
$$\boxed{\sum_{i=1}^n\frac{P(a_i)}{\prod_{j\ne i}(a_i-a_j)}=0}.$$

### I.B — Polynômes de Tchebychev

### Q7
#### Solution

En ajoutant les développements binomiaux de $(1+1)^n$ et $(1-1)^n$, les termes de rang impair s’annulent et ceux de rang pair sont doublés. Comme $n\ge 1$, la somme des deux puissances vaut $2^n$. Ainsi
$$\boxed{\sum_{p=0}^{\lfloor n/2\rfloor}\binom n{2p}=2^{n-1}}.$$

### Q8
#### Solution

Chaque terme de $T_n$ est de degré au plus $n$. Dans le terme d’indice $p$, le coefficient de $X^n$ est $\binom n{2p}$ : le signe $(-1)^p$ est compensé par celui du terme de degré $2p$ de $(1-X^2)^p$. Par Q7, **le coefficient dominant de $T_n$ est $2^{n-1}$, non nul, et son degré est $n$.**

### Q9
#### Solution

Par la formule de Moivre et le binôme,
$$\begin{aligned}
\cos(n\theta)
&=\operatorname{Re}\big((\cos\theta+\mathrm i\sin\theta)^n\big)\\
&=\sum_{p=0}^{\lfloor n/2\rfloor}(-1)^p\binom n{2p}
(\cos\theta)^{n-2p}(\sin^2\theta)^p\\
&=T_n(\cos\theta).
\end{aligned}$$
Si deux polynômes vérifient cette relation, leur différence s’annule sur $[-1,1]$, image de $\mathbb R$ par le cosinus. Elle possède une infinité de racines, donc est nulle. **La relation caractérise $T_n$.**

### Q10
#### Solution

Les angles $\theta_k=(2k-1)\pi/(2n)$, pour $1\le k\le n$, sont distincts dans $]0,\pi[$. La stricte décroissance du cosinus sur cet intervalle assure que les $y_{k,n}$ sont distincts. D’après Q9, ils annulent $T_n$, car $\cos(n\theta_k)=0$. Le degré et le coefficient dominant de Q8 donnent
$$\boxed{T_n(X)=2^{n-1}\prod_{k=1}^n(X-y_{k,n})}.$$

### I.C — Norme uniforme d’un polynôme unitaire

### Q11
#### Solution

Tout $x\in[-1,1]$ est un cosinus, donc $|T_n(x)|\le 1$ par Q9. L’égalité est atteinte en $1$, puisque $T_n(1)=1$. Ainsi **$\|T_n\|_\infty=1$**. En posant $m=2^{1-n}$, le polynôme **$mT_n$ est unitaire de degré $n$ et de norme uniforme $m$**.

### Q12
#### Solution

Les polynômes $mT_n$ et $W$ sont tous deux unitaires de degré $n$. Leurs termes de degré $n$ se compensent :
$$\boxed{Q=mT_n-W\in\mathbb R_{n-1}[X]}.$$

### Q13
#### Solution

Pour $z_k=\cos(k\pi/n)$, on a $T_n(z_k)=(-1)^k$. Si $\|W\|_\infty<m$, alors
$$(-1)^k Q(z_k)=m-(-1)^kW(z_k)>0.$$
Par conséquent, $Q(z_k)Q(z_{k+1})<0$ pour $0\le k<n$. Comme le cosinus est strictement décroissant sur $[0,\pi]$, les angles croissants $k\pi/n$ donnent $z_0>\cdots>z_n$. Le théorème des valeurs intermédiaires donne une racine dans chacun des $n$ intervalles disjoints $]z_{k+1},z_k[$. Or $Q$ est non nul puisque $Q(z_0)>0$, et son degré est au plus $n-1$. Cette contradiction prouve
$$\boxed{\|W\|_\infty\ge 2^{1-n}}.$$

### Q14
#### Solution

Sous l’hypothèse $\|W\|_\infty=m$, le calcul de Q13 donne $(-1)^kQ(z_k)\ge 0$. Dans $D_k=\prod_{j\ne k}(z_k-z_j)$, les facteurs négatifs correspondent exactement aux $k$ indices $j<k$. Ainsi $D_k$ est de signe $(-1)^k$, d’où
$$\boxed{\frac{Q(z_k)}{D_k}\ge 0}.$$

### Q15
#### Solution

Appliquons Q6 aux $n+1$ points $z_0,\ldots,z_n$ et à $Q$, de degré au plus $(n+1)-2$. On obtient $\sum_{k=0}^n Q(z_k)/D_k=0$. Tous les termes étant positifs ou nuls, chacun est nul. Ainsi $Q$ s’annule aux $n+1$ points $z_k$ et est identiquement nul. **L’unique polynôme réalisant l’égalité est**
$$\boxed{W=2^{1-n}T_n}.$$

## Partie II — Interpolation et convergence des polynômes d’interpolation pour une fonction de classe $\mathcal C^\infty$

### II.A — Interpolation d’une fonction de classe $\mathcal C^n$

### Q16
#### Solution

Entre deux zéros consécutifs parmi les $n+1$ zéros ordonnés de $r$, le théorème de Rolle fournit un zéro de $r'$. Ces intervalles étant disjoints, $r'$ possède au moins $n$ zéros distincts. En itérant, ce que permet la régularité $\mathcal C^n$, la dérivée $r^{(j)}$ possède au moins $n+1-j$ zéros distincts pour $0\le j\le n$. **Il existe donc $c\in I$ tel que $r^{(n)}(c)=0$.**

### Q17
#### Solution

Si $x$ est un nœud, les deux membres de la formule demandée sont nuls et tout $c\in I$ convient. Sinon, $W(x)\ne 0$. Posons
$$K=\frac{f(x)-P(x)}{W(x)}.$$
La fonction $r:t\mapsto f(t)-P(t)-KW(t)$ est de classe $\mathcal C^n$ et s’annule aux $n$ nœuds ainsi qu’en $x$. Par Q16, $r^{(n)}(c)=0$ pour un $c\in I$. Or $P^{(n)}=0$ et $W^{(n)}=n!$ puisque $W$ est unitaire de degré $n$. Il vient $K=f^{(n)}(c)/n!$, soit
$$\boxed{f(x)-P(x)=\frac{f^{(n)}(c)}{n!}W(x)}.$$

### Q18
#### Solution

La quantité $M_n=\|f^{(n)}\|_\infty$ est finie par continuité sur le segment. D’après Q17, l’erreur en norme uniforme est majorée par $M_n\|W\|_\infty/n!$. Chaque facteur $|x-a_i|$ étant au plus $b-a$,
$$\boxed{\|f-P\|_\infty\le \frac{M_n(b-a)^n}{n!}}.$$

### II.B — Suites de polynômes interpolateurs

### II.B.1 — Convergence uniforme vers la fonction exponentielle

### Q19
#### Solution

Pour l’exponentielle, $M_n=e^b$ quel que soit $n$. Par Q18,
$$\|f-P_n\|_\infty\le e^b\frac{(b-a)^n}{n!}.$$
Le rapport de deux majorants successifs est $(b-a)/(n+1)$, qui tend vers zéro. Le majorant tend donc vers zéro : **$P_n$ converge uniformément vers l’exponentielle sur $I$.**

### Q20
#### Solution

Prenons $Q_n(X)=\sum_{k=0}^{n-1} X^k/k!$. Pour $x\ne 0$, posons $K=(e^x-Q_n(x))/x^n$ et $r(t)=e^t-Q_n(t)-Kt^n$. On a $r(x)=0$ et $r^{(j)}(0)=0$ pour $0\le j<n$. En appliquant successivement Rolle à partir de ces zéros, entre zéro et le dernier zéro obtenu, on trouve un réel $\xi$ entre $0$ et $x$ tel que $r^{(n)}(\xi)=0$. Comme $r^{(n)}(\xi)=e^\xi-n!K$, il vient
$$e^x-Q_n(x)=e^\xi\frac{x^n}{n!}.$$
Ce reste est non nul. En $0$, il y a égalité. Avec $A=\max(|a|,|b|)$, l’erreur uniforme est au plus $e^A A^n/n!$, qui tend vers zéro. **La suite $(Q_n)$ remplit les deux conditions.**

### II.B.2 — Convergence uniforme vers une fonction rationnelle

### Q21
#### Solution

La fonction $f:x\mapsto 1/(1+x^2)$ est $\mathcal C^\infty$ sur $\mathbb R$ car son dénominateur ne s’y annule pas. Elle est la partie réelle de $u:x\mapsto(1-\mathrm i x)^{-1}$. Par dérivations successives,
$$u^{(k)}(x)=k!\,\mathrm i^k(1-\mathrm i x)^{-k-1}.$$
Pour $|t|<\pi/2$, on a $1-\mathrm i\tan t=e^{-\mathrm i t}/\cos t$. En prenant la partie réelle de $u^{(k)}(\tan t)$, il vient
$$\boxed{f^{(k)}(\tan t)=k!\cos^{k+1}(t)\cos\big((k+1)t+k\pi/2\big)}.$$

### Q22
#### Solution

Tout réel s’écrit $\tan t$ avec $|t|<\pi/2$. En majorant les cosinus en valeur absolue par $1$ dans Q21, on obtient $M_n\le n!$. Sur le segment de longueur $2a$, Q18 donne
$$\|f-P_n\|_\infty\le (2a)^n.$$
**La convergence est uniforme si $a<1/2$.**

### II.B.3 — Cas de la somme d’une série entière

### Q23
#### Solution

Sur $]-1,1[$, la série géométrique a pour somme $g(x)=(1-x)^{-1}$. Cette fonction est $\mathcal C^\infty$. La dérivée de $(1-x)^{-j-1}$ étant $(j+1)(1-x)^{-j-2}$, une récurrence donne
$$\boxed{g^{(j)}(x)=\frac{j!}{(1-x)^{j+1}}}.$$

### Q24
#### Solution

Pour $0<r<R$, la série $\sum c_k r^k$ converge. Son terme général tend vers zéro, donc la suite $(|c_k|r^k)_k$ est bornée par une constante $C\ge 0$. Ainsi
$$\boxed{|c_k|\le C r^{-k}\quad(k\in\mathbb N)}.$$

### Q25
#### Solution

Les séries entières se dérivent terme à terme à l’intérieur de leur intervalle de convergence. Avec $v=|x|/r<1$, Q24 donne
$$\begin{aligned}
|f^{(n)}(x)|
&\le \sum_{k=n}^\infty |c_k|\frac{k!}{(k-n)!}|x|^{k-n}\\
&\le \frac{C}{r^n}\sum_{k=n}^\infty\frac{k!}{(k-n)!}v^{k-n}\\
&=\frac{C}{r^n}g^{(n)}(v).
\end{aligned}$$
Par Q23 et simplification,
$$\boxed{|f^{(n)}(x)|\le \frac{n!\,rC}{(r-|x|)^{n+1}}}.$$

### Q26
#### Solution

Puisque $3a<R$, choisissons $r$ tel que $3a<r<R$. Sur $[-a,a]$, le membre de droite de Q25 est majoré par $n!rC/(r-a)^{n+1}$. En appliquant Q18,
$$\|f-P_n\|_\infty\le \frac{rC}{r-a}\left(\frac{2a}{r-a}\right)^n.$$
Le rapport $2a/(r-a)$ est strictement inférieur à $1$ : **la convergence vers $f$ est uniforme.**

### II.B.4 — Interpolation aux points de Tchebychev

### Q27
#### Solution

Les points sont $a^*_{k,n}=ay_{k,n}$. Par Q10,
$$W_n^*(X)=a^n 2^{1-n}T_n(X/a).$$
Comme $x/a$ parcourt $[-1,1]$, Q11 donne même l’égalité en norme :
$$\boxed{\|W_n^*\|_\infty=2(a/2)^n}.$$

### Q28
#### Solution

Pour $f(x)=1/(1+x^2)$, Q21 donne $M_n\le n!$. La formule de Q17 et la norme de Q27 entraînent
$$\|f-P_n^*\|_\infty\le 2(a/2)^n.$$
**Si $a<2$, le membre de droite tend vers zéro : la convergence est uniforme.**

### Q29
#### Solution

L’hypothèse permet de fixer $r$ tel que $3a/2<r<R$. En appliquant Q25 sur $[-a,a]$, puis Q17 avec le produit nodal de Q27, on trouve
$$\|f-P_n^*\|_\infty\le \frac{2rC}{r-a}\left(\frac{a}{2(r-a)}\right)^n.$$
La base de la puissance est strictement inférieure à $1$ par choix de $r$. **La convergence est uniforme si $a<2R/3$.**

## Partie III — Phénomène de Runge

### III.A — Étude d’une intégrale généralisée

### Q30
#### Solution

Sur $[0,1[$, l’argument du logarithme est strictement positif et continu. De plus,
$$h_\alpha'(t)=-\frac{2t}{1-t^2}-\frac{2t}{\alpha^2+t^2}\le 0.$$
Enfin, on a la décomposition
$$h_\alpha(t)=\ln(1-t)+\ln(1+t)-\ln(\alpha^2+t^2).$$
Les deux derniers termes sont continus sur $[0,1]$. En posant $u=1-t$, on ramène l’intégrale de $|\ln(1-t)|$ à celle de $-\ln u$ sur $]0,1]$. Sa primitive $u-u\ln u$ tend vers zéro en $0^+$, donc cette intégrale converge et vaut $1$. Ainsi **$h_\alpha$ est continue, décroissante et intégrable sur $[0,1[$.**

### Q31
#### Solution

La décomposition de Q30 et l’intégrabilité de chacun des termes justifient la première égalité ci-dessous. Les substitutions $u=1-t$ et $u=1+t$ dans les deux premières intégrales donnent la seconde :
$$\begin{aligned}
J_\alpha
&=\int_0^1\ln(1-t)\,dt+\int_0^1\ln(1+t)\,dt-\int_0^1\ln(\alpha^2+t^2)\,dt\\
&=\int_0^2\ln u\,du-\int_0^1\ln(\alpha^2+t^2)\,dt.
\end{aligned}$$

### Q32
#### Solution

La primitive $u\ln u-u$ et la limite $u\ln u\to 0$ en $0^+$ donnent $\int_0^2\ln u\,du=2\ln 2-2$. Par intégration par parties,
$$\begin{aligned}
\int_0^1\ln(\alpha^2+t^2)\,dt
&=\ln(1+\alpha^2)-2\int_0^1\frac{t^2}{\alpha^2+t^2}\,dt\\
&=\ln(1+\alpha^2)-2+2\alpha\arctan(1/\alpha),
\end{aligned}$$
où l’on a écrit $t^2/(\alpha^2+t^2)=1-\alpha^2/(\alpha^2+t^2)$. Par différence,
$$\boxed{J_\alpha=2\ln 2-\ln(1+\alpha^2)-2\alpha\arctan(1/\alpha)}.$$

### Q33
#### Solution

L’arctangente étant bornée, $\alpha\arctan(1/\alpha)$ tend vers zéro lorsque $\alpha\to 0^+$. D’après Q32, $J_\alpha\to 2\ln 2>0$. **Il existe donc $\gamma>0$ tel que $J_\alpha>0$ pour tout $0<\alpha<\gamma$.**

### III.B — Application à une somme de Riemann

### Q34
#### Solution

Notons $u_k=(2k+1)/(2n)$, $h_k=h_\alpha(u_k)$ et $I_n=\int_{u_0}^{u_{n-1}}h_\alpha(t)\,dt$. Par décroissance, pour $0\le k\le n-2$,
$$\frac{h_{k+1}}{n}\le\int_{u_k}^{u_{k+1}} h_\alpha(t)\,dt\le\frac{h_k}{n}.$$
Sommer ces inégalités encadre $I_n$ entre $S_n(h_\alpha)-h_0/n$ et $S_n(h_\alpha)-h_{n-1}/n$. D’où
$$\boxed{I_n+\frac{h_\alpha(u_{n-1})}{n}\le S_n(h_\alpha)\le I_n+\frac{h_\alpha(u_0)}{n}}.$$
Pour $n=1$, l’intégrale $I_n$ est nulle et les deux bornes sont égales.

### Q35
#### Solution

L’intégrabilité de $h_\alpha$ donne $I_n\to J_\alpha$ lorsque ses bornes tendent respectivement vers $0$ et $1$. Par continuité en $0$, $h_\alpha(u_0)/n\to 0$. Par la décomposition de Q30, les deux termes autres que $\ln(1-t)$ sont bornés, donc
$$h_\alpha(u_{n-1})=-\ln(2n)+O(1).$$
Ce terme divisé par $n$ tend aussi vers zéro. Par l’encadrement de Q34,
$$\boxed{S_n(h_\alpha)\longrightarrow J_\alpha}.$$

### Q36
#### Solution

Les facteurs du produit sont positifs. Son logarithme est la somme des $h_\alpha(a_{k,n})$, soit $nS_n(h_\alpha)$. Pour $0<\alpha<\gamma$, cette quantité est au moins $nJ_\alpha/2$ pour $n$ assez grand, par Q33 et Q35. Par exponentiation,
$$\boxed{\prod_{k=0}^{n-1}\frac{1-a_{k,n}^2}{\alpha^2+a_{k,n}^2}\longrightarrow+\infty}.$$

### III.C — Le phénomène de Runge

### Q37
#### Solution

Les nœuds sont symétriques et $f_\alpha$ est paire. Ainsi $R_n(-X)$ interpole les mêmes valeurs que $R_n(X)$ aux $2n$ nœuds, avec le même degré maximal. Par unicité, **$R_n$ est pair**. Comme $(\alpha\mathrm i)^2+\alpha^2=0$, la définition de $Q_n$ donne
$$\boxed{Q_n(\alpha\mathrm i)=1}.$$

### Q38
#### Solution

Par parité et puisque $\deg R_n\le 2n-1$, on a $\deg R_n\le 2n-2$. Ainsi $\deg Q_n\le 2n$, et $Q_n$ n’est pas nul par Q37. L’interpolation assure que $Q_n$ s’annule aux $2n$ points distincts $\pm a_{k,n}$. Leur produit de facteurs linéaires est unitaire de degré $2n$ et divise $Q_n$. Il existe donc une constante réelle non nulle $\lambda_n$ telle que
$$\boxed{Q_n(X)=\lambda_n\prod_{k=0}^{n-1}(X^2-a_{k,n}^2)}.$$

### Q39
#### Solution

En évaluant cette identité polynomiale en $\alpha\mathrm i$, on trouve $1=\lambda_n(-1)^n\prod_{k=0}^{n-1}(\alpha^2+a_{k,n}^2)$. D’autre part, $Q_n(x)=(x^2+\alpha^2)(f_\alpha(x)-R_n(x))$. Par conséquent,
$$\boxed{f_\alpha(x)-R_n(x)=\frac{(-1)^n}{x^2+\alpha^2}\prod_{k=0}^{n-1}\frac{x^2-a_{k,n}^2}{\alpha^2+a_{k,n}^2}}.$$

### Q40
#### Solution

Au point $x=1$, tous les numérateurs du produit sont positifs. Q39 donne
$$|f_\alpha(1)-R_n(1)|=\frac{1}{1+\alpha^2}\prod_{k=0}^{n-1}\frac{1-a_{k,n}^2}{\alpha^2+a_{k,n}^2}.$$
Le préfacteur est strictement positif et indépendant de $n$. Par Q36, pour $0<\alpha<\gamma$,
$$\boxed{\lim_{n\to\infty}|f_\alpha(1)-R_n(1)|=+\infty}.$$

## Bilan

Parmi les polynômes unitaires de degré $n$ fixé, seul $2^{1-n}T_n$ minimise la norme uniforme sur $[-1,1]$. Ses racines, convenablement dilatées, minimisent le facteur nodal de la majoration de l’erreur d’interpolation. Le choix des points importe : pour une fonction rationnelle sans singularité réelle, l’interpolation aux nœuds équidistants de la partie III peut diverger dès le point $1$, malgré la régularité $\mathcal C^\infty$ de la fonction.
