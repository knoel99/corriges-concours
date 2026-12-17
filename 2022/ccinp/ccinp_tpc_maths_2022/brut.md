# CCINP TPC — Maths 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6ea1a8efd49214ee394eb78322af9d3ed3588063#diff-9bcd22f6f315bf06b578f6a7c023865166f32fe18881c6f0150232717ed8c018) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2022 — durée 4 h, calculatrices autorisées. Le sujet comporte **trois exercices indépendants**, soit **19 questions** (Q1 à Q19) :

- **Exercice 1** (Q1–Q9) : dans $E = \mathbb{R}_n[X]$, étude de l'endomorphisme $f(P) = (X - X^2)P'' + (1 - 2X)P'$ (stabilité, matrice, spectre), du produit scalaire $\varphi(P,Q) = \int_0^1 P(x)Q(x)\,\mathrm{d}x$, puis cas $n = 2$ : diagonalisation de $f$, base orthogonale formée des polynômes $L_0 = 1$, $L_1 = 1-2X$, $L_2 = 1-6X+6X^2$ (polynômes de Legendre translatés sur $[0,1]$), projection orthogonale sur $\mathbb{R}_1[X]$ et distance de $X^2$ à ce plan ;
- **Exercice 2** (Q10–Q14) : la suite $u_n = \int_0^1 \frac{\mathrm{d}t}{(1+t^3)^n}$ — décomposition en éléments simples de $\frac{1}{1+t^3}$, calcul de $u_1$, monotonie et convergence ; puis les séries $\sum u_n$ (divergence, par minoration) et $\sum \frac{u_n}{n}$ (convergence et somme exacte, par intégration par parties télescopante) ; enfin $v_n = \int_0^{+\infty} \frac{\mathrm{d}t}{(1+t^3)^n}$ : relation de récurrence $v_{n+1} = \frac{3n-1}{3n}v_n$ et formule explicite ;
- **Exercice 3** (Q15–Q19) : $N$ machines identiques, probabilité $p$ de panne chaque jour, indépendantes ; loi géométrique $\mathcal{G}(p)$ et absence de mémoire, loi du maximum $Y = \max(X_1,\dots,X_N)$, espérance $E(Y) = \sum_{n\ge0} u_n$ avec $u_n = 1-(1-q^n)^N$, encadrement par une intégrale et équivalent $E(Y) \sim \frac{\ln N}{\ln(1/q)}$.

**Notions mobilisées** : réduction des endomorphismes et calcul matriciel, produits scalaires et projections orthogonales (polynômes orthogonaux), intégration (éléments simples, intégration par parties, Riemann), séries numériques et séries entières, probabilités discrètes (loi géométrique, indépendance, espérance).

## Exercice 1 — Endomorphisme de $\mathbb{R}_n[X]$ et produit scalaire $\varphi$

**Partie I — Questions préliminaires.**

### Q1
#### Solution
Soit $P \in E$, c'est-à-dire $\deg P \le n$. Alors $\deg P' \le n-1$ et $\deg P'' \le n-2$, donc
$$\deg\big((X-X^2)P''\big) \le 2 + (n-2) = n$$
$$\deg\big((1-2X)P'\big) \le 1 + (n-1) = n$$
(avec la convention $\deg 0 = -\infty$). Ainsi $f(P) \in E$. La linéarité de $f$ résulte de la linéarité de la dérivation et de la multiplication par un polynôme fixe. Conclusion :
$$\boxed{f \in \mathcal{L}(E) \text{ : } f \text{ est un endomorphisme de } E}$$ 

### Q2
#### Solution
$$f(1) = 0$$
$$f(X) = (X-X^2)\cdot 0 + (1-2X)\cdot 1 = 1-2X$$
Pour $k \in \llbracket 2, n\rrbracket$ :
$$f(X^k) = (X-X^2)\,k(k-1)X^{k-2} + (1-2X)\,kX^{k-1}$$
$$= k(k-1)X^{k-1} - k(k-1)X^k + kX^{k-1} - 2kX^k$$
$$\boxed{f(X^k) = k^2 X^{k-1} - k(k+1)X^k}$$
(la formule reste valable pour $k = 1$). La colonne d'indice $j$ de la matrice de $f$ dans $B$ est formée des coordonnées de $f(X^j)$ : la colonne 0 est nulle, et pour $j \ge 1$ la colonne $j$ porte $j^2$ sur la ligne $j-1$ et $-j(j+1)$ sur la ligne $j$. D'où, en notant $A = (a_{i,j})_{0 \le i,j \le n}$ avec $a_{j-1,j} = j^2$, $a_{j,j} = -j(j+1)$ pour $j \ge 1$ et $a_{i,j} = 0$ sinon :
$$
A = \begin{pmatrix}
0 & 1 & 0 & \cdots & 0 \\
0 & -2 & 4 & \ddots & \vdots \\
\vdots & \ddots & \ddots & \ddots & 0 \\
\vdots & & \ddots & -n(n-1) & n^2 \\
0 & \cdots & \cdots & 0 & -n(n+1)
\end{pmatrix}
$$

### Q3
#### Solution
a) **Définition** : un produit scalaire sur $E$ est une application $\varphi : E \times E \to \mathbb{R}$ **bilinéaire**, **symétrique**, et **définie positive** ($\varphi(P,P) \ge 0$, avec $\varphi(P,P) = 0 \Leftrightarrow P = 0$).

b) La bilinéarité et la symétrie de $\varphi$ viennent de la linéarité de l'intégrale et de la commutativité du produit. De plus :
$$\varphi(P,P) = \int_0^1 P(x)^2\,\mathrm{d}x \ge 0$$
Si $\varphi(P,P) = 0$, alors $P^2$ est continue, positive et d'intégrale nulle sur $[0,1]$, donc $P^2 \equiv 0$ sur $[0,1]$ ; le polynôme $P$ admet une infinité de racines dans $[0,1]$, donc $P = 0$. Ainsi :
$$\boxed{\varphi \text{ est un produit scalaire sur } E}$$

**Partie II — Étude du cas $n = 2$.**

### Q4
#### Solution
D'après Q2 avec $n = 2$ :
$$
\boxed{A_2 = \begin{pmatrix}
0 & 1 & 0 \\
0 & -2 & 4 \\
0 & 0 & -6
\end{pmatrix}}
$$

### Q5
#### Solution
$A_2$ est triangulaire supérieure, donc
$$\det A_2 = 0 \times (-2) \times (-6) = 0$$
$A_2$ n'est pas inversible, donc :
$$\boxed{f \text{ n'est pas bijectif}}$$

### Q6
#### Solution
Les valeurs propres d'une matrice triangulaire sont ses coefficients diagonaux :
$$\boxed{\mathrm{Sp}(f) = \{0, -2, -6\}}$$
Oui : $f$ admet **trois valeurs propres distinctes** dans un espace de dimension 3, son polynôme caractéristique est scindé à racines simples, donc on peut conclure dès ce stade que :
$$\boxed{f \text{ est diagonalisable}}$$

### Q7
#### Solution
Soit $P = a + bX + cX^2 \in E$. Alors
$$f(P) = (X-X^2)\cdot 2c + (1-2X)(b+2cX) = b + (4c-2b)X - 6cX^2$$
On résout $f(P) = \lambda P$, soit le système $b = \lambda a$, $4c-2b = \lambda b$, $-6c = \lambda c$.

- Pour $\lambda = 0$ : $b = 0$ et $4c = 0$, donc $c = 0$ et $P = a\cdot 1$. Base de $E_0$ (terme constant 1) : $(1)$.
- Pour $\lambda = -2$ : $b = -2a$ et $4c - 2b = -2b$ donne $c = 0$. Base de $E_{-2}$ : $(1-2X)$.
- Pour $\lambda = -6$ : $b = -6a$ et $4c - 2b = -6b$ donne $4c = -4b$, donc $c = -b = 6a$. Base de $E_{-6}$ : $(1-6X+6X^2)$.

$$\boxed{E_0 = \mathrm{Vect}(1), \quad E_{-2} = \mathrm{Vect}(1-2X), \quad E_{-6} = \mathrm{Vect}(1-6X+6X^2)}$$

### Q8
#### Solution
a) Les valeurs propres ordonnées sont $\alpha = 0 > \beta = -2 > \gamma = -6$. En prenant pour colonnes de $P$ les vecteurs propres de Q7 (dans l'ordre $\alpha, \beta, \gamma$) :
$$
P = \begin{pmatrix}
1 & 1 & 1 \\
0 & -2 & -6 \\
0 & 0 & 6
\end{pmatrix}, \qquad \det P = -12 \ne 0
$$
$$
\boxed{A_2 = P \begin{pmatrix}
0 & 0 & 0 \\
0 & -2 & 0 \\
0 & 0 & -6
\end{pmatrix} P^{-1}, \quad \text{avec } \alpha = 0,\ \beta = -2,\ \gamma = -6}
$$

b) Par inversion directe (matrice triangulaire supérieure) :
$$
\boxed{P^{-1} = \begin{pmatrix}
1 & \frac{1}{2} & \frac{1}{3} \\[2pt]
0 & -\frac{1}{2} & -\frac{1}{2} \\[2pt]
0 & 0 & \frac{1}{6}
\end{pmatrix}}
$$
(vérifié par le produit $P P^{-1} = I_3$).

### Q9
#### Solution
a) Calculons les trois produits scalaires :
$$\langle L_0, L_1\rangle = \int_0^1 (1-2x)\,\mathrm{d}x = 0$$
$$\langle L_0, L_2\rangle = \int_0^1 (1-6x+6x^2)\,\mathrm{d}x = 1 - 3 + 2 = 0$$
$$\langle L_1, L_2\rangle = \int_0^1 (1-2x)(1-6x+6x^2)\,\mathrm{d}x = \int_0^1 (1 - 8x + 18x^2 - 12x^3)\,\mathrm{d}x = 1 - 4 + 6 - 3 = 0$$
La famille $L = (L_0, L_1, L_2)$ est formée de trois vecteurs non nuls deux à deux orthogonaux dans $E$ de dimension 3 :
$$\boxed{L \text{ est une base orthogonale de } E}$$

b)
$$\|L_0\|^2 = \int_0^1 1\,\mathrm{d}x = 1 \implies \boxed{\|L_0\| = 1}$$
$$\|L_1\|^2 = \int_0^1 (1-2x)^2\,\mathrm{d}x = \int_0^1 (1 - 4x + 4x^2)\,\mathrm{d}x = 1 - 2 + \frac{4}{3} = \frac{1}{3}$$
$$\boxed{\|L_1\| = \frac{1}{\sqrt{3}}}$$

c) Une base orthonormale de $\mathbb{R}_1[X] = \mathrm{Vect}(L_0, L_1)$ s'obtient en normalisant :
$$\boxed{\big(1,\ \sqrt{3}\,(1-2X)\big) \text{ est une base orthonormale de } \mathbb{R}_1[X]}$$

d) Pour tout $P \in E$, $\Pi_1(P)$ est l'unique polynôme de $\mathbb{R}_1[X]$ tel que $P-\Pi_1(P)$ soit orthogonal à $\mathbb{R}_1[X]$. Dans la base orthogonale $(L_0,L_1,L_2)$, on conserve donc les composantes selon $L_0$ et $L_1$ et on annule celle selon $L_2$. Pour $P_2=X^2$, on obtient
$$\Pi_1(P_2) = \frac{\langle P_2, L_0\rangle}{\|L_0\|^2} L_0 + \frac{\langle P_2, L_1\rangle}{\|L_1\|^2} L_1 + 0 \cdot L_2$$
Calculs explicites :
$$\langle X^2, L_0\rangle = \int_0^1 x^2\,\mathrm{d}x = \frac{1}{3}$$
$$\langle X^2, L_1\rangle = \int_0^1 x^2(1-2x)\,\mathrm{d}x = \frac{1}{3} - \frac{1}{2} = -\frac{1}{6}$$
Donc
$$\Pi_1(X^2) = \frac{1/3}{1} L_0 + \frac{-1/6}{1/3} L_1 = \frac{1}{3}L_0 - \frac{1}{2}L_1$$
$$\boxed{\Pi_1(X^2) = \frac{1}{3}L_0 - \frac{1}{2}L_1 + 0\cdot L_2 = \frac{1}{3} - \frac{1}{2}(1-2X) = X - \frac{1}{6}}$$

e)
$$X^2 - \Pi_1(X^2) = X^2 - X + \frac{1}{6} = \frac{1}{6}(6X^2 - 6X + 1) = \frac{1}{6}L_2$$
$$\|L_2\|^2 = \int_0^1 (1-6x+6x^2)^2\,\mathrm{d}x = \int_0^1 (1 - 12x + 48x^2 - 72x^3 + 36x^4)\,\mathrm{d}x = 1 - 6 + 16 - 18 + \frac{36}{5} = \frac{1}{5}$$
La distance cherchée est la norme de la composante orthogonale à $\mathbb{R}_1[X]$ :
$$d(P_2, \mathbb{R}_1[X]) = \|X^2 - \Pi_1(X^2)\| = \frac{1}{6}\|L_2\|$$
$$\boxed{d(P_2, \mathbb{R}_1[X]) = \frac{1}{6\sqrt{5}} = \frac{\sqrt{5}}{30}}$$

## Exercice 2 — Suites et séries d'intégrales $u_n = \int_0^1 \frac{\mathrm{d}t}{(1+t^3)^n}$

### Q10
#### Solution
a) On factorise $1+t^3 = (1+t)(t^2-t+1)$ et on identifie :
$$\frac{1}{1+t^3} = \frac{a}{1+t} + \frac{b(2t-1)+c}{t^2-t+1}$$
$$1 = a(t^2-t+1) + \big(b(2t-1)+c\big)(1+t)$$
En identifiant les coefficients : $a + 2b = 0$, $-a + b + c = 0$, $a - b + c = 1$, d'où
$$\boxed{a = \frac{1}{3}, \quad b = -\frac{1}{6}, \quad c = \frac{1}{2}}$$
Autrement dit $\frac{1}{1+t^3} = \frac{1}{3(1+t)} + \frac{2-t}{3(t^2-t+1)}$.

b) Par dérivation de $\arctan(u)$ avec $u = \frac{2t-1}{\sqrt{3}}$ :
$$\Phi'(t) = \frac{1}{1 + \frac{(2t-1)^2}{3}} \cdot \frac{2}{\sqrt{3}} = \frac{2\sqrt{3}}{3 + (2t-1)^2} = \frac{2\sqrt{3}}{4(t^2-t+1)}$$
$$\boxed{\Phi'(t) = \frac{\sqrt{3}}{2(t^2-t+1)}}$$

c) D'après a) :
$$u_1 = \frac{1}{3}\int_0^1 \frac{\mathrm{d}t}{1+t} + \frac{1}{3}\int_0^1 \frac{2-t}{t^2-t+1}\,\mathrm{d}t$$
$$\frac{1}{3}\int_0^1 \frac{\mathrm{d}t}{1+t} = \frac{1}{3}\ln 2$$
Pour la seconde intégrale, on écrit $2-t = -\frac{1}{2}(2t-1) + \frac{3}{2}$, donc
$$\int_0^1 \frac{2-t}{t^2-t+1}\,\mathrm{d}t = \left[-\frac{1}{2}\ln(t^2-t+1)\right]_0^1 + \frac{3}{2}\int_0^1 \frac{\mathrm{d}t}{t^2-t+1}$$
avec, d'après b), $\int \frac{\mathrm{d}t}{t^2-t+1} = \frac{2}{\sqrt{3}}\arctan\frac{2t-1}{\sqrt{3}} = \frac{2}{\sqrt{3}}\Phi(t)$ :
$$\int_0^1 \frac{2-t}{t^2-t+1}\,\mathrm{d}t = 0 + \sqrt{3}\left(\arctan\frac{1}{\sqrt{3}} - \arctan\frac{-1}{\sqrt{3}}\right) = \sqrt{3}\left(\frac{\pi}{6} + \frac{\pi}{6}\right) = \frac{\pi}{\sqrt{3}}$$
Finalement :
$$\boxed{u_1 = \frac{1}{3}\ln 2 + \frac{\pi}{3\sqrt{3}}, \quad \text{soit } \alpha = \frac{1}{3} \text{ et } \beta = \frac{1}{3\sqrt{3}} = \frac{\sqrt{3}}{9}}$$

### Q11
#### Solution
a) Pour $t \in [0,1]$, on a $1 + t^3 \ge 1$, donc $0 < \frac{1}{(1+t^3)^n} \le 1$, et par intégration sur $[0,1]$ :
$$\boxed{\forall n \in \mathbb{N}^*, \quad 0 \le u_n \le 1}$$

b) Pour $t \in [0,1]$, $\frac{1}{1+t^3} \le 1$, donc
$$\frac{1}{(1+t^3)^{n+1}} = \frac{1}{(1+t^3)^n}\cdot\frac{1}{1+t^3} \le \frac{1}{(1+t^3)^n}$$
Par intégration, $u_{n+1} \le u_n$ : la suite $(u_n)$ est **décroissante**.

c) La suite $(u_n)$ est décroissante et minorée par 0, donc elle converge vers une limite $\ell \in \mathbb{R}$, et même $\ell \in [0,1]$ d'après a) :
$$\boxed{(u_n) \text{ converge vers } \ell \in [0,1]}$$

### Q12
#### Solution
a) Sur $[0,1]$, on a $t^3 \le t$, donc $0 < 1+t^3 \le 1+t$. Comme $x \mapsto x^{-n}$ est décroissante sur $]0,+\infty[$ pour $n \ge 1$, on obtient
$$\boxed{\forall n \in \mathbb{N}^*, \ \forall t \in [0,1], \quad \frac{1}{(1+t)^n} \le \frac{1}{(1+t^3)^n}}$$

b) Pour $n \ge 2$ :
$$\int_0^1 \frac{\mathrm{d}t}{(1+t)^n} = \left[\frac{(1+t)^{1-n}}{1-n}\right]_0^1 = \frac{1 - 2^{1-n}}{n-1}$$
Comme $2^{1-n} \to 0$ et $\frac{1}{n-1} \sim \frac{1}{n}$ quand $n \to +\infty$ :
$$\boxed{\int_0^1 \frac{\mathrm{d}t}{(1+t)^n} \sim \frac{1}{n} \quad (n \to +\infty)}$$

c) En intégrant l'inégalité de a) : $u_n \ge \int_0^1 \frac{\mathrm{d}t}{(1+t)^n} \sim \frac{1}{n}$. Il existe donc $c > 0$ tel que $u_n \ge \frac{c}{n}$ au voisinage de $+\infty$. Par comparaison à la série harmonique (termes positifs), la série $\sum u_n$ **diverge** :
$$\boxed{\sum_{n \ge 1} u_n = +\infty}$$

### Q13
#### Solution
a) Intégration par parties dans $u_n = \int_0^1 1 \cdot (1+t^3)^{-n}\,\mathrm{d}t$, avec $u = (1+t^3)^{-n}$ et $\mathrm{d}v = \mathrm{d}t$ (donc $v = t$) :
$$u_n = \left[\frac{t}{(1+t^3)^n}\right]_0^1 + 3n\int_0^1 \frac{t^3}{(1+t^3)^{n+1}}\,\mathrm{d}t = 2^{-n} + 3n\int_0^1 \frac{t^3}{(1+t^3)^{n+1}}\,\mathrm{d}t$$
Or $t^3 = (1+t^3) - 1$, donc
$$\int_0^1 \frac{t^3}{(1+t^3)^{n+1}}\,\mathrm{d}t = \int_0^1 \frac{\mathrm{d}t}{(1+t^3)^n} - \int_0^1 \frac{\mathrm{d}t}{(1+t^3)^{n+1}} = u_n - u_{n+1}$$
D'où
$$\boxed{\forall n \in \mathbb{N}^*, \quad u_n = a_n + b_n(u_n - u_{n+1}) \ \text{avec} \ a_n = 2^{-n} \ \text{et} \ b_n = 3n}$$

b) Pour $|x|<1$, la série $\sum_{n\ge 1}\frac{x^n}{n}$ converge et sa somme vaut $-\ln(1-x)$. En prenant $x=\frac12$, on obtient donc la convergence de $\sum_{n\ge 1}\frac{1}{n\,2^n}$ et l'égalité
$$\boxed{\sum_{n=1}^{+\infty} \frac{1}{n\,2^n} = -\ln\left(1-\frac{1}{2}\right) = \ln 2}$$

c) D'après a), $\frac{u_n}{n} = \frac{2^{-n}}{n} + 3(u_n - u_{n+1})$. Sommons de 1 à $N$ (somme télescopique) :
$$\sum_{n=1}^{N} \frac{u_n}{n} = \sum_{n=1}^{N} \frac{1}{n\,2^n} + 3(u_1 - u_{N+1})$$
Quand $N \to +\infty$, la première série converge vers $\ln 2$ (Q13b) et $u_{N+1} \to \ell$ (Q11c), donc la série $\sum \frac{u_n}{n}$ converge et :
$$\sum_{n=1}^{+\infty} \frac{u_n}{n} = \ln 2 + 3(u_1 - \ell) = \ln 2 + 3u_1 - 3\ell$$
Avec $u_1 = \frac{1}{3}\ln 2 + \frac{\pi}{3\sqrt{3}}$ (Q10c), $3u_1 = \ln 2 + \frac{\pi}{\sqrt{3}}$ :
$$\boxed{\sum_{n=1}^{+\infty} \frac{u_n}{n} = 2\ln 2 + \frac{\pi}{\sqrt{3}} - 3\ell}$$

### Q14
#### Solution
a) Pour $n \in \mathbb{N}^*$, la fonction $t \mapsto \frac{1}{(1+t^3)^n}$ est continue et positive sur $[0, +\infty[$. Au voisinage de $+\infty$, $\frac{1}{(1+t^3)^n} \sim \frac{1}{t^{3n}}$ avec $3n \ge 3 > 1$ : l'intégrale de Riemann converge en $+\infty$. Donc
$$\boxed{\text{La suite } (v_n)_{n\ge 1} \text{ est bien définie}}$$

b) Une primitive de $\frac{1}{1+t^3}$ se lit sur la décomposition de Q10a et la dérivée de Q10b :
$$F(t) = \frac{1}{3}\ln(1+t) - \frac{1}{6}\ln(t^2-t+1) + \frac{1}{\sqrt{3}}\arctan\frac{2t-1}{\sqrt{3}}$$
On regroupe les logarithmes avant de passer à la limite quand $t\to+\infty$.
$$
\frac{1}{3}\ln(1+t)-\frac{1}{6}\ln(t^2-t+1)
= \frac{1}{6}\ln\left(\frac{(1+t)^2}{t^2-t+1}\right)
\longrightarrow 0.
$$
Par ailleurs, $\arctan\frac{2t-1}{\sqrt{3}} \to \frac{\pi}{2}$. De plus $F(0) = \frac{1}{\sqrt{3}}\arctan\frac{-1}{\sqrt{3}} = -\frac{\pi}{6\sqrt{3}}$. Donc
$$v_1 = \frac{1}{\sqrt{3}}\cdot\frac{\pi}{2} + \frac{\pi}{6\sqrt{3}} = \frac{2\pi}{3\sqrt{3}}$$
$$\boxed{v_1 = \frac{2\pi}{3\sqrt{3}} = \frac{2\pi\sqrt{3}}{9}}$$

c) On a $v_n = u_n + \int_1^{+\infty} \frac{\mathrm{d}t}{(1+t^3)^n} \ge u_n \ge 0$. Comme $\sum u_n$ diverge (Q12c), par comparaison :
$$\boxed{\sum_{n \ge 1} v_n \text{ diverge}}$$

d) Pour $A>0$, l'intégration par parties de Q13a sur $[0,A]$ donne
$$
\int_0^A \frac{\mathrm{d}t}{(1+t^3)^n}
= \frac{A}{(1+A^3)^n}
+ 3n\int_0^A \frac{t^3}{(1+t^3)^{n+1}}\,\mathrm{d}t.
$$
Quand $A\to+\infty$, le terme de bord tend vers zéro car il est équivalent à $A^{1-3n}$. En écrivant $t^3=(1+t^3)-1$, on obtient une différence de deux intégrales convergentes d'après a). Le passage à la limite donne
$$v_n = 3n(v_n-v_{n+1}).$$
Donc $3n\,v_{n+1} = (3n-1)v_n$ :
$$\boxed{\forall n \in \mathbb{N}^*, \quad v_{n+1} = \frac{3n-1}{3n}\,v_n}$$

e) Par récurrence (produit télescopique), pour $n \in \mathbb{N} \setminus \{0,1\}$ :
$$v_n = v_1 \prod_{k=1}^{n-1} \frac{3k-1}{3k} = \frac{2\pi}{3\sqrt{3}} \cdot \frac{2 \times 5 \times \cdots \times (3n-4)}{3^{n-1}(n-1)!}$$
$$\boxed{\forall n \in \mathbb{N}\setminus\{0,1\}, \quad v_n = \frac{2 \times 5 \times \cdots \times (3n-4)}{3^n\,(n-1)!} \cdot \frac{2\pi}{\sqrt{3}}}$$

## Exercice 3 — Loi géométrique, maximum de $N$ variables et espérance de $Y$

### Q15
#### Solution
a) Sachant que la machine 1 est encore en service au début d'un jour, elle a une probabilité $p$ de tomber en panne ce jour-là et $q=1-p$ de rester en service. Pour que $X_1=k$, elle doit fonctionner les $k-1$ premiers jours puis tomber en panne le jour $k$. Par la formule des probabilités composées, chaque entier $k\ge 1$ est donc possible et
$$\boxed{X_1(\Omega) = \mathbb{N}^*, \qquad P(X_1 = k) = q^{k-1}p \ \text{pour } k \in \mathbb{N}^*}$$
C'est la loi géométrique $\mathcal{G}(p)$, d'espérance :
$$\boxed{E(X_1) = \frac{1}{p}}$$

b) Pour $k \in \mathbb{N}$ :
$$P(X_1 > k) = \sum_{j=k+1}^{+\infty} q^{j-1}p = p\,\frac{q^k}{1-q} = q^k$$
Donc
$$P_{X_1 > n}(X_1 > k+n) = \frac{P(X_1 > k+n)}{P(X_1 > n)} = \frac{q^{k+n}}{q^n} = q^k = P(X_1 > k)$$
$$\boxed{\forall k, n \in \mathbb{N}, \quad P_{X_1>n}(X_1 > k+n) = P(X_1 > k)}$$
**Interprétation** : sachant que la machine a déjà fonctionné $n$ jours, la probabilité qu'elle fonctionne encore $k$ jours est la même que si elle venait de commencer : la loi géométrique est **sans mémoire**.

### Q16
#### Solution
a) $Y = \max(X_1,\dots,X_N)$ est le numéro du jour où tombe en panne la **dernière** machine, c'est-à-dire la plus robuste. Il prend des valeurs entières strictement positives. Pour tout $k\ge 1$ entier, la probabilité que les $N$ machines tombent toutes en panne au jour $k$ vaut $(q^{k-1}p)^N>0$ par indépendance. Ainsi
$$\boxed{Y(\Omega) = \mathbb{N}^*}$$

b) Le maximum est inférieur ou égal à $k$ si et seulement si chaque $X_i$ est inférieur ou égal à $k$. Ainsi
$$(Y \le k) = \bigcap_{i=1}^{N} (X_i \le k)$$
Par indépendance des $X_i$ et comme $P(X_i \le k) = 1 - P(X_i > k) = 1 - q^k$ (Q15b) :
$$\boxed{P(Y \le k) = \prod_{i=1}^N (1-q^k) = (1-q^k)^N}$$

c) Pour $k \in \mathbb{N}$, l'événement $\{Y \le k\}$ est la réunion disjointe $\{Y \le k-1\} \sqcup \{Y = k\}$, donc
$$\boxed{P(Y \le k-1) + P(Y = k) = P(Y \le k)}$$

d) Pour $k \in Y(\Omega) = \mathbb{N}^*$ :
$$\boxed{P(Y = k) = P(Y \le k) - P(Y \le k-1) = (1-q^k)^N - (1-q^{k-1})^N}$$

### Q17
#### Solution
a) Pour $N$ fixé, la formule du binôme donne $(1+x)^N - 1 = Nx + o(x) \sim Nx$ quand $x \to 0$. Avec $x = -q^n \to 0$ quand $n \to +\infty$ :
$$(1-q^n)^N - 1 \sim -N q^n$$
$$\boxed{u_n = 1 - (1-q^n)^N \sim N q^n \quad (n \to +\infty)}$$

b) Comme $0<q<1$, la série géométrique $\sum_{n\ge 0} Nq^n$ converge. D'après a), $u_n$ est positif et équivalent à $Nq^n$. Par comparaison des séries à termes positifs,
$$\boxed{\sum_{n \ge 0} u_n \text{ converge}}$$

c) Pour $N = 2$ : $u_n = 1 - (1-q^n)^2 = 2q^n - q^{2n}$, donc
$$E(Y) = \sum_{n=0}^{+\infty} u_n = 2\sum_{n=0}^{+\infty} q^n - \sum_{n=0}^{+\infty} q^{2n} = \frac{2}{1-q} - \frac{1}{1-q^2}$$
Avec $1-q = p$ et $1-q^2 = (1-q)(1+q) = p(2-p)$ :
$$\boxed{E(Y) = \frac{2}{p} - \frac{1}{p(2-p)} = \frac{3-2p}{p(2-p)}}$$

### Q18
#### Solution
a) Quand $x \to +\infty$, $q^x = e^{x\ln q} \to 0$ (car $\ln q < 0$), et $(1-q^x)^N = 1 - Nq^x + o(q^x)$, donc
$$\boxed{f(x) \sim N q^x = N e^{x \ln q} \quad (x \to +\infty)}$$
Comme $\ln q < 0$, $\int_0^{+\infty} e^{x\ln q}\,\mathrm{d}x$ converge ; par équivalence de fonctions positives :
$$\boxed{\int_0^{+\infty} f(x)\,\mathrm{d}x \text{ converge}}$$

b) i) Avec $y = 1 - q^x$, la formule $1 - y^N = (1-y)\sum_{k=0}^{N-1} y^k$ donne :
$$\boxed{\forall x \in \,]0,+\infty[, \quad f(x) = \sum_{k=0}^{N-1} q^x (1-q^x)^k}$$

ii) La fonction $x\mapsto q^x$ est de classe $\mathcal{C}^1$ et strictement décroissante sur $[0,+\infty[$.

On pose $t=q^x$, d'où $\mathrm{d}x = \frac{\mathrm{d}t}{t \ln q}$, avec $x = 0 \Leftrightarrow t = 1$ et $x \to +\infty \Leftrightarrow t \to 0$. Ainsi
$$\int_0^{+\infty} q^x(1-q^x)^k\,\mathrm{d}x = \frac{1}{\ln q}\int_1^0 (1-t)^k\,\mathrm{d}t = -\frac{1}{(k+1)\ln q}$$
En sommant :
$$\int_0^{+\infty} f(x)\,\mathrm{d}x = -\frac{1}{\ln q}\sum_{k=0}^{N-1}\frac{1}{k+1}$$
$$\boxed{\int_0^{+\infty} f(x)\,\mathrm{d}x = -\frac{1}{\ln q}\sum_{k=1}^{N}\frac{1}{k}}$$

c) i) Pour $x>0$, on obtient
$$f'(x) = -N(1-q^x)^{N-1}\cdot(-q^x \ln q) = N \ln q \cdot q^x (1-q^x)^{N-1} \le 0$$
car $\ln q < 0$. La continuité de $f$ en $0$ étend cette décroissance à tout l'intervalle. Ainsi
$$\boxed{f \text{ est décroissante sur } \mathbb{R}_+}$$

ii) $f$ décroissante donne, pour $x \in [n, n+1]$ : $f(n+1) \le f(x) \le f(n)$, et en intégrant sur $[n, n+1]$ (avec $f(n) = u_n$) :
$$\boxed{\forall n \in \mathbb{N}, \quad u_{n+1} \le \int_n^{n+1} f(x)\,\mathrm{d}x \le u_n}$$

iii) Fixons le nombre $N$ de machines et soit $M\ge 1$ un entier. En sommant l'inégalité de droite de ii) pour $n$ de $0$ à $M$, on obtient
$$\int_0^{M+1} f(x)\,\mathrm{d}x \le \sum_{n=0}^{M} u_n.$$
Pour l'autre borne, on somme l'inégalité de gauche pour $n$ de $0$ à $M-1$ et on utilise $u_0=1$. Il vient
$$\sum_{n=0}^{M} u_n = 1+\sum_{n=0}^{M-1} u_{n+1} \le 1+\int_0^{M} f(x)\,\mathrm{d}x.$$
En particulier, pour $M=N$, on retrouve l'encadrement demandé
$$\boxed{\forall N \in \mathbb{N}^*, \quad \int_0^{N+1} f(x)\,\mathrm{d}x \le \sum_{n=0}^{N} u_n \le \int_0^{N} f(x)\,\mathrm{d}x + 1}$$

iv) Toujours à $N$ fixé, on fait tendre $M$ vers $+\infty$ dans les deux inégalités de iii). La série converge d'après Q17b et l'intégrale converge d'après Q18a. La formule admise pour $E(Y)$ donne alors
$$\int_0^{+\infty} f(x)\,\mathrm{d}x \le E(Y) = \sum_{n=0}^{+\infty} u_n \le 1 + \int_0^{+\infty} f(x)\,\mathrm{d}x$$
Avec Q18b ii) :
$$\boxed{-\frac{1}{\ln q}\sum_{k=1}^{N}\frac{1}{k} \le E(Y) \le 1 - \frac{1}{\ln q}\sum_{k=1}^{N}\frac{1}{k}}$$

### Q19
#### Solution
On admet $H_N = \sum_{k=1}^N \frac{1}{k} \sim \ln N$. Pour $N\ge 2$, on divise l'encadrement de Q18c iv) par $\ln N>0$.
$$
\frac{H_N}{(-\ln q)\ln N}
\le \frac{E(Y)}{\ln N}
\le \frac{H_N}{(-\ln q)\ln N}+\frac{1}{\ln N}.
$$
Les deux bornes tendent vers $\frac{1}{-\ln q}$ à $p$ fixé. Par encadrement, et puisque $-\ln q=\ln(1/q)>0$,
$$\boxed{E(Y) \sim \frac{\ln N}{\ln(1/q)} = \log_{1/q} N \quad (N \to +\infty)}$$
**Interprétation** — À probabilité de panne $p$ fixée, le délai moyen jusqu'à la panne de la dernière machine croît **logarithmiquement** avec le nombre de machines. Comme $\ln(2N)/\ln N \to 1$, le gain relatif sur ce délai moyen lorsqu'on double l'effectif tend vers zéro.

## Bilan

- **Exercice 1** : stabilité d'un endomorphisme par les degrés ; matrice dans la base canonique (colonne $j$ = coordonnées de $f(X^j)$) ; matrice triangulaire → déterminant et spectre ; trois valeurs propres distinctes en dimension 3 → diagonalisabilité ; produit scalaire $\int_0^1 PQ$ (intégrale nulle d'une fonction continue positive → fonction nulle) ; base orthogonale des polynômes de Legendre translatés $L_0, L_1, L_2$ ; projection orthogonale dans une base orthogonale (coefficients $\frac{\langle P, L_i\rangle}{\langle L_i, L_i\rangle}$) ; distance = norme de la composante orthogonale, ici $\frac{1}{6}\|L_2\| = \frac{1}{6\sqrt{5}}$.
- **Exercice 2** : décomposition en éléments simples de $\frac{1}{1+t^3}$ avec la dérivée de $\arctan\frac{2t-1}{\sqrt{3}}$ ; minoration $t^3 \le t$ sur $[0,1]$ ; comparaison série/intégrale ; intégration par parties avec l'astuce $t^3 = (1+t^3)-1$ donnant la relation télescopante $u_n = 2^{-n} + 3n(u_n - u_{n+1})$ ; série entière de $\ln(1-x)$ en $x = 1/2$ ; convergence en $+\infty$ par Riemann ($3n > 1$) ; produit télescopique pour $v_n$.
- **Exercice 3** : loi géométrique $\mathcal{G}(p)$, $P(X_1 > k) = q^k$, propriété d'absence de mémoire ; loi du maximum : $P(Y \le k) = (1-q^k)^N$ ; en Q17, on admet $E(Y) = \sum_{n\ge0} P(Y > n)$ ; équivalent $(1+x)^N - 1 \sim Nx$ ; encadrement intégral d'une fonction décroissante ; équivalent final $E(Y) \sim \frac{\ln N}{\ln(1/q)}$.
- **Questions classiques transposables** : Q2–Q4 (matrice d'un endomorphisme de polynômes), Q7–Q8 (diagonalisation explicite en dimension 3), Q9 (Legendre translatés, projection, distance), Q10–Q13 (élément simple + IPP télescopante sur une suite intégrale), Q14 (relation de récurrence sur $v_n$, type Wallis), Q15–Q16 (géométrique, max, absence de mémoire), Q18–Q19 (encadrement intégral et équivalent logarithmique).
