# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/d6c95b1f39d0140f60256f056cb9406171a8f7a2#diff-b930e19108b3e949b26d7ce56c057b9a2f09436aff47292ffdbb0a06e1624883) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2184dd5e04c3b44a5b826edf4fa156b45ebce17e#diff-b930e19108b3e949b26d7ce56c057b9a2f09436aff47292ffdbb0a06e1624883) |

## Présentation du sujet

Épreuve de Mathématiques B/L (programme ENS B/L) du concours BCE, filière B/L, session 2026 (mardi 28 avril 2026, de 8 h à 12 h ; calculatrice et matériel électronique interdits ; code sujet 284). L'énoncé comporte **un exercice et un problème** :

- **Exercice (10 questions)** — probabilités. À partir de $X \sim \mathcal{N}(0,1)$ et $Y = X^2 + 1$, on détermine la fonction de répartition puis une densité de $Y$, et l'on en déduit la convergence et la valeur de quatre intégrales généralisées de type gaussien, ainsi que l'espérance de $Y$.
- **Problème (15 questions, quatre parties)** — algèbre linéaire dans $\mathbb{R}^3$ muni du produit scalaire usuel, autour du produit vectoriel $\wedge$. Partie I : propriétés algébriques de $\wedge$ et formule du double produit vectoriel. Partie II : pour $u$ vecteur unitaire, l'endomorphisme $f(x) = u \wedge x$ (matrice, rang, valeurs propres) et la projection $p(x) = x - \langle u, x\rangle u$, avec les puissances de la matrice $M$ de $f$. Partie III : formule de Taylor avec reste intégral, appliquée à cosinus (série entière). Partie IV : l'endomorphisme $g = \mathrm{id}_{\mathbb{R}^3} + \sin(1) f + (1-\cos(1)) f^2$, qui s'identifie à une rotation d'axe $\mathrm{Vect}(u)$ et d'angle $1$.

## Exercice

### Q1
#### Solution
La loi normale centrée réduite admet pour densité :

$$\boxed{f(x) = \frac{1}{\sqrt{2\pi}}\, e^{-x^2/2} \quad \text{pour tout } x \in \mathbb{R}}$$

Sa courbe représentative est la courbe « en cloche » usuelle : $f$ est paire, donc symétrique par rapport à l'axe des ordonnées ; $f$ est strictement positive, maximale en $x = 0$ avec $f(0) = \frac{1}{\sqrt{2\pi}} \approx 0{,}399$ ; elle admet des points d'inflexion en $x = \pm 1$ (où $f''(x) = (x^2-1)f(x)$ change de signe) et tend vers $0$ en $\pm\infty$.

Comme $f'(x)=-xf(x)$, la courbe monte jusqu'en $0$ puis redescend. Les ordonnées du croquis sont arrondies.

```text
                       f(x)
                         ↑
0,399                 .──●──.
                     .´  │  `.
                    /    │    \
0,242              ●     │     ●
                  /      │      \
                 /       │       \
               .´        │        `.
0,054        ●´          │          `●
      ··───´             │             `───··
    0 ─┬─────┬─────┬─────┼─────┬─────┬─────┬─→ x
      -3    -2    -1     0     1     2     3
```

### Q2
#### Solution
La densité $f$ de $X$ est paire. Par le changement de variable $t \mapsto -t$, pour tout $x \in \mathbb{R}$ :

$$\Phi(-x) = \int_{-\infty}^{-x} f(t)\,\mathrm{d}t = \int_{x}^{+\infty} f(t)\,\mathrm{d}t = 1 - \Phi(x)$$

$$\boxed{\forall x \in \mathbb{R},\quad \Phi(-x) = 1 - \Phi(x)}$$

En particulier, en $x = 0$, $\Phi(0) = 1 - \Phi(0)$ :

$$\boxed{\Phi(0) = \frac{1}{2}}$$

Le graphe de $\Phi$ a donc pour centre de symétrie le point $\bigl(0,\tfrac12\bigr)$.

### Q3
#### Solution
Par définition, $F_Y(y) = P(Y \leqslant y) = P(X^2 + 1 \leqslant y) = P(X^2 \leqslant y - 1)$. Si $y < 1$, l'événement $\{X^2 \leqslant y-1\}$ est vide (car $y - 1 < 0$), donc $F_Y(y) = 0$. Si $y = 1$, $F_Y(1) = P(X^2 \leqslant 0) = P(X = 0) = 0$ car $X$ est une variable à densité. Ainsi :

$$\boxed{\forall y \leqslant 1,\quad F_Y(y) = 0}$$

### Q4
#### Solution
Si $y > 1$, alors $y - 1 > 0$ et $\{X^2 \leqslant y - 1\} = \{-\sqrt{y-1} \leqslant X \leqslant \sqrt{y-1}\}$, donc :

$$F_Y(y) = \Phi\bigl(\sqrt{y-1}\bigr) - \Phi\bigl(-\sqrt{y-1}\bigr)$$

D'après Q2, $\Phi(-\sqrt{y-1}) = 1 - \Phi(\sqrt{y-1})$, d'où :

$$\boxed{\forall y > 1,\quad F_Y(y) = 2\,\Phi\bigl(\sqrt{y-1}\bigr) - 1}$$

### Q5
#### Solution
D'après Q3 et Q4, $F_Y$ est continue sur $\mathbb{R}$ (en $y = 1$ : $0 = 2\Phi(0) - 1$) et de classe $C^1$ sur $]-\infty, 1[$ et sur $]1, +\infty[$. Pour $y < 1$, $f_Y(y) = F_Y'(y) = 0$. Pour $y > 1$, en dérivant (dérivée de $x \mapsto \sqrt{x}$) :

$$f_Y(y) = 2\,\varphi\bigl(\sqrt{y-1}\bigr) \cdot \frac{1}{2\sqrt{y-1}}$$

où $\varphi = \Phi'$ est la densité de $\mathcal{N}(0,1)$, ce qui donne :

$$\boxed{f_Y(y) = \frac{1}{\sqrt{2\pi}\,\sqrt{y-1}}\, e^{-(y-1)/2}\ \text{ si } y > 1}$$

$$\boxed{f_Y(y) = 0\ \text{ si } y \leqslant 1}$$

La valeur en $1$ peut être choisie arbitrairement parmi les réels positifs ou nuls.

Pour $1<a<y$, on a $\int_a^y f_Y(t)\,\mathrm{d}t=F_Y(y)-F_Y(a)$. Quand $a$ tend vers $1$ par valeurs supérieures, $F_Y(a)$ tend vers $0$.

Ainsi $F_Y(y)=\int_{-\infty}^y f_Y(t)\,\mathrm{d}t$, égalité également vraie pour $y\leqslant 1$. Cela prouve que $Y$ est à densité.

### Q6
#### Solution
D'après Q5, pour $y > 1$ :

$$\frac{e^{-(y-1)/2}}{\sqrt{y-1}} = \sqrt{2\pi}\, f_Y(y)$$

Comme $f_Y$ est une densité, $\int_1^{+\infty} f_Y(y)\,\mathrm{d}y = 1$, donc l'intégrale est convergente et :

$$\boxed{\int_1^{+\infty} \frac{e^{-(y-1)/2}}{\sqrt{y-1}}\,\mathrm{d}y = \sqrt{2\pi}}$$

### Q7
#### Solution
Pour $0 < y \leqslant 1$, l'intégrande est majoré par $1/\sqrt y$, intégrable en $0$. Pour $y\geqslant 1$, il est majoré par $e^{-y}$, intégrable en $+\infty$.

Par le changement de variable $y = t^2$ ($t > 0$, $\mathrm{d}y = 2t\,\mathrm{d}t$, donc $\frac{\mathrm{d}y}{\sqrt{y}} = 2\,\mathrm{d}t$) :

$$\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = 2\int_0^{+\infty} e^{-t^2}\,\mathrm{d}t$$

Avec $x=\sqrt{2}\,t$, la parité et la normalisation de la densité de Q1 donnent

$$
\begin{aligned}
\int_0^{+\infty}e^{-t^2}\,\mathrm{d}t
&=\frac{1}{\sqrt{2}}\int_0^{+\infty}e^{-x^2/2}\,\mathrm{d}x\\
&=\frac{\sqrt{\pi}}{2}.
\end{aligned}
$$

$$\boxed{\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = \sqrt{\pi}}$$

### Q8
#### Solution
La variable $X$ admet un moment d'ordre 2 ($E[X^2] = \mathrm{Var}(X) + (E[X])^2 = 1$), donc $Y = X^2 + 1$ admet une espérance, et par linéarité :

$$E[Y] = E[X^2] + 1 = 1 + 1$$

$$\boxed{E[Y] = 2}$$

### Q9
#### Solution
Puisque $Y$ admet une espérance et que $f_Y$ est nulle sur $]-\infty,1]$, on a

$$E[Y] = \int_1^{+\infty} y\, f_Y(y)\,\mathrm{d}y = 2$$

En écrivant $y = (y - 1) + 1$ et en utilisant Q6 ($\int_1^{+\infty} f_Y = 1$) :

$$\int_1^{+\infty} (y-1)\, f_Y(y)\,\mathrm{d}y = E[Y] - 1 = 1$$

L'intégrale est convergente (dominée par $y f_Y(y)$, intégrable d'après Q8), et d'après l'expression de $f_Y$ :

$$\int_1^{+\infty} \frac{(y-1)\, e^{-(y-1)/2}}{\sqrt{y-1}}\,\mathrm{d}y = \sqrt{2\pi}\int_1^{+\infty} (y-1) f_Y(y)\,\mathrm{d}y$$

Pour $y>1$, on a $(y-1)/\sqrt{y-1}=\sqrt{y-1}$. Ainsi

$$\boxed{\int_1^{+\infty} \sqrt{y-1}\,e^{-(y-1)/2}\,\mathrm{d}y = \sqrt{2\pi}}$$

### Q10
#### Solution
Dans l’intégrale de Q9, faisons le changement de variable $y = 2t^2 + 1$ ($\mathrm{d}y = 4t\,\mathrm{d}t$, $\sqrt{y-1} = \sqrt{2}\,t$) :

$$\sqrt{2\pi} = 4\sqrt{2}\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$$

soit $\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t = \frac{\sqrt{2\pi}}{4\sqrt{2}} = \frac{\sqrt{\pi}}{4}$. Dans l'intégrale de Q10, par le changement de variable $y = t^2$ ($\mathrm{d}y = 2t\,\mathrm{d}t$) :

$$\int_0^{+\infty} \sqrt{y}\, e^{-y}\,\mathrm{d}y = 2\int_0^{+\infty} t^2 e^{-t^2}\,\mathrm{d}t$$

Les deux changements de variable se font pour $t>0$ entre bornes finies, puis par passage aux limites. La convergence de l'intégrale de Q9 entraîne donc celle de l'intégrale demandée.

$$\boxed{\int_0^{+\infty} \sqrt{y}\, e^{-y}\,\mathrm{d}y = \frac{\sqrt{\pi}}{2}}$$

## Problème

## Partie I — Propriétés algébriques du produit vectoriel

### Q1
#### Solution
**a)** Par la formule donnant les composantes, chaque composante de $\varepsilon_i \wedge \varepsilon_i$ est de la forme $a b - b a = 0$, donc :

$$\varepsilon_1 \wedge \varepsilon_1 = \varepsilon_2 \wedge \varepsilon_2 = \varepsilon_3 \wedge \varepsilon_3 = (0,0,0)$$

**b)** Toujours par la formule :

$$\varepsilon_1 \wedge \varepsilon_2 = (0,0,1) = \varepsilon_3$$

$$\varepsilon_2 \wedge \varepsilon_3 = (1,0,0) = \varepsilon_1$$

$$\varepsilon_3 \wedge \varepsilon_1 = (0,1,0) = \varepsilon_2$$

$$\varepsilon_1 \wedge \varepsilon_3 = (0,-1,0) = -\varepsilon_2$$

### Q2
#### Solution
**a)** Avec $u = (1,0,2)$ et $v = (2,1,0)$ :

$$u \wedge v = (0\times 0 - 2\times 1,\ 2\times 2 - 1\times 0,\ 1\times 1 - 0\times 2) = (-2, 4, 1)$$

Puis, avec $w = (1,1,1)$ :

$$(u \wedge v) \wedge w = (4\times 1 - 1\times 1,\ 1\times 1 - (-2)\times 1,\ (-2)\times 1 - 4\times 1) = (3, 3, -6)$$

**b)** D'autre part :

$$v \wedge w = (1\times 1 - 0\times 1,\ 0\times 1 - 2\times 1,\ 2\times 1 - 1\times 1) = (1, -2, 1)$$

$$u \wedge (v \wedge w) = (0\times 1 - 2\times(-2),\ 2\times 1 - 1\times 1,\ 1\times(-2) - 0\times 1) = (4, 1, -2)$$

Comme $(4,1,-2) \neq (3,3,-6)$ :

$$\boxed{u \wedge (v \wedge w) \neq (u \wedge v) \wedge w}$$

Le produit vectoriel **n'est pas associatif**.

### Q3
#### Solution
**a)** Pour tout $x = (x_1,x_2,x_3)$, chaque composante de $x \wedge x$ vaut $x_j x_k - x_k x_j = 0$, donc $x \wedge x = (0,0,0)$.

**b)** Chaque composante de $x \wedge y$ change de signe quand on échange $x$ et $y$ :

$$\boxed{x \wedge y = -\, y \wedge x}$$

**c)** Chaque composante de $(\lambda x) \wedge y$ fait intervenir $\lambda$ en facteur :

$$\boxed{(\lambda x) \wedge y = \lambda\, (x \wedge y)}$$

Par antisymétrie, $x\wedge(\lambda y)=-(\lambda y)\wedge x=\lambda(x\wedge y)$.

**d)** Pour toute permutation circulaire $(i,j,k)$ de $(1,2,3)$, on a

$$
\begin{aligned}
\bigl(x\wedge(y+z)\bigr)_i
&=x_j(y_k+z_k)-x_k(y_j+z_j)\\
&=(x_jy_k-x_ky_j)+(x_jz_k-x_kz_j).
\end{aligned}
$$

$$\boxed{x \wedge (y + z) = x \wedge y + x \wedge z}$$

**e)** De même, par antisymétrie ou directement :

$$\boxed{(x + y) \wedge z = x \wedge z + y \wedge z}$$

**f)** En développant :

$$\langle x, x \wedge y\rangle = x_1(x_2 y_3 - x_3 y_2) + x_2(x_3 y_1 - x_1 y_3) + x_3(x_1 y_2 - x_2 y_1)$$

Les six termes se compensent deux à deux, donc $\langle x, x \wedge y\rangle = 0$ : **$x$ est orthogonal à $x \wedge y$**. Le même développement avec $y$ donne $\langle y, x \wedge y\rangle = 0$ : **oui, $y$ est aussi orthogonal à $x \wedge y$**.

### Q4
#### Solution
**a)** L'application $x \mapsto x \wedge w$ est linéaire d'après Q3(c), (d), (e) ; $E$ est son noyau, c'est donc un sous-espace vectoriel de $\mathbb{R}^3$. Avec $w = (1,1,1)$ :

$$x \wedge w = (x_2 - x_3,\ x_3 - x_1,\ x_1 - x_2)$$

La condition $x \wedge w = (0,0,0)$ équivaut à $x_1 = x_2 = x_3$, donc :

$$\boxed{E = \{(t,t,t) : t \in \mathbb{R}\} = \mathrm{Vect}\bigl((1,1,1)\bigr)}$$

Une base de $E$ est $\bigl((1,1,1)\bigr)$.

**b)** De même, $F = \{x : x \wedge a = (0,0,0)\}$ est le noyau de l'application linéaire $x \mapsto x \wedge a$, c'est un sous-espace vectoriel. Montrons que $F = \mathrm{Vect}(a)$. L'inclusion $\mathrm{Vect}(a) \subset F$ vient de $a \wedge a = 0$ (Q3(a)). Réciproquement, soit $x \in F$. Comme $a \neq 0$, supposons par exemple $a_1 \neq 0$ (les autres cas se traitent en permutant les coordonnées). Les deux dernières composantes de $x \wedge a = 0$ donnent $x_3 a_1 = x_1 a_3$ et $x_1 a_2 = x_2 a_1$, soit $x_3 = \frac{a_3}{a_1} x_1$ et $x_2 = \frac{a_2}{a_1} x_1$, d'où $x = \frac{x_1}{a_1} a \in \mathrm{Vect}(a)$. Ainsi :

$$\boxed{F = \mathrm{Vect}(a)}$$

et une base de $F$ est $(a)$.

### Q5
#### Solution
Posons $y \wedge z = (y_2 z_3 - y_3 z_2,\ y_3 z_1 - y_1 z_3,\ y_1 z_2 - y_2 z_1)$. La première composante de $x \wedge (y \wedge z)$ vaut :

$$x_2(y_1 z_2 - y_2 z_1) - x_3(y_3 z_1 - y_1 z_3) = x_2 y_1 z_2 - x_2 y_2 z_1 - x_3 y_3 z_1 + x_3 y_1 z_3$$

Celle du membre de droite $\langle x, z\rangle y - \langle x, y\rangle z$ vaut :

$$(x_1 z_1 + x_2 z_2 + x_3 z_3) y_1 - (x_1 y_1 + x_2 y_2 + x_3 y_3) z_1 = x_2 y_1 z_2 + x_3 y_1 z_3 - x_2 y_2 z_1 - x_3 y_3 z_1$$

Les deux expressions coïncident (les termes en $x_1 y_1 z_1$ se simplifient). Le calcul est identique pour les deux autres composantes, d'où :

$$\boxed{x \wedge (y \wedge z) = \langle x, z\rangle\, y - \langle x, y\rangle\, z}$$

Pour $(x \wedge y) \wedge z$, on utilise l'antisymétrie (Q3(b)) et la formule ci-dessus :

$$(x \wedge y) \wedge z = -\, z \wedge (x \wedge y) = -\bigl(\langle z, y\rangle x - \langle z, x\rangle y\bigr)$$

$$\boxed{(x \wedge y) \wedge z = \langle x, z\rangle\, y - \langle y, z\rangle\, x}$$

## Partie II — L'endomorphisme $f : x \mapsto u \wedge x$ et la projection $p$

Dans la suite, $u=(p,q,r)$ est un vecteur unitaire. La lettre $p$ désigne aussi la projection à partir de Q7.

### Q6
#### Solution
**a)** Pour tous $x, y \in \mathbb{R}^3$ et $\lambda, \mu \in \mathbb{R}$, par bilinéarité de $\wedge$ (Q3(b) à (e)) :

$$f(\lambda x + \mu y) = u \wedge (\lambda x + \mu y) = \lambda\, (u \wedge x) + \mu\, (u \wedge y) = \lambda f(x) + \mu f(y)$$

Donc $f$ est un endomorphisme de $\mathbb{R}^3$.

**b)** $f(u) = u \wedge u = (0,0,0)$ (Q3(a)). Donc $0$ est valeur propre de $f$ et $u \in \ker f = E_0(f)$. D'après Q4(b) appliqué à $a = u \neq 0$ (car $\|u\| = 1$), $\ker f = \{x : u \wedge x = 0\} = \mathrm{Vect}(u)$. Ainsi :

$$\boxed{E_0(f) = \mathrm{Vect}(u)\ \text{(valeur propre } 0\text{, base } (u)\text{)}}$$

**c)** D'après **b)**, $\dim \ker f = 1$. Le théorème du rang donne :

$$\boxed{\mathrm{rg}(f) = 3 - 1 = 2}$$

(On a même $\mathrm{Im}(f) = u^\perp$ : tout vecteur $u \wedge x$ est orthogonal à $u$ (Q3(f)), et $\dim u^\perp = 2 = \mathrm{rg}(f)$.)

**d)** Les colonnes de la matrice de $f$ dans la base canonique sont les coordonnées de $f(\varepsilon_1) = u \wedge \varepsilon_1$, $f(\varepsilon_2) = u \wedge \varepsilon_2$, $f(\varepsilon_3) = u \wedge \varepsilon_3$ :

$$u \wedge \varepsilon_1 = (0, r, -q)$$

$$u \wedge \varepsilon_2 = (-r, 0, p)$$

$$u \wedge \varepsilon_3 = (q, -p, 0)$$

d'où :

$$\boxed{M = \begin{pmatrix} 0 & -r & q \\ r & 0 & -p \\ -q & p & 0 \end{pmatrix}}$$

**e)** $M$ n'est pas inversible : $M u = 0$ (car $f(u) = 0$) avec $u \neq 0$, donc $M$ est non injective.

### Q7
#### Solution
**a)** $p$ est combinaison linéaire d'applications linéaires (identité et $x \mapsto \langle u, x\rangle u$), donc $p \in \mathcal{L}(\mathbb{R}^3)$.

**b)** $p(u) = u - \langle u, u\rangle u = u - \|u\|^2 u = u - u$ :

$$\boxed{p(u) = 0}$$

**c)** Pour tout $x$, $\langle u, p(x)\rangle = \langle u, x\rangle - \langle u, x\rangle \langle u, u\rangle = \langle u, x\rangle - \langle u, x\rangle = 0$. Donc $p(p(x)) = p(x) - \langle u, p(x)\rangle u = p(x)$ : on a $p \circ p = p$, **$p$ est une projection**.

**d)** Si $y \in \mathrm{Im}(p)$, écrivons $y = p(x)$ ; alors $(p - \mathrm{id})(y) = p(y) - y = p(p(x)) - p(x) = 0$, donc $y \in \ker(p - \mathrm{id})$. Réciproquement, si $p(y) = y$, alors $y = p(y) \in \mathrm{Im}(p)$. D'où :

$$\boxed{\mathrm{Im}(p) = \ker(p - \mathrm{id}_{\mathbb{R}^3})}$$

**e)** Si $y = p(x) \in \mathrm{Im}(p)$, alors $\langle y, u\rangle = \langle p(x), u\rangle = 0$ d'après **c)**, donc $\mathrm{Im}(p) \subset u^\perp$. Réciproquement, si $\langle y, u\rangle = 0$, alors $p(y) = y - 0 \cdot u = y$, donc $y \in \mathrm{Im}(p)$. Ainsi :

$$\boxed{\mathrm{Im}(p) = (\mathrm{Vect}(u))^\perp = u^\perp}$$

**f)** $p(x) = 0 \iff x = \langle u, x\rangle u \iff x \in \mathrm{Vect}(u)$. Donc $\ker(p) = \mathrm{Vect}(u)$, de base $(u)$.

**g)** D'après **e)** et **f)**, $\mathrm{Im}(p) = u^\perp = (\ker p)^\perp$ : le noyau et l'image de $p$ sont orthogonaux, donc **$p$ est une projection orthogonale**.

### Q8
#### Solution
**a)** Pour tout $x$, $p(x) = x - \langle u, x\rangle u = (I_3 - u\, u^T)\, x$ (en voyant $u$ comme la matrice-colonne $(p,q,r)^T$), donc :

$$\boxed{P = I_3 - \begin{pmatrix} p^2 & pq & pr \\ pq & q^2 & qr \\ pr & qr & r^2 \end{pmatrix} = \begin{pmatrix} 1-p^2 & -pq & -pr \\ -pq & 1-q^2 & -qr \\ -pr & -qr & 1-r^2 \end{pmatrix}}$$

**b)** D'après Q5, pour tout $x$ :

$$f^2(x) = u \wedge (u \wedge x) = \langle u, x\rangle u - \langle u, u\rangle x = \langle u, x\rangle u - x = -p(x)$$

Donc $f^2 = -p$, et au niveau des matrices :

$$\boxed{M^2 = -P}$$

**c)** On a $M^3 = M \cdot M^2 = -M P$. Or $M u = 0$, donc $M P = M(I_3 - u\,u^T) = M - (M u)\,u^T = M$. Ainsi $M^3 = -M$. De plus $M^4 = M^2 \cdot M^2 = (-P)^2 = P^2 = P$ (projection), donc :

$$\boxed{M^3 = -M}$$

$$\boxed{M^4 = P = -M^2}$$

**d)** Montrons par récurrence que, pour tout $n \in \mathbb{N}$ :

$$\boxed{M^{2n+1} = (-1)^n M}$$

$$\boxed{M^{2n+2} = (-1)^n M^2}$$

Pour $n = 0$ : $M^1 = M$ et $M^2 = M^2$, c'est vrai. Si c'est vrai au rang $n$, alors $M^{2n+3} = M^{2n+2} \cdot M = (-1)^n M^2 \cdot M = (-1)^n M^3 = (-1)^{n+1} M$, et $M^{2n+4} = M^{2n+3} \cdot M = (-1)^{n+1} M^2$. La récurrence est terminée. (On peut aussi écrire $M^{2n+1} = M (M^2)^n = M(-P)^n = (-1)^n M P = (-1)^n M$.)

### Q9
#### Solution
**a)** D'après Q7, $P$ est la matrice d'une projection : $P u = 0$ et $P x = x$ pour tout $x \in u^\perp$. Les réels $0$ et $1$ sont donc valeurs propres.

Il n'y en a pas d'autre. Soit $x \neq 0$ tel que $Px = \lambda x$. Comme $P^2 = P$, on a $\lambda^2 x = \lambda x$, donc $\lambda \in \{0, 1\}$. Ainsi :

$$\boxed{\mathrm{sp}_{\mathbb{R}}(P) = \{0, 1\}}$$

avec $E_0(P) = \mathrm{Vect}(u)$ et $E_1(P) = u^\perp$. Comme $\mathbb{R}^3 = \mathrm{Vect}(u) \oplus u^\perp$, la matrice $P$ est diagonalisable sur $\mathbb{R}$ (**oui**).

**b)** La matrice $M$ est antisymétrique ($M^T = -M$). Si $\lambda \in \mathbb{R}$ est valeur propre de $M$ avec vecteur propre $x \neq 0$, alors $\lambda \|x\|^2 = \langle x, M x\rangle = 0$ car $\langle x, M x\rangle = x^T M x$ est un scalaire égal à sa transposée $x^T M^T x = -x^T M x$. Donc $\lambda = 0$. Comme $M u = 0$ avec $u \neq 0$, $0$ est bien valeur propre, et :

$$\boxed{\mathrm{sp}_{\mathbb{R}}(M) = \{0\}}$$

**$M$ n'est pas diagonalisable sur $\mathbb{R}$** : si elle l'était, ayant pour seule valeur propre réelle $0$, elle serait semblable à la matrice nulle, donc nulle, ce qui contredit $\mathrm{rg}(M) = 2$.

## Partie III — Formule de Taylor et série entière de cosinus

### Q10
#### Solution
**a)** Montrons la formule par récurrence sur $n$. Pour $n = 0$, c'est le théorème fondamental de l'analyse : $g(x) = g(0) + \int_0^x g'(t)\,\mathrm{d}t$.

Supposons la formule vraie au rang $n$ pour toute fonction de classe $C^{n+1}$ sur $\mathbb R$.

Pour le rang $n+1$, prenons $g$ de classe $C^{n+2}$. L'hypothèse de récurrence s'applique à $g$ et $g^{(n+1)}$ est de classe $C^1$.

Dans le reste, on intègre par parties avec la primitive $t\mapsto -(x-t)^{n+1}/(n+1)!$ de $t\mapsto (x-t)^n/n!$.

$$\int_0^x \frac{(x-t)^n}{n!}\, g^{(n+1)}(t)\,\mathrm{d}t = \frac{x^{n+1}}{(n+1)!}\, g^{(n+1)}(0) + \int_0^x \frac{(x-t)^{n+1}}{(n+1)!}\, g^{(n+2)}(t)\,\mathrm{d}t$$

Le premier terme complète la somme jusqu'à $n+1$ et l'intégrale est le nouveau reste. La récurrence établit donc, pour tout $n\in\mathbb N$ et toute fonction $g$ de classe $C^{n+1}$ sur $\mathbb R$,

$$\boxed{\forall x \in \mathbb{R},\quad g(x) = \sum_{k=0}^{n} \frac{g^{(k)}(0)}{k!}\, x^k + \int_0^x \frac{(x-t)^n}{n!}\, g^{(n+1)}(t)\,\mathrm{d}t}$$

**b)** Par récurrence sur $k$ : pour $k = 0$ c'est évident. Si $\cos^{(k)}(x) = \cos(x + k\frac{\pi}{2})$, alors :

$$\cos^{(k+1)}(x) = -\sin\Bigl(x + k\frac{\pi}{2}\Bigr) = \cos\Bigl(x + k\frac{\pi}{2} + \frac{\pi}{2}\Bigr) = \cos\Bigl(x + (k+1)\frac{\pi}{2}\Bigr)$$

$$\boxed{\forall k \in \mathbb{N},\ \forall x \in \mathbb{R},\quad \cos^{(k)}(x) = \cos\Bigl(x + k\frac{\pi}{2}\Bigr)}$$

**c)** En évaluant en $0$ : $\cos^{(k)}(0) = \cos(k\frac{\pi}{2})$, qui vaut $0$ si $k$ est impair, et $(-1)^{k/2}$ si $k = 2m$ est pair :

$$\boxed{\cos^{(k)}(0) = \begin{cases} 0 & \text{si } k \text{ est impair} \\ (-1)^{k/2} & \text{si } k \text{ est pair} \end{cases}}$$

**d)** D'après **a)** appliqué à $g = \cos$ (qui est $C^\infty$) :

$$\cos(x) - \sum_{k=0}^{n} \frac{\cos^{(k)}(0)}{k!}\, x^k = \int_0^x \frac{(x-t)^n}{n!}\, \cos^{(n+1)}(t)\,\mathrm{d}t$$

Comme $|\cos^{(n+1)}(t)| = |\cos(t + (n+1)\frac{\pi}{2})| \leqslant 1$, on majore (pour $x \geqslant 0$ ; le cas $x < 0$ se traite en remplaçant $t$ par $-t$) :

$$\left|\int_0^x \frac{(x-t)^n}{n!}\, \cos^{(n+1)}(t)\,\mathrm{d}t\right| \leqslant \int_0^{|x|} \frac{(|x|-t)^n}{n!}\,\mathrm{d}t = \frac{|x|^{n+1}}{(n+1)!}$$

$$\boxed{\left|\cos(x) - \sum_{k=0}^{n} \frac{\cos^{(k)}(0)}{k!}\, x^k\right| \leqslant \frac{|x|^{n+1}}{(n+1)!}}$$

**e)** Pour $x$ fixé, la série $\sum_{k=0}^{+\infty} |x|^k/k!$ converge vers $e^{|x|}$. Son terme général tend donc vers zéro, ce qui donne $\frac{|x|^{n+1}}{(n+1)!}\to 0$. En prenant $n=2m$ dans **d)** et en utilisant **c)**, seuls les termes d'indice pair subsistent :

$$\left|\cos(x) - \sum_{k=0}^{m} \frac{(-1)^k x^{2k}}{(2k)!}\right| \leqslant \frac{|x|^{2m+1}}{(2m+1)!}$$

Le majorant tend vers zéro lorsque $m\to +\infty$. Les sommes partielles de la série convergent donc vers $\cos(x)$ : la série converge et

$$\boxed{\forall x \in \mathbb{R},\quad \cos(x) = \sum_{k=0}^{+\infty} \frac{(-1)^k x^{2k}}{(2k)!}}$$

**f)** Pour $x\neq 0$, soustrayons à $1$ la série de **e)**. Son terme d'indice $0$ s'annule avec $1$ et les autres changent de signe.

$$1 - \cos(x) = \sum_{k=1}^{+\infty} \frac{(-1)^{k-1} x^{2k}}{(2k)!}$$

et après division par $x^2$ (licite car $x \neq 0$) :

$$\boxed{\frac{1 - \cos(x)}{x^2} = \sum_{n=1}^{+\infty} \frac{(-1)^{n-1} x^{2n-2}}{(2n)!}}$$

### Q11
#### Solution
**a)** D'après Q8(d), $M^{2n+1} = (-1)^n M$ pour tout $n \in \mathbb{N}$ et $M^{2n} = (-1)^{n-1} M^2$ pour tout $n \geqslant 1$. Donc, pour $N \in \mathbb{N}^*$ :

$$\boxed{\sum_{n=0}^{N} \frac{M^{2n+1}}{(2n+1)!} = \sum_{n=0}^{N} \frac{(-1)^n}{(2n+1)!}\, M}$$

$$\boxed{\sum_{n=1}^{N} \frac{M^{2n}}{(2n)!} = \sum_{n=1}^{N} \frac{(-1)^{n-1}}{(2n)!}\, M^2}$$

**b)** Les sommes partielles des valeurs absolues sont majorées par $\sum_{k=0}^{+\infty}1/k!=e$, car elles ne retiennent que les indices impairs ou les indices pairs strictement positifs. En prenant $x=1$ dans la formule du sinus admise et dans Q10(f), on obtient

$$\sum_{n=0}^{+\infty} \frac{(-1)^n}{(2n+1)!} = \sin(1)$$

$$\sum_{n=1}^{+\infty} \frac{(-1)^{n-1}}{(2n)!} = 1 - \cos(1)$$

En passant à la limite $N \to +\infty$ dans **a)** :

$$\boxed{\sum_{n=0}^{+\infty} \frac{M^{2n+1}}{(2n+1)!} = \alpha M \ \text{ avec } \alpha = \sin(1)}$$

$$\boxed{\sum_{n=1}^{+\infty} \frac{M^{2n}}{(2n)!} = \beta M^2 \ \text{ avec } \beta = 1 - \cos(1)}$$

**c)** Par définition de $\exp(M)$ :

$$\boxed{\exp(M) = I_3 + \sin(1)\, M + (1 - \cos(1))\, M^2}$$

L'endomorphisme $\exp(f)$ a pour matrice $\exp(M)$ dans $B$, donc, les applications $x \mapsto x$, $x \mapsto f(x)$, $x \mapsto f^2(x)$ correspondant aux matrices $I_3$, $M$, $M^2$ :

$$\boxed{\exp(f) = \mathrm{id}_{\mathbb{R}^3} + \sin(1)\, f + (1 - \cos(1))\, f^2}$$

## Partie IV — L'endomorphisme $g = \exp(f)$ : une rotation

### Q12
#### Solution
Comme $u=v\wedge w$, la seconde formule de Q5 donne, pour tout $z\in\mathbb R^3$,

$$f(z)=(v\wedge w)\wedge z=\langle v,z\rangle w-\langle w,z\rangle v.$$

La base $U$ est orthonormée, donc $\langle v,w\rangle=0$ et $\|v\|=\|w\|=1$. Pour $z=v$ puis $z=w$, on obtient

$$\boxed{f(v) = u \wedge v = w}$$

$$\boxed{f(w) = u \wedge w = -v}$$

### Q13
#### Solution
Par linéarité de $f$ et d'après Q12 :

$$\boxed{f^2(v) = f(w) = -v}$$

$$\boxed{f^2(w) = f(-v) = -f(v) = -w}$$

### Q14
#### Solution
On a $f(u) = 0$ et $f^2(u) = 0$ (Q6(b)), donc :

$$\boxed{g(u) = u}$$

Puis, d'après Q12 et Q13 :

$$g(v) = v + \sin(1) f(v) + (1 - \cos(1)) f^2(v) = v + \sin(1) w - (1 - \cos(1)) v$$

$$\boxed{g(v) = \cos(1)\, v + \sin(1)\, w}$$

$$g(w) = w + \sin(1) f(w) + (1 - \cos(1)) f^2(w) = w - \sin(1) v - (1 - \cos(1)) w$$

$$\boxed{g(w) = -\sin(1)\, v + \cos(1)\, w}$$

### Q15
#### Solution
**a)** Les colonnes de la matrice de $g$ dans la base $U = (u, v, w)$ sont les coordonnées de $g(u)$, $g(v)$, $g(w)$ dans $U$, données par Q14 :

$$\boxed{G = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos(1) & -\sin(1) \\ 0 & \sin(1) & \cos(1) \end{pmatrix}}$$

**b)** On a $G^T = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos(1) & \sin(1) \\ 0 & -\sin(1) & \cos(1) \end{pmatrix}$, puis en développant (avec $\cos^2(1) + \sin^2(1) = 1$ et les termes croisés qui se compensent) :

$$\boxed{G^T\, G = I_3}$$

Ainsi $G$ est orthogonale et $G^{-1}=G^T$. Soient $X$ et $Y$ les colonnes des coordonnées de $x$ et $y$ dans la base orthonormée $U$. On a

$$
\begin{aligned}
\langle g(x),g(y)\rangle
&=X^T G^T G Y\\
&=X^T Y\\
&=\langle x,y\rangle.
\end{aligned}
$$

Donc **$g$ est un endomorphisme orthogonal**. Il conserve aussi la norme, en prenant $y=x$.

De plus, $g(u)=u$ et les formules d'addition donnent, pour tout réel $t$,

$$g(\cos(t)v+\sin(t)w)=\cos(t+1)v+\sin(t+1)w.$$

On reconnaît la **rotation d'axe dirigé par $u$ et d'angle $1$ radian**, l'angle étant mesuré de $v$ vers $w$.

## Bilan

- **Exercice (probabilités)** : pour $Y = g(X)$ avec $g(x)=x^2+1$ et $X$ de loi normale centrée réduite, revenir à la définition $F_Y(y) = P(g(X) \leqslant y)$ et discuter selon le signe de $y - 1$ ; la densité s'obtient en dérivant $F_Y$ par morceaux ($\Phi(-a) = 1 - \Phi(a)$, $\Phi(0) = \frac12$). Les intégrales de Q6 et Q9 se lisent sur la densité de $Y$ (masse totale, espérance). Celle de Q7 se ramène à la densité normale par $y = t^2$, celle de Q10 à celle de Q9 par $y = 2t^2+1$ puis $y = t^2$. L'espérance de $Y$ se calcule par linéarité ($E[X^2] = 1$) ; par définition, elle vaut aussi $\int y f_Y(y)\,\mathrm{d}y$. Valeurs obtenues : $\int_1^{+\infty} \frac{e^{-(y-1)/2}}{\sqrt{y-1}}\,\mathrm{d}y = \sqrt{2\pi}$, $\int_0^{+\infty} \frac{e^{-y}}{\sqrt{y}}\,\mathrm{d}y = \sqrt{\pi}$, $\int_1^{+\infty} \sqrt{y-1}\,e^{-(y-1)/2}\,\mathrm{d}y = \sqrt{2\pi}$, $\int_0^{+\infty} \sqrt{y}\,e^{-y}\,\mathrm{d}y = \frac{\sqrt{\pi}}{2}$, $E[Y] = 2$.
- **Partie I (produit vectoriel)** : bilinéarité et antisymétrie de $\wedge$ (Q3), $x \wedge a = 0 \iff x \in \mathrm{Vect}(a)$ pour $a \neq 0$ (Q4), orthogonalité de $x$ et $y$ à $x \wedge y$, et **double produit vectoriel** $x \wedge (y \wedge z) = \langle x, z\rangle y - \langle x, y\rangle z$ (Q5) — le produit vectoriel n'est pas associatif (Q2).
- **Partie II (endomorphismes)** : pour $u$ unitaire, $f(x) = u \wedge x$ a pour matrice $M$ antisymétrique, $\ker f = \mathrm{Vect}(u)$, rang 2, $\mathrm{sp}_{\mathbb{R}}(M) = \{0\}$, non diagonalisable sur $\mathbb{R}$ ; la projection $p(x) = x - \langle u,x\rangle u$ a pour matrice $P = I_3 - u\,u^T$ (projection orthogonale sur $u^\perp$, spectre $\{0,1\}$, diagonalisable) ; **$M^2 = -P$**, d'où $M^3 = -M$, $M^4 = -M^2$ et par récurrence $M^{2n+1} = (-1)^n M$, $M^{2n+2} = (-1)^n M^2$.
- **Partie III (analyse)** : Taylor avec reste intégral (récurrence + IPP), dérivées de cosinus $\cos^{(k)}(x) = \cos(x + k\pi/2)$, reste majoré par $\frac{|x|^{n+1}}{(n+1)!}$, d'où la série entière $\cos(x) = \sum \frac{(-1)^k x^{2k}}{(2k)!}$ ; en évaluant les séries du sinus et du cosinus en $1$ et en utilisant Q8(d) : $\exp(M) = I_3 + \sin(1) M + (1 - \cos(1)) M^2$.
- **Partie IV (géométrie)** : dans une base orthonormée $U = (u,v,w)$ avec $v \wedge w = u$, on a $f(v) = w$, $f(w) = -v$ ; alors $g = \mathrm{id} + \sin(1) f + (1-\cos(1)) f^2$ a pour matrice $G = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos 1 & -\sin 1 \\ 0 & \sin 1 & \cos 1 \end{pmatrix}$, qui vérifie $G^T G = I_3$ : **$g$ est la rotation d'axe $\mathrm{Vect}(u)$ et d'angle $1$ radian**.
