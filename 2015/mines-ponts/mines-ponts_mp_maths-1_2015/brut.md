# Mines-Ponts MP — Maths 1 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de mathématiques du concours Mines-Ponts, filière MP, session 2015 (durée 3 heures, calculatrice et tout dispositif électronique interdits). Le sujet est un **problème unique en quatre parties et 16 questions**, intitulé « Opérateur de Volterra et équations différentielles ».

On travaille dans $E = C^0([0,\pi/2],\mathbb{R})$ muni du produit scalaire $\langle f,g\rangle = \int_0^{\pi/2} f(t)g(t)\,dt$, avec les deux endomorphismes de Volterra $V(f)(x) = \int_0^x f(t)\,dt$ et $V^*(f)(x) = \int_x^{\pi/2} f(t)\,dt$.

- **Partie A** (Q1–Q4) : dualité de $V$ et $V^*$ (Q1), $V^*\circ V$ symétrique défini positif (Q2) ; régularité $C^2$ des vecteurs propres et équation $y'' + \frac{1}{\lambda}y = 0$, $y(\pi/2)=0$, $y'(0)=0$ (Q3) ; spectre de $V^*\circ V$ : $\lambda = \frac{1}{(2n+1)^2}$, vecteurs propres $\cos((2n+1)x)$ (Q4) ;
- **Partie B** (Q5–Q7) : démonstration probabiliste du théorème d'approximation de Weierstrass sur $[0,1]$ par les polynômes de Bernstein $B_n(f)$ : loi binomiale (Q5), inégalité de Bienaymé-Tchebychev (Q6), continuité uniforme et théorème de Heine (Q7) ;
- **Partie C** (Q8–Q12) : la famille $(\alpha_n c_n)$ est une base hilbertienne de $G = C^0([0,\pi])$ (Q8–Q10) ; coordonnées de $P_{F_n}(g_x)$ et identité $\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_n \frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$ (Q11) ; développement $V^*\circ V(f)(x) = \sum_n a_n(f)\cos((2n+1)x)$ (Q12) ;
- **Partie D** (Q13–Q16) : résolution de l'équation de Sturm-Liouville $y''+\lambda y + h = 0$, $y(\pi/2)=0$, $y'(0)=0$, par projection sur la base propre $(\phi_n)$ avec $\phi_n(t) = \frac{2}{\pi}\cos((2n+1)t)$ ; étude de la résonance $\lambda = (2p+1)^2$ (Q16).

**Notions mobilisées** : produit scalaire, Fubini, intégration par parties ; endomorphismes symétriques et valeurs propres ; loi binomiale, inégalité de Bienaymé-Tchebychev, continuité uniforme ; séries de fonctions (convergence normale), séries de Fourier et théorème de Dirichlet, bases hilbertiennes (Parseval) ; équations différentielles linéaires du second ordre à coefficients constants.

**Questions à ne pas manquer** : Q1, Q2, Q5, Q6, Q8, Q13 (cours direct), Q4 et Q11 (résultats centraux), Q14 (équivalence-clé de la partie D). **Limite de la source** : sujet lu en entier dans `data/sources/annales/mines-ponts_mp_maths-1_2015/sujet.txt` (extraction texte, 5 pages) ; il ne comporte aucune figure, mais l'extraction présente des artefacts OCR sur les fractions et les symboles grecs, interprétés dans la revue — aucune question ne dépend d'une image illisible et rien n'a été inventé.

## Partie A — Opérateur de Volterra

### Q1
#### Solution

Soit $f,g\in E$. Par Fubini appliqué à la fonction continue $(t,x)\mapsto f(t)g(x)$ sur le triangle $0\le t\le x\le \pi/2$ :

$$\langle V(f),g\rangle = \int_0^{\pi/2}\left(\int_0^x f(t)\,dt\right)g(x)\,dx = \int_0^{\pi/2} f(t)\left(\int_t^{\pi/2} g(x)\,dx\right)dt$$

$$\boxed{\langle V(f),g\rangle = \int_0^{\pi/2} f(t)\,V^*(g)(t)\,dt = \langle f,V^*(g)\rangle}$$

(Remarque : l'indication de l'énoncé — $V(f)$ et $-V^*(f)$ sont des primitives de $f$ — fournit une autre preuve par intégration par parties pour les fonctions $C^1$, conclue par densité ; Fubini évite cet argument.)

### Q2
#### Solution

**Symétrie.** D'après Q1, pour tous $u,g\in E$ : $\langle V^*(u),g\rangle = \langle g,V^*(u)\rangle = \langle V(g),u\rangle = \langle u,V(g)\rangle$. Avec $u = V(f)$ :

$$\langle V^*\circ V(f),g\rangle = \langle V(f),V(g)\rangle = \langle V(g),V(f)\rangle = \langle f,V^*\circ V(g)\rangle$$

**Caractère défini positif.** Pour $f\in E$ :

$$\langle V^*\circ V(f),f\rangle = \langle V(f),V(f)\rangle = \lVert V(f)\rVert^2 \ge 0$$

avec égalité si et seulement si $V(f) = 0$, c'est-à-dire $f = (V(f))' = 0$. Donc $\langle V^*V(f),f\rangle > 0$ pour tout $f\neq 0$ : $V^*\circ V$ est symétrique défini positif.

**Signe des valeurs propres.** Si $V^*V(f_\lambda) = \lambda f_\lambda$ avec $f_\lambda\neq 0$ :

$$\lambda\lVert f_\lambda\rVert^2 = \langle V^*V(f_\lambda),f_\lambda\rangle > 0$$

donc

$$\boxed{\lambda > 0}$$

### Q3
#### Solution

Soit $\lambda$ une valeur propre de $V^*\circ V$ et $f_\lambda\neq 0$ un vecteur propre associé. Pour tout $u\in E$, $V(u)$ est $C^1$ et $(V(u))' = u$ ; donc $V^*V(u)(x) = \int_x^{\pi/2} V(u)(t)\,dt$ est $C^2$, avec $(V^*V(u))' = -V(u)$ et $(V^*V(u))'' = -u$.

Comme $f_\lambda = \frac{1}{\lambda}V^*V(f_\lambda)$, $f_\lambda$ est de classe $C^2$ et, en dérivant deux fois $V^*V(f_\lambda) = \lambda f_\lambda$ :

$$\lambda f_\lambda'' = (V^*V(f_\lambda))'' = -f_\lambda$$

c'est-à-dire

$$\boxed{f_\lambda'' + \frac{1}{\lambda}f_\lambda = 0}$$

Conditions aux limites : $V^*V(f)(\pi/2) = 0$ donne $\lambda f_\lambda(\pi/2) = 0$, donc $y(\pi/2) = 0$ ; et $(V^*V(f))'(0) = -V(f)(0) = 0$ donne $\lambda f_\lambda'(0) = 0$, donc $y'(0) = 0$.

### Q4
#### Solution

On résout $y'' + \frac{1}{\lambda}y = 0$ avec $y(\pi/2) = 0$, $y'(0) = 0$, sachant $\lambda > 0$. En posant $\omega = \frac{1}{\sqrt{\lambda}} > 0$, la solution générale est $y(x) = A\cos(\omega x) + B\sin(\omega x)$. La condition $y'(0) = B\omega = 0$ donne $B = 0$ ; puis $y(\pi/2) = A\cos\left(\frac{\omega\pi}{2}\right) = 0$.

Une solution non nulle existe si et seulement si $\cos\left(\frac{\omega\pi}{2}\right) = 0$, c'est-à-dire $\frac{\omega\pi}{2} = \frac{\pi}{2} + n\pi$ avec $n\in\mathbb{Z}$, soit $\omega = 2n+1$ ; comme $\omega > 0$, on a $n\in\mathbb{N}$. Ainsi $\lambda = \frac{1}{\omega^2}$.

Réciproquement, pour $n\in\mathbb{N}$, posons $f_n(x) = \cos((2n+1)x)$ : alors $V(f_n)(x) = \frac{\sin((2n+1)x)}{2n+1}$ et

$$V^*\circ V(f_n)(x) = \int_x^{\pi/2}\frac{\sin((2n+1)t)}{2n+1}\,dt = \frac{\cos((2n+1)x)}{(2n+1)^2} = \frac{1}{(2n+1)^2}f_n(x)$$

$$\boxed{\lambda \text{ est valeur propre de } V^*\circ V \iff \exists n\in\mathbb{N},\ \lambda = \frac{1}{(2n+1)^2}}$$

$$\boxed{\text{Le sous-espace propre associé est } \operatorname{Vect}\bigl(x\mapsto\cos((2n+1)x)\bigr)}$$

## Partie B — Théorème d'approximation de Weierstrass

### Q5
#### Solution

Les $X_i$ étant mutuellement indépendantes et de même loi de Bernoulli de paramètre $x$, leur somme suit la loi binomiale :

$$\boxed{S_n \sim \mathcal{B}(n,x)}$$

c'est-à-dire, pour $k\in\llbracket 0,n\rrbracket$ :

$$\mathbb{P}(S_n = k) = \binom{n}{k}x^k(1-x)^{n-k}$$

**Espérance** (linéarité de l'espérance) :

$$\mathbb{E}[S_n] = \sum_{i=1}^n \mathbb{E}[X_i] = nx$$

**Variance.** Pour $X\sim\mathcal{B}(x)$, on a $X^2 = X$ donc $\mathbb{E}[X^2] = x$ et $\operatorname{Var}(X) = x - x^2 = x(1-x)$. Les $X_i$ étant indépendantes, les variances s'ajoutent :

$$\boxed{\mathbb{E}[S_n] = nx}$$

$$\boxed{\operatorname{Var}(S_n) = nx(1-x)}$$

### Q6
#### Solution

$Z_n = S_n/n$ prend les valeurs $k/n$ avec probabilité $\binom{n}{k}x^k(1-x)^{n-k}$, donc

$$\mathbb{P}\left(\left|\frac{S_n}{n}-x\right|\ge\alpha\right) = \sum_{0\le k\le n,\ |k/n-x|\ge\alpha}\binom{n}{k}x^k(1-x)^{n-k}$$

L'inégalité de Bienaymé-Tchebychev appliquée à $Z_n$, qui vérifie $\mathbb{E}[Z_n] = x$ et $\operatorname{Var}(Z_n) = \frac{x(1-x)}{n}$ (Q5), donne :

$$\mathbb{P}\left(\left|\frac{S_n}{n}-x\right|\ge\alpha\right) \le \frac{x(1-x)}{n\alpha^2}$$

Or $x(1-x)\le \frac14$ sur $[0,1]$ (maximum atteint en $x = \frac12$), d'où

$$\boxed{\sum_{0\le k\le n,\ |k/n-x|\ge\alpha}\binom{n}{k}x^k(1-x)^{n-k} \le \frac{1}{4n\alpha^2}}$$

### Q7
#### Solution

**Identité.** Comme $\sum_{k=0}^n\binom{n}{k}x^k(1-x)^{n-k} = (x + 1-x)^n = 1$ :

$$B_n(f)(x) - f(x) = \sum_{k=0}^n \binom{n}{k}x^k(1-x)^{n-k}\left(f\left(\frac{k}{n}\right) - f(x)\right)$$

**Convergence uniforme.** Soit $\varepsilon > 0$. $f$ étant continue sur le segment $[0,1]$, elle y est uniformément continue (théorème de Heine) : il existe $\alpha > 0$ tel que $|u-v|\le\alpha \Rightarrow |f(u)-f(v)|\le \frac{\varepsilon}{2}$. Posons $M = \sup_{[0,1]}|f|$. Pour $x\in[0,1]$, on coupe la somme selon que $|k/n - x| < \alpha$ ou non, en notant $p_k = \binom{n}{k}x^k(1-x)^{n-k}$ :

$$|B_n(f)(x)-f(x)| \le \frac{\varepsilon}{2}\sum_{|k/n-x|<\alpha}p_k + 2M\sum_{|k/n-x|\ge\alpha}p_k$$

La première somme est $\le 1$ ; la seconde est majorée par $\frac{1}{4n\alpha^2}$ d'après Q6. Donc

$$|B_n(f)(x)-f(x)| \le \frac{\varepsilon}{2} + \frac{M}{2n\alpha^2}$$

Le membre de droite est $\le \varepsilon$ dès que $n\ge \frac{M}{\varepsilon\alpha^2}$, indépendamment de $x\in[0,1]$ :

$$\boxed{B_n(f) \xrightarrow[n\to\infty]{} f \text{ uniformément sur } [0,1]}$$

## Partie C — Développement de $V^*\circ V(f)$ en série trigonométrique

### Q8
#### Solution

Montrons par récurrence sur $k$ que $\cos^k(t)\in F_k$. C'est vrai au rang $k=0$ ($c_0 = 1$). Si $\cos^k t = \sum_{j=0}^k b_j\cos(jt)$, alors, via $2\cos t\cos(jt) = \cos((j+1)t) + \cos((j-1)t)$ (avec $\cos(-t) = \cos t$) :

$$\cos^{k+1}t = \cos t\cos^k t = \sum_{j=0}^k \frac{b_j}{2}\bigl(\cos((j+1)t) + \cos((j-1)t)\bigr)\in F_{k+1}$$

Si $p(X) = \sum_{k=0}^n a_k X^k$ est un polynôme de degré $n$, alors $p(\cos t) = \sum_{k=0}^n a_k\cos^k t$, somme de fonctions de $F_k\subset F_n$ :

$$\boxed{t\mapsto p(\cos t)\in F_n}$$

### Q9
#### Solution

**Orthonormalisation.** Via $2\cos(nt)\cos(mt) = \cos((n-m)t) + \cos((n+m)t)$ :

- si $n\neq m$ : $\langle c_n,c_m\rangle_G = \frac12\int_0^\pi\bigl(\cos((n-m)t)+\cos((n+m)t)\bigr)dt = 0$ ;
- $\langle c_0,c_0\rangle_G = \pi$ ;
- si $n = m\ge1$ : $\langle c_n,c_n\rangle_G = \frac12\int_0^\pi(1+\cos(2nt))dt = \frac{\pi}{2}$.

Donc avec

$$\alpha_0 = \frac{1}{\sqrt{\pi}}$$

$$\alpha_n = \sqrt{\frac{2}{\pi}}\quad (n\ge1)$$

la suite $(\alpha_n c_n)_{n\in\mathbb{N}}$ est orthonormée.

**Totalité.** Soit $f\in G$ orthogonale à tous les $c_n$. Par Q8, $\langle f, p(\cos\cdot)\rangle_G = 0$ pour tout polynôme $p$. La fonction $h(u) = f(\arccos u)$ est continue sur $[-1,1]$ ; par le théorème de Weierstrass sur $[-1,1]$, il existe des polynômes $p_j$ convergeant uniformément vers $h$ sur $[-1,1]$. Alors $p_j(\cos t)\to h(\cos t) = f(t)$ uniformément sur $[0,\pi]$, donc dans $L^2$, et

$$\lVert f\rVert_G^2 = \langle f,f\rangle_G = \lim_{j\to\infty}\langle f,p_j(\cos\cdot)\rangle_G = 0$$

Ainsi $f = 0$ : l'orthogonal de la famille est trivial, la suite orthonormée $(\alpha_n c_n)$ est **totale**.

### Q10
#### Solution

Posons $e_n = \alpha_n c_n$. La famille $(e_n)$ étant orthonormée totale, l'égalité de Parseval $\lVert f\rVert_G^2 = \sum_{n\ge0}\langle f,e_n\rangle_G^2$ est vraie pour tout $f\in G$. La projection orthogonale sur $F_n$ est $P_{F_n}(f) = \sum_{k=0}^n\langle f,e_k\rangle_G e_k$, et le théorème de Pythagore donne

$$\lVert f - P_{F_n}(f)\rVert_G^2 = \lVert f\rVert_G^2 - \sum_{k=0}^n\langle f,e_k\rangle_G^2 = \sum_{k>n}\langle f,e_k\rangle_G^2$$

qui est la queue d'une série convergente, donc

$$\boxed{\lVert f - P_{F_n}(f)\rVert_G \xrightarrow[n\to\infty]{} 0}$$

Si de plus $P_{F_n}(f)\to g$ uniformément sur $[0,\pi]$, alors $P_{F_n}(f)\to g$ aussi dans $L^2$, car $\int_0^\pi|P_{F_n}(f)-g|^2\le\pi\lVert P_{F_n}(f)-g\rVert_\infty^2\to0$. Or $P_{F_n}(f)\to f$ dans $L^2$ d'après ce qui précède ; par unicité de la limite dans $L^2$, $g = f$ presque partout, et comme $f$ et $g$ sont continues :

$$\boxed{g = f \text{ sur } [0,\pi]}$$

### Q11
#### Solution

**Coordonnées.** La coordonnée de $P_{F_n}(g_x)$ sur $c_k$ ($0\le k\le n$) est $\frac{\langle g_x,c_k\rangle_G}{\langle c_k,c_k\rangle_G}$. Par antisymétrie $g_x(\pi-t) = -g_x(t)$ et $\cos(k(\pi-t)) = (-1)^k\cos(kt)$ :

$$\langle g_x,c_k\rangle_G = \bigl(1+(-1)^{k+1}\bigr)\int_0^{\pi/2}g_x(t)\cos(kt)\,dt$$

Cette intégrale est nulle pour $k$ pair (y compris $k=0$). Pour $k = 2m+1$ impair, en posant $\omega = 2m+1$ et en utilisant $g_x(t) = -\max(x,t)$ sur $[0,\pi/2]$ :

$$\int_0^{\pi/2}g_x(t)\cos(\omega t)\,dt = -\int_0^x x\cos(\omega t)\,dt - \int_x^{\pi/2}t\cos(\omega t)\,dt$$

Avec la primitive $\int t\cos(\omega t)\,dt = \frac{t\sin(\omega t)}{\omega} + \frac{\cos(\omega t)}{\omega^2}$, et $\sin\frac{\omega\pi}{2} = (-1)^m$, $\cos\frac{\omega\pi}{2} = 0$ :

$$\int_0^{\pi/2}\max(x,t)\cos(\omega t)\,dt = \frac{\pi(-1)^m}{2\omega} - \frac{\cos(\omega x)}{\omega^2}$$

D'où $\langle g_x,c_{2m+1}\rangle_G = \frac{2\cos((2m+1)x)}{(2m+1)^2} - \frac{\pi(-1)^m}{2m+1}$, et la coordonnée sur $c_{2m+1}$ (pour $2m+1\le n$) vaut $\frac{2}{\pi}\langle g_x,c_{2m+1}\rangle_G$ :

$$\boxed{P_{F_n}(g_x) = \sum_{m=0}^{\lfloor(n-1)/2\rfloor}\left(\frac{4\cos((2m+1)x)}{\pi(2m+1)^2} - \frac{2(-1)^m}{2m+1}\right)c_{2m+1}}$$

**Identité déduite.** $g_x$ est $C^1$ par morceaux sur $[0,\pi]$ ; par le théorème de Dirichlet, sa série de Fourier converge en tout $t\in[0,\pi/2[$ vers $g_x(t) = -\max(x,t)$ :

$$-\max(x,t) = \sum_{m=0}^\infty\left(\frac{4\cos((2m+1)x)}{\pi(2m+1)^2} - \frac{2(-1)^m}{2m+1}\right)\cos((2m+1)t)$$

La fonction en créneau égale à $\frac{\pi}{4}$ sur $[0,\pi/2[$ et $-\frac{\pi}{4}$ sur $]\pi/2,\pi]$ a pour coefficients de Fourier impairs $\frac{(-1)^m}{2m+1}$, donc $\sum_{m\ge0}\frac{(-1)^m}{2m+1}\cos((2m+1)t) = \frac{\pi}{4}$ sur $[0,\pi/2[$. En reportant :

$$\boxed{\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_{m=0}^\infty\frac{\cos((2m+1)x)\cos((2m+1)t)}{(2m+1)^2}\qquad(t\in[0,\pi/2])}$$

### Q12
#### Solution

Pour $f\in E$ et $x\in[0,\pi/2]$, Fubini sur la région $x\le s\le\pi/2$, $0\le t\le s$ :

$$V^*\circ V(f)(x) = \int_x^{\pi/2}\left(\int_0^s f(t)\,dt\right)ds = \int_0^{\pi/2}\left(\int_{\max(x,t)}^{\pi/2}ds\right)f(t)\,dt$$

$$\boxed{V^*\circ V(f)(x) = \int_0^{\pi/2}\left(\frac{\pi}{2}-\max(x,t)\right)f(t)\,dt}$$

D'après Q11, pour $t\in[0,\pi/2]$ le noyau vaut $\frac{4}{\pi}\sum_{n\ge0}\frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$, série normalement convergente en $t$ (critère de Weierstrass avec $M_n = \frac{1}{(2n+1)^2}$), uniformément en $x$ : on intègre terme à terme,

$$V^*\circ V(f)(x) = \sum_{n=0}^\infty a_n(f)\cos((2n+1)x)$$

avec

$$\boxed{a_n(f) = \frac{4}{\pi(2n+1)^2}\int_0^{\pi/2}f(t)\cos((2n+1)t)\,dt}$$

## Partie D — Équations différentielles du type Sturm-Liouville

### Q13
#### Solution

La famille $(\phi_n)$ est orthonormée dans $E$ :

$$\langle\phi_n,\phi_m\rangle = \frac{4}{\pi^2}\int_0^{\pi/2}\cos((2n+1)t)\cos((2m+1)t)\,dt = \delta_{n,m}$$

(car l'intégrale vaut $\frac{\pi}{4}$ si $n=m$, et $0$ sinon). D'après Q4, $\phi_n = \frac{2}{\pi}f_n$ est vecteur propre de $V^*\circ V$ pour la valeur propre $\frac{1}{(2n+1)^2}$ :

$$V^*\circ V(\phi_n) = \frac{1}{(2n+1)^2}\phi_n$$

Par symétrie de $V^*\circ V$ (Q2) :

$$\boxed{\langle V^*\circ V(f),\phi_n\rangle = \langle f,V^*\circ V(\phi_n)\rangle = \frac{1}{(2n+1)^2}\langle f,\phi_n\rangle}$$

### Q14
#### Solution

**Équivalence.** Si $g\in E$ est solution de $S$, alors $g$ est $C^2$, $g'' = -\lambda g - h$, $g'(0) = 0$ et $g(\pi/2) = 0$. Alors $V(g'')(s) = g'(s) - g'(0) = g'(s)$, donc

$$V^*\circ V(g'')(x) = \int_x^{\pi/2}g'(s)\,ds = g(\pi/2) - g(x) = -g(x)$$

Ainsi $-g = V^*V(g'') = -\lambda V^*V(g) - V^*V(h)$, soit

$$g = \lambda\,V^*\circ V(g) + V^*\circ V(h)$$

Réciproquement, si $g\in E$ vérifie cette égalité, $g$ est $C^2$ comme somme de $V^*V$ de fonctions continues, et $(V^*V(u))'' = -u$, $(V^*V(u))(\pi/2) = 0$, $(V^*V(u))'(0) = 0$ donnent $g'' = -\lambda g - h$, $g(\pi/2) = 0$, $g'(0) = 0$ : $g$ est solution de $S$.

**Formules sur les coefficients.** En passant au produit scalaire avec $\phi_n$ et via Q13 :

$$\langle g,\phi_n\rangle = \frac{\lambda}{(2n+1)^2}\langle g,\phi_n\rangle + \frac{1}{(2n+1)^2}\langle h,\phi_n\rangle$$

$$\boxed{\left(1-\frac{\lambda}{(2n+1)^2}\right)\langle g,\phi_n\rangle = \frac{1}{(2n+1)^2}\langle h,\phi_n\rangle}$$

**Développement en série.** La famille $(\phi_n)$ est totale dans $E$ : si $\langle f,\phi_n\rangle = 0$ pour tout $n$, le prolongement $\tilde f$ de $f$ par antisymétrie autour de $\frac{\pi}{2}$ ($\tilde f(t) = f(t)$ sur $[0,\pi/2]$, $\tilde f(t) = -f(\pi-t)$ sur $[\pi/2,\pi]$) est orthogonal dans $L^2([0,\pi])$ à tous les $c_k$ (les $k$ pairs par antisymétrie, les $k$ impairs par hypothèse), donc nul d'après la totalité de $(c_k)$ (Q9) ; d'où $f = 0$. Ainsi tout élément de $E$ est somme de sa série de Fourier :

$$\boxed{g = \sum_{n=0}^\infty\langle g,\phi_n\rangle\,\phi_n}$$

(convergence dans $L^2$, donc pour la norme de $E$).

### Q15
#### Solution

Supposons $\lambda\neq(2p+1)^2$ pour tout $p\in\mathbb{N}$. Pour $n$ assez grand, $(2n+1)^2\ge 2|\lambda|$ donc $|(2n+1)^2-\lambda|\ge\frac12(2n+1)^2$. Comme $\lVert\phi_n\rVert_\infty = \frac{2}{\pi}$ :

$$\left\lVert\frac{\langle h,\phi_n\rangle\,\phi_n}{(2n+1)^2-\lambda}\right\rVert_\infty \le \frac{4}{\pi}\cdot\frac{|\langle h,\phi_n\rangle|}{(2n+1)^2}$$

pour $n$ assez grand. Par Cauchy-Schwarz et l'inégalité de Bessel $\sum_n|\langle h,\phi_n\rangle|^2\le\lVert h\rVert^2$ :

$$\sum_n\frac{|\langle h,\phi_n\rangle|}{(2n+1)^2} \le \lVert h\rVert\left(\sum_n\frac{1}{(2n+1)^4}\right)^{1/2} < +\infty$$

La série $\sum_n\frac{\langle h,\phi_n\rangle\phi_n}{(2n+1)^2-\lambda}$ est donc **normalement convergente** dans l'espace de Banach $(E,\lVert\cdot\rVert_\infty)$ : sa somme $g$ est continue, et la convergence uniforme permet d'intégrer terme à terme, d'où $\langle g,\phi_n\rangle = \frac{\langle h,\phi_n\rangle}{(2n+1)^2-\lambda}$.

Pour tout $n$, avec Q13 :

$$\left\langle g-\lambda V^*V(g)-V^*V(h),\phi_n\right\rangle = \langle g,\phi_n\rangle\left(1-\frac{\lambda}{(2n+1)^2}\right) - \frac{\langle h,\phi_n\rangle}{(2n+1)^2} = 0$$

Comme $g-\lambda V^*V(g)-V^*V(h)\in E$ et que $(\phi_n)$ est totale, $g = \lambda V^*V(g) + V^*V(h)$, et par Q14 $g$ est solution de $S$ :

$$\boxed{g = \sum_{n=0}^\infty\frac{\langle h,\phi_n\rangle}{(2n+1)^2-\lambda}\,\phi_n \text{ est une solution de } S}$$

### Q16
#### Solution

On a $\lambda = (2p+1)^2$. D'après Q14, les coefficients d'une solution $g$ vérifient, au rang $n = p$ :

$$0\cdot\langle g,\phi_p\rangle = \frac{1}{(2p+1)^2}\langle h,\phi_p\rangle$$

**Cas $\langle h,\phi_p\rangle = 0$.** L'équation au rang $p$ n'impose aucune contrainte sur $\langle g,\phi_p\rangle$, et les autres coefficients sont fixés : $\langle g,\phi_n\rangle = \frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}$ pour $n\neq p$. Les solutions sont donc

$$g = \sum_{n\neq p}\frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}\,\phi_n + c\,\phi_p,\qquad c\in\mathbb{R}$$

(la série converge normalement dans $(E,\lVert\cdot\rVert_\infty)$ : pour $n\neq p$, $|(2n+1)^2-(2p+1)^2| = 2|n-p|(2n+2p+2)\ge 4(n+p+1)$ et $\sum_n\frac{|\langle h,\phi_n\rangle|}{n+p+1}<+\infty$ par Cauchy-Schwarz et Bessel). Il y a **une infinité de solutions**, paramétrées par $c$ ; l'une d'entre elles :

$$\boxed{g_0 = \sum_{n\neq p}\frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}\,\phi_n}$$

(elle convient par le même argument de coefficients que Q15). Le vecteur $\phi_p$ est solution de l'équation homogène associée, ce qui explique la non-unicité.

**Cas $\langle h,\phi_p\rangle\neq0$.** L'équation au rang $p$ est contradictoire :

$$\boxed{S \text{ n'a pas de solution}}$$

## Bilan

- **Partie A** : Fubini sur le triangle pour la dualité $\langle V(f),g\rangle = \langle f,V^*(g)\rangle$ (Q1) ; $V^*V$ symétrique défini positif, valeurs propres strictement positives (Q2) ; régularité des vecteurs propres via $(V^*V(u))'' = -u$ et conditions $y(\pi/2)=0$, $y'(0)=0$ (Q3) ; spectre $\frac{1}{(2n+1)^2}$ et vecteurs propres $\cos((2n+1)x)$ (Q4).
- **Partie B** : Weierstrass probabiliste — $S_n\sim\mathcal{B}(n,x)$, $\mathbb{E}[S_n]=nx$, $\operatorname{Var}(S_n)=nx(1-x)$ (Q5) ; Bienaymé-Tchebychev + $x(1-x)\le\frac14$ (Q6) ; continuité uniforme (Heine) $\Rightarrow$ convergence uniforme des polynômes de Bernstein (Q7).
- **Partie C** : $(\alpha_n c_n)$ base hilbertienne de $G$ avec $\alpha_0 = \frac{1}{\sqrt{\pi}}$, $\alpha_n = \sqrt{\frac{2}{\pi}}$ (Q9) ; Parseval $\Rightarrow$ $\lVert f-P_{F_n}(f)\rVert_G\to0$ (Q10) ; identité du noyau $\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_n\frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$ (Q11) ; $V^*V(f)(x) = \sum_n a_n(f)\cos((2n+1)x)$ avec $a_n(f) = \frac{4}{\pi(2n+1)^2}\int_0^{\pi/2}f(t)\cos((2n+1)t)\,dt$ (Q12).
- **Partie D** : équivalence $g$ solution de $S$ $\iff$ $g = \lambda V^*V(g)+V^*V(h)$ (Q14) ; méthode des coefficients sur la base propre $(\phi_n)$ ; si $\lambda\neq(2p+1)^2$ : solution unique, convergence normale, $g = \sum_n\frac{\langle h,\phi_n\rangle}{(2n+1)^2-\lambda}\phi_n$ (Q15) ; si $\lambda = (2p+1)^2$ : condition de compatibilité $\langle h,\phi_p\rangle = 0$ — infinité de solutions si elle est satisfaite, aucune sinon (Q16).
- **Pré-requis à revoir** : Fubini et intégration par parties, projection orthogonale et Parseval, Bienaymé-Tchebychev et continuité uniforme, convergence normale des séries de fonctions et théorème de Dirichlet, équations différentielles linéaires du second ordre à coefficients constants.
