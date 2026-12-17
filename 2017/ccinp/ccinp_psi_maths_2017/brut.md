# CCINP PSI — Maths 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière PSI, session 2017 (mardi 2 mai, 14 h – 18 h, 4 heures ; calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, soit **30 questions** au total :

- **Problème 1 — algèbre (Q1 à Q9)** : matrices antisymétriques réelles et transformation de Cayley. Après un exemple en dimension 2 (Q1–Q3), on montre que $A \mapsto R = (I_n+A)^{-1}(I_n-A)$ envoie les matrices antisymétriques réelles sur les matrices orthogonales de déterminant 1 telles que $I_n+R$ soit inversible (Q4–Q8), avec l'application aux rotations de $\mathbb{R}^3$ (Q9) ;
- **Problème 2 — analyse (Q10 à Q30)** : le phénomène de Gibbs. Lemmes de Riemann–Lebesgue (Q10–Q13), calcul de l'intégrale de Dirichlet $\int_0^{+\infty}\frac{\sin t}{t}\,dt = \frac{\pi}{2}$ par transformée de Laplace et variation des constantes (Q14–Q21), puis mise en évidence du dépassement de Gibbs pour la série de Fourier de la fonction créneau (Q22–Q30) : le premier maximum de $S_n$ tend vers $\frac{2}{\pi}\int_0^\pi\frac{\sin x}{x}\,dx \approx 1{,}179$.

## Problème 1 — Partie I : Un exemple en dimension 2

### Q1
#### Solution

$$A=\begin{pmatrix}0&t\\-t&0\end{pmatrix},\qquad \chi_A(X)=\det(XI_2-A)=X^2+t^2$$

$$\boxed{\operatorname{Sp}(A)=\{it,\,-it\}}$$

Les valeurs propres complexes de $A$ sont $it$ et $-it$ (imaginaires purs ; si $t=0$, $0$ est valeur propre double).

### Q2
#### Solution

$$I_2-A=\begin{pmatrix}1&-t\\t&1\end{pmatrix},\qquad (I_2-A)^{-1}=\frac{1}{1+t^2}\begin{pmatrix}1&t\\-t&1\end{pmatrix}$$

$$R=(I_2+A)(I_2-A)^{-1}=\frac{1}{1+t^2}\begin{pmatrix}1-t^2&2t\\-2t&1-t^2\end{pmatrix}$$

Les matrices $I_2+A$ et $I_2-A$ commutent (polynômes en $A$), et $A^T=-A$, donc

$$R^T=(I_2+A)^{-1}(I_2-A)$$

$$R^TR=(I_2+A)^{-1}(I_2-A)(I_2+A)(I_2-A)^{-1}=I_2$$

car $(I_2-A)(I_2+A)=I_2-A^2=(I_2+A)(I_2-A)$. Ainsi $R$ est orthogonale, et

$$\det R=\frac{\det(I_2+A)}{\det(I_2-A)}=\frac{1+t^2}{1+t^2}=1$$

$$\boxed{R\in SO(2)}$$

C'est la rotation d'angle $\theta$ tel que $\cos\theta=\frac{1-t^2}{1+t^2}$ et $\sin\theta=\frac{2t}{1+t^2}$, c'est-à-dire $t=\tan\frac{\theta}{2}$.

### Q3
#### Solution

$\theta\notin\pi\mathbb{Z}$ entraîne $1+\cos\theta\neq 0$, donc $I_2+R_\theta$ est inversible :

$$\det(I_2+R_\theta)=(1+\cos\theta)^2+\sin^2\theta=2(1+\cos\theta)\neq 0$$

$$M=(I_2+R_\theta)^{-1}(I_2-R_\theta)=\frac{1}{2(1+\cos\theta)}\begin{pmatrix}0&2\sin\theta\\-2\sin\theta&0\end{pmatrix}$$

$$\boxed{M=\begin{pmatrix}0&\tan\frac{\theta}{2}\\-\tan\frac{\theta}{2}&0\end{pmatrix}}$$

$M$ est antisymétrique, de la même forme que la matrice $A$ de Q1 avec $t=\tan\frac{\theta}{2}$.

## Problème 1 — Partie II : Matrices antisymétriques et matrices orthogonales

### Q4
#### Solution

Si $BC=CB$, en multipliant à gauche par $C^{-1}$ il vient $C^{-1}BC=B$, puis en multipliant à droite par $C^{-1}$ :

$$\boxed{BC^{-1}=C^{-1}B}$$

### Q5
#### Solution

On calcule de deux façons ${}^t(AX)\,\overline{X}$. D'une part :

$${}^t(AX)\overline{X}=\lambda\,{}^tX\overline{X}=\lambda\|X\|^2$$

D'autre part, comme $A^T=-A$ et $A\overline{X}=\overline{AX}=\overline{\lambda}\,\overline{X}$ :

$${}^t(AX)\overline{X}={}^tX A^T\overline{X}=-{}^tX A\overline{X}=-\overline{\lambda}\,{}^tX\overline{X}=-\overline{\lambda}\|X\|^2$$

Comme $X\neq 0$, on a $\|X\|^2>0$, donc $\lambda=-\overline{\lambda}$ :

$$\boxed{\operatorname{Re}(\lambda)=0}$$

Toute valeur propre complexe de $A$ est un imaginaire pur (éventuellement nul).

### Q6
#### Solution

D'après Q5, le spectre de $A$ est inclus dans $i\mathbb{R}$, donc $-1$ n'est pas valeur propre de $A$ : $I_n+A$ est inversible. De plus $(I_n-A)(I_n+A)=I_n-A^2=(I_n+A)(I_n-A)$, d'où, en multipliant à gauche et à droite par $(I_n+A)^{-1}$ :

$$\boxed{(I_n-A)(I_n+A)^{-1}=(I_n+A)^{-1}(I_n-A)}$$

Posons $R=(I_n+A)^{-1}(I_n-A)$. Alors $R^T=(I_n+A)(I_n-A)^{-1}$ (car $A^T=-A$), et tous ces facteurs commutent deux à deux (polynômes en $A$), donc

$$R^TR=(I_n+A)(I_n-A)^{-1}(I_n+A)^{-1}(I_n-A)=I_n$$

$$\boxed{R\in O(n)}$$

### Q7
#### Solution

$$\det R=\frac{\det(I_n-A)}{\det(I_n+A)}$$

Or $\det(I_n-A)=\det\big((I_n-A)^T\big)=\det(I_n+A)$, donc

$$\boxed{\det R=1}$$

### Q8
#### Solution

$A=(I_n+R)^{-1}(I_n-R)$. Comme $R$ est orthogonale, $R^T=R^{-1}$, donc

$$A^T=(I_n-R^T)\big((I_n+R)^T\big)^{-1}=(I_n-R^{-1})(I_n+R^{-1})^{-1}$$

Or $I_n-R^{-1}=-(I_n-R)R^{-1}$ et $(I_n+R^{-1})^{-1}=R(I_n+R)^{-1}$, d'où

$$A^T=-(I_n-R)(I_n+R)^{-1}=-(I_n+R)^{-1}(I_n-R)=-A$$

$$\boxed{A^T=-A}$$

### Q9
#### Solution

Les valeurs propres de la matrice $R$ d'une rotation d'angle $\theta\in]-\pi,\pi[$ sont $1$, $e^{i\theta}$, $e^{-i\theta}$ ; comme $\theta\neq\pm\pi$, $-1$ n'est pas valeur propre de $R$, donc $I_3+R$ est inversible. D'après Q8, la matrice

$$A=(I_3+R)^{-1}(I_3-R)$$

est antisymétrique réelle, et de $(I_3+R)A=I_3-R$ on tire $R(I_3+A)=I_3-A$, d'où

$$\boxed{R=(I_3+A)^{-1}(I_3-A)}$$

(On peut préciser $A=-\tan\frac{\theta}{2}\,\Omega_u$, où $\Omega_u$ est la matrice de l'endomorphisme $v\mapsto u\wedge v$.)

## Problème 2 — Partie I : Résultats préliminaires

### Q10
#### Solution

Par intégration par parts ($f$ est $C^1$ sur $[0,2\pi]$) :

$$\int_0^{2\pi}f(t)\cos(nt)\,dt=\left[\frac{f(t)\sin(nt)}{n}\right]_0^{2\pi}-\frac1n\int_0^{2\pi}f'(t)\sin(nt)\,dt$$

Le crochet est nul car $\sin(2\pi n)=\sin 0=0$, donc

$$\left|\int_0^{2\pi}f(t)\cos(nt)\,dt\right|\le\frac1n\int_0^{2\pi}|f'(t)|\,dt\xrightarrow[n\to\infty]{}0$$

### Q11
#### Solution

Soit $\Phi(x)=\int_0^x\varphi(t)\,dt$ la primitive de $\varphi$ nulle en $0$. Alors

$$\Phi(x+2\pi)-\Phi(x)=\int_x^{x+2\pi}\varphi(t)\,dt=\int_0^{2\pi}\varphi(t)\,dt=0$$

par $2\pi$-périodicité de $\varphi$ et nullité de sa moyenne sur une période : $\Phi$ est $2\pi$-périodique, continue, donc bornée sur $\mathbb{R}$ : $|\Phi|\le M$. Pour $f\in C^1([a,b])$, comme $\varphi(nt)=\frac1n\frac{d}{dt}\Phi(nt)$, une intégration par parts donne

$$\int_a^b f(t)\varphi(nt)\,dt=\frac1n\Big[f(t)\Phi(nt)\Big]_a^b-\frac1n\int_a^b f'(t)\Phi(nt)\,dt$$

d'où

$$\left|\int_a^b f(t)\varphi(nt)\,dt\right|\le\frac{M}{n}\left(|f(b)|+|f(a)|+\int_a^b|f'(t)|\,dt\right)\xrightarrow[n\to\infty]{}0$$

### Q12
#### Solution

$\varphi$ est continue et $2\pi$-périodique, donc bornée : posons $M=\sup_{\mathbb{R}}|\varphi|$ (constante ne dépendant que de $\varphi$). Alors

$$\left|\int_\alpha^\beta h(t)\varphi(nt)\,dt\right|\le\left|\int_\alpha^\beta (h-g)(t)\varphi(nt)\,dt\right|+\left|\int_\alpha^\beta g(t)\varphi(nt)\,dt\right|$$

$$\le\varepsilon\int_\alpha^\beta|\varphi(nt)|\,dt+\left|\int_\alpha^\beta g(t)\varphi(nt)\,dt\right|\le M|\beta-\alpha|\,\varepsilon+\left|\int_\alpha^\beta g(t)\varphi(nt)\,dt\right|$$

**Extension aux fonctions continues.** Soit $f$ continue sur $[a,b]$ et $\varepsilon>0$ ; par le théorème de Weierstrass (admis), il existe un polynôme $g$ tel que $\sup_{[a,b]}|f-g|\le\varepsilon$. D'après l'inégalité ci-dessus et Q11 (appliquée à $g$, qui est $C^1$) :

$$\limsup_{n\to\infty}\left|\int_a^b f(t)\varphi(nt)\,dt\right|\le M|b-a|\,\varepsilon$$

Comme $\varepsilon$ est arbitraire, la limite est nulle. **Cas continu par morceaux** : on découpe $[a,b]$ selon la subdivision entre les points de discontinuité de $f$ ; sur chaque sous-intervalle, $f$ se prolonge en une fonction continue (limites finies aux bornes), on applique le cas continu, et on somme les contributions.

### Q13
#### Solution

On écrit $\sin^2(nt)=\frac{1-\cos(2nt)}{2}$ :

$$\int_a^b f(t)\sin^2(nt)\,dt=\frac12\int_a^b f(t)\,dt-\frac12\int_a^b f(t)\cos(2nt)\,dt$$

La fonction $\psi(u)=\cos(2u)$ est $2\pi$-périodique, continue, de moyenne nulle sur $[0,2\pi]$ ; le résultat de Q12 appliqué à $\psi$ (avec $\psi(nt)=\cos(2nt)$) donne $\int_a^b f(t)\cos(2nt)\,dt\to0$. D'où

$$\boxed{\lim_{n\to\infty}\int_a^b f(t)\sin^2(nt)\,dt=\frac12\int_a^b f(t)\,dt}$$

## Problème 2 — Partie II : L'intégrale de Dirichlet

### Q14
#### Solution

Pour $X>a$, par intégration par parts avec $F'=f$ :

$$\int_a^X\frac{f(t)}{t}\,dt=\left[\frac{F(t)}{t}\right]_a^X+\int_a^X\frac{F(t)}{t^2}\,dt=\frac{F(X)}{X}-\frac{F(a)}{a}+\int_a^X\frac{F(t)}{t^2}\,dt$$

Comme $F$ est bornée ($|F|\le M$), $\frac{F(X)}{X}\to0$ quand $X\to+\infty$, et $\int_a^{+\infty}\frac{|F(t)|}{t^2}\,dt\le\frac{M}{a}<+\infty$ : l'intégrale $\int_a^{+\infty}\frac{F(t)}{t^2}\,dt$ converge absolument, donc $\int_a^{+\infty}\frac{f(t)}{t}\,dt$ converge et

$$\boxed{\int_a^{+\infty}\frac{f(t)}{t}\,dt=\int_a^{+\infty}\frac{F(t)}{t^2}\,dt-\frac{F(a)}{a}}$$

### Q15
#### Solution

**Convergence.** En $0$, $\frac{\sin t}{t}\to1$ et $\frac{\sin^2 t}{t^2}\to1$ : les deux intégrandes se prolongent continûment. En $+\infty$ : $\int_0^X\sin t\,dt$ est bornée et $\frac1t$ décroît vers $0$, donc le critère de Dirichlet assure la convergence de $\int_0^{+\infty}\frac{\sin t}{t}\,dt$ ; et $\left|\frac{\sin^2 t}{t^2}\right|\le\frac{1}{t^2}$, intégrable en $+\infty$, assure la convergence absolue de $\int_0^{+\infty}\frac{\sin^2 t}{t^2}\,dt$.

**Égalité.** Pour $0<\varepsilon<X$, par intégration par parts :

$$\int_\varepsilon^X\frac{\sin^2 t}{t^2}\,dt=\left[-\frac{\sin^2 t}{t}\right]_\varepsilon^X+\int_\varepsilon^X\frac{\sin(2t)}{t}\,dt$$

Quand $\varepsilon\to0^+$, $\frac{\sin^2\varepsilon}{\varepsilon}\to0$ et, par le changement de variable $u=2t$, $\int_\varepsilon^X\frac{\sin(2t)}{t}\,dt=\int_{2\varepsilon}^{2X}\frac{\sin u}{u}\,du\to\int_0^{2X}\frac{\sin u}{u}\,du$ ; quand $X\to+\infty$, $\frac{\sin^2 X}{X}\to0$ et $\int_0^{2X}\frac{\sin u}{u}\,du\to\int_0^{+\infty}\frac{\sin u}{u}\,du$. D'où

$$\boxed{\int_0^{+\infty}\frac{\sin t}{t}\,dt=\int_0^{+\infty}\frac{\sin^2 t}{t^2}\,dt}$$

### Q16
#### Solution

Pour $x\ge0$ et $t\ge0$, $|f(t)e^{-xt}|\le|f(t)|$, et $\int_0^{+\infty}|f(t)|\,dt<+\infty$ : l'intégrale définissant $L(f)(x)$ converge absolument, $L(f)$ est bien définie sur $\mathbb{R}_+$. Si $x_n\to x$ dans $\mathbb{R}_+$, les fonctions $t\mapsto f(t)e^{-x_n t}$ convergent simplement vers $t\mapsto f(t)e^{-xt}$ et sont dominées par $|f(t)|$, intégrable : par convergence dominée, $L(f)(x_n)\to L(f)(x)$. Donc

$$\boxed{L(f)\text{ est continue sur }\mathbb{R}_+}$$

### Q17
#### Solution

**Classe $C^\infty$ sur $]0,+\infty[$.** Soit $0<a<b$. Pour $x\in[a,b]$ et $k\in\mathbb{N}$, $f$ étant bornée ($|f|\le M$) :

$$\left|\frac{\partial^k}{\partial x^k}\big(f(t)e^{-xt}\big)\right|=t^k|f(t)|e^{-xt}\le M t^k e^{-at}$$

et $t\mapsto M t^k e^{-at}$ est intégrable sur $[0,+\infty[$. Le théorème de dérivation sous le signe somme donne $L(f)\in C^\infty(]0,+\infty[)$ avec

$$L(f)^{(k)}(x)=(-1)^k\int_0^{+\infty}t^k f(t)e^{-xt}\,dt$$

**Limite en $+\infty$.** Quand $x\to+\infty$, $e^{-xt}\to0$ pour tout $t>0$, et $|f(t)e^{-xt}|\le|f(t)|$ est intégrable ; par convergence dominée,

$$\boxed{\lim_{x\to+\infty}L(f)(x)=0}$$

### Q18
#### Solution

**1.** Par dérivation sous le signe somme (Q17) :

$$L(f)''(x)=\int_0^{+\infty}\frac{t^2 e^{-xt}}{1+t^2}\,dt$$

donc

$$L(f)''(x)+L(f)(x)=\int_0^{+\infty}e^{-xt}\,dt=\frac1x$$

$$\boxed{L(f)''+L(f)=\frac1x\quad\text{sur }]0,+\infty[\ \ (E)}$$

**2.** Variation des constantes : on cherche $y=\alpha(x)\cos x+\beta(x)\sin x$ avec la contrainte $\alpha'(x)\cos x+\beta'(x)\sin x=0$. Alors $y'=-\alpha\sin x+\beta\cos x$ et $y''+y=-\alpha'\sin x+\beta'\cos x$. Il faut donc $-\alpha'\sin x+\beta'\cos x=\frac1x$, ce qui avec la contrainte donne

$$\alpha'(x)=-\frac{\sin x}{x}$$

$$\beta'(x)=\frac{\cos x}{x}$$

On peut prendre (les intégrales convergent par le critère de Dirichlet pour $x>0$)

$$\alpha(x)=\int_x^{+\infty}\frac{\sin t}{t}\,dt$$

$$\beta(x)=-\int_x^{+\infty}\frac{\cos t}{t}\,dt$$

c'est-à-dire $f_1(t)=\frac{\sin t}{t}$ et $f_2(t)=-\frac{\cos t}{t}$.

**3.** Avec ces $\alpha,\beta$, en posant $t=x+s$ dans les intégrales :

$$y(x)=\int_0^{+\infty}\frac{\cos x\sin(x+s)-\sin x\cos(x+s)}{x+s}\,ds=\int_0^{+\infty}\frac{\sin s}{x+s}\,ds$$

$$\boxed{g(x)=\int_0^{+\infty}\frac{\sin t}{x+t}\,dt\text{ est solution de }(E)\text{ sur }]0,+\infty[}$$

### Q19
#### Solution

Par intégration par parts :

$$g(x)=\left[-\frac{\cos t}{x+t}\right]_0^{+\infty}-\int_0^{+\infty}\frac{\cos t}{(x+t)^2}\,dt=\frac1x-\int_0^{+\infty}\frac{\cos t}{(x+t)^2}\,dt$$

donc

$$|g(x)|\le\frac1x+\int_0^{+\infty}\frac{dt}{(x+t)^2}=\frac2x\xrightarrow[x\to+\infty]{}0$$

D'autre part, $L(f)$ et $g$ sont deux solutions de $(E)$ sur $]0,+\infty[$, donc $L(f)-g=a\cos x+b\sin x$. Quand $x\to+\infty$, $L(f)(x)\to0$ (Q17) et $g(x)\to0$, donc $a\cos x+b\sin x\to0$ ; en évaluant en $x=2k\pi$ puis en $x=\frac{\pi}{2}+2k\pi$, on obtient $a=0$ puis $b=0$. Ainsi

$$\boxed{\forall x>0,\quad L(f)(x)=\int_0^{+\infty}\frac{\sin t}{x+t}\,dt}$$

### Q20
#### Solution

$$\int_0^{+\infty}\left(\frac{\sin t}{x+t}-\frac{\sin t}{t}\right)dt=-x\int_0^{+\infty}\frac{\sin t}{t(x+t)}\,dt$$

Or $|\sin t|\le t$ et $x+t\ge t$, donc

$$\left|\int_0^{+\infty}\frac{\sin t}{t(x+t)}\,dt\right|\le\int_0^1\frac{dt}{x+t}+\int_1^{+\infty}\frac{dt}{t^2}=\ln\!\left(1+\frac1x\right)+1$$

d'où

$$\left|\int_0^{+\infty}\left(\frac{\sin t}{x+t}-\frac{\sin t}{t}\right)dt\right|\le x\left(\ln\!\left(1+\frac1x\right)+1\right)\xrightarrow[x\to0^+]{}0$$

$$\boxed{\lim_{x\to0^+}\int_0^{+\infty}\frac{\sin t}{x+t}\,dt=\int_0^{+\infty}\frac{\sin t}{t}\,dt}$$

### Q21
#### Solution

D'après Q19 et Q20, $\lim_{x\to0^+}L(f)(x)=\int_0^{+\infty}\frac{\sin t}{t}\,dt$. Or $L(f)$ est continue en $0$ (Q16), donc $\lim_{x\to0^+}L(f)(x)=L(f)(0)=\int_0^{+\infty}\frac{dt}{1+t^2}=\frac{\pi}{2}$. Ainsi

$$\boxed{\int_0^{+\infty}\frac{\sin t}{t}\,dt=\frac{\pi}{2}}$$

## Problème 2 — Partie III : Phénomène de Gibbs

### Q22
#### Solution

$$S_n'(x)=\frac4\pi\sum_{k=0}^n\cos\big((2k+1)x\big)$$

et l'identité $\sum_{k=0}^n\cos((2k+1)x)=\frac{\sin(2(n+1)x)}{2\sin x}$ (partie réelle de la somme géométrique $\sum_{k=0}^n e^{i(2k+1)x}$) donne

$$S_n'(x)=\frac{2}{\pi}\frac{\sin(2(n+1)x)}{\sin x}$$

Comme $S_n(0)=0$, on intègre :

$$\boxed{\forall n\in\mathbb{N},\ \forall x\in[0,\pi],\quad S_n(x)=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{\sin t}\,dt}$$

### Q23
#### Solution

L'identité géométrique finie $\sum_{k=0}^n(-t^2)^k=\frac{1-(-t^2)^{n+1}}{1+t^2}$ s'écrit

$$\frac{1}{1+t^2}-\sum_{k=0}^n(-1)^k t^{2k}=\frac{(-1)^{n+1}t^{2n+2}}{1+t^2}$$

En intégrant entre $0$ et $1$ (avec $\int_0^1\frac{dt}{1+t^2}=\frac{\pi}{4}$ et $\int_0^1 t^{2k}\,dt=\frac{1}{2k+1}$) :

$$\boxed{\frac{\pi}{4}-\sum_{k=0}^n\frac{(-1)^k}{2k+1}=(-1)^{n+1}\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt}$$

Or $\left|\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\right|\le\int_0^1 t^{2n+2}\,dt=\frac{1}{2n+3}\to0$, donc

$$\boxed{\sum_{k=0}^{+\infty}\frac{(-1)^k}{2k+1}=\frac{\pi}{4}}$$

### Q24
#### Solution

$\sin\left((2k+1)\frac{\pi}{2}\right)=(-1)^k$, donc

$$S_n\left(\frac{\pi}{2}\right)=\frac4\pi\sum_{k=0}^n\frac{(-1)^k}{2k+1}\xrightarrow[n\to\infty]{}\frac4\pi\cdot\frac{\pi}{4}$$

$$\boxed{\lim_{n\to\infty}S_n\left(\frac{\pi}{2}\right)=1}$$

### Q25
#### Solution

$\sin((2k+1)(\pi-x))=\sin((2k+1)x)$ (car $\cos((2k+1)\pi)=-1$), donc

$$S_n(\pi-x)=S_n(x)$$

Soit $x\in]0,\frac{\pi}{2}]$. D'après Q22,

$$S_n(x)=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{\sin t}\,dt=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{t}\,dt+\frac2\pi\int_0^x\sin(2(n+1)t)\,g(t)\,dt$$

avec $g(t)=\frac{1}{\sin t}-\frac1t$ pour $t>0$ et $g(0)=0$ : $g$ est continue sur $[0,\pi]$. Le lemme de Riemann–Lebesgue (résultat de Q12, appliqué à $\psi(u)=\sin(2u)$, $2\pi$-périodique de moyenne nulle) donne

$$\int_0^x\sin(2(n+1)t)\,g(t)\,dt\xrightarrow[n\to\infty]{}0$$

et par le changement de variable $u=2(n+1)t$,

$$\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{t}\,dt=\frac2\pi\int_0^{2(n+1)x}\frac{\sin u}{u}\,du\xrightarrow[n\to\infty]{}\frac2\pi\cdot\frac{\pi}{2}=1$$

où l'on a utilisé Q21 et le fait que $2(n+1)x\to+\infty$. Donc

$$\boxed{\forall x\in]0,\tfrac{\pi}{2}],\quad\lim_{n\to\infty}S_n(x)=1}$$

### Q26
#### Solution

Sur $]0,\frac{\pi}{2}]$, Q25 donne $S_n(x)\to1=f(x)$. Sur $]\frac{\pi}{2},\pi[$, on écrit $x=\pi-(\pi-x)$ avec $\pi-x\in]0,\frac{\pi}{2}[$, et Q25 (symétrie $S_n(\pi-x)=S_n(x)$) donne $S_n(x)\to1=f(x)$. En $0$ et $\pi$, $S_n=0=f$. Enfin $S_n$ et $f$ sont $2\pi$-périodiques et impaires, ce qui étend la convergence simple à $\mathbb{R}$ tout entier :

$$\boxed{S_n\xrightarrow[n\to\infty]{}f\ \text{simplement sur }\mathbb{R}}$$

### Q27
#### Solution

Pour $x\in]0,\pi]$, quand $n\to\infty$, $2(n+1)\sin\frac{x}{2(n+1)}\to x$ (car $\frac{\sin u}{u}\to1$), donc

$$\varphi_n(x)=\frac{\sin x}{2(n+1)\sin\frac{x}{2(n+1)}}\xrightarrow[n\to\infty]{}\frac{\sin x}{x}=\varphi(x)$$

et $\varphi_n(0)=1=\varphi(0)$. Ainsi

$$\boxed{\varphi_n\xrightarrow[n\to\infty]{}\varphi\ \text{simplement sur }[0,\pi]}$$

### Q28
#### Solution

$\varphi(x)=\frac{\sin x}{x}$ pour $x>0$ et $\varphi(0)=1$ est continue sur $[0,\pi]$ (a fortiori sur $[0,\frac{\pi}{2}]$). D'après Q22 au point $x_n=\frac{\pi}{2(n+1)}$, par le changement de variable $x=2(n+1)t$ :

$$S_n\left(\frac{\pi}{2(n+1)}\right)=\frac2\pi\int_0^{\pi}\frac{\sin x}{2(n+1)\sin\frac{x}{2(n+1)}}\,dx=\frac2\pi\int_0^\pi\varphi_n(x)\,dx$$

Pour $x\in[0,\pi]$, $u=\frac{x}{2(n+1)}\in[0,\frac{\pi}{2}]$ et $\sin u\ge\frac{2u}{\pi}$, donc

$$|\varphi_n(x)|=\frac{\sin x}{2(n+1)\sin u}\le\frac{x}{\frac{2x}{\pi}}=\frac{\pi}{2}$$

Par convergence dominée (convergence simple de Q27, borne uniforme $\frac{\pi}{2}$ intégrable sur $[0,\pi]$) :

$$\boxed{\lim_{n\to\infty}S_n\left(\frac{\pi}{2(n+1)}\right)=\frac2\pi\int_0^\pi\frac{\sin x}{x}\,dx}$$

Pour $n$ assez grand, $x_n\in]0,\pi[$ donc $f(x_n)=1$, et Q21 donne $1=\frac2\pi\int_0^{+\infty}\frac{\sin x}{x}\,dx$, d'où

$$\boxed{\lim_{n\to\infty}\left[f\left(\frac{\pi}{2(n+1)}\right)-S_n\left(\frac{\pi}{2(n+1)}\right)\right]=\frac2\pi\int_\pi^{+\infty}\frac{\sin x}{x}\,dx}$$

### Q29
#### Solution

La série $\frac{\sin x}{x}=\sum_{n=0}^{+\infty}\frac{(-1)^n x^{2n}}{(2n+1)!}$ converge normalement sur $[0,\pi]$ (car $\sum_{n}\frac{\pi^{2n}}{(2n+1)!}<+\infty$), donc on intègre terme à terme :

$$\boxed{\int_0^\pi\frac{\sin x}{x}\,dx=\sum_{n=0}^{+\infty}\frac{(-1)^n\pi^{2n+1}}{(2n+1)(2n+1)!}}$$

D'après Q28, $\lim_n\left[S_n(x_n)-f(x_n)\right]=\frac2\pi\int_0^\pi\frac{\sin x}{x}\,dx-1$, c'est-à-dire

$$\boxed{\lim_{n\to\infty}\left[S_n\left(\frac{\pi}{2(n+1)}\right)-f\left(\frac{\pi}{2(n+1)}\right)\right]=2\sum_{n=0}^{+\infty}\frac{(-1)^n\pi^{2n}}{(2n+1)(2n+1)!}-1}$$

### Q30
#### Solution

Posons $a_n=\frac{\pi^{2n}}{(2n+1)(2n+1)!}$ et $A=\sum_{n=0}^{+\infty}(-1)^n a_n$. La suite $(a_n)$ est positive, décroissante — car $\frac{a_{n+1}}{a_n}=\frac{\pi^2(2n+1)}{(2n+3)^2(2n+2)}<1$ — et tend vers $0$ : la série est alternée, donc sa somme $A$ est comprise entre deux sommes partielles consécutives ; en particulier la somme partielle d'ordre 3 minore la somme :

$$A>\sum_{n=0}^{3}\frac{(-1)^n\pi^{2n}}{(2n+1)(2n+1)!}=1-\frac{\pi^2}{18}+\frac{\pi^4}{600}-\frac{\pi^6}{35280}\approx 0{,}5868$$

D'après Q29, la limite cherchée vaut $2A-1$, donc

$$\boxed{\lim_{n\to\infty}\left[S_n\left(\frac{\pi}{2(n+1)}\right)-f\left(\frac{\pi}{2(n+1)}\right)\right]=2A-1>2\times0{,}5868-1\approx0{,}1736>0{,}17}$$

Si $(S_n)$ convergeait uniformément vers $f$ sur $]0,\frac{\pi}{2}[$, on aurait $\sup_{]0,\pi/2[}|S_n-f|\to0$ ; mais au point $x_n=\frac{\pi}{2(n+1)}\in]0,\frac{\pi}{2}[$, $|S_n(x_n)-f(x_n)|\to2A-1>0{,}17>0$, contradiction. Donc

$$\boxed{(S_n)\text{ ne converge pas uniformément vers }f\text{ sur }]0,\tfrac{\pi}{2}[}$$

## Bilan

- **Problème 1 (transformation de Cayley)** : le spectre d'une matrice antisymétrique réelle est inclus dans $i\mathbb{R}$ (Q5, par le calcul de ${}^t(AX)\overline{X}$ de deux façons) ; l'application $A\mapsto R=(I_n+A)^{-1}(I_n-A)$ envoie les matrices antisymétriques réelles sur les matrices orthogonales de déterminant 1 telles que $I_n+R$ soit inversible, et réciproquement (Q6–Q8) ; en dimension 3, toute rotation d'angle $\theta\neq\pm\pi$ s'obtient ainsi (Q9), avec $A=-\tan\frac{\theta}{2}\,\Omega_u$. En dimension 2 : $R_t=\frac{1}{1+t^2}\begin{pmatrix}1-t^2&2t\\-2t&1-t^2\end{pmatrix}$ et la réciproque $R_\theta\mapsto t=\tan\frac{\theta}{2}$ (Q2–Q3).
- **Problème 2, partie I (Riemann–Lebesgue)** : intégration par parts pour les fonctions $C^1$ (Q10–Q11, la primitive de $\varphi$ de moyenne nulle est périodique donc bornée), puis densité des polynômes (Weierstrass) pour passer aux fonctions continues, puis continues par morceaux (Q12) ; conséquence : $\int_a^b f(t)\sin^2(nt)\,dt\to\frac12\int_a^b f$ (Q13).
- **Problème 2, partie II (intégrale de Dirichlet)** : intégration par parts avec la primitive bornée $F$ (Q14–Q15, $\int_0^{+\infty}\frac{\sin t}{t}\,dt=\int_0^{+\infty}\frac{\sin^2 t}{t^2}\,dt$) ; transformée de Laplace $L(f)$ bien définie et continue sur $\mathbb{R}_+$ (Q16), $C^\infty$ sur $]0,+\infty[$ et tendant vers 0 en $+\infty$ si $f$ est bornée (Q17) ; pour $f(t)=\frac{1}{1+t^2}$, $L(f)$ résout $y''+y=\frac1x$ (Q18), s'identifie à $\int_0^{+\infty}\frac{\sin t}{x+t}\,dt$ par variation des constantes (Q18–Q19), et la continuité en $0$ conclut $\int_0^{+\infty}\frac{\sin t}{t}\,dt=\frac{\pi}{2}$ (Q20–Q21).
- **Problème 2, partie III (Gibbs)** : noyau de Dirichlet $S_n(x)=\frac2\pi\int_0^x\frac{\sin(2(n+1)t)}{\sin t}\,dt$ (Q22) ; série de Leibniz $\sum\frac{(-1)^k}{2k+1}=\frac{\pi}{4}$ via l'identité géométrique finie (Q23–Q24) ; convergence simple de $(S_n)$ vers $f$ sur $\mathbb{R}$ (Q25–Q26, Riemann–Lebesgue + Q21) ; le premier maximum $S_n\left(\frac{\pi}{2(n+1)}\right)=\frac2\pi\int_0^\pi\varphi_n(x)\,dx$ tend par convergence dominée ($|\varphi_n|\le\frac{\pi}{2}$) vers $\frac2\pi\int_0^\pi\frac{\sin x}{x}\,dx\approx1{,}179$ (Q27–Q29), d'où un dépassement $>0{,}17$ (Q30, série alternée minorée par sa somme partielle d'ordre 3) et la non-convergence uniforme sur $]0,\frac{\pi}{2}[$.
