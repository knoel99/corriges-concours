# CCINP TPC — Maths 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cd42a4f4e99107ee9f4122fd1207af8917669993#diff-0e09debda9d2d7d6dfd12241e257941e77d6f02997b78df8f71dfc7b2a7a1de7) |

## Présentation du sujet

Épreuve spécifique de Mathématiques du concours CCINP, filière TPC, session 2021 (TPC1M, durée 4 h, calculatrices autorisées). Le sujet comporte **trois exercices indépendants**, soit **23 questions** :

- **Exercice 1** (Q1 à Q4) : algèbre linéaire — réduction d'un endomorphisme $f$ de $\mathbb{R}^3$ de matrice $A$ (spectre, sous-espaces propres, noyau de $(f+\mathrm{id})^2$, base de Jordan, expression de $T^n$ et $A^n$), puis application à l'étude d'un système récurrent linéaire (suites $(u_n, v_n, w_n)$).
- **Exercice 2** (Q5 à Q14) : analyse — développements en série entière de $\ln(1-x)$ et $\ln(1+x)$ ; série de Fourier de la fonction $2\pi$-périodique égale à $x^2$ sur $[0, 2\pi[$ et obtention de $\sum 1/n^2 = \pi^2/6$ ; étude de $F(x) = \int_0^x \frac{\ln(1-t)}{t}\,\mathrm{d}t$ sur $]-\infty, 1[$ (classe $C^1$, série entière, intégrales $I_n(x)$, formule explicite de $F$, limite en $1^-$).
- **Exercice 3** (Q15 à Q23) : probabilités — « problème du collectionneur » : tirages avec remise dans une urne à $n$ boules ; loi de $Y_2$ pour $n = 2$, loi géométrique des $Z_k = Y_{k+1} - Y_k$, espérance de $Y_n$ et équivalent $n \ln n$ via les nombres harmoniques.

## Exercice 1 — Réduction de $f$ et application aux suites

### Q1

#### Solution

**a)** Le polynôme caractéristique de $f$ est :

$$\chi_A(X) = \det(XI - A) = \det\begin{pmatrix} X+4 & -4 & -3 \\ 4 & X-3 & -4 \\ 3 & -4 & X-2 \end{pmatrix}$$

La somme des coefficients de chaque ligne vaut $X - 3$ : l'opération $C_1 \leftarrow C_1 + C_2 + C_3$ permet de factoriser par $X - 3$, puis $L_2 \leftarrow L_2 - L_1$ et $L_3 \leftarrow L_3 - L_1$ rendent le déterminant triangulaire.

$$\chi_A(X) = (X-3)\det\begin{pmatrix} 1 & -4 & -3 \\ 1 & X-3 & -4 \\ 1 & -4 & X-2 \end{pmatrix}$$

$$\chi_A(X) = (X-3)\det\begin{pmatrix} 1 & -4 & -3 \\ 0 & X+1 & -1 \\ 0 & 0 & X+1 \end{pmatrix}$$

$$\chi_A(X) = (X+1)^2(X-3) = X^3 - X^2 - 5X - 3$$

Les valeurs propres de $f$ sont donc **$-1$ (double) et $3$ (simple)** ; en particulier $-1$ est bien valeur propre de $f$. **À ce stade, on ne peut pas savoir si $f$ est diagonalisable** : il faudrait comparer la dimension de chaque sous-espace propre à la multiplicité algébrique de la valeur propre (ici, il faudrait $\dim\ker(f+\mathrm{id}) = 2$) ; le spectre seul ne permet pas de conclure.

**b)** Pour $\lambda = -1$ :

$$A + I = \begin{pmatrix} -3 & 4 & 3 \\ -4 & 4 & 4 \\ -3 & 4 & 3 \end{pmatrix}$$

Le système $(A+I)X = 0$ équivaut à $-x + y + z = 0$ et $-3x + 4y + 3z = 0$, soit $y = 0$ et $x = z$. Donc :

$$E_{-1} = \ker(f+\mathrm{id}) = \mathrm{Vect}\left\{\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}\right\}$$

Pour $\lambda = 3$ :

$$A - 3I = \begin{pmatrix} -7 & 4 & 3 \\ -4 & 0 & 4 \\ -3 & 4 & -1 \end{pmatrix}$$

Le système $(A-3I)X = 0$ équivaut à $z = x$ et $y = x$. Donc :

$$E_3 = \ker(f-3\mathrm{id}) = \mathrm{Vect}\left\{\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix}\right\}$$

**c)** $\dim E_{-1} = 1 < 2$ (multiplicité algébrique de $-1$), donc la somme des dimensions des sous-espaces propres vaut $1 + 1 = 2 < 3 = \dim\mathbb{R}^3$ : **$f$ n'est pas diagonalisable**.

### Q2

#### Solution

**a)** On calcule :

$$(A+I)^2 = \begin{pmatrix} -16 & 16 & 16 \\ -16 & 16 & 16 \\ -16 & 16 & 16 \end{pmatrix}$$

Ainsi un vecteur $(x, y, z)$ appartient à $\ker((f+\mathrm{id})^2)$ si et seulement si $-x + y + z = 0$, c'est-à-dire $x = y + z$ : c'est un plan vectoriel. Deux vecteurs non colinéaires de ce plan en forment une base ; une base vérifiant les conditions de l'énoncé est :

$$\boxed{\Bigl\{\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix},\ \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}\Bigr\}}$$

(la première coordonnée de chaque vecteur vaut 1, et le premier vecteur $\begin{pmatrix}1\\0\\1\end{pmatrix}$ appartient bien à $\ker(f+\mathrm{id})$ d'après Q1b).

**b)** Notons $v_1 = \begin{pmatrix}1\\0\\1\end{pmatrix}$, $v_2 = \begin{pmatrix}1\\1\\0\end{pmatrix}$ (dans $\ker((f+\mathrm{id})^2)$) et $v_3 = \begin{pmatrix}1\\1\\1\end{pmatrix}$ (dans $\ker(f-3\mathrm{id})$). La matrice $P = (v_1\ v_2\ v_3)$ a pour déterminant :

$$\det P = \det\begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix} = 1 \neq 0$$

La famille $(v_1, v_2, v_3)$ est donc une base de $\mathbb{R}^3$. Elle réunit une base $(v_1, v_2)$ de $\ker((f+\mathrm{id})^2)$ et une base $(v_3)$ de $\ker(f-3\mathrm{id})$ : ces deux sous-espaces sont supplémentaires.

$$\boxed{\mathbb{R}^3 = \ker((f+\mathrm{id})^2) \oplus \ker(f-3\mathrm{id})}$$

(Autre rédaction : si $v$ appartient aux deux noyaux, alors $f(v) = 3v$, donc $(f+\mathrm{id})^2(v) = 16v = 0$ et $v = 0$ ; l'intersection est réduite au vecteur nul et la somme des dimensions vaut $2 + 1 = 3$.)

### Q3

#### Solution

**a)** Posons $v_1 = \begin{pmatrix}1\\0\\1\end{pmatrix}$, $v_2 = \begin{pmatrix}1\\1\\0\end{pmatrix}$, $v_3 = \begin{pmatrix}1\\1\\1\end{pmatrix}$. On a $f(v_1) = -v_1$, $f(v_3) = 3v_3$, et :

$$(A+I)v_2 = \begin{pmatrix} -3+4 \\ -4+4 \\ -3+4 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = v_1$$

soit $f(v_2) = v_1 - v_2$. Dans la base $\mathcal{B}' = (v_1, v_2, v_3)$, la matrice de $f$ est donc :

$$\boxed{T = \begin{pmatrix} -1 & 1 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & 3 \end{pmatrix}}$$

et la matrice de passage de $\mathcal{B}_0$ à $\mathcal{B}'$ est :

$$\boxed{P = \begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix}, \qquad T = P^{-1}AP}$$

**b)** Les matrices $D = \mathrm{diag}(-1,-1,3)$ et $N = \begin{pmatrix}0&1&0\\0&0&0\\0&0&0\end{pmatrix}$ commutent ($DN = ND$) et $N^2 = 0$. Par la formule du binôme de Newton :

$$T^n = (D+N)^n = D^n + n D^{n-1}N$$

avec $D^n = \mathrm{diag}((-1)^n, (-1)^n, 3^n)$ et $D^{n-1}N = (-1)^{n-1}N$. D'où, pour $n \ge 1$, et encore pour $n = 0$ puisque $T^0 = I$ :

$$\boxed{T^n = \begin{pmatrix} (-1)^n & n(-1)^{n-1} & 0 \\ 0 & (-1)^n & 0 \\ 0 & 0 & 3^n \end{pmatrix} \qquad (n \in \mathbb{N})}$$

**c)** D'après **a)**, $A = PTP^{-1}$. Montrons par récurrence sur $n$ que $A^n = PT^nP^{-1}$. Pour $n = 0$ : $A^0 = I = PT^0P^{-1}$. Si l'égalité est vraie au rang $n$, alors :

$$\begin{aligned} A^{n+1} &= A^n A \\ &= PT^nP^{-1}\,PTP^{-1} \\ &= PT^{n+1}P^{-1} \end{aligned}$$

L'égalité est donc vraie à tout rang :

$$\boxed{\forall n \in \mathbb{N},\quad A^n = PT^nP^{-1}}$$

### Q4

#### Solution

**a)** La récurrence s'écrit $X_{n+1} = AX_n$, donc $X_n = A^nX_0$, soit, d'après Q3c :

$$\boxed{X_n = PT^nP^{-1}X_0}$$

**b)** Notons $E_{ij}$ la matrice de $M_3(\mathbb{R})$ dont tous les coefficients sont nuls, sauf celui de la ligne $i$ et de la colonne $j$, qui vaut 1. En écrivant $T^n = (-1)^n(E_{11}+E_{22}) + n(-1)^{n-1}E_{12} + 3^nE_{33}$ et en remarquant que $n(-1)^{n-1} = -n(-1)^n$ :

$$X_n = (-1)^n\Bigl(P(E_{11}+E_{22})P^{-1}X_0 - n\,PE_{12}P^{-1}X_0\Bigr) + 3^n PE_{33}P^{-1}X_0$$

Les trois matrices colonnes $C = P(E_{11}+E_{22})P^{-1}X_0$, $C' = -PE_{12}P^{-1}X_0$ et $C'' = PE_{33}P^{-1}X_0$ de $M_{3,1}(\mathbb{R})$ conviennent :

$$\boxed{\forall n \in \mathbb{N},\quad X_n = (-1)^n(C + nC') + 3^nC''}$$

**c)** En passant à la première coordonnée de $X_n$ : $u_n = (-1)^n(\alpha + \beta n) + 3^n\gamma$. Les données $u_0 = 1$, $u_1 = 0$, $u_2 = -1$ donnent le système :

$$\begin{cases} \alpha + \gamma = 1 \\ -(\alpha + \beta) + 3\gamma = 0 \\ \alpha + 2\beta + 9\gamma = -1 \end{cases}$$

La première équation donne $\alpha = 1 - \gamma$, puis la deuxième $\beta = 4\gamma - 1$ ; en reportant dans la troisième, $16\gamma - 1 = -1$. Donc $\gamma = 0$, $\alpha = 1$, $\beta = -1$, d'où :

$$\boxed{u_n = (-1)^n(1-n)}$$

## Exercice 2 — Séries entières, série de Fourier, étude de $F$

### Q5

#### Solution

**a)** Soit $x \in ]-1, 1[$. Pour tout $n \in \mathbb{N}$, comme $x \neq 1$ :

$$\sum_{k=0}^{n} x^k = \frac{1 - x^{n+1}}{1-x}$$

Comme $|x| < 1$, la suite $(x^{n+1})$ tend vers 0 : la série $\sum x^n$ converge et sa somme vaut $\frac{1}{1-x}$.

La série entière $\sum x^n$ a pour rayon de convergence 1 (elle diverge grossièrement si $|x| \ge 1$). La fonction $x \mapsto \frac{1}{1-x}$ est donc développable en série entière sur $]-1, 1[$ et, pour tout $x$ de cet intervalle :

$$\boxed{\frac{1}{1-x} = \sum_{n=0}^{+\infty} x^n}$$

**b)** Théorème utilisé : une série entière s'intègre terme à terme sur tout segment inclus dans son intervalle ouvert de convergence, et la série obtenue a le même rayon de convergence. Pour $x \in ]-1, 1[$, on intègre le développement de **a)** entre $0$ et $x$ :

$$-\ln(1-x) = \int_0^x \frac{\mathrm{d}t}{1-t} = \sum_{n=0}^{+\infty}\frac{x^{n+1}}{n+1}$$

Donc, pour tout $x \in ]-1, 1[$ :

$$\boxed{\ln(1-x) = -\sum_{n=1}^{+\infty}\frac{x^n}{n}}$$

Si $x \in ]-1, 1[$, alors $-x \in ]-1, 1[$. En remplaçant $x$ par $-x$ dans l'égalité précédente, pour tout $x \in ]-1, 1[$ :

$$\boxed{\ln(1+x) = \sum_{n=1}^{+\infty}(-1)^{n+1}\frac{x^n}{n}}$$

Les deux séries ont pour rayon de convergence 1 : leur intervalle ouvert de convergence est $]-1, 1[$, et c'est sur cet intervalle que les développements sont établis.

Aux bornes, la série de $\ln(1-x)$ converge en $x = -1$ (théorème des séries alternées) et diverge en $x = 1$ (série harmonique) ; c'est l'inverse pour celle de $\ln(1+x)$. L'égalité avec le logarithme en ces bornes ne relève pas des théorèmes du cours utilisés ici.

### Q6

#### Solution

**a)** Par $2\pi$-périodicité, sur chaque intervalle $[2k\pi, 2(k+1)\pi[$ ($k \in \mathbb{Z}$), $\varphi(x) = (x-2k\pi)^2$.

Allure sur $[-4\pi, 4\pi]$ : quatre arcs de parabole identiques, translatés de $2\pi$ les uns des autres, un par valeur de $k \in \{-2, -1, 0, 1\}$. Chaque arc part du point $(2k\pi, 0)$, inclus, avec une tangente horizontale, puis monte, en étant convexe, vers le point $(2(k+1)\pi, 4\pi^2)$, exclu.

Aux points $-2\pi$, $0$ et $2\pi$, la courbe saute de la hauteur $4\pi^2 \approx 39{,}5$ (limite à gauche) à la valeur $0$ ; à l'extrémité droite, il reste le point isolé $(4\pi, 0)$.

**b)** Par définition des coefficients (convention $a_0 + \sum_{n\ge1}(\ldots)$) :

$$a_0 = \frac{1}{2\pi}\int_0^{2\pi} x^2\,\mathrm{d}x = \frac{1}{2\pi}\cdot\frac{(2\pi)^3}{3} = \frac{4\pi^2}{3}$$

Pour $n \ge 1$, on intègre deux fois par parties (les fonctions en jeu sont de classe $C^1$ sur $[0, 2\pi]$), avec $\sin(2n\pi) = 0$ et $\cos(2n\pi) = 1$ :

$$\begin{aligned} \int_0^{2\pi} x^2\cos(nx)\,\mathrm{d}x &= \left[x^2\,\frac{\sin(nx)}{n}\right]_0^{2\pi} - \frac{2}{n}\int_0^{2\pi} x\sin(nx)\,\mathrm{d}x \\ &= -\frac{2}{n}\int_0^{2\pi} x\sin(nx)\,\mathrm{d}x \end{aligned}$$

$$\begin{aligned} \int_0^{2\pi} x\sin(nx)\,\mathrm{d}x &= \left[-x\,\frac{\cos(nx)}{n}\right]_0^{2\pi} + \frac{1}{n}\int_0^{2\pi} \cos(nx)\,\mathrm{d}x \\ &= -\frac{2\pi}{n} \end{aligned}$$

En reportant :

$$\int_0^{2\pi} x^2\cos(nx)\,\mathrm{d}x = \frac{4\pi}{n^2}$$

donc :

$$a_n = \frac{1}{\pi}\int_0^{2\pi} x^2\cos(nx)\,\mathrm{d}x = \frac{4}{n^2}$$

$$\boxed{\alpha = 4}$$

**c)** $\varphi$ est $2\pi$-périodique et $C^1$ par morceaux sur $\mathbb{R}$ : elle est $C^1$ sur chaque intervalle $]2k\pi, 2(k+1)\pi[$, avec des limites finies à droite et à gauche de $\varphi$ et de $\varphi'$ en chaque point $2k\pi$. Le théorème de Dirichlet s'applique : **la série de Fourier de $\varphi$ converge simplement sur $\mathbb{R}$** ; en tout point de continuité $x$, sa somme vaut $\varphi(x)$ ; en chaque point de discontinuité $x = 2k\pi$, sa somme vaut $\frac{\varphi(x^+) + \varphi(x^-)}{2} = \frac{0 + 4\pi^2}{2} = 2\pi^2$.

**d)** En appliquant ce résultat au point $x = 0$ (point de discontinuité) :

$$2\pi^2 = a_0 + \sum_{n=1}^{+\infty}a_n = \frac{4\pi^2}{3} + 4\sum_{n=1}^{+\infty}\frac{1}{n^2}$$

$$\boxed{\sum_{n=1}^{+\infty}\frac{1}{n^2} = \frac{\pi^2}{6}}$$

### Q7

#### Solution

**a)** Sur $]-\infty, 0[$ et sur $]0, 1[$, $f$ est le quotient des fonctions $t \mapsto \ln(1-t)$ (de classe $C^\infty$ sur $]-\infty, 1[$) et $t \mapsto t$, dont le dénominateur ne s'annule pas : **$f$ est de classe $C^1$ (même $C^\infty$) sur $]-\infty, 0[$ et sur $]0, 1[$**, avec :

$$f'(t) = \frac{-\frac{t}{1-t} - \ln(1-t)}{t^2}$$

**b)** D'après Q5b, pour $|t| < 1$ : $\ln(1-t) = -\sum_{n\ge1} t^n/n$, donc pour $t \neq 0$, $|t| < 1$ :

$$f(t) = \frac{\ln(1-t)}{t} = -\sum_{n=1}^{+\infty}\frac{t^{n-1}}{n} = -\sum_{k=0}^{+\infty}\frac{t^k}{k+1}$$

La série entière $\sum_{k\ge0} a_k t^k$ de coefficients $a_k = -\frac{1}{k+1}$ a un rayon de convergence 1 et définit une fonction de classe $C^\infty$ (donc $C^1$) sur $]-1, 1[$, qui coïncide avec $f$ sur $]-1, 1[ \setminus \{0\}$ et vaut $-1 = f(0)$ en $0$. **Donc $f$ est de classe $C^1$ en 0**, avec $f'(0) = a_1 = -\frac12$, et finalement $f$ est de classe $C^1$ sur $]-\infty, 1[$.

**c)** D'après ce qui précède, $f$ est développable en série entière sur $]-1, 1[$ :

$$\boxed{f(t) = \sum_{n=0}^{+\infty} a_n t^n, \qquad a_n = -\frac{1}{n+1}}$$

### Q8

#### Solution

**a)** $f$ est continue sur $]-\infty, 1[$ (Q7b). Pour tout $x \in ]-\infty, 1[$, la fonction $t \mapsto f(t)$ est continue sur le segment $[0, x]$ (ou $[x, 0]$ si $x < 0$), donc $F(x) = \int_0^x f(t)\,\mathrm{d}t$ est bien définie. Par le théorème fondamental de l'analyse, **$F$ est la primitive de $f$ sur $]-\infty, 1[$ qui s'annule en 0** :

$$F' = f \quad \text{sur } ]-\infty, 1[$$

$$F(0) = 0$$

**b)** Signe de $f$ : si $t \in ]0, 1[$, alors $\ln(1-t) < 0$ et $t > 0$, donc $f(t) < 0$ ; si $t < 0$, alors $1 - t > 1$ donc $\ln(1-t) > 0$ et $t < 0$, donc $f(t) < 0$ ; enfin $f(0) = -1 < 0$. Ainsi $F' = f < 0$ sur $]-\infty, 1[$ : **$F$ est strictement décroissante sur $]-\infty, 1[$**.

**c)** Puisque $F(0) = 0$ et que $F$ est strictement décroissante : $F(x) > 0$ pour $x < 0$ et $F(x) < 0$ pour $x \in ]0, 1[$. Autrement dit :

$$\boxed{\operatorname{signe}(F(x)) = -\operatorname{signe}(x)}$$

### Q9

#### Solution

Par primitivation terme à terme du DSE de $f$ (Q7c) sur $]-1, 1[$ :

$$F(x) = \int_0^x f(t)\,\mathrm{d}t = -\sum_{n=0}^{+\infty}\frac{x^{n+1}}{(n+1)^2} = -\sum_{n=1}^{+\infty}\frac{x^n}{n^2}$$

**$F$ est développable en série entière sur $]-1, 1[$, avec un rayon de convergence $R = 1$** (la primitivation terme à terme conserve le rayon de convergence).

### Q10

#### Solution

Soit $x \in ]0, 1[$. La fonction $f$ est continue sur $[0, x]$ (Q7b) et $F(x) = \int_0^x f(u)\,\mathrm{d}u$.

On pose $u = 1 - t$ (changement de variable affine, $\mathrm{d}u = -\mathrm{d}t$). Les bornes $u = 0$ et $u = x$ deviennent $t = 1$ et $t = 1 - x$ :

$$\begin{aligned} F(x) &= \int_0^x f(u)\,\mathrm{d}u \\ &= \int_1^{1-x} f(1-t)\,(-\mathrm{d}t) \\ &= \int_{1-x}^{1} f(1-t)\,\mathrm{d}t \end{aligned}$$

Pour $t \in [1-x, 1[$, on a $1 - t \in ]0, x]$, donc $f(1-t) = \frac{\ln t}{1-t}$.

En $t = 1$, le quotient $\frac{\ln t}{1-t}$ n'est pas défini, mais il se prolonge par continuité par la valeur $f(0) = -1$ : c'est ainsi que l'on comprend l'intégrale de l'énoncé. Donc, pour tout $x \in ]0, 1[$ :

$$\boxed{F(x) = \int_{1-x}^{1} \frac{\ln t}{1-t}\,\mathrm{d}t}$$

### Q11

#### Solution

On intègre par parties en dérivant $t \mapsto \ln t$ et en primitivant $t \mapsto t^n$ en $t \mapsto \frac{t^{n+1}}{n+1}$ ; ces fonctions sont de classe $C^1$ sur le segment $[1-x, 1]$, inclus dans $]0, +\infty[$ :

$$I_n(x) = \left[\frac{t^{n+1}}{n+1}\ln t\right]_{1-x}^{1} - \int_{1-x}^{1} \frac{t^{n+1}}{n+1}\cdot\frac1t\,\mathrm{d}t$$

$$I_n(x) = -\frac{(1-x)^{n+1}\ln(1-x)}{n+1} - \frac{1}{n+1}\int_{1-x}^{1} t^n\,\mathrm{d}t$$

$$I_n(x) = -\frac{(1-x)^{n+1}\ln(1-x)}{n+1} - \frac{1 - (1-x)^{n+1}}{(n+1)^2}$$

$$\boxed{\forall n \in \mathbb{N},\ \forall x \in ]0, 1[,\quad I_n(x) = -\frac{(1-x)^{n+1}\ln(1-x)}{n+1} - \frac{1}{(n+1)^2} + \frac{(1-x)^{n+1}}{(n+1)^2}}$$

### Q12

#### Solution

**a)** Identité de la somme géométrique finie, pour $t \in ]0, 1[$ :

$$\sum_{k=0}^{n} t^k = \frac{1 - t^{n+1}}{1-t}$$

$$\boxed{\frac{1}{1-t} = \sum_{k=0}^{n} t^k + \frac{t^{n+1}}{1-t}}$$

**b)** D'après Q10, $F(x) = \int_{1-x}^{1} \frac{\ln t}{1-t}\,\mathrm{d}t$. Pour $t \in [1-x, 1[$, on a $t \in ]0, 1[$ : on remplace $\frac{1}{1-t}$ par la décomposition de **a)**, puis on reconnaît $I_k(x)$ par linéarité de l'intégrale :

$$F(x) = \sum_{k=0}^{n} \int_{1-x}^{1} t^k \ln t\,\mathrm{d}t + \int_{1-x}^{1} \frac{t^{n+1}\ln t}{1-t}\,\mathrm{d}t$$

$$\boxed{\forall n \in \mathbb{N},\ \forall x \in ]0, 1[,\quad F(x) = \sum_{k=0}^{n} I_k(x) + \int_{1-x}^{1} \frac{t^{n+1}\ln t}{1-t}\,\mathrm{d}t}$$

**c)** Dans l'intégrale restante, on pose $t = 1 - u$ ($\mathrm{d}t = -\mathrm{d}u$ ; les bornes $t = 1-x$ et $t = 1$ deviennent $u = x$ et $u = 0$). D'après **b)** :

$$F(x) - \sum_{k=0}^{n} I_k(x) = \int_0^x \frac{\ln(1-u)}{u}(1-u)^{n+1}\,\mathrm{d}u$$

c'est-à-dire, puisque $f(u) = \frac{\ln(1-u)}{u}$ pour $u \in ]0, x]$ :

$$F(x) - \sum_{k=0}^{n} I_k(x) = \int_0^x f(u)(1-u)^{n+1}\,\mathrm{d}u$$

Sur $[0, x]$, $f < 0$ (Q8b) et $(1-u)^{n+1} > 0$ : la fonction intégrée est négative. La valeur absolue de l'intégrale est donc l'intégrale de $|f(u)|(1-u)^{n+1}$, ce qui donne la relation de l'énoncé :

$$\boxed{\left|F(x) - \sum_{k=0}^{n} I_k(x)\right| = \int_0^x |f(u)|(1-u)^{n+1}\,\mathrm{d}u}$$

**d)** $f$ est continue sur le segment $[0, x]$, donc $|f|$ y admet un maximum $M_x = \max_{t\in[0,x]}|f(t)|$. Alors :

$$\left|F(x) - \sum_{k=0}^{n} I_k(x)\right| \le M_x \int_0^x (1-u)^{n+1}\,\mathrm{d}u = M_x\,\frac{1 - (1-x)^{n+2}}{n+2}$$

$$\boxed{\forall n \in \mathbb{N},\quad \left|F(x) - \sum_{k=0}^{n} I_k(x)\right| \le \frac{M_x}{n+2}}$$

**e)** Pour $x \in ]0, 1[$ fixé, $\frac{M_x}{n+2} \xrightarrow[n\to+\infty]{} 0$, donc la série $\sum_{n\ge0} I_n(x)$ converge et a pour somme $F(x)$ :

$$F(x) = \sum_{n=0}^{+\infty} I_n(x)$$

On injecte l'expression de Q11, en changeant d'indice ($n + 1 \to n$). Comme $0 < 1 - x < 1$, les trois séries qui apparaissent convergent : les deux premières sont celles de Q5b et de Q6d, la troisième est majorée terme à terme par la deuxième. On peut donc séparer la somme :

$$F(x) = -\ln(1-x)\sum_{n=1}^{+\infty}\frac{(1-x)^n}{n} - \sum_{n=1}^{+\infty}\frac{1}{n^2} + \sum_{n=1}^{+\infty}\frac{(1-x)^n}{n^2}$$

Or $\sum_{n\ge1} \frac{(1-x)^n}{n} = -\ln x$ (Q5b) et $\sum_{n\ge1} \frac{1}{n^2} = \frac{\pi^2}{6}$ (Q6d), d'où :

$$\boxed{\forall x \in ]0, 1[,\quad F(x) = \ln x\,\ln(1-x) - \frac{\pi^2}{6} + \sum_{n=1}^{+\infty}\frac{(1-x)^n}{n^2}}$$

### Q13

#### Solution

D'après Q12e en $x = \frac12$ (avec $\ln\frac12\,\ln\frac12 = \ln^2 2$) :

$$F\!\left(\frac12\right) = \ln^2 2 - \frac{\pi^2}{6} + \sum_{n=1}^{+\infty}\frac{1}{2^n n^2}$$

D'après Q9 en $x = \frac12$ :

$$F\!\left(\frac12\right) = -\sum_{n=1}^{+\infty}\frac{1}{2^n n^2}$$

En notant $S = \sum_{n\ge1} \frac{1}{2^n n^2}$, la comparaison donne $-S = \ln^2 2 - \frac{\pi^2}{6} + S$, soit $S = \frac{\pi^2}{12} - \frac{\ln^2 2}{2}$, et finalement :

$$\boxed{F\!\left(\frac12\right) = \frac12\ln^2(2) - \frac{1}{12}\pi^2, \qquad \text{c'est-à-dire } \beta = \frac12,\ \gamma = -\frac{1}{12}}$$

### Q14

#### Solution

**a)** En posant $h = 1 - x \to 0^+$ : $\ln x\,\ln(1-x) = \ln(1-h)\ln h \sim (-h)\ln h$, et $h\ln h \to 0$ par croissances comparées. Donc :

$$\boxed{\lim_{x\to1^-} \ln x\,\ln(1-x) = 0}$$

**b)** Pour $n \ge 1$ et $x \in ]0, 1[$ : $0 \le \frac{(1-x)^n}{n^2} \le (1-x)^n$ (car $n^2 \ge 1$). Par sommation des séries à termes positifs :

$$0 \le \sum_{n=1}^{+\infty}\frac{(1-x)^n}{n^2} \le \sum_{n=1}^{+\infty}(1-x)^n = \frac{1-x}{x}$$

**c)** D'après Q12e, $F(x) = \ln x\,\ln(1-x) - \frac{\pi^2}{6} + \sum_{n\ge1}\frac{(1-x)^n}{n^2}$. Quand $x \to 1^-$ : le premier terme tend vers 0 (a)) et la somme est positive et majorée par $\frac{1-x}{x} \to 0$ (b)), donc elle tend vers 0. Ainsi :

$$\boxed{\lim_{x\to1^-} F(x) = -\frac{\pi^2}{6}}$$

## Exercice 3 — Urne et problème du collectionneur

### Q15

#### Solution

Quel que soit son résultat, le premier tirage fournit une première boule : $Y_1$ est constante, égale à 1. **$Y_1$ suit la loi certaine** : $Y_1(\Omega) = \{1\}$ et

$$\boxed{P(Y_1 = 1) = 1}$$

### Q16

#### Solution

Il faut au moins 2 tirages pour obtenir 2 boules distinctes, et tout entier $m \ge 2$ est réalisable :

$$\boxed{Y_2(\Omega) = \mathbb{N}^*\setminus\{1\} = \{2, 3, 4, \dots\}}$$

### Q17

#### Solution

**a)** Pour $m \ge 2$, l'événement $(Y_2 = m)$ signifie que les tirages $2, \dots, m-1$ ont redonné la boule du premier tirage et que le $m$-ième tirage donne une boule différente :

$$(Y_2 = m) = \overline{D_2} \cap \overline{D_3} \cap \cdots \cap \overline{D_{m-1}} \cap D_m$$

(Pour $m = 2$, l'événement se réduit à $D_2$.)

**b)** Par indépendance mutuelle des $D_k$ et comme $P(D_k) = \frac12$ pour tout $k \ge 2$ :

$$P(Y_2 = m) = \left(\frac12\right)^{m-2}\cdot\frac12$$

$$\boxed{\forall m \in Y_2(\Omega),\quad P(Y_2 = m) = \left(\frac12\right)^{m-1}}$$

**c)** Rappel : pour tout $x \in ]-1, 1[$,

$$\frac{1}{1-x} = \sum_{k=0}^{+\infty} x^k$$

Cette série entière a pour rayon de convergence 1 : sa somme se dérive terme à terme sur $]-1, 1[$. En dérivant une fois, puis deux fois, on obtient pour $x \in [0, 1[$ :

$$\sum_{k=1}^{+\infty} k x^{k-1} = \frac{1}{(1-x)^2}$$

$$\sum_{k=2}^{+\infty} k(k-1)x^{k-2} = \frac{2}{(1-x)^3}$$

**d)** La série $\sum_m m\,P(Y_2 = m)$ est absolument convergente (on évalue en $x = \frac12 < 1$), donc $Y_2$ admet une espérance :

$$E(Y_2) = \sum_{m=2}^{+\infty} m\left(\frac12\right)^{m-1} = \left.\frac{1}{(1-x)^2}\right|_{x=\frac12} - 1 = 4 - 1$$

$$\boxed{E(Y_2) = 3}$$

De même, la série à termes positifs $\sum_{m \ge 2} m(m-1)P(Y_2 = m)$ converge (seconde somme de **c)** en $x = \frac12$). D'après le théorème de transfert, $Y_2(Y_2-1)$ admet une espérance :

$$\begin{aligned} E\bigl(Y_2(Y_2-1)\bigr) &= \sum_{m=2}^{+\infty} m(m-1)\left(\frac12\right)^{m-1} \\ &= \frac12\sum_{m=2}^{+\infty} m(m-1)\left(\frac12\right)^{m-2} \\ &= \frac12\cdot\frac{2}{\left(1-\frac12\right)^3} = 8 \end{aligned}$$

Comme $Y_2^2 = Y_2(Y_2-1) + Y_2$, la variable $Y_2^2$ admet une espérance, donc $Y_2$ admet une variance :

$$E(Y_2^2) = E\bigl(Y_2(Y_2-1)\bigr) + E(Y_2) = 11$$

$$V(Y_2) = E(Y_2^2) - E(Y_2)^2 = 11 - 9$$

$$\boxed{V(Y_2) = 2}$$

### Q18

#### Solution

Pour $k \in \llbracket 1, n-1 \rrbracket$, il faut au moins un tirage supplémentaire pour obtenir une $(k+1)$-ième boule distincte, et tout entier $\ge 1$ est possible :

$$Z_k(\Omega) = \mathbb{N}^*$$

Pour $k \in \llbracket 1, n \rrbracket$, il faut au moins $k$ tirages pour obtenir $k$ boules distinctes :

$$Y_k(\Omega) = \{k, k+1, k+2, \dots\} = \llbracket k, +\infty\llbracket$$

Remarque sur l'énoncé : avec la définition $Z_k = Y_{k+1} - Y_k$ et la convention $Z_0 = Y_1$, l'exemple $(Y_1, Y_2, Y_3) = (1, 4, 10)$ donne $(Z_0, Z_1, Z_2) = (1, 3, 6)$. Les indices de l'exemple de l'énoncé (« $Z_1 = 1,\ Z_2 = 3,\ Z_3 = 6$ ») sont décalés d'un rang.

De même, $Z_k$ n'est défini que jusqu'à $k = n - 1$, et non pour $k = n$. On s'en tient à la définition, seule cohérente avec les formules de Q19 à Q22.

### Q19

#### Solution

Conditionnellement à $(Y_k = l)$ avec $l \ge k$, les $k$ boules distinctes déjà obtenues sont connues, et les tirages suivants sont indépendants des tirages passés : chaque tirage ultérieur retombe sur l'une des $k$ boules déjà vues avec la probabilité $\frac{k}{n}$, et donne une boule nouvelle avec la probabilité $\frac{n-k}{n} = 1 - \frac{k}{n}$. On a $Z_k = m$ ($m \ge 1$) si et seulement si les tirages $l+1, \dots, l+m-1$ retombent sur une boule déjà vue et le tirage $l+m$ donne une boule nouvelle. Par indépendance :

$$\boxed{\forall m \ge 1,\ \forall l \ge k,\quad P(Z_k = m \mid Y_k = l) = \left(\frac{k}{n}\right)^{m-1}\left(1 - \frac{k}{n}\right)}$$

### Q20

#### Solution

La famille $(Y_k = l)_{l \ge k}$ forme un système complet d'événements. Par la formule des probabilités totales, pour $m \ge 1$ :

$$P(Z_k = m) = \sum_{l=k}^{+\infty} P(Y_k = l)\,P(Z_k = m \mid Y_k = l) = \left(\frac{k}{n}\right)^{m-1}\left(1-\frac{k}{n}\right)\sum_{l=k}^{+\infty} P(Y_k = l)$$

$$\boxed{P(Z_k = m) = \left(\frac{k}{n}\right)^{m-1}\left(1 - \frac{k}{n}\right), \qquad m \ge 1}$$

**$Z_k$ suit la loi géométrique de paramètre $p_k = 1 - \frac{k}{n} = \frac{n-k}{n}$.**

### Q21

#### Solution

Pour une loi géométrique de paramètre $p$ sur $\mathbb{N}^*$ : $E = \frac1p$ et $V = \frac{1-p}{p^2}$. Avec $p = \frac{n-k}{n}$ :

$$\boxed{E(Z_k) = \frac{n}{n-k}}$$

$$V(Z_k) = \frac{k/n}{(n-k)^2/n^2} = \frac{kn}{(n-k)^2}$$

$$\boxed{V(Z_k) = \frac{kn}{(n-k)^2}}$$

### Q22

#### Solution

Par télescopage et avec la convention $Z_0 = Y_1$ :

$$Y_n = Y_1 + \sum_{k=1}^{n-1}(Y_{k+1} - Y_k) = \sum_{k=0}^{n-1} Z_k$$

D'après Q21, $E(Z_k) = \frac{n}{n-k}$ pour $k \in \llbracket 1, n-1 \rrbracket$ ; la formule vaut encore pour $k = 0$, car $Z_0 = Y_1 = 1$. Par linéarité de l'espérance :

$$E(Y_n) = \sum_{k=0}^{n-1} \frac{n}{n-k} = n\sum_{j=1}^{n}\frac1j$$

(en posant $j = n - k$). Donc :

$$\boxed{E(Y_n) = n\sum_{i=1}^{n}\frac1i}$$

### Q23

#### Solution

**a)** Pour $x \in [k, k+1]$ : $0 < k \le x \le k+1$, donc $\frac{1}{k+1} \le \frac1x \le \frac1k$, la fonction inverse étant décroissante sur $]0, +\infty[$.

**b)** En intégrant sur $[k, k+1]$ (fonctions continues) :

$$\frac{1}{k+1} \le \int_k^{k+1}\frac{\mathrm{d}x}{x} \le \frac1k$$

$$\boxed{\frac{1}{k+1} \le \ln(k+1) - \ln k \le \frac1k}$$

**c)** Pour $n \ge 2$, on somme l'encadrement de **b)** pour $k$ allant de 1 à $n-1$ ; les différences de logarithmes se télescopent : $\sum_{k=1}^{n-1}\frac{1}{k+1} \le \ln n \le \sum_{k=1}^{n-1}\frac1k$, c'est-à-dire $u_n - 1 \le \ln n \le u_n - \frac1n$.

Pour $n = 1$, l'encadrement cherché se réduit à $1 \le 1 \le 1$. Dans tous les cas :

$$\boxed{\forall n \ge 1,\quad \frac1n + \ln n \le u_n \le 1 + \ln n}$$

**d)** Pour $n \ge 2$, en divisant par $\ln n > 0$ : $1 + \frac{1}{n\ln n} \le \frac{u_n}{\ln n} \le 1 + \frac{1}{\ln n}$, et les deux bornes tendent vers 1 quand $n \to +\infty$. Donc :

$$\boxed{u_n \underset{n\to+\infty}{\sim} \ln n}$$

**e)** D'après Q22, $E(Y_n) = n\,u_n$, donc par produit d'équivalents :

$$\boxed{E(Y_n) \underset{n\to+\infty}{\sim} n\ln n}$$

## Bilan

- **Exercice 1** : $\chi_A(X) = (X+1)^2(X-3)$ ; $f$ non diagonalisable car $\dim E_{-1} = 1 < 2$ ; base de Jordan $(v_1, v_2, v_3)$ avec $(f+\mathrm{id})(v_2) = v_1$, $v_3$ vecteur propre pour 3 ; $P$ de déterminant 1 ; $T = D + N$ avec $N^2 = 0$ et $DN = ND$ donnant $T^n = D^n + nD^{n-1}N$ ; $A^n = PT^nP^{-1}$ ; $X_n = (-1)^n(C + nC') + 3^nC''$ ; $u_n = (-1)^n(1-n)$.
- **Exercice 2** : DSE de $\ln(1-x)$ et de $\ln(1+x)$ sur $]-1,1[$ ; série de Fourier de $x^2$ : $a_0 = \frac{4\pi^2}{3}$, $a_n = \frac{4}{n^2}$, théorème de Dirichlet, $\sum 1/n^2 = \pi^2/6$ ; $f$ de classe $C^1$ sur $]-\infty,1[$ avec $a_n = -\frac{1}{n+1}$ ; $F' = f < 0$, $F(0) = 0$ ; $F(x) = -\sum_{n\ge1} x^n/n^2$ (rayon 1) ; $F(x) = \int_{1-x}^{1} \frac{\ln t}{1-t}\,\mathrm{d}t$ (changement de variable $u = 1-t$) ; IPP pour $I_n(x)$ ; reste $\le \frac{M_x}{n+2}$ ; $F(x) = \ln x\ln(1-x) - \frac{\pi^2}{6} + \sum_{n\ge1}\frac{(1-x)^n}{n^2}$ ; $F(\frac12) = \frac12\ln^2 2 - \frac{1}{12}\pi^2$ ; $\lim_{x\to1^-}F(x) = -\frac{\pi^2}{6}$.
- **Exercice 3** : $Y_1 = 1$ (loi certaine) ; $P(Y_2 = m) = 2^{1-m}$ pour $m \ge 2$, $E(Y_2) = 3$, $V(Y_2) = 2$ ; $Z_k \sim \mathcal{G}\bigl(\frac{n-k}{n}\bigr)$, $E(Z_k) = \frac{n}{n-k}$, $V(Z_k) = \frac{kn}{(n-k)^2}$ ; $E(Y_n) = n\sum_{i=1}^n \frac1i \sim n\ln n$.
- **Limites** : Q6a — l'allure du graphe de $\varphi$ est décrite en texte, sans tracé ; exercice 3 — l'exemple de l'énoncé décale d'un rang les indices des $Z_k$ (voir Q18).
