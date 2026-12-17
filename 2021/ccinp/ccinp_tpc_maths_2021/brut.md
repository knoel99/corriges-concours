# CCINP TPC — Maths 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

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

$$\chi_A(X) = X^3 - X^2 - 5X - 3 = (X+1)^2(X-3)$$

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

Ainsi $(X) \in \ker((f+\mathrm{id})^2)$ si et seulement si $-x + y + z = 0$, c'est-à-dire $x = y + z$ : c'est un plan vectoriel. Une base vérifiant les conditions de l'énoncé est :

$$\boxed{\Bigl\{\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix},\ \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}\Bigr\}}$$

(la première coordonnée de chaque vecteur vaut 1, et le premier vecteur $\begin{pmatrix}1\\0\\1\end{pmatrix}$ appartient bien à $\ker(f+\mathrm{id})$ d'après Q1b).

**b)** Notons $v_1 = \begin{pmatrix}1\\0\\1\end{pmatrix}$, $v_2 = \begin{pmatrix}1\\1\\0\end{pmatrix}$ (dans $\ker((f+\mathrm{id})^2)$) et $v_3 = \begin{pmatrix}1\\1\\1\end{pmatrix}$ (dans $\ker(f-3\mathrm{id})$). La matrice $P = (v_1\ v_2\ v_3)$ a pour déterminant :

$$\det P = \det\begin{pmatrix} 1 & 1 & 1 \\ 0 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix} = 1 \neq 0$$

La famille $(v_1, v_2, v_3)$ est donc libre. Comme $\dim\ker((f+\mathrm{id})^2) = 2$ et $\dim\ker(f-3\mathrm{id}) = 1$, on conclut :

$$\boxed{\mathbb{R}^3 = \ker((f+\mathrm{id})^2) \oplus \ker(f-3\mathrm{id})}$$

(Autre rédaction : les polynômes $(X+1)^2$ et $X-3$ sont premiers entre eux, donc par Bézout l'intersection des deux noyaux est nulle.)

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

avec $D^n = \mathrm{diag}((-1)^n, (-1)^n, 3^n)$ et $D^{n-1}N = (-1)^{n-1}E_{12}$, d'où :

$$\boxed{T^n = \begin{pmatrix} (-1)^n & n(-1)^{n-1} & 0 \\ 0 & (-1)^n & 0 \\ 0 & 0 & 3^n \end{pmatrix} \qquad (n \in \mathbb{N})}$$

**c)** De $A = PTP^{-1}$, une récurrence immédiate donne :

$$\boxed{\forall n \in \mathbb{N},\quad A^n = PT^nP^{-1}}$$

### Q4

#### Solution

**a)** La récurrence s'écrit $X_{n+1} = AX_n$, donc $X_n = A^nX_0$, soit, d'après Q3c :

$$\boxed{X_n = PT^nP^{-1}X_0}$$

**b)** En écrivant $T^n = (-1)^n(E_{11}+E_{22}) + n(-1)^{n-1}E_{12} + 3^nE_{33}$ et en remarquant que $n(-1)^{n-1} = -n(-1)^n$ :

$$X_n = (-1)^n\Bigl(P(E_{11}+E_{22})P^{-1}X_0 - n\,PE_{12}P^{-1}X_0\Bigr) + 3^n PE_{33}P^{-1}X_0$$

Les trois matrices colonnes $C = P(E_{11}+E_{22})P^{-1}X_0$, $C' = -PE_{12}P^{-1}X_0$ et $C'' = PE_{33}P^{-1}X_0$ de $M_{3,1}(\mathbb{R})$ conviennent :

$$\boxed{\forall n \in \mathbb{N},\quad X_n = (-1)^n(C + nC') + 3^nC''}$$

**c)** En passant à la première coordonnée de $X_n$ : $u_n = (-1)^n(\alpha + \beta n) + 3^n\gamma$. Les données $u_0 = 1$, $u_1 = 0$, $u_2 = -1$ donnent le système :

$$\begin{cases} \alpha + \gamma = 1 \\ -(\alpha + \beta) + 3\gamma = 0 \\ \alpha + 2\beta + 9\gamma = -1 \end{cases}$$

La résolution donne $\gamma = 0$, $\alpha = 1$, $\beta = -1$, d'où :

$$\boxed{u_n = (-1)^n(1-n)}$$

## Exercice 2 — Séries entières, série de Fourier, étude de $F$

### Q5

#### Solution

**a)** Pour $|x| < 1$, la série géométrique de raison $x$ converge et a pour somme $\frac{1}{1-x}$ (son rayon de convergence est 1). Donc :

$$\boxed{\frac{1}{1-x} = \sum_{n=0}^{+\infty} x^n \qquad (x \in ]-1, 1[)}$$

**b)** Par primitivation terme à terme d'une série entière sur son intervalle ouvert de convergence (théorème du cours), pour $x \in ]-1, 1[$ :

$$-\ln(1-x) = \int_0^x \frac{\mathrm{d}t}{1-t} = \sum_{n=0}^{+\infty}\frac{x^{n+1}}{n+1}$$

$$\boxed{\ln(1-x) = -\sum_{n=1}^{+\infty}\frac{x^n}{n}, \qquad \text{intervalle de convergence } [-1, 1[}$$

(Convergence en $x = -1$ par le critère des séries alternées — la somme vaut $\ln 2$ par le théorème d'Abel — et divergence en $x = 1$, série harmonique.) De même, en remplaçant $x$ par $-x$ :

$$\boxed{\ln(1+x) = \sum_{n=1}^{+\infty}(-1)^{n+1}\frac{x^n}{n}, \qquad \text{intervalle de convergence } ]-1, 1]}$$

### Q6

#### Solution

**a)** Sur chaque intervalle $[2k\pi, 2(k+1)[$ ($k \in \mathbb{Z}$), $\varphi(x) = (x-2k\pi)^2$ : la courbe est un morceau de parabole ; en chaque point $2k\pi$, la fonction présente un saut de $4\pi^2$ (limite à gauche) à $0$ (valeur prise en $2k\pi$). Allure sur $[-4\pi, 4\pi]$ : trois « dents de scie » paraboliques, discontinues aux points $-4\pi, -2\pi, 0, 2\pi, 4\pi$, chaque dent montant de $0$ à $4\pi^2$.

**b)** Par définition des coefficients (convention $a_0 + \sum_{n\ge1}(\ldots)$) :

$$a_0 = \frac{1}{2\pi}\int_0^{2\pi} x^2\,\mathrm{d}x = \frac{1}{2\pi}\cdot\frac{(2\pi)^3}{3} = \frac{4\pi^2}{3}$$

Pour $n \ge 1$, deux intégrations par parties donnent :

$$\int_0^{2\pi} x^2\cos(nx)\,\mathrm{d}x = \frac{4\pi}{n^2}$$

donc :

$$a_n = \frac{1}{\pi}\int_0^{2\pi} x^2\cos(nx)\,\mathrm{d}x = \frac{4}{n^2}$$

$$\boxed{\alpha = 4}$$

**c)** $\varphi$ est $2\pi$-périodique et $C^1$ par morceaux sur $\mathbb{R}$ : elle est $C^1$ sur chaque intervalle $]2k\pi, 2(k+1)[$, avec des limites finies à droite et à gauche de $\varphi$ et de $\varphi'$ en chaque point $2k\pi$. Le théorème de Dirichlet s'applique : **la série de Fourier de $\varphi$ converge simplement sur $\mathbb{R}$** ; en tout point de continuité $x$, elle somme vers $\varphi(x)$ ; en chaque point de discontinuité $x = 2k\pi$, elle somme vers $\frac{\varphi(x^+) + \varphi(x^-)}{2} = \frac{0 + 4\pi^2}{2} = 2\pi^2$.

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

Partons de $F(x) = \int_0^x \frac{\ln(1-t)}{t}\,\mathrm{d}t$ et effectuons le changement de variable $u = \frac{1}{1-t}$, c'est-à-dire $t = 1 - \frac1u$ et $\mathrm{d}t = \frac{\mathrm{d}u}{u^2}$ ; lorsque $t$ croît de $0$ à $x$, $u$ croît de $1$ à $\frac{1}{1-x}$ :

$$F(x) = \int_1^{\frac{1}{1-x}} \frac{-\ln u}{1 - \frac1u}\cdot\frac{\mathrm{d}u}{u^2} = \int_1^{\frac{1}{1-x}} \frac{\ln u}{u(1-u)}\,\mathrm{d}u$$

$$\boxed{\forall x \in ]0, 1[,\quad F(x) = \int_1^{\frac{1}{1-x}} \frac{\ln t}{t(1-t)}\,\mathrm{d}t}$$

(Le texte extrait de l'énoncé fait apparaître un dénominateur $(1-x)(1-t)$ ; la relation exacte, obtenue par le changement de variable ci-dessus et confirmée numériquement, comporte $t(1-t)$ — anomalie signalée dans la revue.)

### Q11

#### Solution

Intégration par parties avec $u = \ln t$ et $\mathrm{d}v = t^n\,\mathrm{d}t$ (donc $v = \frac{t^{n+1}}{n+1}$) :

$$I_n(x) = \left[\frac{t^{n+1}}{n+1}\ln t\right]_{1-x}^{1} - \int_{1-x}^{1} \frac{t^{n+1}}{n+1}\cdot\frac1t\,\mathrm{d}t$$

$$I_n(x) = -\frac{(1-x)^{n+1}\ln(1-x)}{n+1} - \frac{1}{n+1}\int_{1-x}^{1} t^n\,\mathrm{d}t$$

$$I_n(x) = -\frac{(1-x)^{n+1}\ln(1-x)}{n+1} - \frac{1 - (1-x)^{n+1}}{(n+1)^2}$$

$$\boxed{\forall n \in \mathbb{N},\ \forall x \in ]0, 1[,\quad I_n(x) = -\frac{(1-x)^{n+1}\ln(1-x)}{n+1} - \frac{1}{(n+1)^2} + \frac{(1-x)^{n+1}}{(n+1)^2}}$$

### Q12

#### Solution

**a)** Identité de la somme géométrique finie, pour $t \in ]0, 1[$ :

$$\sum_{k=0}^{n} t^k = \frac{1 - t^{n+1}}{1-t}$$

$$\boxed{\frac{1}{1-t} = \sum_{k=0}^{n} t^k + \frac{t^{n+1}}{1-t}}$$

**b)** Par le changement de variable $u = 1 - t$ dans la définition de $F$, on a $F(x) = \int_{1-x}^{1} \frac{\ln u}{1-u}\,\mathrm{d}u$. En remplaçant $\frac{1}{1-t}$ par la décomposition de **a)** et en reconnaissant $I_k(x)$ :

$$F(x) = \sum_{k=0}^{n} \int_{1-x}^{1} t^k \ln t\,\mathrm{d}t + \int_{1-x}^{1} \frac{t^{n+1}\ln t}{1-t}\,\mathrm{d}t$$

$$\boxed{\forall n \in \mathbb{N},\ \forall x \in ]0, 1[,\quad F(x) = \sum_{k=0}^{n} I_k(x) + \int_{1-x}^{1} \frac{t^{n+1}\ln t}{1-t}\,\mathrm{d}t}$$

**c)** Par le changement de variable $t = 1 - u$ dans l'intégrale restante ($\mathrm{d}t = -\mathrm{d}u$) :

$$F(x) - \sum_{k=0}^{n} I_k(x) = \int_0^x \frac{\ln(1-u)}{u}(1-u)^{n+1}\,\mathrm{d}u$$

$$\boxed{F(x) - \sum_{k=0}^{n} I_k(x) = \int_0^x f(u)(1-u)^{n+1}\,\mathrm{d}u}$$

Comme $f < 0$ sur $]0, x]$, on en déduit aussi :

$$\left|F(x) - \sum_{k=0}^{n} I_k(x)\right| = \int_0^x |f(u)|(1-u)^{n+1}\,\mathrm{d}u$$

**d)** $f$ est continue sur le segment $[0, x]$, donc $|f|$ y admet un maximum $M_x = \max_{t\in[0,x]}|f(t)|$. Alors :

$$\left|F(x) - \sum_{k=0}^{n} I_k(x)\right| \le M_x \int_0^x (1-u)^{n+1}\,\mathrm{d}u = M_x\,\frac{1 - (1-x)^{n+2}}{n+2}$$

$$\boxed{\forall n \in \mathbb{N},\quad \left|F(x) - \sum_{k=0}^{n} I_k(x)\right| \le \frac{M_x}{n+2}}$$

**e)** Pour $x \in ]0, 1[$ fixé, $\frac{M_x}{n+2} \xrightarrow[n\to+\infty]{} 0$, donc la série $\sum_{n\ge0} I_n(x)$ converge et somme vers $F(x)$ :

$$F(x) = \sum_{n=0}^{+\infty} I_n(x)$$

En injectant l'expression de Q11 :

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

Quel que soit le premier tirage, on a obtenu une boule distincte dès le premier tirage : $Y_1 = 1$ presque sûrement. **La loi de $Y_1$ est la masse de Dirac en 1** :

$$\boxed{P(Y_1 = 1) = 1}$$

### Q16

#### Solution

Il faut au moins 2 tirages pour obtenir 2 boules distinctes, et tout entier $m \ge 2$ est réalisable :

$$\boxed{Y_2(\Omega) = \mathbb{N}^*\setminus\{1\} = \{2, 3, 4, \dots\}}$$

### Q17

#### Solution

**a)** Pour $m \ge 2$, l'événement $(Y_2 = m)$ signifie que les tirages $2, \dots, m-1$ ont redonné la boule du premier tirage et que le $m$-ième tirage donne une boule différente :

$$(Y_2 = m) = \overline{D_2} \cap \overline{D_3} \cap \cdots \cap \overline{D_{m-1}} \cap D_m$$

**b)** Par indépendance mutuelle des $D_k$ et comme $P(D_k) = \frac12$ pour tout $k \ge 2$ :

$$P(Y_2 = m) = \left(\frac12\right)^{m-2}\cdot\frac12$$

$$\boxed{\forall m \in Y_2(\Omega),\quad P(Y_2 = m) = \left(\frac12\right)^{m-1}}$$

**c)** Pour $x \in [0, 1[$, le DSE de $\frac{1}{1-x}$ se dérive terme à terme (rayon 1) :

$$\sum_{k=1}^{+\infty} k x^{k-1} = \frac{1}{(1-x)^2}$$

$$\sum_{k=2}^{+\infty} k(k-1)x^{k-2} = \frac{2}{(1-x)^3}$$

**d)** La série $\sum_m m\,P(Y_2 = m)$ est absolument convergente (on évalue en $x = \frac12 < 1$), donc $Y_2$ admet une espérance :

$$E(Y_2) = \sum_{m=2}^{+\infty} m\left(\frac12\right)^{m-1} = \left.\frac{1}{(1-x)^2}\right|_{x=\frac12} - 1 = 4 - 1$$

$$\boxed{E(Y_2) = 3}$$

De même, avec $\sum_{m\ge1} m^2 x^{m-1} = \frac{1+x}{(1-x)^3}$ (dérivée de $x \mapsto \frac{x}{(1-x)^2}$) :

$$E(Y_2^2) = \sum_{m=2}^{+\infty} m^2\left(\frac12\right)^{m-1} = \left.\frac{1+x}{(1-x)^3}\right|_{x=\frac12} - 1 = 12 - 1 = 11$$

$$V(Y_2) = E(Y_2^2) - E(Y_2)^2 = 11 - 9$$

$$\boxed{V(Y_2) = 2}$$

### Q18

#### Solution

Pour $k \in \llbracket 1, n-1 \rrbracket$, il faut au moins un tirage supplémentaire pour obtenir une $(k+1)$-ième boule distincte, et tout entier $\ge 1$ est possible :

$$Z_k(\Omega) = \mathbb{N}^*$$

Pour $k \in \llbracket 1, n \rrbracket$, il faut au moins $k$ tirages pour obtenir $k$ boules distinctes :

$$Y_k(\Omega) = \{k, k+1, k+2, \dots\} = \llbracket k, +\infty\llbracket$$

### Q19

#### Solution

Conditionnellement à $(Y_k = l)$ avec $l \ge k$, les $k$ boules distinctes déjà obtenues sont connues, et les tirages suivants sont indépendants des tirages passés : chaque tirage ultérieur retombe sur l'une des $k$ boules déjà vues avec la probabilité $\frac{k}{n}$, et donne une boule nouvelle avec la probabilité $\frac{n-k}{n} = 1 - \frac{k}{n}$. Pour que $Z_k = m$ ($m \ge 1$), il faut que les tirages $l+1, \dots, l+m-1$ retombent sur une boule déjà vue et que le tirage $l+m$ soit nouveau. Par indépendance :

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

Par linéarité de l'espérance et Q21 :

$$E(Y_n) = \sum_{k=0}^{n-1} \frac{n}{n-k} = n\sum_{j=1}^{n}\frac1j$$

(en posant $j = n - k$). Donc :

$$\boxed{E(Y_n) = n\sum_{i=1}^{n}\frac1i}$$

### Q23

#### Solution

**a)** Pour $x \in [k, k+1]$ : $k \le x \le k+1$, donc $\frac{1}{k+1} \le \frac1x \le \frac1k$.

**b)** En intégrant sur $[k, k+1]$ (fonctions continues) :

$$\frac{1}{k+1} \le \int_k^{k+1}\frac{\mathrm{d}x}{x} \le \frac1k$$

$$\boxed{\frac{1}{k+1} \le \ln(k+1) - \ln k \le \frac1k}$$

**c)** Sommation pour $k$ de 1 à $n-1$ : $\sum_{k=1}^{n-1}\frac{1}{k+1} \le \ln n \le \sum_{k=1}^{n-1}\frac1k$, c'est-à-dire $u_n - 1 \le \ln n \le u_n - \frac1n$. On en déduit :

$$\boxed{\forall n \ge 1,\quad \frac1n + \ln n \le u_n \le 1 + \ln n}$$

**d)** En divisant par $\ln n > 0$ : $1 + \frac{1}{n\ln n} \le \frac{u_n}{\ln n} \le 1 + \frac{1}{\ln n}$, et les deux bornes tendent vers 1 quand $n \to +\infty$. Donc :

$$\boxed{u_n \underset{n\to+\infty}{\sim} \ln n}$$

**e)** D'après Q22, $E(Y_n) = n\,u_n$, donc par produit d'équivalents :

$$\boxed{E(Y_n) \underset{n\to+\infty}{\sim} n\ln n}$$

## Bilan

- **Exercice 1** : $\chi_A(X) = (X+1)^2(X-3)$ ; $f$ non diagonalisable car $\dim E_{-1} = 1 < 2$ ; base de Jordan $(v_1, v_2, v_3)$ avec $(f+\mathrm{id})(v_2) = v_1$, $v_3$ vecteur propre pour 3 ; $P$ de déterminant 1 ; $T = D + N$ avec $N^2 = 0$ et $DN = ND$ donnant $T^n = D^n + nD^{n-1}N$ ; $A^n = PT^nP^{-1}$ ; $X_n = (-1)^n(C + nC') + 3^nC''$ ; $u_n = (-1)^n(1-n)$.
- **Exercice 2** : DSE de $\ln(1-x)$ sur $[-1,1[$ et $\ln(1+x)$ sur $]-1,1]$ ; série de Fourier de $x^2$ : $a_0 = \frac{4\pi^2}{3}$, $a_n = \frac{4}{n^2}$, théorème de Dirichlet, $\sum 1/n^2 = \pi^2/6$ ; $f$ de classe $C^1$ sur $]-\infty,1[$ avec $a_n = -\frac{1}{n+1}$ ; $F' = f < 0$, $F(0) = 0$ ; $F(x) = -\sum_{n\ge1} x^n/n^2$ (rayon 1) ; $F(x) = \int_1^{1/(1-x)} \frac{\ln t}{t(1-t)}\,\mathrm{d}t$ ; IPP pour $I_n(x)$ ; reste $\le \frac{M_x}{n+2}$ ; $F(x) = \ln x\ln(1-x) - \frac{\pi^2}{6} + \sum_{n\ge1}\frac{(1-x)^n}{n^2}$ ; $F(\frac12) = \frac12\ln^2 2 - \frac{1}{12}\pi^2$ ; $\lim_{x\to1^-}F(x) = -\frac{\pi^2}{6}$.
- **Exercice 3** : $Y_1 = 1$ p.s. ; $P(Y_2 = m) = 2^{1-m}$ pour $m \ge 2$, $E(Y_2) = 3$, $V(Y_2) = 2$ ; $Z_k \sim \mathcal{G}\bigl(\frac{n-k}{n}\bigr)$, $E(Z_k) = \frac{n}{n-k}$, $V(Z_k) = \frac{kn}{(n-k)^2}$ ; $E(Y_n) = n\sum_{i=1}^n \frac1i \sim n\ln n$.
- **Limites de la source** : Q6a — l'allure du graphe de $\varphi$ est décrite en texte, le tracé lui-même n'étant pas reproductible dans ce format ; Q10 — le texte extrait comporte une coquille sur le dénominateur ($t(1-t)$ et non $(1-x)(1-t)$), la relation exacte étant déduite du changement de variable et confirmée numériquement ; Q13 — l'exposant de $\ln^2(2)$ est perdu dans l'extraction, la valeur $F(\frac12) \approx -0{,}5822$ le confirme. Aucune valeur non déductible de l'énoncé n'a été inventée.
