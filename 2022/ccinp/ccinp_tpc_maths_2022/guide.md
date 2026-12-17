# CCINP TPC — Maths 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6ea1a8efd49214ee394eb78322af9d3ed3588063#diff-25d881cab98d4f0328091e05372892db5e213c40da8e9df740d0d9e2a5a1267b) |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière TPC, session 2022 — durée 4 h, **calculatrices autorisées**. Le sujet comporte **trois exercices indépendants**, soit **19 questions** (Q1 à Q19). C'est un sujet très « classique » dans sa forme : un exercice d'algèbre linéaire/réduction avec produit scalaire, un exercice d'analyse sur une suite définie par une intégrale, et un exercice de probabilités discrètes.

- **Exercice 1** (Q1–Q9) : dans $E = \mathbb{R}_n[X]$, l'endomorphisme $f(P) = (X - X^2)P'' + (1 - 2X)P'$ (stabilité, matrice, spectre), le produit scalaire $\varphi(P,Q) = \int_0^1 P(x)Q(x)\,\mathrm{d}x$, puis le cas $n = 2$ : diagonalisation de $f$, base orthogonale des polynômes $L_0 = 1$, $L_1 = 1-2X$, $L_2 = 1-6X+6X^2$ (polynômes de Legendre translatés sur $[0,1]$), projection orthogonale sur $\mathbb{R}_1[X]$ et distance de $X^2$ à ce plan ;
- **Exercice 2** (Q10–Q14) : la suite $u_n = \int_0^1 \frac{\mathrm{d}t}{(1+t^3)^n}$ — décomposition en éléments simples de $\frac{1}{1+t^3}$, calcul de $u_1$, monotonie et convergence ; puis les séries $\sum u_n$ (divergence, par minoration) et $\sum \frac{u_n}{n}$ (convergence et somme exacte, par intégration par parties télescopante) ; enfin $v_n = \int_0^{+\infty} \frac{\mathrm{d}t}{(1+t^3)^n}$ : relation de récurrence $v_{n+1} = \frac{3n-1}{3n}v_n$ et formule explicite ;
- **Exercice 3** (Q15–Q19) : $N$ machines identiques, probabilité $p \in \,]0,1[$ de panne chaque jour, indépendantes ; loi géométrique $\mathcal{G}(p)$ et absence de mémoire, loi du maximum $Y = \max(X_1,\dots,X_N)$, espérance $E(Y) = \sum_{n\ge0} u_n$ avec $u_n = 1-(1-q^n)^N$, encadrement par une intégrale et équivalent $E(Y) \sim \frac{\ln N}{\ln(1/q)}$. L'énoncé précise que **Q17–Q19 se traitent sans Q15–Q16**.

**Notions mobilisées** : réduction des endomorphismes et calcul matriciel, produits scalaires et projections orthogonales (polynômes orthogonaux), intégration (éléments simples, intégration par parties, théorème de Riemann), séries numériques et séries entières, probabilités discrètes (loi géométrique, indépendance, espérance via $\sum P(X>n)$).

**Difficulté et gestion du temps** : 4 h pour 19 questions, soit environ 12 minutes par question en moyenne. Les questions à ne pas manquer car elles rapportent vite : Q2, Q4, Q5, Q6, Q8, Q9a–c, Q10, Q11, Q12b, Q13c, Q14d, Q15, Q16b, Q17a–c, Q19. Les questions les plus délicates sont Q9d–e (calculs d'intégrales soignés), Q13a (astuce d'IPP) et Q18 (encadrement intégral). **Gestion du temps** : commencer par l'exercice 2 (calculatoire mais guidé) ou l'exercice 1 (Q1–Q8 très mécaniques), garder l'exercice 3 pour la fin mais ne pas le négliger — Q17–Q19 sont indépendants de Q15–Q16.

## Exercice 1 — Endomorphisme de $\mathbb{R}_n[X]$ et produit scalaire $\varphi$

Les questions Q1 et Q2 étudient l'endomorphisme $f$, puis Q3 introduit le produit scalaire $\varphi$. En dimension 3, on diagonalise $f$ (Q4–Q8) avant de vérifier l'orthogonalité de la base propre et de calculer une projection et une distance (Q9).

**Rappels de cours** : si $P \in \mathbb{R}_n[X]$, alors $\deg P' \le n-1$ et $\deg P'' \le n-2$ ; la colonne $j$ de la matrice d'un endomorphisme dans une base $(e_j)$ est formée des coordonnées de $f(e_j)$ ; une matrice triangulaire a pour déterminant le produit des termes diagonaux et pour valeurs propres ses termes diagonaux ; un endomorphisme d'un espace de dimension $d$ admettant $d$ valeurs propres distinctes est diagonalisable ; un produit scalaire est une forme bilinéaire symétrique définie positive ; dans une base orthogonale $(e_i)$, la projection orthogonale de $x$ sur $\mathrm{Vect}(e_0,\dots,e_p)$ est $\sum_{i\le p} \frac{\langle x, e_i\rangle}{\langle e_i, e_i\rangle} e_i$, et la distance à ce sous-espace est la norme de la composante restante.

**Partie I — Questions préliminaires.**

### Q1
> [!INDICATION]
> Pour montrer que $f$ est un endomorphisme de $E = \mathbb{R}_n[X]$, il suffit de vérifier que $f(P)$ reste dans $E$ quand $P \in E$, et que $f$ est linéaire. Le point clé est le degré de chaque terme de $f(P)$.

> [!INDICATION]
> Majorer $\deg((X-X^2)P'')$ et $\deg((1-2X)P')$ en fonction de $\deg P \le n$ : le produit par un polynôme de degré 2 (resp. 1) augmente le degré d'au plus 2 (resp. 1).

#### Solution
Soit $P \in E$, c'est-à-dire $\deg P \le n$. Alors $\deg P' \le n-1$ et $\deg P'' \le n-2$, donc
$$\deg\big((X-X^2)P''\big) \le 2 + (n-2) = n$$
$$\deg\big((1-2X)P'\big) \le 1 + (n-1) = n$$
(avec la convention $\deg 0 = -\infty$). Ainsi $f(P) \in E$. La linéarité de $f$ résulte de la linéarité de la dérivation et de la multiplication par un polynôme fixe. Conclusion :
$$\boxed{f \in \mathcal{L}(E) \text{ : } f \text{ est un endomorphisme de } E}$$

> [!METHODE]
> Pour montrer qu'une application sur un espace de polynômes borné en degré est un endomorphisme : vérifier la stabilité (degré) et la linéarité, toujours vraie ici car $f$ ne fait intervenir que dérivations et multiplications par des polynômes fixes.

### Q2
> [!INDICATION]
> Calculer d'abord $f(1)$ et $f(X)$ à la main, puis $f(X^k)$ pour $k \ge 2$ en développant $(X-X^2)k(k-1)X^{k-2} + (1-2X)kX^{k-1}$.

> [!INDICATION]
> Regrouper les puissances de $X$ : on doit trouver une combinaison de $X^{k-1}$ et $X^k$ uniquement. La matrice s'en déduit colonne par colonne.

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

> [!PIEGE]
> La matrice est bidiagonale supérieure. Le coefficient $j^2$ est en position $(j-1,j)$, juste au-dessus de la diagonale. Ne pas confondre ligne et colonne.

### Q3
> [!INDICATION]
> Pour a), distinguer les propriétés de la forme en ses deux arguments et les conditions portant sur $\varphi(P,P)$.

> [!INDICATION]
> Pour b), exploiter les propriétés de l'intégrale et du produit dans $\mathbb{R}$. Si l'intégrale de $P^2$ est nulle, que permet de conclure la continuité de $P^2$ sur $[0,1]$ ?

#### Solution
a) **Définition** : un produit scalaire sur $E$ est une application $\varphi : E \times E \to \mathbb{R}$ **bilinéaire**, **symétrique**, et **définie positive** ($\varphi(P,P) \ge 0$, avec $\varphi(P,P) = 0 \Leftrightarrow P = 0$).

b) La bilinéarité et la symétrie de $\varphi$ viennent de la linéarité de l'intégrale et de la commutativité du produit. De plus :
$$\varphi(P,P) = \int_0^1 P(x)^2\,\mathrm{d}x \ge 0$$
Si $\varphi(P,P) = 0$, alors $P^2$ est continue, positive et d'intégrale nulle sur $[0,1]$, donc $P^2 \equiv 0$ sur $[0,1]$ ; le polynôme $P$ admet une infinité de racines dans $[0,1]$, donc $P = 0$ (un polynôme non nul n'a qu'un nombre fini de racines). Ainsi :
$$\boxed{\varphi \text{ est un produit scalaire sur } E}$$

> [!METHODE]
> Une fonction continue et positive sur $[a,b]$ avec $a<b$ est identiquement nulle si son intégrale est nulle. Pour un produit scalaire du type $\int_a^b P(x)Q(x)\,\mathrm{d}x$, on applique ce résultat à $P^2$. Le polynôme $P$ a alors une infinité de racines, donc il est nul.

**Partie II — Étude du cas $n = 2$.**

### Q4
> [!INDICATION]
> C'est un cas particulier de la matrice de Q2 : poser $n = 2$.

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
> [!INDICATION]
> Pour la bijectivité d'un endomorphisme en dimension finie, penser au déterminant (ou au rang, ou au spectre). Ici la matrice est triangulaire.

#### Solution
$A_2$ est triangulaire supérieure, donc
$$\det A_2 = 0 \times (-2) \times (-6) = 0$$
$A_2$ n'est pas inversible, donc :
$$\boxed{f \text{ n'est pas bijectif}}$$

### Q6
> [!INDICATION]
> Les valeurs propres d'une matrice triangulaire sont ses coefficients diagonaux. Ensuite, compter les valeurs propres distinctes et comparer à la dimension.

#### Solution
Les valeurs propres d'une matrice triangulaire sont ses coefficients diagonaux.
$$\boxed{\mathrm{Sp}(f) = \{0, -2, -6\}}$$
Oui : $f$ admet **trois valeurs propres distinctes** dans un espace de dimension 3, son polynôme caractéristique est scindé à racines simples, donc on peut conclure dès ce stade que :
$$\boxed{f \text{ est diagonalisable}}$$

> [!METHODE]
> Règle générale : $d$ valeurs propres distinctes en dimension $d$ → diagonalisable (les sous-espaces propres sont en somme directe et leurs dimensions sommées atteignent $d$).

### Q7
> [!INDICATION]
> Écrire $P = a + bX + cX^2$, calculer $f(P)$ avec la formule de Q2 (ou directement), et résoudre $f(P) = \lambda P$ pour chaque valeur propre $\lambda$. L'énoncé impose le terme constant égal à 1 pour fixer le vecteur de chaque base.

#### Solution
Soit $P = a + bX + cX^2 \in E$. Alors
$$f(P) = (X-X^2)\cdot 2c + (1-2X)(b+2cX) = b + (4c-2b)X - 6cX^2$$
On résout $f(P) = \lambda P$, soit le système $b = \lambda a$, $4c-2b = \lambda b$, $-6c = \lambda c$.

- Pour $\lambda = 0$ : $b = 0$ et $4c = 0$, donc $c = 0$ et $P = a\cdot 1$. Base de $E_0$ (terme constant 1) : $(1)$.
- Pour $\lambda = -2$ : $b = -2a$ et $4c - 2b = -2b$ donne $c = 0$. Base de $E_{-2}$ : $(1-2X)$.
- Pour $\lambda = -6$ : $b = -6a$ et $4c - 2b = -6b$ donne $4c = -4b$, donc $c = -b = 6a$. Base de $E_{-6}$ : $(1-6X+6X^2)$.

$$\boxed{E_0 = \mathrm{Vect}(1), \quad E_{-2} = \mathrm{Vect}(1-2X), \quad E_{-6} = \mathrm{Vect}(1-6X+6X^2)}$$

> [!PIEGE]
> On peut aussi résoudre $(A_2 - \lambda I_3)X = 0$ avec des inconnues $(a,b,c)$ — c'est équivalent. Ne pas oublier que le vecteur propre cherché doit avoir son terme constant égal à 1 (normalisation imposée par l'énoncé).

### Q8
> [!INDICATION]
> $\alpha, \beta, \gamma$ sont les trois valeurs propres ordonnées dans l'ordre décroissant. $P$ est la matrice de passage dont les colonnes sont les vecteurs propres de Q7, dans le même ordre.

> [!INDICATION]
> Pour $P^{-1}$ : la matrice est triangulaire supérieure ; procéder par coefficients inconnus et produit égal à $I_3$, ou par pivot de Gauss.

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

> [!METHODE]
> Diagonalisation explicite : $A = P D P^{-1}$ avec $D$ diagonale des valeurs propres (dans l'ordre des colonnes de $P$) et $P$ = matrice des vecteurs propres. Toujours vérifier $\det P \ne 0$.

### Q9
> [!INDICATION]
> Pour a), calculer les trois intégrales $\int_0^1 L_i L_j$ pour $i<j$. Une famille de trois vecteurs non nuls deux à deux orthogonaux est libre, donc c'est une base en dimension 3.

> [!INDICATION]
> Pour b), $\|L_i\|^2 = \varphi(L_i,L_i) = \int_0^1 L_i(x)^2\,\mathrm{d}x$. Pour c), normaliser $L_0$ et $L_1$ (ils engendrent $\mathbb{R}_1[X]$).

> [!INDICATION]
> Pour d), calculer explicitement $\langle X^2,L_0\rangle$ et $\langle X^2,L_1\rangle$ en tenant compte des normes de $L_0$ et $L_1$ dans la formule de projection. Pour e), reconnaître en $P_2-\Pi_1(P_2)$ un multiple de $L_2$, puis calculer $\|L_2\|^2$.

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

> [!METHODE]
> Méthode générale : distance d'un vecteur à un sous-espace en dimension finie muni d'un produit scalaire = norme de la composante orthogonale, obtenue en retranchant la projection orthogonale (coefficients de « Fourier » $\frac{\langle x, e_i\rangle}{\langle e_i,e_i\rangle}$ dans une base orthogonale). Ici $X^2 - \Pi_1(X^2) = \frac{1}{6}L_2$ se lit directement sur la décomposition de $X^2$ dans la base $L$.

> [!PIEGE]
> Ne pas oublier le carré dans la norme : on calcule d'abord $d^2 = \frac{1}{36}\|L_2\|^2 = \frac{1}{180}$, puis $d = \frac{1}{6\sqrt{5}}$.

## Exercice 2 — Suites et séries d'intégrales $u_n = \int_0^1 \frac{\mathrm{d}t}{(1+t^3)^n}$

La décomposition de $\frac{1}{1+t^3}$ en éléments simples (Q10) sert à calculer $u_1$ et $v_1$ (Q14b). La minoration de $u_n$ en Q12 repose sur la comparaison de $t^3$ et $t$ sur $[0,1]$. L'intégration par parties et l'identité $t^3 = (1+t^3) - 1$ conduisent à une somme télescopique en Q13 et à une relation de récurrence en Q14.

**Rappels de cours** : $1+t^3 = (1+t)(t^2-t+1)$ ; dérivée de $\arctan u$ ; pour $t \in [0,1]$, $t^3 \le t$ ; calcul de $\int_0^1 \frac{\mathrm{d}t}{(1+t)^n}$ ; série de Riemann $\sum 1/n^\alpha$ ; série entière $\ln(1-x) = -\sum_{n\ge1} x^n/n$ pour $|x| < 1$ ; intégration par parties $\int u\,\mathrm{d}v = [uv] - \int v\,\mathrm{d}u$ ; convergence d'intégrale en $+\infty$ par équivalent $t^{-3n}$ (Riemann, $3n > 1$) ; comparaison série/intégrale pour une fonction décroissante positive.

### Q10
> [!INDICATION]
> Factoriser $1+t^3$ en $(1+t)(t^2-t+1)$, poser la décomposition demandée, et identifier les coefficients du polynôme $1 = a(t^2-t+1) + (b(2t-1)+c)(1+t)$.

> [!INDICATION]
> Pour b), dériver $\Phi(t) = \arctan\frac{2t-1}{\sqrt{3}}$ avec la formule $(\arctan u)' = \frac{u'}{1+u^2}$. En déduire quel multiple de $\Phi$ est une primitive de $\frac{1}{t^2-t+1}$ pour c).

> [!INDICATION]
> Pour c), intégrer terme à terme la décomposition de a) ; dans la partie $\frac{2-t}{t^2-t+1}$, écrire $2-t = -\frac{1}{2}(2t-1) + \frac{3}{2}$ pour faire apparaître la dérivée de $t^2-t+1$ et $\Phi'$.

#### Solution
a) On a $1+t^3 = (1+t)(t^2-t+1)$ et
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

> [!METHODE]
> Décomposition en éléments simples de $\frac{1}{1+t^3}$ : racine évidente $-1$, facteur $1+t$ ; reste quadratique $t^2-t+1$ de discriminant $-3 < 0$, d'où la primitive en $\ln$ et $\arctan$ (forme canonique $t^2-t+1 = (t-\frac{1}{2})^2 + \frac{3}{4}$).

### Q11
> [!INDICATION]
> Pour a), encadrer $\frac{1}{(1+t^3)^n}$ sur $[0,1]$ (on a $1 \le 1+t^3 \le 2$), puis intégrer.

> [!INDICATION]
> Pour b), comparer $\frac{1}{(1+t^3)^{n+1}}$ et $\frac{1}{(1+t^3)^n}$ terme à terme sur $[0,1]$, puis intégrer. Pour c), appliquer le théorème de convergence des suites monotones bornées.

#### Solution
a) Pour $t \in [0,1]$, on a $1 + t^3 \ge 1$, donc $0 < \frac{1}{(1+t^3)^n} \le 1$, et par intégration sur $[0,1]$ :
$$\boxed{\forall n \in \mathbb{N}^*, \quad 0 \le u_n \le 1}$$

b) Pour $t \in [0,1]$, $\frac{1}{1+t^3} \le 1$, donc
$$\frac{1}{(1+t^3)^{n+1}} = \frac{1}{(1+t^3)^n}\cdot\frac{1}{1+t^3} \le \frac{1}{(1+t^3)^n}$$
Par intégration, $u_{n+1} \le u_n$ : la suite $(u_n)$ est **décroissante**.

c) La suite $(u_n)$ est décroissante et minorée par 0, donc elle converge vers une limite $\ell \in \mathbb{R}$, et même $\ell \in [0,1]$ d'après a) :
$$\boxed{(u_n) \text{ converge vers } \ell \in [0,1]}$$

> [!METHODE]
> Pour une suite définie par une intégrale, encadrer l'intégrande pour obtenir des bornes sur $u_n$. Pour étudier la monotonie, comparer les intégrandes aux rangs $n$ et $n+1$ sur tout le segment.

### Q12
> [!INDICATION]
> Pour a), comparer $1+t$ et $1+t^3$ sur $[0,1]$ (qui est le plus grand ?) et en déduire l'inégalité entre les inverses, puis entre les puissances $n$-ièmes.

> [!INDICATION]
> Pour b), calculer exactement $\int_0^1 \frac{\mathrm{d}t}{(1+t)^n}$ pour $n \ge 2$ (primitive $(1+t)^{1-n}/(1-n)$) et donner un équivalent. Pour c), intégrer l'inégalité de a) et comparer $u_n$ à $\frac{1}{n}$ : conclure par comparaison avec la série harmonique.

#### Solution
a) Sur $[0,1]$, on a $t^3 \le t$, donc $0 < 1+t^3 \le 1+t$. Comme $x \mapsto x^{-n}$ est décroissante sur $]0,+\infty[$ pour $n \ge 1$, on obtient
$$\boxed{\forall n \in \mathbb{N}^*, \ \forall t \in [0,1], \quad \frac{1}{(1+t)^n} \le \frac{1}{(1+t^3)^n}}$$

b) Pour $n \ge 2$ :
$$\int_0^1 \frac{\mathrm{d}t}{(1+t)^n} = \left[\frac{(1+t)^{1-n}}{1-n}\right]_0^1 = \frac{1 - 2^{1-n}}{n-1}$$
Comme $2^{1-n} \to 0$ et $\frac{1}{n-1} \sim \frac{1}{n}$ quand $n \to +\infty$ :
$$\boxed{\int_0^1 \frac{\mathrm{d}t}{(1+t)^n} \sim \frac{1}{n} \quad (n \to +\infty)}$$

c) En intégrant l'inégalité de a) : $u_n \ge \int_0^1 \frac{\mathrm{d}t}{(1+t)^n} \sim \frac{1}{n}$. Il existe donc $c > 0$ tel que $u_n \ge \frac{c}{n}$ au voisinage de $+\infty$. Par comparaison à la série harmonique (termes positifs), la série $\sum u_n$ **diverge** :
$$\boxed{\sum_{n \ge 1} u_n = +\infty}$$

> [!PIEGE]
> Le sens de l'inégalité de a) est facile à inverser par erreur : sur $[0,1]$, $t^3 \le t$, donc $1+t^3 \le 1+t$, donc l'inverse de $1+t^3$ est le **plus grand**.

### Q13
> [!INDICATION]
> Pour a), faire une intégration par parties dans $u_n = \int_0^1 (1+t^3)^{-n}\,\mathrm{d}t$ en dérivant $(1+t^3)^{-n}$ et en intégrant $1$ (primitive $t$). Évaluer le terme de bord. Puis écrire $t^3 = (1+t^3) - 1$ dans l'intégrale restante pour faire apparaître $u_n$ et $u_{n+1}$.

> [!INDICATION]
> Pour b), à quelle valeur de $x$ faut-il évaluer la série entière de $\ln(1-x)$ pour faire apparaître $\frac{1}{n\,2^n}$ ? Vérifier que cette valeur appartient à l'intervalle de convergence.

> [!INDICATION]
> Pour c), diviser la relation de a) par $n$, sommer de 1 à $N$ : le terme $u_n - u_{n+1}$ télescope, et il reste $\sum \frac{1}{n 2^n}$ (somme connue) plus $3(u_1 - u_{N+1})$ ; conclure avec Q11c et Q10c.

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

> [!METHODE]
> Après l'intégration par parties, écrire $t^3 = (1+t^3) - 1$ fait apparaître deux intégrales de rangs consécutifs. En Q13, on somme les différences $u_n-u_{n+1}$ par télescopage. En Q14, on isole $v_{n+1}$ pour obtenir une relation de récurrence.

### Q14
> [!INDICATION]
> Pour a), justifier la convergence en $+\infty$ par un équivalent ($t^{-3n}$, Riemann car $3n \ge 3 > 1$). Pour b), reprendre la primitive de Q10 (élément simple + $\Phi$) et évaluer entre 0 et $+\infty$ : les logarithmes se compensent à l'infini, il reste des arctangentes.

> [!INDICATION]
> Pour c), comparer les domaines d'intégration de $u_n$ et $v_n$ en tenant compte du signe de l'intégrande, puis utiliser Q12c.

> [!INDICATION]
> Pour d), reprendre l'intégration par parties de Q13a sur $[0,A]$ et étudier le terme de bord quand $A$ tend vers $+\infty$. Pour e), itérer la relation de récurrence et utiliser $v_1$.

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

> [!METHODE]
> Formule de récurrence sur une suite intégrale $v_n = \int_0^{+\infty} \frac{\mathrm{d}t}{(1+t^3)^n}$ : IPP en dérivant $(1+t^3)^{-n}$, astuce $t^3 = (1+t^3)-1$, puis produit télescopique. Le résultat est un analogue des intégrales de Wallis. Vérification : pour $n=2$, la formule redonne $v_2 = \frac{2}{9}\cdot\frac{2\pi}{\sqrt{3}} = \frac{2}{3}v_1$, conforme à d).

## Exercice 3 — Loi géométrique, maximum de $N$ variables et espérance de $Y$

Cet exercice modélise la durée de vie de $N$ machines par des variables géométriques indépendantes. **Rappels de cours** : loi géométrique $\mathcal{G}(p)$ sur $\mathbb{N}^*$ : $P(X=k) = q^{k-1}p$, $P(X > k) = q^k$, $E(X) = 1/p$ ; propriété d'absence de mémoire $P(X > k+n \mid X > n) = P(X > k)$ ; indépendance et probabilité d'une intersection ; pour le maximum $Y$ de cet exercice, l'énoncé admet $E(Y) = \sum_{n \ge 0} P(Y > n)$ ; équivalent $(1+x)^N - 1 \sim Nx$ en 0 ; pour $f$ décroissante positive, $f(n+1) \le \int_n^{n+1} f \le f(n)$ ; $\sum_{k=1}^N 1/k \sim \ln N$.

### Q15
> [!INDICATION]
> Pour a), décrire les événements successifs nécessaires à une première panne au jour $k$. À chaque étape, raisonner sachant que la machine est encore en service. Quel est le premier jour possible de panne ?

> [!INDICATION]
> Pour b), $P(X_1 > k)$ est la somme d'une série géométrique ; pour la probabilité conditionnelle, appliquer la définition $P_A(B) = P(A \cap B)/P(A)$ avec $A = \{X_1 > n\}$ et $B = \{X_1 > k+n\}$ (remarquer $B \subset A$).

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

> [!METHODE]
> Réciproquement, si une variable $X$ à valeurs dans $\mathbb{N}^*$ est sans mémoire et si $q=P(X>1)\in ]0,1[$, alors $P(X>n+1)=qP(X>n)$. Comme $P(X>0)=1$, on retrouve $P(X>n)=q^n$ par récurrence, puis la loi géométrique par différence.

### Q16
> [!INDICATION]
> Pour a), relier le maximum à l'ordre des pannes. Pour b), traduire $Y\le k$ par des conditions sur chacune des machines et utiliser l'indépendance. Pour c), penser à une réunion disjointe. Pour d), isoler $P(Y=k)$ dans l'égalité de c).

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

> [!PIEGE]
> Erreur classique : écrire $P(Y \le k) = \prod P(X_i \le k)$ sans justifier l'indépendance, ou confondre $P(Y = k)$ et $P(X_1 = k)^N$. En notant $F(k)=P(X_1\le k)$, on a ici $P(Y\le k)=F(k)^N$.

### Q17
> [!INDICATION]
> Pour a), repérer le premier terme non nul dans le développement par la formule du binôme, puis poser $x=-q^n$. Pour b), utiliser une comparaison avec une série géométrique. Pour c), développer le carré et sommer séparément les deux termes obtenus.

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

> [!METHODE]
> Pour une variable $Y$ à valeurs dans $\mathbb{N}$ et d'espérance finie, $E(Y) = \sum_{n \ge 0} P(Y > n)$ (formule admise ici, à rapprocher de $E(Y) = \sum_{k \ge 1} k P(Y=k)$). C'est elle qui fait le lien avec $u_n = 1 - P(Y \le n)$.

### Q18
> [!INDICATION]
> Pour a), développer $(1-q^x)^N$ à l'ordre 1 en $q^x \to 0$ pour obtenir $f(x) \sim N q^x$, puis conclure par comparaison avec l'exponentielle $e^{x \ln q}$ ($\ln q < 0$).

> [!INDICATION]
> Pour b) i), utiliser $1 - y^N = (1-y)(1 + y + \cdots + y^{N-1})$ avec $y = 1 - q^x$. Pour ii), changement de variable $t = q^x$ (donc $\mathrm{d}x = \mathrm{d}t/(t\ln q)$, bornes $1 \to 0$), puis sommer en $k$.

> [!INDICATION]
> Pour c), étudier le signe de $f'$ puis encadrer l'intégrale sur $[n,n+1]$ par les valeurs de $f$ aux bornes. Garder le nombre $N$ de machines fixé et introduire un autre entier pour le rang de la somme partielle. Décaler d'une unité la borne de sommation pour l'une des deux inégalités.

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

> [!METHODE]
> Encadrement d'une somme par une intégrale : pour $f$ décroissante positive, $\sum_{n=1}^{N} f(n) \le \int_0^N f \le \sum_{n=0}^{N-1} f(n)$ (les « rectangles » encadrent l'aire). C'est le même mécanisme que la comparaison série/intégrale. Ici $f(n) = u_n$, ce qui relie $E(Y) = \sum u_n$ à $\int_0^{+\infty} f$.

### Q19
> [!INDICATION]
> Dans l'encadrement de Q18c iv), diviser les trois membres par $\ln N$ pour $N\ge 2$. Utiliser l'équivalent admis pour la somme harmonique et traduire le résultat en termes de durée moyenne de fonctionnement.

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

**Méthodes à retenir** :

- **Exercice 1** : stabilité d'un endomorphisme de $\mathbb{R}_n[X]$ par les degrés ; matrice dans la base canonique (colonne $j$ = coordonnées de $f(X^j)$) ; matrice triangulaire → déterminant égal au produit des termes diagonaux (ici nul) et spectre sur la diagonale ; trois valeurs propres distinctes en dimension 3 → diagonalisable, $A = PDP^{-1}$ ; produit scalaire $\int_0^1 PQ$ (intégrale nulle d'une fonction continue positive → fonction nulle, puis infinité de racines) ; base orthogonale des polynômes de Legendre translatés $L_0, L_1, L_2$ sur $[0,1]$ ; projection orthogonale dans une base orthogonale (coefficients $\frac{\langle P, L_i\rangle}{\langle L_i, L_i\rangle}$) ; distance = norme de la composante orthogonale, ici $X^2 - \Pi_1(X^2) = \frac{1}{6}L_2$ et $d = \frac{1}{6\sqrt{5}}$ (Q1–Q9).
- **Exercice 2** : décomposition en éléments simples de $\frac{1}{1+t^3}$ avec la dérivée de $\arctan\frac{2t-1}{\sqrt{3}}$ ; minoration $t^3 \le t$ sur $[0,1]$ ; comparaison série/intégrale et séries de Riemann ; intégration par parties avec l'astuce $t^3 = (1+t^3)-1$ donnant la relation télescopante $u_n = 2^{-n} + 3n(u_n - u_{n+1})$ ; série entière de $\ln(1-x)$ en $x = 1/2$ : $\sum \frac{1}{n2^n} = \ln 2$ ; somme exacte $\sum \frac{u_n}{n} = 2\ln 2 + \frac{\pi}{\sqrt{3}} - 3\ell$ ; en $+\infty$, convergence par $t^{-3n}$ ($3n > 1$), relation $v_{n+1} = \frac{3n-1}{3n}v_n$ et formule explicite de $v_n$ (Q10–Q14).
- **Exercice 3** : loi géométrique $\mathcal{G}(p)$ : $P(X=k) = q^{k-1}p$, $P(X>k) = q^k$, $E(X) = 1/p$, absence de mémoire ; loi du max : $P(Y \le k) = (1-q^k)^N$ par indépendance ; $E(Y) = \sum_{n\ge0} P(Y>n)$ ; équivalent $(1+x)^N - 1 \sim Nx$ ; encadrement intégral d'une fonction décroissante ; $E(Y) \sim \frac{\ln N}{\ln(1/q)}$ (Q15–Q19).

**Pré-requis à revoir** : degrés et dérivées de polynômes, réduction en dimension finie (valeurs/vecteurs propres, matrice de passage), produits scalaires usuels sur les polynômes et projections orthogonales, éléments simples et primitives usuelles ($\ln$, $\arctan$), intégration par parties, séries de Riemann et séries entières, théorèmes de convergence monotone, comparaison série/intégrale, loi géométrique et indépendance, espérance d'une variable discrète infinie.

**Questions classiques transposables à d'autres sujets** : Q2–Q4 (matrice d'un endomorphisme de $\mathbb{R}_n[X]$) ; Q7–Q8 (diagonalisation explicite en dimension 3 avec matrice de passage et son inverse) ; Q9 (polynômes de Legendre translatés, base orthogonale, projection, distance) ; Q10–Q13 (élément simple + IPP télescopante sur une suite intégrale, somme d'une série $\sum u_n/n$) ; Q14 (relation de récurrence et formule explicite, type Wallis) ; Q15–Q16 (loi géométrique, absence de mémoire, loi du maximum de variables indépendantes) ; Q18–Q19 (encadrement d'une somme par une intégrale de fonction décroissante, équivalent logarithmique).
