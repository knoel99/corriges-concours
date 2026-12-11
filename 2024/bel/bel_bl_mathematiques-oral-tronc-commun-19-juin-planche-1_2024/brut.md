# BEL BL — Mathématiques (oral, tronc commun) — 19 juin, planche 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve orale de mathématiques du concours d'entrée à l'ENS Paris, voie B/L (banque BEL), session 2024 — planche 1 du 19 juin 2024. Format : deux exercices indépendants, à présenter tous deux dans l'ordre de son choix (90 minutes de préparation, interrogation d'environ 30 minutes, avec un temps de présentation sans intervention du jury).

- **Exercice 1** : maximum $M_n$ de $n$ variables aléatoires réelles indépendantes, toutes de loi exponentielle de paramètre 1 — fonction de répartition, densité, espérance, puis formule exacte $E[M_n] = \sum_{k=1}^n 1/k$ (nombre harmonique). Notions mobilisées : indépendance, fonction de répartition du maximum, inégalité de Bernoulli, intégration par parties, changement de variable.
- **Exercice 2** : neuf « trocs » entre dix types de fruits, encodés par des vecteurs de $\mathbb{R}^{10}$ — traduction de « troc équilibré » par une orthogonalité, liberté d'une famille de neuf vecteurs, dimension de l'orthogonal et colinéarité de deux vecteurs de prix strictement positifs.

## Exercice 1 — Maximum de variables exponentielles

### Q1
#### Solution
Soit $t \in \mathbb{R}$. Par définition du maximum, puis par indépendance des $X_i$ :

$$
F_n(t) = P(M_n \leq t) = P(X_1 \leq t, \ldots, X_n \leq t) = \prod_{i=1}^n P(X_i \leq t)
$$

Pour $t < 0$, chaque $P(X_i \leq t) = 0$ ; pour $t \geq 0$, chaque $P(X_i \leq t) = 1 - e^{-t}$. Donc :

$$
F_n(t) = \begin{cases} 0 & \text{si } t < 0 \\ (1 - e^{-t})^n & \text{si } t \geq 0 \end{cases}
$$

$F_n$ est dérivable sur $\mathbb{R}$ tout entier (les deux morceaux coïncident en $t = 0$ avec leurs dérivées), donc $M_n$ admet pour densité :

$$
f_n(t) = \begin{cases} 0 & \text{si } t < 0 \\ n(1 - e^{-t})^{n-1}\,e^{-t} & \text{si } t \geq 0 \end{cases}
$$

### Q2
#### Solution
Les variables $X_i$ sont positives presque sûrement (loi exponentielle), donc presque sûrement :

$$
M_n = \max(X_1, \ldots, X_n) \leq X_1 + \cdots + X_n
$$

Par croissance de l'espérance, et comme $E[X_i] = 1$ pour tout $i$ :

$$
\boxed{E[M_n] \leq \sum_{i=1}^n E[X_i] = n}
$$

### Q3
#### Solution
Pour $u \in [0,1]$, l'inégalité de Bernoulli donne $(1-u)^n \geq 1 - nu$, donc $1 - (1-u)^n \leq nu$. En appliquant avec $u = e^{-t} \in \,]0,1]$ pour $t \geq 0$ :

$$
0 \leq 1 - F_n(t) = 1 - (1 - e^{-t})^n \leq n\,e^{-t}
$$

d'où, pour $t \geq 0$ :

$$
0 \leq t\,(1 - F_n(t)) \leq n\,t\,e^{-t}
$$

Or $t e^{-t} \to 0$ quand $t \to +\infty$ (croissances comparées), donc par encadrement :

$$
\boxed{\lim_{t \to +\infty} t\,(1 - F_n(t)) = 0}
$$

### Q4
#### Solution
$E[M_n] = \int_0^{+\infty} t\,f_n(t)\,\mathrm{d}t$. Pour $T > 0$, intégrons par parties avec $u = t$, $\mathrm{d}v = f_n(t)\,\mathrm{d}t$ et $v = F_n(t) - 1$ (choix qui annule le crochet en $0$ et fera tendre le bord vers $0$ en $+\infty$) :

$$
\int_0^T t\,f_n(t)\,\mathrm{d}t = \Bigl[t\,(F_n(t) - 1)\Bigr]_0^T - \int_0^T (F_n(t) - 1)\,\mathrm{d}t
$$

$$
= -T\,(1 - F_n(T)) + \int_0^T (1 - F_n(t))\,\mathrm{d}t
$$

D'après Q3, $T(1 - F_n(T)) \to 0$ quand $T \to +\infty$ ; en passant à la limite dans l'égalité ci-dessus :

$$
\boxed{E[M_n] = \int_0^{+\infty} (1 - F_n(t))\,\mathrm{d}t}
$$

### Q5
#### Solution
Posons $y = 1 - e^{-t}$, c'est-à-dire $t = -\ln(1-y)$ et $\mathrm{d}t = \dfrac{\mathrm{d}y}{1-y}$. Quand $t$ parcourt $[0, +\infty[$, $y$ parcourt $[0, 1[$. D'après Q4 :

$$
E[M_n] = \int_0^1 \frac{1 - y^n}{1 - y}\,\mathrm{d}y
$$

Or l'identité $1 - y^n = (1-y)(1 + y + \cdots + y^{n-1})$ donne $\dfrac{1-y^n}{1-y} = \sum_{k=0}^{n-1} y^k$, d'où :

$$
E[M_n] = \sum_{k=0}^{n-1} \int_0^1 y^k\,\mathrm{d}y = \sum_{k=0}^{n-1} \frac{1}{k+1}
$$

$$
\boxed{E[M_n] = \sum_{k=1}^n \frac{1}{k}}
$$

C'est le $n$-ième nombre harmonique $H_n$ (équivalent à $\ln n + \gamma$, où $\gamma$ est la constante d'Euler), cohérent avec la majoration $E[M_n] \leq n$ de Q2.

## Exercice 2 — Trocs équilibrés

### Q1
#### Solution
Le troc $v_j = (a_1, \ldots, a_{10})$ est parfaitement équilibré pour Xavier lorsque la valeur des fruits cédés égale la valeur des fruits reçus :

$$
\sum_{i\,:\,a_i < 0} x_i\,|a_i| = \sum_{i\,:\,a_i > 0} x_i\,a_i
$$

ce qui se réécrit en une seule somme $\sum_{i=1}^{10} x_i a_i = 0$, soit :

$$
\boxed{\langle x, v_j \rangle = 0}
$$

Le vecteur $x$ est donc orthogonal à $v_j$ pour le produit scalaire usuel de $\mathbb{R}^{10}$. Le même raisonnement appliqué à la grille de prix $y$ de Yasmine donne :

$$
\boxed{\langle y, v_j \rangle = 0}
$$

### Q2
#### Solution
Ici, pour $j \in \{1,\ldots,9\}$, le $j$-ème troc consiste à donner un fruit de type $j$ et à recevoir deux fruits de type $j+1$, donc $v_j = 2e_{j+1} - e_j$ :

$$
v_j = \begin{pmatrix} 0 \\ \vdots \\ -1 \\ 2 \\ \vdots \\ 0 \end{pmatrix}
\quad (\text{\(-1\) en position } j,\ \text{\(2\) en position } j+1)
$$

Soit $\lambda_1, \ldots, \lambda_9$ des réels tels que $\sum_{j=1}^9 \lambda_j v_j = 0$. La coordonnée $1$ de ce vecteur donne $-\lambda_1 = 0$, donc $\lambda_1 = 0$ ; puis, pour $2 \leq k \leq 9$, la coordonnée $k$ donne $2\lambda_{k-1} - \lambda_k = 0$, d'où $\lambda_k = 0$ par récurrence immédiate ; la coordonnée $10$ redonne $2\lambda_9 = 0$. Tous les $\lambda_j$ sont nuls :

$$
\boxed{(v_1, \ldots, v_9) \text{ est une famille libre}}
$$

(Autre rédaction : la matrice des coordonnées des $v_j$ sur les lignes $1$ à $9$ est triangulaire inférieure, de diagonale $(-1, \ldots, -1)$, donc de déterminant $(-1)^9 \neq 0$ : le rang de la famille est $9$.)

### Q3a
#### Solution
Posons $V = \mathrm{Vect}(v_1, \ldots, v_9)$. D'après Q2, $\dim V = 9$, donc :

$$
\dim V^\perp = 10 - \dim V = 1
$$

D'après Q1, $x \in V^\perp$ et $y \in V^\perp$ ; de plus $x \neq 0$ et $y \neq 0$ puisque leurs coordonnées sont strictement positives. Deux vecteurs non nuls d'un sous-espace vectoriel de dimension 1 sont colinéaires :

$$
\boxed{\exists\, \lambda > 0,\quad y = \lambda x}
$$

($\lambda > 0$ car les coordonnées de $x$ et de $y$ sont toutes strictement positives.) Si Vanessa propose un dixième troc $v_{10}$, il est jugé équilibré par Xavier si et seulement si $\langle x, v_{10} \rangle = 0$, ce qui équivaut — puisque $\lambda \neq 0$ — à $\langle y, v_{10} \rangle = \lambda\langle x, v_{10} \rangle = 0$, c'est-à-dire à ce qu'il soit jugé équilibré par Yasmine :

$$
\boxed{v_{10} \text{ équilibré pour Xavier} \iff v_{10} \text{ équilibré pour Yasmine}}
$$

### Q3b
#### Solution
**Non.** La question 3a établit seulement la colinéarité $y = \lambda x$ avec $\lambda > 0$ ; rien n'impose $\lambda = 1$. Contre-exemple : $x = (1, \ldots, 1)$ et $y = (2, \ldots, 2) = 2x$ — coordonnées strictement positives, $x$ et $y$ orthogonaux aux mêmes trocs, mais $x \neq y$. Interprétation : les deux grilles de prix peuvent différer d'un facteur d'échelle global (unité monétaire, niveau général des prix).

## Bilan

- **Exercice 1** : pour des variables positives, $M_n \leq \sum X_i$ donne $E[M_n] \leq n$ « sans calcul » (Q2) ; par indépendance, $F_{M_n} = F^n$ et $f_n = nF^{n-1}f$ (Q1) ; l'inégalité de Bernoulli $1-(1-u)^n \leq nu$ fournit l'encadrement $0 \leq t(1-F_n(t)) \leq nte^{-t} \to 0$ (Q3), exactement ce qui annule le terme de bord dans l'intégration par parties $E[M_n] = \int_0^{+\infty} (1-F_n)\,\mathrm{d}t$ (Q4, choix $v = F-1$) ; le changement de variable $y = 1-e^{-t}$ ramène l'intégrale sur $[0,1]$ et la somme géométrique finie donne $E[M_n] = H_n = \sum_{k=1}^n 1/k$ (Q5).
- **Exercice 2** : « troc équilibré » se traduit par l'orthogonalité $\langle x, v_j \rangle = 0$ (Q1) ; neuf vecteurs « en escalier » de $\mathbb{R}^{10}$ forment une famille libre, par récurrence sur les coordonnées ou par le mineur triangulaire de déterminant $(-1)^9$ (Q2) ; dans $\mathbb{R}^{10}$, l'orthogonal d'un sous-espace de dimension 9 est une droite, donc deux vecteurs non nuls qui y appartiennent sont colinéaires (Q3a), d'où l'équivalence des jugements sur un éventuel dixième troc — mais colinéaires n'implique pas égaux (Q3b : contre-exemple $y = 2x$).
- **Méthodes à retenir** : fonction de répartition du maximum par indépendance ; IPP avec $v = F - 1$ pour éliminer le bord en $+\infty$ ; changement de variable $y = F(t)$ ; Bernoulli $1-(1-u)^n \leq nu$ ; rang d'une famille via un mineur triangulaire ; théorème du rang appliqué à $z \mapsto (\langle z, v_j\rangle)_j$ pour obtenir $\dim V^\perp = 10 - 9$.
