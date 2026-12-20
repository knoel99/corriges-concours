# Centrale-Supélec TSI — Maths 1 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/edc44fd25f03500e9026c377e011cc025049f599#diff-106ddf18d618be53dbc6a6b31c008f589eb89018d3f2010a863fe91e6bd63b0e) |

## Présentation du sujet

L’épreuve dure 4 heures, avec calculatrice autorisée. Elle comporte 38 questions réparties en deux problèmes indépendants. Le premier calcule une somme de série entière puis l’utilise pour déterminer la loi et les moments d’un nombre de faces blanches. Le second détermine, à partir des coefficients de Fourier du profil initial de température, l’expression de la solution de l’équation de la chaleur dans une barre de longueur 1.

## Partie I — Séries et probabilités

## I.A — Calcul de la somme d’une série

### Q1
#### Solution

Pour $n\geq k$, les deux coefficients sont strictement positifs et leur quotient vaut
$$
\frac{\binom{n+1}{k}}{\binom{n}{k}}=\frac{n+1}{n+1-k}.
$$
Comme $k$ est fixé, ce quotient tend vers 1. Ainsi,
$$\boxed{\binom{n+1}{k}\sim\binom{n}{k}\quad(n\to+\infty).}$$

### Q2
#### Solution

Pour $x\neq 0$, le rapport des valeurs absolues de deux termes consécutifs tend vers $|x|$ d’après Q1. Par le critère de d’Alembert, la série converge absolument pour $0<|x|<1$ et diverge pour $|x|>1$. Elle converge aussi en 0. Son rayon de convergence est donc
$$\boxed{R=1.}$$

### Q3
#### Solution

Puisque $\binom{n}{0}=1$, il s’agit de la série géométrique. Son domaine réel de définition est **$]-1,1[$**, et sa somme y vaut
$$\boxed{S_0(x)=\frac{1}{1-x}.}$$

### Q4
#### Solution

Soit $\sum a_n x^n$ une série entière de rayon $R>0$. Le théorème de dérivation des séries entières affirme que sa somme est dérivable sur $]-R,R[$. Sa dérivée y est la somme de $\sum_{n\geq1}n a_n x^{n-1}$, série de même rayon.

Appliqué à $S_0$, il donne $S_0'(x)=1/(1-x)^2$. Comme $\binom{n}{1}=n$, la multiplication de la série dérivée par $x$ donne
$$\boxed{S_1(x)=\frac{x}{(1-x)^2}\qquad(|x|<1).}$$

### Q5
#### Solution

Pour $0\leq k<n$, la mise au même dénominateur donne l’identité de Pascal :
$$
\begin{aligned}
\binom{n}{k}+\binom{n}{k+1}
&=\frac{n!\big((k+1)+(n-k)\big)}{(k+1)!(n-k)!}\\
&=\binom{n+1}{k+1}.
\end{aligned}
$$

### Q6
#### Solution

L’identité de Q5 reste valable pour $n=k$, puisque $\binom{k}{k+1}=0$ et que les deux autres coefficients valent 1. Pour $|x|<1$, les séries sont absolument convergentes. En décalant l’indice, on obtient
$$
\begin{aligned}
S_{k+1}(x)
&=\sum_{n=k}^{\infty}\binom{n+1}{k+1}x^{n+1}\\
&=x\sum_{n=k}^{\infty}\binom{n}{k}x^n
  +x\sum_{n=k}^{\infty}\binom{n}{k+1}x^n.
\end{aligned}
$$
Le premier terme de la seconde somme est nul. Ainsi,
$$\boxed{S_{k+1}(x)=xS_k(x)+xS_{k+1}(x).}$$

### Q7
#### Solution

Fixons $x\in]-1,1[$. La formule demandée est vraie au rang 0 d’après Q3. Supposons-la vraie au rang $k$. Comme $1-x\neq0$, Q6 donne
$$
\begin{aligned}
S_{k+1}(x)
&=\frac{x}{1-x}S_k(x)\\
&=\frac{x^{k+1}}{(1-x)^{k+2}}.
\end{aligned}
$$
Par récurrence,
$$\boxed{S_k(x)=\frac{x^k}{(1-x)^{k+1}}\qquad(k\in\mathbb N,\ |x|<1).}$$

## I.B — Étude d’une expérience aléatoire

Notons $p=1/6$ la probabilité d’obtenir la face blanche et $q=1-p=5/6$ celle d’obtenir une face noire.

### Q8
#### Solution

L’événement $\{N=n\}$ correspond à $n-1$ faces noires suivies d’une face blanche. Les lancers étant indépendants, **$N$ suit la loi géométrique de paramètre $p$ sur $\mathbb N^*$** :
$$\boxed{\mathbb P(N=n)=p q^{n-1}\qquad(n\geq1).}$$

### Q9
#### Solution

Comme $q<1$, les sommes $S_1(q)$ et $S_2(q)$ convergent. La loi de $N$ et l’identité $n(n-1)=2\binom{n}{2}$ donnent
$$
\begin{aligned}
\mathbb E(N)&=\frac{p}{q}S_1(q)\\
&=\frac{p}{(1-q)^2}\\
&=\frac1p,\\[2pt]
\mathbb E\big(N(N-1)\big)&=\frac{2p}{q}S_2(q)\\
&=\frac{2pq}{(1-q)^3}\\
&=\frac{2q}{p^2}.
\end{aligned}
$$
Le second moment est donc fini. La variance vaut
$$
\begin{aligned}
\operatorname{V}(N)
&=\mathbb E\big(N(N-1)\big)+\mathbb E(N)-\mathbb E(N)^2\\
&=\frac{2q+p-1}{p^2}\\
&=\frac{q}{p^2}.
\end{aligned}
$$
Numériquement, **$\mathbb E(N)=6$ et $\operatorname{V}(N)=30$.**

### Q10
#### Solution

L’événement $\{N>n\}$ signifie que les $n$ premiers lancers sont noirs. Par indépendance, sa probabilité est $q^n$. Par complémentation,
$$\boxed{\mathbb P(N\leq n)=1-\left(\frac56\right)^n\qquad(n\geq1).}$$

### Q11
#### Solution

Sachant $N=n$, la seconde étape comporte $n$ nouveaux lancers indépendants de probabilité de succès $p$. **La loi conditionnelle de $X$ est binomiale de paramètres $n$ et $p$** :
$$
\mathbb P(X=k\mid N=n)=
\begin{cases}
\displaystyle\binom{n}{k}p^k q^{n-k},&0\leq k\leq n,\\
0,&k>n.
\end{cases}
$$

### Q12
#### Solution

Appliquons la formule des probabilités totales aux événements $\{N=n\}$ pour $n\geq1$. Pour $k=0$, on obtient
$$
\begin{aligned}
\mathbb P(X=0)
&=\sum_{n=1}^{\infty}p q^{n-1}q^n\\
&=\frac{p}{q}\frac{q^2}{1-q^2}\\
&=\frac{pq}{1-q^2}.
\end{aligned}
$$
Ainsi, **$\mathbb P(X=0)=5/11$.**

Pour $k\geq1$, seuls les indices $n\geq k$ contribuent. Par Q7,
$$
\begin{aligned}
\mathbb P(X=k)
&=\sum_{n=k}^{\infty}p q^{n-1}\binom{n}{k}p^k q^{n-k}\\
&=\left(\frac{p}{q}\right)^{k+1}S_k(q^2)\\
&=\frac{p}{q(1-q^2)}
   \left(\frac{pq}{1-q^2}\right)^k.
\end{aligned}
$$
Comme $1-q^2=11/36$, il vient
$$\boxed{\mathbb P(X=k)=\frac{36}{55}\left(\frac{5}{11}\right)^k\qquad(k\geq1).}$$

### Q13
#### Solution

Posons $C=36/55$ et $r=5/11$. Toutes les masses calculées sont strictement positives et $X$ a pour support $\mathbb N$. On a
$$
\begin{aligned}
\sum_{k=0}^{\infty}\mathbb P(X=k)
&=\frac5{11}+C\frac{r}{1-r}\\
&=\frac5{11}+\frac6{11}\\
&=1.
\end{aligned}
$$

### Q14
#### Solution

La série des $kCr^k$ pour $k\geq1$ converge puisque $S_1(r)$ est définie. Ses termes étant positifs, elle converge absolument et $X$ admet une espérance. On obtient
$$
\begin{aligned}
\mathbb E(X)&=C S_1(r)\\
&=C\frac{r}{(1-r)^2}.
\end{aligned}
$$
Avec $1-r=6/11$, cela donne
$$\boxed{\mathbb E(X)=1.}$$

### Q15
#### Solution

Les termes d’indices 0 et 1 sont nuls. Par Q7, la série converge et
$$
\begin{aligned}
\mathbb E\big(X(X-1)\big)
&=2C\sum_{k=2}^{\infty}\binom{k}{2}r^k\\
&=2C\frac{r^2}{(1-r)^3}.
\end{aligned}
$$
Ainsi,
$$\boxed{\mathbb E\big(X(X-1)\big)=\frac53.}$$

### Q16
#### Solution

L’identité $X^2=X(X-1)+X$ donne $\mathbb E(X^2)=5/3+1=8/3$. Ce moment étant fini, $X$ admet une variance :
$$\boxed{\operatorname{V}(X)=\frac83-1^2=\frac53.}$$

## Partie II — Séries de Fourier et équation de la chaleur

## II.A — Propriétés des coefficients de Fourier

### Q17
#### Solution

Si $F$ est paire, $t\mapsto F(t)\sin(n\pi t)$ est impaire. Son intégrale sur $[-1,1]$ est nulle : **$b_n(F)=0$ pour tout $n\geq1$.**

Si $F$ est impaire, $t\mapsto F(t)\cos(n\pi t)$ est impaire, tout comme $F$ elle-même. Les intégrales définissant les coefficients de cosinus et la moyenne sont nulles : **$a_n(F)=0$ pour tout $n\geq0$.**

### Q18
#### Solution

Écrivons $F(-x)=\varepsilon F(x)$, où $\varepsilon=1$ dans le cas pair et $\varepsilon=-1$ dans le cas impair. La dérivation donne $-F'(-x)=\varepsilon F'(x)$. Ainsi, **la dérivée d’une fonction paire est impaire, et celle d’une fonction impaire est paire.**

### Q19
#### Solution

Comme $F(1)=F(-1)$ par périodicité, la moyenne de $F'$ est nulle :
$$
a_0(F')=\tfrac12\big(F(1)-F(-1)\big)=0.
$$
Pour $n\geq1$, posons $\omega_n=n\pi$. Par intégration par parties,
$$
\begin{aligned}
a_n(F')&=[F(t)\cos(\omega_n t)]_{-1}^{1}+\omega_n b_n(F),\\
b_n(F')&=[F(t)\sin(\omega_n t)]_{-1}^{1}-\omega_n a_n(F).
\end{aligned}
$$
Le premier crochet s’annule car les cosinus aux bornes valent tous deux $(-1)^n$ et $F(1)=F(-1)$. Le second s’annule car les sinus aux bornes sont nuls. D’où
$$\boxed{a_n(F')=n\pi b_n(F).}$$
$$\boxed{b_n(F')=-n\pi a_n(F).}$$

### Q20
#### Solution

La dérivée $F'$ est continue et 2-périodique. D’après le rappel ii), la série des $a_n(F')^2+b_n(F')^2$ converge. Or, pour $n\geq1$,
$$
a_n(F')^2+b_n(F')^2
=\pi^2 n^2\big(a_n(F)^2+b_n(F)^2\big).
$$
Par comparaison de termes positifs, **les deux séries $\sum n^2a_n(F)^2$ et $\sum n^2b_n(F)^2$ convergent.**

### Q21
#### Solution

Désormais, $F$ est impaire et de classe $C^3$. Sa dérivée troisième est paire par Q18, donc $b_n(F^{(3)})=0$ pour $n\geq1$. De plus, **$a_0(F^{(3)})=0$**, car $F^{(3)}$ est la dérivée de la fonction périodique $F''$.

Pour le coefficient restant, Q19 donne $b_n(F'')=-(n\pi)^2 b_n(F)$, puis
$$\boxed{a_n(F^{(3)})=-(n\pi)^3 b_n(F)\qquad(n\geq1).}$$

### Q22
#### Solution

Le rappel ii) s’applique à $F^{(3)}$, continue et 2-périodique. D’après Q21, pour $n\geq1$,
$$a_n(F^{(3)})^2=\pi^6 n^6 b_n(F)^2.$$
La série de gauche converge. Ainsi, **la série $\sum_{n\geq1}n^6 b_n(F)^2$ converge.**

### Q23
#### Solution

La positivité de $(|a|-|b|)^2$ donne $a^2-2|a||b|+b^2\geq0$, d’où
$$\boxed{|a||b|\leq\frac{a^2+b^2}{2}.}$$

### Q24
#### Solution

Appliquons Q23 avec $a=n^3 b_n(F)$ et $b=1/n$. Pour tout $n\geq1$,
$$\boxed{n^2|b_n(F)|\leq\frac12\left(n^6 b_n(F)^2+\frac1{n^2}\right).}$$

### Q25
#### Solution

Le majorant de Q24 est le terme général d’une série convergente, par Q22 et la convergence de la série de Riemann $\sum 1/n^2$. Par comparaison, $\sum n^2|b_n(F)|$ converge. **La série $\sum n^2 b_n(F)$ est donc absolument convergente.**

## II.B — Un problème de prolongement

### Q26
#### Solution

Sur $[-1,1]$, posons
$$
H(x)=
\begin{cases}
f(x),&0\leq x\leq1,\\
-f(-x),&-1\leq x<0.
\end{cases}
$$
Comme $f(0)=0$, $H$ est impaire. De plus, $H(-1)=H(1)=0$ puisque $f(1)=0$. On peut donc définir $F(x)=H(x-2m)$ en choisissant $m\in\mathbb Z$ tel que $x-2m\in[-1,1]$ : les deux choix possibles à une borne donnent la même valeur.

Cette fonction est 2-périodique par construction et impaire car $H$ l’est. Réciproquement, l’imparité impose $H$ sur $[-1,1]$ et la périodicité impose ensuite toutes les autres valeurs. **Le prolongement existe et il est unique.**

### Q27
#### Solution

On complète l’arc de la courbe de $f$ par **sa symétrique par rapport à l’origine** pour obtenir le motif sur $[-1,1]$. On reproduit ensuite ce motif par **les translations de vecteurs $(2m,0)$**, pour $m\in\mathbb Z$.

### Q28
#### Solution

La demi-tangente à la courbe de $f$ en 0 a pour pente $f'(0)$. Le demi-tour autour de l’origine fournit l’autre demi-tangente sur la même droite. En $(1,0)$, le demi-tour $(x,y)\mapsto(2-x,-y)$ transforme l’arc situé à gauche en l’arc situé à droite : les deux demi-tangentes sont portées par la droite de pente $f'(1)$. Enfin, la translation de vecteur $(-2,0)$ transporte la tangente en 1 sur celle en $-1$.

Les trois tangentes existent, avec pour coefficients directeurs, dans l’ordre demandé,
$$\boxed{\big(F'(0),F'(1),F'(-1)\big)=\big(f'(0),f'(1),f'(1)\big).}$$

## II.C — L’équation de la chaleur

### Q29
#### Solution

Pour $a\in\{0,1\}$, la fonction $t\mapsto u(t,a)$ est identiquement nulle. En la dérivant, à droite pour $t=0$, on obtient
$$\boxed{\partial_t u(t,a)=0\qquad(t\geq0,\ a\in\{0,1\}).}$$

### Q30
#### Solution

Puisque $u(0,\cdot)=f$, on a $f''(a)=\partial_x^2 u(0,a)$ à chaque extrémité. L’équation de la chaleur identifie cette dérivée à $\partial_t u(0,a)$, nulle par Q29. Ainsi,
$$\boxed{f''(0)=f''(1)=0.}$$

### Q31
#### Solution

La donnée initiale $f$ est de classe $C^3$ sur $[0,1]$. Les conditions aux extrémités à $t=0$ donnent $f(0)=f(1)=0$, et Q30 fournit les deux annulations de $f''$. Par Q26 et le résultat de régularité admis en II.B, **il existe un unique prolongement $F$ impair, 2-périodique et de classe $C^3$ sur $\mathbb R$.**

### Q32
#### Solution

Fixons $t\geq0$. Le profil $g_t=u(t,\cdot)$ est de classe $C^3$ et s’annule aux deux extrémités. Pour $a\in\{0,1\}$, l’équation de la chaleur donne $g_t''(a)=\partial_t u(t,a)$, donc $g_t''(a)=0$ par Q29. Les mêmes résultats de II.B assurent **l’existence et l’unicité du prolongement $G_t$ impair, 2-périodique et de classe $C^3$ sur $\mathbb R$.**

### Q33
#### Solution

La fonction $G_t$, continue et de classe $C^1$, est égale en tout point à la somme de sa série de Fourier d’après le rappel iii). L’imparité annule tous ses coefficients $a_n$. En posant $\beta_n(t)=b_n(G_t)$, on obtient
$$\boxed{G_t(x)=\sum_{n=1}^{\infty}\beta_n(t)\sin(n\pi x)\qquad(x\in\mathbb R).}$$

### Q34
#### Solution

Par unicité du prolongement de $g_0=f$, on a $G_0=F$. Par définition du coefficient de sinus,
$$\boxed{\beta_n(0)=\int_{-1}^{1}F(s)\sin(n\pi s)\,\mathrm ds\qquad(n\geq1).}$$
L’intégrande étant pair, c’est aussi $2\int_0^1 f(s)\sin(n\pi s)\,\mathrm ds$.

### Q35
#### Solution

La fonction $G_t''$ est impaire, 2-périodique et de classe $C^1$. Le rappel iii) s’applique donc à $G_t''$, et seuls ses coefficients de sinus interviennent. Deux applications de Q19 donnent $b_n(G_t'')=-(n\pi)^2 b_n(G_t)$. Par conséquent,
$$\boxed{G_t''(x)=-\pi^2\sum_{n=1}^{\infty}n^2\beta_n(t)\sin(n\pi x)\qquad(x\in\mathbb R).}$$

### Q36
#### Solution

Sur $\Delta$, $U(t,x)=u(t,x)$. La série admise pour $\partial_t U$ représente donc $\partial_t u$. Comme $G_t$ prolonge $g_t$, la série de Q35 représente $\partial_x^2u$. L’équation de la chaleur donne, pour tout $(t,x)\in\Delta$,
$$\boxed{\sum_{n=1}^{\infty}\beta_n'(t)\sin(n\pi x)=-\pi^2\sum_{n=1}^{\infty}n^2\beta_n(t)\sin(n\pi x).}$$

### Q37
#### Solution

L’équation équivaut à $\big(e^{n^2\pi^2t}y(t)\big)'=0$. Ses solutions sur $[0,+\infty[$ sont exactement les fonctions
$$\boxed{t\longmapsto C e^{-n^2\pi^2t},\qquad C\in\mathbb R.}$$

### Q38
#### Solution

D’après l’identification admise après Q36, chaque coefficient $\beta_n$ résout l’équation de Q37. Sa constante est sa valeur en 0, soit $b_n(F)$ par Q34. En reportant ces coefficients dans Q33 et en restreignant à $[0,1]$, on trouve
$$\boxed{u(t,x)=\sum_{n=1}^{\infty} b_n(F)e^{-n^2\pi^2t}\sin(n\pi x)\qquad((t,x)\in\Delta).}$$
Toute solution de la régularité prescrite a nécessairement cette expression. La vérification réciproque n’est pas demandée.

## Bilan

La somme $S_k$ permet de calculer la loi de $X$, y compris sa masse particulière en 0. On en déduit $\mathbb E(X)=1$ et $\operatorname{V}(X)=5/3$. Pour la chaleur, le prolongement impair fait intervenir uniquement les sinus. Chaque coefficient initial $b_n(F)$ est multiplié à l’instant $t$ par $e^{-n^2\pi^2t}$.
