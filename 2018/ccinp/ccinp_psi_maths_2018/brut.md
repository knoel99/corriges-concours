# CCINP PSI — Maths 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière PSI, session 2018 (lundi 30 avril 2018, 14 h – 18 h, calculatrices interdites). Le sujet comporte **deux problèmes indépendants**, soit **44 questions** au total.

- **Problème 1** — autour de l'équation d'Euler $x^2 y'' + a x y' + b y = 0$. La partie I est une partie d'algèbre linéaire : les endomorphismes $\Delta : P \mapsto X P'$, $\Phi$ et $\phi$ de $\mathbb{R}_n[X]$, leurs matrices dans la base canonique et leurs noyaux (Q1–Q12). La partie II détermine les solutions de l'équation sur $]0,+\infty[$ et $]-\infty,0[$ par le changement de variable $x = e^t$ (Q13–Q18). La partie III traite l'équation de Bessel d'ordre zéro $x^2 y'' + x y' + x^2 y = 0$ : solution développable en série entière $J_0$, inverse d'une série entière non nulle en 0, puis ensemble complet des solutions sur $]0, R[$ (Q19–Q30).
- **Problème 2** — preuve élémentaire d'un cas particulier de la loi forte des grands nombres : si $X$ est une variable aléatoire discrète à valeurs dans $[-1,1]$, centrée, et si $(X_i)_{i \ge 1}$ est une suite de variables mutuellement indépendantes de même loi que $X$, alors $S_n = \frac{X_1 + \cdots + X_n}{n}$ tend presque sûrement vers 0. Outils : inégalité de Markov, majoration du moment exponentiel $E e^{tX} \le \mathrm{ch}(t) \le e^{t^2/2}$, lemme de Borel–Cantelli (Q31–Q44).

**Limite de la source** : le sujet a été lu dans un texte extrait de PDF où quelques formules d'affichage sont mal reconnues (définition de $g_a$ en Q35, récurrence de Q20, affichages de Q34 et Q38). Elles ont été reconstituées à partir des indications internes de l'énoncé (par exemple $g_a(-1) = g_a(1) = 0$ et la conclusion de Q36). Aucune donnée numérique n'est inventée ; le détail est dans la revue.

## Problème 1 — Équation d'Euler et équation de Bessel

## Partie I — Endomorphismes de $\mathbb{R}_n[X]$

### Q1
#### Solution
Pour $k \in \llbracket 0, n \rrbracket$ :

$$\boxed{\Delta(X^k) = X \cdot (X^k)' = k X^k}$$

### Q2
#### Solution
Pour $P \in \mathbb{R}[X]$, $(\Delta - \mathrm{Id})(P) = X P' - P$, donc

$$\Delta\bigl((\Delta - \mathrm{Id})(P)\bigr) = X (X P' - P)' = X (P' + X P'' - P') = X^2 P''$$

c'est-à-dire $X^2 P'' = \Delta \circ (\Delta - \mathrm{Id})(P)$ pour tout $P$.

### Q3
#### Solution
Si $P \in \mathbb{R}_n[X]$, alors $\deg P \le n$ (ou $P = 0$). Si $P$ est non nul et non constant, $\deg \Delta(P) = \deg (X P') = 1 + \deg P' \le 1 + (n-1) = n$ ; si $P$ est constant, $\Delta(P) = 0 \in \mathbb{R}_n[X]$. Dans tous les cas :

$$\boxed{\Delta(P) \in \mathbb{R}_n[X]}$$

### Q4
#### Solution
D'après Q1, chaque vecteur de la base canonique est vecteur propre de $\Delta_n$ : $\Delta_n(X^k) = k X^k$. La matrice de $\Delta_n$ dans $(1, X, \dots, X^n)$ est donc diagonale :

$$
M_{\Delta_n} = \begin{pmatrix}
0 & & & \\
& 1 & & \\
& & \ddots & \\
& & & n
\end{pmatrix} = \mathrm{diag}(0, 1, \dots, n)
$$

### Q5
#### Solution
Pour $P \in \mathbb{R}[X]$, $\Delta^2(P) = \Delta(X P') = X (P' + X P'') = X P' + X^2 P''$. Donc

$$\Phi(P) = X^2 P'' + a X P' = \Delta^2(P) + (a-1) \Delta(P)$$

soit $\Phi = \Delta^2 + (a-1)\Delta = \Delta \circ (\Delta + (a-1)\,\mathrm{Id})$. Comme $\Delta$ est un endomorphisme de $\mathbb{R}[X]$, $\Phi$ est un endomorphisme de $\mathbb{R}[X]$.

### Q6
#### Solution
D'après Q3, $\mathbb{R}_n[X]$ est stable par $\Delta$. Comme $\Phi$ est un polynôme en $\Delta$ (Q5), $\Phi(\mathbb{R}_n[X]) \subset \mathbb{R}_n[X]$. L'application induite

$$\Phi_n = \Delta_n^2 + (a-1) \Delta_n$$

est donc un endomorphisme de $\mathbb{R}_n[X]$.

### Q7
#### Solution
Dans la base canonique, $\Delta_n$ est diagonale à valeurs propres $0, 1, \dots, n$, deux à deux distinctes (Q4). D'après Q6, $\Phi_n = \Delta_n^2 + (a-1)\Delta_n$ est alors diagonale dans cette même base, avec les valeurs propres $k(k + a - 1)$ pour $k \in \llbracket 0, n \rrbracket$. En particulier :

$$\boxed{\Phi_n \text{ est diagonalisable (diagonale dans la base canonique)}}$$

### Q8
#### Solution
On a $\phi(P) = X^2 P'' + a X P' + b P = \Phi(P) + b P$, donc

$$\phi = \Phi + b\,\mathrm{Id} = \Delta^2 + (a-1)\Delta + b\,\mathrm{Id}$$

$\mathbb{R}_n[X]$ est stable par $\Delta$ et par $\mathrm{Id}$, donc par $\phi$. L'endomorphisme induit est

$$\boxed{\phi_n = \Delta_n^2 + (a-1)\Delta_n + b\,\mathrm{Id}_n = \Phi_n + b\,\mathrm{Id}_n}$$

### Q9
#### Solution
Dans la base canonique (base propre pour $\Delta_n$, donc pour $\phi_n$), la matrice de $\phi_n$ est diagonale, de coefficients $\lambda_k = k^2 + (a-1)k + b$ :

$$
M_{\phi_n} = \begin{pmatrix}
b & & & \\
& a + b & & \\
& & \ddots & \\
& & & n^2 + (a-1)n + b
\end{pmatrix}
$$

### Q10
#### Solution
Si $m_1, m_2 \in \llbracket 0, n \rrbracket$ sont racines de (1), alors $s^2 + (a-1)s + b = (s - m_1)(s - m_2)$, donc $\lambda_k = (k - m_1)(k - m_2)$. Comme la matrice de $\phi_n$ est diagonale, $\lambda_k = 0$ exactement pour $k \in \{m_1, m_2\}$, d'où

$$\boxed{\ker \phi_n = \mathrm{Vect}\bigl(X^{m_1}, X^{m_2}\bigr)}$$

(de dimension 2 si $m_1 \ne m_2$, et 1 si $m_1 = m_2$, auquel cas $\ker \phi_n = \mathrm{Vect}(X^{m_1})$).

### Q11
#### Solution
Si $m \in \llbracket 0, n \rrbracket$ est la seule racine entière de (1) dans $\llbracket 0, n \rrbracket$, alors $\lambda_k = 0 \iff k = m$ pour $k \in \llbracket 0, n \rrbracket$, donc

$$\boxed{\ker \phi_n = \mathrm{Vect}(X^m)}$$

### Q12
#### Solution
Soit $P = \sum_{k=0}^{d} p_k X^k \in \mathbb{R}[X]$. Alors $\phi(P) = \sum_{k=0}^{d} p_k \lambda_k X^k$ avec $\lambda_k = k^2 + (a-1)k + b$, donc $\phi(P) = 0$ si et seulement si $p_k \lambda_k = 0$ pour tout $k$. Ainsi $P$ est combinaison linéaire des $X^m$ pour les racines entières naturelles $m$ de (1). L'équation (1) ayant au plus deux racines réelles :

$$\boxed{\ker \phi = \mathrm{Vect}\bigl( X^m : m \in \mathbb{N},\ m^2 + (a-1)m + b = 0 \bigr)}$$

C'est un sous-espace vectoriel de dimension finie, de dimension le nombre de racines de (1) dans $\mathbb{N}$, donc

$$\boxed{\dim \ker \phi \in \{0, 1, 2\}}$$

## Partie II — L'équation différentielle $x^2 y'' + a x y' + b y = 0$

### Q13
#### Solution
Sur $I = ]0, +\infty[$ (resp. $J = ]-\infty, 0[$), $x \ne 0$ et (2) s'écrit sous forme résolue

$$y'' = -\frac{a}{x} y' - \frac{b}{x^2} y$$

équation linéaire du second ordre à coefficients continus sur l'intervalle $I$ (resp. $J$). Par le théorème de Cauchy linéaire : l'ensemble des solutions de (2) sur $I$ est un $\mathbb{R}$-espace vectoriel **de dimension 2**, et pour tout $(x_0, y_0, y_0') \in I \times \mathbb{R}^2$ il existe une unique solution telle que $y(x_0) = y_0$ et $y'(x_0) = y_0'$. Même énoncé sur $J$.

### Q14
#### Solution
Soit $y$ solution de (2) sur $I$ et $g = y \circ \exp$, c'est-à-dire $g(t) = y(e^t)$ pour $t \in \mathbb{R}$. Alors

$$g'(t) = e^t y'(e^t), \qquad g''(t) = e^{2t} y''(e^t) + e^t y'(e^t)$$

En posant $x = e^t$, il vient

$$g''(t) + (a-1) g'(t) + b g(t) = e^{2t} \left( y''(x) + \frac{a}{x} y'(x) + \frac{b}{x^2} y(x) \right) = 0$$

car $y$ résout (2) en $x = e^t$. Donc $g$ est solution de (3) $u'' + (a-1)u' + bu = 0$ sur $\mathbb{R}$.

### Q15
#### Solution
Réciproquement, soit $g$ solution de (3) sur $\mathbb{R}$ et $y = g \circ \ln$ sur $I$. Alors

$$y'(x) = \frac{g'(\ln x)}{x}, \qquad y''(x) = \frac{g''(\ln x)}{x^2} - \frac{g'(\ln x)}{x^2}$$

d'où

$$x^2 y''(x) + a x y'(x) + b y(x) = g''(\ln x) + (a-1) g'(\ln x) + b g(\ln x) = 0$$

Donc $g \circ \ln$ est solution de (2) sur $I$.

### Q16
#### Solution
**Cas $a = 3$, $b = 1$.** L'équation (3) s'écrit $u'' + 2u' + u = 0$, d'équation caractéristique $r^2 + 2r + 1 = (r+1)^2 = 0$, racine double $-1$. Les solutions de (3) sur $\mathbb{R}$ sont $u(t) = (\lambda + \mu t) e^{-t}$. Par Q14–Q15 ($y = u \circ \ln$, donc $e^{-t} = 1/x$), les solutions de (2) sur $I$ sont :

$$\boxed{y(x) = \frac{\lambda + \mu \ln x}{x}, \qquad (\lambda, \mu) \in \mathbb{R}^2}$$

**Cas $a = 1$, $b = 4$.** L'équation (3) s'écrit $u'' + 4u = 0$, de racines $\pm 2i$. Les solutions de (3) sont $u(t) = \lambda \cos(2t) + \mu \sin(2t)$, d'où les solutions de (2) sur $I$ :

$$\boxed{y(x) = \lambda \cos(2 \ln x) + \mu \sin(2 \ln x), \qquad (\lambda, \mu) \in \mathbb{R}^2}$$

### Q17
#### Solution
On suppose $a = 1$, $b = -4$. Soit $y$ solution de (2) sur $J$ et $h = y \circ (-\exp)$, c'est-à-dire $h(t) = y(-e^t)$. En posant $x = -e^t$ (de sorte que $\frac{dx}{dt} = -e^t = x$) :

$$h'(t) = x y'(x), \qquad h''(t) = x y'(x) + x^2 y''(x)$$

d'où

$$h''(t) - 4 h(t) = x^2 y''(x) + x y'(x) - 4 y(x) = 0$$

car $y$ résout (2) avec $a = 1$, $b = -4$. Ainsi $h$ est solution sur $\mathbb{R}$ de (3), qui vaut ici $u'' - 4u = 0$.

### Q18
#### Solution
Toujours $a = 1$, $b = -4$. L'équation (3) est $u'' - 4u = 0$, de solutions $u(t) = \lambda e^{2t} + \mu e^{-2t}$.

- Sur $I$ (Q14–Q15) : $y(x) = A x^2 + B x^{-2}$.
- Sur $J$ (Q17) : $y(x) = h(\ln(-x)) = \lambda' (-x)^2 + \mu' (-x)^{-2} = A' x^2 + B' x^{-2}$.

Soit $y$ de classe $C^2$ sur $\mathbb{R}$, solution de (2). Sur $I$, $y(x) = A x^2 + B x^{-2}$ ; la continuité en 0 impose $B = 0$ (sinon $y$ n'est pas bornée au voisinage de $0^+$). De même $B' = 0$ sur $J$. L'équation en $x = 0$ donne $-4 y(0) = 0$, donc $y(0) = 0$. Il reste $y(x) = A x^2$ sur $I$ et $y(x) = A' x^2$ sur $J$ ; la continuité de $y''$ en 0 impose $2A = 2A'$, soit $A = A'$. Réciproquement, $x \mapsto A x^2$ est $C^2$ sur $\mathbb{R}$ et résout (2) partout. Finalement :

$$\boxed{\text{Solutions de (2) de classe } C^2 \text{ sur } \mathbb{R} :\ y(x) = A x^2,\quad A \in \mathbb{R}}$$

(sous-espace vectoriel de dimension 1).

## Partie III — L'équation de Bessel $x^2 y'' + x y' + x^2 y = 0$

### Q19
#### Solution
Le **rayon de convergence** de la série entière $\sum_{k \ge 0} c_k x^k$ est

$$R = \sup \bigl\{ r \ge 0 : \text{la suite } (|c_k| r^k)_{k \ge 0} \text{ est bornée} \bigr\} \in [0, +\infty]$$

La série converge absolument pour $|x| < R$ et diverge pour $|x| > R$. Formule de Hadamard : $R = \dfrac{1}{\limsup_{k \to \infty} |c_k|^{1/k}}$ (avec les conventions $1/0 = +\infty$, $1/+\infty = 0$).

### Q20
#### Solution
On écrit $J_0(x) = \sum_{k \ge 0} c_k x^k$ et on dérive terme à terme sur $]-R, R[$ :

$$x^2 J_0''(x) = \sum_{k \ge 0} k(k-1) c_k x^k, \qquad x J_0'(x) = \sum_{k \ge 0} k c_k x^k, \qquad x^2 J_0(x) = \sum_{k \ge 2} c_{k-2} x^k$$

En sommant et en identifiant le coefficient de $x^k$ (unicité des coefficients d'une série entière) : $k^2 c_k + c_{k-2} = 0$ pour tout $k$ (avec $c_{-1} = c_{-2} = 0$). Pour $k = 0$ : $0 = 0$ ; pour $k = 1$ : $c_1 = 0$. Par récurrence, $c_{2k+1} = 0$ et $c_{2k} = -\dfrac{c_{2k-2}}{4k^2}$, d'où avec $c_0 = 1$ :

$$\boxed{c_{2k+1} = 0 \quad (k \in \mathbb{N}), \qquad c_{2k} = \frac{(-1)^k}{4^k (k!)^2} \quad (k \in \mathbb{N})}$$

### Q21
#### Solution
Pour les termes non nuls, $\left| \dfrac{c_{2k+2}}{c_{2k}} \right| = \dfrac{1}{4(k+1)^2} \xrightarrow[k \to \infty]{} 0$. Par la règle de d'Alembert pour les séries entières :

$$\boxed{R = +\infty}$$

(la fonction $J_0$ est donc définie et $C^\infty$ sur $\mathbb{R}$ entier).

### Q22
#### Solution
Si $(J_0, f)$ est liée dans l'espace des fonctions $C^2$ sur $]0, r[$, il existe $(\alpha, \beta) \ne (0,0)$ tel que $\alpha J_0 + \beta f = 0$ sur $]0, r[$. Si $\beta = 0$, alors $\alpha J_0 = 0$ avec $\alpha \ne 0$, impossible car $J_0(0) = c_0 = 1 \ne 0$. Donc $\beta \ne 0$ et $f = -\frac{\alpha}{\beta} J_0$ sur $]0, r[$. Or $J_0$ est continue sur $\mathbb{R}$ (série entière de rayon $+\infty$), donc bornée au voisinage de 0 ; il en est de même de $f$. **Conclusion : $f$ est bornée au voisinage de 0.**

### Q23
#### Solution
Le produit de Cauchy des deux séries donne, pour $x$ dans le domaine commun de convergence absolue :

$$\left( \sum_{k \ge 0} \alpha_k x^k \right) \left( \sum_{k \ge 0} \beta_k x^k \right) = \sum_{n \ge 0} \left( \sum_{k=0}^{n} \alpha_k \beta_{n-k} \right) x^n$$

L'égalité à la série constante 1 impose : coefficient de $x^0$ : $\alpha_0 \beta_0 = 1$, soit $\beta_0 = 1$ (car $\alpha_0 = 1$) ; et pour tout $n \ge 1$ :

$$\boxed{\beta_0 = 1, \qquad \sum_{k=0}^{n} \alpha_k \beta_{n-k} = 0 \quad \text{pour tout } n \in \mathbb{N}^*}$$

### Q24
#### Solution
Puisque $r < R_\alpha$, la série $\sum \alpha_k r^k$ converge, donc son terme général tend vers 0 : la suite $(\alpha_k r^k)_k$ est bornée. Il existe donc $M > 0$ tel que pour tout $k \in \mathbb{N}$ :

$$\boxed{|\alpha_k| \le \frac{M}{r^k}}$$

(quitte à prendre $M$ plus grand, on peut supposer $M \ge |\alpha_0| = 1$).

### Q25
#### Solution
**Unicité.** Dans (5), $\beta_0 = 1$ et pour $n \ge 1$, comme $\alpha_0 = 1$ : $\beta_n = -\sum_{k=1}^{n} \alpha_k \beta_{n-k}$, ce qui détermine $\beta_n$ de façon unique par récurrence.

**Majoration.** Montrons par récurrence forte que pour tout $n \ge 1$ : $|\beta_n| \le \dfrac{M(M+1)^{n-1}}{r^n}$. Pour $n = 1$ : $|\beta_1| = |\alpha_1 \beta_0| = |\alpha_1| \le \dfrac{M}{r}$. Soit $n \ge 2$ et supposons la propriété vraie aux rangs $1, \dots, n-1$. Alors, avec $|\beta_0| = 1 \le M$ et Q24 :

$$|\beta_n| \le \sum_{k=1}^{n} |\alpha_k|\, |\beta_{n-k}| \le \sum_{k=1}^{n} \frac{M}{r^k} |\beta_{n-k}|$$

Le terme $k = n$ vaut $\frac{M}{r^n}$ ; pour $1 \le k \le n-1$, $|\beta_{n-k}| \le \frac{M(M+1)^{n-k-1}}{r^{n-k}}$, donc

$$|\beta_n| \le \frac{M}{r^n} + \sum_{k=1}^{n-1} \frac{M^2 (M+1)^{n-k-1}}{r^n} = \frac{1}{r^n} \left[ M + M^2 \sum_{j=0}^{n-2} (M+1)^j \right]$$

$$= \frac{1}{r^n} \left[ M + M^2 \cdot \frac{(M+1)^{n-1} - 1}{M} \right] = \frac{M (M+1)^{n-1}}{r^n}$$

ce qui achève la récurrence :

$$\boxed{|\beta_k| \le \frac{M(M+1)^{k-1}}{r^k} \quad \text{pour tout } k \in \mathbb{N}^*}$$

### Q26
#### Solution
Pour $k \ge 1$, la majoration de Q25 donne

$$|\beta_k|^{1/k} \le \frac{\bigl( M (M+1)^{k-1} \bigr)^{1/k}}{r} \xrightarrow[k \to \infty]{} \frac{M+1}{r}$$

donc $\limsup_{k} |\beta_k|^{1/k} \le \frac{M+1}{r} < +\infty$. Par la formule de Hadamard (Q19) :

$$\boxed{R_\beta = \frac{1}{\limsup |\beta_k|^{1/k}} \ge \frac{r}{M+1} > 0}$$

### Q27
#### Solution
Soit $y = \lambda J_0$ avec $\lambda \in C^2(]0, r[)$. En substituant dans (4) et en utilisant $x^2 J_0'' + x J_0' + x^2 J_0 = 0$ :

$$x^2 y'' + x y' + x^2 y = x^2 \lambda'' J_0 + x (2 x J_0' + J_0) \lambda'$$

Or on vérifie l'identité

$$(x J_0(x)^2 \lambda'(x))' = \frac{J_0(x)}{x} \Bigl[ x^2 \lambda''(x) J_0(x) + x (2 x J_0'(x) + J_0(x)) \lambda'(x) \Bigr]$$

Sur $]0, r[$, $x > 0$ et $J_0$ est continue avec $J_0(0) = 1 \ne 0$, donc ses zéros sont isolés : les deux fonctions continues entre accolades sont nulles simultanément. Par conséquent :

$$\boxed{y = \lambda J_0 \text{ solution de (4) sur } ]0,r[ \iff x \mapsto x J_0(x)^2 \lambda'(x) \text{ a une dérivée nulle sur } ]0,r[}$$

### Q28
#### Solution
$J_0^2$ est le produit de Cauchy de $J_0$ par elle-même : $J_0(x)^2 = \sum_{n \ge 0} d_n x^n$ avec $d_n = \sum_{k=0}^{n} c_k c_{n-k}$. Les deux facteurs étant des séries entières (rayon $+\infty$), le produit est une série entière de rayon $+\infty$. De plus $d_0 = c_0^2 = 1$ :

$$\boxed{J_0^2 = \sum_{n \ge 0} d_n x^n \text{ de rayon } +\infty, \qquad J_0(0)^2 = 1}$$

### Q29
#### Solution
Appliquons Q23–Q26 à la série $\sum \alpha_k x^k = J_0(x)^2$ (on a $\alpha_0 = J_0(0)^2 = 1$ et $R_\alpha = +\infty$, Q28) : il existe une série entière $\sum_{k \ge 0} \beta_k x^k$, de rayon $R_\beta > 0$ et avec $\beta_0 = 1$, telle que $J_0(x)^2 \sum_{k \ge 0} \beta_k x^k = 1$ sur $]-R_\beta, R_\beta[$. Pour $x \in ]0, R_\beta[$, posons

$$
\lambda(x) = \ln x + \sum_{k \ge 1} \frac{\beta_k}{k} x^k
$$

Alors $\lambda'(x) = \frac{1}{x} + \sum_{k \ge 1} \beta_k x^{k-1} = \frac{1}{x} \left( 1 + \sum_{k \ge 1} \beta_k x^k \right) = \frac{1}{x J_0(x)^2}$, donc $x J_0(x)^2 \lambda'(x) = 1$ est constante, de dérivée nulle. Par Q27, $y = \lambda J_0$ est solution de (4) sur $]0, R_\beta[$. En écrivant $y = \eta + J_0 \ln$ avec

$$
\eta(x) = J_0(x) \sum_{k \ge 1} \frac{\beta_k}{k} x^k
$$

produit de deux séries entières, $\eta$ est somme d'une série entière de rayon $R_\eta = R_\beta > 0$ :

$$\boxed{x \mapsto \eta(x) + J_0(x) \ln x \text{ est solution de (4) sur } ]0, R_\eta[,\quad R_\eta > 0}$$

### Q30
#### Solution
Sur $]0, R_\eta[$, l'équation (4) s'écrit $y'' + \frac{1}{x} y' + y = 0$ : équation linéaire du second ordre à coefficients continus, donc par Q13 son espace de solutions est de dimension 2. On connaît deux solutions : $J_0$ et $y_1 = \eta + J_0 \ln$. Leur wronskien est

$$W(x) = J_0 y_1' - J_0' y_1 = J_0 \eta' - J_0' \eta + \frac{J_0^2}{x}$$

Comme $J_0(0) = 1$, $J_0'(0) = c_1 = 0$ et $\eta(0) = 0$, on a $W(x) \sim \frac{1}{x} \to +\infty$ quand $x \to 0^+$, donc $W \not\equiv 0$ : la famille $(J_0, y_1)$ est libre. C'est donc une base de l'espace des solutions, et :

$$\boxed{\text{Solutions de (4) sur } ]0, R_\eta[ :\quad y = A J_0 + B (\eta + J_0 \ln),\ \ (A, B) \in \mathbb{R}^2}$$

## Problème 2 — Convergence presque sûre des moyennes empiriques

### Q31
#### Solution
$X$ est à valeurs dans $[-1, 1]$, donc $|X| \le 1$ presque sûrement. Alors

$$E|X| = \sum_{x \in [-1,1]} |x|\, P(X = x) \le \sum_{x \in [-1,1]} P(X = x) = 1 < +\infty$$

donc $X$ admet une espérance $E(X) = \sum_x x P(X=x)$, la série étant absolument convergente.

### Q32
#### Solution
**Inégalité de Markov.** Si $Y \ge 0$ est une variable aléatoire discrète admettant une espérance et $a > 0$, alors

$$\boxed{P(Y \ge a) \le \frac{E(Y)}{a}}$$

*Démonstration, cas où $Y$ prend un nombre fini de valeurs :* $a \mathbf{1}_{\{Y \ge a\}} \le Y$ (car $Y \ge 0$), donc en passant à l'espérance $a P(Y \ge a) \le E(Y)$. *Cas discret quelconque :* la série $\sum_y y P(Y=y)$ converge absolument puisque $E(Y) < +\infty$, donc

$$E(Y) = \sum_{y} y P(Y=y) \ge \sum_{y \ge a} y P(Y=y) \ge a \sum_{y \ge a} P(Y=y) = a P(Y \ge a)$$

### Q33
#### Solution
On applique Markov (Q32) à $Y = |X| \ge 0$, qui est discrète et admet une espérance d'après Q31, avec $a = \alpha > 0$ :

$$\boxed{P(|X| \ge \alpha) \le \frac{E(|X|)}{\alpha}}$$

### Q34
#### Solution
Pour $t > 0$, $\varepsilon > 0$, $n \ge 1$ : comme $t n > 0$, $S_n \ge \varepsilon \iff t n S_n \ge t n \varepsilon \iff e^{t n S_n} \ge e^{t n \varepsilon}$. Par Markov appliqué à la variable positive $e^{t n S_n}$ :

$$P(S_n \ge \varepsilon) = P\left(e^{t n S_n} \ge e^{t n \varepsilon}\right) \le e^{-t n \varepsilon}\, E\left(e^{t n S_n}\right)$$

Or $e^{t n S_n} = e^{t(X_1 + \cdots + X_n)} = \prod_{i=1}^{n} e^{t X_i}$, et les $e^{t X_i}$ sont mutuellement indépendantes (fonctions de variables indépendantes), de même loi que $e^{tX}$, donc

$$E\left(e^{t n S_n}\right) = \prod_{i=1}^{n} E\left(e^{t X_i}\right) = \left(E e^{tX}\right)^n$$

Finalement :

$$\boxed{P(S_n \ge \varepsilon) \le \frac{\left(E e^{tX}\right)^n}{e^{t n \varepsilon}}}$$

### Q35
#### Solution
$g_a(x) = \frac{1-x}{2} a^{-1} + \frac{1+x}{2} a - a^x$ (où $a^x = e^{x \ln a}$), pour $a > 1$. $g_a$ est dérivable sur $\mathbb{R}$ comme combinaison de fonctions dérivables, et

$$g_a'(x) = \frac{a - a^{-1}}{2} - (\ln a)\, a^x, \qquad g_a''(x) = -(\ln a)^2 a^x < 0$$

car $a > 1$. Donc $g_a'$ est strictement décroissante sur $\mathbb{R}$, c'est-à-dire $g_a$ est strictement concave. De plus $g_a(-1) = a^{-1} - a^{-1} = 0$ et $g_a(1) = a - a = 0$. Une fonction concave sur $[-1,1]$ est au-dessus de sa corde, qui est ici le segment joignant $(-1, 0)$ à $(1, 0)$ : pour tout $x \in [-1, 1]$, $g_a(x) \ge 0$.

### Q36
#### Solution
Pour $t > 0$, on applique Q35 avec $a = e^t > 1$ : pour tout $x \in [-1, 1]$, $a^x \le \frac{1-x}{2} a^{-1} + \frac{1+x}{2} a$, c'est-à-dire

$$\boxed{e^{tx} \le \frac{1-x}{2} e^{-t} + \frac{1+x}{2} e^{t}}$$

### Q37
#### Solution
Comme $X \in [-1,1]$ presque sûrement, Q36 appliqué à $x = X(\omega)$ donne, presque sûrement,

$$e^{tX} \le \frac{1-X}{2} e^{-t} + \frac{1+X}{2} e^{t}$$

En prenant l'espérance et en utilisant $E(X) = 0$ :

$$E e^{tX} \le \frac{1 - E(X)}{2} e^{-t} + \frac{1 + E(X)}{2} e^{t} = \frac{e^{-t} + e^{t}}{2}$$

$$\boxed{E e^{tX} \le \mathrm{ch}(t)}$$

### Q38
#### Solution
Pour $k \in \mathbb{N}$, $(2k)! = k! \cdot (k+1)(k+2)\cdots(2k) \ge k! \cdot 2^k$ (chacun des $k$ facteurs est $\ge 2$), donc

$$\boxed{\frac{t^{2k}}{(2k)!} \le \frac{1}{k!} \left( \frac{t^2}{2} \right)^k}$$

En sommant sur $k \ge 0$ : $\mathrm{ch}(t) = \sum_{k \ge 0} \frac{t^{2k}}{(2k)!} \le \sum_{k \ge 0} \frac{(t^2/2)^k}{k!} = e^{t^2/2}$. Avec Q37 :

$$\boxed{E e^{tX} \le \mathrm{ch}(t) \le e^{t^2/2}}$$

### Q39
#### Solution
Soit $f(t) = e^{-n t \varepsilon + n t^2/2}$ sur $\mathbb{R}$. Alors $f'(t) = n(t - \varepsilon) f(t)$ : $f$ est strictement décroissante sur $]-\infty, \varepsilon[$ et strictement croissante sur $]\varepsilon, +\infty[$. Le minimum est atteint en $t = \varepsilon$ :

$$\boxed{\min_{t \in \mathbb{R}} f(t) = f(\varepsilon) = e^{-n\varepsilon^2/2}}$$

### Q40
#### Solution
D'après Q34 et Q38, pour tout $t > 0$ : $P(S_n \ge \varepsilon) \le e^{n t^2/2 - n t \varepsilon} = f(t)$. En minimisant grâce à Q39 (le point $t = \varepsilon$ est licite car $\varepsilon > 0$) :

$$\boxed{P(S_n \ge \varepsilon) \le e^{-n\varepsilon^2/2}}$$

Les variables $-X_i$ vérifient les mêmes hypothèses (valeurs dans $[-1,1]$, centrées), donc aussi $P(-S_n \ge \varepsilon) \le e^{-n\varepsilon^2/2}$. Par réunion :

$$\boxed{P(|S_n| \ge \varepsilon) \le P(S_n \ge \varepsilon) + P(-S_n \ge \varepsilon) \le 2 e^{-n\varepsilon^2/2}}$$

### Q41
#### Solution
Pour $\varepsilon > 0$, d'après Q40 :

$$\sum_{n \ge 1} P(|S_n| > \varepsilon) \le 2 \sum_{n \ge 1} e^{-n \varepsilon^2/2} = \frac{2 e^{-\varepsilon^2/2}}{1 - e^{-\varepsilon^2/2}} < +\infty$$

car $e^{-\varepsilon^2/2} \in ]0, 1[$ (série géométrique convergente). La série $\sum_n P(|S_n| > \varepsilon)$ converge.

### Q42
#### Solution
$B_n = \bigcup_{m \ge n} \{|S_m| > \varepsilon\}$ est une union dénombrable d'événements, donc $B_n$ est un événement. La suite $(B_n)_{n \ge 1}$ est décroissante, donc par continuité décroissante :

$$P\left( \bigcap_{n \ge 1} B_n \right) = \lim_{n \to \infty} P(B_n) \le \lim_{n \to \infty} \sum_{m \ge n} P(|S_m| > \varepsilon) = 0$$

car c'est le reste d'une série convergente (Q41). Ainsi

$$\boxed{P\left( \bigcap_{n \in \mathbb{N}^*} B_n \right) = 0}$$

(lemme de Borel–Cantelli).

### Q43
#### Solution
On peut écrire

$$\Omega_k = \bigcup_{n \in \mathbb{N}^*} \bigcap_{m \ge n} \left\{ |S_m| \le \frac{1}{k} \right\}$$

union et intersection dénombrables d'événements : $\Omega_k$ est un événement. De plus, $\lim_{n} S_n(\omega) = 0$ si et seulement si pour tout $k \ge 1$ il existe $n$ tel que pour tout $m \ge n$, $|S_m(\omega)| \le 1/k$. Donc

$$A = \left\{ \omega \in \Omega : \lim_{n \to +\infty} S_n(\omega) = 0 \right\} = \bigcap_{k \ge 1} \Omega_k$$

Intersection dénombrable d'événements : **$A$ est un événement.**

### Q44
#### Solution
Le complémentaire de $\Omega_k$ est $\bigcap_{n \ge 1} \bigcup_{m \ge n} \{|S_m| > 1/k\}$, qui est de probabilité nulle d'après Q42 appliqué avec $\varepsilon = 1/k$. Donc

$$A^c = \bigcup_{k \ge 1} \Omega_k^c$$

est une union dénombrable d'événements de probabilité nulle, d'où $P(A^c) = 0$ :

$$\boxed{P(A) = 1}$$

Autrement dit, $S_n \to 0$ presque sûrement : c'est le cas particulier annoncé de la loi forte des grands nombres.

## Bilan

- **Problème 1, partie I** : l'endomorphisme $\Delta : P \mapsto XP'$ est diagonal dans la base canonique de $\mathbb{R}_n[X]$ (valeurs propres $0, 1, \dots, n$) ; tout polynôme en $\Delta$ ($\Phi$, $\phi$) est alors diagonal dans cette base, avec pour valeurs propres $\lambda_k = k^2 + (a-1)k + b$. Les solutions polynomiales de l'équation d'Euler correspondent aux racines entières de $s^2 + (a-1)s + b = 0$ : $\ker \phi_n = \mathrm{Vect}(X^m)$ pour chaque racine entière $m \in \llbracket 0, n \rrbracket$, et $\dim \ker \phi \le 2$ sur $\mathbb{R}[X]$.
- **Problème 1, partie II** : sur $]0,+\infty[$ (resp. $]-\infty,0[$), le changement de variable $x = e^t$ (resp. $x = -e^t$) transforme l'équation d'Euler en une équation linéaire à coefficients constants $u'' + (a-1)u' + bu = 0$ ; les solutions sur chaque demi-droite s'en déduisent par $y = u \circ \ln$ (resp. $u \circ \ln(-x)$). Le raccordement $C^2$ en 0 (cas $a=1$, $b=-4$) ne garde que les polynômes $A x^2$ : les termes en $x^{-2}$ explosent en 0.
- **Problème 1, partie III** : pour l'équation de Bessel $x^2 y'' + xy' + x^2 y = 0$, l'ansatz série entière avec $c_0 = 1$ donne $J_0(x) = \sum (-1)^k x^{2k}/(4^k (k!)^2)$, de rayon $+\infty$. L'inverse d'une série entière de valeur 1 en 0 existe (récurrence (5) + majoration par récurrence $M(M+1)^{k-1}/r^k$), de rayon strictement positif. La variation de la constante via le wronskien ($x J_0^2 \lambda'$ constant) fournit la seconde solution $\eta + J_0 \ln$, et l'espace des solutions sur $]0, R_\eta[$ est de dimension 2.
- **Problème 2** : pour $X$ discrète bornée centrée, la chaîne Markov $\to$ moment exponentiel $\to$ inégalité de convexité $E e^{tX} \le \mathrm{ch}(t) \le e^{t^2/2}$ (lemme de Hoeffding élémentaire) $\to$ $P(|S_n| \ge \varepsilon) \le 2 e^{-n\varepsilon^2/2}$ $\to$ Borel–Cantelli donne $S_n \to 0$ presque sûrement. C'est la loi forte des grands nombres pour des variables bornées, démontrée sans hypothèse de variance finie.
- **Limites** : quelques formules d'affichage du texte source sont mal OCRisées (Q20, Q34, Q35, Q38) ; elles ont été reconstituées à partir des indications internes de l'énoncé, sans rien inventer — voir la revue.
