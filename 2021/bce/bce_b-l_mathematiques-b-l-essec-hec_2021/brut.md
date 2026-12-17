# BCE B/L — Mathématiques B/L (ESSEC-HEC) 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a57c7ae4e4d2cb8f722bb9c8f201fc5f5f14fb62#diff-f7b358ebe9bed26e5b2fa80699eb62852c9ef94f6bf2288dec09655fbd587ad0) |

## Présentation du sujet

Épreuve de **Mathématiques B/L** (conception HEC Paris – ESSEC, programme ENS B/L) de la banque **BCE**, session **2021** : code sujet 284, vendredi 30 avril 2021, de 8 h à 12 h (4 heures), calculatrice et documents interdits. L'énoncé (7 pages) comporte deux exercices et un problème, soit **33 questions numérotées** :

- **Exercice 1** (Q1 à Q8) : la somme alternée $S_n(a) = \sum_{k=0}^{n} \frac{(-1)^k}{ka+1}$, sa limite écrite comme une intégrale, puis deux accélérations de convergence, vers $\ln 2$ (cas $a = 1$) et vers $\frac{\pi}{4}$ (cas $a = 2$).
- **Exercice 2** (Q1 à Q4) : matrices de Gram. Un exemple en dimension 3, le critère « famille libre si et seulement si matrice de Gram inversible », puis deux applications (vecteurs unitaires à distance mutuelle 1, famille duale d'une base).
- **Problème** (Q1 à Q21) : individus sans ami dans un réseau aléatoire où chaque lien d'amitié existe avec la probabilité $p_n$, indépendamment des autres. Le nombre $S_n$ d'individus sans ami est nul, non nul ou proche d'une loi de Poisson selon le comportement de $np_n - \ln(n)$.

La numérotation repart de 1 dans chaque exercice, comme dans le sujet. Les sous-questions (a), (b)… sont traitées dans la solution de leur question.

## Exercice 1 — Partie I : préliminaires

### Q1
#### Solution
**(a)** Soit $k \in \mathbb{N}$. Comme $ka \geq 0$, la fonction $t \mapsto t^{ka}$ est continue sur $[0,1]$ et admet pour primitive $t \mapsto \frac{t^{ka+1}}{ka+1}$. Donc :

$$\boxed{\int_0^1 t^{ka}\,dt = \frac{1}{ka+1}}$$

**(b)** D'après (a) et par linéarité de l'intégrale (somme finie) :

$$S_n(a) = \int_0^1 \sum_{k=0}^{n} (-t^a)^k\,dt$$

Pour $t \in [0,1]$, la raison $-t^a$ est différente de 1, donc la somme géométrique vaut :

$$\sum_{k=0}^{n} (-t^a)^k = \frac{1 - (-t^a)^{n+1}}{1 + t^a}$$

Or $-(-t^a)^{n+1} = (-1)^n\,t^{na+a}$. En intégrant sur $[0,1]$ :

$$\boxed{S_n(a) = \int_0^1 \frac{1}{1+t^a}\,dt + (-1)^n \int_0^1 \frac{t^{na+a}}{1+t^a}\,dt}$$

**(c)** Pour $t \in [0,1]$, on a $1 + t^a \geq 1$, donc $0 \leq \frac{t^{na+a}}{1+t^a} \leq t^{na+a}$. Par croissance de l'intégrale et d'après (a) :

$$0 \leq \int_0^1 \frac{t^{na+a}}{1+t^a}\,dt \leq \frac{1}{na+a+1}$$

Avec (b), il vient :

$$\left| S_n(a) - \int_0^1 \frac{1}{1+t^a}\,dt \right| \leq \frac{1}{na+a+1}$$

Le majorant tend vers 0 quand $n$ tend vers $+\infty$, car $a > 0$. **La suite $(S_n(a))$ converge donc**, et sa limite est :

$$\boxed{S(a) = \int_0^1 \frac{1}{1+t^a}\,dt}$$

### Q2
#### Solution
Soit $t \geq 0$ et $q = \frac{1-t^a}{2}$. On a $1 - q = \frac{1+t^a}{2}$, qui n'est pas nul : $q \neq 1$. La somme géométrique de raison $q$ vaut $\frac{1-q^{n+1}}{1-q}$, soit :

$$\sum_{k=0}^{n} q^k = \frac{2\,(1-q^{n+1})}{1+t^a}$$

Comme $\frac{(1-t^a)^k}{2^{k+1}} = \frac{1}{2}\,q^k$, on en déduit :

$$\sum_{k=0}^{n} \frac{(1-t^a)^k}{2^{k+1}} = \frac{1}{1+t^a} - \frac{(1-t^a)^{n+1}}{2^{n+1}(1+t^a)}$$

D'où, pour tout entier naturel $n$ :

$$\boxed{\frac{1}{1+t^a} = \sum_{k=0}^{n} \frac{(1-t^a)^k}{2^{k+1}} + \frac{(1-t^a)^{n+1}}{2^{n+1}(1+t^a)}}$$

## Exercice 1 — Partie II : cas a = 1

### Q3
#### Solution
D'après Q1(c), $S(1)$ est l'intégrale de $t \mapsto \frac{1}{1+t}$ sur $[0,1]$, dont une primitive est $t \mapsto \ln(1+t)$ :

$$\boxed{S(1) = \ln 2}$$

### Q4
#### Solution
D'après Q1(b) avec $a = 1$ :

$$S_n(1) - S(1) = (-1)^n \int_0^1 \frac{t^{n+1}}{1+t}\,dt$$

L'encadrement de Q1(c), avec $a = 1$, majore cette intégrale positive par $\frac{1}{n+2}$. Donc :

$$\boxed{\left| S(1) - S_n(1) \right| \leq \frac{1}{n+2}}$$

### Q5
#### Solution
**(a)** Pour $t \in [0,1]$, on a $(1-t)^{n+1} \geq 0$ et $\frac{1}{1+t} \leq 1$, donc :

$$\frac{(1-t)^{n+1}}{2^{n+1}(1+t)} \leq \frac{(1-t)^{n+1}}{2^{n+1}}$$

Une primitive de $t \mapsto (1-t)^{n+1}$ est $t \mapsto -\frac{(1-t)^{n+2}}{n+2}$, donc $\int_0^1 (1-t)^{n+1}\,dt = \frac{1}{n+2}$. Par croissance de l'intégrale :

$$\boxed{\int_0^1 \frac{(1-t)^{n+1}}{2^{n+1}(1+t)}\,dt \leq \frac{1}{(n+2)\,2^{n+1}}}$$

**(b)** On intègre sur $[0,1]$ l'égalité de Q2 écrite avec $a = 1$. Comme $\int_0^1 (1-t)^k\,dt = \frac{1}{k+1}$ :

$$S(1) = \sum_{k=0}^{n} \frac{1}{(k+1)\,2^{k+1}} + \int_0^1 \frac{(1-t)^{n+1}}{2^{n+1}(1+t)}\,dt$$

La dernière intégrale est positive et majorée d'après (a). Donc :

$$\boxed{\left| S(1) - \sum_{k=0}^{n} \frac{1}{(k+1)\,2^{k+1}} \right| \leq \frac{1}{2^{n+1}(n+2)}}$$

Le majorant tend vers 0 : les sommes partielles convergent vers $S(1)$. **La série converge et :**

$$\boxed{S(1) = \sum_{k=0}^{+\infty} \frac{1}{(k+1)\,2^{k+1}}}$$

## Exercice 1 — Partie III : cas a = 2

### Q6
#### Solution
**(a)** En regroupant les deux intégrales et en factorisant $(1-t^2)^n$ :

$$J_{n+1} - J_n = -\int_0^1 t \times t\,(1-t^2)^n\,dt$$

On intègre par parties avec $u(t) = t$ et $v(t) = -\frac{(1-t^2)^{n+1}}{2(n+1)}$, de classe $C^1$ sur $[0,1]$, pour lesquelles $v'(t) = t\,(1-t^2)^n$ :

$$\int_0^1 t \times t\,(1-t^2)^n\,dt = \left[ -\frac{t\,(1-t^2)^{n+1}}{2(n+1)} \right]_0^1 + \frac{1}{2(n+1)} \int_0^1 (1-t^2)^{n+1}\,dt$$

Le crochet est nul en 0 comme en 1, et la dernière intégrale est $J_{n+1}$. Donc :

$$\boxed{J_{n+1} - J_n = -\frac{J_{n+1}}{2n+2}}$$

**(b)** La relation précédente s'écrit $J_{n+1}\left(1 + \frac{1}{2n+2}\right) = J_n$, c'est-à-dire $\frac{2n+3}{2n+2}\,J_{n+1} = J_n$. Donc :

$$\boxed{J_{n+1} = \frac{2n+2}{2n+3}\,J_n}$$

**(c)** On a $J_0 = 1$. Par récurrence immédiate, pour $n \geq 1$ :

$$J_n = \frac{2 \times 4 \times \cdots \times (2n)}{3 \times 5 \times \cdots \times (2n+1)}$$

Le numérateur vaut $2^n\,n!$. En multipliant numérateur et dénominateur par $2 \times 4 \times \cdots \times (2n) = 2^n\,n!$, le dénominateur devient $(2n+1)!$. Donc, pour tout $n \in \mathbb{N}$ (la formule donne bien 1 pour $n = 0$) :

$$\boxed{J_n = \frac{4^n\,(n!)^2}{(2n+1)!}}$$

### Q7
#### Solution
La fonction arctan est dérivable sur $\mathbb{R}$ et, pour tout réel $x$ :

$$\arctan'(x) = \frac{1}{1+x^2}$$

D'après Q1(c), $S(2) = \int_0^1 \frac{1}{1+t^2}\,dt = \arctan(1) - \arctan(0)$. Donc :

$$\boxed{S(2) = \frac{\pi}{4}}$$

### Q8
#### Solution
On intègre sur $[0,1]$ l'égalité de Q2 écrite avec $a = 2$ :

$$S(2) = \sum_{k=0}^{n} \frac{J_k}{2^{k+1}} + \int_0^1 \frac{(1-t^2)^{n+1}}{2^{n+1}(1+t^2)}\,dt$$

D'après Q6(c) :

$$\frac{J_k}{2^{k+1}} = \frac{4^k\,(k!)^2}{2^{k+1}\,(2k+1)!} = \frac{2^{k-1}\,(k!)^2}{(2k+1)!}$$

Pour $t \in [0,1]$, on a $0 \leq (1-t^2)^{n+1} \leq 1$ et $1 + t^2 \geq 1$ : l'intégrande du reste est compris entre 0 et $\frac{1}{2^{n+1}}$, donc le reste aussi. Ainsi :

$$\boxed{\left| S(2) - \sum_{k=0}^{n} \frac{2^{k-1}\,(k!)^2}{(2k+1)!} \right| \leq \frac{1}{2^{n+1}}}$$

Le majorant tend vers 0 : **la série converge et**

$$\boxed{S(2) = \sum_{k=0}^{+\infty} \frac{2^{k-1}\,(k!)^2}{(2k+1)!}}$$

## Exercice 2

### Q1
#### Solution
**(a)** On calcule $\langle u_1 \mid u_1 \rangle = 2$, $\langle u_2 \mid u_2 \rangle = 2$ et $\langle u_3 \mid u_3 \rangle = 3$. De plus $\langle u_1 \mid u_2 \rangle = 1$, et $u_3$ est orthogonal à $u_1$ et à $u_2$. Donc :

$$\boxed{G = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 3 \end{pmatrix}}$$

**(b)** Le produit matriciel donne :

$$G^2 = \begin{pmatrix} 5 & 4 & 0 \\ 4 & 5 & 0 \\ 0 & 0 & 9 \end{pmatrix}$$

Les coefficients hors diagonale imposent le facteur 4 devant $G$, et $5 = 4 \times 2 - 3$, $9 = 4 \times 3 - 3$. Donc :

$$\boxed{G^2 = 4G - 3I_3}$$

**(c)** Soit $\lambda$ une valeur propre de $G$ et $X$ un vecteur colonne non nul tel que $GX = \lambda X$. Alors $G^2X = \lambda^2 X$, et la relation de (b) donne :

$$(\lambda^2 - 4\lambda + 3)\,X = 0$$

Comme $X \neq 0$, on obtient **$\lambda^2 - 4\lambda + 3 = 0$**.

**(d)** Les racines de $\lambda^2 - 4\lambda + 3$ sont 1 et 3 : ce sont les seules valeurs propres possibles. On résout $GX = \lambda X$ avec $X$ de coordonnées $(x, y, z)$.

- Pour $\lambda = 1$ : le système s'écrit $x + y = 0$ et $2z = 0$. Les solutions sont les multiples de $(1, -1, 0)$.
- Pour $\lambda = 3$ : le système se réduit à $x = y$. Les solutions sont engendrées par $(1, 1, 0)$ et $(0, 0, 1)$, non colinéaires.

**Les valeurs propres de $G$ sont 1 et 3 ; le sous-espace propre associé à 1 est de dimension 1, celui associé à 3 est de dimension 2.**

**(e)** La somme des dimensions des sous-espaces propres vaut $1 + 2 = 3$, l'ordre de la matrice. **Donc $G$ est diagonalisable.**

### Q2
#### Solution
**(a)** Pour tout $i \in \llbracket 1, p \rrbracket$, le coefficient d'indice $i$ de $GX$ vaut, par linéarité du produit scalaire :

$$\sum_{j=1}^{p} \langle u_i \mid u_j \rangle\,\alpha_j = \left\langle u_i \;\middle|\; \sum_{j=1}^{p} \alpha_j u_j \right\rangle$$

Si $\sum_{j=1}^{p} \alpha_j u_j = 0$, tous ces coefficients sont nuls : **$GX = 0$**.

**(b)** Posons $y = \sum_{j=1}^{p} \alpha_j u_j$. Le calcul de (a) montre que $\langle u_i \mid y \rangle$ est le coefficient d'indice $i$ de $GX$, donc $\langle u_i \mid y \rangle = 0$ pour tout $i$. Par linéarité, $y$ est orthogonal à toute combinaison linéaire des $u_i$, c'est-à-dire à tout vecteur de $F$ : **$y \in F^{\perp}$**.

Or $y$ appartient aussi à $F$. Il est donc orthogonal à lui-même : $\lVert y \rVert^2 = \langle y \mid y \rangle = 0$, d'où $y = 0$, c'est-à-dire :

$$\boxed{\sum_{j=1}^{p} \alpha_j u_j = 0}$$

**(c)** D'après (a) et (b), pour toute colonne $X$ de coefficients $\alpha_1, \dots, \alpha_p$ :

$$\sum_{j=1}^{p} \alpha_j u_j = 0 \iff GX = 0$$

La famille est libre si et seulement si la seule combinaison linéaire nulle est celle dont tous les coefficients sont nuls, c'est-à-dire si et seulement si $GX = 0$ entraîne $X = 0$. Pour la matrice carrée $G$, cette condition équivaut à l'inversibilité. **La famille $(u_1, \dots, u_p)$ est libre si et seulement si $G$ est inversible.**

### Q3
#### Solution
**(a)** Par bilinéarité et symétrie, $\lVert a+b \rVert^2 = \lVert a \rVert^2 + 2\langle a \mid b \rangle + \lVert b \rVert^2$. Donc :

$$\boxed{\langle a \mid b \rangle = \frac{1}{2}\left( \lVert a+b \rVert^2 - \lVert a \rVert^2 - \lVert b \rVert^2 \right)}$$

**(b)** Les coefficients diagonaux valent $\lVert v_i \rVert^2 = 1$. Pour $i \neq j$, on applique (a) à $a = v_i$ et $b = -v_j$ :

$$-\langle v_i \mid v_j \rangle = \frac{1}{2}\left( \lVert v_i - v_j \rVert^2 - \lVert v_i \rVert^2 - \lVert v_j \rVert^2 \right) = -\frac{1}{2}$$

Donc $\langle v_i \mid v_j \rangle = \frac{1}{2}$ : **$G$ a tous ses coefficients diagonaux égaux à 1 et tous les autres égaux à $\frac{1}{2}$**, soit, avec la matrice $J$ de la question suivante :

$$\boxed{G = \frac{1}{2}\,(I_n + J)}$$

**(c)** On a donc $A = 2G = I_n + J$.

**i.** Chaque coefficient de $J^2$ est une somme de $n$ termes égaux à 1, donc $J^2 = nJ$. Comme $I_n$ et $J$ commutent :

$$\boxed{A^2 = I_n + 2J + J^2 = I_n + (n+2)\,J}$$

En remplaçant $J$ par $A - I_n$ :

$$\boxed{A^2 = (n+2)\,A - (n+1)\,I_n}$$

**ii.** La relation précédente s'écrit $A\,\bigl((n+2)\,I_n - A\bigr) = (n+1)\,I_n$, avec $n + 1 \neq 0$. **Donc $A$ est inversible**, et :

$$A^{-1} = \frac{1}{n+1}\,\bigl((n+2)\,I_n - A\bigr)$$

**iii.** La matrice $G = \frac{1}{2}A$ est inversible, d'inverse $2A^{-1}$. D'après Q2(c) avec $p = n$, la famille $(v_1, \dots, v_n)$ est libre. Elle compte $n$ vecteurs dans $\mathbb{R}^n$, de dimension $n$ : **c'est une base de $\mathbb{R}^n$.**

### Q4
#### Solution
**(a)** La famille $(w_1, \dots, w_n)$ est une base, donc une famille libre : d'après Q2(c), **$G$ est inversible**. Pour tout $i$, par linéarité et symétrie du produit scalaire :

$$\langle x \mid w_i \rangle = \sum_{j=1}^{n} \alpha_j\,\langle w_i \mid w_j \rangle$$

Le membre de droite est le coefficient d'indice $i$ de $GX$. Donc $Z = GX$, et comme $G$ est inversible :

$$\boxed{X = G^{-1}Z}$$

**(b)** Fixons $i$ et notons $E_i$ la colonne dont le coefficient d'indice $i$ vaut 1 et les autres 0. Un vecteur $x$ de $\mathbb{R}^n$ est déterminé par la colonne $X$ de ses coordonnées dans la base $\mathcal{B}_1$. La condition « $\langle x \mid w_j \rangle$ vaut 1 si $j = i$ et 0 sinon » s'écrit $Z = E_i$, soit, d'après (a), $GX = E_i$. Comme $G$ est inversible, ce système a une unique solution, $X = G^{-1}E_i$.

**Il existe donc un unique vecteur $w_i^{\ast}$ qui convient, pour chaque $i$, d'où l'existence et l'unicité de la famille $\mathcal{B}_1^{\ast}$.** Les coordonnées de $w_i^{\ast}$ dans $\mathcal{B}_1$ forment la colonne d'indice $i$ de $G^{-1}$.

**(c)** Soit $\beta_1, \dots, \beta_n$ des réels tels que $\sum_{i=1}^{n} \beta_i w_i^{\ast} = 0$. Pour tout $j$, le produit scalaire avec $w_j$ donne :

$$0 = \sum_{i=1}^{n} \beta_i\,\langle w_i^{\ast} \mid w_j \rangle = \beta_j$$

La famille $\mathcal{B}_1^{\ast}$ est libre et compte $n$ vecteurs de $\mathbb{R}^n$ : **c'est une base de $\mathbb{R}^n$.**

**(d)** Écrivons $x = \sum_{j=1}^{n} \alpha_j w_j$. Pour tout $i$ :

$$\langle x \mid w_i^{\ast} \rangle = \sum_{j=1}^{n} \alpha_j\,\langle w_j \mid w_i^{\ast} \rangle = \alpha_i$$

**La coordonnée d'indice $i$ de $x$ dans la base $\mathcal{B}_1$ est $\langle x \mid w_i^{\ast} \rangle$**, autrement dit :

$$\boxed{x = \sum_{i=1}^{n} \langle x \mid w_i^{\ast} \rangle\,w_i}$$

**(e)** Notons $g_{i,j}^{\ast} = \langle w_i^{\ast} \mid w_j^{\ast} \rangle$ les coefficients de $G^{\ast}$. On applique (d) au vecteur $x = w_j^{\ast}$ : sa coordonnée d'indice $i$ dans la base $\mathcal{B}_1$ est $\langle w_j^{\ast} \mid w_i^{\ast} \rangle = g_{i,j}^{\ast}$. Donc :

$$\boxed{w_j^{\ast} = \sum_{i=1}^{n} g_{i,j}^{\ast}\,w_i}$$

**Les coordonnées de $w_j^{\ast}$ dans la base $\mathcal{B}_1$ forment la colonne d'indice $j$ de $G^{\ast}$.** Avec (b), on retrouve $G^{\ast} = G^{-1}$.

## Problème — Partie I.A : étude de suites

### Q1
#### Solution
Soit $\varphi$ la fonction définie sur $[0,1[$ par $\varphi(x) = \ln(1-x) + x$. Elle est dérivable et :

$$\varphi'(x) = -\frac{1}{1-x} + 1 = -\frac{x}{1-x}$$

Ainsi $\varphi'(x) \leq 0$ sur $[0,1[$ : $\varphi$ est décroissante, et $\varphi(0) = 0$. Donc $\varphi(x) \leq 0$ pour tout $x \in \,]0,1[$, c'est-à-dire :

$$\boxed{\ln(1-x) \leq -x}$$

### Q2
#### Solution
Pour $n \geq 1$, comme $1 - u_n > 0$ :

$$n\,(1-u_n)^n = \exp\bigl(\ln(n) + n\ln(1-u_n)\bigr)$$

D'après Q1 appliquée à $x = u_n \in \,]0,1[$, on a $n\ln(1-u_n) \leq -nu_n$. Par croissance de l'exponentielle :

$$0 \leq n\,(1-u_n)^n \leq \exp\bigl(-(nu_n - \ln(n))\bigr)$$

Par hypothèse $nu_n - \ln(n)$ tend vers $+\infty$, donc le majorant tend vers 0. Par encadrement :

$$\boxed{\lim_{n \to +\infty} n\,(1-u_n)^n = 0}$$

### Q3
#### Solution
Au voisinage de 0 :

$$\boxed{\ln(1-x) = -x - \frac{x^2}{2} + o(x^2)}$$

### Q4
#### Solution
**(a)** La suite $(nu_n - \ln(n))$ tend vers $-\infty$ : il existe un rang $N \geq 1$ à partir duquel $nu_n - \ln(n) \leq 0$. Pour $n \geq N$, on a donc :

$$\boxed{u_n \leq \frac{\ln(n)}{n}}$$

**(b)** Comme $u_n$ tend vers 0, le développement de Q3 donne $\ln(1-u_n) = -u_n - u_n^2\left(\frac{1}{2} + \varepsilon_n\right)$, où $\varepsilon_n$ tend vers 0. Donc :

$$\ln(n) + n\ln(1-u_n) = \bigl(\ln(n) - nu_n\bigr) - nu_n^2\left(\frac{1}{2} + \varepsilon_n\right)$$

D'après (a), pour $n \geq N$, on a $0 \leq nu_n^2 \leq \frac{(\ln(n))^2}{n}$, qui tend vers 0 par croissances comparées. Le second terme tend donc vers 0, tandis que $\ln(n) - nu_n$ tend vers $+\infty$. L'exposant tend vers $+\infty$, et par composition avec l'exponentielle :

$$\boxed{\lim_{n \to +\infty} n\,(1-u_n)^n = +\infty}$$

### Q5
#### Solution
**(a)** Pour $n \geq 2$ :

$$\frac{nu_n}{\ln(n)} = 1 + \frac{nu_n - \ln(n)}{\ln(n)}$$

Le numérateur du dernier quotient tend vers $\alpha$ et son dénominateur vers $+\infty$, donc :

$$\boxed{\lim_{n \to +\infty} \frac{nu_n}{\ln(n)} = 1}$$

Ensuite :

$$nu_n^2 = \left(\frac{nu_n}{\ln(n)}\right)^2 \times \frac{(\ln(n))^2}{n}$$

Le premier facteur tend vers 1 et le second vers 0 (croissances comparées). Donc :

$$\boxed{\lim_{n \to +\infty} nu_n^2 = 0}$$

**(b)** Comme en Q4(b), avec $\varepsilon_n$ de limite nulle :

$$\ln(n) + n\ln(1-u_n) = -\bigl(nu_n - \ln(n)\bigr) - nu_n^2\left(\frac{1}{2} + \varepsilon_n\right)$$

Le premier terme tend vers $-\alpha$ et le second vers 0 d'après (a). L'exposant tend vers $-\alpha$ et l'exponentielle est continue, donc :

$$\boxed{\lim_{n \to +\infty} n\,(1-u_n)^n = \exp(-\alpha)}$$

## Problème — Partie I.B : étude de polynômes

### Q6
#### Solution
Pour tout $k$, le polynôme $Q_k$ est de degré exactement $k$ : c'est la constante 1 si $k = 0$, et un produit de $k$ facteurs de degré 1 sinon. Les polynômes $Q_0, \dots, Q_n$ appartiennent donc à $\mathbb{R}_n[x]$.

La famille est libre. En effet, soit $\lambda_0, \dots, \lambda_n$ des réels non tous nuls et $m$ le plus grand indice tel que $\lambda_m \neq 0$. Le polynôme $\sum_{k=0}^{n} \lambda_k Q_k$ est alors de degré exactement $m$ : il n'est pas nul.

C'est une famille libre de $n+1$ vecteurs dans $\mathbb{R}_n[x]$, qui est de dimension $n+1$. **Donc $(Q_0, Q_1, \dots, Q_n)$ est une base de $\mathbb{R}_n[x]$.**

### Q7
#### Solution
Le polynôme $P_n$ est de degré $n$ : il appartient à $\mathbb{R}_n[x]$. Tout vecteur d'un espace vectoriel se décompose de manière unique dans une base. **D'après Q6, $P_n$ s'écrit donc de manière unique comme combinaison linéaire de $(Q_0, Q_1, \dots, Q_n)$.**

### Q8
#### Solution
On a $Q_1 = x$, $Q_2 = x^2 - x$ et $Q_3 = x(x-1)(x-2) = x^3 - 3x^2 + 2x$. Donc :

$$x^3 = Q_3 + 3x^2 - 2x$$

Comme $x^2 = Q_2 + Q_1$, on obtient $3x^2 - 2x = 3Q_2 + Q_1$, d'où :

$$\boxed{P_3 = Q_1 + 3Q_2 + Q_3}$$

Vérification en $x = 2$ : $2 + 3 \times 2 + 0 = 8$.

## Problème — Partie I.C : événement asymptotiquement presque sûr

### Q9
#### Solution
Inégalité de Markov : si $X$ est une variable aléatoire positive admettant une espérance, alors pour tout réel $a > 0$ :

$$P(X \geq a) \leq \frac{E(X)}{a}$$

La variable $S_n$ est à valeurs dans $\mathbb{N}$, donc l'événement contraire de $(S_n = 0)$ est $(S_n \geq 1)$. L'inégalité de Markov avec $a = 1$ donne :

$$1 - E(S_n) \leq P(S_n = 0) \leq 1$$

Si $E(S_n)$ tend vers 0, alors par encadrement $P(S_n = 0)$ tend vers 1 : **asymptotiquement presque sûrement, $S_n = 0$.**

### Q10
#### Solution
Inégalité de Bienaymé-Tchebychev : si $X$ admet une espérance et une variance $V(X)$, alors pour tout réel $\varepsilon > 0$ :

$$P\bigl(\left| X - E(X) \right| \geq \varepsilon\bigr) \leq \frac{V(X)}{\varepsilon^2}$$

Si $S_n = 0$, alors $\left| S_n - E(S_n) \right| = E(S_n)$. L'événement $(S_n = 0)$ est donc inclus dans $\bigl(\left| S_n - E(S_n) \right| \geq E(S_n)\bigr)$. L'inégalité appliquée avec $\varepsilon = E(S_n) > 0$ donne :

$$0 \leq P(S_n = 0) \leq \frac{V(S_n)}{E(S_n)^2} = \left(\frac{\sigma(S_n)}{E(S_n)}\right)^2$$

Si $\frac{\sigma(S_n)}{E(S_n)}$ tend vers 0, alors $P(S_n = 0)$ tend vers 0. Comme $S_n \geq 0$, on a $P(S_n > 0) = 1 - P(S_n = 0)$, qui tend vers 1 : **asymptotiquement presque sûrement, $S_n > 0$.**

## Problème — Partie II : étude d'un réseau d'amis

### Q11
#### Solution
L'individu $k$ est sans ami si et seulement si aucune des $n-1$ paires qui le contiennent n'est dans le réseau. Les paires apparaissent indépendamment, chacune avec la probabilité $p_n$, donc :

$$P(X_1 = 1) = P(X_2 = 1) = (1-p_n)^{n-1}$$

Les individus 1 et 2 sont tous deux sans ami si et seulement si aucune paire contenant 1 ou 2 n'est dans le réseau. Il y a $(n-1) + (n-1) - 1 = 2n-3$ telles paires, car la paire $\lbrace 1,2 \rbrace$ est comptée deux fois. Donc :

$$P(X_1 = 1, X_2 = 1) = (1-p_n)^{2n-3}$$

Or $P(X_1 = 1)\,P(X_2 = 1) = (1-p_n)^{2n-2}$. Le rapport des deux quantités vaut $1 - p_n$, différent de 1 puisque $p_n \in \,]0,1[$. **Les variables $X_1$ et $X_2$ ne sont pas indépendantes.**

### Q12
#### Solution
Chaque $X_k$ vaut 1 si l'individu $k$ est sans ami et 0 sinon. Donc :

$$\boxed{S_n = \sum_{k=1}^{n} X_k}$$

### Q13
#### Solution
D'après Q11, chaque $X_k$ suit la loi de Bernoulli de paramètre $(1-p_n)^{n-1}$, qui est aussi son espérance. Par linéarité de l'espérance :

$$\boxed{E(S_n) = n\,(1-p_n)^{n-1}}$$

### Q14
#### Solution
La suite $(p_n)$ est à valeurs dans $]0,1[$ et de limite nulle : les résultats de la partie I.A s'appliquent avec $u_n = p_n$. On écrit :

$$E(S_n) = \frac{n\,(1-p_n)^n}{1-p_n}$$

D'après Q2, le numérateur tend vers 0, et le dénominateur tend vers 1. Donc $E(S_n)$ tend vers 0. D'après Q9, $P(S_n = 0)$ tend vers 1 : **asymptotiquement presque sûrement, le réseau ne contient aucun individu sans ami.**

### Q15
#### Solution
En développant le carré de la somme de Q12 :

$$S_n^2 = \sum_{k=1}^{n} X_k^2 + \sum_{i \neq j} X_i X_j$$

Comme $X_k$ ne prend que les valeurs 0 et 1, $X_k^2 = X_k$. Pour $i \neq j$, la variable $X_iX_j$ vaut 1 si $i$ et $j$ sont tous deux sans ami et 0 sinon. Le calcul de Q11 donne $E(X_iX_j) = (1-p_n)^{2n-3}$. Il y a $n(n-1)$ couples $(i,j)$ avec $i \neq j$. Par linéarité :

$$\boxed{E(S_n^2) = E(S_n) + n(n-1)\,(1-p_n)^{2n-3}}$$

### Q16
#### Solution
**(a)** D'après Q13 et Q15, avec $E(S_n)^2 = n^2\,(1-p_n)^{2n-2}$ :

$$\frac{E(S_n^2) - E(S_n)^2}{E(S_n)^2} = \frac{1}{E(S_n)} + \frac{n-1}{n\,(1-p_n)} - 1$$

D'après Q4(b) avec $u_n = p_n$, la suite $n\,(1-p_n)^n$ tend vers $+\infty$. Donc $E(S_n) = \frac{n\,(1-p_n)^n}{1-p_n}$ tend vers $+\infty$, et $\frac{1}{E(S_n)}$ tend vers 0. De plus $\frac{n-1}{n\,(1-p_n)}$ tend vers 1. Donc :

$$\boxed{\lim_{n \to +\infty} \frac{E(S_n^2) - E(S_n)^2}{E(S_n)^2} = 0}$$

**(b)** D'après la formule de König-Huygens, $E(S_n^2) - E(S_n)^2 = V(S_n) = \sigma(S_n)^2$. Le quotient de (a) est donc le carré de $\frac{\sigma(S_n)}{E(S_n)}$, qui tend vers 0 par continuité de la racine carrée. Comme $E(S_n) > 0$, Q10 s'applique : $P(S_n > 0)$ tend vers 1. **Asymptotiquement presque sûrement, le réseau contient au moins un individu sans ami.**

## Problème — Partie III : étude dans l'intervalle de seuil

### Q17
#### Solution
Soit $k \in \mathbb{N}$. Pour tout $n \in \mathbb{N}$, $P(X = n) = e^{-\lambda}\frac{\lambda^n}{n!}$. Le produit $n(n-1)\cdots(n-k+1)$ est nul pour $n \leq k-1$ (il contient un facteur nul), et pour $n \geq k$ :

$$\frac{n(n-1)\cdots(n-k+1)}{n!} = \frac{1}{(n-k)!}$$

Le terme général de la série est donc nul pour $n \leq k-1$ et vaut $e^{-\lambda}\lambda^k\,\frac{\lambda^{n-k}}{(n-k)!}$ pour $n \geq k$. En posant $m = n - k$, on reconnaît la série exponentielle, qui converge :

$$\sum_{m=0}^{+\infty} \frac{\lambda^m}{m!} = e^{\lambda}$$

**Le moment factoriel $mf_k(X)$ existe donc**, et :

$$\boxed{mf_k(X) = e^{-\lambda}\,\lambda^k\,e^{\lambda} = \lambda^k}$$

### Q18
#### Solution
**Oui.** D'après Q7, pour tout $k \in \mathbb{N}$, il existe des réels $c_{k,0}, \dots, c_{k,k}$ tels que, pour tout réel $x$ :

$$x^k = \sum_{j=0}^{k} c_{k,j}\,Q_j(x)$$

Soit $Y$ une variable aléatoire à valeurs dans $\mathbb{N}$ qui admet un moment factoriel de tout ordre. On écrit l'égalité précédente en $x = m$, on multiplie par $P(Y = m)$ et on somme sur $m \in \mathbb{N}$. Une combinaison linéaire finie de séries convergentes converge, donc $Y$ admet un moment d'ordre $k$ et :

$$m_k(Y) = \sum_{j=0}^{k} c_{k,j}\,mf_j(Y)$$

Les coefficients $c_{k,j}$ ne dépendent pas de $Y$. Supposons que, pour tout $j$, $mf_j(S_n)$ tende vers $mf_j(S)$ quand $n$ tend vers $+\infty$. Alors, pour tout $k$, $m_k(S_n)$ tend vers $m_k(S)$, comme combinaison linéaire finie de suites convergentes. Le théorème encadré s'applique et donne la même conclusion. **Le théorème reste donc valable avec les moments factoriels.**

### Q19
#### Solution
D'après Q13 :

$$E(S_n) = \frac{n\,(1-p_n)^n}{1-p_n}$$

D'après Q5(b) avec $u_n = p_n$, le numérateur tend vers $\exp(-\alpha)$ ; le dénominateur tend vers 1. Donc :

$$\boxed{\lim_{n \to +\infty} E(S_n) = \exp(-\alpha)}$$

### Q20
#### Solution
Soit $k \in \llbracket 0, n \rrbracket$. La variable $S_n$ prend ses valeurs dans $\llbracket 0, n \rrbracket$ : $mf_k(S_n)$ est une somme finie. Le produit $j(j-1)\cdots(j-k+1)$ est nul pour $j \leq k-1$ et vaut $\frac{j!}{(j-k)!}$ pour $j \geq k$. Donc :

$$mf_k(S_n) = \sum_{j=k}^{n} \frac{j!}{(j-k)!}\,P(S_n = j)$$

Notons $\pi_j = P(X_1 = 1, \dots, X_j = 1, X_{j+1} = 0, \dots, X_n = 0)$. L'événement $(S_n = j)$ est la réunion disjointe, sur les parties $I$ de $\llbracket 1, n \rrbracket$ à $j$ éléments, des événements « les individus sans ami sont exactement ceux de $I$ ». Tous les individus jouent le même rôle dans le modèle, donc chacun de ces $\binom{n}{j}$ événements a la probabilité $\pi_j$ :

$$P(S_n = j) = \binom{n}{j}\,\pi_j$$

Par ailleurs :

$$\frac{j!}{(j-k)!}\binom{n}{j} = \frac{n!}{(j-k)!\,(n-j)!} = \frac{n!}{(n-k)!}\binom{n-k}{j-k}$$

On obtient la première formule :

$$\boxed{mf_k(S_n) = \frac{n!}{(n-k)!} \sum_{j=k}^{n} \binom{n-k}{j-k}\,P(X_1 = 1, \dots, X_j = 1, X_{j+1} = 0, \dots, X_n = 0)}$$

Fixons $j \geq k$. Il y a $\binom{n-k}{j-k}$ façons de choisir $j-k$ individus parmi $k+1, \dots, n$. Par symétrie, $\pi_j$ est la probabilité que les individus sans ami soient exactement $1, \dots, k$ et ces $j-k$ individus. Ainsi $\binom{n-k}{j-k}\,\pi_j$ est la probabilité que $1, \dots, k$ soient sans ami et qu'exactement $j-k$ des autres individus le soient. Pour $j$ allant de $k$ à $n$, ces événements forment une partition de $(X_1 = 1, \dots, X_k = 1)$ :

$$\sum_{j=k}^{n} \binom{n-k}{j-k}\,\pi_j = P(X_1 = 1, \dots, X_k = 1)$$

Cet événement est réalisé si et seulement si aucune paire contenant l'un des individus $1, \dots, k$ n'est dans le réseau. On compte $\frac{k(k-1)}{2}$ paires formées de deux de ces individus, et $k(n-k)$ paires formées de l'un d'eux et d'un autre individu :

$$\frac{k(k-1)}{2} + k(n-k) = \frac{2nk - k^2 - k}{2}$$

Par indépendance des paires, $P(X_1 = 1, \dots, X_k = 1) = (1-p_n)^{\frac{2nk-k^2-k}{2}}$. Comme $\frac{n!}{(n-k)!} = n(n-1)\cdots(n-k+1)$ :

$$\boxed{mf_k(S_n) = n(n-1)\cdots(n-k+1)\,(1-p_n)^{\frac{2nk-k^2-k}{2}}}$$

Pour $k > n$, les deux membres de cette dernière égalité sont nuls : $S_n \leq n$, et le produit contient le facteur $n - n$. Pour $k = 1$ et $k = 2$, on retrouve Q13 et Q15.

### Q21
#### Solution
Fixons $k \in \mathbb{N}$. Pour $n \geq k$, comme $\frac{2nk-k^2-k}{2} = nk - \frac{k(k+1)}{2}$, la formule de Q20 s'écrit :

$$mf_k(S_n) = \frac{n(n-1)\cdots(n-k+1)}{n^k} \times \bigl(n\,(1-p_n)^n\bigr)^k \times (1-p_n)^{-\frac{k(k+1)}{2}}$$

Quand $n$ tend vers $+\infty$, le premier facteur tend vers 1 (produit de $k$ facteurs de limite 1). Le deuxième tend vers $\exp(-k\alpha)$ d'après Q5(b), et le troisième vers 1 car $p_n$ tend vers 0. Donc, en posant $\lambda = \exp(-\alpha) > 0$ :

$$\lim_{n \to +\infty} mf_k(S_n) = \lambda^k$$

D'après Q17, $\lambda^k = mf_k(S)$, où $S$ suit la loi de Poisson de paramètre $\lambda$. La variable $S_n$, bornée, admet des moments de tout ordre. D'après Q18, pour tout $k$, $P(S_n = k)$ tend vers $P(S = k)$. En particulier $P(S_n = 0)$ tend vers $P(S = 0) = e^{-\lambda}$. Le réseau contient un individu sans ami si et seulement si $S_n \geq 1$, donc :

$$\boxed{\lim_{n \to +\infty} P(S_n \geq 1) = 1 - \exp\bigl(-\exp(-\alpha)\bigr)}$$

## Bilan

- **Exercice 1** : $S(a) = \int_0^1 \frac{dt}{1+t^a}$, $S(1) = \ln 2$ et $S(2) = \frac{\pi}{4}$ ; les nouvelles séries convergent avec une erreur majorée par $\frac{1}{2^{n+1}(n+2)}$ et $\frac{1}{2^{n+1}}$, au lieu d'une erreur de l'ordre de $\frac{1}{n}$.
- **Exercice 2** : une famille est libre si et seulement si sa matrice de Gram est inversible ; la famille duale d'une base a pour matrice de Gram $G^{-1}$.
- **Problème** : $E(S_n) = n\,(1-p_n)^{n-1}$ ; selon que $np_n - \ln(n)$ tend vers $+\infty$, $-\infty$ ou $\alpha$, la probabilité qu'il existe un individu sans ami tend vers 0, vers 1 ou vers $1 - \exp(-\exp(-\alpha))$.
