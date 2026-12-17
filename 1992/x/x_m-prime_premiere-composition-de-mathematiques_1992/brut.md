# X M prime — Première composition de mathématiques 1992 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la série $\sum_{n\ge 1}b_n\sin(nx)$ sur $[0,\pi]$, avec des coefficients $b_n$ strictement positifs, décroissants et de limite nulle. La partie I établit les premières estimations et retrouve les coefficients par intégration. La partie II caractérise la convergence uniforme sur l’intervalle entier. La partie III détermine quand la somme est intégrable au voisinage de $0$. La partie IV applique ces résultats aux coefficients $(\ln n)/n$ et étudie la singularité en $0$.

## Partie I

Pour $n\ge 1$, on reprend les notations de l’énoncé.

$$E_n(x)=\sum_{k=1}^n\sin(kx).$$

$$A_n(x)=\sum_{k=1}^n(b_k-b_{k+1})E_k(x).$$

$$f_n(x)=\sum_{k=1}^n b_k\sin(kx).$$

### Q1

#### Solution

**a)** L’identité produit-somme donne

$$2\sin(x/2)\sin(kx)=\cos((k-\tfrac12)x)-\cos((k+\tfrac12)x).$$

En sommant de $1$ à $n$, il reste

$$\boxed{2\sin(x/2)E_n(x)=\cos(x/2)-\cos((n+\tfrac12)x).}$$

**b)** Posons $E_0=0$. En remplaçant $\sin(kx)$ par $E_k(x)-E_{k-1}(x)$ et en décalant l’indice de la seconde somme, on obtient

$$f_n(x)=b_nE_n(x)+\sum_{k=1}^{n-1}(b_k-b_{k+1})E_k(x).$$

Le terme de rang $n$ dans $A_n$ vaut $(b_n-b_{n+1})E_n(x)$, d’où

$$\boxed{f_n(x)=A_n(x)+b_{n+1}E_n(x).}$$

**c)** D’après **a)**, $\sin(x/2)|E_k(x)|\le 1$ sur $[0,\pi]$. Les différences $b_k-b_{k+1}$ étant positives ou nulles, l’inégalité triangulaire et le télescopage de ces différences donnent, pour $n<p$,

$$\boxed{\sin(x/2)|A_n(x)|\le b_1-b_{n+1}.}$$

$$\boxed{\sin(x/2)|A_p(x)-A_n(x)|\le b_{n+1}-b_{p+1}.}$$

Puis **b)** donne

$$\sin(x/2)|f_p(x)-f_n(x)|\le b_{n+1}-b_{p+1}+b_{p+1}+b_{n+1}.$$

Ainsi

$$\boxed{\sin(x/2)|f_p(x)-f_n(x)|\le 2b_{n+1}.}$$

### Q2

#### Solution

Pour $0<\alpha<\pi$ et $p>n$, la Q1c donne

$$\sup_{x\in[\alpha,\pi]}|f_p(x)-f_n(x)|\le \frac{2b_{n+1}}{\sin(\alpha/2)}.$$

Le majorant tend vers $0$. Le critère de Cauchy uniforme donne la convergence uniforme sur $[\alpha,\pi]$, et donc la convergence simple sur $]0,\pi]$. Comme $f_n(0)=0$ pour tout $n$, la convergence simple s’étend à $[0,\pi]$.

**La fonction est continue sur $]0,\pi]$ et s’annule en $0$ et en $\pi$.** La continuité en $0$ peut faire défaut, comme le montre l’exemple de la Q11 après la modification des deux premiers coefficients décrite en Q11a.

En laissant $p$ tendre vers l’infini dans la Q1c, on obtient, pour $0<x\le\pi$,

$$\boxed{|f(x)-f_n(x)|\le \frac{2b_{n+1}}{\sin(x/2)}.}$$

### Q3

#### Solution

**a)** Sur $[0,\pi/2]$, la dérivée seconde du sinus vaut $-\sin t\le 0$. Sa courbe est donc au-dessus de la corde joignant $(0,0)$ à $(\pi/2,1)$, d’où

$$\boxed{\sin t\ge \frac{2t}{\pi}.}$$

**b)** Pour $0<x\le\pi$, on a $\sin(x/2)\ge x/\pi$ et $|\sin(mx)|\le mx$. La Q2 donne

$$|\sin(mx)(f(x)-f_n(x))|\le 2\pi m b_{n+1}.$$

Cette inégalité vaut aussi en $0$, où le membre de gauche s’annule. Les fonctions $x\mapsto \sin(mx)f_n(x)$ convergent donc uniformément vers $x\mapsto\sin(mx)f(x)$. **Cette dernière est continue sur $[0,\pi]$.**

Pour $k\ne m$, la formule produit-somme ramène l’intégrale de $\sin(kx)\sin(mx)$ à des intégrales de cosinus de fréquences entières non nulles, qui s’annulent sur $[0,\pi]$.

Pour $k=m$, la moyenne de $\sin^2(mx)$ sur $[0,\pi]$ vaut $1/2$. Pour tout $n\ge m$,

$$\int_0^\pi \sin(mx)f_n(x)\,dx=\frac{\pi}{2}b_m.$$

La convergence uniforme permet de passer à la limite sous l’intégrale, d’où

$$\boxed{\int_0^\pi \sin(mx)f(x)\,dx=\frac{\pi}{2}b_m.}$$

## Partie II

### Q4

#### Solution

**a)** Posons $\varepsilon_n=\sup_{k\ge n}kb_k$ et $p=\lfloor\pi/x\rfloor$ pour $0<x\le\pi$. Chaque terme de la première tranche vérifie $|b_k\sin(kx)|\le xkb_k\le x\varepsilon_n$. Comme cette tranche a $p$ termes et que $px\le\pi$,

$$\boxed{\left|\sum_{k=n}^{n+p-1}b_k\sin(kx)\right|\le\pi\varepsilon_n.}$$

Pour la seconde tranche, les Q2 et Q3a donnent

$$\left|\sum_{k=n+p}^{\infty}b_k\sin(kx)\right|\le \frac{2\pi b_{n+p}}{x}.$$

Comme $n+p\ge p+1>\pi/x$, on a

$$\frac{2\pi b_{n+p}}{x}\le \frac{2\pi\varepsilon_n}{(n+p)x}.$$

Il vient donc

$$\boxed{\left|\sum_{k=n+p}^{\infty}b_k\sin(kx)\right|\le 2\varepsilon_n.}$$

**b)** Avec $f_0=0$, la somme des deux tranches est $f(x)-f_{n-1}(x)$. En $0$, ce reste est nul. Par conséquent

$$\|f-f_{n-1}\|_\infty\le(\pi+2)\varepsilon_n.$$

L’hypothèse $kb_k\to 0$ entraîne $\varepsilon_n\to 0$. **La convergence est uniforme sur $[0,\pi]$.**

### Q5

#### Solution

Posons $x_n=\pi/(4n)$. Pour $n+1\le k\le 2n$, l’angle $kx_n$ appartient à $[\pi/4,\pi/2]$.

Sur cette tranche, $\sin(kx_n)\ge 1/\sqrt{2}$ et $b_k\ge b_{2n}$. Ainsi

$$f_{2n}(x_n)-f_n(x_n)\ge \frac{n b_{2n}}{\sqrt{2}}.$$

Par convergence uniforme, la différence du membre de gauche tend vers $0$. On en déduit $2nb_{2n}\to 0$. Pour les indices impairs, la décroissance donne

$$(2n+1)b_{2n+1}\le \left(1+\frac{1}{2n}\right)(2nb_{2n}).$$

Les deux sous-suites de parités fixées tendent vers $0$. Avec la Q4, on en déduit que **la convergence uniforme sur $[0,\pi]$ équivaut à la convergence de $nb_n$ vers $0$.**

## Partie III

Il s’agit de prouver l’équivalence des trois conditions suivantes.

- (i) L’intégrale impropre $\int_0^\pi f(x)\,dx$ converge.
- (ii) L’intégrale $\int_0^\pi |f(x)|\,dx$ converge.
- (iii) La série $\sum_{n\ge1} b_n/n$ converge.

### Q6

#### Solution

**a)** On pose $s_n=\sum_{k=1}^n b_k$. Sur $I_n=[\pi/(n+1),\pi/n]$, on a $|f_n(x)|\le s_n$. Par les Q2 et Q3a,

$$|f(x)-f_n(x)|\le \frac{2\pi b_{n+1}}{x}.$$

Sur $I_n$, $1/x\le(n+1)/\pi$. En intégrant la somme des deux majorants sur l’intervalle, dont la longueur est $\pi/(n(n+1))$, on obtient

$$\boxed{\int_{\pi/(n+1)}^{\pi/n}|f(x)|\,dx\le\pi\left(\frac1n-\frac1{n+1}\right)s_n+\frac{2\pi}{n}b_{n+1}.}$$

**b)** Pour $N\ge 1$, en inversant l’ordre des deux sommes finies, il vient

$$\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)s_n=\sum_{k=1}^N b_k\sum_{n=k}^N\left(\frac1n-\frac1{n+1}\right).$$

Par télescopage,

$$\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)s_n=\sum_{k=1}^N\frac{b_k}{k}-\frac{s_N}{N+1}.$$

Sous (iii), les sommes du membre de gauche sont donc bornées. De plus, $b_{n+1}/n\le 2b_{n+1}/(n+1)$, de sorte que $\sum_{n\ge1}b_{n+1}/n$ converge. En sommant **a)**, on borne uniformément $\int_{\pi/(N+1)}^\pi|f(x)|\,dx$. Par positivité, cette borne vaut aussi pour les intégrales à partir de tout $x>0$. Leur limite quand $x\to0^+$ existe et est finie. **Ainsi (iii) implique (ii).** La convergence absolue implique la convergence par le critère de Cauchy, donc **(ii) implique (i)**.

### Q7

#### Solution

Pour $\varepsilon>0$, choisissons $M$ tel que $b_k\le\varepsilon$ pour $k>M$.

Pour $n\ge M$, la moyenne $s_n/n$ est positive et majorée par $s_M/n+\varepsilon$. En faisant tendre $n$ vers l’infini puis $\varepsilon$ vers $0$, on obtient

$$\boxed{\lim_{n\to\infty}\frac{s_n}{n}=0.}$$

### Q8

#### Solution

**a)** Pour $x\in]0,\pi]$, on définit

$$F(x)=\int_x^\pi f(t)\,dt.$$

Posons $d_k=b_k/k$, $\sigma_n=\sum_{k=1}^n d_k$ et $\lambda=\sum_{k\ge1}(-1)^k d_k$. La suite $d_k$ décroît vers $0$, donc $\lambda$ existe par le critère des séries alternées.

Pour $x\in]0,\pi]$, la Q2 permet d’intégrer la série uniformément convergente sur $[x,\pi]$. On obtient

$$F(x)=\lim_{N\to\infty}\sum_{k=1}^N d_k\bigl(\cos(kx)-(-1)^k\bigr).$$

Par convergence de la série alternée, la série de cosinus $\sum_{k\ge1}d_k\cos(kx)$ converge et a pour somme $\lambda+F(x)$. Pour chaque $k$,

$$d_k=d_k\cos(kx)+b_k\int_0^x\sin(kt)\,dt.$$

En sommant jusqu’à $n$ et en retranchant la queue de la série de cosinus, on trouve

$$\boxed{\sigma_n=\lambda+F(x)+\sum_{k=1}^n b_k\int_0^x\sin(kt)\,dt-\sum_{k=n+1}^\infty d_k\cos(kx).}$$

**b)** Pour $k\le n$, on a $|\sin(kt)|\le kt\le nt$ quand $0\le t\le 1/n$. Il en résulte

$$\left|\sum_{k=1}^n b_k\int_0^{1/n}\sin(kt)\,dt\right|\le \frac{s_n}{2n}.$$

Ce majorant tend vers $0$ d’après la Q7.

**c)** Pour $j\ge n+1$, posons $C_j=\sum_{k=n+1}^j\cos(k/n)$. L’identité

$$2\sin(1/(2n))\cos(k/n)=\sin((k+\tfrac12)/n)-\sin((k-\tfrac12)/n)$$

se télescope. Elle donne $|C_j|\le 1/\sin(1/(2n))$, puis $|C_j|\le \pi n$ par la Q3a. Pour $p\ge n+1$, la sommation par parties donne

$$\sum_{k=n+1}^{p}d_k\cos(k/n)=d_p C_p+\sum_{k=n+1}^{p-1}(d_k-d_{k+1})C_k.$$

Les poids du membre de droite sont positifs ou nuls et leur somme vaut $d_{n+1}$. Après passage à la limite en $p$,

$$\left|\sum_{k=n+1}^{\infty}d_k\cos(k/n)\right|\le\pi n d_{n+1}.$$

Or $\pi n d_{n+1}\le\pi b_{n+1}$, qui tend vers $0$. La queue demandée tend donc vers $0$.

**d)** Sous (i), $F(1/n)$ tend vers $\int_0^\pi f(t)\,dt$. En prenant $x=1/n$ dans **a)** puis en utilisant **b)** et **c)**, il vient

$$\lim_{n\to\infty}\sigma_n=\lambda+\int_0^\pi f(t)\,dt.$$

La limite est finie, ce qui établit (iii). **Les conditions (i), (ii) et (iii) sont équivalentes.**

## Partie IV

### Q9

#### Solution

Pour $0<x<a$, posons $p=\lfloor a/x\rfloor$. Sur $[(n-1)x,nx]$, la décroissance donne $\psi(t)\ge \psi(nx)$ pour $t>0$.

Sur $[nx,(n+1)x]$ avec $n<p$, elle donne $\psi(t)\le\psi(nx)$. Comme $\psi$ est positive, ces comparaisons donnent

$$\int_x^{px}\psi(t)\,dt\le x\sum_{n=1}^{p}\psi(nx).$$

$$x\sum_{n=1}^{p}\psi(nx)\le\int_0^{px}\psi(t)\,dt.$$

Les deux intégrales tendent vers $\int_0^a\psi(t)\,dt$ car $px\to a$ et l’intégrale converge en $0$. Ainsi

$$\boxed{\lim_{x\to0^+}\sum_{1\le n\le a/x}x\psi(nx)=\int_0^a\psi(t)\,dt.}$$

### Q10

#### Solution

**a)** Pour $0<x\le\pi$ et $j\ge m$, posons $T_j=\sum_{k=m}^j\sin(kx)$. L’identité de la Q1a, sommée de $m$ à $j$, donne $|T_j|\le 1/\sin(x/2)$.

Dès que $mx\ge b$, les nombres $x\varphi(kx)$ sont positifs et décroissants pour $k\ge m$. La sommation par parties donne, pour $N\ge m$,

$$\sum_{k=m}^N x\varphi(kx)\sin(kx)=x\varphi(Nx)T_N+x\sum_{k=m}^{N-1}\bigl(\varphi(kx)-\varphi((k+1)x)\bigr)T_k.$$

En majorant les $T_k$, puis en télescopant les poids,

$$\left|\sum_{k=m}^N x\varphi(kx)\sin(kx)\right|\le \frac{x\varphi(mx)}{\sin(x/2)}.$$

Par la Q3a, le membre de droite est au plus $\pi\varphi(mx)$. Pour $x$ fixé, ce majorant tend vers $0$ lorsque $m\to\infty$. Le critère de Cauchy donne la convergence de la série.

Choisissons $A\ge b$, avec $A>0$ et $\pi\varphi(A)\le\varepsilon$. Pour $m=\lceil A/x\rceil$, la décroissance donne $\varphi(mx)\le\varphi(A)$. On obtient

$$\boxed{\left|\sum_{n\ge A/x}x\varphi(nx)\sin(nx)\right|\le\varepsilon}$$

pour tout $x\in]0,\pi]$.

**b)** Fixons $B>A\ge b$ avec $A>0$. La somme finie sur $A<nx\le B$ est bornée en valeur absolue par $\pi\varphi(A)$ d’après la preuve de **a)**.

Quand $x\to0^+$, cette somme de Riemann converge vers $\int_A^B\varphi(t)\sin t\,dt$ par continuité sur le segment. Les bords de la réunion des rectangles s’écartent de $A$ et $B$ d’au plus $x$. On en déduit

$$\left|\int_A^B\varphi(t)\sin t\,dt\right|\le\pi\varphi(A).$$

Le critère de Cauchy donne la convergence de l’intégrale en $+\infty$. Elle converge en $0$ par (i).

Pour établir l’égalité demandée, choisissons $A>\max(a,b)$ avec $\pi\varphi(A)\le\varepsilon$.

Lorsque $x\to0^+$, la somme sur $nx\le a$ converge vers l’intégrale sur $]0,a]$ par la Q9 appliquée à $\psi(t)=\varphi(t)\sin t$. La somme sur $a<nx\le A$ converge vers l’intégrale sur $[a,A]$ par continuité.

La somme sur $nx>A$ et l’intégrale sur $[A,+\infty[$ ont chacune une valeur absolue au plus $\varepsilon$. L’écart entre la somme entière et l’intégrale est donc au plus $3\varepsilon$ pour $x$ assez petit. Ainsi

$$\boxed{\lim_{x\to0^+}\sum_{n=1}^{\infty}x\varphi(nx)\sin(nx)=\int_0^\infty\varphi(t)\sin t\,dt.}$$

### Q11

#### Solution

**a)** La fonction $t\mapsto (\ln t)/t$ a pour dérivée $(1-\ln t)/t^2$ et décroît sur $[3,+\infty[$.

Pour appliquer la partie III, prenons $\widetilde b_1=2$ et $\widetilde b_2=1$. À partir du rang $3$, gardons $\widetilde b_n=(\ln n)/n$.

La série $\sum_{n\ge 3}(\ln n)/n^2$ converge, puisque son terme est dominé à partir d’un certain rang par $n^{-3/2}$. La somme associée aux $\widetilde b_n$ est absolument intégrable d’après la Q6. La somme $f$ de l’énoncé en diffère par un polynôme trigonométrique. **L’intégrale $\int_0^\pi |f(x)|\,dx$ converge.**

**b)** Posons $\varphi(t)=(\ln t)/t$. Sur $]0,1]$, la fonction $\psi(t)=-\varphi(t)\sin t$ est le produit de $-\ln t$ et de $\sin t/t$, deux fonctions positives ou nulles et décroissantes. En effet,

$$\frac{\sin t}{t}=\int_0^1\cos(st)\,ds.$$

Chaque cosinus sous l’intégrale est décroissant en $t$ sur $]0,1]$. De plus, $0\le\psi(t)\le-\ln t$, ce qui assure son intégrabilité.

La Q10 s’applique donc à $|\varphi|$, qui coïncide avec $\varphi$ pour $t\ge 1$.

Pour retrouver $\varphi$, on soustrait deux fois la contribution de $\psi$ sur $]0,1]$. La Q9 permet de faire cette soustraction aussi bien dans les sommes que dans l’intégrale. Il vient

$$\lim_{x\to0^+}\sum_{n=1}^\infty x\varphi(nx)\sin(nx)=K.$$

La constante est définie par

$$K=\int_0^\infty\frac{\ln t}{t}\sin t\,dt.$$

Soit $g$ la fonction impaire et $2\pi$-périodique de l’énoncé. L’imparité annule le terme constant et les coefficients de cosinus. Pour $n\ge 1$, le coefficient de sinus est

$$\frac1\pi\int_{-\pi}^{\pi}g(t)\sin(nt)\,dt=\frac1\pi\int_0^\pi(\pi-t)\sin(nt)\,dt.$$

L’intégration par parties donne $1/n$. Ainsi $\sum_{n\ge1}\sin(nx)/n$ est bien la série de Fourier indiquée. Pour en calculer la somme directement, posons $S_N(x)=\sum_{n=1}^N\sin(nx)/n$. L’identité produit-somme de la Q8c, appliquée au pas $t$, donne sur $]0,\pi]$

$$S_N'(t)=\frac{\sin((N+\tfrac12)t)}{2\sin(t/2)}-\frac12.$$

Comme $S_N(\pi)=0$, pour $x>0$,

$$S_N(x)=\frac{\pi-x}{2}-\int_x^\pi\frac{\sin((N+\tfrac12)t)}{2\sin(t/2)}\,dt.$$

Sur $[x,\pi]$, le facteur $u(t)=1/(2\sin(t/2))$ est de classe $\mathcal C^1$. Une intégration par parties donne

$$\left|\int_x^\pi u(t)\sin((N+\tfrac12)t)\,dt\right|\le\frac{|u(x)|+|u(\pi)|+\int_x^\pi|u'(t)|\,dt}{N+\tfrac12}.$$

On obtient, pour $0<x\le\pi$,

$$\sum_{n=1}^\infty\frac{\sin(nx)}{n}=\frac{\pi-x}{2}.$$

L’identité $(\ln n)/n=x\varphi(nx)-(\ln x)/n$ est valable dès $n=1$, où le membre de gauche est nul. En sommant puis en utilisant les deux résultats précédents,

$$f(x)=\sum_{n=1}^\infty x\varphi(nx)\sin(nx)-\ln x\,\frac{\pi-x}{2}.$$

Comme $x\ln x$ tend vers $0$, on obtient, au voisinage de $0^+$,

$$\boxed{f(x)=-\frac{\pi}{2}\ln x+K+o(1).}$$

**La fonction $f$ tend vers $+\infty$ en $0^+$ et l’unique constante cherchée est $c=-\pi/2$.** Avec ce choix, la limite finie est $K$.

**c)** La Q11b donne $|f(x)|\le C(1+|\ln x|)$ pour $x>0$ assez petit, avec $C>0$. Pour tout $\delta\in]0,1[$, le changement de variable $t=-\ln x$ donne

$$\int_0^\delta(\ln x)^2\,dx=\int_{-\ln\delta}^{\infty}t^2 e^{-t}\,dt.$$

Cette dernière intégrale converge, par comparaison avec $e^{-t/2}$ près de l’infini. Comme $(1+|\ln x|)^2\le 2(1+(\ln x)^2)$ et que $f$ est continue sur $]0,\pi]$, **l’intégrale $\int_0^\pi |f(x)|^2\,dx$ converge.**

## Bilan

La sommation par parties borne les restes à l’aide de la décroissance des coefficients. Sur $[0,\pi]$, la convergence uniforme équivaut à $nb_n\to0$. La convergence de l’intégrale impropre, même ordinaire, équivaut à celle de $\sum_{n\ge1}b_n/n$. Pour les coefficients $(\ln n)/n$, la singularité logarithmique assure la convergence des intégrales de $|f|$ et de $|f|^2$.
