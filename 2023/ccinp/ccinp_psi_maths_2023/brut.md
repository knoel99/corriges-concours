# CCINP PSI — Maths 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c4431e4c9339294aab663b6598df5c71e68ba0e4#diff-4c948514c69555b04f9c86f72a65692474c113f4eb64fdaac16ef241d9bd97ec) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2023 (épreuve PSI1M, durée 4 h, calculatrices interdites). Le sujet comporte un exercice et deux problèmes indépendants, soit **35 questions** :

- **Exercice — Fonction de Bessel** (Q1–Q8) : étude de $f(x)=\int_0^\pi \cos(x\sin t)\,dt$ (intégrale à paramètre, dérivation sous le signe somme, équation différentielle $xy''+y'+xy=0$), développement en série entière par interversion série-intégrale, unicité, et calcul des intégrales de Wallis $W_n=\int_0^\pi \sin^{2n}(t)\,dt$ ;
- **Problème 1 — Marche aléatoire sur $\mathbb{Z}$** (Q9–Q17) : série entière de $(1+x)^\alpha$, loi de $\frac{S_n+n}{2}$ (binomiale), probabilité de retour à l'origine $u_n=\mathbb{P}(S_n=0)$ et son équivalent de Stirling, puis nombre de passages par l'origine $T_n$ et $\lim\mathbb{E}(T_n)$ selon les valeurs de $p$ ;
- **Problème 2 — Puissances de matrices et limites de suites de matrices** (Q18–Q35) : spectre et diagonalisation de $M(a,b)$, division euclidienne de $X^k$ par le polynôme annulateur scindé à racines simples, limite des puissances d'une matrice triangulaire puis quelconque dont toutes les valeurs propres sont de module $<1$, et application à la convergence de la méthode de Gauss-Seidel pour une matrice à diagonale strictement dominante.

Notions mobilisées : intégrales à paramètre et interversion série-intégrale, séries entières, probabilités (lois usuelles, indépendance, espérance, Stirling), réduction des endomorphismes (théorème spectral, polynôme annulateur scindé à racines simples, triangularisation sur $\mathbb{C}$), normes matricielles et équivalences de convergence.

## Exercice — Fonction de Bessel

Soit $f:\mathbb{R}\to\mathbb{R}$ définie par $f(x)=\int_0^\pi \cos(x\sin t)\,dt$, et pour tout $n\in\mathbb{N}$, $W_n=\int_0^\pi \sin^{2n}(t)\,dt$.

### Q1
#### Solution
Pour tout $x\in\mathbb{R}$ fixé, la fonction $t\mapsto\cos(x\sin t)$ est continue sur le segment $[0,\pi]$, donc intégrable : l'intégrale est finie.

$$\boxed{f \text{ est bien définie sur } \mathbb{R}}$$

### Q2
#### Solution
Posons $g(x,t)=\cos(x\sin t)$. $g$ est de classe $C^2$ sur $\mathbb{R}\times[0,\pi]$, avec :

$$\frac{\partial g}{\partial x}(x,t)=-\sin t\,\sin(x\sin t)$$

$$\frac{\partial^2 g}{\partial x^2}(x,t)=-\sin^2 t\,\cos(x\sin t)$$

Ces dérivées partielles sont majorées en valeur absolue par la constante $1$, intégrable sur $[0,\pi]$. Par deux applications du théorème de dérivation sous le signe somme, $f$ est de classe $C^2$ sur $\mathbb{R}$ et :

$$f'(x)=-\int_0^\pi \sin t\,\sin(x\sin t)\,dt$$

$$f''(x)=-\int_0^\pi \sin^2 t\,\cos(x\sin t)\,dt$$

### Q3
#### Solution
Pour $x$ fixé, $t\mapsto h(x,t)=\cos t\,\sin(x\sin t)$ est de classe $C^\infty$ par produit et composition. La dérivée partielle $\frac{\partial h}{\partial t}$ existe donc en tout point de $\mathbb{R}^2$ et vaut

$$\frac{\partial h}{\partial t}(x,t)=-\sin t\,\sin(x\sin t)+x\cos^2 t\,\cos(x\sin t)$$

### Q4
#### Solution
D'après Q2 et Q3, pour tout $x\in\mathbb{R}$, en remarquant que $1-\sin^2 t=\cos^2 t$ et que l'intégrande est $\frac{\partial h}{\partial t}(x,t)$ :

$$\begin{aligned}
x f''(x)+f'(x)+x f(x)&=\int_0^\pi\Big[x\cos^2 t\cos(x\sin t)-\sin t\sin(x\sin t)\Big]dt\\
&=\int_0^\pi \frac{\partial h}{\partial t}(x,t)\,dt\\
&=\big[h(x,\pi)-h(x,0)\big]\\
&=0
\end{aligned}$$

car $\sin 0=\sin\pi=0$ donne $h(x,0)=h(x,\pi)=0$. Ainsi :

$$\boxed{x f''(x)+f'(x)+x f(x)=0 \quad\text{pour tout } x\in\mathbb{R}}$$

$f$ est solution de (E) sur $\mathbb{R}$.

### Q5
#### Solution
Soit $y(x)=\sum_{n\ge 0}a_n x^n$ de rayon $R>0$, solution de (E). Sur $]-R;R[$, on dérive terme à terme :

$$y'(x)=\sum_{n\ge 0}(n+1)a_{n+1}x^n$$

$$y''(x)=\sum_{n\ge 0}(n+2)(n+1)a_{n+2}x^n$$

En injectant dans (E) et en regroupant par puissances de $x$, l'unicité du développement en série entière d'une fonction nulle donne :

- coefficient de $x^0$ : $a_1=0$ ;
- coefficient de $x^n$ pour $n\ge 1$ : $(n+1)n\,a_{n+1}+(n+1)a_{n+1}+a_{n-1}=0$, soit $(n+1)^2a_{n+1}+a_{n-1}=0$.

En posant $m=n+1\ge 2$, on obtient $a_1=0$ et, pour tout $m\ge 2$ :

$$\boxed{a_1=0}$$

$$\boxed{a_m=-\frac{a_{m-2}}{m^2}}$$

### Q6
#### Solution
Pour tout $u\in\mathbb{R}$, $\cos u=\sum_{n\ge 0}\frac{(-1)^n}{(2n)!}u^{2n}$, donc pour tout $(x,t)\in\mathbb{R}\times[0,\pi]$ :

$$\cos(x\sin t)=\sum_{n\ge 0}\frac{(-1)^n x^{2n}}{(2n)!}\sin^{2n} t$$

Pour tout $r>0$ et tout $x\in[-r,r]$, $\left|\frac{(-1)^n x^{2n}}{(2n)!}\sin^{2n}t\right|\le\frac{r^{2n}}{(2n)!}$ avec $\sum_n \frac{r^{2n}}{(2n)!}<+\infty$ : la série de fonctions continues converge normalement sur $[0,\pi]$, uniformément en $x\in[-r,r]$. Par le théorème d'interversion série-intégrale, pour tout $x\in\mathbb{R}$ :

$$\boxed{f(x)=\sum_{n\ge 0}\frac{(-1)^n W_n}{(2n)!}\,x^{2n}}$$

Les coefficients impairs sont nuls : $f$ est développable en série entière au voisinage de 0 (en fait sur $\mathbb{R}$ tout entier), avec $a_{2n}=\frac{(-1)^n W_n}{(2n)!}$.

### Q7
#### Solution
$f$ est solution de (E) (Q4) et $f(0)=\int_0^\pi dt=\pi$.

Soit $g$ une solution de (E) développable en série entière au voisinage de 0, avec $g(0)=\pi$. D'après Q5, les coefficients de $g$ vérifient $a_1=0$ et $a_m=-a_{m-2}/m^2$ pour $m\ge2$ : ils sont entièrement déterminés par $a_0=g(0)=\pi$.

Or le coefficient $a_0$ de la série de $f$ (Q6) vaut $W_0=\pi$. Les deux séries entières ont donc les mêmes coefficients : $f=g$ au voisinage de 0.

Choisissons $\varepsilon>0$ assez petit pour que $\pm\varepsilon$ appartiennent à ce voisinage. En chacun de ces deux points, $f$ et $g$ ont même valeur et même dérivée.

Sur chacun des intervalles $]0;+\infty[$ et $]-\infty;0[$, l'équation $y''=-y'/x-y$ est linéaire à coefficients continus. Le théorème de Cauchy linéaire, appliqué respectivement en $\varepsilon$ et en $-\varepsilon$, donne donc $f=g$ sur $\mathbb{R}$.

$$\boxed{f \text{ est l'unique solution développable en série entière de (E) vérifiant } f(0)=\pi}$$

### Q8
#### Solution
D'après Q7, les coefficients de la série de $f$ donnée en Q6 vérifient la récurrence de Q5 avec $a_0=\pi$. Une récurrence immédiate donne $a_{2n+1}=0$ et :

$$a_{2n}=\frac{(-1)^n\pi}{4^n(n!)^2}$$

En identifiant avec Q6, $\frac{(-1)^n W_n}{(2n)!}=\frac{(-1)^n\pi}{4^n(n!)^2}$. Pour tout $n\in\mathbb{N}$ :

$$\boxed{W_n=\frac{\pi(2n)!}{4^n(n!)^2}}$$

$$\boxed{W_n=\frac{\pi}{4^n}\binom{2n}{n}}$$

## Problème 1 — Marche aléatoire sur ℤ · Partie I — Un développement en série entière

$(X_t)_{t\in\mathbb{N}^*}$ iid, $\mathbb{P}(X_t=1)=p$, $\mathbb{P}(X_t=-1)=1-p$ avec $p\in\,]0;1[\,$, $S_n=\sum_{t=1}^n X_t$.

### Q9
#### Solution
Pour $\alpha\in\mathbb{R}\setminus\mathbb{N}$ et $|x|<1$, on a

$$(1+x)^\alpha=\sum_{n\ge 0}\binom{\alpha}{n}x^n$$

avec $a_0=\binom{\alpha}{0}=1$ et, pour $n\ge1$, $a_n=\binom{\alpha}{n}=\frac{\alpha(\alpha-1)\cdots(\alpha-n+1)}{n!}$. Le rayon de convergence vaut $R=1$ : les coefficients sont tous non nuls et $\left|\frac{a_{n+1}}{a_n}\right|=\left|\frac{\alpha-n}{n+1}\right|\to 1$.

### Q10
#### Solution
Appliquons Q9 à $\alpha=-\frac12\notin\mathbb{N}$, pour $x\in\,]-1;1[$ :

$$\frac{1}{\sqrt{1-x}}=(1-x)^{-1/2}$$

$$(1-x)^{-1/2}=\sum_{n\ge 0}\binom{-1/2}{n}(-x)^n$$

Or $\binom{-1/2}{n}(-1)^n=\frac{1\cdot 3\cdots(2n-1)}{2^n n!}$, et en complétant par les entiers pairs $1\cdot3\cdots(2n-1)=\frac{(2n)!}{2^n n!}$, donc :

$$\binom{-1/2}{n}(-1)^n=\frac{1}{2^{2n}}\binom{2n}{n}$$

d'où :

$$\boxed{\frac{1}{\sqrt{1-x}}=\sum_{n\ge 0}\frac{1}{2^{2n}}\binom{2n}{n}x^n}$$

## Problème 1 — Marche aléatoire sur ℤ · Partie II — Probabilité de retour à l'origine

$u_n=\mathbb{P}(S_n=0)$ pour $n\in\mathbb{N}^*$.

### Q11
#### Solution
La variable $\frac{X_t+1}{2}$ vaut $1$ si $X_t=1$ (probabilité $p$) et $0$ si $X_t=-1$ (probabilité $1-p$) : c'est une variable de Bernoulli $\mathcal{B}(p)$. Les $(X_t)$ étant indépendantes, les $\frac{X_t+1}{2}$ le sont aussi, et leur somme suit la loi binomiale :

$$\frac{S_n+n}{2}=\sum_{t=1}^n\frac{X_t+1}{2}\sim\mathcal{B}(n,p)$$

### Q12
#### Solution
$S_n=0$ équivaut à $\frac{S_n+n}{2}=\frac n2$, ce qui impose $n$ pair. Si $n=2m$, $u_{2m}$ est la probabilité que la variable $\frac{S_{2m}+2m}{2}$ de loi $\mathcal{B}(2m,p)$ vaille $m$. Ainsi,

$$u_{2m}=\binom{2m}{m}\big(p(1-p)\big)^m$$

$$\boxed{u_n=\begin{cases}\displaystyle\binom{n}{n/2}\big(p(1-p)\big)^{n/2} & \text{si } n \text{ est pair}\\ 0 & \text{sinon}\end{cases}}$$

### Q13
#### Solution
Par la formule de Stirling, $n!\sim\sqrt{2\pi n}\left(\frac ne\right)^n$, donc :

$$\binom{2n}{n}=\frac{(2n)!}{(n!)^2}\sim\frac{4^n}{\sqrt{\pi n}}$$

D'après Q12,

$$u_{2n}=\binom{2n}{n}\big(p(1-p)\big)^n$$

puis, par Stirling :

$$u_{2n}\sim\frac{\big(4p(1-p)\big)^n}{\sqrt{\pi n}}$$

- Si $p\neq\frac12$ : $4p(1-p)=1-(2p-1)^2<1$, donc $u_{2n}\to 0$ (majoration par la suite géométrique $(4p(1-p))^n$, car $\binom{2n}{n}\le 4^n$).
- Si $p=\frac12$ : $u_{2n}\sim\frac{1}{\sqrt{\pi n}}\to 0$.

Dans tous les cas :

$$\boxed{\lim_{n\to+\infty}u_{2n}=0}$$

Quel que soit $p$, la probabilité de trouver la particule à l'origine à l'instant précis $2n$ tend vers zéro. Cette limite ne renseigne pas à elle seule sur le nombre de retours au cours de la marche.

## Problème 1 — Marche aléatoire sur ℤ · Partie III — Nombre de passages par l'origine

$O_{2j}=\mathbf{1}_{\{S_{2j}=0\}}$ et $T_n=\sum_{j=0}^n O_{2j}$.

### Q14
#### Solution
$T_n=\sum_{j=0}^n O_{2j}$ compte le **nombre de passages de la particule par l'origine aux instants pairs** $0,2,4,\ldots,2n$ (l'instant initial $t=0$ est inclus, car $S_0=0$ donc $O_0=1$).

### Q15
#### Solution
$O_{2j}$ est une variable de Bernoulli de paramètre $\mathbb{P}(S_{2j}=0)=u_{2j}=\binom{2j}{j}\big(p(1-p)\big)^j$ (avec $u_0=1$). Par linéarité de l'espérance :

$$\mathbb{E}(T_n)=\sum_{j=0}^n u_{2j}$$

avec $u_{2j}=\binom{2j}{j}\big(p(1-p)\big)^j$, soit :

$$\mathbb{E}(T_n)=\sum_{j=0}^n\binom{2j}{j}\big(p(1-p)\big)^j$$

### Q16
#### Solution
Si $p\neq\frac12$, posons $x=4p(1-p)$. Alors $x\in\,]0;1[$ et :

$$\binom{2j}{j}\big(p(1-p)\big)^j=\frac{1}{2^{2j}}\binom{2j}{j}x^j$$

D'après Q10, la série $\sum_j \frac{1}{2^{2j}}\binom{2j}{j}x^j$ converge (car $|x|<1$) et :

$$\sum_{j\ge 0}\frac{1}{2^{2j}}\binom{2j}{j}x^j=\frac{1}{\sqrt{1-x}}$$

Donc $\lim_{n\to+\infty}\mathbb{E}(T_n)=\frac{1}{\sqrt{1-4p(1-p)}}$. Or $1-4p(1-p)=(2p-1)^2$, d'où :

$$\boxed{\lim_{n\to+\infty}\mathbb{E}(T_n)=\frac{1}{|2p-1|}}$$

Le nombre moyen de passages par l'origine, départ compris, reste borné. De plus, pour $m\ge1$, la probabilité d'au moins un retour à partir de l'instant $2m$ vérifie

$$\mathbb{P}\left(\bigcup_{j\ge m}\{S_{2j}=0\}\right)\le\sum_{j\ge m}u_{2j}\xrightarrow[m\to+\infty]{}0.$$

L'événement « une infinité de retours » est inclus dans chacune de ces unions. Il est donc de probabilité nulle. La marche est **transiente**.

### Q17
#### Solution
Pour $p=\frac12$, $\mathbb{E}(T_n)=\sum_{j=0}^n\frac{1}{2^{2j}}\binom{2j}{j}$. Montrons par récurrence que, pour tout $n\in\mathbb{N}$ :

$$\mathbb{E}(T_n)=\frac{2n+1}{2^{2n}}\binom{2n}{n}$$

- Initialisation ($n=0$) : $\mathbb{E}(T_0)=u_0=1$.
- Hérédité : on utilise $\binom{2n+2}{n+1}=\frac{(2n+2)(2n+1)}{(n+1)^2}\binom{2n}{n}=\frac{2(2n+1)}{n+1}\binom{2n}{n}$. Alors :

$$\begin{aligned}
\mathbb{E}(T_{n+1})&=\mathbb{E}(T_n)+\frac{1}{2^{2n+2}}\binom{2n+2}{n+1}\\
&=\frac{2n+1}{2^{2n}}\binom{2n}{n}+\frac{2n+1}{2^{2n+1}(n+1)}\binom{2n}{n}\\
&=\frac{2n+1}{2^{2n}}\binom{2n}{n}\left(1+\frac{1}{2(n+1)}\right)\\
&=\frac{2n+3}{2^{2n+2}}\binom{2n+2}{n+1}
\end{aligned}$$

ce qui est la formule au rang $n+1$. Par Stirling, $\frac{2n+1}{2^{2n}}\binom{2n}{n}\sim\frac{2n+1}{\sqrt{\pi n}}\to+\infty$, donc :

$$\boxed{\lim_{n\to+\infty}\mathbb{E}(T_n)=+\infty}$$

Pour la marche symétrique, le nombre moyen de passages par l'origine jusqu'à l'instant $2n$ croît donc comme $2\sqrt{n/\pi}$.

## Problème 2 — Puissances de matrices et limites de suites de matrices · Partie I — Diagonalisation et puissances d'une matrice particulière

$n\ge 3$, $M(a,b)\in M_n(\mathbb{C})$ a pour coefficients $b$ sur la diagonale et $a$ partout ailleurs ; $M(a,b)=bI_n+aM(1,0)$ ; $P_{a,b}$ polynôme caractéristique.

### Q18
#### Solution
Si $(a,b)\in\mathbb{R}^2$, $M(a,b)$ est une matrice réelle symétrique. Le théorème spectral assure qu'elle est diagonalisable dans une base orthonormée de $\mathbb{R}^n$.

$$\boxed{(a,b)\in\mathbb{R}^2 \Rightarrow M(a,b) \text{ diagonalisable}}$$

### Q19
#### Solution
$$V=\begin{pmatrix}1\\1\\\vdots\\1\end{pmatrix}\in M_{n,1}(\mathbb{C})$$

Chaque ligne de $M(a,b)$ contient un coefficient $b$ (sur la diagonale) et $n-1$ coefficients $a$, donc chaque composante de $M(a,b)V$ vaut $b+(n-1)a$ :

$$M(a,b)V=\big(b+(n-1)a\big)V$$

$$\boxed{V \text{ est vecteur propre de } M(a,b) \text{ pour la valeur propre } b+(n-1)a}$$

### Q20
#### Solution
$M(1,0)=J-I_n$ où $J$ est la matrice dont tous les coefficients valent $1$. On a $JV=nV$. Pour tout $W=(w_1,\ldots,w_n)^T$, on a $JW=(\sum_{j=1}^n w_j)V$.

Sur l'hyperplan $H$ des vecteurs dont la somme des composantes est nulle, on a donc $M(1,0)W=-W$. Comme la somme des composantes de $V$ vaut $n\neq0$, on a $\mathbb{C}^n=\mathbb{C}V\oplus H$. Dans une base adaptée, $M(1,0)$ est diagonale, avec $n-1$ une fois et $-1$ répété $n-1$ fois. Ainsi,

$$\boxed{P_{1,0}(X)=(X-(n-1))(X+1)^{n-1}}$$

### Q21
#### Solution
Pour $a\neq 0$ :

$$\begin{aligned}
P_{a,b}(X)&=\det\big(XI_n-M(a,b)\big)\\
&=\det\big((X-b)I_n-aM(1,0)\big)\\
&=a^n P_{1,0}\!\left(\frac{X-b}{a}\right)
\end{aligned}$$

Les valeurs propres de $M(a,b)$ se lisent sur $P_{1,0}$. Ce sont :

$$\boxed{b+(n-1)a \text{ : valeur propre simple}}$$

$$\boxed{b-a \text{ : valeur propre de multiplicité } n-1}$$

### Q22
#### Solution
Avec la matrice $J$ de Q20, on a $M(a,b)=(b-a)I_n+aJ$. Chaque coefficient de $J^2$ vaut $n$, donc $J^2=nJ$. Pour tous $a,b\in\mathbb{C}$,

$$\begin{aligned}
Q_{a,b}(M(a,b))&=aJ\cdot a(J-nI_n)\\
&=a^2(J^2-nJ)\\
&=0.
\end{aligned}$$

Ainsi $Q_{a,b}$ est un polynôme annulateur de $M(a,b)$.

- Si $a\neq 0$ : $Q_{a,b}$ est scindé à racines simples (car $b-a\neq b+(n-1)a$, puisque $na\neq 0$) et il annule $M(a,b)$ : $M(a,b)$ est diagonalisable.
- Si $a=0$ : $M(0,b)=bI_n$ est déjà diagonale (et $Q_{0,b}(X)=(X-b)^2$ annule bien $bI_n$).

$$\boxed{M(a,b) \text{ est diagonalisable pour tout } (a,b)\in\mathbb{C}^2}$$

### Q23
#### Solution
Soit $a\neq 0$ et $\lambda_1=b-a$, $\lambda_2=b+(n-1)a$ les deux racines distinctes de $Q_{a,b}$ ($\lambda_2-\lambda_1=na\neq 0$). Division euclidienne de $X^k$ par $Q_{a,b}$ (degré 2) :

$$X^k=Q_{a,b}(X)S(X)+\alpha X+\beta$$

En évaluant en $\lambda_1$ et $\lambda_2$, où $Q_{a,b}$ s'annule :

$$\lambda_1^k=\alpha\lambda_1+\beta$$

$$\lambda_2^k=\alpha\lambda_2+\beta$$

d'où :

$$\alpha=\frac{\lambda_2^k-\lambda_1^k}{na}$$

$$\beta=\frac{\lambda_2\lambda_1^k-\lambda_1\lambda_2^k}{na}$$

En évaluant la division en $M(a,b)$ et en utilisant $Q_{a,b}(M(a,b))=0$ (Q22), on obtient

$$\boxed{M(a,b)^k=\alpha\,M(a,b)+\beta\,I_n}$$

### Q24
#### Solution
Si $a=0$, les hypothèses donnent $|b|<1$ et $M(0,b)^k=b^k I_n\to0$.

Supposons $a\neq0$ et notons $\alpha_k,\beta_k$ les coefficients du reste de Q23. Comme $|b-a|<1$ et $|b+(n-1)a|<1$, $(b-a)^k\to 0$ et $(b+(n-1)a)^k\to 0$, donc $\alpha_k\to 0$ et $\beta_k\to 0$ quand $k\to+\infty$. Pour n'importe quelle norme matricielle :

$$\begin{aligned}
\|M(a,b)^k\|&=\|\alpha_k M(a,b)+\beta_k I_n\|\\
&\le |\alpha_k|\,\|M(a,b)\|+|\beta_k|\,\|I_n\|\\
&\xrightarrow[k\to+\infty]{}0
\end{aligned}$$

$$\boxed{\lim_{k\to+\infty}M(a,b)^k=0}$$

## Problème 2 — Puissances de matrices et limites de suites de matrices · Partie II — Limite des puissances d'une matrice

$A=T$ triangulaire supérieure de diagonale $\lambda_1,\ldots,\lambda_n$ avec $|\lambda_i|<1$ pour tout $i$ ; $u$ est l'endomorphisme de $\mathbb{C}^n$ de matrice $T$ dans la base canonique $(e_1,\ldots,e_n)$.

### Q25
#### Solution
La première colonne de $T$ est $(\lambda_1,0,\ldots,0)^T$, donc $u(e_1)=\lambda_1 e_1$ et $u^k(e_1)=\lambda_1^k e_1$. Comme $|\lambda_1|<1$ :

$$\begin{aligned}
\|u^k(e_1)\|&=|\lambda_1|^k\|e_1\|\\
&\xrightarrow[k\to+\infty]{}0
\end{aligned}$$

D'où $\lim_{k\to+\infty}u^k(e_1)=0$.

### Q26
#### Solution
La colonne $i+1$ de $T$ a des coefficients nuls à partir de la ligne $i+2$ et le coefficient $\lambda_{i+1}$ en ligne $i+1$ : il existe $x\in\mathrm{Vect}(e_j)_{j\in[\![1;i]\!]}$ tel que $u(e_{i+1})=\lambda_{i+1}e_{i+1}+x$. Montrons par récurrence sur $k\ge 1$ :

$$u^k(e_{i+1})=\lambda_{i+1}^k e_{i+1}+\sum_{m=0}^{k-1}\lambda_{i+1}^{k-1-m}u^m(x)$$

Pour $k=1$, c'est la relation ci-dessus. Si elle est vraie au rang $k$, alors :

$$\begin{aligned}
u^{k+1}(e_{i+1})&=\lambda_{i+1}u^k(e_{i+1})+u^k(x)\\
&=\lambda_{i+1}^{k+1}e_{i+1}+\sum_{m=0}^{k-1}\lambda_{i+1}^{k-m}u^m(x)+u^k(x)
\end{aligned}$$

ce qui est exactement la formule au rang $k+1$.

### Q27
#### Solution
Posons $\lambda=\lambda_{i+1}$. Par hypothèse, $u^m(e_j)\to 0$ pour tout $j\le i$ ; par linéarité, $u^m(x)\to 0$ quand $m\to+\infty$, donc $(\|u^m(x)\|)_m$ est bornée, de borne $C$. Soit $\varepsilon>0$ et $M$ tel que $m\ge M\Rightarrow\|u^m(x)\|\le\varepsilon$. Pour $k>M$ :

$$\left\|\sum_{m=0}^{k-1}\lambda^{k-1-m}u^m(x)\right\|\le C\sum_{m=0}^{M-1}|\lambda|^{k-1-m}+\varepsilon\sum_{m=M}^{k-1}|\lambda|^{k-1-m}$$

Le premier terme tend vers 0 (nombre fixe de termes, chacun majoré par $C|\lambda|^{k-M}$) et le second est majoré par $\frac{\varepsilon}{1-|\lambda|}$. Ceci valant pour tout $\varepsilon>0$, la somme tend vers 0. Comme de plus $\lambda^k e_{i+1}\to 0$ (Q25) :

$$\boxed{\lim_{k\to+\infty}u^k(e_{i+1})=0}$$

### Q28
#### Solution
Par récurrence sur $i$ : Q25 initialise ($i=1$) et Q26–Q27 donnent l'hérédité de $i$ à $i+1$ pour $i\in[\![1;n-1]\!]$. Donc $u^k(e_j)\to 0$ pour tout $j\in[\![1;n]\!]$. La $j$-ième colonne de $T^k$ est $u^k(e_j)$ : tous les coefficients de $T^k$ tendent vers 0, et d'après l'équivalence rappelée dans l'énoncé (convergence des coefficients $\Leftrightarrow$ convergence en norme) :

$$\boxed{\lim_{k\to+\infty}T^k=0}$$

### Q29
#### Solution
Sur $\mathbb{C}$, le polynôme caractéristique de $A$ est scindé : $A$ est triangularisable, $A=PTP^{-1}$ avec $T$ triangulaire supérieure dont la diagonale est constituée des valeurs propres $\lambda$ de $u$, toutes de module $<1$. D'après Q28 appliqué à $T$, $T^k\to0$, donc :

$$A^k=PT^kP^{-1}$$

tend vers $P\cdot 0\cdot P^{-1}=0$, c'est-à-dire :

$$\boxed{\lim_{k\to+\infty}A^k=0}$$

## Problème 2 — Puissances de matrices et limites de suites de matrices · Partie III — Application à la méthode de Gauss-Seidel

$A=(a_{ij})\in M_n(\mathbb{C})$ à diagonale strictement dominante : $|a_{ii}|>\sum_{j\neq i}|a_{ij}|$ pour tout $i$. $A=M-F$ avec $M$ partie triangulaire inférieure (diagonale comprise) et $F$ opposée de la partie triangulaire supérieure stricte. $B=M^{-1}F$, $X_{k+1}=BX_k+M^{-1}Y$, et $X$ est l'unique solution de $AX=Y$.

### Q30
#### Solution
$M$ est triangulaire inférieure, de diagonale $(a_{11},\ldots,a_{nn})$. La stricte dominance donne $|a_{ii}|>\sum_{j\neq i}|a_{ij}|\ge 0$, donc $a_{ii}\neq 0$ pour tout $i$, et $\det M=\prod_{i=1}^n a_{ii}\neq 0$.

$$\boxed{M \text{ est inversible}}$$

### Q31
#### Solution
$AX=Y$ équivaut à $(M-F)X=Y$, soit $MX=Y+FX$, et comme $M$ est inversible (Q30) :

$$X=M^{-1}Y+M^{-1}FX$$

c'est-à-dire :

$$\boxed{X=BX+M^{-1}Y}$$

### Q32
#### Solution
$BV=\lambda V$ avec $V\neq 0$ donne $M^{-1}FV=\lambda V$, donc $FV=\lambda MV$ en multipliant par $M$. À la ligne $i$ : $(FV)_i=-\sum_{j=i+1}^n a_{ij}v_j$ et $(MV)_i=a_{ii}v_i+\sum_{j=1}^{i-1}a_{ij}v_j$, d'où :

$$\lambda a_{ii}v_i=-\sum_{j=i+1}^n a_{ij}v_j-\lambda\sum_{j=1}^{i-1}a_{ij}v_j$$

### Q33
#### Solution
$V\neq 0$, donc il existe $i_0\in[\![1;n]\!]$ tel que $|v_{i_0}|=\max_{j\in[\![1;n]\!]}|v_j|$ et $v_{i_0}\neq 0$. En passant aux valeurs absolues dans la relation de Q32 à la ligne $i_0$, et en majorant $|v_j|\le|v_{i_0}|$ :

$$|\lambda|\,|a_{i_0i_0}|\,|v_{i_0}|\le\left(\sum_{j=i_0+1}^n|a_{i_0j}|+|\lambda|\sum_{j=1}^{i_0-1}|a_{i_0j}|\right)|v_{i_0}|$$

et on simplifie par $|v_{i_0}|>0$ :

$$\boxed{|\lambda a_{i_0i_0}|\le\sum_{j=i_0+1}^n|a_{i_0j}|+|\lambda|\sum_{j=1}^{i_0-1}|a_{i_0j}|}$$

### Q34
#### Solution
Raisonnons par l'absurde : si $|\lambda|\ge 1$, alors Q33 et la stricte dominance donnent :

$$\begin{aligned}
|\lambda|\,|a_{i_0i_0}|&\le\sum_{j>i_0}|a_{i_0j}|+|\lambda|\sum_{j<i_0}|a_{i_0j}|\\
&\le|\lambda|\sum_{j\neq i_0}|a_{i_0j}|\\
&<|\lambda|\,|a_{i_0i_0}|
\end{aligned}$$

contradiction. Donc toute valeur propre $\lambda$ de $B$ vérifie :

$$\boxed{|\lambda|<1}$$

Par la Partie II (Q29) appliquée à $B$ :

$$\boxed{\lim_{k\to+\infty}B^k=0}$$

### Q35
#### Solution
En soustrayant $X=BX+M^{-1}Y$ (Q31) de $X_{k+1}=BX_k+M^{-1}Y$, on obtient

$$X_{k+1}-X=B(X_k-X)$$

Une récurrence immédiate donne alors

$$\boxed{X_k-X=B^k(X_0-X) \quad \forall k\in\mathbb{N}}$$

L'application $H\mapsto H(X_0-X)$ est linéaire en dimension finie, donc continue pour les normes de l'énoncé. Comme $B^k\to0$ d'après Q34, on en déduit $X_k-X\to0$. Ainsi,

$$\boxed{\lim_{k\to+\infty}X_k=X}$$

**Conclusion** : pour toute matrice à diagonale strictement dominante, la suite de Gauss-Seidel $(X_k)$ converge vers l'unique solution $X$ de $AX=Y$, quel que soit le choix de $X_0$.

## Bilan

- **Exercice (fonction de Bessel)** : dérivation sous le signe somme avec domination par une constante intégrable (Q2) ; obtention de l'équation différentielle en intégrant une dérivée partielle en $t$ (Q4) ; développement en série entière de $\cos$ + interversion série-intégrale par convergence normale (Q6) ; unicité par récurrence sur les coefficients puis le théorème de Cauchy linéaire hors de 0 (Q7) ; on retrouve les intégrales de Wallis $W_n=\frac{\pi}{4^n}\binom{2n}{n}$ (Q8).
- **Problème 1 (marche aléatoire)** : $\frac{S_n+n}{2}\sim\mathcal{B}(n,p)$ (Q11) ; $u_{2n}=\binom{2n}{n}(p(1-p))^n\sim\frac{(4p(1-p))^n}{\sqrt{\pi n}}\to 0$ (Q12–Q13) ; $\sum_{j\ge0}\frac{1}{4^j}\binom{2j}{j}x^j=\frac{1}{\sqrt{1-x}}$ pour $|x|<1$ (Q10) ; nombre moyen de passages, départ compris, $\mathbb{E}(T_n)=\sum_{j=0}^n\binom{2j}{j}(p(1-p))^j$, de limite $\frac{1}{|2p-1|}$ si $p\neq\frac12$ (transience) et $+\infty$ si $p=\frac12$, avec l'identité $\sum_{j=0}^n\frac{1}{4^j}\binom{2j}{j}=\frac{2n+1}{4^n}\binom{2n}{n}$ (Q15–Q17).
- **Problème 2 (matrices)** : pour $a,b$ réels, $M(a,b)$ est réelle symétrique donc diagonalisable (Q18), spectre $\{b+(n-1)a,\ b-a\}$ (Q19–Q21) ; pour $a\neq0$, $Q_{a,b}$ annulateur de degré deux scindé à racines simples $\Rightarrow$ diagonalisable et $M(a,b)^k=\alpha_k M(a,b)+\beta_k I_n$ par division euclidienne de $X^k$ (Q22–Q23) ; si les deux racines sont de module $<1$, $M(a,b)^k\to 0$ (Q24) ; limite des puissances d'une triangulaire par récurrence sur les colonnes (Q25–Q28), cas général par triangularisation sur $\mathbb{C}$ (Q29) ; Gauss-Seidel : la stricte dominance force $|\lambda|<1$ pour toute valeur propre de $B=M^{-1}F$ (Q32–Q34), donc $B^k\to 0$ et $X_k-X=B^k(X_0-X)\to 0$ (Q35).
- **Pré-requis à revoir** : théorèmes sur les intégrales à paramètre et l'interversion série-intégrale, séries entières (rayon, unicité des coefficients), lois usuelles et espérance, formule de Stirling, réduction des endomorphismes (théorème spectral, polynôme annulateur scindé à racines simples, triangularisation), normes en dimension finie et équivalences de convergence.
- **Questions classiques transposables** : Q4 (ED par intégration d'une dérivée partielle), Q6 (interversion série-intégrale), Q8 (intégrales de Wallis), Q10 (série de $(1-x)^{-1/2}$), Q13 (Stirling sur les coefficients centraux), Q16 (sommation d'une série de probabilités), Q17 (identité sur les coefficients centraux), Q20–Q22 (spectre d'une matrice « diagonale + constante », annulateur), Q23 (division euclidienne de $X^k$), Q26–Q27 (récurrence sur les colonnes d'une matrice triangulaire), Q33–Q34 (rayon spectral $<1$ par inégalité triangulaire au rang du maximum), Q35 (point fixe d'une itération linéaire).
