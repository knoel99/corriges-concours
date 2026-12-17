# Mines-Ponts MP — Maths 1 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Première épreuve de mathématiques du concours Mines-Ponts, filière MP, session 2015 (durée 3 heures, calculatrice et tout dispositif électronique interdits). Le sujet est un **problème unique en quatre parties et 16 questions**, intitulé « Opérateur de Volterra et équations différentielles » : on y étudie l'endomorphisme $V(f)(x) = \int_0^x f(t)\,dt$ sur $E = C^0([0,\pi/2],\mathbb{R})$ muni de $\langle f,g\rangle = \int_0^{\pi/2} f(t)g(t)\,dt$, puis on s'en sert pour résoudre une équation de Sturm-Liouville.

**Découpage et notions mobilisées** :

- **Partie A — Opérateur de Volterra (Q1–Q4)** : dualité $\langle V(f),g\rangle = \langle f,V^*(g)\rangle$ par Fubini (Q1) ; $V^*\circ V$ symétrique défini positif (Q2) ; les vecteurs propres sont $C^2$ et vérifient $y''+\frac{1}{\lambda}y = 0$, $y(\pi/2)=0$, $y'(0)=0$ (Q3), d'où le spectre $\lambda_n = \frac{1}{(2n+1)^2}$ et les vecteurs propres $\cos((2n+1)x)$ (Q4). Notions : produit scalaire, Fubini, endomorphismes symétriques, équations différentielles linéaires du second ordre.
- **Partie B — Weierstrass (Q5–Q7)** : preuve probabiliste du théorème d'approximation de Weierstrass sur $[0,1]$ via les polynômes de Bernstein $B_n(f)(x) = \mathbb{E}[f(S_n/n)]$ avec $S_n\sim\mathcal{B}(n,x)$ : loi binomiale, espérance et variance (Q5), inégalité de Bienaymé-Tchebychev (Q6), continuité uniforme de Heine (Q7). Notions : variables aléatoires, Bienaymé-Tchebychev, continuité uniforme.
- **Partie C — Série trigonométrique (Q8–Q12)** : la famille $(\alpha_n c_n)$ de $G = C^0([0,\pi])$ est orthonormée et totale (Q8–Q10, Weierstrass + changement de variable $u = \cos t$) ; coordonnées de $P_{F_n}(g_x)$ et identité du noyau $\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_n \frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$ (Q11, théorème de Dirichlet) ; développement $V^*\circ V(f)(x) = \textstyle\sum_n a_n(f)\cos((2n+1)x)$ (Q12). Notions : séries de Fourier, Parseval, convergence normale, Dirichlet.
- **Partie D — Sturm-Liouville (Q13–Q16)** : la base propre $(\phi_n)$ avec $\phi_n(t) = \frac{2}{\pi}\cos((2n+1)t)$ diagonalise $V^*\circ V$ (Q13) ; équivalence $g$ solution de $S$ $\iff$ $g = \lambda V^*V(g)+V^*V(h)$ et formules sur les coefficients (Q14) ; résolution par série normalement convergente quand $\lambda\neq(2p+1)^2$ (Q15) ; résonance $\lambda = (2p+1)^2$ : condition de compatibilité $\langle h,\phi_p\rangle = 0$ (Q16). Notions : séries de fonctions, bases hilbertiennes, équations différentielles avec conditions aux limites.

**Difficulté et gestion du temps** : 3 h pour 16 questions, soit environ 11 minutes par question ; le sujet enchaîne des questions courtes (Q1, Q2, Q5, Q6, Q8, Q13 sont du cours direct) et des questions de réflexion plus longues (Q4, Q7, Q9, Q11, Q14–Q16). **Questions abordables à ne pas laisser passer** : Q1–Q2 (dualité de Volterra), Q5–Q6 (loi binomiale, Bienaymé-Tchebychev), Q8 (linéarisation des puissances de cosinus), Q13 (symétrie + Q4). En cas de blocage en partie D, bien rédiger Q13 et l'équivalence de Q14, qui rapportent beaucoup.

**Limite de la source** : sujet lu en entier dans `data/sources/annales/mines-ponts_mp_maths-1_2015/sujet.txt` (extraction texte, 5 pages) ; aucune figure, mais des artefacts OCR sur les fractions et symboles grecs, interprétés dans la revue — aucune question ne dépend d'une image illisible.

## Partie A — Opérateur de Volterra

Cette partie établit la dualité entre $V$ et $V^*$, puis diagonalise $V^*\circ V$ « à la main » via une équation différentielle. **Rappel de cours** : Fubini pour les fonctions continues sur un compact ; si $u$ est continue, $V(u)$ est $C^1$ de dérivée $u$ (théorème fondamental de l'analyse) ; un endomorphisme symétrique d'un espace préhilbertien a ses valeurs propres réelles, et s'il est défini positif elles sont strictement positives.

### Q1
> [!INDICATION]
> $\langle V(f),g\rangle$ est une intégrale double de $f(t)g(x)$ sur le triangle $0\le t\le x\le \pi/2$ : penser à échanger l'ordre d'intégration (Fubini).

> [!INDICATION]
> Sur le triangle, après échange, $t$ varie de $0$ à $\pi/2$ et $x$ de $t$ à $\pi/2$ : faire apparaître $V^*(g)(t)$.

#### Solution
Soit $f,g\in E$. Par Fubini appliqué à la fonction continue $(t,x)\mapsto f(t)g(x)$ sur le triangle $0\le t\le x\le \pi/2$ :

$$\langle V(f),g\rangle = \int_0^{\pi/2}\left(\int_0^x f(t)\,dt\right)g(x)\,dx = \int_0^{\pi/2} f(t)\left(\int_t^{\pi/2} g(x)\,dx\right)dt$$

$$\boxed{\langle V(f),g\rangle = \int_0^{\pi/2} f(t)\,V^*(g)(t)\,dt = \langle f,V^*(g)\rangle}$$

(Remarque : l'indication de l'énoncé — $V(f)$ et $-V^*(f)$ sont des primitives de $f$ — fournit une autre preuve par intégration par parties pour les fonctions $C^1$, conclue par densité dans $E$ ; Fubini évite cet argument de densité.)

> [!METHODE]
> Pour les opérateurs intégraux à noyau triangulaire ($\int_0^x$ ou $\int_x^{\pi/2}$), le réflexe est Fubini sur le triangle, qui échange $V$ et $V^*$ et fait apparaître la symétrie.

### Q2
> [!INDICATION]
> Pour la symétrie : appliquer Q1 deux fois en échangeant les rôles, avec $u = V(f)$, pour obtenir $\langle V^*V(f),g\rangle = \langle V(f),V(g)\rangle$.

> [!INDICATION]
> Pour le caractère défini positif : évaluer $\langle V^*V(f),f\rangle$ et se demander quand $V(f) = 0$ (dériver).

#### Solution
**Symétrie.** D'après Q1, pour tous $u,g\in E$ : $\langle V^*(u),g\rangle = \langle g,V^*(u)\rangle = \langle V(g),u\rangle = \langle u,V(g)\rangle$. Avec $u = V(f)$ :

$$\langle V^*\circ V(f),g\rangle = \langle V(f),V(g)\rangle = \langle V(g),V(f)\rangle = \langle f,V^*\circ V(g)\rangle$$

**Caractère défini positif.** Pour $f\in E$ :

$$\langle V^*\circ V(f),f\rangle = \langle V(f),V(f)\rangle = \lVert V(f)\rVert^2 \ge 0$$

avec égalité si et seulement si $V(f) = 0$ dans $E$, c'est-à-dire $f = (V(f))' = 0$. Donc $\langle V^*V(f),f\rangle > 0$ pour tout $f\neq 0$ : $V^*\circ V$ est symétrique défini positif.

**Signe des valeurs propres.** Si $V^*V(f_\lambda) = \lambda f_\lambda$ avec $f_\lambda\neq 0$ :

$$\lambda\lVert f_\lambda\rVert^2 = \langle V^*V(f_\lambda),f_\lambda\rangle > 0$$

donc

$$\boxed{\lambda > 0}$$

> [!PIEGE]
> Ne pas invoquer un « théorème spectral » en dimension infinie : ici, seule compte la définition d'une valeur propre, et l'argument $\lambda\lVert f_\lambda\rVert^2 = \langle V^*V(f_\lambda),f_\lambda\rangle$ suffit.

### Q3
> [!INDICATION]
> Quelle est la régularité de $V^*V(u)$ quand $u$ est seulement continue ? Dériver deux fois la formule explicite.

> [!INDICATION]
> Écrire $f_\lambda = \frac{1}{\lambda}V^*V(f_\lambda)$, en déduire la classe $C^2$, puis dériver deux fois. Les conditions aux limites viennent des valeurs en $0$ et $\pi/2$ de $V^*V(f)$ et de sa dérivée.

#### Solution
Soit $\lambda$ une valeur propre de $V^*\circ V$ et $f_\lambda\neq 0$ un vecteur propre associé. Pour tout $u\in E$, $V(u)$ est $C^1$ et $(V(u))' = u$ ; donc $V^*V(u)(x) = \int_x^{\pi/2} V(u)(t)\,dt$ est $C^2$, avec $(V^*V(u))' = -V(u)$ et $(V^*V(u))'' = -u$.

Comme $f_\lambda = \frac{1}{\lambda}V^*V(f_\lambda)$, $f_\lambda$ est de classe $C^2$ et, en dérivant deux fois $V^*V(f_\lambda) = \lambda f_\lambda$ :

$$\lambda f_\lambda'' = (V^*V(f_\lambda))'' = -f_\lambda$$

c'est-à-dire

$$\boxed{f_\lambda'' + \frac{1}{\lambda}f_\lambda = 0}$$

Conditions aux limites : $V^*V(f)(\pi/2) = 0$ donne $\lambda f_\lambda(\pi/2) = 0$, donc $y(\pi/2) = 0$ ; et $(V^*V(f))'(0) = -V(f)(0) = 0$ donne $\lambda f_\lambda'(0) = 0$, donc $y'(0) = 0$.

> [!METHODE]
> Retenir les formules de dérivation : $(V(u))' = u$, $(V^*V(u))' = -V(u)$, $(V^*V(u))'' = -u$ — elles resservent en Q3, Q11, Q12 et Q14.

### Q4
> [!INDICATION]
> Résoudre l'équation harmonique $y''+\frac{1}{\lambda}y = 0$ ($\lambda > 0$ d'après Q2) : poser $\omega = 1/\sqrt{\lambda}$ et discuter la solution générale $A\cos(\omega x) + B\sin(\omega x)$.

> [!INDICATION]
> $y'(0)=0$ tue le sinus ; $y(\pi/2)=0$ impose $\cos(\omega\pi/2) = 0$, soit $\omega = 2n+1$. Vérifier la réciproque en calculant $V^*V$ de $\cos((2n+1)x)$.

#### Solution
On résout $y'' + \frac{1}{\lambda}y = 0$ avec $y(\pi/2) = 0$, $y'(0) = 0$, sachant $\lambda > 0$. En posant $\omega = \frac{1}{\sqrt{\lambda}} > 0$, la solution générale est $y(x) = A\cos(\omega x) + B\sin(\omega x)$. La condition $y'(0) = B\omega = 0$ donne $B = 0$ ; puis $y(\pi/2) = A\cos\left(\frac{\omega\pi}{2}\right) = 0$.

Une solution non nulle existe si et seulement si $\cos\left(\frac{\omega\pi}{2}\right) = 0$, c'est-à-dire $\frac{\omega\pi}{2} = \frac{\pi}{2} + n\pi$ avec $n\in\mathbb{Z}$, soit $\omega = 2n+1$ ; comme $\omega > 0$, on a $n\in\mathbb{N}$. Ainsi $\lambda = \frac{1}{\omega^2}$.

Réciproquement, pour $n\in\mathbb{N}$, posons $f_n(x) = \cos((2n+1)x)$ : alors $V(f_n)(x) = \frac{\sin((2n+1)x)}{2n+1}$ et

$$V^*\circ V(f_n)(x) = \int_x^{\pi/2}\frac{\sin((2n+1)t)}{2n+1}\,dt = \frac{\cos((2n+1)x)}{(2n+1)^2} = \frac{1}{(2n+1)^2}f_n(x)$$

$$\boxed{\lambda \text{ est valeur propre de } V^*\circ V \iff \exists n\in\mathbb{N},\ \lambda = \frac{1}{(2n+1)^2}}$$

$$\boxed{\text{Le sous-espace propre associé est } \operatorname{Vect}\bigl(x\mapsto\cos((2n+1)x)\bigr)}$$

> [!PIEGE]
> Attention au sens de la fraction : l'équation est $y'' + \frac{1}{\lambda}y = 0$, donc $\lambda = \frac{1}{(2n+1)^2}$ et non $(2n+1)^2$ (ce sera confirmé par Q13).

#### Compléments de cours — Partie A (Volterra, spectre, équation différentielle)

**Volterra et dualité.** $V(f)(x) = \int_0^x f$ et $V^*(f)(x) = \int_x^{\pi/2} f$ sont adjoints l'un de l'autre pour le produit scalaire $L^2$ (Q1, par Fubini). Conséquences : $V^*\circ V$ est symétrique positif, et même défini positif car $V(f) = 0 \Rightarrow f = 0$ (Q2).

**Régularité par l'équation intégrale.** Si $u$ est continue, $V^*V(u)$ est $C^2$ avec $(V^*V(u))'' = -u$, $(V^*V(u))'(\pi/2)$... plus précisément $(V^*V(u))'(0) = 0$ et $V^*V(u)(\pi/2) = 0$. C'est ce qui transforme le problème spectral en problème différentiel avec conditions aux limites (Q3).

**Équations différentielles linéaires du second ordre à coefficients constants.** $y'' + \omega^2 y = 0$ a pour solution générale $A\cos(\omega x) + B\sin(\omega x)$. Avec $y'(0) = 0$ et $y(\pi/2) = 0$, les fréquences propres sont $\omega = 2n+1$ (Q4).

## Partie B — Théorème d'approximation de Weierstrass

Cette partie prouve Weierstrass sur $[0,1]$ de façon probabiliste, via les polynômes de Bernstein. **Rappel de cours** : somme de Bernoulli indépendantes = loi binomiale ; $\mathbb{E}[X] = x$ et $\operatorname{Var}(X) = x(1-x)$ pour $X\sim\mathcal{B}(x)$ ; inégalité de Bienaymé-Tchebychev $\mathbb{P}(|Y-\mathbb{E}Y|\ge\alpha)\le\frac{\operatorname{Var}(Y)}{\alpha^2}$ ; une fonction continue sur un segment y est uniformément continue (Heine).

### Q5
> [!INDICATION]
> La somme de $n$ Bernoulli indépendantes de même paramètre $x$ suit la loi binomiale $\mathcal{B}(n,x)$ (à citer sans démonstration, comme demandé).

> [!INDICATION]
> Espérance : linéarité. Variance : indépendance (les variances s'ajoutent) et $\operatorname{Var}(X_i) = x(1-x)$ car $X_i^2 = X_i$.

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
> [!INDICATION]
> $Z_n = S_n/n$ prend la valeur $k/n$ avec probabilité $\binom{n}{k}x^k(1-x)^{n-k}$ : écrire la probabilité de l'événement $|Z_n - x|\ge\alpha$ comme une somme.

> [!INDICATION]
> Appliquer Bienaymé-Tchebychev à $Z_n$ (espérance $x$, variance $\frac{x(1-x)}{n}$ d'après Q5), puis majorer $x(1-x)$ par $\frac14$ sur $[0,1]$.

#### Solution
$Z_n = S_n/n$ prend les valeurs $k/n$ avec probabilité $\binom{n}{k}x^k(1-x)^{n-k}$, donc

$$\mathbb{P}\left(\left|\frac{S_n}{n}-x\right|\ge\alpha\right) = \sum_{0\le k\le n,\ |k/n-x|\ge\alpha}\binom{n}{k}x^k(1-x)^{n-k}$$

L'inégalité de Bienaymé-Tchebychev appliquée à $Z_n$, qui vérifie $\mathbb{E}[Z_n] = x$ et $\operatorname{Var}(Z_n) = \frac{x(1-x)}{n}$ (Q5), donne :

$$\mathbb{P}\left(\left|\frac{S_n}{n}-x\right|\ge\alpha\right) \le \frac{x(1-x)}{n\alpha^2}$$

Or $x(1-x)\le \frac14$ sur $[0,1]$ (maximum atteint en $x = \frac12$), d'où

$$\boxed{\sum_{0\le k\le n,\ |k/n-x|\ge\alpha}\binom{n}{k}x^k(1-x)^{n-k} \le \frac{1}{4n\alpha^2}}$$

### Q7
> [!INDICATION]
> Pour l'identité : écrire $f(x) = f(x)\sum_k \binom{n}{k}x^k(1-x)^{n-k}$ (somme du binôme de Newton) et regrouper.

> [!INDICATION]
> Pour la convergence uniforme : couper la somme en $|k/n - x| < \alpha$ et $\ge\alpha$ ; utiliser Heine ($f$ uniformément continue sur $[0,1]$) sur le premier morceau, Q6 sur le second.

#### Solution
**Identité.** Comme $\sum_{k=0}^n\binom{n}{k}x^k(1-x)^{n-k} = (x + 1-x)^n = 1$ :

$$B_n(f)(x) - f(x) = \sum_{k=0}^n \binom{n}{k}x^k(1-x)^{n-k}\left(f\left(\frac{k}{n}\right) - f(x)\right)$$

**Convergence uniforme.** Soit $\varepsilon > 0$. $f$ étant continue sur le segment $[0,1]$, elle y est uniformément continue (théorème de Heine) : il existe $\alpha > 0$ tel que $|u-v|\le\alpha \Rightarrow |f(u)-f(v)|\le \frac{\varepsilon}{2}$. Posons $M = \sup_{[0,1]}|f|$. Pour $x\in[0,1]$, on coupe la somme selon que $|k/n - x| < \alpha$ ou non, en notant $p_k = \binom{n}{k}x^k(1-x)^{n-k}$ :

$$|B_n(f)(x)-f(x)| \le \frac{\varepsilon}{2}\sum_{|k/n-x|<\alpha}p_k + 2M\sum_{|k/n-x|\ge\alpha}p_k$$

La première somme est $\le 1$ ; la seconde est majorée par $\frac{1}{4n\alpha^2}$ d'après Q6. Donc

$$|B_n(f)(x)-f(x)| \le \frac{\varepsilon}{2} + \frac{M}{2n\alpha^2}$$

Le membre de droite est $\le \varepsilon$ dès que $n\ge \frac{M}{\varepsilon\alpha^2}$, indépendamment de $x\in[0,1]$ :

$$\boxed{B_n(f) \xrightarrow[n\to\infty]{} f \text{ uniformément sur } [0,1]}$$

> [!METHODE]
> Schéma classique « Bernstein = Weierstrass » : identité exacte, puis découpage petit écart (continuité uniforme) / grand écart (Bienaymé-Tchebychev). Le point crucial est que la majoration de Q6 ne dépend pas de $x$, d'où le caractère uniforme.

> [!PIEGE]
> Ne pas oublier que la convergence uniforme (et non seulement simple) est demandée : c'est l'uniformité en $x$ de la borne $\frac{1}{4n\alpha^2}$ qui la fournit.

#### Compléments de cours — Partie B (probabilités et Weierstrass)

**Loi binomiale.** $S_n = X_1+\dots+X_n$ avec $X_i$ i.i.d. $\mathcal{B}(x)$ suit $\mathcal{B}(n,x)$ : $\mathbb{P}(S_n=k) = \binom{n}{k}x^k(1-x)^{n-k}$ ; $\mathbb{E}[S_n] = nx$, $\operatorname{Var}(S_n) = nx(1-x)$ (Q5).

**Bienaymé-Tchebychev.** Pour toute variable aléatoire $Y$ avec espérance et variance : $\mathbb{P}(|Y-\mathbb{E}Y|\ge\alpha)\le\frac{\operatorname{Var}(Y)}{\alpha^2}$. Appliquée à $Z_n = S_n/n$ : $\operatorname{Var}(Z_n) = \frac{x(1-x)}{n}\le\frac{1}{4n}$, d'où la borne uniforme de Q6.

**Polynômes de Bernstein.** $B_n(f)(x) = \mathbb{E}[f(S_n/n)] = \sum_k\binom{n}{k}x^k(1-x)^{n-k}f(k/n)$ est un polynôme en $x$ de degré $\le n$. L'identité de Q7 plus le découpage continuité uniforme / Bienaymé-Tchebychev donnent $B_n(f)\to f$ uniformément sur $[0,1]$ : c'est le théorème de Weierstrass sur $[0,1]$. L'énoncé admet le passage à un segment quelconque $[a,b]$ par changement affine de variable.

**Heine.** Toute fonction continue sur un segment (compact) y est uniformément continue : c'est ce qui fournit le $\alpha$ commun à tous les $x$.

## Partie C — Développement de $V^*\circ V(f)$ en série trigonométrique

Cette partie construit une base hilbertienne de cosinus sur $[0,\pi]$ et en déduit le développement du noyau de Volterra. **Rappel de cours** : orthonormalisation d'une famille orthogonale ; base hilbertienne = famille orthonormée totale, équivalent à Parseval ; série de Fourier d'une fonction $C^1$ par morceaux et théorème de Dirichlet ; convergence normale (critère de Weierstrass).

### Q8
> [!INDICATION]
> Montrer par récurrence que $\cos^k(t)\in F_k$, en utilisant la formule de linéarisation $2\cos a\cos b = \cos(a+b) + \cos(a-b)$.

#### Solution
Montrons par récurrence sur $k$ que $\cos^k(t)\in F_k$. C'est vrai au rang $k=0$ ($c_0 = 1$). Si $\cos^k t = \sum_{j=0}^k b_j\cos(jt)$, alors, via $2\cos t\cos(jt) = \cos((j+1)t) + \cos((j-1)t)$ (avec $\cos(-t) = \cos t$) :

$$\cos^{k+1}t = \cos t\cos^k t = \sum_{j=0}^k \frac{b_j}{2}\bigl(\cos((j+1)t) + \cos((j-1)t)\bigr)\in F_{k+1}$$

Si $p(X) = \sum_{k=0}^n a_k X^k$ est un polynôme de degré $n$, alors $p(\cos t) = \sum_{k=0}^n a_k\cos^k t$, somme de fonctions de $F_k\subset F_n$ :

$$\boxed{t\mapsto p(\cos t)\in F_n}$$

### Q9
> [!INDICATION]
> Calculer $\langle c_n,c_m\rangle_G$ avec $2\cos(nt)\cos(mt) = \cos((n-m)t)+\cos((n+m)t)$ : la famille $(c_n)$ est orthogonale, il suffit de la normaliser.

> [!INDICATION]
> Pour la totalité : si $f$ est orthogonale à tous les $c_n$, elle l'est à tous les $p(\cos t)$ (Q8) ; poser $h(u) = f(\arccos u)$ sur $[-1,1]$ et utiliser Weierstrass sur $[-1,1]$.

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

> [!METHODE]
> Totalité d'une base de cosinus sur $[0,\pi]$ : le changement de variable $u = \cos t$ (bijection décroissante de $[0,\pi]$ sur $[-1,1]$) ramène Weierstrass sur $[-1,1]$ au cas de $[0,\pi]$. C'est le ressort de Q9 et de la totalité de $(\phi_n)$ en Q14.

### Q10
> [!INDICATION]
> $P_{F_n}(f) = \sum_{k\le n}\langle f,e_k\rangle e_k$ avec $e_k = \alpha_k c_k$ ; utiliser Parseval (famille totale, Q9) et Pythagore pour exprimer $\lVert f-P_{F_n}(f)\rVert^2$ comme une queue de série convergente.

> [!INDICATION]
> Si de plus $P_{F_n}(f)\to g$ uniformément, passer à la limite dans $L^2$ (convergence uniforme sur un segment $\Rightarrow$ convergence $L^2$) et conclure par unicité de la limite, puis continuité.

#### Solution
Posons $e_n = \alpha_n c_n$. La famille $(e_n)$ étant orthonormée totale, l'égalité de Parseval $\lVert f\rVert_G^2 = \sum_{n\ge0}\langle f,e_n\rangle_G^2$ est vraie pour tout $f\in G$. La projection orthogonale sur $F_n$ est $P_{F_n}(f) = \sum_{k=0}^n\langle f,e_k\rangle_G e_k$, et le théorème de Pythagore donne

$$\lVert f - P_{F_n}(f)\rVert_G^2 = \lVert f\rVert_G^2 - \sum_{k=0}^n\langle f,e_k\rangle_G^2 = \sum_{k>n}\langle f,e_k\rangle_G^2$$

qui est la queue d'une série convergente, donc

$$\boxed{\lVert f - P_{F_n}(f)\rVert_G \xrightarrow[n\to\infty]{} 0}$$

Si de plus $P_{F_n}(f)\to g$ uniformément sur $[0,\pi]$, alors $P_{F_n}(f)\to g$ aussi dans $L^2$, car $\int_0^\pi|P_{F_n}(f)-g|^2\le\pi\lVert P_{F_n}(f)-g\rVert_\infty^2\to0$. Or $P_{F_n}(f)\to f$ dans $L^2$ d'après ce qui précède ; par unicité de la limite dans $L^2$, $g = f$ presque partout, et comme $f$ et $g$ sont continues :

$$\boxed{g = f \text{ sur } [0,\pi]}$$

### Q11
> [!INDICATION]
> La coordonnée de $P_{F_n}(g_x)$ sur $c_k$ est $\frac{\langle g_x,c_k\rangle_G}{\langle c_k,c_k\rangle_G}$. Commencer par utiliser l'antisymétrie $g_x(\pi-t) = -g_x(t)$ pour voir que seuls les $c_k$ impairs ont un coefficient non nul.

> [!INDICATION]
> Pour $k = 2m+1$ : couper $\int_0^{\pi/2}\max(x,t)\cos(kt)\,dt$ en $\int_0^x + \int_x^{\pi/2}$ et intégrer par parties (primitive de $t\cos(\omega t)$). Utiliser $\sin(\omega\pi/2) = (-1)^m$ et $\cos(\omega\pi/2) = 0$.

> [!INDICATION]
> Pour l'identité : faire tendre $n\to\infty$ avec le théorème de Dirichlet ($g_x$ est $C^1$ par morceaux), et reconnaître la série en créneau $\sum_m \frac{(-1)^m}{2m+1}\cos((2m+1)t) = \frac{\pi}{4}$ sur $[0,\pi/2[$.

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

La fonction en créneau égale à $\frac{\pi}{4}$ sur $[0,\pi/2[$ et $-\frac{\pi}{4}$ sur $]\pi/2,\pi]$ a pour coefficients de Fourier impairs $\frac{(-1)^m}{2m+1}$ (même calcul que ci-dessus avec $x$ remplacé par une constante), donc $\sum_{m\ge0}\frac{(-1)^m}{2m+1}\cos((2m+1)t) = \frac{\pi}{4}$ sur $[0,\pi/2[$. En reportant :

$$\boxed{\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_{m=0}^\infty\frac{\cos((2m+1)x)\cos((2m+1)t)}{(2m+1)^2}\qquad(t\in[0,\pi/2])}$$

> [!PIEGE]
> Le membre de gauche de l'identité est $\frac{\pi}{2}-\max(x,t)$ et non $-\max(x,t)$ : la série en créneau contribue $-\frac{\pi}{2}$ sur $[0,\pi/2[$. On peut le vérifier en $x=t=0$ : $\frac{4}{\pi}\sum\frac{1}{(2n+1)^2} = \frac{4}{\pi}\cdot\frac{\pi^2}{8} = \frac{\pi}{2}$.

### Q12
> [!INDICATION]
> Partir de $V^*V(f)(x) = \int_x^{\pi/2}\int_0^s f(t)\,dt\,ds$ et échanger les intégrations (Fubini) pour faire apparaître $\int_{\max(x,t)}^{\pi/2}ds = \frac{\pi}{2}-\max(x,t)$.

> [!INDICATION]
> Substituer l'identité de Q11 dans le noyau, justifier l'intégration terme à terme (convergence normale uniforme en $x$), et lire les coefficients $a_n(f)$.

#### Solution
Pour $f\in E$ et $x\in[0,\pi/2]$, Fubini sur la région $x\le s\le\pi/2$, $0\le t\le s$ :

$$V^*\circ V(f)(x) = \int_x^{\pi/2}\left(\int_0^s f(t)\,dt\right)ds = \int_0^{\pi/2}\left(\int_{\max(x,t)}^{\pi/2}ds\right)f(t)\,dt$$

$$\boxed{V^*\circ V(f)(x) = \int_0^{\pi/2}\left(\frac{\pi}{2}-\max(x,t)\right)f(t)\,dt}$$

D'après Q11, pour $t\in[0,\pi/2]$ le noyau vaut $\frac{4}{\pi}\sum_{n\ge0}\frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$, série normalement convergente en $t$ (critère de Weierstrass avec $M_n = \frac{1}{(2n+1)^2}$), uniformément en $x$ : on intègre terme à terme,

$$V^*\circ V(f)(x) = \sum_{n=0}^\infty a_n(f)\cos((2n+1)x)$$

avec

$$\boxed{a_n(f) = \frac{4}{\pi(2n+1)^2}\int_0^{\pi/2}f(t)\cos((2n+1)t)\,dt}$$

> [!METHODE]
> Le noyau de Volterra $K(x,t) = \frac{\pi}{2}-\max(x,t)$ sur $[0,\pi/2]^2$ est exactement le noyau de Green de $-y''$ avec les conditions $y'(0)=0$, $y(\pi/2)=0$ : son développement en cosinus impairs (Q11) diagonalise $V^*\circ V$ (Q13).

#### Compléments de cours — Partie C (bases de cosinus, séries de Fourier, Dirichlet)

**Base de cosinus sur $[0,\pi]$.** La famille $(c_n)$, $c_n(t) = \cos(nt)$, est orthogonale dans $G$ ; normalisée, $\alpha_0 = \frac{1}{\sqrt{\pi}}$, $\alpha_n = \sqrt{\frac{2}{\pi}}$ pour $n\ge1$ (Q9). Elle est totale grâce à Weierstrass via $u = \cos t$ (Q8–Q9). Conséquence (Q10) : Parseval, et $\lVert f-P_{F_n}(f)\rVert_G\to0$ ; si la convergence est uniforme, la limite est $f$.

**Série de Fourier et Dirichlet.** Si $u$ est $C^1$ par morceaux sur $[0,\pi]$, sa série de Fourier en cosinus converge en tout point de continuité vers $u(t)$ (théorème de Dirichlet) — utilisé en Q11 pour $g_x$. La série en créneau $\sum_{m\ge0}\frac{(-1)^m}{2m+1}\cos((2m+1)t)$ vaut $\frac{\pi}{4}$ sur $[0,\pi/2[$ et $-\frac{\pi}{4}$ sur $]\pi/2,\pi]$.

**Convergence normale.** $\sum u_n$ converge normalement si $\sum\lVert u_n\rVert_\infty<+\infty$ ; dans un espace de Banach, la somme est continue et on peut intégrer/dériver terme à terme sous les hypothèses usuelles (Q12, Q15).

**Noyau de Volterra.** $V^*V(f)(x) = \int_0^{\pi/2}(\frac{\pi}{2}-\max(x,t))f(t)\,dt$ (Q12) et $\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_n\frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$ (Q11).

## Partie D — Équations différentielles du type Sturm-Liouville

Cette partie résout $S$ : $y''+\lambda y + h = 0$, $y(\pi/2)=0$, $y'(0)=0$, en projetant sur la base propre $(\phi_n)$. **Rappel de cours** : $(\phi_n)$ orthonormée dans $E$ ; inégalité de Bessel et Parseval ; Cauchy-Schwarz pour les séries ; convergence normale dans $(E,\lVert\cdot\rVert_\infty)$ (espace de Banach).

### Q13
> [!INDICATION]
> Vérifier d'abord que $(\phi_n)$ est orthonormée dans $E$ (intégrales de cosinus impairs sur $[0,\pi/2]$).

> [!INDICATION]
> $\phi_n$ est proportionnelle au vecteur propre de Q4 : utiliser la symétrie de $V^*\circ V$ (Q2) pour écrire $\langle V^*V(f),\phi_n\rangle = \langle f, V^*V(\phi_n)\rangle$.

#### Solution
La famille $(\phi_n)$ est orthonormée dans $E$ :

$$\langle\phi_n,\phi_m\rangle = \frac{4}{\pi^2}\int_0^{\pi/2}\cos((2n+1)t)\cos((2m+1)t)\,dt = \delta_{n,m}$$

(car l'intégrale vaut $\frac{\pi}{4}$ si $n=m$, et $0$ sinon : les fréquences $2n\pm2m$ sont paires). D'après Q4, $\phi_n = \frac{2}{\pi}f_n$ est vecteur propre de $V^*\circ V$ pour la valeur propre $\frac{1}{(2n+1)^2}$ :

$$V^*\circ V(\phi_n) = \frac{1}{(2n+1)^2}\phi_n$$

Par symétrie de $V^*\circ V$ (Q2) :

$$\boxed{\langle V^*\circ V(f),\phi_n\rangle = \langle f,V^*\circ V(\phi_n)\rangle = \frac{1}{(2n+1)^2}\langle f,\phi_n\rangle}$$

### Q14
> [!INDICATION]
> Sens direct : si $g$ résout $S$, calculer $V^*V(g'')$ grâce à $g'(0)=0$ et $g(\pi/2)=0$ (cela vaut $-g$), puis utiliser $g'' = -\lambda g - h$.

> [!INDICATION]
> Sens réciproque : si $g = \lambda V^*V(g)+V^*V(h)$, dériver deux fois (formules de la partie A) pour retrouver l'équation et les conditions aux limites.

> [!INDICATION]
> Pour les coefficients : passer au produit scalaire avec $\phi_n$ et utiliser Q13. Pour la série : la famille $(\phi_n)$ est totale (prolongement antisymétrique + Q9), donc $g = \sum\langle g,\phi_n\rangle\phi_n$.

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

> [!METHODE]
> L'équivalence « $g$ solution de $S$ $\iff$ $g = \lambda V^*V(g)+V^*V(h)$ » transforme un problème différentiel en une équation intégrale linéaire, que l'on résout coefficient par coefficient sur la base propre — c'est la méthode de Fourier pour Sturm-Liouville.

### Q15
> [!INDICATION]
> Minorer $|(2n+1)^2-\lambda|$ par $\frac12(2n+1)^2$ pour $n$ grand (hypothèse $\lambda\neq(2p+1)^2$), puis majorer $\lVert\phi_n\rVert_\infty = \frac{2}{\pi}$.

> [!INDICATION]
> Conclure la convergence normale avec Cauchy-Schwarz + Bessel : $\sum\frac{|\langle h,\phi_n\rangle|}{(2n+1)^2}<+\infty$. La somme $g$ est alors continue (Banach $(E,\lVert\cdot\rVert_\infty)$).

> [!INDICATION]
> Montrer que $g$ convient en vérifiant que $g-\lambda V^*V(g)-V^*V(h)$ a tous ses coefficients de Fourier nuls (Q13), puis utiliser la totalité de $(\phi_n)$ et Q14.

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

> [!PIEGE]
> $E$ muni de la norme $L^2$ n'est pas complet : c'est pourquoi on travaille avec la convergence normale pour la norme infinie (Banach), qui donne en plus la continuité de la somme. Ne pas oublier non plus que $\lambda$ peut être négatif, auquel cas le dénominateur ne s'annule de toute façon pas.

### Q16
> [!INDICATION]
> Repartir des équations sur les coefficients de Q14 et regarder le rang $n = p$ où $\lambda = (2p+1)^2$ : le coefficient $\left(1-\frac{\lambda}{(2n+1)^2}\right)$ s'annule.

> [!INDICATION]
> Si $\langle h,\phi_p\rangle = 0$, le rang $p$ n'impose rien : il reste un paramètre libre $c = \langle g,\phi_p\rangle$. Justifier la convergence normale de la série restante (minorer $|(2n+1)^2-(2p+1)^2|$ pour $n\neq p$).

> [!INDICATION]
> Si $\langle h,\phi_p\rangle\neq0$, le rang $p$ donne une équation $0 = \text{non nul}$ : conclure.

#### Solution
On a $\lambda = (2p+1)^2$. D'après Q14, les coefficients d'une solution $g$ vérifient, au rang $n = p$ :

$$0\cdot\langle g,\phi_p\rangle = \frac{1}{(2p+1)^2}\langle h,\phi_p\rangle$$

**Cas $\langle h,\phi_p\rangle = 0$.** L'équation au rang $p$ n'impose aucune contrainte sur $\langle g,\phi_p\rangle$, et les autres coefficients sont fixés : $\langle g,\phi_n\rangle = \frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}$ pour $n\neq p$. Les solutions sont donc

$$g = \sum_{n\neq p}\frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}\,\phi_n + c\,\phi_p,\qquad c\in\mathbb{R}$$

(la série converge normalement dans $(E,\lVert\cdot\rVert_\infty)$ : pour $n\neq p$, $|(2n+1)^2-(2p+1)^2| = 2|n-p|(2n+2p+2)\ge 4(n+p+1)$ et $\sum_n\frac{|\langle h,\phi_n\rangle|}{n+p+1}<+\infty$ par Cauchy-Schwarz et Bessel). Il y a **une infinité de solutions**, paramétrées par $c$ ; l'une d'entre elles :

$$\boxed{g_0 = \sum_{n\neq p}\frac{\langle h,\phi_n\rangle}{(2n+1)^2-(2p+1)^2}\,\phi_n}$$

(elle convient par le même argument de coefficients que Q15). Le vecteur $\phi_p$ est solution de l'équation homogène associée ($h = 0$), ce qui explique la non-unicité.

**Cas $\langle h,\phi_p\rangle\neq0$.** L'équation au rang $p$ est contradictoire :

$$\boxed{S \text{ n'a pas de solution}}$$

> [!METHODE]
> Phénomène de résonance : quand $\lambda$ est valeur propre de l'opérateur homogène ($\lambda = (2p+1)^2$), l'équation avec second membre n'a des solutions que si le second membre est orthogonal au vecteur propre correspondant (condition de compatibilité de Fredholm), et alors la solution n'est pas unique.

#### Compléments de cours — Partie D (Sturm-Liouville, méthode de Fourier)

**Base propre de $V^*\circ V$.** $(\phi_n)$ avec $\phi_n(t) = \frac{2}{\pi}\cos((2n+1)t)$ est orthonormée et totale dans $E$, et $V^*V(\phi_n) = \frac{1}{(2n+1)^2}\phi_n$ (Q4, Q13). C'est la diagonalisation de l'opérateur de Volterra composé.

**Équation intégrale équivalente.** $g$ résout $S$ si et seulement si $g = \lambda V^*V(g) + V^*V(h)$ (Q14) : le terme $V^*V(g'')$ se calcule grâce aux conditions aux limites $g'(0)=0$, $g(\pi/2)=0$.

**Résolution par coefficients.** Sur la base $(\phi_n)$, l'équation devient $\left(1-\frac{\lambda}{(2n+1)^2}\right)\langle g,\phi_n\rangle = \frac{1}{(2n+1)^2}\langle h,\phi_n\rangle$. Hors résonance ($\lambda\neq(2p+1)^2$), $\langle g,\phi_n\rangle = \frac{\langle h,\phi_n\rangle}{(2n+1)^2-\lambda}$ et la série est normalement convergente (Q15) : solution unique. En résonance ($\lambda = (2p+1)^2$), condition de compatibilité $\langle h,\phi_p\rangle = 0$, infinité de solutions (paramètre libre $\langle g,\phi_p\rangle$) ou aucune (Q16).

## Bilan

**Méthodes à retenir** :

- **Partie A** : Fubini sur le triangle pour la dualité de Volterra (Q1) ; $V^*V$ symétrique défini positif, valeurs propres $>0$ (Q2) ; $(V^*V(u))'' = -u$, $(V^*V(u))'(0) = 0$, $V^*V(u)(\pi/2) = 0$ (Q3) ; spectre $\frac{1}{(2n+1)^2}$, vecteurs propres $\cos((2n+1)x)$ (Q4).
- **Partie B** : Weierstrass probabiliste — loi binomiale, Bienaymé-Tchebychev, $x(1-x)\le\frac14$, continuité uniforme (Heine) $\Rightarrow$ $B_n(f)\to f$ uniformément (Q5–Q7).
- **Partie C** : base de cosinus $(\alpha_n c_n)$ de $G$ (Q9), Parseval et $\lVert f-P_{F_n}(f)\rVert_G\to0$ (Q10), identité du noyau $\frac{\pi}{2}-\max(x,t) = \frac{4}{\pi}\sum_n\frac{\cos((2n+1)x)\cos((2n+1)t)}{(2n+1)^2}$ (Q11), développement $V^*V(f)(x) = \sum_n a_n(f)\cos((2n+1)x)$ (Q12).
- **Partie D** : équivalence $g$ solution de $S$ $\iff$ $g = \lambda V^*V(g)+V^*V(h)$ (Q14) ; méthode des coefficients sur $(\phi_n)$ ; hors résonance : solution unique par série normalement convergente (Q15) ; en résonance $\lambda = (2p+1)^2$ : condition de compatibilité $\langle h,\phi_p\rangle = 0$, infinité de solutions ou aucune (Q16).

**Pré-requis à revoir** : Fubini et théorème fondamental de l'analyse, projection orthogonale et Parseval, loi binomiale et Bienaymé-Tchebychev, continuité uniforme (Heine), convergence normale des séries de fonctions et théorème de Dirichlet, équations différentielles linéaires du second ordre à coefficients constants et conditions aux limites.

**Questions classiques transposables** : Q1–Q2 (adjoint d'un opérateur intégral à noyau triangulaire), Q4 (problème spectral $\leftrightarrow$ équation différentielle à conditions aux limites), Q6–Q7 (preuve probabiliste de Weierstrass), Q9–Q10 (base hilbertienne de cosinus, Parseval), Q11 (développement en série du noyau de Green), Q14–Q16 (Sturm-Liouville par méthode de Fourier, condition de compatibilité en résonance).

**Limites** : le sujet ne comporte aucune figure ; les seuls points de vigilance sont les artefacts OCR de l'extraction texte (fractions, symboles grecs), interprétés de façon cohérente avec le contexte mathématique et listés dans la revue.
