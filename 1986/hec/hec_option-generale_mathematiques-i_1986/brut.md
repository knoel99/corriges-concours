# HEC Option générale — Mathématiques I 1986 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb59b3cd2296d39e799e34670a1d6e2093b83142#diff-3e90294a4950b39f43acd975c6ec469c19c6efff289186f7ef8a48a331a02118) |

## Présentation du sujet

Épreuve de Mathématiques I du concours d'admission HEC, option générale, session 1986 (4 pages, sans document ni calculatrice). Le sujet étudie la fonction réciproque $g$ de $f(t) = t^3 + t$ sous trois angles :

- **Partie I — Étude de g** : variations, dérivabilité, développement limité en 0, comportement asymptotique en $+\infty$, allure graphique, et une primitive $G$ de $g$ ;
- **Partie II — Approximation rationnelle de g** : sur $[0,+\infty[$, méthode de Newton appliquée à l'équation $t^3 + t = x$, c'est-à-dire la suite $u_{n+1}(x) = \frac{2u_n(x)^3 + x}{3u_n(x)^2 + 1}$ avec $u_0(x) = x$ ; étude de la stabilité, de la convergence et de la vitesse (linéaire puis quadratique) ;
- **Partie III — Approximation polynomiale par moindres carrés** : produit scalaire discret sur $E_n$ associé à des nœuds $x_0,\dots,x_n$ de $[0,a]$, base de Lagrange orthonormée, interpolation $P_g$, puis projection orthogonale $H_g$ de $P_g$ sur $E_p$ ($p < n$) et équations normales.

Notions mobilisées : fonction réciproque et théorème d'inversion, développements limités, équivalents, intégration par substitution, méthode de Newton et accroissements finis, produit scalaire et projection orthogonale en dimension finie, interpolation polynomiale.

L'épreuve comporte 26 questions (I.1(a) à III.2(e)), numérotées Q1 à Q26 ci-dessous.

## Partie I — Étude de g

### Q1
#### Solution
**(I.1.a)** On a $f'(t) = 3t^2 + 1 > 0$ pour tout réel $t$ : $f$ est continue et strictement croissante sur $\mathbb{R}$, avec $\lim_{-\infty} f = -\infty$ et $\lim_{+\infty} f = +\infty$. C'est donc une bijection de $\mathbb{R}$ sur $\mathbb{R}$, qui admet une fonction réciproque $g$. Par définition, pour tout réel $x$ :

$$g(x)^3 + g(x) = x$$

De plus $f(-t) = -t^3 - t = -f(t)$ : si $y = g(x)$, alors $f(-y) = -x$, donc $g(-x) = -y = -g(x)$. **La fonction $g$ est impaire.** Si $x < y$ et si l'on avait $g(x) \geq g(y)$, la croissance de $f$ donnerait $x = f(g(x)) \geq f(g(y)) = y$, contradiction : donc $g(x) < g(y)$. **La fonction $g$ est strictement croissante.**

### Q2
#### Solution
**(I.1.b)** $f$ est de classe $C^\infty$ et $f'(t) = 3t^2 + 1 \neq 0$ : par le théorème de la fonction réciproque (version $C^1$, puis $C^\infty$ par récurrence), $g$ est dérivable sur $\mathbb{R}$ (et de classe $C^\infty$), avec :

$$g'(x) = \frac{1}{f'(g(x))} = \frac{1}{3g(x)^2 + 1}$$

**Sans calcul** : $g$ étant impaire, $g'$ est paire, car $g'(-x) = \frac{1}{3g(-x)^2+1} = g'(x)$. Sur $[0,+\infty[$, $g$ est croissante et $g(0) = 0$, donc $g(x)^2$ est croissante, donc $g'(x) = \frac{1}{3g(x)^2+1}$ y est **décroissante** (par parité, $g'$ est croissante sur $]-\infty,0]$), avec un maximum en 0 : $g'(0) = 1$. En particulier $g'(x) > 0$ sur $\mathbb{R}$.

### Q3
#### Solution
**(I.2.a)** Puisque $f$ est $C^\infty$ au voisinage de 0 avec $f'(0) = 1 \neq 0$, sa réciproque $g$ est $C^\infty$ au voisinage de 0 : elle admet donc un développement limité à tout ordre en 0. Cherchons ce DL à l'ordre 3 sous la forme $g(x) = a_1 x + a_2 x^2 + a_3 x^3 + o(x^3)$. En substituant dans $g(x)^3 + g(x) = x$ :

$$x = a_1 x + a_2 x^2 + (a_3 + a_1^3)\,x^3 + o(x^3)$$

Par identification : $a_1 = 1$, $a_2 = 0$, puis $a_3 + 1 = 0$. D'où :

$$\boxed{g(x) = x - x^3 + o(x^3)}$$

### Q4
#### Solution
**(I.2.b)** $f$ étant une bijection croissante avec $f(t) \to +\infty$ quand $t \to +\infty$, on a $g(x) \to +\infty$ quand $x \to +\infty$. De $g(x)^3 + g(x) = x$ :

$$\frac{g(x)^3}{x} = \frac{g(x)^3}{g(x)^3 + g(x)} = \frac{1}{1 + \frac{1}{g(x)^2}} \xrightarrow[x \to +\infty]{} 1$$

Donc $g(x)^3 \sim x$ au voisinage de $+\infty$, soit :

$$\boxed{g(x) \sim x^{1/3} \quad (x \to +\infty)}$$

### Q5
#### Solution
**(I.2.c)** On écrit $g(x) = x^{1/3}\,(1 + h(x))$. D'après Q4, $h(x) \to 0$ quand $x \to +\infty$. En substituant dans $g(x)^3 + g(x) = x$ et en divisant par $x > 0$ :

$$(1 + h)^3 + x^{-2/3}(1 + h) = 1$$

La relation satisfaite par $h$ s'en déduit :

$$\boxed{h\,\bigl(3 + 3h + h^2\bigr) = -(1 + h)\,x^{-2/3}}$$

Multiplions par $x^{2/3}$ : $x^{2/3} h\,(3 + 3h + h^2) = -(1+h)$. Quand $x \to +\infty$, $h \to 0$, donc $3 + 3h + h^2 \to 3$ et $1 + h \to 1$, d'où :

$$\boxed{\lim_{x \to +\infty} x^{2/3} h(x) = -\frac{1}{3}}$$

### Q6
#### Solution
**(I.2.d)** Allure de la représentation graphique de $g$ : $g$ est impaire, strictement croissante, passe par l'origine avec la tangente $y = x$ puisque $g'(0) = 1$. D'après Q2, $g'$ est décroissante sur $[0,+\infty[$ : la courbe est **concave sur $]0,+\infty[$** et, par imparité, convexe sur $]-\infty,0[$ (point d'inflexion en 0, cohérent avec $g(x) = x - x^3 + o(x^3)$). Au voisinage de $+\infty$, la courbe est équivalente à $y = x^{1/3}$ (Q4), par valeurs inférieures à terme puisque $x^{2/3}h(x) \to -\frac{1}{3} < 0$ (Q5).

```text
  y
  |            ___ y = x^(1/3)
  |        ___/   .... courbe de g (concave, sous x^(1/3))
  |      _/  _/
  |    _/  _/  y = x (tangente en 0)
  |  _/ _/
  |/_/
  +-------------------- x
```

### Q7
#### Solution
**(I.3.a)** Par le changement de variable $u = t^3 + t$, c'est-à-dire $t = g(u)$ et $\mathrm{d}u = (3t^2 + 1)\,\mathrm{d}t$ :

$$G(x) = \int_0^x g(u)\,\mathrm{d}u = \int_0^{g(x)} t\,(3t^2 + 1)\,\mathrm{d}t = \frac{3}{4}g(x)^4 + \frac{1}{2}g(x)^2$$

$$\boxed{G(x) = \frac{3}{4}\,g(x)^4 + \frac{1}{2}\,g(x)^2}$$

### Q8
#### Solution
**(I.3.b)** On a $G'(x) = g(x)$. Comme $g(x) < 0$ sur $]-\infty,0[$ et $g(x) > 0$ sur $]0,+\infty[$, $G$ est **décroissante sur $]-\infty,0]$ et croissante sur $[0,+\infty[$**, avec un minimum en 0 : $G(0) = 0$. $g$ étant impaire, $G$ est paire : $G(-x) = G(x)$.

Au voisinage de 0, avec $g(x) = x - x^3 + o(x^3)$ (Q3) dans l'expression de Q7 :

$$G(x) = \frac{1}{2}x^2 - \frac{1}{4}x^4 + o(x^4)$$

donc $G(x) \sim \dfrac{x^2}{2}$ en 0 (demi-parabole de sommet l'origine, tangente horizontale).

Au voisinage de $+\infty$ : $g(u) \sim u^{1/3}$ (Q4), et les fonctions sont positives, donc par intégration des équivalents :

$$G(x) \sim \int_0^x u^{1/3}\,\mathrm{d}u = \frac{3}{4}x^{4/3}$$

$$\boxed{G(x) \sim \frac{3}{4}\,x^{4/3} \quad (x \to +\infty)}$$

## Partie II — Approximation rationnelle de g

Dans cette partie, on fixe $x \in [0,+\infty[$. On note $\varphi(t) = \dfrac{2t^3 + x}{3t^2 + 1}$ et $u_{n+1}(x) = \varphi(u_n(x))$ avec $u_0(x) = x$.

### Q9
#### Solution
**(II.1)** La tangente à la courbe $C$ au point d'abscisse $t$ a pour équation $y = f(t) + f'(t)(X - t) = t^3 + t + (3t^2 + 1)(X - t)$. Son intersection avec la droite $D_x : y = x$ a pour abscisse $X$ vérifiant :

$$x = t^3 + t + (3t^2 + 1)(X - t)$$

$$X = t + \frac{x - t^3 - t}{3t^2 + 1} = \frac{t(3t^2+1) + x - t^3 - t}{3t^2 + 1} = \frac{2t^3 + x}{3t^2 + 1}$$

$$\boxed{\text{L'abscisse cherchée est } \frac{2t^3 + x}{3t^2 + 1}}$$

### Q10
#### Solution
**(II.2.a)** Calculons $t - \varphi(t)$ :

$$t - \varphi(t) = \frac{t(3t^2+1) - 2t^3 - x}{3t^2+1} = \frac{t^3 + t - x}{3t^2+1}$$

Comme $f(t) = t^3 + t$ est strictement croissante et $f(g(x)) = x$, le signe de $t^3 + t - x$ est celui de $t - g(x)$. Pour $t \geq 0$ :

$$\boxed{t - \varphi(t) \geq 0 \iff t \geq g(x)}$$

### Q11
#### Solution
**(II.2.b)** En dérivant le quotient :

$$\varphi'(t) = \frac{6t^2(3t^2+1) - 6t(2t^3 + x)}{(3t^2+1)^2} = \frac{6t\,(t^3 + t - x)}{(3t^2+1)^2}$$

$$\boxed{\varphi'(t) = \frac{6t\,(t^3+t-x)}{(3t^2+1)^2}}$$

Pour $t \geq 0$, le signe de $\varphi'(t)$ est celui de $t^3 + t - x$, donc celui de $t - g(x)$ : en particulier $\varphi'(t) \geq 0$ sur $[g(x), x]$.

### Q12
#### Solution
**(II.2.c)** Soit $t \in [g(x), x]$. D'après Q11, $\varphi' \geq 0$ sur cet intervalle, donc $\varphi$ y est croissante. De plus $\varphi(g(x)) = g(x)$, car $2g(x)^3 + x = 2g(x)^3 + g(x)^3 + g(x) = g(x)(3g(x)^2 + 1)$. On en déduit :

$$g(x) = \varphi(g(x)) \leq \varphi(t) \leq \varphi(x) \leq x$$

la dernière inégalité venant de $x - \varphi(x) = \dfrac{x^3}{3x^2+1} \geq 0$ (Q10). **L'intervalle $[g(x), x]$ est donc stable par $\varphi$.**

Pour $t \in [g(x), x]$ : $t \geq g(x)$ donne $t^3 + t - x \geq 0$, et $t \leq x$ donne $t^3 + t - x \leq t^3$ (encadrement du sujet, valable pour tout $x \geq 0$). Alors, d'après Q11 :

$$0 \leq \varphi'(t) = \frac{6t(t^3+t-x)}{(3t^2+1)^2} \leq \frac{6t^4}{(3t^2+1)^2}$$

Or $\dfrac{6t^4}{(3t^2+1)^2} \leq \dfrac{2}{3}$ équivaut à $18t^4 \leq 2(3t^2+1)^2 = 18t^4 + 12t^2 + 2$, toujours vrai. Finalement :

$$\boxed{0 \leq \varphi'(t) \leq \frac{2}{3} \quad \text{pour tout } t \in [g(x), x]}$$

### Q13
#### Solution
**(II.3.a)** Montrons par récurrence que $u_n(x) \in [g(x), x]$ et $u_{n+1}(x) \leq u_n(x)$. Initialisation : $u_0(x) = x \in [g(x), x]$ car $g(x) \geq 0$ et $g(x) = x - g(x)^3 \leq x$. Hérédité : si $u_n(x) \in [g(x), x]$, la stabilité (Q12) donne $u_{n+1}(x) = \varphi(u_n(x)) \in [g(x), x]$, et Q10 donne $u_{n+1}(x) \leq u_n(x)$ puisque $u_n(x) \geq g(x)$.

La suite $(u_n(x))$ est donc décroissante et minorée par $g(x)$ : elle converge vers une limite $\ell \in [g(x), x]$. Par continuité de $\varphi$, $\ell = \varphi(\ell)$, c'est-à-dire $\ell^3 + \ell = x$, dont l'unique solution est $\ell = g(x)$. Conclusion :

Pour tout $n$, $u_n(x) \in [g(x), x]$ et la suite $(u_n(x))$ est décroissante, donc :

$$\boxed{\lim_{n \to \infty} u_n(x) = g(x)}$$

### Q14
#### Solution
**(II.3.b)** On a $\varphi(g(x)) = g(x)$ et $\varphi$ est dérivable. Par le théorème des accroissements finis appliqué entre $g(x)$ et $u_n(x)$, il existe $\xi_n \in [g(x), u_n(x)]$ tel que :

$$u_{n+1}(x) - g(x) = \varphi(u_n(x)) - \varphi(g(x)) = \varphi'(\xi_n)\,(u_n(x) - g(x))$$

Comme $\xi_n \in [g(x), x]$, Q12 donne $0 \leq \varphi'(\xi_n) \leq \frac{2}{3}$, d'où :

$$\boxed{0 \leq u_{n+1}(x) - g(x) \leq \frac{2}{3}\,\bigl(u_n(x) - g(x)\bigr)}$$

### Q15
#### Solution
**(II.3.c)** Posons $\beta_n = \sup_{x \in [0,a]} \bigl(u_n(x) - g(x)\bigr)$ (positif d'après Q13). Pour $n = 0$ : $u_0(x) - g(x) = x - g(x) \leq x \leq a$ car $g(x) \geq 0$ sur $[0,a]$, donc $\beta_0 \leq a$. Si $\beta_n \leq (2/3)^n a$, alors pour tout $x \in [0,a]$, d'après Q14 :

$$u_{n+1}(x) - g(x) \leq \frac{2}{3}\bigl(u_n(x) - g(x)\bigr) \leq \frac{2}{3}\,\beta_n \leq \left(\frac{2}{3}\right)^{n+1} a$$

donc $\beta_{n+1} \leq (2/3)^{n+1} a$. Par récurrence :

$$\boxed{\beta_n \leq \left(\frac{2}{3}\right)^n a \quad \text{pour tout } n \in \mathbb{N}}$$

### Q16
#### Solution
**(II.3.d)** Notons $g = g(x)$. En utilisant $x = g^3 + g$ :

$$\varphi(t) - g = \frac{2t^3 + x - g(3t^2+1)}{3t^2+1} = \frac{2t^3 - 3gt^2 + g^3}{3t^2+1}$$

Or $2t^3 - 3gt^2 + g^3 = (t-g)^2(2t+g)$ (développement immédiat). D'où l'identité exacte :

$$\boxed{\varphi(t) - g(x) = \frac{(t - g(x))^2\,(2t + g(x))}{3t^2 + 1}}$$

Pour $t \in [g(x), x]$, on a $g(x) \leq t$, donc $2t + g(x) \leq 3t$. Étudions $t \mapsto \dfrac{2t+g(x)}{3t^2+1}$ (hint du sujet) : sa dérivée est $\dfrac{2 - 6t^2 - 6g(x)t}{(3t^2+1)^2}$, et en tout cas $\dfrac{2t+g(x)}{3t^2+1} \leq \dfrac{3t}{3t^2+1}$. Or $\dfrac{3t}{3t^2+1} \leq \dfrac{\sqrt{3}}{2}$ car cela équivaut à $(\sqrt{3}\,t - 1)^2 \geq 0$ ; le maximum $\frac{\sqrt{3}}{2}$ est atteint en $t = \frac{1}{\sqrt{3}}$. On en déduit, puisque $\varphi(t) - g(x) \geq 0$ :

$$\boxed{0 \leq \varphi(t) - g(x) \leq \frac{\sqrt{3}}{2}\,(t - g(x))^2 \quad \text{pour tout } t \in [g(x), x]}$$

### Q17
#### Solution
**(II.3.e)** Pour $x = 1$ : $u_0(1) = 1$, puis $u_1(1) = \dfrac{2 + 1}{3 + 1} = \dfrac{3}{4}$, et :

$$u_2(1) = \frac{2\left(\frac{3}{4}\right)^3 + 1}{3\left(\frac{3}{4}\right)^2 + 1} = \frac{\frac{27}{32} + 1}{\frac{27}{16} + 1} = \frac{\frac{59}{32}}{\frac{43}{16}} = \frac{59}{86}$$

$$\boxed{u_2(1) = \frac{59}{86} \approx 0{,}6860}$$

Par ailleurs $g(1)$ est l'unique solution de $t^3 + t = 1$, soit $g(1) \approx 0{,}6823$. L'erreur commise vaut $|u_2(1) - g(1)| \approx 3{,}7 \times 10^{-3}$. **Sans calculatrice, la précision se démontre par Q16** : $0{,}68^3 + 0{,}68 < 1 < 0{,}69^3 + 0{,}69$ donne $0{,}68 < g(1) < 0{,}69$, donc $u_1(1) - g(1) < 0{,}07$, et par Q16 avec $t = u_1(1)$, $0 \leq u_2(1) - g(1) \leq \frac{\sqrt{3}}{2}(0{,}07)^2 < 4{,}3 \times 10^{-3}$. **En deux itérations, $u_2(1) = 59/86$ fournit donc une valeur approchée de $g(1)$ à mieux que $4{,}3 \times 10^{-3}$ près** — précision remarquable, cohérente avec la convergence quadratique mise en évidence en Q16.

## Partie III — Approximation polynomiale de g par la méthode des moindres carrés

### Q18
#### Solution
**(III.1.a)** L'application $(P,Q) \mapsto \sum_{k=0}^n P(x_k)Q(x_k)$ est bilinéaire et symétrique. Positivité : $(P|P) = \sum_{k=0}^n P(x_k)^2 \geq 0$. Caractère défini : si $(P|P) = 0$, alors $P(x_k) = 0$ pour $k = 0,\dots,n$ ; les $x_k$ étant $n+1$ réels distincts et $\deg P \leq n$, le polynôme $P$ possède $n+1$ racines, donc $P = 0$. **C'est un produit scalaire sur $E_n$.**

### Q19
#### Solution
**(III.1.b)** Le polynôme de Lagrange $L_i(X) = \prod_{j \neq i} \dfrac{X - x_j}{x_i - x_j}$ répond à la question : $L_i \in E_n$, $L_i(x_i) = 1$ et $L_i(x_j) = 0$ pour $j \neq i$. Unicité : si $L$ et $L'$ conviennent, $L - L'$ est de degré $\leq n$ et s'annule en les $n+1$ points distincts $x_0,\dots,x_n$, donc $L - L' = 0$.

### Q20
#### Solution
**(III.1.c)** Pour tous $i, j$ : $(L_i | L_j) = \sum_{k=0}^n L_i(x_k)L_j(x_k) = \delta_{ij}$, car $L_i(x_k) = \delta_{ik}$. La famille $B = (L_0, L_1, \dots, L_n)$ est orthonormée ; elle comporte $n+1 = \dim E_n$ vecteurs, c'est donc une **base orthonormée** de $E_n$.

### Q21
#### Solution
**(III.1.d)** Existence et unicité : même argument d'interpolation qu'en Q19 (degré $\leq n$, valeurs imposées en $n+1$ points distincts). Explicitement, le polynôme $P_g = \sum_{i=0}^n g(x_i)\,L_i$ interpole $g$ en tous les $x_i$, donc par unicité c'est l'élément cherché. Ses composantes dans la base orthonormée $B$ sont les produits scalaires $(P_g | L_i)$ :

$$(P_g | L_i) = \sum_{k=0}^n P_g(x_k)L_i(x_k) = P_g(x_i) = g(x_i)$$

$$\boxed{P_g = \sum_{i=0}^n g(x_i)\, L_i}$$

$$\boxed{(P_g \mid L_i) = g(x_i)}$$

### Q22
#### Solution
**(III.2.a)** Par définition de $P_g$, $P_g(x_k) = g(x_k)$ pour tout $k$, donc :

$$N(A) = \sum_{k=0}^n \bigl(g(x_k) - A(x_k)\bigr)^2 = \sum_{k=0}^n \bigl(P_g(x_k) - A(x_k)\bigr)^2 = (P_g - A \mid P_g - A)$$

$$\boxed{N(A) = \|P_g - A\|^2}$$

où $\|\cdot\|$ est la norme euclidienne associée au produit scalaire de $E_n$.

### Q23
#### Solution
**(III.2.b)** On a $N(A) = \|P_g - A\|^2$ avec $A \in E_p$, et $E_p$ est un sous-espace vectoriel de $E_n$ (car $p < n$). La distance de $P_g$ à $E_p$ admet un unique minimiseur, la **projection orthogonale** $H_g$ de $P_g$ sur $E_p$ (théorème de projection sur un sous-espace vectoriel en dimension finie). Ainsi il existe un unique $H_g \in E_p$ tel que $N(H_g) \leq N(A)$ pour tout $A \in E_p$.

### Q24
#### Solution
**(III.2.c)** $H_g$ est la projection orthogonale de $P_g$ sur $E_p$ si et seulement si le résidu $P_g - H_g$ est orthogonal à $E_p$, c'est-à-dire $(P_g - H_g \mid A) = 0$ pour tout $A \in E_p$. La famille $(X^i)_{0 \leq i \leq p}$ engendrant $E_p$, cela équivaut à :

$$\boxed{(H_g \mid X^i) = (P_g \mid X^i) \quad \text{pour tout } 0 \leq i \leq p}$$

### Q25
#### Solution
**(III.2.d)** Écrivons $H_g = \sum_{j=0}^p \lambda_j X^j$. Les relations de Q24 donnent, pour $0 \leq i \leq p$ :

$$
\sum_{j=0}^p \lambda_j\,(X^j \mid X^i) = (P_g \mid X^i)
$$

avec $(X^j \mid X^i) = \sum_{k=0}^n x_k^{i+j}$ et $(P_g \mid X^i) = \sum_{k=0}^n g(x_k)\,x_k^i$. Le système linéaire s'écrit matriciellement (sommes sur $k = 0$ à $n$) :

$$
\begin{pmatrix}
\sum_k x_k^{0} & \sum_k x_k^{1} & \cdots & \sum_k x_k^{p} \\
\sum_k x_k^{1} & \sum_k x_k^{2} & \cdots & \sum_k x_k^{p+1} \\
\vdots & \vdots & & \vdots \\
\sum_k x_k^{p} & \sum_k x_k^{p+1} & \cdots & \sum_k x_k^{2p}
\end{pmatrix}
\begin{pmatrix} \lambda_0 \\ \lambda_1 \\ \vdots \\ \lambda_p \end{pmatrix}
=
\begin{pmatrix}
\sum_k g(x_k)\,x_k^{0} \\
\sum_k g(x_k)\,x_k^{1} \\
\vdots \\
\sum_k g(x_k)\,x_k^{p}
\end{pmatrix}
$$

C'est un système de $p+1$ équations à $p+1$ inconnues. Sa matrice est la matrice de Gram de la famille $(1, X, \dots, X^p)$, libre dans $E_n$ ; pour un produit scalaire défini, une matrice de Gram est inversible. **Le système admet donc une unique solution $(\lambda_0, \lambda_1, \dots, \lambda_p)$** (la question écrit $(\lambda_1, \dots, \lambda_p)$ ; la somme de Q25 commence à $j = 0$).

### Q26
#### Solution
**(III.2.e)** Les étapes d'un algorithme de calcul de $H_g$ :

1. **Choix des données** : fixer $a > 0$, un entier $n \geq 1$, des nœuds distincts $x_0, x_1, \dots, x_n$ dans $[0,a]$, et $p < n$.
2. **Calcul approché des $g(x_k)$ par la partie II** : pour chaque nœud $x_k$, itérer $u_0 = x_k$, $u_{m+1} = \dfrac{2u_m^3 + x_k}{3u_m^2 + 1}$. La suite est décroissante, minorée par $g(x_k)$, et converge vers $g(x_k)$ (Q13 ; la stabilité de $[g(x_k), x_k]$ par $\varphi$ vaut pour tout $x_k \geq 0$). Pour tout $x_k \geq 0$, l'erreur est majorée par $(2/3)^m x_k$ (Q15 avec $a = x_k$), et l'identité quadratique de Q16 accélère la convergence au voisinage de la racine. On retient une valeur approchée $\hat g_k \approx g(x_k)$ à la précision voulue.
3. **Assemblage des équations normales** (Q25) : calculer $M_{ij} = \sum_{k=0}^n x_k^{i+j}$ et $b_i = \sum_{k=0}^n \hat g_k\,x_k^i$ pour $0 \leq i, j \leq p$.
4. **Résolution** du système $M\lambda = b$ : $M$ est symétrique définie positive, on peut utiliser la méthode de Cholesky ou le pivot de Gauss ; on obtient $(\lambda_0, \dots, \lambda_p)$.
5. **Résultat** : $H_g(X) = \sum_{j=0}^p \lambda_j X^j$ est l'unique élément de $E_p$ minimisant $\sum_{k=0}^n (g(x_k) - A(x_k))^2$ sur $A \in E_p$ (avec les $\hat g_k$ du point 2, on obtient une approximation de $H_g$).

## Bilan

- **Partie I** : pour $f(t) = t^3 + t$, la réciproque $g$ est impaire, strictement croissante, $C^\infty$, avec $g'(x) = \frac{1}{3g(x)^2+1}$ (paire, maximale en 0 où elle vaut 1, décroissante sur $[0,+\infty[$) ; $g(x) = x - x^3 + o(x^3)$ en 0 ; $g(x) \sim x^{1/3}$ en $+\infty$, et avec $g = x^{1/3}(1+h)$, $\lim x^{2/3}h = -1/3$ ; primitive $G(x) = \frac{3}{4}g(x)^4 + \frac{1}{2}g(x)^2$, paire, minimale en 0, avec $G(x) = \frac{x^2}{2} - \frac{x^4}{4} + o(x^4)$ en 0 et $G(x) \sim \frac{3}{4}x^{4/3}$ en $+\infty$.
- **Partie II** : méthode de Newton pour $t^3 + t = x$ : $\varphi(t) = \frac{2t^3+x}{3t^2+1}$, $t - \varphi(t) = \frac{t^3+t-x}{3t^2+1}$, $\varphi'(t) = \frac{6t(t^3+t-x)}{(3t^2+1)^2}$ ; pour $x \geq 0$ et $t \in [g(x),x]$ : stabilité, $0 \leq \varphi' \leq \frac{2}{3}$ ; $u_n(x)$ décroît vers $g(x)$ avec $0 \leq u_{n+1} - g \leq \frac{2}{3}(u_n - g)$ et $\beta_n \leq (2/3)^n a$ ; identité quadratique $\varphi(t) - g = \frac{(t-g)^2(2t+g)}{3t^2+1} \leq \frac{\sqrt{3}}{2}(t-g)^2$ ; $u_2(1) = 59/86 \approx 0{,}686$ contre $g(1) \approx 0{,}682$.
- **Partie III** : produit scalaire discret $(P|Q) = \sum_k P(x_k)Q(x_k)$ sur $E_n$ ; base de Lagrange orthonormée $B = (L_0,\dots,L_n)$ ; interpolateur $P_g = \sum_i g(x_i)L_i$ ; $N(A) = \|P_g - A\|^2$ ; $H_g$ = projection orthogonale de $P_g$ sur $E_p$, caractérisée par $(H_g|X^i) = (P_g|X^i)$ pour $0 \leq i \leq p$ ; équations normales $M\lambda = b$ avec $M_{ij} = \sum_k x_k^{i+j}$, $b_i = \sum_k g(x_k)x_k^i$ (matrice de Gram inversible) ; algorithme final = valeurs de $g$ approchées par Newton (partie II) puis résolution du système.
