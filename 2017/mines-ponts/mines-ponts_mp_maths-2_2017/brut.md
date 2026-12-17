# Mines-Ponts MP — Maths 2 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deuxième épreuve de mathématiques du concours Mines-Ponts, filière MP, session 2017 (durée 4 h, calculatrice et tout dispositif électronique interdits). Le sujet est un problème en cinq parties indépendantes (22 questions) intitulé « Sous-groupes compacts du groupe linéaire ».

- **Partie A (Q1–Q3)** : matrices symétriques définies positives — caractérisation spectrale, factorisation $S = R^T R$, convexité de $S_n^{++}(\mathbb{R})$ ;
- **Partie B (Q4–Q6)** : préliminaires — compacité de l'enveloppe convexe d'un compact, endomorphismes conservant l'orthogonalité, compacité de $O(n)$ dans $M_n(\mathbb{R})$ muni de $\langle A, B\rangle = \mathrm{Tr}(A^T B)$ ;
- **Partie C (Q7–Q10)** : propriétés de la compacité — suites $\delta$-séparées, recouvrement fini par des boules, nombre de Lebesgue d'un recouvrement ouvert, propriété des intersections finies ;
- **Partie D (Q11–Q18)** : théorème du point fixe de Markov-Kakutani — norme invariante strictement convexe $N_G$, moyennes de Cesàro et point fixe d'un endomorphisme stabilisant un compact convexe, puis point fixe commun à un sous-groupe compact $G$ de $GL(E)$ ;
- **Partie E (Q19–Q22)** : application — tout sous-groupe compact de $GL_n(\mathbb{R})$ est conjugué à un sous-groupe de $O(n)$ ; corollaire : un sous-groupe compact de $GL_n(\mathbb{R})$ contenant $O(n)$ est égal à $O(n)$.

Notions mobilisées : réduction des endomorphismes symétriques et orthogonaux, compacité et compacité séquentielle en espace métrique, convexité, continuité, cas d'égalité de l'inégalité triangulaire.

**Limite de la source** : le sujet a été extrait en texte ; quelques glyphes sont dégradés (produit scalaire, norme, signes d'appartenance, $\mathbb{R}_+^*$ en Q1) et ont été rétablis d'après le contexte (voir la revue). Aucune figure n'intervient dans l'énoncé.

## A — Préliminaires sur les matrices symétriques

### Q1
#### Solution
$S \in S_n(\mathbb{R})$ est diagonalisable dans une base orthonormée : il existe $P \in O(n)$ et $D = \mathrm{diag}(\lambda_1,\dots,\lambda_n)$ telles que $S = P^T D P$, et le spectre de $S$ est $\{\lambda_1,\dots,\lambda_n\}$. Pour $X \in M_{n,1}(\mathbb{R})$, posons $Y = P X$ ; alors $X \neq 0 \iff Y \neq 0$ et

$$\begin{aligned}
X^T S X &= Y^T D Y \\
&= \sum_{i=1}^n \lambda_i y_i^2.
\end{aligned}$$

Si tous les $\lambda_i$ sont strictement positifs, alors pour $X \neq 0$ (au moins un $y_i \neq 0$) :

$$X^T S X = \sum_{i=1}^n \lambda_i y_i^2 > 0$$

donc $S$ est définie positive.

Réciproquement, si $S$ est définie positive, pour chaque $i$ le vecteur $X = P^T e_i$ est non nul, donc

$$\lambda_i = e_i^T D e_i = X^T S X > 0.$$

$$\boxed{S \in S_n^{++}(\mathbb{R}) \iff \mathrm{Sp}(S) \subset \mathbb{R}_+^*.}$$

### Q2
#### Solution
Si $S \in S_n^{++}(\mathbb{R})$, avec les notations de Q1 les $\lambda_i$ sont $> 0$. Posons $D^{1/2} = \mathrm{diag}(\sqrt{\lambda_1},\dots,\sqrt{\lambda_n})$ et $R = D^{1/2} P$. Alors

$$R^T R = P^T D^{1/2} D^{1/2} P = P^T D P = S$$

et $\det R = \det(D^{1/2})\,\det P = \pm(\lambda_1\cdots\lambda_n)^{1/2} \neq 0$, donc $R \in GL_n(\mathbb{R})$.

Réciproquement, si $S = R^T R$ avec $R \in GL_n(\mathbb{R})$, alors $S^T = S$, donc $S \in S_n(\mathbb{R})$, et pour $X \neq 0$ on a $R X \neq 0$, d'où

$$X^T S X = X^T R^T R X = \|R X\|^2 > 0.$$

Ainsi $R^T R \in S_n^{++}(\mathbb{R})$.

### Q3
#### Solution
Soient $S, T \in S_n^{++}(\mathbb{R})$ et $\lambda \in [0,1]$. La matrice $A = (1-\lambda)S + \lambda T$ est symétrique. Pour $X \neq 0$ :

$$X^T A X = (1-\lambda)\, X^T S X + \lambda\, X^T T X.$$

Les deux termes sont positifs ou nuls, et au moins l'un est strictement positif (si $\lambda < 1$, le premier ; si $\lambda = 1$, le second), donc $X^T A X > 0$ : $A \in S_n^{++}(\mathbb{R})$.

$$\boxed{S_n^{++}(\mathbb{R}) \text{ est convexe}.}$$

## B — Autres préliminaires

### Q4
#### Solution
On définit $\varphi : \mathbb{R}^{n+1} \times E^{n+1} \to E$ par

$$\varphi\big((\lambda_1,\dots,\lambda_{n+1}), (x_1,\dots,x_{n+1})\big) = \sum_{i=1}^{n+1} \lambda_i x_i.$$

D'après la caractérisation admise de l'enveloppe convexe :

$$\mathrm{Conv}(K) = \Big\{ \sum_{i=1}^{n+1} \lambda_i x_i : x_i \in K,\ (\lambda_i) \in H \Big\} = \varphi(H \times K^{n+1}).$$

$H = \{\lambda \in (\mathbb{R}_+)^{n+1} : \sum \lambda_i = 1\}$ est fermé (intersection du fermé $(\mathbb{R}_+)^{n+1}$ avec la fibre au-dessus du fermé $\{1\}$ de la forme linéaire continue $\lambda \mapsto \sum \lambda_i$) et borné ($0 \le \lambda_i \le 1$), donc compact. $K^{n+1}$, produit fini de compacts, est compact, donc $H \times K^{n+1}$ est compact. $\varphi$ est continue, somme finie d'applications bilinéaires continues $(\lambda_i, x_i) \mapsto \lambda_i x_i$. L'image d'un compact par une application continue est compacte :

$$\boxed{\mathrm{Conv}(K) = \varphi(H \times K^{n+1}) \text{ est un compact de } E.}$$

### Q5
#### Solution
Soit $(e_1,\dots,e_n)$ une base orthonormée de $E$. Pour $i \in \{2,\dots,n\}$, $\langle e_1 + e_i, e_1 - e_i\rangle = \|e_1\|^2 - \|e_i\|^2 = 0$, donc par hypothèse :

$$\begin{aligned}
\langle g(e_1+e_i), g(e_1-e_i)\rangle &= 0 \\
\|g(e_1)\|^2 - \|g(e_i)\|^2 &= 0,
\end{aligned}$$

d'où $\|g(e_i)\| = \|g(e_1)\| =: k \ge 0$ pour tout $i$. De plus, pour $i \neq j$, $\langle e_i, e_j\rangle = 0$ donne $\langle g(e_i), g(e_j)\rangle = 0$.

Pour $x = \sum x_i e_i \in E$ :

$$\begin{aligned}
\|g(x)\|^2 &= \sum_{i=1}^n x_i^2 \|g(e_i)\|^2 + 2\sum_{i<j} x_i x_j \langle g(e_i), g(e_j)\rangle \\
&= k^2 \sum_{i=1}^n x_i^2 \\
&= k^2 \|x\|^2.
\end{aligned}$$

Donc $\|g(x)\| = k\|x\|$ pour tout $x \in E$. Si $k = 0$, $g = 0$. Si $k > 0$, posons $h = k^{-1} g$ : alors $\|h(x)\| = \|x\|$ pour tout $x$, donc $h$ conserve le produit scalaire (identité de polarisation) et $h \in O(E)$. Dans les deux cas, $g$ est la composée d'une homothétie de rapport $k$ et d'un endomorphisme orthogonal :

$$\boxed{\exists k \geq 0,\ \forall x \in E,\ \|g(x)\| = k\|x\|}$$

$$\boxed{g = k \cdot h \text{ avec } h \in O(E)}$$

### Q6
#### Solution
$O(n) = \{A \in M_n(\mathbb{R}) : A^T A = I_n\}$. C'est un sous-groupe de $GL_n(\mathbb{R})$ : $I_n \in O(n)$ ; si $A, B \in O(n)$, $(AB)^T(AB) = B^T A^T A B = B^T B = I_n$ ; et $A^T = A^{-1} \in O(n)$.

$O(n) = f^{-1}(\{I_n\})$ où $f : A \mapsto A^T A$ est continue, donc $O(n)$ est fermé dans $M_n(\mathbb{R})$. Il est borné : si $A \in O(n)$, ses colonnes forment une base orthonormée de $\mathbb{R}^n$, donc $|a_{ij}| \le 1$ pour tous $i, j$, et en particulier

$$\|A\|_F^2 = \mathrm{Tr}(A^T A) = \mathrm{Tr}(I_n) = n.$$

Fermé et borné dans $M_n(\mathbb{R}) \simeq \mathbb{R}^{n^2}$ (dimension finie), $O(n)$ est compact :

$$\boxed{O(n) \text{ est un sous-groupe compact de } GL_n(\mathbb{R}).}$$

## C — Quelques propriétés de la compacité

### Q7
#### Solution
Raisonnons par l'absurde : supposons qu'il existe une extractrice $\varphi$ telle que $x_{\varphi(k)} \to \ell \in E$. Toute suite convergente est de Cauchy : pour $\varepsilon = \delta > 0$, il existe $K$ tel que pour tous $k, p \ge K$ :

$$\|x_{\varphi(k)} - x_{\varphi(p)}\| < \delta.$$

Mais pour $k \neq p$, $\varphi(k) \neq \varphi(p)$, et l'hypothèse de l'énoncé donne $\|x_{\varphi(k)} - x_{\varphi(p)}\| > \delta$ : contradiction. La suite $(x_n)$ n'admet donc aucune suite extraite convergente.

### Q8
#### Solution
Raisonnons par l'absurde : supposons que pour tout $p \ge 1$ et tous $x_1,\dots,x_p \in E$, $K \not\subset \bigcup_{i=1}^p B(x_i, \delta)$. On construit alors par récurrence une suite $(x_p)$ d'éléments de $K$ telle que $x_{p+1} \in K \setminus \bigcup_{i=1}^p B(x_i, \delta)$ (possible car $K$ n'est pas recouvert par ces boules ; on prend $x_1 \in K$ quelconque). Alors, pour $n > p$, $x_n \notin B(x_p, \delta)$, donc $\|x_n - x_p\| \ge \delta > \delta/2$. D'après Q7 (appliquée avec $\delta/2$), la suite $(x_p)$ n'admet aucune suite extraite convergente. Pourtant $(x_p)$ est à valeurs dans le compact $K$, donc elle admet une suite extraite convergente (en espace métrique, compact équivaut à séquentiellement compact) : contradiction.

Il existe donc $p \ge 1$ et $x_1,\dots,x_p \in K$ tels que

$$\boxed{K \subset \bigcup_{i=1}^p B(x_i, \delta).}$$

### Q9
#### Solution
**Nombre de Lebesgue.** Par l'absurde, supposons que pour tout $\varepsilon > 0$ il existe $x \in K$ tel que pour tout $i \in I$, $B(x, \varepsilon) \not\subset U_i$. Appliqué à $\varepsilon = 1/n$, cela fournit $x_n \in K$ tel que pour tout $i \in I$, $B(x_n, 1/n) \not\subset U_i$. $K$ étant compact, il existe une extractrice $\varphi$ telle que $x_{\varphi(n)} \to x \in K$. Puisque $K \subset \bigcup_{i \in I} U_i$, il existe $i_0 \in I$ avec $x \in U_{i_0}$ ; $U_{i_0}$ étant ouvert, il existe $r > 0$ tel que $B(x, r) \subset U_{i_0}$. Pour $n$ assez grand, $\|x_{\varphi(n)} - x\| < r/2$ et $1/\varphi(n) < r/2$ ; alors pour tout $y \in B(x_{\varphi(n)}, 1/\varphi(n))$ :

$$\|y - x\| \le \|y - x_{\varphi(n)}\| + \|x_{\varphi(n)} - x\| < \frac{1}{\varphi(n)} + \frac{r}{2} < r,$$

donc $B(x_{\varphi(n)}, 1/\varphi(n)) \subset B(x, r) \subset U_{i_0}$, ce qui contredit le choix de $x_{\varphi(n)}$. Ainsi :

$$\exists \varepsilon > 0,\ \forall x \in K,\ \exists i \in I,\ B(x, \varepsilon) \subset U_i.$$

**Recouvrement fini.** D'après Q8 (les centres peuvent être choisis dans $K$), il existe $p \ge 1$ et $x_1,\dots,x_p \in K$ tels que $K \subset \bigcup_{j=1}^p B(x_j, \varepsilon)$. Pour chaque $j$, la propriété ci-dessus donne $i_j \in I$ tel que $B(x_j, \varepsilon) \subset U_{i_j}$. Donc

$$\boxed{K \subset \bigcup_{k=1}^p U_{i_k}.}$$

### Q10
#### Solution
Pour $i \in I$, posons $U_i = E \setminus F_i$ ; c'est un ouvert de $E$ car $F_i$ est fermé. L'hypothèse $\bigcap_{i \in I} F_i = \varnothing$ équivaut à $K \subset \bigcup_{i \in I} U_i$. D'après Q9, il existe une sous-famille finie $(U_{i_1},\dots,U_{i_p})$ telle que $K \subset \bigcup_{k=1}^p U_{i_k}$. Alors, puisque $F_{i_k} \subset K$ :

$$\bigcap_{k=1}^p F_{i_k} = K \setminus \bigcup_{k=1}^p U_{i_k} \subset K \setminus K = \varnothing.$$

$$\boxed{\bigcap_{k=1}^p F_{i_k} = \varnothing.}$$

## D — Théorème du point fixe de Markov-Kakutani

### Q11
#### Solution
Pour $x \in E$ fixé, l'application $u \mapsto \|u(x)\|$ est continue sur $G$ (composée de l'évaluation $u \mapsto u(x)$, linéaire donc continue en dimension finie, et de la norme). $G$ étant compact, cette application y atteint son maximum :

$$N_G(x) = \max_{u \in G} \|u(x)\|$$

est bien définie et finie.

Vérifions les axiomes de norme.

- Positivité : $N_G(x) \ge 0$ ; si $N_G(x) = 0$, comme $\mathrm{Id} \in G$, $\|x\| = \|\mathrm{Id}(x)\| \le N_G(x) = 0$, donc $x = 0$. Réciproquement $N_G(0) = 0$.
- Homogénéité : pour $\lambda \in \mathbb{R}$, $N_G(\lambda x) = \max_u \|\lambda u(x)\| = |\lambda| \max_u \|u(x)\| = |\lambda| N_G(x)$.
- Inégalité triangulaire : pour $x, y \in E$,

$$\begin{aligned}
N_G(x+y) &= \max_{u \in G} \|u(x) + u(y)\| \\
&\le \max_{u \in G} \big(\|u(x)\| + \|u(y)\|\big) \\
&\le \max_{u \in G} \|u(x)\| + \max_{u \in G} \|u(y)\| \\
&= N_G(x) + N_G(y).
\end{aligned}$$

$$\boxed{N_G \text{ est une norme sur } E.}$$

### Q12
#### Solution
**Invariance.** Soit $u \in G$. L'application $v \mapsto v u$ est une bijection de $G$ sur lui-même, donc

$$N_G(u(x)) = \max_{v \in G} \|v(u(x))\| = \max_{w \in G} \|w(x)\| = N_G(x).$$

**Caractérisation de l'égalité.** Soient $x \neq 0$, $y \in E$, et supposons $N_G(x+y) = N_G(x) + N_G(y)$. Par continuité de $u \mapsto \|u(x+y)\|$ et compacité de $G$, il existe $u_0 \in G$ tel que $N_G(x+y) = \|u_0(x+y)\|$. Alors

$$\begin{aligned}
N_G(x) + N_G(y) &= \|u_0(x) + u_0(y)\| \\
&\le \|u_0(x)\| + \|u_0(y)\| \\
&\le N_G(x) + N_G(y),
\end{aligned}$$

donc il y a égalité à chaque étape ; en particulier $\|u_0(x)+u_0(y)\| = \|u_0(x)\| + \|u_0(y)\|$ et $\|u_0(x)\| = N_G(x) > 0$. Le cas d'égalité de l'inégalité triangulaire pour une norme euclidienne ($a \neq 0$) est : $b = \lambda a$ avec $\lambda \ge 0$. Appliqué à $a = u_0(x)$, $b = u_0(y)$, il existe $\lambda \ge 0$ tel que $u_0(y) = \lambda u_0(x)$, d'où $y = \lambda x$.

Réciproquement, si $y = \lambda x$ avec $\lambda \ge 0$ :

$$N_G(x+y) = N_G((1+\lambda)x) = (1+\lambda)N_G(x) = N_G(x) + N_G(y).$$

$$\boxed{\forall x \neq 0,\ \forall y \in E,\quad N_G(x+y) = N_G(x) + N_G(y) \iff \exists \lambda \geq 0,\ y = \lambda x.}$$

### Q13
#### Solution
**Valeurs dans $K$.** Par récurrence, $u^i(x) \in K$ pour tout $i \ge 0$ ($u^0(x) = x \in K$ et $u(K) \subset K$). Les coefficients $1/(n+1)$ sont positifs de somme 1, donc $x_n$ est une combinaison convexe d'éléments de $K$ : par convexité de $K$, $x_n \in K$.

**Suite extraite convergente.** $K$ compact en espace métrique est séquentiellement compact : il existe une extractrice $\varphi$ et $a \in K$ tels que $x_{\varphi(n)} \to a$.

**Majoration.** On a

$$\begin{aligned}
u(x_n) &= \frac{1}{n+1}\sum_{i=0}^n u^{i+1}(x) = \frac{1}{n+1}\sum_{i=1}^{n+1} u^i(x) \\
u(x_n) - x_n &= \frac{u^{n+1}(x) - x}{n+1},
\end{aligned}$$

donc, puisque $u^{n+1}(x), x \in K$ :

$$\|u(x_n) - x_n\| = \frac{\|u^{n+1}(x) - x\|}{n+1} \le \frac{\mathrm{diam}(K)}{n+1} \le \frac{\mathrm{diam}(K)}{n}.$$

**Point fixe.** Par continuité de $u$, $u(x_{\varphi(n)}) \to u(a)$. Alors

$$\begin{aligned}
\|u(a) - a\| &\le \|u(a) - u(x_{\varphi(n)})\| + \|u(x_{\varphi(n)}) - x_{\varphi(n)}\| + \|x_{\varphi(n)} - a\| \\
&\le \|u(a) - u(x_{\varphi(n)})\| + \frac{\mathrm{diam}(K)}{\varphi(n)} + \|x_{\varphi(n)} - a\| \xrightarrow[n\to\infty]{} 0.
\end{aligned}$$

Donc $u(a) = a$ : $a$ est un point fixe de $u$.

### Q14
#### Solution
Pour $x \in K$, chaque $u_i(x) \in K$ et $u(x) = \frac{1}{r}\sum_{i=1}^r u_i(x)$ est une combinaison convexe d'éléments de $K$, donc $u(x) \in K$ : $K$ est stable par $u$. Comme $u \in L(E)$, la question Q13 s'applique : il existe $a \in K$ tel que

$$\boxed{u(a) = a.}$$

### Q15
#### Solution
Puisque $u(a) = a$ et $u = \frac{1}{r}\sum_{i=1}^r u_i$, on a $\sum_{i=1}^r u_i(a) = r a$. Par invariance (Q12), $N_G(u_i(a)) = N_G(a)$ pour tout $i$, donc

$$N_G\Big(\frac{1}{r}\sum_{i=1}^r u_i(a)\Big) = N_G(a) = \frac{1}{r}\sum_{i=1}^r N_G(u_i(a)).$$

Fixons $j \in \{1,\dots,r\}$. En découpant la somme $\sum_{i=1}^r u_i(a) = r a$ en $u_j(a) + \sum_{i \neq j} u_i(a)$, l'inégalité triangulaire donne

$$\begin{aligned}
r N_G(a) &= N_G\Big(u_j(a) + \sum_{i \neq j} u_i(a)\Big) \\
&\le N_G(u_j(a)) + N_G\Big(\sum_{i \neq j} u_i(a)\Big) \\
&\le N_G(u_j(a)) + \sum_{i \neq j} N_G(u_i(a)) \\
&= r N_G(a),
\end{aligned}$$

donc il y a égalité partout :

$$\boxed{N_G\Big(u_j(a) + \sum_{i \neq j} u_i(a)\Big) = N_G(u_j(a)) + N_G\Big(\sum_{i \neq j} u_i(a)\Big).}$$

### Q16
#### Solution
Fixons $j$. Si $a = 0$, on peut prendre $\lambda_j = 1$. Supposons $a \neq 0$ ; alors $u_j(a) \neq 0$. D'après Q15, on a l'égalité de la triangulaire pour $x = u_j(a) \neq 0$ et $y = \sum_{i \neq j} u_i(a)$ ; par Q12, il existe $\lambda_j \ge 0$ tel que

$$\sum_{i \neq j} u_i(a) = \lambda_j u_j(a).$$

Alors $r u(a) = u_j(a) + \sum_{i \neq j} u_i(a) = (1+\lambda_j) u_j(a)$, donc

$$u(a) = \frac{1+\lambda_j}{r}\, u_j(a).$$

Comme $u(a) = a$, en appliquant $N_G$ et l'invariance $N_G(u_j(a)) = N_G(a)$ :

$$N_G(a) = \frac{1+\lambda_j}{r} N_G(a).$$

Puisque $a \neq 0$, $N_G(a) > 0$, donc $1 + \lambda_j = r$, soit $\lambda_j = r - 1 > 0$ (car $r \ge 2$). Dans tous les cas :

$$\boxed{\exists \lambda_j > 0,\quad u(a) = \frac{1+\lambda_j}{r}\, u_j(a).}$$

### Q17
#### Solution
D'après Q16, $u(a) = \frac{1+\lambda_j}{r} u_j(a)$ avec $\lambda_j > 0$, et $u(a) = a$. Donc $a = \frac{1+\lambda_j}{r} u_j(a)$. En appliquant $N_G$ :

$$N_G(a) = \frac{1+\lambda_j}{r} N_G(u_j(a)) = \frac{1+\lambda_j}{r} N_G(a).$$

Si $a \neq 0$, $N_G(a) > 0$ donc $\frac{1+\lambda_j}{r} = 1$ et $u_j(a) = a$. Si $a = 0$, $u_j(a) = 0 = a$. Dans les deux cas :

$$\boxed{\forall j \in \{1,\dots,r\},\ u_j(a) = a.}$$

### Q18
#### Solution
Pour $u \in G$, posons $F_u = \{x \in K : u(x) = x\} = K \cap (u - \mathrm{Id})^{-1}(\{0\})$. L'application $x \mapsto u(x) - x$ est continue et $\{0\}$ est fermé, donc $F_u$ est un fermé de $E$ contenu dans $K$.

Montrons que la famille $(F_u)_{u \in G}$ a la propriété des intersections finies. Soient $u_1,\dots,u_r \in G$. $K$ est stable par chaque $u_i$, donc Q14–Q17 fournissent $a \in K$ tel que $u_i(a) = a$ pour tout $i$, c'est-à-dire $a \in \bigcap_{i=1}^r F_{u_i}$ : cette intersection est non vide.

Si $\bigcap_{u \in G} F_u$ était vide, Q10 donnerait une sous-famille finie d'intersection vide, contredisant la propriété des intersections finies. Donc $\bigcap_{u \in G} F_u \neq \varnothing$ :

$$\boxed{\exists a \in K,\ \forall u \in G,\ u(a) = a.}$$

## E — Sous-groupes compacts de GL_n(R)

### Q19
#### Solution
**$\varphi_A \in GL(M_n(\mathbb{R}))$.** $M \mapsto A^T M A$ est linéaire, donc $\varphi_A \in L(M_n(\mathbb{R}))$. Comme $A \in GL_n(\mathbb{R})$, $\varphi_{A^{-1}}$ est son inverse :

$$\varphi_{A^{-1}}(\varphi_A(M)) = (A^{-1})^T A^T M A A^{-1} = (A A^{-1})^T M (A A^{-1}) = M.$$

Donc $\varphi_A \in GL(M_n(\mathbb{R}))$.

**$H$ est un sous-groupe.** $\varphi_I = \mathrm{Id}$ et $\varphi_A \circ \varphi_B = \varphi_{BA}$ (car $A^T B^T M B A = (BA)^T M (BA)$), donc $\varphi_{A^{-1}} = (\varphi_A)^{-1}$ : $H = \{\varphi_A : A \in G\}$ est un sous-groupe de $GL(M_n(\mathbb{R}))$.

**$H$ est compact.** Dans la base canonique $(E_{ij})$ de $M_n(\mathbb{R})$, $\varphi_A(E_{ij}) = A^T E_{ij} A = \sum_{k,l} a_{ki} a_{lj} E_{kl}$ : la matrice de $\varphi_A$ est le produit de Kronecker $A^T \otimes A$, dont les coefficients sont polynomiaux en ceux de $A$. L'application $A \mapsto \varphi_A$ de $G$ dans $L(M_n(\mathbb{R}))$ est donc continue ; $G$ compact, donc $H$ est compact.

$$\boxed{H \text{ est un sous-groupe compact de } GL(M_n(\mathbb{R})).}$$

### Q20
#### Solution
**$\Sigma$ est un compact de $S_n^{++}(\mathbb{R})$.** Pour $A \in G$, $A^T A \in S_n(\mathbb{R})$ et, pour $X \neq 0$, $X^T A^T A X = \|A X\|^2 > 0$ (car $A X \neq 0$) : $A^T A \in S_n^{++}(\mathbb{R})$. L'application $A \mapsto A^T A$ est continue sur le compact $G$, donc $\Sigma = \{A^T A : A \in G\}$ est compact et $\Sigma \subset S_n^{++}(\mathbb{R})$.

**$K$ est un compact de $S_n^{++}(\mathbb{R})$.** On applique Q4 dans $E = M_n(\mathbb{R})$, de dimension $n^2$ (le simplexe $H$ porte alors sur $n^2+1$ coordonnées) : $K = \mathrm{Conv}(\Sigma)$ est compact. De plus $S_n^{++}(\mathbb{R})$ est convexe (Q3) et contient $\Sigma$, donc $K = \mathrm{Conv}(\Sigma) \subset S_n^{++}(\mathbb{R})$.

**Stabilité par $H$.** Soit $\varphi_A \in H$ et $M \in K$. Écrivons $M = \sum_{i=1}^{n^2+1} \lambda_i S_i$ avec $S_i \in \Sigma$ et $(\lambda_i) \in H$. Chaque $S_i = A_i^T A_i$ avec $A_i \in G$, et

$$\varphi_A(M) = A^T M A = \sum_{i=1}^{n^2+1} \lambda_i\, (A_i A)^T (A_i A).$$

Comme $A_i A \in G$, $(A_i A)^T (A_i A) \in \Sigma$, donc $\varphi_A(M) \in \mathrm{Conv}(\Sigma) = K$. Ainsi $K$ est stable par tout élément de $H$.

### Q21
#### Solution
D'après Q19–Q20, $H$ est un sous-groupe compact de $GL(M_n(\mathbb{R}))$ et $K$ un compact convexe non vide de $M_n(\mathbb{R})$ stable par tous les éléments de $H$. Le théorème de Markov-Kakutani (Q18) fournit $M \in K$ tel que $\varphi_A(M) = M$ pour tout $A \in G$ :

$$A^T M A = M \qquad \text{pour tout } A \in G.$$

Or $M \in K \subset S_n^{++}(\mathbb{R})$, donc par Q2 il existe $N \in GL_n(\mathbb{R})$ tel que $M = N^T N$. Alors, pour tout $A \in G$ :

$$A^T N^T N A = N^T N.$$

En multipliant à gauche par $(N^T)^{-1}$ et à droite par $N^{-1}$ :

$$(N A N^{-1})^T (N A N^{-1}) = I_n,$$

donc $N A N^{-1} \in O(n)$. En posant $G_1 = N G N^{-1} \subset O(n)$, $G_1$ est un sous-groupe de $O(n)$ et

$$\boxed{G = N^{-1} G_1 N = \{N^{-1} B N : B \in G_1\}.}$$

### Q22
#### Solution
Notons $S_P$ la matrice de $s_P$ dans la base canonique ; $S_P \in O(n) \subset K$.

**$g \circ s_P \circ g^{-1}$ est une symétrie.** $(g \circ s_P \circ g^{-1})^2 = g \circ s_P^2 \circ g^{-1} = \mathrm{Id}$ : c'est une involution. Son espace de points fixes est $g(P)$ : $x \in P \iff s_P(x) = x$, donc $g \circ s_P \circ g^{-1}(g(x)) = g(x)$. Comme $g$ est un automorphisme, $g(P)$ est un hyperplan de $\mathbb{R}^n$. Une involution dont l'espace fixe est un hyperplan est une symétrie (par rapport à cet hyperplan).

**Elle est orthogonale.** La matrice de $g \circ s_P \circ g^{-1}$ dans la base canonique est $N S_P N^{-1}$. Comme $S_P \in K$, $N S_P N^{-1} \in N K N^{-1} \subset O(n)$ : $g \circ s_P \circ g^{-1}$ est un endomorphisme orthogonal.

**Identification.** Pour une isométrie $u$, les sous-espaces propres $E_1(u)$ et $E_{-1}(u)$ sont orthogonaux ; ici $E_1 = g(P)$ (hyperplan), donc $E_{-1} = g(P)^\perp$ (une droite). Ainsi $g \circ s_P \circ g^{-1}$ agit par $+1$ sur $g(P)$ et $-1$ sur $g(P)^\perp$ :

$$\boxed{g \circ s_P \circ g^{-1} = s_{g(P)}.}$$

**$g$ conserve l'orthogonalité.** Soient $x, y \in \mathbb{R}^n$ avec $\langle x, y\rangle = 0$, $x \neq 0$, $y \neq 0$ (si l'un est nul, c'est évident). Posons $P = x^\perp$ ; c'est un hyperplan contenant $y$, et $s_P(x) = -x$, $s_P(y) = y$. En appliquant l'égalité précédente au vecteur $g(x)$ :

$$s_{g(P)}(g(x)) = g(s_P(x)) = -g(x),$$

donc $g(x) \in E_{-1}(s_{g(P)}) = g(P)^\perp$. En particulier, comme $g(y) \in g(P)$, $\langle g(x), g(y)\rangle = 0$. Ainsi $g$ préserve l'orthogonalité.

**Conclusion.** D'après Q5, il existe $k > 0$ (car $g$ est un automorphisme) et $h \in O(n)$ tels que $g = k h$. Notons $H$ la matrice de $h$ dans la base canonique ; la matrice de $g$ est $N = k H$. Pour $A \in K$, l'hypothèse donne $N A N^{-1} \in O(n)$, mais

$$N A N^{-1} = (kH) A (kH)^{-1} = H A H^{-1}.$$

Donc $H A H^{-1} \in O(n)$, c'est-à-dire $A \in H^{-1} O(n) H = O(n)$ (car $H \in O(n)$). Ainsi $K \subset O(n)$, et comme $O(n) \subset K$ par hypothèse :

$$\boxed{K = O(n).}$$

## Bilan

- **Matrices définies positives (A)** : spectre strictement positif $\iff$ $X^T S X > 0$ pour tout $X \neq 0$ (Q1) ; factorisation $S = R^T R$ par les racines carrées des valeurs propres (Q2) ; $S_n^{++}(\mathbb{R})$ est convexe (Q3).
- **Compacité (B, C)** : image continue d'un compact (Q4, Q19, Q20) ; fermé borné en dimension finie (Q6) ; compact $\iff$ séquentiellement compact en métrique (Q8, Q13) ; nombre de Lebesgue et recouvrement fini (Q9) ; propriété des intersections finies (Q10).
- **Orthogonalité (B5)** : un endomorphisme qui conserve l'orthogonalité est une homothétie fois un orthogonal — preuve via $e_1 \pm e_i$ dans une base orthonormée, en n'oubliant pas l'orthogonalité des images.
- **Norme invariante (D11–D12)** : $N_G(x) = \max_{u \in G} \|u(x)\|$ (le max est atteint par compacité) ; invariance par la bijection $v \mapsto vu$ ; stricte convexité via le cas d'égalité de l'inégalité triangulaire euclidienne.
- **Point fixe (D13–D18)** : moyennes de Cesàro $x_n = \frac{1}{n+1}\sum u^i(x)$, télescopage $\|u(x_n) - x_n\| \le \mathrm{diam}(K)/n$ ; barycentre $u = \frac1r \sum u_i$, alignement strict $\lambda_j = r - 1 > 0$ ; point fixe commun à $G$ par propriété des intersections finies (théorème de Markov-Kakutani).
- **Application (E)** : $H = \{\varphi_A\}$ sous-groupe compact, $K = \mathrm{Conv}\{A^T A\}$ compact convexe de $S_n^{++}(\mathbb{R})$ stable par $H$, point fixe $M = N^T N$, d'où $G = N^{-1} G_1 N$ avec $G_1 \subset O(n)$ ; corollaire $K = O(n)$ via Q5.

Pré-requis à revoir : réduction des endomorphismes symétriques et orthogonaux, compacité en dimension finie, convexité, cas d'égalité de l'inégalité triangulaire.
