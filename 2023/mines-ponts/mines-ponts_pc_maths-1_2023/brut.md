# Mines-Ponts PC — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cb2b9e45dab387e637492416186e41ded9a33ec9#diff-2b4157f7d53360dd9eff1fb1b00932e9b5c11eee6f9a18eb791eb0e075fb45bd) |

## Présentation du sujet

Épreuve de Mathématiques I du concours Mines-Ponts, filière PC, session 2023 (durée 3 heures, calculatrice interdite). Le problème, intitulé « Quelques inégalités de convexité autour du déterminant », comporte cinq parties et 24 questions portant sur les matrices symétriques réelles, leurs valeurs propres et le déterminant :

- **Partie 1 (Q1–Q4)** : caractérisation spectrale de $S_n^+(\mathbb R)$ et $S_n^{++}(\mathbb R)$, convexité de ces ensembles, existence d'une racine carrée, inégalité de Jensen pour une fonction convexe ;
- **Partie 2 (Q5–Q7)** : inégalité arithmético-géométrique appliquée aux valeurs propres (Q5), norme de Hilbert–Schmidt et valeurs propres (Q6), minoration de l'écart entre moyenne arithmétique et moyenne géométrique des valeurs propres (Q7) ;
- **Partie 3 (Q8–Q12)** : réduction simultanée de $A \in S_n^{++}(\mathbb R)$ et d'une matrice symétrique $B$ (Q8), convexité de $t \mapsto \ln(1+e^t)$ (Q9), inégalité de Minkowski pour le déterminant (Q10), log-concavité du déterminant sur $S_n^{++}(\mathbb R)$ (Q11–Q12) ;
- **Partie 4 (Q13–Q14)** : expression polynomiale de $t \mapsto \det(I_n + tA)$ (Q13) et majoration de son logarithme (Q14) ;
- **Partie 5 (Q15–Q24)** : régularité et développement limité de $t \mapsto \det(A+tM)$ (Q15–Q18), développement limité de l'inverse (Q19), position de la courbe de $\varphi_\alpha(t) = \frac{1}{\alpha}\det(A+tM)^{-\alpha}$ par rapport à sa tangente en $0$ pour $\alpha > -1/n$ et $\alpha \ne 0$ (Q20–Q24).

Aucune question ne dépend d'une figure.

## Partie 1 — Questions préliminaires

### Q1
#### Solution

Par le théorème spectral, $S = P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^\top$ avec $P$ orthogonale et $\lambda_i \in \mathrm{Sp}(S)$. Pour $X \neq 0$, en posant $Y = P^\top X \neq 0$ :

$$\langle SX, X\rangle = \sum_{i=1}^n \lambda_i\, y_i^2$$

Si $\mathrm{Sp}(S) \subset \mathbb R_+$, tous les $\lambda_i$ sont positifs, donc $\langle SX,X\rangle \ge 0$ pour tout $X \neq 0$ : $S \in S_n^+(\mathbb R)$.

Réciproquement, si $S \in S_n^+(\mathbb R)$, on applique la définition à chaque vecteur propre $X_i$ (colonne $i$ de $P$) : $\langle SX_i, X_i\rangle = \lambda_i \ge 0$.

$$\boxed{S \in S_n^+(\mathbb R) \iff \mathrm{Sp}(S) \subset \mathbb R_+}$$

### Q2
#### Solution

Les deux ensembles contiennent $I_n$ et toute combinaison linéaire de matrices symétriques est symétrique.

Soient $S, T \in S_n^+(\mathbb R)$, $t \in [0,1]$ et $X \neq 0$. Par linéarité du produit scalaire :

$$\big\langle \big((1-t)S + tT\big)X, X\big\rangle = (1-t)\langle SX,X\rangle + t\langle TX,X\rangle \ge 0$$

Donc $(1-t)S + tT \in S_n^+(\mathbb R)$ : **$S_n^+(\mathbb R)$ est une partie convexe de $M_n(\mathbb R)$**. Le même calcul avec des inégalités strictes montre que **$S_n^{++}(\mathbb R)$ est convexe**.

Ce ne sont pas des sous-espaces vectoriels : $0 \notin S_n^{++}(\mathbb R)$ car $\langle 0X, X\rangle = 0$ n'est pas strictement positif ; et $S_n^+(\mathbb R)$ n'est pas stable par passage à l'opposé, car $I_n \in S_n^+(\mathbb R)$ tandis que pour $X \neq 0$, $\langle -X, X\rangle = -\|X\|^2 < 0$, donc $-I_n \notin S_n^+(\mathbb R)$.

### Q3
#### Solution

$A \in S_n^{++}(\mathbb R)$ admet $n$ valeurs propres strictement positives, comptées avec multiplicité. Avec la diagonalisation $A = P\,\mathrm{diag}(\lambda_1,\dots,\lambda_n)\,P^\top$ avec $P$ orthogonale et $\lambda_i > 0$, on pose :

$$S = P\,\mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})\,P^\top$$

$S$ est symétrique, $\mathrm{Sp}(S) = \{\sqrt{\lambda_i} \mid 1 \le i \le n\} \subset \mathbb R_+^*$, donc, d'après la caractérisation admise, $S \in S_n^{++}(\mathbb R)$, et $S^2 = A$.

### Q4
#### Solution

Récurrence sur $p$. Pour $p = 1$, on a $\lambda_1 = 1$ et l'inégalité est une égalité. Supposons la propriété vraie au rang $p$, et prenons $\lambda_1,\dots,\lambda_{p+1} \ge 0$ de somme $1$ et $x_1,\dots,x_{p+1} \in I$. Si $\lambda_{p+1} = 1$, le résultat est trivial. Sinon, on pose $\mu = 1 - \lambda_{p+1} = \sum_{i=1}^p \lambda_i > 0$ et :

$$y = \sum_{i=1}^p \frac{\lambda_i}{\mu}\, x_i$$

Comme $I$ est un intervalle, $y \in [\min_{i \le p} x_i,\, \max_{i \le p} x_i] \subset I$. L'hypothèse de récurrence appliquée aux $p$ points $x_1,\dots,x_p$ avec les poids $\lambda_i/\mu$ donne $f(y) \le \sum_{i=1}^p \frac{\lambda_i}{\mu} f(x_i)$. La convexité de $f$ (cas $p = 2$ de la définition) donne alors :

$$
\begin{aligned}
f\!\left(\sum_{i=1}^{p+1} \lambda_i x_i\right)
&= f(\mu y + \lambda_{p+1} x_{p+1}) \\
&\le \mu f(y) + \lambda_{p+1} f(x_{p+1}) \\
&\le \sum_{i=1}^{p+1} \lambda_i f(x_i).
\end{aligned}
$$

Ceci achève la récurrence.

$$\boxed{f\!\left(\sum_{i=1}^p \lambda_i x_i\right) \le \sum_{i=1}^p \lambda_i f(x_i)}$$

## Partie 2 — Une première inégalité de convexité

### Q5
#### Solution

Notons $\lambda_1,\dots,\lambda_n \ge 0$ les valeurs propres de $M$. Alors $\det(M) = \prod_{i=1}^n \lambda_i \ge 0$ et $\mathrm{Tr}(M) = \sum_{i=1}^n \lambda_i > 0$ (car $M$ est non nulle). Si $\det(M) = 0$, l'inégalité demandée est immédiate. Sinon, tous les $\lambda_i$ sont strictement positifs. La fonction $x \mapsto -\ln x$ est convexe sur $\mathbb R_+^*$ (sa dérivée seconde vaut $1/x^2 > 0$). Par Jensen (Q4) avec les poids $1/n$ :

$$-\ln\!\left(\frac{\mathrm{Tr}(M)}{n}\right) \le \frac{1}{n}\sum_{i=1}^n (-\ln \lambda_i) = -\ln\!\big(\det(M)^{1/n}\big)$$

d'où, par croissance de $\ln$ :

$$\boxed{\frac{\mathrm{Tr}(M)}{n} \ge \det(M)^{1/n}}$$

### Q6
#### Solution

Comme $M$ est symétrique, $M^\top M = M^2$, et dans une base orthonormée de vecteurs propres de $M$ :

$$\|M\|_2^2 = \mathrm{Tr}(M^\top M) = \mathrm{Tr}(M^2) = \sum_{i=1}^n \lambda_i^2$$

$$\boxed{\|M\|_2 = \sqrt{\sum_{i=1}^n \lambda_i^2}}$$

### Q7
#### Solution

Posons $g = \det(M)^{1/n} = \big(\prod_{i=1}^n \lambda_i\big)^{1/n}$. Alors :

$$\|M - gI_n\|_2^2 = \mathrm{Tr}\big((M - gI_n)^2\big) = \sum_{i=1}^n (\lambda_i - g)^2$$

L'inégalité admise après Q5, appliquée aux $x_i = \lambda_i$ et avec $m = \frac{1}{n}\sum \lambda_i = \frac{\mathrm{Tr}(M)}{n}$, s'écrit :

$$2\max_i \lambda_i \cdot (m - g) \ge \frac{1}{n}\sum_{i=1}^n (\lambda_i - g)^2 = \frac{1}{n}\|M - gI_n\|_2^2$$

Or $\lambda_{\max} \le \sqrt{\sum \lambda_i^2} = \|M\|_2$ et $m - g \ge 0$ d'après Q5. On peut donc diviser par $2\|M\|_2>0$ puisque $M\ne 0$. Il vient

$$\boxed{\frac{\mathrm{Tr}(M)}{n} - \det(M)^{1/n} \ge \frac{1}{2n\|M\|_2}\,\|M - \det(M)^{1/n} I_n\|_2^2}$$

## Partie 3 — On continue avec de la convexité

### Q8
#### Solution

D'après Q3, il existe $S \in S_n^{++}(\mathbb R)$ telle que $A = S^2$. La matrice $C = S^{-1}BS^{-1}$ est symétrique réelle, donc il existe $P$ orthogonale et $D = \mathrm{diag}(d_1,\dots,d_n)$ telles que $C = PDP^\top$. En posant $Q = SP \in GL_n(\mathbb R)$ :

$$QQ^\top = SPP^\top S = S^2 = A$$

$$QDQ^\top = SPDP^\top S = SCS = B$$

Si de plus $B \in S_n^{++}(\mathbb R)$, alors pour $X \neq 0$, en posant $Y = Q^\top X \neq 0$ :

$$\langle BX, X\rangle = \langle D Y, Y\rangle = \sum_{i=1}^n d_i\, y_i^2 > 0$$

En prenant $Y = e_i$ (c'est-à-dire $X = Q^{-\top}e_i$), on obtient $d_i > 0$ : **les éléments diagonaux de $D$ sont strictement positifs**.

### Q9
#### Solution

Pour $f(t) = \ln(1+e^t)$ : $f'(t) = \dfrac{e^t}{1+e^t}$ et

$$f''(t) = \frac{e^t}{(1+e^t)^2} > 0$$

**La fonction $t \mapsto \ln(1+e^t)$ est strictement convexe sur $\mathbb R$.**

### Q10
#### Solution

D'après Q8, on écrit $A = QQ^\top$ et $B = QDQ^\top$ avec $Q \in GL_n(\mathbb R)$ et $D = \mathrm{diag}(d_1,\dots,d_n)$, où $d_i > 0$ puisque $A, B \in S_n^{++}(\mathbb R)$. Alors $A + B = Q(I_n + D)Q^\top$, donc :

$$\det(A+B) = \det(A)\prod_{i=1}^n (1+d_i)$$

$$\det(B) = \det(A)\prod_{i=1}^n d_i$$

Posons $t_i = \ln d_i$. Par convexité de $f = \ln(1+e^\cdot)$ (Q9) et Jensen (Q4) :

$$
\begin{aligned}
\frac{1}{n}\sum_{i=1}^n \ln(1+d_i)
&= \frac{1}{n}\sum_{i=1}^n f(t_i) \\
&\ge f\!\left(\frac{1}{n}\sum_{i=1}^n t_i\right) \\
&= \ln\!\left(1 + \Big(\prod_{i=1}^n d_i\Big)^{1/n}\right).
\end{aligned}
$$

En passant à l'exponentielle puis en multipliant par $\det(A)^{1/n}$ :

$$\boxed{\det(A+B)^{1/n} \ge \det(A)^{1/n} + \det(B)^{1/n}}$$

### Q11
#### Solution

Soient $A, B \in S_n^{++}(\mathbb R)$. Aux bornes $t = 0$ et $t = 1$, l'inégalité est une égalité.

Pour $t \in ]0,1[$, les matrices $(1-t)A$ et $tB$ appartiennent à $S_n^{++}(\mathbb R)$, donc Q10 donne :

$$\det((1-t)A + tB)^{1/n} \ge (1-t)\det(A)^{1/n} + t\det(B)^{1/n}$$

Par concavité de $\ln$ sur $\mathbb R_+^*$, on a $(1-t)u + tv \ge u^{1-t}v^t$ pour $u, v > 0$, donc :

$$\det((1-t)A + tB)^{1/n} \ge \det(A)^{(1-t)/n}\det(B)^{t/n}$$

et en élevant à la puissance $n$, on obtient

$$\boxed{\det((1-t)A + tB) \ge \det(A)^{1-t}\det(B)^t}$$

Supposons maintenant $A, B \in S_n^+(\mathbb R)$. Si $\det(A)\det(B) > 0$, toutes les valeurs propres de $A$ et de $B$ sont strictement positives (Q1), donc $A, B \in S_n^{++}(\mathbb R)$ et le cas précédent s'applique.

Si $\det(A)\det(B) = 0$ et $0 < t < 1$, les deux exposants sont strictement positifs. Le membre de droite est nul et le membre de gauche est positif ou nul, car $(1-t)A + tB \in S_n^+(\mathbb R)$ (Q2).

Aux bornes, on omet le facteur d'exposant nul pour éviter $0^0$. Les deux membres valent alors $\det(A)$ pour $t = 0$ et $\det(B)$ pour $t = 1$. **L'inégalité reste valable pour $A, B \in S_n^+(\mathbb R)$.**

### Q12
#### Solution

$S_n^{++}(\mathbb R)$ est convexe (Q2) et le déterminant y est strictement positif. En passant au logarithme dans Q11 :

$$\ln\det((1-t)A + tB) \ge (1-t)\ln\det(A) + t\ln\det(B)$$

**La fonction $\ln \circ \det$ est concave sur $S_n^{++}(\mathbb R)$.**

## Partie 4 — Encore de la convexité !

### Q13
#### Solution

Soient $\lambda_1,\dots,\lambda_n > 0$ les valeurs propres de $A$. Celles de $I_n + tA$ sont les $1 + t\lambda_i$, donc pour tout $t \in \mathbb R$ :

$$g(t) = \det(I_n + tA) = \prod_{i=1}^n (1 + t\lambda_i)$$

C'est un polynôme en $t$ de degré $n$ : **$g$ est de classe $C^\infty$ sur $\mathbb R$.**

### Q14
#### Solution

Pour $t \ge 0$, avec les mêmes valeurs propres $\lambda_i > 0$ :

$$\ln\det(I_n + tA) = \sum_{i=1}^n \ln(1 + t\lambda_i)$$

Or $\ln(1+u) \le u$ pour tout $u \ge 0$, et $t\lambda_i \ge 0$, donc :

$$\boxed{\ln\det(I_n + tA) \le \sum_{i=1}^n t\lambda_i = \mathrm{Tr}(A)\,t \qquad (t \ge 0)}$$

## Partie 5 — Et pour finir... de la convexité !

### Q15
#### Solution

Notons $A_j$ et $M_j$ les colonnes de $A$ et de $M$. On a

$$f_A(t) = \det(A_1+tM_1,\dots,A_n+tM_n).$$

Par multilinéarité du déterminant, chaque terme du développement où l'on choisit $k$ colonnes de $tM$ et les autres dans $A$ est un multiple constant de $t^k$, avec $0 \le k \le n$.

C'est un polynôme en $t$ de degré au plus $n$ : **$f_A$ est de classe $C^\infty$ sur $\mathbb R$.**

### Q16
#### Solution

La fonction $X \mapsto \langle AX, X\rangle$ est continue et strictement positive sur la sphère unité $S = \{X \in M_{n,1}(\mathbb R) : \|X\| = 1\}$. Comme $S$ est non vide, fermée et bornée en dimension finie, le théorème des bornes atteintes donne $m := \min_{X \in S} \langle AX, X\rangle > 0$.

Pour $X \in S$, l'inégalité de Cauchy–Schwarz appliquée à chaque ligne de $M$ donne

$$
\begin{aligned}
\|MX\|^2 &\le \sum_{i=1}^n \Big(\sum_{j=1}^n m_{ij}^2\Big)\|X\|^2 \\
&= \mathrm{Tr}(M^\top M) \\
&= \|M\|_2^2.
\end{aligned}
$$

Par une nouvelle application de Cauchy–Schwarz,

$$|\langle MX, X\rangle| \le \|MX\|\,\|X\| \le \|M\|_2$$

Si $M = 0$, on prend $\varepsilon_0 = 1$. Sinon, posons $\varepsilon_0 = \dfrac{m}{2\|M\|_2} > 0$. Pour $|t| < \varepsilon_0$ et $X \in S$ :

$$\langle (A+tM)X, X\rangle \ge m - |t|\,\|M\|_2 > \frac{m}{2} > 0$$

Pour $X \ne 0$, on applique cette positivité à $X/\|X\|$ et on multiplie par $\|X\|^2$. La matrice $A+tM$ est symétrique.

**Donc $A + tM \in S_n^{++}(\mathbb R)$ pour tout $t \in ]-\varepsilon_0, \varepsilon_0[$.**

### Q17
#### Solution

Traitons d'abord le cas $A = I_n$. Si $\mu_1,\dots,\mu_n$ sont les valeurs propres de $M$ :

$$
\begin{aligned}
\det(I_n + tM) &= \prod_{i=1}^n (1 + t\mu_i) \\
&= 1 + t\sum_{i=1}^n \mu_i + o(t) \\
&= 1 + \mathrm{Tr}(M)\,t + o(t).
\end{aligned}
$$

Dans le cas général, soit $S \in S_n^{++}(\mathbb R)$ telle que $S^2 = A$ (Q3). Alors $A + tM = S\,(I_n + tN)\,S$ avec $N = S^{-1}MS^{-1}$ symétrique, d'où :

$$f_A(t) = \det(A)\,\det(I_n + tN) = \det(A)\big(1 + \mathrm{Tr}(N)\,t + o(t)\big)$$

et $\mathrm{Tr}(N) = \mathrm{Tr}(S^{-1}MS^{-1}) = \mathrm{Tr}(S^{-2}M) = \mathrm{Tr}(A^{-1}M)$ par cyclicité de la trace, donc :

$$\boxed{f_A(t) = \det(A) + \det(A)\,\mathrm{Tr}(A^{-1}M)\,t + o(t)}$$

### Q18
#### Solution

Fixons $t \in ]-\varepsilon_0, \varepsilon_0[$. La matrice $B := A + tM$ est symétrique définie positive (Q16) et $M$ est symétrique. On peut donc appliquer Q17 à $B$ avec l'accroissement $h$ tendant vers $0$.

$$
\begin{aligned}
f_A(t+h) &= \det(B + hM) \\
&= \det(B) + h\det(B)\,\mathrm{Tr}(B^{-1}M) + o(h).
\end{aligned}
$$

On lit le coefficient de $h$ dans ce développement limité.

$$\boxed{f_A'(t) = \det(A+tM)\,\mathrm{Tr}\big((A+tM)^{-1}M\big) \qquad (|t| < \varepsilon_0)}$$

### Q19
#### Solution

En dérivant l'identité $\Phi(t)(A + tM) = I_n$ :

$$\Phi'(t)(A+tM) + \Phi(t)M = 0$$

En $t = 0$, il vient $\Phi'(0)A = -A^{-1}M$, soit $\Phi'(0) = -A^{-1}MA^{-1}$. Comme $\Phi$ est de classe $C^1$, le développement de Taylor–Young à l'ordre 1 en 0 donne :

$$\boxed{\Phi(t) = A^{-1} - A^{-1}MA^{-1}\,t + o(t)}$$

### Q20
#### Solution

Soit $\alpha \in ]-1/n,+\infty[ \setminus \{0\}$. Sur $]-\varepsilon_0, \varepsilon_0[$, on a $f_A(t) = \det(A+tM) > 0$ (Q16), donc $\varphi_\alpha(t) = \frac{1}{\alpha} f_A(t)^{-\alpha}$ est bien définie, et dérivable comme composée de fonctions dérivables. Avec Q18 :

$$\varphi_\alpha'(t) = -f_A(t)^{-\alpha-1} f_A'(t) = -f_A(t)^{-\alpha}\,\mathrm{Tr}\big((A+tM)^{-1}M\big)$$

$$\boxed{\varphi_\alpha'(t) = -\mathrm{Tr}\big((A+tM)^{-1}M\big)\,\det(A+tM)^{-\alpha}}$$

### Q21
#### Solution

$f_A$ est $C^\infty$ (Q15) et $\Phi$ est $C^1$ (admis), donc $\varphi_\alpha'$ est $C^1$ : $\varphi_\alpha$ est deux fois dérivable sur $]-\varepsilon_0, \varepsilon_0[$. En dérivant l'expression de Q20 :

$$\varphi_\alpha''(t) = \alpha f_A(t)^{-\alpha-1} f_A'(t)\,\mathrm{Tr}(\Phi(t)M) - f_A(t)^{-\alpha}\,\mathrm{Tr}(\Phi'(t)M)$$

En $t = 0$, avec $f_A(0) = \det(A)$, $f_A'(0) = \det(A)\,\mathrm{Tr}(A^{-1}M)$ (Q17), $\Phi(0) = A^{-1}$ et $\Phi'(0) = -A^{-1}MA^{-1}$ (Q19) :

$$
\varphi_\alpha''(0) = \det(A)^{-\alpha}\Big[\alpha\,\mathrm{Tr}(A^{-1}M)^2 + \mathrm{Tr}(A^{-1}MA^{-1}M)\Big]
$$

$$\boxed{\varphi_\alpha''(0) = \det(A)^{-\alpha}\Big(\alpha\,\mathrm{Tr}(A^{-1}M)^2 + \mathrm{Tr}\big((A^{-1}M)^2\big)\Big)}$$

### Q22
#### Solution

Soit $S \in S_n^{++}(\mathbb R)$ telle que $S^2 = A$ (Q3). Alors :

$$S\,(A^{-1}M)\,S^{-1} = S^{-1}MS^{-1}$$

et $S^{-1}MS^{-1}$ est symétrique réelle puisque $M$ l'est. **La matrice $A^{-1}M$ est donc semblable à la matrice symétrique réelle $S^{-1}MS^{-1}$.**

### Q23
#### Solution

D'après Q22, $A^{-1}M$ est semblable à une matrice symétrique réelle : elle admet $n$ valeurs propres réelles $\mu_1,\dots,\mu_n$, avec :

$$\mathrm{Tr}(A^{-1}M) = \sum_{i=1}^n \mu_i$$

$$\mathrm{Tr}\big((A^{-1}M)^2\big) = \sum_{i=1}^n \mu_i^2$$

Si $\alpha > 0$, alors $\alpha\big(\sum \mu_i\big)^2 + \sum \mu_i^2 \ge 0$. Si $-1/n < \alpha < 0$, Cauchy–Schwarz donne $\big(\sum \mu_i\big)^2 \le n\sum \mu_i^2$, et comme $\alpha < 0$ :

$$\alpha\Big(\sum_{i=1}^n \mu_i\Big)^2 \ge \alpha n\sum_{i=1}^n \mu_i^2$$

d'où $\alpha\big(\sum\mu_i\big)^2 + \sum\mu_i^2 \ge (1 + n\alpha)\sum\mu_i^2 \ge 0$, car $1 + n\alpha > 0$. Comme $\det(A)^{-\alpha} > 0$ :

$$\boxed{\varphi_\alpha''(0) \ge 0}$$

### Q24
#### Solution

Par Taylor–Young à l'ordre 2 en 0 (Q21) :

$$\varphi_\alpha(t) = \varphi_\alpha(0) + \varphi_\alpha'(0)\,t + \frac{t^2}{2}\big(\varphi_\alpha''(0) + o(1)\big)$$

avec $\varphi_\alpha(0) = \frac{1}{\alpha}\det(A)^{-\alpha}$ et $\varphi_\alpha'(0) = -\mathrm{Tr}(A^{-1}M)\det(A)^{-\alpha}$ (Q20 en $t = 0$). Si $\varphi_\alpha''(0) > 0$, le terme $\frac{t^2}{2}\big(\varphi_\alpha''(0) + o(1)\big)$ est positif pour $0 < |t| < \eta$ avec $\eta$ assez petit, donc pour tout $t \in ]-\eta, \eta[$ :

$$\boxed{\frac{1}{\alpha}\det(A+tM)^{-\alpha} \ge \frac{1}{\alpha}\det(A)^{-\alpha} - \mathrm{Tr}(A^{-1}M)\,\det(A)^{-\alpha}\,t}$$

## Bilan

- **Partie 1** : $S_n^+(\mathbb R)$ (resp. $S_n^{++}(\mathbb R)$) = matrices symétriques de spectre inclus dans $\mathbb R_+$ (resp. $\mathbb R_+^*$) ; ce sont des cônes convexes, non vectoriels ; racine carrée spectrale dans $S_n^{++}$ ; inégalité de Jensen discrète.
- **Partie 2** : inégalité arithmético-géométrique sur les valeurs propres, $\frac{\mathrm{Tr}(M)}{n} \ge \det(M)^{1/n}$ ; norme de Hilbert–Schmidt $\|M\|_2^2 = \sum \lambda_i^2$ ; minoration de l'écart $\frac{\mathrm{Tr}(M)}{n} - \det(M)^{1/n}$ par $\frac{1}{2n\|M\|_2}\|M - \det(M)^{1/n}I_n\|_2^2$.
- **Partie 3** : réduction simultanée $A = QQ^\top$, $B = QDQ^\top$ avec $Q$ inversible ; convexité de $\ln(1+e^t)$ ; **inégalité de Minkowski pour le déterminant** $\det(A+B)^{1/n} \ge \det(A)^{1/n} + \det(B)^{1/n}$ ; **log-concavité de $\det$ sur $S_n^{++}(\mathbb R)$** (Q11–Q12).
- **Partie 4** : $g(t) = \prod(1+t\lambda_i)$ est polynomiale ; $\ln\det(I_n+tA) \le t\,\mathrm{Tr}(A)$ pour $t \ge 0$.
- **Partie 5** : $f_A(t) = \det(A) + \det(A)\mathrm{Tr}(A^{-1}M)t + o(t)$ et $f_A'(t) = f_A(t)\mathrm{Tr}((A+tM)^{-1}M)$ ; $(A+tM)^{-1} = A^{-1} - A^{-1}MA^{-1}t + o(t)$ ; pour $\alpha > -1/n$ et $\alpha \ne 0$, $\varphi_\alpha : t \mapsto \frac{1}{\alpha}\det(A+tM)^{-\alpha}$ vérifie $\varphi_\alpha''(0) \ge 0$ (matrice $A^{-1}M$ semblable à une symétrique réelle + Cauchy–Schwarz). Si $\varphi_\alpha''(0)>0$, la courbe est localement au-dessus de sa tangente en $0$ (Q24).
