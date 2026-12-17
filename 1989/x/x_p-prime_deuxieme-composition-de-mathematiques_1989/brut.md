# X P prime — Deuxième composition de mathématiques 1989 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie les moyennes de Cesàro, puis leur application aux séries numériques et aux sommes de Fourier. La partie I établit les propriétés de la convergence en moyenne. La partie II relie cette convergence aux sommes partielles d’une série et aux coefficients de Fourier. La partie III démontre la convergence uniforme des moyennes de Fourier, puis celle des sommes partielles pour certaines fonctions impaires.

## Partie I

Pour toute suite $a$, on note

$$(Ta)_n=\frac{1}{n+1}\sum_{k=0}^{n}a_k.$$

L’opérateur $T^2$ est la composée de $T$ avec lui-même.

### Q1a

#### Solution

Supposons que $a$ tende vers $\ell$. Pour tout $\varepsilon>0$, choisissons $N$ tel que $|a_k-\ell|\le\varepsilon$ pour tout $k\ge N$. Pour $n\ge N$,

$$|(Ta)_n-\ell|\le\frac{1}{n+1}\sum_{k=0}^{N-1}|a_k-\ell|+\varepsilon.$$

La somme du début est fixe, donc le premier terme tend vers zéro. Ainsi **$Ta$ tend vers $\ell$**. Appliqué à la suite $Ta$, le même résultat montre que **si $Ta$ tend vers $\ell$, alors $T^2a$ tend vers $\ell$**.

### Q1b

#### Solution

Prenons $a_n=\ell+(-1)^n$. Les sous-suites d’indices pairs et impairs ont des limites distinctes. La somme partielle des $(-1)^k$ vaut $0$ ou $1$, d’où

$$|(Ta)_n-\ell|\le\frac{1}{n+1}.$$

**La suite diverge et converge en moyenne vers $\ell$.**

### Q1c

#### Solution

Prenons $a_n=\ell+(2n+1)(-1)^n$. Pour $k\ge 1$, le terme $(2k+1)(-1)^k$ est la différence entre $(k+1)(-1)^k$ et $k(-1)^{k-1}$. La somme, premier terme compris, donne

$$\sum_{k=0}^n(2k+1)(-1)^k=(n+1)(-1)^n.$$

Ainsi $(Ta)_n=\ell+(-1)^n$. D’après Q1b, **$Ta$ diverge et $T^2a$ tend vers $\ell$**.

### Q1d

#### Solution

Si $a_n\to+\infty$, fixons $M\in\mathbb R$ et choisissons $N$ tel que $a_k\ge M+1$ pour tout $k\ge N$. Pour $n\ge N$,

$$(Ta)_n\ge\frac{\sum_{k=0}^{N-1}a_k}{n+1}+\frac{n-N+1}{n+1}(M+1).$$

Le minorant tend vers $M+1$. Comme $M$ est arbitraire, **$Ta$ tend vers $+\infty$**. En appliquant ce résultat à $Ta$, **$T^2a$ tend vers $+\infty$**.

### Q2a

#### Solution

Par Cauchy–Schwarz, appliquée aux $n+1$ termes $\sqrt{a_k}$ et aux $n+1$ termes égaux à $1$,

$$\bigl((T\sqrt a)_n\bigr)^2\le (Ta)_n.$$

**Si $(Ta)_n$ tend vers zéro, la moyenne des $\sqrt{a_k}$ tend vers zéro.**

### Q2b

#### Solution

Posons $w_n=\sqrt n\,a_n$. Si $w_n\to0$, alors $(Tw)_n\to0$ par Q1a. Réciproquement, pour $n\ge1$ et $0\le k\le n$, la décroissance donne $a_k\ge a_n$. De plus, $\sqrt k\ge k/\sqrt n$. Ainsi

$$(Tw)_n\ge\frac{a_n}{(n+1)\sqrt n}\sum_{k=0}^{n}k.$$

Le membre de droite vaut $w_n/2$. Comme $w_n\ge0$, **la convergence ordinaire de $w$ vers zéro équivaut à sa convergence en moyenne vers zéro**.

### Q2c

#### Solution

Posons $w_n=n a_n$. La convergence de $w$ vers zéro entraîne celle de $T^2w$ vers zéro par Q1a. Pour la réciproque, si $0\le j\le n$, la décroissance de $a$ donne

$$(Tw)_j\ge\frac{a_n}{j+1}\sum_{k=0}^{j}k.$$

Le minorant vaut $j a_n/2$. En moyennant sur $j$ de $0$ à $n$, on obtient

$$(T^2w)_n\ge\frac{n a_n}{4}.$$

Par positivité de $w$, **sa convergence ordinaire vers zéro équivaut à sa convergence en moyenne itérée vers zéro**.

## Partie II

On note $s_n=\sum_{k=0}^n u_k$ et $v_n=n u_n$.

### Q1a

#### Solution

L’échange de deux sommes finies donne

$$\sum_{j=0}^n s_j=\sum_{k=0}^n(n+1-k)u_k.$$

La différence avec $(n+1)s_n$ vaut $\sum_{k=0}^n k u_k$. Après division par $n+1$,

$$\boxed{s-Ts=Tv.}$$

### Q1b

#### Solution

Si $s$ tend vers $\ell$, alors $Ts$ tend vers $\ell$ par I.1a. D’après Q1a, **$Tv$ tend vers zéro**.

### Q1c

#### Solution

Supposons que $Ts$ tende vers $\ell$. Si $Tv$ tend vers zéro, l’égalité $s=Ts+Tv$ donne $s_n\to\ell$. Si la série converge, Q1b donne $Tv\to0$. **La série converge exactement lorsque $v$ converge en moyenne vers zéro. Sa somme vaut alors $\ell$.**

### Q2a

#### Solution

Choisissons $u_0=1$ et $u_n=2(-1)^n$ pour $n\ge1$. Pour ces indices, $u_n$ est la différence entre $(-1)^n$ et $(-1)^{n-1}$. Ainsi $s_n=(-1)^n$ pour tout $n$. Par I.1b, $Ts$ tend vers zéro. L’égalité $Tv=s-Ts$ implique que $(Tv)_{2n}$ tend vers $1$ et que $(Tv)_{2n+1}$ tend vers $-1$. **$s$ converge en moyenne et $v$ diverge en moyenne.**

### Q2b

#### Solution

On a

$$u_n=\frac{1}{(n+1)\ln(n+2)}.$$

Ainsi $0\le v_n\le 1/\ln(n+2)$ et, par I.1a, **$Tv$ tend vers zéro**. D’autre part,

$$u_n\ge\frac{1}{(n+2)\ln(n+2)}.$$

La fonction $t\mapsto 1/(t\ln t)$ est positive et décroissante sur $[2,+\infty[$. Par comparaison avec l’intégrale,

$$\sum_{k=0}^n\frac{1}{(k+2)\ln(k+2)}\ge\int_{2}^{n+3}\frac{dt}{t\ln t}.$$

L’intégrale vaut $\ln(\ln(n+3))-\ln(\ln 2)$ et tend vers $+\infty$. Par I.1d, **$(Ts)_n$ tend vers $+\infty$**.

### Q2c

#### Solution

En appliquant $T$ à Q1a,

$$T^2v=Ts-T^2s.$$

Si $Ts$ tend vers une limite finie, alors $T^2s$ tend vers la même limite et **$T^2v$ tend vers zéro**. **La réciproque est fausse.** Dans Q2b, $Tv$ tend déjà vers zéro et $Ts$ tend vers $+\infty$.

### Q3a

#### Solution

Soit $f$ continue et $2\pi$-périodique. Pour $n\ge1$, posons

$$c_n=\frac{1}{2\pi}\int_{-\pi}^{\pi}f(t)e^{-int}\,dt.$$

On a $a_n=2\operatorname{Re}c_n$ et $b_n=-2\operatorname{Im}c_n$. Avec $h_n=\pi/n$, la translation de l’intégrale sur une période et l’égalité $e^{inh_n}=-1$ donnent

$$c_n=\frac{1}{4\pi}\int_{-\pi}^{\pi}\bigl(f(t)-f(t+h_n)\bigr)e^{-int}\,dt.$$

La périodicité et la continuité assurent la continuité uniforme de $f$ sur $\mathbb R$. L’intégrande tend donc uniformément vers zéro en module. **Les coefficients $a_n$ et $b_n$ tendent vers zéro.**

### Q3b

#### Solution

Sur $[-\pi,\pi]$, les cosinus et sinus des fréquences $1$ à $N$ sont orthogonaux deux à deux. Ils sont aussi orthogonaux à la fonction constante $1$. Notons $P_N$ la projection de $f$ sur l’espace qu’ils engendrent avec cette constante. Avec la normalisation de l’énoncé,

$$P_N(t)=\frac{a_0}{2}+\sum_{k=1}^N(a_k\cos(kt)+b_k\sin(kt)).$$

Par orthogonalité,

$$\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)^2\,dt=\frac{1}{\pi}\int_{-\pi}^{\pi}(f(t)-P_N(t))^2\,dt+\frac{a_0^2}{2}+\sum_{k=1}^N(a_k^2+b_k^2).$$

Les sommes partielles des séries $\sum_{k\ge1}a_k^2$ et $\sum_{k\ge1}b_k^2$ sont donc majorées et ces séries convergent. Pour $n\ge N$,

$$\frac{1}{n+1}\sum_{k=0}^{n} k a_k^2\le\frac{1}{n+1}\sum_{k=1}^{N}k a_k^2+\sum_{k>N}a_k^2.$$

On choisit $N$ pour rendre la queue arbitrairement petite, puis on fait tendre $n$ vers l’infini. La même majoration s’applique aux $b_k$. Par I.2a, les suites de termes $\sqrt n\,|a_n|$ et $\sqrt n\,|b_n|$ convergent aussi en moyenne vers zéro. **Les quatre suites annoncées convergent donc en moyenne vers zéro.**

Si $(|a_n|)$ est décroissante, I.2b donne $\sqrt n\,|a_n|\to0$. On en déduit **$a_n=o(n^{-1/2})$**, puis $n a_n^2\to0$. Si $(|b_n|)$ est décroissante, on obtient **$b_n=o(n^{-1/2})$**, puis $n b_n^2\to0$.

## Partie III

On note $\|f\|_\infty$ la norme uniforme sur $\mathbb R$. Les moyennes de Fourier sont définies par

$$\sigma_n(f)=\frac{1}{n+1}\sum_{j=0}^{n}S_j(f).$$

### Q1

#### Solution

La formule d’addition du cosinus et les définitions des coefficients donnent

$$S_n(f)(x)=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)D_n(t-x)\,dt,$$

où

$$D_n(u)=\frac12+\sum_{k=1}^{n}\cos(ku).$$

Si $u\notin2\pi\mathbb Z$, on multiplie par $2\sin(u/2)$ et on utilise

$$2\sin(u/2)\cos(ku)=\sin((k+1/2)u)-\sin((k-1/2)u).$$

La somme se télescope, y compris le terme constant après multiplication. Ainsi

$$\boxed{S_n(f)(x)=\frac{1}{\pi}\int_{-\pi}^{\pi}f(t)\frac{\sin((2n+1)(t-x)/2)}{2\sin((t-x)/2)}\,dt.}$$

Pour calculer la moyenne des $D_j$, on utilise

$$2\sin(u/2)\sin((j+1/2)u)=\cos(ju)-\cos((j+1)u).$$

En sommant pour $0\le j\le n$ puis en écrivant $1-\cos((n+1)u)$ sous la forme d’un carré de sinus, on obtient

$$\sum_{j=0}^n D_j(u)=\frac{\sin^2((n+1)u/2)}{2\sin^2(u/2)}.$$

Il s’ensuit

$$\boxed{\sigma_n(f)(x)=\frac{1}{\pi(n+1)}\int_{-\pi}^{\pi}f(t)\frac{\sin^2((n+1)(t-x)/2)}{2\sin^2((t-x)/2)}\,dt.}$$

Aux multiples de $2\pi$, les quotients sont prolongés par continuité, puisqu’ils coïncident avec les sommes trigonométriques.

### Q2a

#### Solution

Pour $f\equiv1$, le coefficient $a_0$ vaut $2$ et tous les autres coefficients sont nuls. Chaque $S_k(f)$ vaut donc $1$, et **$\sigma_n(1)\equiv1$**. En appliquant la deuxième formule de Q1,

$$\boxed{\int_{-\pi}^{\pi}\frac{\sin^2((n+1)(t-x)/2)}{2\sin^2((t-x)/2)}\,dt=\pi(n+1).}$$

### Q2b

#### Solution

Notons $K_n$ le noyau normalisé dans la formule de $\sigma_n$.

$$K_n(u)=\frac{\sin^2((n+1)u/2)}{2\pi(n+1)\sin^2(u/2)}.$$

Ce noyau est positif ou nul et son intégrale sur une période vaut $1$ par Q2a. Pour tout réel $x$,

$$|\sigma_n(f)(x)|\le\|f\|_\infty\int_{-\pi}^{\pi}K_n(t-x)\,dt.$$

On en déduit **$\|\sigma_n(f)\|_\infty\le\|f\|_\infty$**.

### Q3a

#### Solution

Sur $]-\pi,\pi[$, on a $\varphi(t)=\lambda(t^2-\pi^2)^2$. Sur le complément, $\varphi$ est nulle. Le polynôme et sa dérivée $4\lambda t(t^2-\pi^2)$ s’annulent en $-\pi$ et en $\pi$. Les raccords se font donc avec valeur et dérivée nulles. **$\varphi$ est de classe $\mathcal C^1$ sur $\mathbb R$.**

Par parité et intégration du polynôme,

$$\int_{-\pi}^{\pi}(t^2-\pi^2)^2\,dt=2\left(\frac{\pi^5}{5}-\frac{2\pi^5}{3}+\pi^5\right).$$

Le membre de droite vaut $16\pi^5/15$. La normalisation donne

$$\boxed{\lambda=\frac{15}{16\pi^5}.}$$

### Q3b

#### Solution

Par le changement de variable $u=pt$,

$$\int_{-\pi}^{\pi}p\varphi(pt)\,dt=\int_{-p\pi}^{p\pi}\varphi(u)\,du.$$

Pour $p\ge2$, l’intervalle d’intégration contient le support de $\varphi$. **L’intégrale vaut $1$.** Cela vaut aussi pour $p=1$.

### Q3c

#### Solution

Par définition,

$$f_p(x)=\int_{-\pi}^{\pi} f(x-t)p\varphi(pt)\,dt.$$

Cette intégrale est invariante par remplacement de $x$ par $x+2\pi$, grâce à la périodicité de $f$. Comme $\varphi(pt)$ est nul pour $|t|>\pi/p$, on peut intégrer sur $\mathbb R$ puis poser $y=x-t$.

$$f_p(x)=\int_{\mathbb R} f(y)p\varphi(p(x-y))\,dy.$$

Pour $x$ dans un voisinage borné d’un point quelconque, l’intégrande et sa dérivée par rapport à $x$ sont nuls hors d’un compact commun en $y$. Sur ce compact ils sont continus en $(x,y)$, donc la dérivation sous l’intégrale donne

$$f_p'(x)=\int_{\mathbb R}f(y)p^2\varphi'(p(x-y))\,dy.$$

Cette dérivée est continue par le même contrôle local. **$f_p$ est $2\pi$-périodique et de classe $\mathcal C^1$.**

### Q3d

#### Solution

Le noyau $t\mapsto p\varphi(pt)$ est positif ou nul, de masse $1$ et porté par $[-\pi/p,\pi/p]$. Ainsi

$$\|f_p-f\|_\infty\le\sup_{\substack{x\in\mathbb R\\|t|\le\pi/p}}|f(x-t)-f(x)|.$$

Par continuité uniforme de $f$, **$f_p$ converge uniformément vers $f$ sur $\mathbb R$**.

### Q4a

#### Solution

Fixons $p\ge1$ et posons $g=f_p$. Dans la formule de Q1, on pose $u=t-x$ et on ramène l’intégrale à $[-\pi,\pi]$ par périodicité. La masse de $K_n$ vaut $1$, donc

$$\sigma_n(g)(x)-g(x)=\int_{-\pi}^{\pi}(g(x+u)-g(x))K_n(u)\,du.$$

Fixons $0<\delta<\pi$. La dérivée de $g$ est continue et périodique, donc bornée. Sur $|u|\le\delta$, l’écart est majoré par $\|g'\|_\infty\delta$. Sur $\delta\le |u|\le\pi$, on a

$$K_n(u)\le\frac{1}{2\pi(n+1)\sin^2(\delta/2)}.$$

En intégrant ces majorations,

$$\|\sigma_n(g)-g\|_\infty\le\|g'\|_\infty\delta+\frac{2\|g\|_\infty}{(n+1)\sin^2(\delta/2)}.$$

On choisit $\delta$ assez petit puis $n$ assez grand. **Pour chaque $p$, $\sigma_n(f_p)$ converge uniformément vers $f_p$.**

Par linéarité et Q2b,

$$\|\sigma_n(f)-f\|_\infty\le 2\|f_p-f\|_\infty+\|\sigma_n(f_p)-f_p\|_\infty.$$

On fixe $p$ pour rendre le premier terme arbitrairement petit par Q3d, puis on fait tendre $n$ vers l’infini. **$\sigma_n(f)$ converge uniformément vers $f$.**

### Q4b

#### Solution

Posons $u_0=a_0/2$ et $u_k=a_k$ pour $k\ge1$. La somme partielle $s_n$ de cette série vaut $S_n(f)(0)$, et $(Ts)_n=\sigma_n(f)(0)$ tend vers $f(0)$ par Q4a. Le résultat de II.2c s’applique. Puisque $v_n=n a_n$ y compris à l’indice $0$, **la suite de terme général $n a_n$ converge en moyenne itérée vers zéro**.

### Q5a

#### Solution

Posons $x_n=\pi/(2(n+1))$. On a $x_n\to0$ et $f(0)=0$ par imparité. Ainsi

$$|\sigma_n(f)(x_n)|\le\|\sigma_n(f)-f\|_\infty+|f(x_n)|.$$

Les deux termes tendent vers zéro par Q4a et par continuité. **$\sigma_n(f)(x_n)$ tend vers zéro.**

### Q5b

#### Solution

Le sinus est concave sur $[0,\pi/2]$ puisque sa dérivée seconde est $-\sin x\le0$. Le graphe est au-dessus de la corde joignant $(0,0)$ et $(\pi/2,1)$. Sur cet intervalle,

$$\boxed{\sin x\ge\frac{2x}{\pi}.}$$

### Q5c

#### Solution

L’imparité de $f$ implique que les $a_k$ sont nuls. Dans la moyenne des $S_j(f)$, le terme d’indice $k$ figure $n+1-k$ fois, d’où

$$\sigma_n(f)(x)=\sum_{k=1}^n\left(1-\frac{k}{n+1}\right)b_k\sin(kx).$$

Pour $k\le n$, on a $kx_n\in[0,\pi/2]$. Par Q5b, $\sin(kx_n)\ge k/(n+1)$. Comme les poids et les $b_k$ sont positifs ou nuls, l’expression pondérée est positive ou nulle et vérifie

$$\frac{1}{n+1}\sum_{k=0}^{n}\left(1-\frac{k}{n+1}\right)k b_k\le\sigma_n(f)(x_n).$$

Par Q5a, **l’expression pondérée tend vers zéro**.

### Q5d

#### Solution

Notons $W_m$ l’expression pondérée de Q5c à l’indice $m$. À l’indice $m=2n+1$, les poids $1-k/(m+1)$ sont au moins $1/2$ jusqu’à $k=n$. La positivité de tous les termes donne

$$W_{2n+1}\ge\frac{1}{4(n+1)}\sum_{k=0}^{n}k b_k.$$

On a $W_{2n+1}\to0$ par Q5c. **La suite $(n b_n)$ converge en moyenne vers zéro.**

### Q5e

#### Solution

La différence entre $S_n(f)$ et $\sigma_n(f)$ s’écrit

$$S_n(f)(x)-\sigma_n(f)(x)=\frac{1}{n+1}\sum_{k=1}^{n}k b_k\sin(kx).$$

Comme $b_k\ge0$,

$$\|S_n(f)-\sigma_n(f)\|_\infty\le\frac{1}{n+1}\sum_{k=1}^n k b_k.$$

Le majorant tend vers zéro par Q5d. Avec Q4a, on conclut que **$S_n(f)$ converge uniformément vers $f$ sur $\mathbb R$**.

## Bilan

L’identité $s-Ts=Tv$ relie les moyennes des sommes partielles à celles de $(n u_n)$. La positivité et la concentration du noyau de Fejér donnent la convergence uniforme des moyennes de Fourier. Pour une fonction impaire à coefficients de sinus positifs ou nuls, l’estimation obtenue à proximité de l’origine permet aussi de conclure à la convergence uniforme des sommes partielles.
