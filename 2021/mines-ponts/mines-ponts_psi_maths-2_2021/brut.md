# Mines-Ponts PSI — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière PSI, session 2021 : **3 heures, calculatrice et tout dispositif électronique interdits**, énoncé de 6 pages, **23 questions en trois parties**, réunies autour d'un même thème : les **noyaux de type positif** et les opérateurs intégraux qu'ils définissent.

- **Partie 1 — Quelques résultats préliminaires (Q1–Q6)** : forme quadratique associée à une matrice symétrique (Q1), positivité du spectre (Q2), continuité puis dérivabilité sous le signe somme (Q3–Q4), théorème de Fubini sur un rectangle (Q5), convergence des sommes de Riemann doubles sous la condition de Lipschitz (L) (Q6).
- **Partie 2 — Noyaux de type positif (Q7–Q11)** : définition d'un noyau de type positif (NTP) par ses matrices de covariance ; lien avec la propriété de factorisation (R) dans un espace préhilbertien (Q7–Q9) ; produit scalaire sur les fonctions continues, C¹ par morceaux et nulles en 0 (Q10) ; le noyau $K(x,y)=\min(x,y)$ vérifie (R) (Q11).
- **Partie 3 — Opérateurs à noyau (Q12–Q23)** : unicité du noyau d'un opérateur intégral (Q12), continuité et symétrie de $u_K$ sur $C(I,\mathbb{R})$ muni de $L^2$ (Q13–Q14), positivité si $K$ est un NTP (Q15) ; puis, pour $K(x,t)=\min(x,t)$ sur $[0,1]$ : résolution du problème aux limites $g''=-f$, $g(0)=g'(1)=0$ (Q16), spectre de $u_K$ (Q17), convergences spectrales (Q18–Q20), convergence uniforme du développement (Q21), formule de Mercer (Q22) et formule de la trace (Q23).

Notions mobilisées : formes quadratiques et réduction des endomorphismes symétriques, espaces préhilbertiens, calcul intégral (dérivation sous le signe somme, Fubini, sommes de Riemann), continuité des applications linéaires entre espaces normés, équations différentielles linéaires du second ordre, séries de fonctions et convergence normale.

**Limite de la source** : le texte fourni est une extraction où quelques délimiteurs (barres de valeur absolue, délimiteurs de sommes) ont été remplacés par des caractères de contrôle ; les formules concernées (condition (L), Q5, Q18, Q23) sont restituées dans leur lecture usuelle, signalée dans la revue. L'énoncé ne comporte aucune figure.

## Partie 1 — Quelques résultats préliminaires (Q1–Q6)

### Q1
#### Solution
Soit $X=(x_1,\dots,x_n)^T\in M_{n,1}(\mathbb{R})$. Par définition du produit matriciel,

$$X^T A X=\sum_{i=1}^{n}x_i\left(\sum_{j=1}^{n}a_{ij}x_j\right)$$

d'où

$$\boxed{X^T A X=\sum_{i=1}^{n}\sum_{j=1}^{n}a_{ij}\,x_i x_j}$$

### Q2
#### Solution
$A$ symétrique réelle est diagonalisable dans une base orthonormée et ses valeurs propres sont réelles (théorème spectral). Soit $\lambda$ une valeur propre de $A$ et $X\neq 0$ un vecteur propre associé : $AX=\lambda X$. Alors

$$X^T A X=\lambda\,X^T X=\lambda\,\|X\|^2$$

Comme $A\in S_n^+(\mathbb{R})$, on a $X^T A X\geq 0$, et comme $X\neq 0$, $\|X\|^2>0$. Donc

$$\boxed{\lambda\geq 0}$$

Les valeurs propres de $A$ sont bien des réels positifs ou nuls.

### Q3
#### Solution
$f$ est continue sur le rectangle compact $[a,b]\times[c,d]$, donc uniformément continue. Fixons $x\in[a,b]$. Pour $t,t'\in[c,d]$,

$$|\phi(x,t)-\phi(x,t')|\leq\int_a^x|f(u,t)-f(u,t')|\,du\leq(b-a)\sup_{u\in[a,b]}|f(u,t)-f(u,t')|$$

Soit $\varepsilon>0$. Par uniforme continuité de $f$, il existe $\delta>0$ tel que $|t-t'|<\delta$ entraîne $|f(u,t)-f(u,t')|<\frac{\varepsilon}{b-a}$ pour tout $u\in[a,b]$ (les intervalles étant d'intérieur non vide, $b>a$). Alors $|\phi(x,t)-\phi(x,t')|\leq\varepsilon$.

**L'application $t\mapsto\phi(x,t)$ est donc continue sur $[c,d]$.**

### Q4
#### Solution
Montrons d'abord que $\phi$ est continue sur $[a,b]\times[c,d]$. Si $M=\sup_{[a,b]\times[c,d]}|f|<+\infty$, alors pour $(x,t),(x',t')$ dans le rectangle :

$$|\phi(x,t)-\phi(x',t')|\leq M|x-x'|+(b-a)\sup_{u\in[a,b]}|f(u,t)-f(u,t')|$$

ce qui tend vers $0$ quand $(x',t')\to(x,t)$ par continuité uniforme de $f$. De plus, d'après le théorème fondamental de l'analyse, $\frac{\partial\phi}{\partial x}(x,t)=f(x,t)$ existe et est continue sur le rectangle. Le théorème de dérivation sous le signe somme (version rectangle compact) s'applique : $\psi$ est de classe $C^1$ sur $[a,b]$ et

$$\psi'(x)=\int_c^d\frac{\partial\phi}{\partial x}(x,t)\,dt$$

$$\boxed{\psi'(x)=\int_c^d f(x,t)\,dt}$$

### Q5
#### Solution
D'après Q4, pour tout $x\in[a,b]$,

$$\int_a^x\left(\int_c^d f(u,t)\,dt\right)du=\psi(x)-\psi(a)$$

Or $\phi(a,t)=\int_a^a f(u,t)\,du=0$, donc $\psi(a)=\int_c^d\phi(a,t)\,dt=0$. Par ailleurs $\psi(x)=\int_c^d\phi(x,t)\,dt=\int_c^d\left(\int_a^x f(u,t)\,du\right)dt$. Ainsi

pour tout $x\in[a,b]$ :

$$\boxed{\int_a^x\int_c^d f(u,t)\,dt\,du=\int_c^d\int_a^x f(u,t)\,du\,dt}$$

### Q6
#### Solution
Posons $h=\frac{b-a}{n}$ et $h'=\frac{d-c}{n}$. Sur chaque cellule $R_{k,\ell}=[u_k,u_{k+1}]\times[t_\ell,t_{\ell+1}]$, la condition (L) donne, pour $(u,t)\in R_{k,\ell}$ :

$$|f(u,t)-f(u_k,t_\ell)|\leq M\left(|u-u_k|+|t-t_\ell|\right)\leq\frac{M\big((b-a)+(d-c)\big)}{n}$$

Par conséquent,

$$\left|\iint_{R_{k,\ell}}f(u,t)\,du\,dt-\frac{(b-a)(d-c)}{n^2}f(u_k,t_\ell)\right|\leq\frac{(b-a)(d-c)}{n^2}\cdot\frac{M\big((b-a)+(d-c)\big)}{n}$$

En sommant sur les $n^2$ cellules, il vient

$$\left|S_n(f)-\int_a^b\int_c^d f(u,t)\,du\,dt\right|\leq\frac{(b-a)(d-c)\,M\big((b-a)+(d-c)\big)}{n}$$

Le membre de droite tend vers $0$, donc

$$\boxed{\lim_{n\to+\infty}S_n(f)=\int_a^b\int_c^d f(u,t)\,du\,dt}$$

## Partie 2 — Noyaux de type positif (Q7–Q11)

### Q7
#### Solution
Soit $K(x,y)=\langle x\,|\,y\rangle_H$. La symétrie de $K$ découle de celle du produit scalaire. Pour $(x_1,\dots,x_n)\in H^n$, la matrice de covariance est

$$\mathrm{Cov}_K(x_1,\dots,x_n)=\begin{pmatrix}K(x_1,x_1)&\cdots&K(x_1,x_n)\\\vdots&\ddots&\vdots\\K(x_n,x_1)&\cdots&K(x_n,x_n)\end{pmatrix}=\begin{pmatrix}\langle x_i\,|\,x_j\rangle_H\end{pmatrix}_{1\leq i,j\leq n}$$

Pour tout $\alpha=(\alpha_1,\dots,\alpha_n)^T\in\mathbb{R}^n$, d'après Q1 :

$$\alpha^T\mathrm{Cov}_K(x_1,\dots,x_n)\,\alpha=\sum_{i,j}\alpha_i\alpha_j\langle x_i\,|\,x_j\rangle_H=\left\|\sum_{i=1}^{n}\alpha_i x_i\right\|_H^2\geq 0$$

Donc $\mathrm{Cov}_K(x_1,\dots,x_n)\in S_n^+(\mathbb{R})$ : **$K$ est un NTP**.

### Q8
#### Solution
Si $K(x,y)=\langle\phi(x)\,|\,\phi(y)\rangle_H$, alors pour tout $(x_1,\dots,x_n)$,

$$\mathrm{Cov}_K(x_1,\dots,x_n)=\big(\langle\phi(x_i)\,|\,\phi(x_j)\rangle_H\big)_{i,j}$$

est la matrice de covariance du noyau produit scalaire évalué aux points $\phi(x_i)$, qui est dans $S_n^+(\mathbb{R})$ d'après Q7. La symétrie de $K$ est évidente. Donc **$K$ est un NTP**.

### Q9
#### Solution
Par définition d'un NTP, $C=\mathrm{Cov}_K(x_1,\dots,x_n)=(K(x_i,x_j))_{i,j}\in S_n^+(\mathbb{R})$. D'après le théorème spectral, $C=PDP^T$ avec $P$ orthogonale et $D=\mathrm{diag}(\lambda_1,\dots,\lambda_n)$, où les $\lambda_i$ sont $\geq 0$ d'après Q2. Posons $Q=P\,\mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})\in M_n(\mathbb{R})$ ; alors $C=QQ^T$, c'est-à-dire

$$K(x_i,x_j)=\sum_{r=1}^{n}Q_{ir}Q_{jr}$$

Prenons $H=\mathbb{R}^n$ muni du produit scalaire canonique et $\phi(x_i)=(Q_{i1},\dots,Q_{in})^T$. Alors

$$\boxed{K(x_i,x_j)=\langle\phi(x_i)\,|\,\phi(x_j)\rangle_H}$$

**$K$ vérifie la propriété (R).**

### Q10
#### Solution
L'application $(f,g)\mapsto\int_0^1 f'(t)g'(t)\,dt$ est clairement bilinéaire et symétrique. Positivité : $\langle f\,|\,f\rangle_H=\int_0^1 f'(t)^2\,dt\geq 0$. Caractère défini : si $\langle f\,|\,f\rangle_H=0$, alors $f'$ est continue par morceaux, positive au sens de son carré d'intégrale nulle : $f'=0$ sur chaque intervalle de continuité de $f'$ ; $f$ est donc constante sur chaque morceau, et par continuité de $f$ sur $[0,1]$, constante sur $[0,1]$. La condition $f(0)=0$ donne $f\equiv 0$.

**C'est bien un produit scalaire sur $H$.**

### Q11
#### Solution
Pour $x\in[0,1]$, posons $\phi(x)=K_x$, où $K_x(y)=K(x,y)=\min(x,y)$. L'application $K_x$ est continue sur $[0,1]$, de classe $C^1$ par morceaux (dérivée égale à $1$ sur $]0,x[$ et à $0$ sur $]x,1[$), et $K_x(0)=\min(x,0)=0$ : donc $K_x\in H$. Sa dérivée vaut $K_x'(t)=\mathbf{1}_{[0,x)}(t)$ presque partout. Pour $x,y\in[0,1]$, supposons $x\leq y$ (le cas $y\leq x$ est symétrique) :

$$\langle K_x\,|\,K_y\rangle_H=\int_0^1 K_x'(t)K_y'(t)\,dt=\int_0^x 1\,dt=x$$

$$\boxed{\langle K_x\,|\,K_y\rangle_H=\min(x,y)=K(x,y)}$$

**$K$ vérifie la propriété (R)**, avec l'espace $H$ de Q10 et $\phi(x)=K_x$.

## Partie 3 — Opérateurs à noyau (Q12–Q23)

### Q12
#### Solution
Supposons $u_K=u_{K_0}$. Fixons $x\in I$ et posons $g(t)=K(x,t)-K_0(x,t)$, qui est continue sur $I$ comme différence de fonctions continues. Pour tout $f\in E$,

$$\int_a^b g(t)f(t)\,dt=u_K(f)(x)-u_{K_0}(f)(x)=0$$

En prenant $f=g\in E$ :

$$\int_a^b g(t)^2\,dt=0$$

La fonction $g^2$ est continue et positive, d'intégrale nulle, donc $g\equiv 0$ sur $I$. Ainsi $K(x,t)=K_0(x,t)$ pour tout $t\in I$, et ceci pour tout $x\in I$ :

$$\boxed{K=K_0}$$

### Q13
#### Solution
**Endomorphisme.** La linéarité de $u_K$ est immédiate. Si $f\in E=C(I,\mathbb{R})$, alors $x\mapsto u_K(f)(x)=\int_a^b K(x,t)f(t)\,dt$ est continue sur $I$ (continuité uniforme de $K$ sur le compact $I\times I$), donc $u_K(f)\in E$. Ainsi $u_K$ est un endomorphisme de $E$.

**Continuité.** Posons $M=\sup_{(x,t)\in I\times I}|K(x,t)|<+\infty$. Pour $f\in E$ et $x\in I$, par Cauchy–Schwarz :

$$|u_K(f)(x)|\leq\int_a^b|K(x,t)|\,|f(t)|\,dt\leq M\sqrt{b-a}\,\|f\|_2$$

Donc

$$\|u_K(f)\|_2^2=\int_a^b|u_K(f)(x)|^2\,dx\leq(b-a)^2M^2\|f\|_2^2$$

$$\boxed{\left\|u_K(f)\right\|_2\leq(b-a)\,M\,\|f\|_2}$$

**$u_K$ est continu.**

### Q14
#### Solution
Pour $f,g\in E$, en développant et en appliquant le théorème de Fubini (Q5–Q6) sur le rectangle $I\times I$ :

$$\langle u_K(f)\,|\,g\rangle=\int_a^b\int_a^b K(x,t)f(t)g(x)\,dt\,dx=\int_a^b f(t)\left(\int_a^b K(x,t)g(x)\,dx\right)dt$$

Par symétrie de $K$, $\int_a^b K(x,t)g(x)\,dx=\int_a^b K(t,x)g(x)\,dx=u_K(g)(t)$, donc

$$\boxed{\langle u_K(f)\,|\,g\rangle=\langle f\,|\,u_K(g)\rangle}$$

**$u_K$ est symétrique.** Si $u_K(f_\lambda)=\lambda f_\lambda$ et $u_K(f_\mu)=\mu f_\mu$ avec $\lambda\neq\mu$, alors

$$\lambda\langle f_\lambda\,|\,f_\mu\rangle=\langle u_K(f_\lambda)\,|\,f_\mu\rangle=\langle f_\lambda\,|\,u_K(f_\mu)\rangle=\mu\langle f_\lambda\,|\,f_\mu\rangle$$

$$(\lambda-\mu)\langle f_\lambda\,|\,f_\mu\rangle=0$$

d'où, comme $\lambda\neq\mu$ :

$$\boxed{\langle f_\lambda\,|\,f_\mu\rangle=0}$$

### Q15
#### Solution
Pour $f\in E$, la fonction $(x,t)\mapsto K(x,t)f(x)f(t)$ est continue sur $I\times I$, donc d'après Q6 (admis pour toute fonction continue) :

$$\langle u_K(f)\,|\,f\rangle=\int_a^b\int_a^b K(x,t)f(t)f(x)\,dt\,dx=\lim_{n\to+\infty}S_n$$

avec

$$S_n=\frac{(b-a)^2}{n^2}\sum_{k=0}^{n-1}\sum_{\ell=0}^{n-1}K(u_k,u_\ell)f(u_k)f(u_\ell)$$

Posons $X=(f(u_0),\dots,f(u_{n-1}))^T\in\mathbb{R}^n$. D'après Q1,

$$S_n=\frac{(b-a)^2}{n^2}\,X^T\mathrm{Cov}_K(u_0,\dots,u_{n-1})\,X\geq 0$$

car $K$ est un NTP. À la limite :

pour tout $f\in E$ :

$$\boxed{\langle u_K(f)\,|\,f\rangle\geq 0}$$

Si $\lambda$ est valeur propre de $u_K$ et $f\neq 0$ vecteur propre associé, alors $\lambda\|f\|_2^2=\langle u_K(f)\,|\,f\rangle\geq 0$ avec $\|f\|_2^2>0$, donc

$$\boxed{\lambda\geq 0}$$

### Q16
#### Solution
Soit $f\in E$ et $g=u_K(f)$ avec $K(x,t)=\min(x,t)$ sur $[0,1]$. Alors

$$g(x)=\int_0^x t f(t)\,dt+x\int_x^1 f(t)\,dt$$

Comme $f$ est continue, $g$ est de classe $C^2$ et, en dérivant :

$$g'(x)=xf(x)+\int_x^1 f(t)\,dt-xf(x)=\int_x^1 f(t)\,dt$$

$$g''(x)=-f(x)$$

$$g(0)=0$$

$$g'(1)=\int_1^1 f(t)\,dt=0$$

Donc $g=u_K(f)$ est solution de $(P)$. **Unicité** : si $g_1,g_2$ sont deux solutions, $h=g_1-g_2$ vérifie $h''=0$, $h(0)=h'(1)=0$ ; ainsi $h(x)=\alpha x+\beta$, $h(0)=0$ donne $\beta=0$ et $h'(1)=0$ donne $\alpha=0$, donc $h\equiv 0$.

**$(P)$ admet une unique solution**, donnée par

$$\boxed{g=u_K(f)}$$

### Q17
#### Solution
Soit $g\neq 0$ tel que $u_K(g)=\lambda g$. D'après Q16 appliquée avec $f=g$, la fonction $u_K(g)$ est $C^2$ et vérifie $(u_K(g))''=-g$, $u_K(g)(0)=0$, $(u_K(g))'(1)=0$. Comme $u_K(g)=\lambda g$ :

$$\lambda g''=-g$$

avec les conditions aux limites $g(0)=0$ et $g'(1)=0$ (héritées de $u_K(g)$) :

Si $\lambda=0$, alors $g=0$, exclu ; de plus $\lambda\geq 0$ d'après Q15, donc $\lambda>0$. Posons $\omega^2=\frac{1}{\lambda}>0$ : $g''+\omega^2g=0$ et $g(0)=0$, donc $g(x)=A\sin(\omega x)$ avec $A\neq 0$. La condition $g'(1)=A\omega\cos\omega=0$ donne $\cos\omega=0$, soit

pour tout $k\in\mathbb{N}$ :

$$\omega_k=\frac{(2k+1)\pi}{2}$$

$$\lambda_k=\frac{1}{\omega_k^2}$$

$$\boxed{\lambda_k=\frac{4}{(2k+1)^2\pi^2}}$$

La suite $(\lambda_k)_{k\in\mathbb{N}}$ est strictement décroissante. Pour chaque $k$, l'espace propre est $\{A\sin(\omega_k x):A\in\mathbb{R}\}$, de **dimension 1**. Un vecteur propre unitaire est

$$\boxed{e_k(x)=\sqrt{2}\,\sin\!\left(\frac{(2k+1)\pi x}{2}\right)}$$

car $\int_0^1 2\sin^2(\omega_k x)\,dx=1$ (puisque $\sin(2\omega_k)=\sin((2k+1)\pi)=0$).

### Q18
#### Solution
Par symétrie de $K$ (le domaine $t\leq x$ et le domaine $x\leq t$ contribuent également) :

$$\int_0^1\int_0^1 K(x,t)^2\,dx\,dt=2\int_0^1\int_0^x t^2\,dt\,dx=2\int_0^1\frac{x^3}{3}\,dx$$

$$\boxed{\int_0^1\int_0^1 K(x,t)^2\,dx\,dt=\frac{1}{6}}$$

D'autre part, comme $\frac{1}{(2k+1)^4}=\frac{1}{16}\cdot\frac{1}{(k+1/2)^4}$ :

$$\sum_{k=0}^{+\infty}\lambda_k^2=\frac{16}{\pi^4}\sum_{k=0}^{+\infty}\frac{1}{(2k+1)^4}=\frac{1}{\pi^4}\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^4}=\frac{1}{\pi^4}\cdot\frac{\pi^4}{96}$$

$$\boxed{\sum_{k=0}^{+\infty}\lambda_k^2=\frac{1}{6}=\int_0^1\int_0^1 K(x,t)^2\,dx\,dt}$$

### Q19
#### Solution
On a $\langle K_x\,|\,e_k\rangle=\int_0^1 K(x,t)e_k(t)\,dt=u_K(e_k)(x)=\lambda_k e_k(x)$. Donc $p_n(K_x)=\sum_{k=0}^{n}\lambda_k e_k(x)e_k$. Par le théorème de Pythagore ($K_x-p_n(K_x)\perp F_n$) :

$$\|K_x-p_n(K_x)\|_2^2=\|K_x\|_2^2-\|p_n(K_x)\|_2^2=\|K_x\|_2^2-\sum_{k=0}^{n}\lambda_k^2 e_k(x)^2$$

En intégrant sur $x\in[0,1]$ et en utilisant Q18 :

$$\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx=\int_0^1\int_0^1 K(x,t)^2\,dx\,dt-\sum_{k=0}^{n}\lambda_k^2=\sum_{k=n+1}^{+\infty}\lambda_k^2$$

Or la série $\sum\lambda_k^2$ converge (Q18), donc son reste tend vers $0$ :

$$\boxed{\lim_{n\to+\infty}\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx=0}$$

### Q20
#### Solution
D'après ce qui précède, $p_n(K_x)=\sum_{k=0}^{n}\lambda_k e_k(x)e_k$, donc

$$u_K(f)(x)-\sum_{k=0}^{n}\lambda_k\langle e_k\,|\,f\rangle e_k(x)=\langle K_x-p_n(K_x)\,|\,f\rangle$$

Par Cauchy–Schwarz, puis en élevant au carré et en intégrant sur $x$ :

$$\left\|u_K(f)-\sum_{k=0}^{n}\lambda_k\langle e_k\,|\,f\rangle e_k\right\|_2^2\leq\|f\|_2^2\int_0^1\|K_x-p_n(K_x)\|_2^2\,dx$$

Le membre de droite tend vers $0$ d'après Q19, donc

$$\boxed{\lim_{n\to+\infty}\left\|u_K(f)-\sum_{k=0}^{n}\lambda_k\langle e_k\,|\,f\rangle e_k\right\|_2=0}$$

### Q21
#### Solution
La suite $(\lambda_k)$ est sommable car $\lambda_k\sim\frac{4}{\pi^2(2k)^2}$. Comme $|e_k(x)|\leq\sqrt{2}$ et $|\langle e_k\,|\,f\rangle|\leq\|f\|_2$ (Cauchy–Schwarz, $\|e_k\|_2=1$) :

$$\sup_{x\in[0,1]}\left|\lambda_k\langle e_k\,|\,f\rangle e_k(x)\right|\leq\sqrt{2}\,\lambda_k\,\|f\|_2$$

La série $\sum\sqrt{2}\lambda_k\|f\|_2$ converge, donc par le critère de Weierstrass la série de fonctions $\sum\lambda_k\langle e_k\,|\,f\rangle e_k$ **converge uniformément** (normalement) sur $[0,1]$. Sa somme $S$ est continue. D'après Q20, $S=u_K(f)$ dans $L^2([0,1])$ ; deux fonctions continues égales presque partout sont égales partout :

pour tout $x\in[0,1]$ :

$$\boxed{u_K(f)(x)=\sum_{k=0}^{+\infty}\lambda_k\langle e_k\,|\,f\rangle e_k(x)}$$

### Q22
#### Solution
Posons $K_0(x,y)=\sum_{k=0}^{+\infty}\lambda_k e_k(x)e_k(y)$. Comme $|\lambda_k e_k(x)e_k(y)|\leq 2\lambda_k$ et que $\sum\lambda_k$ converge, la série converge normalement sur $[0,1]^2$ : $K_0$ est continue et symétrique. Pour $f\in E$ et $x\in[0,1]$, la convergence uniforme en $t$ (car $f$ est bornée) permet d'intégrer terme à terme :

$$u_{K_0}(f)(x)=\int_0^1 K_0(x,t)f(t)\,dt=\sum_{k=0}^{+\infty}\lambda_k e_k(x)\int_0^1 e_k(t)f(t)\,dt=\sum_{k=0}^{+\infty}\lambda_k\langle e_k\,|\,f\rangle e_k(x)$$

D'après Q21, ceci vaut $u_K(f)(x)$ pour tout $x$. Donc $u_{K_0}=u_K$, et comme $K$ et $K_0$ sont continues et symétriques, Q12 donne $K=K_0$ :

pour tout $(x,y)\in[0,1]^2$ :

$$\boxed{K(x,y)=\sum_{k=0}^{+\infty}\lambda_k\,e_k(x)\,e_k(y)}$$

### Q23
#### Solution
En intégrant l'égalité (1) de Q22 suivant la diagonale $x=y$ (la convergence est uniforme sur $[0,1]^2$, donc on intègre terme à terme) :

$$\int_0^1 K(x,x)\,dx=\sum_{k=0}^{+\infty}\lambda_k\int_0^1 e_k(x)^2\,dx=\sum_{k=0}^{+\infty}\lambda_k$$

Or $K(x,x)=x$, donc $\int_0^1 K(x,x)\,dx=\int_0^1 x\,dx=\frac{1}{2}$. Ainsi

$$\sum_{k=0}^{+\infty}\frac{4}{(2k+1)^2\pi^2}=\frac{1}{2}$$

c'est-à-dire, puisque $\frac{1}{(2k+1)^2}=\frac{1}{4}\cdot\frac{1}{(k+1/2)^2}$ :

$$\boxed{\sum_{k=0}^{+\infty}\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}}$$

## Bilan

- **Partie 1** : $X^TAX=\sum a_{ij}x_ix_j$ (Q1) ; $A\in S_n^+\Rightarrow$ spectre $\geq 0$ (Q2, via $X^TAX=\lambda\|X\|^2$) ; continuité de $\phi$ puis $C^1$ de $\psi$ avec $\psi'(x)=\int_c^d f(x,t)dt$ (Q3–Q4) ; Fubini sur un rectangle (Q5) ; sommes de Riemann doubles : l'erreur est contrôlée cellule par cellule grâce à la condition (L) (Q6).
- **Partie 2** : un NTP est un noyau symétrique dont toutes les matrices de covariance sont dans $S_n^+$ ; propriété (R) $\Leftrightarrow$ factorisation $K(x,y)=\langle\phi(x)|\phi(y)\rangle$ ; sur un ensemble fini, tout NTP vérifie (R) par diagonalisation de la matrice de covariance et extraction d'une racine carrée (Q9) ; le noyau $\min(x,y)$ vérifie (R) via $K_x\mapsto\min(x,\cdot)$ dans $H$ muni de $\int f'g'$ (Q10–Q11).
- **Partie 3** : unicité du noyau (Q12, test $f=g$) ; $u_K$ endomorphisme continu de norme $\leq(b-a)\sup|K|$ et symétrique (Q13–Q14, Fubini + symétrie de $K$) ; si $K$ est un NTP, $\langle u_K(f)|f\rangle\geq 0$ par passage à la limite sur les sommes de Riemann (Q15) et le spectre est positif. Pour $K(x,t)=\min(x,t)$ : $u_K(f)$ résout $g''=-f$, $g(0)=g'(1)=0$ (Q16) ; le spectre est $\lambda_k=\frac{4}{(2k+1)^2\pi^2}$ avec $e_k(x)=\sqrt2\sin(\frac{(2k+1)\pi x}{2})$ (Q17) ; $\iint K^2=\sum\lambda_k^2=\frac16$ (Q18) ; convergence $L^2$ de $K_x$ vers $p_n(K_x)$ (Q19) puis de $u_K(f)$ vers sa série spectrale (Q20, Cauchy–Schwarz) ; convergence uniforme par Weierstrass car $\sum\lambda_k<+\infty$ (Q21) ; formule de Mercer $K(x,y)=\sum\lambda_k e_k(x)e_k(y)$ par unicité du noyau (Q22) ; trace $\int_0^1 K(x,x)dx=\sum\lambda_k=\frac12$, d'où $\sum\frac{1}{(k+1/2)^2}=\frac{\pi^2}{2}$ (Q23).
- **Méthodes à retenir** : somme de Riemann + positivité des matrices de covariance (Q15) ; réduction d'un problème spectral d'opérateur intégral à une EDO avec conditions aux limites (Q17) ; Pythagore + identité $\langle K_x,e_k\rangle=\lambda_k e_k(x)$ (Q19) ; Weierstrass + unicité du noyau pour Mercer (Q21–Q22).
- **Limite de la source** : extraction texte où quelques délimiteurs ont été remplacés par des caractères de contrôle (condition (L), Q5, Q18, Q23) ; formes restituées, voir la revue. Aucune figure dans l'énoncé, aucune valeur numérique inventée.
