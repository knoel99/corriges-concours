# BEL BL — Mathématiques (oral, tronc commun) — 19 juin, planche 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5e8b81f9903df4aa74bfe10aeda6838d454f7f29#diff-5c6d216d5af81edaa45451a524b8a39ad06d00cf1c43edad29c01983116637ea) |

## Présentation du sujet

Épreuve orale de mathématiques du concours d'entrée à l'ENS Paris, voie B/L (banque BEL), session 2024 — planche 1 du 19 juin 2024. Format : deux exercices indépendants, à présenter tous deux dans l'ordre de son choix (90 minutes de préparation, interrogation d'environ 30 minutes, avec un temps de présentation sans intervention du jury).

- **Exercice 1** : maximum $M_n$ de $n$ variables aléatoires réelles indépendantes, toutes de loi exponentielle de paramètre 1 — fonction de répartition, densité, espérance, puis formule exacte $E[M_n] = \sum_{k=1}^n 1/k$ (nombre harmonique). Notions mobilisées : indépendance, fonction de répartition du maximum, inégalité de Bernoulli, intégration par parties, changement de variable.
- **Exercice 2** : neuf « trocs » entre dix types de fruits, encodés par des vecteurs de $\mathbb{R}^{10}$ — traduction de « troc équilibré » par une orthogonalité, liberté d'une famille de neuf vecteurs, dimension de l'orthogonal et colinéarité de deux vecteurs de prix strictement positifs.

## Exercice 1 — Maximum de variables exponentielles

### Q1
#### Solution
Soit $t \in \mathbb{R}$. Par définition du maximum, puis par indépendance des $X_i$ :

$$
\begin{aligned}
F_n(t) &= P(M_n \leq t) \\
       &= P(X_1 \leq t, \ldots, X_n \leq t) \\
       &= \prod_{i=1}^n P(X_i \leq t).
\end{aligned}
$$

Pour $t < 0$, chaque $P(X_i \leq t) = 0$ ; pour $t \geq 0$, chaque $P(X_i \leq t) = 1 - e^{-t}$. Donc :

$$
F_n(t) = \begin{cases} 0 & \text{si } t < 0 \\ (1 - e^{-t})^n & \text{si } t \geq 0 \end{cases}
$$

$F_n$ est continue sur $\mathbb{R}$ et de classe $C^1$ de chaque côté de l'origine. Pour $n=1$, les dérivées à gauche et à droite en zéro valent respectivement 0 et 1.

On dérive donc pour $t\ne 0$ et on choisit $f_n(0)=0$, ce qui ne change aucune intégrale. Une densité de $M_n$ est

$$
f_n(t) = \begin{cases} 0 & \text{si } t \leq 0 \\ n(1 - e^{-t})^{n-1}\,e^{-t} & \text{si } t > 0 \end{cases}
$$

### Q2
#### Solution
Les variables $X_i$ sont positives presque sûrement (loi exponentielle), donc presque sûrement :

$$
M_n = \max(X_1, \ldots, X_n) \leq X_1 + \cdots + X_n
$$

La somme est intégrable, car $E[X_i] = 1$ pour tout $i$. Comme $M_n$ est positive et majorée par cette somme, elle est intégrable. Par croissance et linéarité de l'espérance,

$$
\boxed{\begin{aligned}
E[M_n] &\leq \sum_{i=1}^n E[X_i] \\
       &= n
\end{aligned}}
$$

### Q3
#### Solution
Pour $u\in[0,1]$, la somme géométrique donne l'inégalité de Bernoulli, car chacun des $n$ termes de la somme est majoré par $1$.

$$
\begin{aligned}
1-(1-u)^n &= u\sum_{k=0}^{n-1}(1-u)^k \\
           &\leq nu.
\end{aligned}
$$

Pour $t\geq 0$, on l'applique à $u=e^{-t}$ et on utilise Q1.

$$
0 \leq 1 - F_n(t) \leq n\,e^{-t}
$$

On en déduit, pour $t \geq 0$,

$$
0 \leq t\,(1 - F_n(t)) \leq n\,t\,e^{-t}
$$

Or $t e^{-t} \to 0$ quand $t \to +\infty$ (croissances comparées), donc par encadrement :

$$
\boxed{\lim_{t \to +\infty} t\,(1 - F_n(t)) = 0}
$$

### Q4
#### Solution
D'après Q1 et Q2, $E[M_n] = \int_0^{+\infty} t\,f_n(t)\,\mathrm{d}t$.

Pour $T > 0$, intégrons par parties sur $[0,T]$ avec $u = t$ et $v = F_n(t) - 1$. À l'intérieur de ce segment, $v'=f_n$. Le facteur $t$ annule le terme de bord en zéro.

$$
\begin{aligned}
\int_0^T t\,f_n(t)\,\mathrm{d}t
&= \Bigl[t\,(F_n(t) - 1)\Bigr]_0^T - \int_0^T (F_n(t) - 1)\,\mathrm{d}t \\
&= -T\,(1 - F_n(T)) + \int_0^T (1 - F_n(t))\,\mathrm{d}t.
\end{aligned}
$$

Quand $T \to +\infty$, le membre de gauche tend vers $E[M_n]$, finie d'après Q2. Le terme de bord tend vers $0$ d'après Q3. L'intégrale de $1-F_n$ converge donc et l'on obtient

$$
\boxed{E[M_n] = \int_0^{+\infty} (1 - F_n(t))\,\mathrm{d}t}
$$

### Q5
#### Solution
Posons $y = 1 - e^{-t}$, c'est-à-dire $t = -\ln(1-y)$ et $\mathrm{d}t = \dfrac{\mathrm{d}y}{1-y}$.

Quand $t$ parcourt $[0, +\infty[$, $y$ parcourt $[0, 1[$. D'après Q4 :

$$
E[M_n] = \int_0^1 \frac{1 - y^n}{1 - y}\,\mathrm{d}y
$$

Pour $0\leq y<1$, l'identité $1-y^n=(1-y)\sum_{k=0}^{n-1}y^k$ montre que le quotient se prolonge par continuité en $1$ avec la valeur $n$. On intègre cette somme finie terme à terme.

$$
\begin{aligned}
E[M_n] &= \sum_{k=0}^{n-1} \int_0^1 y^k\,\mathrm{d}y \\
       &= \sum_{k=0}^{n-1} \frac{1}{k+1}.
\end{aligned}
$$

$$
\boxed{E[M_n] = \sum_{k=1}^n \frac{1}{k}}
$$

C'est le $n$-ième nombre harmonique $H_n$, cohérent avec la majoration $E[M_n] \leq n$ de Q2.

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
Ici, pour $j \in \{1,\ldots,9\}$, le troc d'indice $j$ consiste à donner un fruit de type $j$ et à recevoir deux fruits de type $j+1$, donc $v_j = 2e_{j+1} - e_j$ dans la base canonique. Autrement dit,

$$
v_{i,j} = \begin{cases}
-1 & \text{si } i=j, \\
2 & \text{si } i=j+1, \\
0 & \text{sinon}.
\end{cases}
$$

Soient $\lambda_1, \ldots, \lambda_9$ des réels tels que $\sum_{j=1}^9 \lambda_j v_j = 0$. La première coordonnée donne $-\lambda_1 = 0$, donc $\lambda_1 = 0$.

Pour $2 \leq k \leq 9$, la coordonnée $k$ donne $2\lambda_{k-1} - \lambda_k = 0$, d'où $\lambda_k = 0$ par récurrence immédiate. La dernière coordonnée redonne $2\lambda_9 = 0$. Tous les $\lambda_j$ sont nuls.

$$
\boxed{(v_1, \ldots, v_9) \text{ est une famille libre}}
$$

**Autre rédaction.** Sur les neuf premières lignes, la matrice de colonnes $v_1,\ldots,v_9$ est triangulaire inférieure, de diagonale $(-1,\ldots,-1)$. Le système homogène correspondant a donc pour seule solution la solution nulle, ce qui prouve la liberté.

### Q3a
#### Solution
Posons $V = \mathrm{Vect}(v_1, \ldots, v_9)$. En Q3, la famille des neuf vecteurs est supposée libre. On a donc $\dim V = 9$, d'où

$$
\dim V^\perp = 10 - \dim V = 1
$$

D'après Q1, $x \in V^\perp$ et $y \in V^\perp$ ; de plus $x \neq 0$ et $y \neq 0$ puisque leurs coordonnées sont strictement positives. Deux vecteurs non nuls d'un sous-espace vectoriel de dimension 1 sont colinéaires :

$$
\boxed{\exists\, \lambda > 0,\quad y = \lambda x}
$$

($\lambda > 0$ car les coordonnées de $x$ et de $y$ sont toutes strictement positives.)

Si Vanessa propose un dixième troc $v_{10}$, il est jugé équilibré par Xavier si et seulement si $\langle x, v_{10} \rangle = 0$, ce qui équivaut — puisque $\lambda \neq 0$ — à $\langle y, v_{10} \rangle = \lambda\langle x, v_{10} \rangle = 0$, c'est-à-dire à ce qu'il soit jugé équilibré par Yasmine :

$$
\boxed{v_{10} \text{ équilibré pour Xavier} \iff v_{10} \text{ équilibré pour Yasmine}}
$$

### Q3b
#### Solution
**Non.** La question 3a établit seulement la colinéarité $y = \lambda x$ avec $\lambda > 0$. Rien n'impose $\lambda = 1$.

Prenons les neuf trocs $v_j=e_j-e_{10}$ pour $1\leq j\leq 9$. La famille est libre, car la coordonnée $j$ de $\sum_{k=1}^9\lambda_k v_k$ vaut $\lambda_j$.

Avec $x=(1,\ldots,1)$ et $y=(2,\ldots,2)=2x$, les prix sont strictement positifs et les deux grilles sont distinctes. Chaque troc est équilibré pour les deux grilles puisque

$$
\begin{aligned}
\langle x,v_j\rangle &= 1-1 = 0, \\
\langle y,v_j\rangle &= 2-2 = 0.
\end{aligned}
$$

Les deux grilles de prix peuvent donc différer d'un facteur d'échelle global.

## Bilan

- **Exercice 1** — Les $X_i$ sont indépendantes, de même fonction de répartition $F$ et de même densité $f$. Ainsi $F_n = F^n$ et, pour $t>0$, $f_n(t) = nF(t)^{n-1}f(t)$ (Q1).
  Ces variables positives ont pour espérance $1$, donc $M_n \leq \sum X_i$ donne $E[M_n] \leq n$ « sans calcul » (Q2).
  L'inégalité de Bernoulli $1-(1-u)^n \leq nu$ pour $u\in[0,1]$ fournit l'encadrement $0 \leq t(1-F_n(t)) \leq nte^{-t} \to 0$ (Q3).
  Le terme de bord s'annule dans l'intégration par parties avec $v=F_n-1$, d'où $E[M_n] = \int_0^{+\infty} (1-F_n(t))\,\mathrm{d}t$ (Q4).
  Le changement de variable $y = 1-e^{-t}$ ramène l'intégrale sur $[0,1]$ et la somme géométrique finie donne $E[M_n] = H_n = \sum_{k=1}^n 1/k$ (Q5).
- **Exercice 2** — Un « troc équilibré » se traduit par l'orthogonalité $\langle x, v_j \rangle = 0$ (Q1).
  Neuf vecteurs « en escalier » de $\mathbb{R}^{10}$ forment une famille libre, par récurrence sur les coordonnées ou par résolution d'un système triangulaire (Q2).
  En Q3, la liberté est supposée. Dans $\mathbb{R}^{10}$, l'orthogonal d'un sous-espace de dimension 9 est une droite, donc deux vecteurs non nuls qui y appartiennent sont colinéaires (Q3a), d'où l'équivalence des jugements sur un éventuel dixième troc.
  L'exemple $y=2x$ montre que la colinéarité n'impose pas l'égalité (Q3b).
- **Méthodes à retenir** — Fonction de répartition du maximum par indépendance, inégalité de Bernoulli pour contrôler le terme de bord, intégration par parties avec $v = F_n - 1$, changement de variable $y = F(t)$, rang d'une famille par lecture des coordonnées et dimension de l'orthogonal.
