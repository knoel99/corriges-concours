# BEL BL — Mathématiques (oral, tronc commun) — 19 juin, planche 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5e8b81f9903df4aa74bfe10aeda6838d454f7f29#diff-f65a8e6cbc52782049ed26753f326ba003585da28211f7ae4bcd311ad3127dd9) |

## Présentation du sujet

Épreuve orale de mathématiques du concours d'entrée à l'ENS Paris, voie B/L (banque BEL), session 2024 — planche 1 du 19 juin 2024. **Format** : deux exercices indépendants que le candidat présente tous deux, dans l'ordre de son choix ; 90 minutes de préparation, puis environ 30 minutes d'interrogation, qui commencent par une présentation des résultats sans intervention du jury. La durée recommandée est de 10 à 15 minutes. Une présentation plus courte est admise, et le jury interrompt l'exposé au bout de 15 minutes.

**Découpage et notions mobilisées** :

- **Exercice 1 — Maximum de $n$ exponentielles (Q1 à Q5)** : probabilités (indépendance, loi exponentielle, fonction de répartition du maximum, densité, espérance), inégalité de Bernoulli, intégration par parties, changement de variable, série géométrique finie. Le résultat final est la formule exacte $E[M_n] = \sum_{k=1}^n 1/k$ (nombre harmonique).
- **Exercice 2 — Trocs équilibrés (Q1 à Q3b)** : géométrie euclidienne de $\mathbb{R}^{10}$ (produit scalaire usuel, orthogonalité, famille libre, rang, dimension de l'orthogonal, colinéarité). Le résultat central : si les vecteurs de neuf trocs forment une famille libre et si ces trocs sont équilibrés pour deux grilles de prix strictement positives, ces grilles sont colinéaires, donc tout autre troc est jugé équilibré par l'un si et seulement s'il l'est par l'autre.

**Difficulté et gestion du temps** : deux exercices seulement en 90 minutes de préparation — le temps est confortable si l'on avance sans bloquer. **Questions abordables à ne pas laisser passer** : Q1–Q2 de l'exercice 1 (formules directes), Q1 de l'exercice 2 (traduction immédiate), Q2 de l'exercice 2 (récurrence ou système triangulaire). Les questions un peu plus fines sont Q3–Q5 de l'exercice 1 (l'enchaînement Bernoulli → IPP → changement de variable) et Q3a (argument de dimension).

**Espérance d'une variable positive à densité.** Pour une variable $M$ positive, à densité, de fonction de répartition $F$ et d'espérance finie, on peut retrouver $E[M]$ en intégrant $P(M>t)=1-F(t)$ sur $[0,+\infty[$.

Pour $M_n$, les questions 3 et 4 établissent cette formule par intégration par parties avec $v=F_n-1$.

## Exercice 1 — Maximum de variables exponentielles

Cet exercice enchaîne cinq questions courtes qui construisent le calcul exact de $E[M_n]$ : loi du max (Q1), majoration grossière (Q2), condition de bord (Q3), formule intégrale de l'espérance (Q4), puis évaluation exacte par changement de variable (Q5). **Rappel de cours** : si $X_1,\ldots,X_n$ sont indépendantes, $P(\max X_i \leq t) = \prod P(X_i \leq t)$ ; l'inégalité de Bernoulli dit que pour $u \in [0,1]$, $(1-u)^n \geq 1 - nu$.

### Q1
> [!INDICATION]
> Reconnaître la définition du maximum : $M_n \leq t$ signifie que toutes les $X_i$ sont $\leq t$. Penser à l'indépendance.

> [!INDICATION]
> Écrire $F_n(t) = \prod_{i=1}^n P(X_i \leq t)$ et utiliser la fonction de répartition donnée de la loi exponentielle de paramètre 1. Distinguer $t < 0$ et $t \geq 0$. Pour la densité, vérifier la continuité de $F_n$ en 0 et dériver de chaque côté de 0.

#### Solution
Par définition du maximum, l'événement $\{M_n \leq t\}$ est $\bigcap_{i=1}^n \{X_i \leq t\}$ ; par indépendance :

$$
\begin{aligned}
F_n(t) &= P(M_n \leq t) \\
       &= \prod_{i=1}^n P(X_i \leq t).
\end{aligned}
$$

Pour $t < 0$, chaque facteur est nul ; pour $t \geq 0$, chaque facteur vaut $1 - e^{-t}$. Donc :

$$
F_n(t) = \begin{cases} 0 & \text{si } t < 0 \\ (1 - e^{-t})^n & \text{si } t \geq 0 \end{cases}
$$

$F_n$ est continue sur $\mathbb{R}$ et de classe $C^1$ de chaque côté de l'origine. Pour $n=1$, les dérivées à gauche et à droite en zéro valent respectivement 0 et 1.

On dérive donc pour $t\ne 0$ et on choisit $f_n(0)=0$, ce qui ne change aucune intégrale. Une densité de $M_n$ est

$$
f_n(t) = \begin{cases} 0 & \text{si } t \leq 0 \\ n(1 - e^{-t})^{n-1}\,e^{-t} & \text{si } t > 0 \end{cases}
$$

> [!METHODE]
> Pour $n$ variables indépendantes de même fonction de répartition $F$ et de même densité $f$, on a $F_{\max} = F^n$ et on peut prendre $f_{\max} = nF^{n-1}f$ pour $n\geq 2$.
> Si $n=1$, le maximum a pour densité $f$. Le minimum se traite par $P(\min_i X_i > t) = \prod_i P(X_i > t)$.

### Q2
> [!INDICATION]
> « Sans trop de calculs » : ne pas chercher à calculer $E[M_n]$ avec la densité de Q1. Chercher une inégalité presque sûre simple entre le max et une quantité d'espérance connue.

> [!INDICATION]
> Les $X_i$ sont positives presque sûrement : comparer $M_n$ à la somme des $X_i$, puis conclure par croissance de l'espérance et $E[X_i] = 1$.

#### Solution
Presque sûrement, $M_n \leq X_1 + \cdots + X_n$ (le max est l'une des $X_i$, toutes positives). Comme $E[X_i]=1$ pour chaque $i$, la somme est intégrable, donc $M_n$ aussi. Par croissance et linéarité de l'espérance,

$$
\begin{aligned}
E[M_n] &\leq E[X_1 + \cdots + X_n] \\
       &= \sum_{i=1}^n E[X_i].
\end{aligned}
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

On en déduit

$$
0 \leq t(1-F_n(t)) \leq n\,t\,e^{-t} \xrightarrow[t\to+\infty]{} 0
$$

$$
\boxed{\lim_{t\to+\infty} t(1-F_n(t)) = 0}
$$

> [!PIEGE]
> Pour $n>1$, écrire $1-(1-e^{-t})^n \sim e^{-t}$ fait perdre un facteur $n$.
> Dans la somme géométrique ci-dessus, chaque terme tend vers $1$ quand $t\to+\infty$. La somme tend donc vers $n$ et l'équivalent correct est $n e^{-t}$.

### Q4
> [!INDICATION]
> Partir de $E[M_n] = \int_0^{+\infty} t f_n(t)\,\mathrm{d}t$ et intégrer par parties sur $[0,T]$. Quel choix de primitive de $f_n$ fait tendre le crochet vers 0 en $+\infty$ ?

> [!INDICATION]
> Prendre $v = F_n - 1$ (et non $F_n$) : le crochet en $T$ vaut alors $-T(1-F_n(T))$, que Q3 fait tendre vers 0. Passer à la limite $T \to +\infty$.

#### Solution
D'après Q1 et Q2, $E[M_n] = \int_0^{+\infty} t\,f_n(t)\,\mathrm{d}t$.

Pour $T > 0$, on intègre par parties sur $[0,T]$ avec $u=t$ et $v=F_n(t)-1$. On a $v'=f_n$ sur $]0,T[$ et le crochet s'annule en zéro.

$$
\begin{aligned}
\int_0^T t\,f_n(t)\,\mathrm{d}t
&= \Bigl[t\,(F_n(t) - 1)\Bigr]_0^T - \int_0^T (F_n(t) - 1)\,\mathrm{d}t \\
&= -T\,(1 - F_n(T)) + \int_0^T (1 - F_n(t))\,\mathrm{d}t.
\end{aligned}
$$

Quand $T \to +\infty$, le membre de gauche tend vers $E[M_n]$, finie d'après Q2. Le terme de bord tend vers $0$ d'après Q3. L'intégrale de $1-F_n$ converge donc et l'on obtient

$$
\boxed{E[M_n] = \int_0^{+\infty} (1-F_n(t))\,\mathrm{d}t}
$$

> [!METHODE]
> Pour une variable positive à densité et d'espérance finie, choisir comme primitive la fonction de répartition diminuée de $1$. Une fois vérifié que le terme de bord tend vers $0$, on obtient l'espérance en intégrant la probabilité de dépassement.

### Q5
> [!INDICATION]
> Dans l'intégrale de Q4, poser $y = 1 - e^{-t}$ (c'est-à-dire $y = F(t)$, où $F$ est la fonction de répartition commune des $X_i$) : exprimer $\mathrm{d}t$ en fonction de $\mathrm{d}y$ et les bornes.

> [!INDICATION]
> Une fois le changement de variable effectué, reconnaître une somme géométrique finie dans le quotient et intégrer terme à terme.

#### Solution
Posons $y = 1 - e^{-t}$, soit $t = -\ln(1-y)$ et $\mathrm{d}t = \frac{\mathrm{d}y}{1-y}$.

Quand $t$ parcourt $[0,+\infty[$, $y$ parcourt $[0,1[$ :

$$
E[M_n] = \int_0^1 \frac{1 - y^n}{1-y}\,\mathrm{d}y
$$

Pour $0\leq y<1$, l'identité $1-y^n=(1-y)\sum_{k=0}^{n-1}y^k$ montre que le quotient se prolonge par continuité en $1$ avec la valeur $n$. On intègre cette somme finie terme à terme.

$$
\begin{aligned}
E[M_n] &= \int_0^1 \sum_{k=0}^{n-1} y^k\,\mathrm{d}y \\
       &= \sum_{k=0}^{n-1} \int_0^1 y^k\,\mathrm{d}y \\
       &= \sum_{k=0}^{n-1} \frac{1}{k+1}.
\end{aligned}
$$

$$
\boxed{E[M_n] = \sum_{k=1}^n \frac{1}{k}}
$$

> [!METHODE]
> Ici, $F_n(t)=F(t)^n$. Dans l'intégrale de $1-F_n(t)$, le changement de variable $y=F(t)$ ramène $[0,+\infty[$ sur $[0,1[$ et transforme la puissance en $y^n$.

> [!PIEGE]
> Ne pas oublier que $1 - F_n(t) = 1 - y^n$ (et non $1-y$) après la substitution : c'est $(1-e^{-t})^n = y^n$.

#### Compléments de cours — Exercice 1

**Inégalité de Bernoulli.** Pour $u \in [0,1]$ et $n \geq 1$ : $(1-u)^n \geq 1 - nu$, d'où $1-(1-u)^n \leq nu$. C'est l'outil qui contrôle $1-F_n(t)$ au voisinage de $+\infty$ (Q3).

**Intégration par parties et espérance.** Soit $M$ une variable positive d'espérance finie, de fonction de répartition $F$ et de densité $f$. Pour $T>0$, on a

$$
\int_0^T t f(t)\,\mathrm{d}t = -T(1-F(T)) + \int_0^T (1-F(t))\,\mathrm{d}t.
$$

Si $t(1-F(t)) \to 0$ (Q3), alors $E[M] = \int_0^{+\infty} (1-F(t))\,\mathrm{d}t$ (Q4). Pour la loi exponentielle de paramètre 1, cette condition est vérifiée. Pour le maximum, l'inégalité de Bernoulli la fournit.

**Somme géométrique finie.** $1 + y + \cdots + y^{n-1} = \frac{1-y^n}{1-y}$ pour $y \neq 1$, d'où $\int_0^1 \frac{1-y^n}{1-y}\,\mathrm{d}y = \sum_{k=1}^n \frac{1}{k}$ (Q5). On retrouve la majoration de Q2 puisque chacun des $n$ termes du nombre harmonique $H_n$ est inférieur ou égal à $1$.

## Exercice 2 — Trocs équilibrés

Cet exercice traduit un problème de « trocs équilibrés » en géométrie de $\mathbb{R}^{10}$ : Q1 exprime l'équilibre par une orthogonalité, Q2 montre que neuf trocs « en escalier » forment une famille libre, Q3a reprend la liberté comme hypothèse pour des trocs quelconques et en déduit par un argument de dimension que les deux vecteurs de prix sont colinéaires (donc tout autre troc est jugé pareil par les deux), et Q3b affine la conclusion (colinéaires, pas nécessairement égaux). **Rappel de cours** : dans $\mathbb{R}^p$ muni du produit scalaire usuel, $\dim V^\perp = p - \dim V$ ; une famille libre de $p-1$ vecteurs de $\mathbb{R}^p$ a un orthogonal de dimension 1 (une droite).

### Q1
> [!INDICATION]
> Que signifie « parfaitement équilibré en termes de prix » pour Xavier ? Écrire l'égalité entre la valeur totale des fruits donnés et celle des fruits reçus, en distinguant les $a_i < 0$ et les $a_i > 0$.

> [!INDICATION]
> Regrouper les deux sommes dans un même membre. Quel produit scalaire reconnaît-on ? Refaire le même raisonnement avec $y$.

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
> Pour montrer la liberté, supposer $\sum_j \lambda_j v_j = 0$ et lire les neuf premières coordonnées une à une. Chaque équation ne fait intervenir qu'un seul nouveau coefficient.

#### Solution
Dans la base canonique, $v_j = 2e_{j+1} - e_j$. En effet, Vanessa donne un fruit de type $j$ et reçoit deux fruits de type $j+1$, d'où

$$
v_{i,j} = \begin{cases}
-1 & \text{si } i=j, \\
2 & \text{si } i=j+1, \\
0 & \text{sinon}.
\end{cases}
$$

Supposons $\sum_{j=1}^9 \lambda_j v_j = 0$. La première coordonnée donne $-\lambda_1 = 0$.

Pour $2 \leq k \leq 9$, la coordonnée $k$ donne $2\lambda_{k-1} - \lambda_k = 0$. Par récurrence, $\lambda_1 = \cdots = \lambda_9 = 0$ (la dernière équation, $2\lambda_9 = 0$, est alors automatique). Donc

$$
\boxed{(v_1,\ldots,v_9) \text{ est libre}}
$$

**Variante.** Sur les neuf premières lignes, la matrice de colonnes $v_1,\ldots,v_9$ est triangulaire inférieure, de diagonale $(-1,\ldots,-1)$. Le système homogène correspondant a donc pour seule solution la solution nulle, ce qui prouve la liberté.

> [!METHODE]
> Pour une famille « en escalier », lire les coordonnées de $\sum \lambda_j v_j = 0$ dans l'ordre fait apparaître les $\lambda_j$ un par un. On peut aussi reconnaître un système triangulaire à diagonale sans zéro.

### Q3a
> [!INDICATION]
> Poser $V = \mathrm{Vect}(v_1,\ldots,v_9)$. Quelle est sa dimension d'après l'hypothèse de Q3, et quelle est donc la dimension de $V^\perp$ dans $\mathbb{R}^{10}$ ?

> [!INDICATION]
> D'après Q1, $x$ et $y$ appartiennent à $V^\perp$, et ils sont non nuls (coordonnées strictement positives). Que conclure dans un espace de dimension 1 ? Puis traduire « équilibré pour Xavier » pour un dixième troc $v_{10}$ et utiliser la colinéarité.

#### Solution
Posons $V = \mathrm{Vect}(v_1,\ldots,v_9)$. La forme particulière des trocs de Q2 n'est plus imposée. Par hypothèse, les neuf vecteurs sont libres, donc $\dim V = 9$. Il vient

$$
\dim V^\perp = 10 - 9 = 1
$$

Or $x, y \in V^\perp$ (Q1) et $x \neq 0$, $y \neq 0$ : deux vecteurs non nuls d'une droite vectorielle sont colinéaires :

$$
\boxed{\exists\,\lambda > 0,\quad y = \lambda x}
$$

Le facteur $\lambda$ est strictement positif car toutes les coordonnées de $x$ et $y$ le sont.

Pour un dixième troc $v_{10}$, on a $\langle y, v_{10}\rangle = \lambda\langle x, v_{10}\rangle$. Comme $\lambda \neq 0$, les deux produits scalaires s'annulent simultanément. D'après le critère de Q1,

$$
\boxed{v_{10} \text{ équilibré pour Xavier} \iff v_{10} \text{ équilibré pour Yasmine}}
$$

> [!METHODE]
> Argument de dimension classique : dans $\mathbb{R}^p$, $p-1$ vecteurs libres déterminent leur orthogonal, qui est une droite ; deux vecteurs non nuls de cette droite sont colinéaires.

### Q3b
> [!INDICATION]
> Relire la conclusion de Q3a : a-t-on $y = x$, ou seulement $y = \lambda x$ ? La colinéarité impose-t-elle $\lambda = 1$ ?

> [!INDICATION]
> Chercher neuf échanges libres qui consistent chacun à donner un fruit pour en recevoir un autre. Que se passe-t-il si tous les prix d'une grille sont multipliés par un même facteur positif ?

#### Solution
**Non.** Q3a donne seulement $y = \lambda x$ avec $\lambda > 0$, et rien n'impose $\lambda = 1$.

Prenons les neuf trocs $v_j=e_j-e_{10}$ pour $1\leq j\leq 9$. La famille est libre, car la coordonnée $j$ de $\sum_{k=1}^9\lambda_k v_k$ vaut $\lambda_j$.

Avec $x=(1,\ldots,1)$ et $y=(2,\ldots,2)=2x$, les prix sont strictement positifs et les deux grilles sont distinctes. Chaque troc est équilibré pour les deux grilles puisque

$$
\begin{aligned}
\langle x,v_j\rangle &= 1-1 = 0, \\
\langle y,v_j\rangle &= 2-2 = 0.
\end{aligned}
$$

Les deux grilles de prix peuvent donc différer d'un facteur d'échelle global.

$$
\boxed{\text{Non : on a seulement } y = \lambda x,\ \lambda > 0,\text{ et } \lambda \text{ peut être différent de } 1}
$$

> [!PIEGE]
> Ne pas conclure « $x = y$ » de la colinéarité : la question 3a ne livre que la proportionnalité. C'est exactement le rôle de la question 3b.

#### Compléments de cours — Exercice 2

**Traduction « équilibré = orthogonal ».** Si un échange est encodé par $a = (a_1,\ldots,a_p)$ (quantité nette reçue pour chaque type) et si les prix unitaires sont $x = (x_1,\ldots,x_p)$, l'équilibre signifie $\sum_i x_i a_i = 0$, c'est-à-dire $\langle x, a\rangle = 0$ (Q1).

**Liberté d'une famille « en escalier ».** Si la coordonnée $j$ de $v_j$ est non nulle et celle de chaque $v_{j'}$ avec $j'>j$ est nulle, les premières lignes de la matrice forment un bloc triangulaire inférieur à diagonale sans zéro. En Q2, il s'agit des neuf premières lignes. On résout alors le système par récurrence sur les coordonnées de $\sum_j \lambda_j v_j = 0$.

**Dimension de l'orthogonal.** Dans $\mathbb{R}^p$ muni du produit scalaire usuel, pour tout sous-espace $V$ : $\dim V + \dim V^\perp = p$. Ici $p = 10$ et $\dim V = 9$, donc $V^\perp$ est une droite (Q3a).

Si $x, y \in V^\perp \setminus \{0\}$, alors $y = \lambda x$. Ici $\lambda=y_1/x_1>0$ car les prix sont strictement positifs.

Un vecteur $v_{10}$ est orthogonal à $x$ si et seulement s'il l'est à $y$, d'où l'équivalence des jugements. Mais $\lambda = 1$ n'est pas imposé (Q3b).

## Bilan

**Méthodes à retenir** :

- **Probabilités** — Pour des variables indépendantes de même fonction de répartition $F$, le maximum a pour fonction de répartition $F_n=F^n$ (Q1).
  Pour ces variables positives, $E[M_n]\leq E[\sum_i X_i]$ (Q2).
  L'inégalité de Bernoulli $1-(1-u)^n \leq nu$ pour $u\in[0,1]$ contrôle la queue $1-F_n$ (Q3).
  L'intégration par parties avec $F_n-1$ donne $E[M_n] = \int_0^{+\infty}(1-F_n(t))\,\mathrm{d}t$ une fois le terme de bord éliminé (Q4).
  Le changement de variable $y = F(t)$ puis la somme géométrique finie donnent $E[M_n] = H_n = \sum_{k=1}^n 1/k$ (Q5).
- **Algèbre linéaire** — « Équilibré » se traduit par $\langle x, v_j\rangle = 0$ (Q1 de l'exercice 2).
  Une famille « en escalier » est libre par lecture coordonnée par coordonnée ou par résolution d'un système triangulaire (Q2).
  La formule $\dim V^\perp = p - \dim V$ ramène Q3a à de la colinéarité dans une droite, sans imposer l'égalité des vecteurs (Q3b).

**Pré-requis à revoir** : fonction de répartition et densité, indépendance, inégalité de Bernoulli, intégration par parties et croissances comparées, changement de variable, séries géométriques finies, produit scalaire usuel de $\mathbb{R}^p$, orthogonal, rang d'une famille, dimension de l'orthogonal, colinéarité.

**Questions classiques transposables** : Q1–Q4 de l'exercice 1 (max de lois usuelles, formule $E[M]=\int(1-F)$) ; Q5 (somme harmonique) ; Q1–Q3 de l'exercice 2 (traduction orthogonalité, liberté par escalier, colinéarité par dimension) — un grand classique d'oral sur les « grilles de prix proportionnelles ».
