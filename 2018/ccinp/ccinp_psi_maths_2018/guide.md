# CCINP PSI — Maths 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière PSI, session 2018 (lundi 30 avril 2018, 14 h – 18 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants**, soit **44 questions** : le problème 1 occupe les trois quarts de l'épreuve, le problème 2 (probabilités) le dernier quart.

**Découpage et notions mobilisées.**

- **Problème 1 — équation d'Euler $x^2 y'' + a x y' + b y = 0$ et équation de Bessel.**
  - Partie I (Q1–Q12) : algèbre linéaire — endomorphismes $\Delta$, $\Phi$, $\phi$ de $\mathbb{R}_n[X]$ définis par dérivation/multiplication par $X$, matrices dans la base canonique, noyaux, racines de $s^2 + (a-1)s + b = 0$. Notions : stabilité d'un sous-espace, base propre, polynôme d'endomorphisme.
  - Partie II (Q13–Q18) : équations différentielles linéaires — théorème de Cauchy, changement de variable $x = e^t$ (puis $x = -e^t$), raccordement $C^2$ en 0. Notions : équation résolue à coefficients continus, équation à coefficients constants, équation caractéristique.
  - Partie III (Q19–Q30) : séries entières et équation de Bessel d'ordre zéro — rayon de convergence (Hadamard, d'Alembert), dérivation terme à terme, produit de Cauchy, inverse d'une série entière, wronskien et variation de la constante. Notions : ensemble des solutions d'une EDO linéaire du second ordre (dimension 2).
- **Problème 2 (Q31–Q44)** : cas particulier de la loi forte des grands nombres pour $X$ discrète à valeurs dans $[-1,1]$ centrée — espérance d'une variable discrète bornée, inégalité de Markov, indépendance et factorisation de $E e^{t \sum X_i}$, majoration $E e^{tX} \le \mathrm{ch}(t) \le e^{t^2/2}$, lemme de Borel–Cantelli, caractérisation séquentielle de la convergence presque sûre.

**Difficulté et gestion du temps.** 4 h pour 44 questions : les questions courtes mais nombreuses de la partie I (Q1–Q12) se traitent en chaîne car tout repose sur la matrice diagonale de $\Delta_n$. En partie III, Q20 et Q25 sont les questions de calcul clés ; Q27–Q30 forment une chaîne (variation de la constante). Dans le problème 2, la chaîne Q34 → Q40 est le cœur du sujet ; Q42–Q44 concluent par Borel–Cantelli. **Questions abordables à ne pas manquer** : Q1–Q9 (calculs directs), Q13 (cours), Q16, Q19, Q21, Q31–Q33, Q41, Q43. Ne pas rester bloqué sur Q25 ou Q27 : passer à la suite et y revenir.

**Pièges du sujet** : en partie I, ne pas oublier que $\mathbb{R}_n[X]$ est de dimension $n+1$ (les degrés vont de 0 à $n$) et que $X^0 = 1$ a pour image 0 ; en partie II, le raccordement en 0 de Q18 fait perdre une dimension (les $x^{-2}$ explosent) ; en partie III, l'unicité des coefficients d'une série entière et les zéros isolés de $J_0$ sont les arguments qui manquent le plus souvent ; dans le problème 2, ne pas appliquer Markov à $S_n$ directement (elle peut être négative) mais à $e^{tnS_n}$, et penser au côté $-S_n$ en Q40.

**Limite de la source** : texte extrait de PDF avec quelques formules d'affichage mal reconnues (Q20, Q34, Q35, Q38) ; elles sont reconstituées à partir des indications internes de l'énoncé (par exemple $g_a(-1) = g_a(1) = 0$ et la conclusion de Q36). Voir la revue.

## Problème 1 — Équation d'Euler et équation de Bessel

## Partie I — Endomorphismes de $\mathbb{R}_n[X]$

Cette partie construit un dictionnaire « polynômes ↔ degrés » : l'opérateur $\Delta : P \mapsto XP'$ multiplie chaque monôme par son degré, ce qui rend la base canonique propre. Toutes les questions de la partie se résolvent dans cette base.

**Rappel de cours.** Si $u$ est un endomorphisme d'un espace vectoriel $E$ de dimension finie et $F$ un sous-espace stable par $u$, alors $u$ induit un endomorphisme $u_F$ de $F$ ; si $u$ est diagonalisable dans une base de $E$, tout polynôme $P(u)$ est diagonalisable dans la même base, de valeurs propres $P(\lambda_i)$. Un endomorphisme est diagonalisable s'il admet une base de vecteurs propres (en particulier s'il est diagonal dans une base).

### Q1
> [!INDICATION]
> $\Delta(X^k) = X \cdot \frac{d}{dX}(X^k)$ : dériver le monôme, puis multiplier par $X$.

#### Solution
Pour $k \in \llbracket 0, n \rrbracket$ :

$$\boxed{\Delta(X^k) = X \cdot k X^{k-1} = k X^k}$$

### Q2
> [!INDICATION]
> Calculer $(\Delta - \mathrm{Id})(P) = XP' - P$, puis appliquer $\Delta$ à ce résultat en développant la dérivée d'un produit.

> [!INDICATION]
> $\Delta(Q) = X Q'$ pour tout polynôme $Q$ : poser $Q = XP' - P$ et développer $Q'$.

#### Solution
$(\Delta - \mathrm{Id})(P) = XP' - P$, donc

$$\Delta\bigl((\Delta - \mathrm{Id})(P)\bigr) = X (XP' - P)' = X(P' + XP'' - P') = X^2 P''$$

c'est-à-dire $X^2 P'' = \Delta \circ (\Delta - \mathrm{Id})(P)$ pour tout $P \in \mathbb{R}[X]$.

> [!METHODE]
> Dès qu'un opérateur fait intervenir $XP'$ et $X^2 P''$, penser à $\Delta$ et à ses puissances : $\Delta^2(P) = XP' + X^2P''$.

### Q3
> [!INDICATION]
> Comparer $\deg(XP')$ et $\deg P$ ; traiter à part le cas $P$ constant.

> [!INDICATION]
> Si $P$ est constant, que vaut $\Delta(P)$ ? Sinon, $\deg P' = \deg P - 1$.

#### Solution
Si $P \in \mathbb{R}_n[X]$ est non nul non constant, $\deg \Delta(P) = 1 + (\deg P - 1) = \deg P \le n$ ; si $P$ est constant, $\Delta(P) = 0 \in \mathbb{R}_n[X]$. Donc

$$\boxed{\Delta(P) \in \mathbb{R}_n[X]}$$

> [!PIEGE]
> Le degré de $XP'$ n'est pas $\deg P + 1$ quand $P$ est constant (ou nul) : $\Delta$ abaisse en fait le degré de 1, sauf sur les constantes.

### Q4
> [!INDICATION]
> La matrice d'un endomorphisme dans une base s'obtient en lisant l'image de chaque vecteur de base (en colonnes) ; utiliser Q1.

#### Solution
D'après Q1, $\Delta_n(X^k) = k X^k$ : la base canonique est formée de vecteurs propres. La matrice est diagonale :

$$
M_{\Delta_n} = \begin{pmatrix}
0 & & & \\
& 1 & & \\
& & \ddots & \\
& & & n
\end{pmatrix} = \mathrm{diag}(0, 1, \dots, n)
$$

### Q5
> [!INDICATION]
> Exprimer $X^2 P''$ à l'aide de $\Delta^2(P) = \Delta(XP')$ ; faire apparaître $\Delta(P)$.

#### Solution
$\Delta^2(P) = X(XP')' = XP' + X^2 P''$, donc $X^2 P'' = \Delta^2(P) - \Delta(P)$ et

$$\Phi(P) = X^2 P'' + aXP' = \Delta^2(P) + (a-1)\Delta(P)$$

soit $\Phi = \Delta^2 + (a-1)\Delta$. Comme $\Delta$ est un endomorphisme de $\mathbb{R}[X]$, $\Phi$ (combinaison et composée d'endomorphismes) est un endomorphisme de $\mathbb{R}[X]$.

### Q6
> [!INDICATION]
> $\mathbb{R}_n[X]$ est stable par $\Delta$ (Q3) ; que dire d'un sous-espace stable par $u$ quand on applique un polynôme en $u$ ?

> [!INDICATION]
> $\Phi = \Delta^2 + (a-1)\Delta$ (Q5) : si $\Delta$ laisse stable $\mathbb{R}_n[X]$, il en est de même de $\Delta^2$ et de toute combinaison linéaire.

#### Solution
$\Phi = \Delta^2 + (a-1)\Delta$ laisse stable tout sous-espace stable par $\Delta$, en particulier $\mathbb{R}_n[X]$. L'application induite

$$\Phi_n = \Delta_n^2 + (a-1)\Delta_n$$

est un endomorphisme de $\mathbb{R}_n[X]$.

### Q7
> [!INDICATION]
> Dans la base canonique, $\Delta_n$ est diagonale à valeurs propres deux à deux distinctes ; $\Phi_n$ est un polynôme en $\Delta_n$ : que devient sa matrice ?

> [!INDICATION]
> Une matrice diagonale est diagonalisable ; conclure.

#### Solution
$\Phi_n = \Delta_n^2 + (a-1)\Delta_n$ est diagonale dans la base canonique, de valeurs propres $k(k+a-1)$, $k \in \llbracket 0, n \rrbracket$. Donc

$$\boxed{\Phi_n \text{ est diagonalisable}}$$

### Q8
> [!INDICATION]
> Remarquer que $\phi(P) = \Phi(P) + bP$ ; conclure comme en Q6.

#### Solution
$\phi = \Phi + b\,\mathrm{Id} = \Delta^2 + (a-1)\Delta + b\,\mathrm{Id}$. $\mathbb{R}_n[X]$ est stable par $\Delta$ et $\mathrm{Id}$, donc par $\phi$. L'endomorphisme induit est

$$\boxed{\phi_n = \Delta_n^2 + (a-1)\Delta_n + b\,\mathrm{Id}_n}$$

### Q9
> [!INDICATION]
> Même base propre : la matrice de $\phi_n$ est diagonale ; lire le coefficient de chaque $X^k$.

> [!INDICATION]
> $\phi_n(X^k) = \Delta_n^2(X^k) + (a-1)\Delta_n(X^k) + b X^k = (k^2 + (a-1)k + b) X^k$.

#### Solution
$\phi_n(X^k) = \lambda_k X^k$ avec $\lambda_k = k^2 + (a-1)k + b$, donc

$$
M_{\phi_n} = \begin{pmatrix}
b & & & \\
& a + b & & \\
& & \ddots & \\
& & & n^2 + (a-1)n + b
\end{pmatrix}
$$

### Q10
> [!INDICATION]
> Factoriser $s^2 + (a-1)s + b$ avec les racines $m_1, m_2$ ; pour quelles valeurs de $k \in \llbracket 0,n \rrbracket$ le coefficient $\lambda_k$ s'annule-t-il ?

> [!INDICATION]
> La matrice de $\phi_n$ est diagonale : le noyau est engendré par les vecteurs de base correspondant aux valeurs propres nulles.

#### Solution
$\lambda_k = (k - m_1)(k - m_2)$ s'annule exactement pour $k = m_1$ et $k = m_2$, d'où

$$\boxed{\ker \phi_n = \mathrm{Vect}\bigl(X^{m_1}, X^{m_2}\bigr)}$$

(de dimension 2 si $m_1 \ne m_2$ ; si $m_1 = m_2$, $\ker \phi_n = \mathrm{Vect}(X^{m_1})$).

### Q11
> [!INDICATION]
> Même lecture de la matrice diagonale, avec une seule valeur de $k$ annulant $\lambda_k$.

#### Solution
Si $m \in \llbracket 0, n \rrbracket$ est la seule racine entière de (1) dans $\llbracket 0, n \rrbracket$, alors $\lambda_k = 0 \iff k = m$, donc

$$\boxed{\ker \phi_n = \mathrm{Vect}(X^m)}$$

### Q12
> [!INDICATION]
> Écrire $P = \sum p_k X^k$ ; utiliser Q9 sur $\mathbb{R}[X]$ tout entier (pas seulement $\mathbb{R}_n[X]$) : $\phi(P) = \sum p_k \lambda_k X^k$.

> [!INDICATION]
> $\phi(P) = 0$ impose $p_k = 0$ dès que $\lambda_k \ne 0$ : quelles sont les valeurs de $k$ possibles ? Combien de racines au plus pour (1) ?

#### Solution
$\phi(P) = 0 \iff \forall k,\ p_k \lambda_k = 0$, donc $P$ est combinaison des $X^m$ pour les racines entières $m \in \mathbb{N}$ de (1) :

$$\ker \phi = \mathrm{Vect}\bigl( X^m : m \in \mathbb{N},\ m^2 + (a-1)m + b = 0 \bigr)$$

L'équation (1) a au plus deux racines réelles, donc

$$\boxed{\dim \ker \phi \in \{0, 1, 2\} \quad \text{(en particulier fini)}}$$

> [!METHODE]
> Lien utile : les solutions polynomiales de l'équation d'Euler $x^2y'' + axy' + by = 0$ sont exactement les $X^m$ où $m$ est racine de $s^2 + (a-1)s + b = 0$ — c'est le « polynôme caractéristique » de l'équation.

## Partie II — L'équation différentielle $x^2 y'' + a x y' + b y = 0$

Cette partie résout l'équation d'Euler par le changement de variable qui la ramène à coefficients constants.

**Rappel de cours.** Sur un intervalle $I$ où les coefficients sont continus, l'équation résolue $y'' = F(x, y, y')$ linéaire en $(y, y')$ admet, par le théorème de Cauchy linéaire, un espace de solutions de dimension 2, et une unique solution par condition de Cauchy $(x_0, y_0, y_0')$. Pour $u'' + \alpha u' + \beta u = 0$, l'équation caractéristique $r^2 + \alpha r + \beta = 0$ donne la forme des solutions (deux racines réelles distinctes, double, ou complexes conjuguées).

### Q13
> [!INDICATION]
> Sur $I$ (resp. $J$), $x \ne 0$ : mettre (2) sous forme résolue $y'' = \dots$ et appliquer le théorème de Cauchy linéaire.

> [!INDICATION]
> L'équation est linéaire en $(y, y')$ à coefficients continus sur l'intervalle : énoncer dimension de l'espace des solutions et unicité pour une condition de Cauchy.

#### Solution
Sur $I = ]0, +\infty[$ (resp. $J = ]-\infty, 0[$) : $y'' = -\frac{a}{x} y' - \frac{b}{x^2} y$, coefficients continus sur l'intervalle. Par Cauchy linéaire : l'ensemble des solutions sur $I$ est un $\mathbb{R}$-espace vectoriel **de dimension 2**, avec unicité de la solution pour chaque condition $(x_0, y_0, y_0') \in I \times \mathbb{R}^2$. Idem sur $J$.

### Q14
> [!INDICATION]
> Changement de variable $x = e^t$ : calculer $g'(t)$ et $g''(t)$ avec la dérivation en chaîne, en fonction de $y$, $y'$, $y''$ évaluées en $e^t$.

> [!INDICATION]
> Faire apparaître $e^{2t} [ y''(x) + \frac{a}{x} y'(x) + \frac{b}{x^2} y(x) ]$ avec $x = e^t$.

#### Solution
$g(t) = y(e^t)$ : $g'(t) = e^t y'(e^t)$ et $g''(t) = e^{2t} y''(e^t) + e^t y'(e^t)$. Avec $x = e^t$ :

$$g''(t) + (a-1)g'(t) + b g(t) = e^{2t}\left( y''(x) + \frac{a}{x} y'(x) + \frac{b}{x^2} y(x) \right) = 0$$

Donc $g = y \circ \exp$ est solution de (3) $u'' + (a-1)u' + bu = 0$ sur $\mathbb{R}$.

> [!METHODE]
> Pour une équation d'Euler $x^2 y'' + axy' + by = 0$ sur $]0,+\infty[$, le réflexe est $x = e^t$ (alors $x y' = u'$, $x^2 y'' = u'' - u'$), ce qui donne $u'' + (a-1)u' + bu = 0$.

### Q15
> [!INDICATION]
> Inverser le changement de variable : $t = \ln x$, calculer $y'$ et $y''$ pour $y = g \circ \ln$.

#### Solution
$y(x) = g(\ln x)$ : $y'(x) = \frac{g'(\ln x)}{x}$, $y''(x) = \frac{g''(\ln x)}{x^2} - \frac{g'(\ln x)}{x^2}$, d'où

$$x^2 y'' + axy' + by = g''(\ln x) + (a-1) g'(\ln x) + b g(\ln x) = 0$$

Donc $g \circ \ln$ est solution de (2) sur $I$.

### Q16
> [!INDICATION]
> Dans chaque cas, écrire (3), son équation caractéristique, ses solutions ; conclure par $y = u \circ \ln$.

> [!INDICATION]
> Cas $a=3$, $b=1$ : racine double ; cas $a=1$, $b=4$ : racines imaginaires pures, penser à cos et sin.

> [!INDICATION]
> Pour revenir à (2) : $y(x) = u(\ln x)$, donc $e^{-t} = 1/x$ et $e^{\pm 2it} = x^{\pm 2i} = \cos(2\ln x) \pm i \sin(2 \ln x)$.

#### Solution
**$a = 3$, $b = 1$** : (3) = $u'' + 2u' + u = 0$, racine double $-1$, $u(t) = (\lambda + \mu t)e^{-t}$, d'où sur $I$ :

$$\boxed{y(x) = \frac{\lambda + \mu \ln x}{x}}$$

**$a = 1$, $b = 4$** : (3) = $u'' + 4u = 0$, racines $\pm 2i$, $u(t) = \lambda \cos 2t + \mu \sin 2t$, d'où sur $I$ :

$$\boxed{y(x) = \lambda \cos(2 \ln x) + \mu \sin(2 \ln x)}$$

### Q17
> [!INDICATION]
> Même calcul qu'en Q14 avec $x = -e^t$ ; remarquer que $\frac{dx}{dt} = x$.

> [!INDICATION]
> Vérifier que $h'' - 4h$ fait apparaître $x^2 y'' + xy' - 4y$.

#### Solution
$h(t) = y(-e^t)$, $x = -e^t$, $\frac{dx}{dt} = x$ : $h'(t) = x y'(x)$ et $h''(t) = x y'(x) + x^2 y''(x)$, donc

$$h''(t) - 4h(t) = x^2 y''(x) + xy'(x) - 4y(x) = 0$$

car $y$ résout (2) avec $a = 1$, $b = -4$. Ainsi $h$ résout (3) sur $\mathbb{R}$, ici $u'' - 4u = 0$.

> [!PIEGE]
> Sur $]-\infty, 0[$, c'est $x = -e^t$ (et non $e^t$) qu'il faut utiliser ; le signe se propage dans les dérivées, d'où le $x y'$ avec le bon signe.

### Q18
> [!INDICATION]
> (3) est ici $u'' - 4u = 0$ : quelles sont les solutions de (2) sur $I$ et sur $J$ (Q14–Q17) ?

> [!INDICATION]
> Parmi $A x^2 + B x^{-2}$, lesquelles se prolongent en une fonction $C^2$ en 0 ? Penser à la continuité de $y$, $y'$, $y''$ en 0, et à l'équation en $x = 0$.

#### Solution
Sur $I$ : $y(x) = A x^2 + B x^{-2}$ ; sur $J$ : $y(x) = A' x^2 + B' x^{-2}$. La continuité en 0 impose $B = B' = 0$ (sinon explosion en $x^{-2}$). L'équation en $x = 0$ donne $-4 y(0) = 0$. La continuité de $y''$ en 0 impose $2A = 2A'$. Réciproquement $A x^2$ convient. Donc

$$\boxed{\text{Solutions } C^2 \text{ sur } \mathbb{R} :\ y(x) = A x^2,\ A \in \mathbb{R}}$$

## Partie III — L'équation de Bessel $x^2 y'' + x y' + x^2 y = 0$

Cette partie mène à la fonction de Bessel $J_0$ et décrit toutes les solutions de l'équation de Bessel d'ordre zéro sur un intervalle de la forme $]0, R[$.

**Rappel de cours.** Rayon de convergence (Hadamard : $R = 1/\limsup |c_k|^{1/k}$ ; règle de d'Alembert). Sur $]-R, R[$, une série entière est dérivable terme à terme, et le produit de deux séries entières est donné par le produit de Cauchy. Toute équation linéaire du second ordre à coefficients continus sur un intervalle a un espace de solutions de dimension 2 ; deux solutions sont libres si et seulement si leur wronskien $W = y_1 y_2' - y_1' y_2$ n'est pas identiquement nul.

### Q19
> [!INDICATION]
> Définition du cours : $R = \sup \{ r \ge 0 : (|c_k| r^k) \text{ bornée} \}$, ou formule de Hadamard.

> [!INDICATION]
> Rappeler aussi le lien : convergence absolue pour $|x| < R$, divergence pour $|x| > R$.

#### Solution
Le rayon de convergence de $\sum c_k x^k$ est

$$R = \sup \bigl\{ r \ge 0 : (|c_k| r^k)_{k} \text{ bornée} \bigr\} = \frac{1}{\limsup |c_k|^{1/k}} \in [0, +\infty]$$

La série converge absolument pour $|x| < R$, diverge pour $|x| > R$.

### Q20
> [!INDICATION]
> Dériver $J_0$ terme à terme, multiplier par $x^2$ et par $x$, réindexer $x^2 J_0$ pour tout ramener à des $x^k$, puis identifier.

> [!INDICATION]
> Coefficient de $x^k$ : $k^2 c_k + c_{k-2} = 0$ ; distinguer $k = 0$, $k = 1$, $k \ge 2$, puis récurrence sur les pairs et les impairs.

#### Solution
$x^2 J_0'' = \sum k(k-1) c_k x^k$, $x J_0' = \sum k c_k x^k$, $x^2 J_0 = \sum_{k \ge 2} c_{k-2} x^k$. L'unicité des coefficients donne $k^2 c_k + c_{k-2} = 0$ (avec $c_{-1} = c_{-2} = 0$) : $c_1 = 0$, puis par récurrence $c_{2k+1} = 0$ et $c_{2k} = -c_{2k-2}/(4k^2)$, d'où avec $c_0 = 1$ :

$$\boxed{c_{2k+1} = 0, \qquad c_{2k} = \frac{(-1)^k}{4^k (k!)^2}}$$

### Q21
> [!INDICATION]
> Règle de d'Alembert sur les termes non nuls $c_{2k}$, ou Hadamard.

#### Solution
$\left| \frac{c_{2k+2}}{c_{2k}} \right| = \frac{1}{4(k+1)^2} \to 0$, donc

$$\boxed{R = +\infty}$$

### Q22
> [!INDICATION]
> « Liée » signifie : combinaison linéaire nulle non triviale. Discuter selon que le coefficient de $f$ est nul ou non ; que vaut $J_0(0)$ ?

> [!INDICATION]
> Si $f$ est proportionnelle à $J_0$, conclure par continuité de $J_0$ en 0.

#### Solution
Il existe $(\alpha, \beta) \ne (0,0)$ tel que $\alpha J_0 + \beta f = 0$. Si $\beta = 0$, alors $\alpha J_0 = 0$ avec $\alpha \ne 0$, impossible car $J_0(0) = 1$. Donc $\beta \ne 0$, $f = -\frac{\alpha}{\beta} J_0$, et comme $J_0$ est continue sur $\mathbb{R}$ (rayon $+\infty$), $f$ est bornée au voisinage de 0.

> [!METHODE]
> Une solution non triviale d'une équation de Bessel ne peut pas être proportionnelle à $J_0$ : elle doit « diverger » en 0 (c'est le terme en $\ln$ de Q29–Q30).

### Q23
> [!INDICATION]
> Produit de Cauchy des deux séries ; égaliser à la série constante 1 coefficient par coefficient.

#### Solution
$\left( \sum \alpha_k x^k \right)\left( \sum \beta_k x^k \right) = \sum_n \left( \sum_{k=0}^n \alpha_k \beta_{n-k} \right) x^n = 1$, donc $\alpha_0 \beta_0 = 1$ (soit $\beta_0 = 1$) et pour tout $n \ge 1$ :

$$\boxed{\sum_{k=0}^{n} \alpha_k \beta_{n-k} = 0}$$

### Q24
> [!INDICATION]
> $r < R_\alpha$ : la série converge en $r$, donc son terme général tend vers 0, donc est borné.

> [!INDICATION]
> « Bornée » signifie : il existe $M > 0$ tel que $|\alpha_k| r^k \le M$ pour tout $k$, ce qui se récrit $|\alpha_k| \le M/r^k$.

#### Solution
$\alpha_k r^k \to 0$, donc il existe $M > 0$ tel que pour tout $k$ :

$$\boxed{|\alpha_k| \le \frac{M}{r^k}}$$

### Q25
> [!INDICATION]
> Unicité : isoler $\beta_n$ dans (5) grâce à $\alpha_0 = 1$, récurrence immédiate.

> [!INDICATION]
> Majoration : récurrence forte ; majorer $|\beta_n| \le \sum_{k=1}^n |\alpha_k| |\beta_{n-k}|$ avec Q24 et l'hypothèse de récurrence ; reconnaître une somme géométrique en $(M+1)$.

#### Solution
**Unicité** : $\beta_0 = 1$ et $\beta_n = -\sum_{k=1}^n \alpha_k \beta_{n-k}$ pour $n \ge 1$.

**Majoration** : montrons $|\beta_n| \le \frac{M(M+1)^{n-1}}{r^n}$ pour $n \ge 1$ (initialisation $n=1$ : $|\beta_1| = |\alpha_1| \le M/r$). Pour $n \ge 2$, avec $|\beta_0| = 1 \le M$ :

$$|\beta_n| \le \sum_{k=1}^n \frac{M}{r^k} |\beta_{n-k}| = \frac{M}{r^n} + \sum_{k=1}^{n-1} \frac{M^2 (M+1)^{n-k-1}}{r^n} = \frac{M(M+1)^{n-1}}{r^n}$$

après somme de la série géométrique $\sum_{j=0}^{n-2} (M+1)^j = \frac{(M+1)^{n-1}-1}{M}$. D'où

$$\boxed{|\beta_k| \le \frac{M(M+1)^{k-1}}{r^k}, \ k \in \mathbb{N}^*}$$

### Q26
> [!INDICATION]
> Hadamard : minorer $R_\beta = 1/\limsup |\beta_k|^{1/k}$ grâce à la majoration de Q25 ; que vaut la limite de $\frac{(M(M+1)^{k-1})^{1/k}}{r}$ ?

#### Solution
$|\beta_k|^{1/k} \le \frac{(M(M+1)^{k-1})^{1/k}}{r} \to \frac{M+1}{r}$, donc $\limsup |\beta_k|^{1/k} \le \frac{M+1}{r}$ et

$$\boxed{R_\beta \ge \frac{r}{M+1} > 0}$$

### Q27
> [!INDICATION]
> Substituer $y = \lambda J_0$ dans (4) en utilisant que $J_0$ résout (4) : il reste une combinaison de $\lambda'$ et $\lambda''$.

> [!INDICATION]
> Montrer l'identité $(x J_0^2 \lambda')' = \frac{J_0}{x} \times$ (ce reste) ; conclure (les zéros de $J_0$ sont isolés car $J_0(0) = 1$).

#### Solution
$x^2 y'' + xy' + x^2 y = x^2 \lambda'' J_0 + x(2xJ_0' + J_0)\lambda'$, et on a l'identité

$$(x J_0^2 \lambda')' = \frac{J_0}{x} \Bigl[ x^2 \lambda'' J_0 + x(2xJ_0' + J_0)\lambda' \Bigr]$$

donc, puisque $x > 0$ et que les zéros de $J_0$ sont isolés :

$$\boxed{y = \lambda J_0 \text{ solution de (4) } \iff (x J_0^2 \lambda')' = 0 \text{ sur } ]0,r[}$$

> [!METHODE]
> C'est la variation de la constante sous forme de wronskien : pour une EDO du second ordre, $y = \lambda y_1$ est solution ssi $x y_1^2 \lambda'$ est constant (à un facteur près).

### Q28
> [!INDICATION]
> $J_0^2$ = produit de Cauchy de $J_0$ par elle-même ; deux séries entières de rayon $+\infty$ donnent un rayon $+\infty$. Valeur en 0 ?

#### Solution
$J_0(x)^2 = \sum_{n \ge 0} d_n x^n$ avec $d_n = \sum_{k=0}^n c_k c_{n-k}$, rayon $+\infty$, et $d_0 = c_0^2 = 1$ :

$$\boxed{J_0^2 = \sum d_n x^n \text{ (rayon } +\infty\text{)}, \qquad J_0(0)^2 = 1}$$

### Q29
> [!INDICATION]
> Appliquer Q23–Q26 à la série $J_0^2$ (qui vaut 1 en 0) : il existe une série inverse $\sum \beta_k x^k$ de rayon $R_\beta > 0$. Choisir $\lambda' = \frac{1}{x J_0^2}$ et primitiver terme à terme.

#### Solution
Avec $\sum \beta_k x^k$ l'inverse de $J_0^2$ ($\beta_0 = 1$, rayon $R_\beta > 0$), posons $\lambda(x) = \ln x + \sum_{k \ge 1} \frac{\beta_k}{k} x^k$ sur $]0, R_\beta[$. Alors $\lambda'(x) = \frac{1}{x J_0(x)^2}$, donc $x J_0^2 \lambda' = 1$ est constante : par Q27, $y = \lambda J_0 = \eta + J_0 \ln$ avec $\eta(x) = J_0(x) \sum_{k \ge 1} \frac{\beta_k}{k} x^k$ (série entière, produit de deux séries entières) est solution de (4) sur $]0, R_\eta[$, $R_\eta = R_\beta > 0$.

### Q30
> [!INDICATION]
> Sur $]0, R_\eta[$, (4) est linéaire du second ordre à coefficients continus : dimension 2 (Q13). Montrer que $J_0$ et $\eta + J_0 \ln$ forment une base.

> [!INDICATION]
> Calculer le wronskien $W = J_0 y_1' - J_0' y_1$ et son comportement quand $x \to 0^+$ (utiliser $J_0(0) = 1$, $J_0'(0) = 0$, $\eta(0) = 0$).

#### Solution
$W(x) = J_0 \eta' - J_0' \eta + \frac{J_0^2}{x} \sim \frac{1}{x} \to +\infty$ quand $x \to 0^+$, donc $W \not\equiv 0$ : la famille $(J_0, \eta + J_0 \ln)$ est libre, c'est une base de l'espace des solutions (dimension 2) :

$$\boxed{y = A J_0 + B (\eta + J_0 \ln), \quad (A, B) \in \mathbb{R}^2}$$

## Problème 2 — Convergence presque sûre des moyennes empiriques

Ce problème prouve la loi forte des grands nombres pour des variables bornées centrées, par la méthode des moments exponentiels (Markov) et Borel–Cantelli.

**Rappel de cours.** Espérance d'une variable discrète : $E(X) = \sum_x x P(X=x)$ si la série converge absolument. Inégalité de Markov : $Y \ge 0$, $a > 0 \Rightarrow P(Y \ge a) \le E(Y)/a$. Indépendance : $E(f(X_1) \cdots f(X_n)) = \prod E f(X_i)$. Lemme de Borel–Cantelli : si $\sum P(A_n) < +\infty$, alors $P(\limsup A_n) = 0$. Convergence $S_n(\omega) \to 0$ caractérisée par : $\forall k \ge 1, \exists n, \forall m \ge n, |S_m(\omega)| \le 1/k$.

### Q31
> [!INDICATION]
> $X$ est à valeurs dans $[-1,1]$ : majorer $|X|$ presque sûrement, puis sommer.

> [!INDICATION]
> Pour une variable discrète, $E|X| = \sum_x |x| P(X=x)$ ; conclure par comparaison à la somme des probabilités.

#### Solution
$|X| \le 1$ p.s., donc $E|X| = \sum_{x \in [-1,1]} |x| P(X=x) \le \sum_x P(X=x) = 1 < +\infty$ : $X$ admet une espérance.

### Q32
> [!INDICATION]
> Partir de $a \mathbf{1}_{\{Y \ge a\}} \le Y$ (valable car $Y \ge 0$) et passer à l'espérance ; pour le cas discret infini, la série de $E(Y)$ converge absolument, on peut sommer sur $\{y \ge a\}$.

#### Solution
**Markov** : si $Y \ge 0$ discrète avec $E(Y) < +\infty$ et $a > 0$, alors

$$\boxed{P(Y \ge a) \le \frac{E(Y)}{a}}$$

(Cas fini : $E(Y) \ge \sum_{y \ge a} y P(Y=y) \ge a P(Y \ge a)$ ; cas infini : même inégalité sur la sous-série absolument convergente.)

### Q33
> [!INDICATION]
> Appliquer Markov à $Y = |X|$ avec $a = \alpha$ ; $E|X| < +\infty$ d'après Q31.

#### Solution
$$\boxed{P(|X| \ge \alpha) \le \frac{E(|X|)}{\alpha}}$$

### Q34
> [!INDICATION]
> L'exponentielle transforme une somme en produit : $S_n \ge \varepsilon \iff e^{tnS_n} \ge e^{tn\varepsilon}$ ; appliquer Markov à $e^{tnS_n}$.

> [!INDICATION]
> $e^{tnS_n} = \prod_i e^{tX_i}$ : utiliser l'indépendance pour factoriser l'espérance.

#### Solution
$$P(S_n \ge \varepsilon) = P(e^{tnS_n} \ge e^{tn\varepsilon}) \le e^{-tn\varepsilon} E(e^{tnS_n}) = e^{-tn\varepsilon} \prod_{i=1}^n E(e^{tX_i})$$

$$\boxed{P(S_n \ge \varepsilon) \le \frac{(E e^{tX})^n}{e^{tn\varepsilon}}}$$

### Q35
> [!INDICATION]
> Dériver $g_a$ deux fois ; quel est le signe de $g_a''$ pour $a > 1$ ? Qu'en déduire pour $g_a'$ et pour la concavité de $g_a$ ?

> [!INDICATION]
> $g_a(-1) = g_a(1) = 0$ et $g_a$ concave : comparer $g_a$ à sa corde sur $[-1,1]$.

#### Solution
$g_a(x) = \frac{1-x}{2} a^{-1} + \frac{1+x}{2} a - a^x$. $g_a$ est dérivable sur $\mathbb{R}$, $g_a'(x) = \frac{a - a^{-1}}{2} - (\ln a) a^x$ et $g_a''(x) = -(\ln a)^2 a^x < 0$ (car $a > 1$) : $g_a'$ est strictement décroissante, $g_a$ est strictement concave. Comme $g_a(-1) = g_a(1) = 0$, la concavité donne $g_a \ge 0$ sur $[-1,1]$.

> [!PIEGE]
> C'est la concavité (et non la croissance) qui conclut : une fonction concave est au-dessus de ses cordes.

### Q36
> [!INDICATION]
> Appliquer Q35 avec un choix de $a$ bien choisi ($a = e^t$) ; réécrire $a^x$ et $a^{\pm 1}$.

#### Solution
Pour $t > 0$, $a = e^t > 1$ : pour $x \in [-1,1]$, $e^{tx} = (e^t)^x \le \frac{1-x}{2} (e^t)^{-1} + \frac{1+x}{2} e^t$, soit

$$\boxed{e^{tx} \le \frac{1-x}{2} e^{-t} + \frac{1+x}{2} e^{t}}$$

### Q37
> [!INDICATION]
> Appliquer Q36 point par point à $x = X(\omega)$, prendre l'espérance, utiliser $E(X) = 0$.

#### Solution
$$E e^{tX} \le \frac{1 - E(X)}{2} e^{-t} + \frac{1 + E(X)}{2} e^{t} = \frac{e^{-t} + e^t}{2} = \mathrm{ch}(t)$$

$$\boxed{E e^{tX} \le \mathrm{ch}(t)}$$

### Q38
> [!INDICATION]
> Minorer $(2k)!$ par $2^k k!$ (les $k$ facteurs $(k+1)\cdots(2k)$ sont $\ge 2$) ; reconnaître la série de $e^{t^2/2}$.

> [!INDICATION]
> Écrire $\mathrm{ch}(t) = \sum_k \frac{t^{2k}}{(2k)!}$ et comparer terme à terme avec $\sum_k \frac{(t^2/2)^k}{k!}$.

#### Solution
$\frac{t^{2k}}{(2k)!} \le \frac{1}{k!} \left( \frac{t^2}{2} \right)^k$, donc $\mathrm{ch}(t) = \sum_k \frac{t^{2k}}{(2k)!} \le \sum_k \frac{(t^2/2)^k}{k!} = e^{t^2/2}$, d'où avec Q37 :

$$\boxed{E e^{tX} \le e^{t^2/2}}$$

### Q39
> [!INDICATION]
> Dériver $f(t) = e^{-nt\varepsilon + nt^2/2}$ ; signe de $f'$ ; où est le minimum ?

#### Solution
$f'(t) = n(t - \varepsilon) f(t)$ : $f$ décroît puis croît, minimum en $t = \varepsilon$ :

$$\boxed{\min f = f(\varepsilon) = e^{-n\varepsilon^2/2}}$$

### Q40
> [!INDICATION]
> Combiner Q34 et Q38 : $P(S_n \ge \varepsilon) \le f(t)$ pour tout $t > 0$ ; minimiser avec Q39.

> [!INDICATION]
> Pour $P(-S_n \ge \varepsilon)$, appliquer le même raisonnement aux $-X_i$ (mêmes hypothèses) ; conclure par réunion.

#### Solution
$$P(S_n \ge \varepsilon) \le \inf_{t>0} e^{nt^2/2 - nt\varepsilon} = e^{-n\varepsilon^2/2}$$

et de même $P(-S_n \ge \varepsilon) \le e^{-n\varepsilon^2/2}$, d'où

$$\boxed{P(|S_n| \ge \varepsilon) \le 2 e^{-n\varepsilon^2/2}}$$

> [!METHODE]
> C'est la méthode des moments exponentiels (borne de Hoeffding) : $P(S_n \ge \varepsilon) \le e^{-n\varepsilon^2/2}$ pour $X$ bornée centrée.

### Q41
> [!INDICATION]
> Sommer l'inégalité de Q40 : reconnaître une série géométrique de raison $e^{-\varepsilon^2/2} < 1$.

#### Solution
$\sum_n P(|S_n| > \varepsilon) \le 2 \sum_n e^{-n\varepsilon^2/2} < +\infty$ : la série converge.

### Q42
> [!INDICATION]
> $B_n = \bigcup_{m \ge n} A_m$ avec $A_m = \{|S_m| > \varepsilon\}$ : événement. $(B_n)$ décroissante : utiliser la continuité décroissante de $P$, puis Q41 (reste d'une série convergente).

#### Solution
$B_n$ est un événement (union dénombrable), $(B_n)$ est décroissante, donc

$$P\left( \bigcap_{n \ge 1} B_n \right) = \lim_n P(B_n) \le \lim_n \sum_{m \ge n} P(|S_m| > \varepsilon) = 0$$

par Q41. Donc $P(\bigcap_n B_n) = 0$ (Borel–Cantelli).

### Q43
> [!INDICATION]
> Écrire $\Omega_k$ comme union sur $n$ d'intersections sur $m \ge n$ d'événements $|S_m| \le 1/k$. Caractériser $\lim S_n(\omega) = 0$ avec les $1/k$.

#### Solution
$\Omega_k = \bigcup_{n \ge 1} \bigcap_{m \ge n} \{|S_m| \le 1/k\}$ est un événement, et

$$A = \{\lim S_n = 0\} = \bigcap_{k \ge 1} \Omega_k$$

est un événement (intersection dénombrable).

### Q44
> [!INDICATION]
> Exprimer $\Omega_k^c$ comme un $\limsup$ de $\{|S_m| > 1/k\}$ et appliquer Q42 avec $\varepsilon = 1/k$ ; conclure sur $P(A^c)$.

#### Solution
$\Omega_k^c = \bigcap_{n \ge 1} \bigcup_{m \ge n} \{|S_m| > 1/k\}$ est de probabilité nulle (Q42 avec $\varepsilon = 1/k$). Donc $A^c = \bigcup_{k \ge 1} \Omega_k^c$ est une union dénombrable de négligeables :

$$\boxed{P(A) = 1}$$

c'est-à-dire $S_n \to 0$ presque sûrement.

## Compléments de cours

**Endomorphismes polynomiaux en $\Delta$ (partie I).** L'application $\Delta : P \mapsto XP'$ est un endomorphisme de $\mathbb{R}[X]$ ; dans la base canonique de $\mathbb{R}_n[X]$ (dimension $n+1$), sa matrice est $\mathrm{diag}(0, 1, \dots, n)$, donc $\Delta_n$ est diagonalisable à valeurs propres deux à deux distinctes. Tout polynôme en $\Delta_n$ — ici $\Phi_n = \Delta_n^2 + (a-1)\Delta_n$ et $\phi_n = \Phi_n + b\,\mathrm{Id}_n$ — est diagonalisable dans la même base, de valeurs propres $P(k)$. Le noyau de $\phi_n$ est donc engendré par les $X^k$ tels que $k^2 + (a-1)k + b = 0$ : ce sont les degrés des solutions polynomiales de l'équation d'Euler, et l'équation $s^2 + (a-1)s + b = 0$ joue le rôle d'équation caractéristique (analogie avec les suites récurrentes et les EDO à coefficients constants).

**Équation d'Euler (partie II).** Sur $]0,+\infty[$, le changement de variable $x = e^t$ (soit $t = \ln x$) transforme $x y'$ en $u'$ et $x^2 y''$ en $u'' - u'$, donc $x^2 y'' + axy' + by = 0$ devient $u'' + (a-1)u' + bu = 0$ (Q14–Q15). Sur $]-\infty,0[$, on pose $x = -e^t$ (Q17). Les solutions sur chaque demi-droite s'écrivent donc à l'aide des exponentielles/puissances $x^r$ où $r$ est racine de $r^2 + (a-1)r + b = 0$ (ou $x^r \ln x$ en cas de racine double, et $x^{\alpha} \cos(\beta \ln x)$, $x^{\alpha} \sin(\beta \ln x)$ pour des racines complexes). Le raccordement en une solution $C^2$ sur $\mathbb{R}$ entier ne survit que si les termes singuliers en 0 disparaissent (Q18 : il reste $A x^2$).

**Séries entières et équation de Bessel (partie III).** Rayon de convergence : $R = 1/\limsup |c_k|^{1/k}$ (Hadamard) ; règle de d'Alembert ; sur $]-R, R[$ dérivation et intégration terme à terme ; produit de Cauchy. L'équation de Bessel d'ordre zéro admet une unique solution développable en série entière normalisée par $J_0(0) = 1$ : $J_0(x) = \sum_{k \ge 0} \frac{(-1)^k}{4^k (k!)^2} x^{2k}$, entière. L'inverse d'une série entière $\sum \alpha_k x^k$ avec $\alpha_0 \ne 0$ existe et a un rayon strictement positif (Q23–Q26). La seconde solution s'obtient par variation de la constante : $y = \lambda J_0$ est solution ssi $x J_0^2 \lambda'$ est constant (Q27), ce qui fait apparaître le $\ln x$ (Q29) ; l'espace des solutions sur $]0, R[$ est de dimension 2, de base $(J_0, \eta + J_0 \ln)$ (Q30).

**Moments exponentiels et Borel–Cantelli (problème 2).** Pour $X \in [-1,1]$ centrée, la convexité de l'exponentielle (ou l'étude de $g_a$, Q35–Q36) donne $e^{tx} \le \frac{1-x}{2} e^{-t} + \frac{1+x}{2} e^{t}$, d'où $E e^{tX} \le \mathrm{ch}(t) \le e^{t^2/2}$ (Q37–Q38, inégalité de Hoeffding élémentaire). Avec Markov sur $e^{tnS_n}$ et l'indépendance (Q34), on obtient la borne sous-gaussienne $P(|S_n| \ge \varepsilon) \le 2 e^{-n\varepsilon^2/2}$ (Q40), sommable en $n$ (Q41) : Borel–Cantelli (Q42) puis la caractérisation séquentielle de la limite (Q43–Q44) donnent $S_n \to 0$ presque sûrement — la loi forte des grands nombres pour des variables bornées, sans hypothèse de moment d'ordre 2.

## Bilan

**Méthodes à retenir.**

- **Algèbre linéaire (partie I)** : $\Delta : P \mapsto XP'$ est diagonal dans la base canonique de $\mathbb{R}_n[X]$ (valeurs propres $0, \dots, n$) ; tout polynôme en $\Delta$ est diagonalisable dans cette base, de valeurs propres $\lambda_k = k^2 + (a-1)k + b$ ; $\ker \phi_n$ est engendré par les $X^m$ pour les racines entières $m$ de $s^2 + (a-1)s + b = 0$ dans $\llbracket 0, n \rrbracket$ (Q1–Q12). C'est le lien polynômes ↔ solutions de l'équation d'Euler.
- **Équations différentielles (partie II)** : théorème de Cauchy linéaire (espace de solutions de dimension 2 sur un intervalle à coefficients continus) ; changement de variable $x = e^t$ sur $]0,+\infty[$, $x = -e^t$ sur $]-\infty,0[$, qui ramène l'équation d'Euler à $u'' + (a-1)u' + bu = 0$ (Q13–Q17) ; raccordement $C^2$ en 0 : seules les solutions polynomiales $A x^2$ se prolongent (Q18).
- **Séries entières et Bessel (partie III)** : rayon (Hadamard/d'Alembert), dérivation terme à terme, produit de Cauchy ; l'ansatz $J_0 = \sum c_k x^k$ donne $c_{2k+1} = 0$, $c_{2k} = (-1)^k/(4^k (k!)^2)$, rayon $+\infty$ (Q20–Q21) ; l'inverse d'une série entière valant 1 en 0 existe avec un rayon $> 0$ (récurrence (5), majoration $M(M+1)^{k-1}/r^k$, Q23–Q26) ; variation de la constante via $(x J_0^2 \lambda')' = 0$ : seconde solution $\eta + J_0 \ln$, espace des solutions de dimension 2 sur $]0, R_\eta[$ (Q27–Q30).
- **Probabilités (problème 2)** : Markov, astuce exponentielle $P(S_n \ge \varepsilon) \le (E e^{tX})^n e^{-tn\varepsilon}$, inégalité de convexité $E e^{tX} \le \mathrm{ch}(t) \le e^{t^2/2}$ pour $X \in [-1,1]$ centrée (Q35–Q38), d'où $P(|S_n| \ge \varepsilon) \le 2 e^{-n\varepsilon^2/2}$ (Q40), série convergente (Q41), Borel–Cantelli (Q42), caractérisation séquentielle de la limite (Q43–Q44) : $S_n \to 0$ p.s.

**Pré-requis à revoir** : endomorphismes et bases propres, stabilité ; théorème de Cauchy linéaire, équations à coefficients constants ; séries entières (rayon, produit de Cauchy, inversion) ; espérance discrète, Markov, indépendance, Borel–Cantelli.

**Questions classiques transposables** : Q2/Q5 (exprimer $X^2P''$ avec $\Delta$), Q10–Q12 (noyau de $\phi_n$ et racines entières), Q14–Q15 (Euler → coefficients constants), Q18 (prolongement $C^2$ en 0), Q20 (récurrence de Bessel), Q25 (inverse d'une série entière), Q27 (variation de la constante), Q34–Q40 (moments exponentiels et Hoeffding), Q42–Q44 (Borel–Cantelli et convergence p.s.).

**Limites** : le texte source étant un extrait de PDF, quelques formules d'affichage (Q20, Q34, Q35, Q38) sont mal reconnues et ont été reconstituées à partir des indications internes de l'énoncé ; aucune donnée numérique n'a été inventée (le sujet n'en comporte pas) — voir la revue.
