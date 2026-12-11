# BEL BL — Mathématiques (oral, tronc commun) — 19 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve orale de mathématiques du concours d'entrée à l'ENS Paris, voie B/L (banque BEL), session 2024 — planche 1 du 19 juin 2024. **Format** : deux exercices indépendants que le candidat présente tous deux, dans l'ordre de son choix ; 90 minutes de préparation, puis environ 30 minutes d'interrogation, ouvertes par 10 à 15 minutes de présentation des résultats sans intervention du jury.

**Découpage et notions mobilisées** :

- **Exercice 1 — Maximum de $n$ exponentielles (Q1 à Q5)** : probabilités (indépendance, loi exponentielle, fonction de répartition du maximum, densité, espérance), inégalité de Bernoulli, intégration par parties, changement de variable, série géométrique finie. Le résultat final est la formule exacte $E[M_n] = \sum_{k=1}^n 1/k$ (nombre harmonique).
- **Exercice 2 — Trocs équilibrés (Q1 à Q3b)** : géométrie euclidienne de $\mathbb{R}^{10}$ (produit scalaire usuel, orthogonalité, famille libre, rang, dimension de l'orthogonal, colinéarité). Le résultat central : si neuf trocs sont équilibrés pour deux grilles de prix strictement positives, ces grilles sont colinéaires, donc tout autre troc est jugé équilibré par l'un si et seulement s'il l'est par l'autre.

**Difficulté et gestion du temps** : deux exercices seulement en 90 minutes de préparation — le temps est confortable si l'on avance sans bloquer. **Questions abordables à ne pas laisser passer** : Q1–Q2 de l'exercice 1 (formules directes), Q1 de l'exercice 2 (traduction immédiate), Q2 de l'exercice 2 (récurrence ou mineur triangulaire). Les questions un peu plus fines sont Q3–Q5 de l'exercice 1 (l'enchaînement Bernoulli → IPP → changement de variable) et Q3a (argument de dimension).

**Rappel de cours — espérance d'une variable positive.** Si $M \geq 0$ presque sûrement, $E[M] = \int_0^{+\infty} P(M > t)\,\mathrm{d}t = \int_0^{+\infty} (1 - F(t))\,\mathrm{d}t$. L'intégration par parties de $\int t f(t)\,\mathrm{d}t$ avec $v = F - 1$ fait apparaître cette formule, le crochet $[t(F(t)-1)]$ tendant vers 0 dès que $t(1-F(t)) \to 0$.

## Exercice 1 — Maximum de variables exponentielles

Cet exercice enchaîne cinq questions courtes qui construisent le calcul exact de $E[M_n]$ : loi du max (Q1), majoration grossière (Q2), condition de bord (Q3), formule intégrale de l'espérance (Q4), puis évaluation exacte par changement de variable (Q5). **Rappel de cours** : si $X_1,\ldots,X_n$ sont indépendantes, $P(\max X_i \leq t) = \prod P(X_i \leq t)$ ; l'inégalité de Bernoulli dit que pour $u \in [0,1]$, $(1-u)^n \geq 1 - nu$.

### Q1
> [!INDICATION]
> Reconnaître la définition du maximum : $M_n \leq t$ signifie que toutes les $X_i$ sont $\leq t$. Penser à l'indépendance.

> [!INDICATION]
> Écrire $F_n(t) = \prod_{i=1}^n P(X_i \leq t)$ et utiliser la fonction de répartition donnée de la loi exponentielle de paramètre 1. Distinguer $t < 0$ et $t \geq 0$. Pour la densité, dériver $F_n$ (vérifier la continuité en 0).

#### Solution
Par définition du maximum, l'événement $\{M_n \leq t\}$ est $\bigcap_{i=1}^n \{X_i \leq t\}$ ; par indépendance :

$$
F_n(t) = P(M_n \leq t) = \prod_{i=1}^n P(X_i \leq t)
$$

Pour $t < 0$, chaque facteur est nul ; pour $t \geq 0$, chaque facteur vaut $1 - e^{-t}$. Donc :

$$
F_n(t) = \begin{cases} 0 & \text{si } t < 0 \\ (1 - e^{-t})^n & \text{si } t \geq 0 \end{cases}
$$

$F_n$ est dérivable sur $\mathbb{R}$ (les deux morceaux coïncident en $t=0$ avec leurs dérivées), donc $M_n$ admet pour densité $f_n = F_n'$ :

$$
f_n(t) = \begin{cases} 0 & \text{si } t < 0 \\ n(1 - e^{-t})^{n-1}\,e^{-t} & \text{si } t \geq 0 \end{cases}
$$

> [!METHODE]
> Loi du maximum de variables indépendantes : $F_{\max} = F^n$ (et $f_{\max} = nF^{n-1}f$). Le minimum se traite par $P(\min > t) = \prod P(X_i > t)$.

### Q2
> [!INDICATION]
> « Sans trop de calculs » : ne pas chercher à calculer $E[M_n]$ avec la densité de Q1. Chercher une inégalité presque sûre simple entre le max et une quantité d'espérance connue.

> [!INDICATION]
> Les $X_i$ sont positives presque sûrement : comparer $M_n$ à la somme des $X_i$, puis conclure par croissance de l'espérance et $E[X_i] = 1$.

#### Solution
Presque sûrement, $M_n \leq X_1 + \cdots + X_n$ (le max est l'une des $X_i$, toutes positives). Donc :

$$
E[M_n] \leq E[X_1 + \cdots + X_n] = \sum_{i=1}^n E[X_i]
$$

$$
\boxed{E[M_n] \leq n}
$$

> [!METHODE]
> Pour majorer l'espérance d'un max de variables positives : max $\leq$ somme. C'est l'astuce « sans calcul » classique.

### Q3
> [!INDICATION]
> Il faut un contrôle de $1 - F_n(t) = 1 - (1-e^{-t})^n$ quand $t \to +\infty$. Penser à linéariser $(1-u)^n$ au voisinage de $u = 0$ : quelle inégalité classique donne $1 - (1-u)^n \leq nu$ ?

> [!INDICATION]
> Encadrer $t(1-F_n(t))$ entre 0 et une quantité de la forme $n\,t\,e^{-t}$, puis conclure par les croissances comparées.

#### Solution
Pour $u \in [0,1]$, Bernoulli donne $(1-u)^n \geq 1 - nu$, donc $1-(1-u)^n \leq nu$. Avec $u = e^{-t}$ (qui appartient à $]0,1]$ pour $t \geq 0$) :

$$
0 \leq 1 - F_n(t) = 1 - (1-e^{-t})^n \leq n\,e^{-t}
$$

d'où :

$$
0 \leq t(1-F_n(t)) \leq n\,t\,e^{-t} \xrightarrow[t\to+\infty]{} 0
$$

$$
\boxed{\lim_{t\to+\infty} t(1-F_n(t)) = 0}
$$

> [!PIEGE]
> Ne pas écrire « $1-(1-e^{-t})^n \sim e^{-t}$ » sans justification : le équivalent correct est $n e^{-t}$, et c'est l'inégalité de Bernoulli qui donne l'encadrement rigoureux.

### Q4
> [!INDICATION]
> Partir de $E[M_n] = \int_0^{+\infty} t f_n(t)\,\mathrm{d}t$ et intégrer par parties sur $[0,T]$. Quel choix de primitive de $f_n$ fait tendre le crochet vers 0 en $+\infty$ ?

> [!INDICATION]
> Prendre $v = F_n - 1$ (et non $F_n$) : le crochet en $T$ vaut alors $-T(1-F_n(T))$, que Q3 fait tendre vers 0. Passer à la limite $T \to +\infty$.

#### Solution
Pour $T > 0$, avec $u = t$, $\mathrm{d}v = f_n(t)\,\mathrm{d}t$, $v = F_n(t) - 1$ :

$$
\int_0^T t f_n(t)\,\mathrm{d}t = \Bigl[t(F_n(t)-1)\Bigr]_0^T - \int_0^T (F_n(t)-1)\,\mathrm{d}t
$$

$$
= -T(1-F_n(T)) + \int_0^T (1-F_n(t))\,\mathrm{d}t
$$

Quand $T \to +\infty$, le premier terme tend vers 0 d'après Q3, et le second tend vers l'intégrale de la fonction positive $1-F_n$ :

$$
\boxed{E[M_n] = \int_0^{+\infty} (1-F_n(t))\,\mathrm{d}t}
$$

> [!METHODE]
> Formule générale pour une variable positive $M$ telle que $t(1-F(t)) \to 0$ : $E[M] = \int_0^{+\infty} (1-F(t))\,\mathrm{d}t$, obtenue par IPP avec la primitive $F-1$. C'est souvent plus maniable que $\int t f(t)\,\mathrm{d}t$.

### Q5
> [!INDICATION]
> Dans l'intégrale de Q4, poser $y = 1 - e^{-t}$ (c'est-à-dire $y = F(t)$ pour $t \geq 0$) : exprimer $\mathrm{d}t$ en fonction de $\mathrm{d}y$ et les bornes.

> [!INDICATION]
> Après substitution, il reste $\int_0^1 \frac{1-y^n}{1-y}\,\mathrm{d}y$. Reconnaître la somme géométrique finie $\frac{1-y^n}{1-y} = 1 + y + \cdots + y^{n-1}$ et intégrer terme à terme.

#### Solution
Posons $y = 1 - e^{-t}$, soit $t = -\ln(1-y)$ et $\mathrm{d}t = \frac{\mathrm{d}y}{1-y}$. Quand $t$ parcourt $[0,+\infty[$, $y$ parcourt $[0,1[$ :

$$
E[M_n] = \int_0^1 \frac{1 - y^n}{1-y}\,\mathrm{d}y
$$

L'identité $1 - y^n = (1-y)\sum_{k=0}^{n-1} y^k$ donne :

$$
E[M_n] = \int_0^1 \sum_{k=0}^{n-1} y^k\,\mathrm{d}y = \sum_{k=0}^{n-1} \int_0^1 y^k\,\mathrm{d}y = \sum_{k=0}^{n-1} \frac{1}{k+1}
$$

$$
\boxed{E[M_n] = \sum_{k=1}^n \frac{1}{k} = H_n}
$$

> [!METHODE]
> Changement de variable $y = F(t)$ dans $\int (1-F)\,\mathrm{d}t$ : c'est le changement « naturel » pour une fonction de répartition. Ici il ramène $[0,+\infty[$ sur $[0,1[$.

> [!PIEGE]
> Ne pas oublier que $1 - F_n(t) = 1 - y^n$ (et non $1-y$) après la substitution : c'est $(1-e^{-t})^n = y^n$.

#### Compléments de cours — Exercice 1

**Inégalité de Bernoulli.** Pour $u \in [0,1]$ et $n \geq 1$ : $(1-u)^n \geq 1 - nu$, d'où $1-(1-u)^n \leq nu$. C'est l'outil qui contrôle $1-F_n(t)$ au voisinage de $+\infty$ (Q3).

**Intégration par parties et espérance.** Pour $M \geq 0$ de fonction de répartition $F$ et densité $f$ : $\int_0^T t f(t)\,\mathrm{d}t = -T(1-F(T)) + \int_0^T (1-F(t))\,\mathrm{d}t$. Si $t(1-F(t)) \to 0$ (Q3), alors $E[M] = \int_0^{+\infty} (1-F)\,\mathrm{d}t$ (Q4). Pour la loi exponentielle de paramètre 1, cette condition est vérifiée ; pour le max, Bernoulli la fournit.

**Somme géométrique finie.** $1 + y + \cdots + y^{n-1} = \frac{1-y^n}{1-y}$ pour $y \neq 1$, d'où $\int_0^1 \frac{1-y^n}{1-y}\,\mathrm{d}y = \sum_{k=1}^n \frac{1}{k}$ (Q5). Le résultat $E[M_n] = H_n \sim \ln n + \gamma$ est cohérent avec la majoration $E[M_n] \leq n$ de Q2 (beaucoup plus fine en réalité).

## Exercice 2 — Trocs équilibrés

Cet exercice traduit un problème de « trocs équilibrés » en géométrie de $\mathbb{R}^{10}$ : Q1 exprime l'équilibre par une orthogonalité, Q2 montre que neuf trocs « en escalier » forment une famille libre, Q3a en déduit par un argument de dimension que les deux vecteurs de prix sont colinéaires (donc tout autre troc est jugé pareil par les deux), et Q3b affine la conclusion (colinéaires, pas nécessairement égaux). **Rappel de cours** : dans $\mathbb{R}^p$ muni du produit scalaire usuel, $\dim V^\perp = p - \dim V$ ; une famille libre de $p-1$ vecteurs de $\mathbb{R}^p$ a un orthogonal de dimension 1 (une droite).

### Q1
> [!INDICATION]
> Que signifie « parfaitement équilibré en termes de prix » pour Xavier ? Écrire l'égalité entre la valeur totale des fruits donnés et celle des fruits reçus, en distinguant les $a_i < 0$ et les $a_i > 0$.

> [!INDICATION]
> Montrer que cette égalité se réécrit $\sum_i x_i a_i = 0$, c'est-à-dire $\langle x, v_j \rangle = 0$. Refaire le même raisonnement avec $y$.

#### Solution
Le troc $v_j = (a_1,\ldots,a_{10})$ est équilibré pour Xavier si et seulement si :

$$
\sum_{i\,:\,a_i<0} x_i|a_i| = \sum_{i\,:\,a_i>0} x_i a_i
$$

ce qui se rassemble en $\sum_{i=1}^{10} x_i a_i = 0$, soit :

$$
\boxed{\langle x, v_j\rangle = 0 \quad \text{pour tout } j \in \{1,\ldots,9\}}
$$

et de même, avec la grille de prix $y$ de Yasmine :

$$
\boxed{\langle y, v_j\rangle = 0 \quad \text{pour tout } j \in \{1,\ldots,9\}}
$$

> [!METHODE]
> « Équilibré » = somme pondérée nulle = orthogonalité au vecteur des prix. C'est la traduction systématique à retenir pour ce type d'énoncé.

### Q2
> [!INDICATION]
> Écrire explicitement $v_j$ dans la base canonique : quelles sont ses deux coordonnées non nulles et à quelles positions ?

> [!INDICATION]
> Pour montrer la liberté, supposer $\sum_j \lambda_j v_j = 0$ et lire les coordonnées une à une, de la première à la dernière : chaque coordonnée n'implique qu'un seul nouveau $\lambda_j$. (Variante : exhiber un mineur $9\times 9$ non nul.)

#### Solution
Ici $v_j = 2e_{j+1} - e_j$ :

$$
v_j = \begin{pmatrix} 0 \\ \vdots \\ -1 \\ 2 \\ \vdots \\ 0 \end{pmatrix}
\quad (\text{\(-1\) en position } j,\ \text{\(2\) en position } j+1)
$$

Soit $\sum_{j=1}^9 \lambda_j v_j = 0$. La coordonnée 1 donne $-\lambda_1 = 0$ ; pour $2 \leq k \leq 9$, la coordonnée $k$ donne $2\lambda_{k-1} - \lambda_k = 0$ ; par récurrence, $\lambda_1 = \cdots = \lambda_9 = 0$ (la coordonnée 10, $2\lambda_9 = 0$, est alors automatique). Donc :

$$
\boxed{(v_1,\ldots,v_9) \text{ est libre}}
$$

Variante : la matrice des coordonnées sur les lignes 1 à 9 est triangulaire inférieure de diagonale $(-1,\ldots,-1)$, de déterminant $(-1)^9 \neq 0$, donc la famille est de rang 9.

> [!METHODE]
> Famille « en escalier » : pour prouver la liberté, lire les coordonnées de $\sum \lambda_j v_j = 0$ dans l'ordre fait apparaître les $\lambda_j$ un par un (récurrence), ou reconnaître un mineur triangulaire non nul.

### Q3a
> [!INDICATION]
> Poser $V = \mathrm{Vect}(v_1,\ldots,v_9)$. Quelle est sa dimension d'après Q2, et quelle est donc la dimension de $V^\perp$ dans $\mathbb{R}^{10}$ ?

> [!INDICATION]
> D'après Q1, $x$ et $y$ appartiennent à $V^\perp$, et ils sont non nuls (coordonnées strictement positives). Que conclure dans un espace de dimension 1 ? Puis traduire « équilibré pour Xavier » pour un dixième troc $v_{10}$ et utiliser la colinéarité.

#### Solution
D'après Q2, $\dim V = 9$, donc :

$$
\dim V^\perp = 10 - 9 = 1
$$

Or $x, y \in V^\perp$ (Q1) et $x \neq 0$, $y \neq 0$ : deux vecteurs non nuls d'une droite vectorielle sont colinéaires :

$$
\boxed{\exists\,\lambda > 0,\quad y = \lambda x}
$$

($\lambda > 0$ car toutes les coordonnées de $x$ et $y$ sont strictement positives.) Pour un dixième troc $v_{10}$ : équilibré pour Xavier $\iff \langle x, v_{10}\rangle = 0 \iff \langle y, v_{10}\rangle = \lambda\langle x, v_{10}\rangle = 0$ (car $\lambda \neq 0$) $\iff$ équilibré pour Yasmine :

$$
\boxed{v_{10} \text{ équilibré pour Xavier} \iff v_{10} \text{ équilibré pour Yasmine}}
$$

> [!METHODE]
> Argument de dimension classique : dans $\mathbb{R}^p$, $p-1$ vecteurs libres déterminent leur orthogonal, qui est une droite ; deux vecteurs non nuls de cette droite sont colinéaires.

### Q3b
> [!INDICATION]
> Relire la conclusion de Q3a : a-t-on $y = x$, ou seulement $y = \lambda x$ ? La colinéarité impose-t-elle $\lambda = 1$ ?

> [!INDICATION]
> Construire un contre-exemple simple : prendre $x$ quelconque à coordonnées strictement positives et $y$ proportionnel à $x$ avec un facteur différent de 1.

#### Solution
**Non.** Q3a donne seulement $y = \lambda x$ avec $\lambda > 0$, et rien n'impose $\lambda = 1$. Contre-exemple : $x = (1,\ldots,1)$ et $y = (2,\ldots,2) = 2x$. Alors $x$ et $y$ ont des coordonnées strictement positives, sont tous deux orthogonaux à chaque $v_j$ (puisque $\langle 2x, v_j\rangle = 2\langle x, v_j\rangle = 0$), mais $x \neq y$. Les deux grilles de prix peuvent donc différer d'un facteur d'échelle global.

$$
\boxed{\text{Non : on a seulement } y = \lambda x,\ \lambda > 0,\text{ et } \lambda \text{ peut être différent de } 1}
$$

> [!PIEGE]
> Ne pas conclure « $x = y$ » de la colinéarité : la question 3a ne livre que la proportionnalité. C'est exactement le rôle de la question 3b.

#### Compléments de cours — Exercice 2

**Traduction « équilibré = orthogonal ».** Si un échange est encodé par $a = (a_1,\ldots,a_p)$ (quantité nette reçue pour chaque type) et si les prix unitaires sont $x = (x_1,\ldots,x_p)$, l'équilibre signifie $\sum_i x_i a_i = 0$, c'est-à-dire $\langle x, a\rangle = 0$ (Q1).

**Liberté d'une famille « en escalier ».** Si chaque $v_j$ a une coordonnée non nulle en position $j$ que les $v_{j'}$ d'indice $j' > j$ n'ont pas, la matrice des coordonnées est triangulaire et la famille est libre (Q2 : déterminant $(-1)^9$). Variante par récurrence sur les coordonnées de $\sum \lambda_j v_j = 0$.

**Dimension de l'orthogonal.** Dans $\mathbb{R}^p$ muni du produit scalaire usuel, pour tout sous-espace $V$ : $\dim V + \dim V^\perp = p$. Ici $p = 10$ et $\dim V = 9$, donc $V^\perp$ est une droite (Q3a). Si $x, y \in V^\perp \setminus \{0\}$, alors $y = \lambda x$ ; le signe de $\lambda$ est celui du rapport des coordonnées (ici $\lambda > 0$). Un vecteur $v_{10}$ est orthogonal à $x$ si et seulement s'il l'est à $y$, d'où l'équivalence des jugements. Mais $\lambda = 1$ n'est pas imposé (Q3b).

## Bilan

**Méthodes à retenir** :

- **Probabilités** : loi du max de variables indépendantes $F_{\max} = F^n$ (Q1) ; majoration « sans calcul » $E[\max] \leq E[\text{somme}]$ pour des variables positives (Q2) ; Bernoulli $1-(1-u)^n \leq nu$ pour contrôler la queue $1-F$ (Q3) ; IPP avec la primitive $F-1$ pour obtenir $E[M] = \int_0^{+\infty}(1-F)\,\mathrm{d}t$ dès que $t(1-F(t))\to 0$ (Q4) ; changement de variable $y = F(t)$ puis somme géométrique finie, donnant $E[M_n] = H_n = \sum_{k=1}^n 1/k$ (Q5).
- **Algèbre linéaire** : « équilibré » se traduit par $\langle x, v_j\rangle = 0$ (Q1 de l'exercice 2) ; une famille « en escalier » est libre par lecture coordonnée par coordonnée ou par mineur triangulaire (Q2) ; $\dim V^\perp = p - \dim V$ ramène Q3a à de la colinéarité dans une droite (Q3a), sans égalité des vecteurs (Q3b).

**Pré-requis à revoir** : fonction de répartition et densité, indépendance, inégalité de Bernoulli, intégration par parties et croissances comparées, changement de variable, séries géométriques finies, produit scalaire usuel de $\mathbb{R}^p$, orthogonal, rang d'une famille, dimension de l'orthogonal, colinéarité.

**Questions classiques transposables** : Q1–Q4 de l'exercice 1 (max de lois usuelles, formule $E[M]=\int(1-F)$) ; Q5 (somme harmonique, lien $\ln n + \gamma$) ; Q1–Q3 de l'exercice 2 (traduction orthogonalité, liberté par escalier, colinéarité par dimension) — un grand classique d'oral sur les « grilles de prix proportionnelles ».
