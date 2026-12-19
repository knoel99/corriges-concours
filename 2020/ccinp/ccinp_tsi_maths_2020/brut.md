# CCINP TSI — Maths 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 19/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5062c38c12950250d4fb604581be002aa181d06d#diff-fbdc900d788fb79b9fb989d18b496c9d87f9bf90bf6d15d8fcdfd313ef19f89d) |

## Présentation du sujet

Épreuve de 4 heures sans calculatrice, composée de trois problèmes indépendants.

- **Problème 1** : produit scalaire $\phi(f,g) = \frac{1}{2\pi}\int_0^{2\pi} f(t)g(t)\,\mathrm{d}t$ sur l'espace $E$ des fonctions $C^1$ et $2\pi$-périodiques ; lien entre projection orthogonale sur $\operatorname{Vect}(x \mapsto \cos(kx))$ et coefficients de Fourier ; série de Fourier de $f(x) = |\sin(2x)|$ et somme d'une série numérique.
- **Problème 2** : endomorphisme $f$ d'un espace vectoriel de dimension finie vérifiant $f^2 = \frac{1}{2}(f + \mathrm{Id})$ : inverse, décomposition $E = \ker(f - \mathrm{Id}) \oplus \ker(f + \frac{1}{2}\mathrm{Id})$, puissances $f^n = a_n f + b_n\,\mathrm{Id}$, limites de $(a_n)$ et $(b_n)$.
- **Problème 3** : intégrales gaussiennes $I_n = \int_{-\infty}^{+\infty} t^n e^{-t^2}\,\mathrm{d}t$ ; étude de $F(x,y) = \frac{1}{\sqrt{\pi}}\int_{-\infty}^{+\infty}(t-x)^2(t-y)^2 e^{-t^2}\,\mathrm{d}t$ (points critiques, extremum local) ; dérivation sous le signe somme de $S(x) = \int_0^{+\infty}\sin(xt)e^{-t^2}\,\mathrm{d}t$ et équation différentielle.

Notions mobilisées : produit scalaire et projection orthogonale, séries de Fourier (théorème de Dirichlet), réduction des endomorphismes, noyaux et images, intégration par parties, comparaisons de fonctions, formule de Taylor avec reste intégral, dérivabilité d'une intégrale à paramètre établie à la main, équation différentielle linéaire du premier ordre.

## Problème 1 — Produit scalaire et série de Fourier de $|\sin(2x)|$

### Q1

#### Solution

Les fonctions $f_k : x \mapsto \cos(kx)$ et $g_k : x \mapsto \sin(kx)$ sont de classe $C^1$ sur $\mathbb{R}$ et $2\pi$-périodiques, donc appartiennent à $E$. Par définition, $C_k = \operatorname{Vect}(f_k)$ et $S_k = \operatorname{Vect}(g_k)$ sont des sous-espaces vectoriels de $E$.

Pour tout $k \in \mathbb{N}$, $f_k(0) = 1 \neq 0$ : la famille $(f_k)$ est libre et $\dim C_k = 1$.

La fonction $g_0$ est nulle, donc $S_0 = \{0\}$ et $\dim S_0 = 0$. Pour $k \geq 1$, $g_k\left(\frac{\pi}{2k}\right) = 1 \neq 0$, donc $\dim S_k = 1$.

### Q2

#### Solution

La bilinéarité de $\phi$ vient de la linéarité de l'intégrale, et la symétrie de la commutativité du produit $f(t)g(t) = g(t)f(t)$.

Positivité : $\phi(f,f) = \frac{1}{2\pi}\int_0^{2\pi} f(t)^2\,\mathrm{d}t \geq 0$.

Si $\phi(f,f) = 0$, la fonction continue et positive $t \mapsto f(t)^2$ a une intégrale nulle sur $[0,2\pi]$, donc elle est nulle sur $[0,2\pi]$ ; par $2\pi$-périodicité, $f = 0$ sur $\mathbb{R}$. Ainsi $\phi$ est un produit scalaire sur $E$.

### Q3

#### Solution

$$\|f_k\|^2 = \phi(f_k, f_k) = \frac{1}{2\pi}\int_0^{2\pi} \cos^2(kt)\,\mathrm{d}t.$$

Pour $k \geq 1$, $\cos^2(kt) = \frac{1 + \cos(2kt)}{2}$ et $\int_0^{2\pi}\cos(2kt)\,\mathrm{d}t = 0$, donc $\|f_k\|^2 = \frac{1}{2}$ et $\|f_k\| = \frac{1}{\sqrt{2}}$.

Pour $k = 0$, $f_0 = 1$ et $\|f_0\| = 1$.

Une base orthonormée de $C_k$ est $\left(x \mapsto \sqrt{2}\cos(kx)\right)$ pour $k \geq 1$, et $(x \mapsto 1)$ pour $k = 0$.

### Q4

#### Solution

Si $e_k$ est le vecteur de la base orthonormée de $C_k$ (Q3), la projection orthogonale de $f$ sur $C_k$ est $p_{C_k}(f) = \phi(f, e_k)\,e_k$.

Pour $k \geq 1$ :

$$p_{C_k}(f)(x) = 2\phi(f, f_k)\cos(kx) = \frac{1}{\pi}\left(\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t\right)\cos(kx).$$

Pour $k = 0$ : $p_{C_0}(f) = \frac{1}{2\pi}\int_0^{2\pi} f(t)\,\mathrm{d}t$ (fonction constante).

### Q5

#### Solution

Pour $k \geq 1$ :

$$\phi(f, f_k) = \frac{1}{2\pi}\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t = \frac{a_k(f)}{2},$$

où $a_k(f) = \frac{1}{\pi}\int_0^{2\pi} f(t)\cos(kt)\,\mathrm{d}t$ est le coefficient de Fourier en cosinus de $f$.

Pour $k = 0$, le coefficient $a_0(f)$ est la valeur moyenne de $f$ sur une période, donc $\phi(f, f_0) = \frac{1}{2\pi}\int_0^{2\pi} f(t)\,\mathrm{d}t = a_0(f)$.

### Q6

#### Solution

D'après Q4, pour $k \geq 1$ : $p_{C_k}(f) = a_k(f)\cos(kx) = a_k(f)\,f_k$. La projection de $f$ sur $C_k$ est donc le $k$-ième harmonique en cosinus de la série de Fourier de $f$.

Pour $k = 0$, $p_{C_0}(f) = a_0(f)$ (fonction constante), terme constant de la série de Fourier de $f$.

### Q7

#### Solution

$f(-x) = |\sin(-2x)| = |-\sin(2x)| = f(x)$ : $f$ est paire.

$f\left(x + \frac{\pi}{2}\right) = |\sin(2x + \pi)| = |-\sin(2x)| = f(x)$ : $f$ est $\frac{\pi}{2}$-périodique.

### Q8

#### Solution

$f$ est paire et $\frac{\pi}{2}$-périodique : il suffit de l'étudier sur la demi-période $[0, \frac{\pi}{4}]$. La parité donne ensuite $f$ sur $[-\frac{\pi}{4}, \frac{\pi}{4}]$, intervalle de longueur une période, puis la périodicité donne $f$ sur $\mathbb{R}$. Comme $f(\frac{\pi}{2} - x) = f(-x) = f(x)$, la courbe est symétrique par rapport à la droite $x = \frac{\pi}{4}$.

Sur $[0, \frac{\pi}{4}]$, on a $2x \in [0, \frac{\pi}{2}]$, donc $f(x) = \sin(2x)$. La dérivée $f'(x) = 2\cos(2x)$ y est positive : $f$ croît de $0$ à $1$. La tangente est horizontale en $\frac{\pi}{4}$, et la demi-tangente à droite en $0$ a pour pente $2$. Par parité, la demi-tangente à gauche en $0$ a pour pente $-2$ : la courbe a un point anguleux en chaque $k\frac{\pi}{2}$.

Sur $[-\pi, 2\pi]$, le graphe est une succession de six arches situées au-dessus de l'axe des abscisses : $f$ s'annule aux points $k\frac{\pi}{2}$ pour $k \in \{-2,-1,0,1,2,3,4\}$ et vaut $1$ aux points $\frac{\pi}{4} + k\frac{\pi}{2}$. Allure du graphe :

```text
  1      .-.     .-.     .-.     .-.     .-.     .-.
        /   \   /   \   /   \   /   \   /   \   /   \
       /     \ /     \ /     \ /     \ /     \ /     \
  0 --+-------+-------+-------+-------+-------+-------+--> x
     -π     -π/2      0      π/2      π     3π/2     2π
     sommets (valeur 1) en -3π/4, -π/4, π/4, 3π/4, 5π/4, 7π/4
```

### Q9

#### Solution

La valeur moyenne de $f$ sur une période $\frac{\pi}{2}$ est :

$$
\begin{aligned}
\frac{1}{\pi/2}\int_0^{\pi/2} f(x)\,\mathrm{d}x
&= \frac{2}{\pi}\int_0^{\pi/2}\sin(2x)\,\mathrm{d}x \\
&= \frac{2}{\pi}\left[-\frac{\cos(2x)}{2}\right]_0^{\pi/2} = \frac{2}{\pi}.
\end{aligned}
$$

### Q10

#### Solution

Par la formule de linéarisation $\sin a \cos b = \frac{1}{2}[\sin(a+b) + \sin(a-b)]$ :

$$\sin(2x)\cos(4nx) = \frac{1}{2}\left[\sin((4n+2)x) + \sin((2-4n)x)\right] = \frac{1}{2}\left[\sin((4n+2)x) - \sin((4n-2)x)\right].$$

### Q11

#### Solution

$$
\begin{aligned}
\int_0^{\pi/2}\sin(2x)\cos(4nx)\,\mathrm{d}x
&= \frac{1}{2}\int_0^{\pi/2}\left[\sin((4n+2)x) - \sin((4n-2)x)\right]\mathrm{d}x \\
&= \frac{1}{2}\left[\frac{1-\cos((2n+1)\pi)}{4n+2} - \frac{1-\cos((2n-1)\pi)}{4n-2}\right] \\
&= \frac{1}{2}\left[\frac{2}{4n+2} - \frac{2}{4n-2}\right] = -\frac{1}{4n^2-1}.
\end{aligned}
$$

$$\boxed{\int_0^{\pi/2}\sin(2x)\cos(4nx)\,\mathrm{d}x = \frac{-1}{4n^2-1}.}$$

### Q12

#### Solution

D'après Q7, $f$ est $T$-périodique avec $T = \frac{\pi}{2}$, de pulsation $\omega = \frac{2\pi}{T} = 4$ ; elle est continue.

$f$ est paire, donc $b_n(f) = 0$ pour tout $n \geq 1$.

Le coefficient $a_0(f)$ est la valeur moyenne de $f$ sur une période : $a_0(f) = \frac{2}{\pi}$ (Q9).

Pour $n \geq 1$, d'après Q11 :

$$
\begin{aligned}
a_n(f) &= \frac{2}{T}\int_0^{T} f(x)\cos(4nx)\,\mathrm{d}x \\
&= \frac{4}{\pi}\int_0^{\pi/2}\sin(2x)\cos(4nx)\,\mathrm{d}x \\
&= -\frac{4}{\pi(4n^2-1)}.
\end{aligned}
$$

Coefficients de Fourier de $f$ (période $\frac{\pi}{2}$) :

- $a_0(f) = \frac{2}{\pi}$ ;
- pour $n \geq 1$, $a_n(f) = -\frac{4}{\pi(4n^2-1)}$ ;
- $b_n(f) = 0$ pour tout $n \geq 1$.

La série de Fourier de $f$ est donc :

$$\frac{2}{\pi} - \frac{4}{\pi}\sum_{n=1}^{+\infty}\frac{\cos(4nx)}{4n^2-1}.$$

### Q13

#### Solution

$f$ est continue et $C^1$ par morceaux, donc, d'après le théorème de Dirichlet, sa série de Fourier converge en tout point vers $f(x)$. En $x = \frac{\pi}{4}$ : $f\left(\frac{\pi}{4}\right) = |\sin(\frac{\pi}{2})| = 1$ et $\cos\left(4n\cdot\frac{\pi}{4}\right) = \cos(n\pi) = (-1)^n$. D'où :

$$1 = \frac{2}{\pi} - \frac{4}{\pi}\sum_{n=1}^{+\infty}\frac{(-1)^n}{4n^2-1},$$

soit

$$\boxed{\sum_{n=1}^{+\infty}\frac{(-1)^n}{4n^2-1} = \frac{2-\pi}{4}.}$$

## Problème 2 — Endomorphisme vérifiant $f^2 = \frac{1}{2}(f + \mathrm{Id})$

### Q14

#### Solution

Images des vecteurs de la base canonique : $f(1,0) = \left(\frac{1}{4}, \frac{3}{4}\right)$ et $f(0,1) = \left(\frac{3}{4}, \frac{1}{4}\right)$, donc

$$A = \begin{pmatrix} \frac{1}{4} & \frac{3}{4} \\ \frac{3}{4} & \frac{1}{4} \end{pmatrix}.$$

Alors

$$
\begin{aligned}
A^2 &= \frac{1}{16}\begin{pmatrix} 10 & 6 \\ 6 & 10 \end{pmatrix} = \begin{pmatrix} \frac{5}{8} & \frac{3}{8} \\ \frac{3}{8} & \frac{5}{8} \end{pmatrix} \\
&= \frac{1}{2}\left(A + I_2\right),
\end{aligned}
$$

donc $f^2 = \frac{1}{2}(f + \mathrm{Id}_{\mathbb{R}^2})$.

### Q15

#### Solution

Le polynôme caractéristique de $A$ est

$$\chi_A(X) = \left(X - \frac{1}{4}\right)^2 - \frac{9}{16} = (X-1)\left(X + \frac{1}{2}\right).$$

$f$ admet deux valeurs propres distinctes, $1$ et $-\frac{1}{2}$, en dimension $2$ : $f$ est diagonalisable.

$f(x,y) = (x,y)$ équivaut à $x + 3y = 4x$ et $3x + y = 4y$, soit $x = y$ : $E_1 = \ker(f - \mathrm{Id}) = \operatorname{Vect}((1,1))$.

$f(x,y) = -\frac{1}{2}(x,y)$ équivaut à $x + 3y = -2x$, soit $y = -x$ : $E_{-1/2} = \ker\left(f + \frac{1}{2}\mathrm{Id}\right) = \operatorname{Vect}((1,-1))$.

Une base de vecteurs propres de $f$ est $((1,1), (1,-1))$.

### Q16

#### Solution

De $f^2 = \frac{1}{2}(f + \mathrm{Id}_E)$ on tire $f \circ (2f - \mathrm{Id}_E) = 2f^2 - f = \mathrm{Id}_E$, et de même $(2f - \mathrm{Id}_E) \circ f = \mathrm{Id}_E$.

Donc $f$ est inversible et

$$\boxed{f^{-1} = 2f - \mathrm{Id}_E.}$$

### Q17

#### Solution

$f - \mathrm{Id}_E$ et $f + \frac{1}{2}\mathrm{Id}_E$ sont des endomorphismes de $E$ (combinaisons linéaires d'endomorphismes) ; leurs noyaux sont des sous-espaces vectoriels de $E$.

### Q18

#### Solution

On a $(f - \mathrm{Id}_E)\circ\left(f + \frac{1}{2}\mathrm{Id}_E\right) = f^2 - \frac{1}{2}f - \frac{1}{2}\mathrm{Id}_E = 0$, et de même $\left(f + \frac{1}{2}\mathrm{Id}_E\right)\circ(f - \mathrm{Id}_E) = 0$.

Pour tout $x \in E$, on vérifie directement (les termes en $f(x)$ se compensent) que :

$$x = \frac{2}{3}\left(f + \frac{1}{2}\mathrm{Id}_E\right)(x) - \frac{2}{3}(f - \mathrm{Id}_E)(x),$$

avec $\left(f + \frac{1}{2}\mathrm{Id}_E\right)(x) \in \ker(f - \mathrm{Id}_E)$ et $(f - \mathrm{Id}_E)(x) \in \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$. Donc $E = \ker(f - \mathrm{Id}_E) + \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$.

Si $x$ appartient aux deux noyaux, $f(x) = x = -\frac{x}{2}$, donc $x = 0$ : la somme est directe.

$$\boxed{E = \ker\left(f - \mathrm{Id}_E\right) \oplus \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right).}$$

### Q19

#### Solution

On calcule

$$\left(f + \frac{1}{2}\mathrm{Id}_E\right)\circ(f - \mathrm{Id}_E) = f^2 - \frac{1}{2}f - \frac{1}{2}\mathrm{Id}_E = 0.$$

Ainsi $\operatorname{Im}(f - \mathrm{Id}_E) \subset \ker\left(f + \frac{1}{2}\mathrm{Id}_E\right)$. Par le théorème du rang et Q18 :

$$\dim\operatorname{Im}(f - \mathrm{Id}_E) = n - \dim\ker(f - \mathrm{Id}_E) = \dim\ker\left(f + \frac{1}{2}\mathrm{Id}_E\right),$$

d'où l'égalité

$$\boxed{\ker\left(f + \frac{1}{2}\mathrm{Id}_E\right) = \operatorname{Im}(f - \mathrm{Id}_E).}$$

### Q20

#### Solution

$$
\begin{aligned}
f^3 &= f \circ f^2 = \frac{1}{2}f^2 + \frac{1}{2}f = \frac{1}{2}\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) + \frac{1}{2}f = \frac{3}{4}f + \frac{1}{4}\mathrm{Id}, \\
f^4 &= f \circ f^3 = \frac{3}{4}f^2 + \frac{1}{4}f = \frac{3}{4}\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) + \frac{1}{4}f = \frac{5}{8}f + \frac{3}{8}\mathrm{Id}.
\end{aligned}
$$

### Q21

#### Solution

Initialisation : $f^0 = \mathrm{Id}_E = 0\cdot f + 1\cdot\mathrm{Id}$, donc $a_0 = 0$ et $b_0 = 1$ ; $f^1 = f = 1\cdot f + 0\cdot\mathrm{Id}$, donc $a_1 = 1$ et $b_1 = 0$.

Hérédité : si $f^n = a_n f + b_n\mathrm{Id}_E$, alors

$$f^{n+1} = f \circ f^n = a_n f^2 + b_n f = a_n\left(\frac{1}{2}f + \frac{1}{2}\mathrm{Id}\right) + b_n f = \left(\frac{a_n}{2} + b_n\right)f + \frac{a_n}{2}\mathrm{Id}.$$

Donc $a_{n+1} = \frac{a_n}{2} + b_n$ et $b_{n+1} = \frac{a_n}{2}$.

### Q22

#### Solution

Comme $b_{n+1} = \frac{a_n}{2}$, on obtient $a_{n+2} = \frac{a_{n+1}}{2} + b_{n+1} = \frac{a_{n+1}}{2} + \frac{a_n}{2}$.

Équation caractéristique : $2r^2 - r - 1 = 0$, de racines $r = 1$ et $r = -\frac{1}{2}$. Il existe donc $\alpha, \beta \in \mathbb{R}$ tels que $a_n = \alpha + \beta\left(-\frac{1}{2}\right)^n$. Avec $a_0 = 0$ et $a_1 = 1$, on trouve $\alpha = \frac{2}{3}$ et $\beta = -\frac{2}{3}$, d'où

$$\boxed{a_n = \frac{2}{3}\left(1 - \left(-\frac{1}{2}\right)^n\right).}$$

Pour $n \geq 1$, $b_n = \frac{a_{n-1}}{2} = \frac{1}{3}\left(1 - \left(-\frac{1}{2}\right)^{n-1}\right)$, et $b_0 = 1$.

### Q23

#### Solution

$\left(-\frac{1}{2}\right)^n \to 0$ quand $n \to +\infty$, donc

$$\lim_{n\to+\infty} a_n = \frac{2}{3}, \qquad \lim_{n\to+\infty} b_n = \frac{1}{3}.$$

## Problème 3 — Intégrales gaussiennes, fonction de deux variables, paramètre

### Q24

#### Solution

Pour $t > 0$, en posant $u = t^2$ :

$$t^2 \cdot t^n e^{-t^2} = t^{n+2}e^{-t^2} = u^{\frac{n+2}{2}}e^{-u} \xrightarrow[t\to+\infty]{} 0,$$

par croissance comparée (l'exponentielle l'emporte sur toute puissance). Donc

$$t^n e^{-t^2} = o\!\left(\frac{1}{t^2}\right) \quad (t \to +\infty).$$

### Q25

#### Solution

Sur $[0,1]$, la fonction $t \mapsto t^n e^{-t^2}$ est continue, donc intégrable. Au voisinage de $+\infty$, $t^n e^{-t^2} = o\left(\frac{1}{t^2}\right)$ (Q24), et $\int_1^{+\infty} \frac{\mathrm{d}t}{t^2}$ converge (intégrale de Riemann, $2 > 1$). Par comparaison de fonctions positives, $\int_0^{+\infty} t^n e^{-t^2}\,\mathrm{d}t$ converge.

### Q26

#### Solution

On découpe $\int_{-\infty}^{+\infty} = \int_{-\infty}^{0} + \int_0^{+\infty}$. Par le changement de variable $u = -t$,

$$\int_{-\infty}^{0} t^n e^{-t^2}\,\mathrm{d}t = (-1)^n\int_0^{+\infty} u^n e^{-u^2}\,\mathrm{d}u,$$

qui converge d'après Q25. L'intégrale sur $\mathbb{R}$ tout entier converge donc.

### Q27

#### Solution

Soit $P = \sum_{k=0}^{d} c_k X^k \in \mathbb{R}[X]$. Pour tout réel $t$, $P(t)e^{-t^2} = \sum_{k=0}^{d} c_k\,t^k e^{-t^2}$. Chaque intégrale $\int_{-\infty}^{+\infty} t^k e^{-t^2}\,\mathrm{d}t$ converge (Q26). Par linéarité des intégrales convergentes, $\int_{-\infty}^{+\infty} P(t)e^{-t^2}\,\mathrm{d}t$ converge.

### Q28

#### Solution

Intégration par parties avec $u = t^{n+1}$ et $\mathrm{d}v = t e^{-t^2}\,\mathrm{d}t$, donc $v = -\frac{1}{2}e^{-t^2}$ :

$$I_{n+2} = \left[-\frac{1}{2}t^{n+1}e^{-t^2}\right]_{-\infty}^{+\infty} + \frac{n+1}{2}\int_{-\infty}^{+\infty} t^n e^{-t^2}\,\mathrm{d}t = \frac{n+1}{2}I_n,$$

le crochet étant nul par croissance comparée.

### Q29

#### Solution

La fonction $t \mapsto t^{2p+1}e^{-t^2}$ est impaire et intégrable sur $\mathbb{R}$ (Q26), donc son intégrale sur $\mathbb{R}$ est nulle :

$$\boxed{I_{2p+1} = 0.}$$

### Q30

#### Solution

On admet $I_0 = \sqrt{\pi}$. D'après Q28, $I_{2p} = \frac{2p-1}{2}I_{2p-2}$, d'où par récurrence $I_{2p} = \frac{(2p-1)(2p-3)\cdots 3 \cdot 1}{2^p}\sqrt{\pi}$. On note $(2p-1)!!$ ce produit des entiers impairs (égal à $1$ si $p = 0$). Comme $(2p)! = (2p)(2p-2)\cdots 2 \cdot (2p-1)!! = 2^p p!\,(2p-1)!!$, on a $(2p-1)!! = \frac{(2p)!}{2^p p!}$, donc

$$\boxed{I_{2p} = \frac{(2p)!}{2^{2p}\,p!}\sqrt{\pi}.}$$

### Q31

#### Solution

En développant, $(t-x)^2(t-y)^2 = t^4 - 2(x+y)t^3 + (x^2 + 4xy + y^2)t^2 - 2xy(x+y)t + x^2y^2$. Les termes en $t^3$ et en $t$ ont une intégrale nulle sur $\mathbb{R}$ (fonctions impaires de $t$), donc

$$F(x,y) = \frac{1}{\sqrt{\pi}}\left(I_4 + (x^2 + 4xy + y^2)I_2 + x^2y^2 I_0\right).$$

Or $I_0 = \sqrt{\pi}$, $I_2 = \frac{1}{2}\sqrt{\pi}$ et $I_4 = \frac{3}{4}\sqrt{\pi}$ (Q28, Q30), d'où

$$\boxed{F(x,y) = \frac{3}{4} + \frac{1}{2}\left(x^2 + 4xy + y^2\right) + x^2y^2.}$$

### Q32

#### Solution

$$\frac{\partial F}{\partial x}(x,y) = x + 2y + 2xy^2, \qquad \frac{\partial F}{\partial y}(x,y) = 2x + y + 2x^2y.$$

Les points critiques vérifient $\frac{\partial F}{\partial x} = \frac{\partial F}{\partial y} = 0$. En soustrayant les deux équations : $(y - x)(1 + 2xy) = 0$.

- Si $y = x$ : la première équation donne $3x + 2x^3 = x(3 + 2x^2) = 0$, donc $x = 0$ : point $(0,0)$.
- Si $xy = -\frac{1}{2}$ : la première équation donne $x + 2y + 2y(xy) = x + 2y - y = x + y = 0$, donc $y = -x$ ; avec $xy = -\frac{1}{2}$ on obtient $x^2 = \frac{1}{2}$, soit $x = \pm\frac{1}{\sqrt{2}}$.

Les trois points critiques sont $(0,0)$, $\left(\frac{1}{\sqrt{2}}, -\frac{1}{\sqrt{2}}\right)$ et $\left(-\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right)$.

### Q33

#### Solution

$$F(x,x) = \frac{3}{4} + 3x^2 + x^4, \quad \mathrm{donc} \quad F(x,x) - F(0,0) = 3x^2 + x^4.$$

$$F(x,-x) = \frac{3}{4} - x^2 + x^4, \quad \mathrm{donc} \quad F(x,-x) - F(0,0) = x^4 - x^2 = x^2(x^2 - 1).$$

### Q34

#### Solution

Non. Pour tout $x \neq 0$, $F(x,x) - F(0,0) = 3x^2 + x^4 > 0$, mais pour $0 < |x| < 1$, $F(x,-x) - F(0,0) = x^2(x^2-1) < 0$.

Dans tout voisinage de $(0,0)$, $F$ prend donc des valeurs strictement supérieures et strictement inférieures à $F(0,0) = \frac{3}{4}$ : $(0,0)$ n'est pas un extremum local (c'est un point col).

### Q35

#### Solution

On a $|\sin(xt)e^{-t^2}| \leq e^{-t^2}$ et $\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{\pi}}{2}$ converge. De même $|t\cos(xt)e^{-t^2}| \leq t e^{-t^2}$, intégrable sur $[0,+\infty[$ (Q25 avec $n = 1$). Les deux intégrales convergent (absolument).

### Q36

#### Solution

Formule de Taylor avec reste intégral à l'ordre $n$ : si $f$ est de classe $C^{n+1}$ sur le segment d'extrémités $a$ et $x$, alors

$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k + \int_a^x \frac{(x-t)^n}{n!}\,f^{(n+1)}(t)\,\mathrm{d}t.$$

### Q37

#### Solution

Appliquée à $\sin$ (de classe $C^\infty$) à l'ordre $1$, entre $a$ et $a + \lambda$ :

$$\sin(a+\lambda) = \sin a + \lambda\cos a + \int_a^{a+\lambda} (a+\lambda-t)(-\sin t)\,\mathrm{d}t.$$

Par le changement de variable affine $t = a + \lambda u$ (valable quel que soit le signe de $\lambda$), ce reste vaut $-\lambda^2\int_0^1 (1-u)\sin(a+\lambda u)\,\mathrm{d}u$. Comme $|\sin| \leq 1$, son module est au plus $\lambda^2\int_0^1 (1-u)\,\mathrm{d}u = \frac{\lambda^2}{2}$, d'où

$$\left|\sin(a+\lambda) - \sin a - \lambda\cos a\right| \leq \frac{\lambda^2}{2}.$$

### Q38

#### Solution

Par Q37 avec $a = xt$ et $\lambda = ht$ :

$$\sin((x+h)t) - \sin(xt) = ht\cos(xt) + R_h(t), \quad \mathrm{avec} \ |R_h(t)| \leq \frac{h^2t^2}{2}.$$

En intégrant contre $e^{-t^2}$ sur $[0,+\infty[$ :

$$\left|\frac{S(x+h) - S(x)}{h} - C(x)\right| \leq \frac{|h|}{2}\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t \xrightarrow[h\to 0]{} 0,$$

car $\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$ converge (Q25).

### Q39

#### Solution

D'après Q38, $\frac{S(x+h)-S(x)}{h} \to C(x)$ quand $h \to 0$ : $S$ est dérivable sur $\mathbb{R}$ et

$$\boxed{S'(x) = C(x).}$$

### Q40

#### Solution

Intégration par parties avec $u = \cos(xt)$ et $\mathrm{d}v = t e^{-t^2}\,\mathrm{d}t$ (donc $v = -\frac{1}{2}e^{-t^2}$) :

$$
\begin{aligned}
C(x) &= \left[-\frac{1}{2}\cos(xt)e^{-t^2}\right]_0^{+\infty} - \int_0^{+\infty}\left(-\frac{1}{2}e^{-t^2}\right)\left(-x\sin(xt)\right)\mathrm{d}t \\
&= \frac{1}{2} - \frac{x}{2}\int_0^{+\infty}\sin(xt)e^{-t^2}\,\mathrm{d}t.
\end{aligned}
$$

$$\boxed{C(x) = \frac{1}{2} - \frac{x}{2}S(x).}$$

### Q41

#### Solution

D'après Q39 et Q40, $S$ est solution sur $\mathbb{R}$ de l'équation différentielle linéaire du premier ordre :

$$\boxed{S'(x) + \frac{x}{2}S(x) = \frac{1}{2}.}$$

### Q42

#### Solution

Méthode du facteur intégrant $\mu(x) = e^{x^2/4}$ :

$$\left(e^{x^2/4}S(x)\right)' = \frac{1}{2}e^{x^2/4}.$$

Comme $S(0) = 0$, en intégrant entre $0$ et $x$ :

$$e^{x^2/4}S(x) = \frac{1}{2}\int_0^x e^{t^2/4}\,\mathrm{d}t,$$

d'où

$$\boxed{S(x) = \frac{1}{2}e^{-x^2/4}\int_0^x e^{t^2/4}\,\mathrm{d}t.}$$

## Bilan

- **Problème 1** : sur $E$ des fonctions $C^1$ $2\pi$-périodiques, $\phi$ est un produit scalaire ; la base orthonormée de $C_k$ est $\sqrt{2}\cos(kx)$ ($k \geq 1$) et la projection sur $C_k$ redonne l'harmonique $a_k\cos(kx)$. Pour $f(x) = |\sin(2x)|$ ($\frac{\pi}{2}$-périodique paire) : $f(x) = \frac{2}{\pi} - \frac{4}{\pi}\sum_{n\geq1} \frac{\cos(4nx)}{4n^2-1}$, d'où $\sum_{n\geq1} \frac{(-1)^n}{4n^2-1} = \frac{2-\pi}{4}$.
- **Problème 2** : de $f^2 = \frac{1}{2}(f+\mathrm{Id})$ on déduit $f^{-1} = 2f - \mathrm{Id}$, la décomposition $E = \ker(f-\mathrm{Id}) \oplus \ker(f+\frac{1}{2}\mathrm{Id})$ et $\ker(f+\frac{1}{2}\mathrm{Id}) = \operatorname{Im}(f-\mathrm{Id})$ ; enfin $f^n = a_n f + b_n\mathrm{Id}$ avec $a_n = \frac{2}{3}(1-(-\frac{1}{2})^n) \to \frac{2}{3}$ et $b_n \to \frac{1}{3}$.
- **Problème 3** : moments gaussiens $I_{2p} = \frac{(2p)!}{2^{2p}p!}\sqrt{\pi}$, $I_{2p+1} = 0$ ; $F(x,y) = \frac{3}{4} + \frac{1}{2}(x^2+4xy+y^2) + x^2y^2$ a trois points critiques et $(0,0)$ n'est pas un extremum local ; $S'(x) = C(x) = \frac{1}{2} - \frac{x}{2}S(x)$, donc $S(x) = \frac{1}{2}e^{-x^2/4}\int_0^x e^{t^2/4}\,\mathrm{d}t$.

Méthodes à retenir : linéariser avant d'intégrer (Q10-Q11), utiliser la parité et la périodicité pour tuer des coefficients de Fourier (Q12), décomposition explicite + théorème du rang pour les noyaux (Q18-Q19), récurrence linéaire d'ordre 2 pour les puissances (Q21-Q22), IPP avec $t e^{-t^2}$ (Q28, Q40), Taylor avec reste intégral pour dériver sous le signe somme (Q37-Q38), facteur intégrant (Q42).
