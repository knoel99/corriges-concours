# B/L · Mathématiques · 19 juin 2023 · Planche 2 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pour la première question, dessiner plusieurs graphes de chaque famille dans le plan des données. Dans le premier exercice, conserver les deux équations d’orthogonalité au tableau, car elles réapparaissent dans les dérivées. Pour le second, identifier le centre et la variance de la moyenne.

## Exercice 1 · La droite des moindres carrés

Pour $n\ge1$, le vecteur $y=(y_0,\dots,y_n)$ représente la ligne brisée reliant les points $(j,y_j)$. Posons $u=(1,\dots,1)$ et $w=(0,1,\dots,n)$ dans l’espace euclidien usuel $\mathbb R^{n+1}$.

### Question 1.1

> [!INDICATION]
> Écrire la coordonnée de rang $j$ d’un multiple de chacun des deux vecteurs.

#### Solution

Au rang $j$, le vecteur $tu$ vaut $t$, tandis que $tw$ vaut $tj$. Après interpolation on obtient, pour $0\le x\le n$, les fonctions constantes $x\mapsto t$ dans la première famille et les fonctions linéaires $x\mapsto tx$ dans la seconde. Chaque famille est une droite de l’espace des vecteurs. Le dessin présente plusieurs graphes individuels pour chacune.

![Pour n égal à 3, les deux panneaux montrent respectivement les multiples de u et de w pour les facteurs 1, 0 et −1.](figures/familles-de-graphes.svg)

### Question 1.2

> [!INDICATION]
> Pour obtenir le projeté, rendre le résidu orthogonal au vecteur constant.

#### Solution

Le projeté appartient à la droite des constantes. Son unique coordonnée libre est le niveau $c$ de la droite horizontale. La somme des écarts $y_j-c$ doit être nulle par orthogonalité à $u$. Cette condition donne $c=\bar y=(\sum_j y_j)/(n+1)$ et le vecteur cherché est $\bar y u$.

### Question 1.3

> [!INDICATION]
> Traduire l’orthogonalité aux deux générateurs. Identifier la matrice des produits scalaires.

#### Solution

Dans la décomposition demandée, $z=y-\alpha u-\beta w$. Pour que $z$ soit orthogonal au plan, il faut et il suffit d’avoir $\langle z,u\rangle=\langle z,w\rangle=0$. En notant $S_1=\sum_{j=0}^n j$ et $S_2=\sum_{j=0}^n j^2$, cela s’écrit
$$
(n+1)\alpha+S_1\beta=\sum_{j=0}^n y_j,\qquad
S_1\alpha+S_2\beta=\sum_{j=0}^n j y_j.
$$
Le déterminant est $(n+1)S_2-S_1^2$. Cauchy–Schwarz donne une inégalité stricte $S_1^2<\|u\|^2\|w\|^2=(n+1)S_2$, car $u$ et $w$ ne sont pas proportionnels pour $n\ge1$. L’inversibilité assure l’existence et l’unicité sans qu’il soit nécessaire de calculer les deux coefficients.

### Question 1.4

> [!INDICATION]
> Comparer les deux dérivées partielles aux deux conditions d’orthogonalité déjà établies.

#### Solution

Chaque carré dérivé par rapport à $a$ donne $2(a+bj-y_j)$, et par rapport à $b$ donne $2j(a+bj-y_j)$. Les deux sommes s’annulent si et seulement si $y-au-bw$ est orthogonal au plan des graphes affines. On retrouve exactement les deux équations de la question 3, donc un seul point critique $(\alpha,\beta)$. Le vecteur $\alpha u+\beta w$ est le projeté orthogonal de $y$ sur ce plan. Pour tout autre vecteur $au+bw$ du plan, le théorème de Pythagore ajoute au carré de la distance minimale le terme strictement positif $\|(\alpha-a)u+(\beta-b)w\|^2$. Le graphe du projeté est donc la droite de régression aux moindres carrés pour les points $(j,y_j)$.

## Exercice 2 · Estimer un paramètre de Poisson

Les variables $X_1,\ldots,X_n$ sont indépendantes et de même loi de Poisson de paramètre $\lambda>0$. On note $M_n=(X_1+\cdots+X_n)/n$.

### Question 2.1

> [!INDICATION]
> Dans une variance, le facteur $1/n$ sort au carré.

#### Solution

Une loi de Poisson de paramètre $\lambda$ a moyenne et variance $\lambda$. La somme des $n$ variables a pour moyenne $n\lambda$ par linéarité et pour variance $n\lambda$ par indépendance. Diviser la somme par $n$ divise sa moyenne par $n$ et sa variance par $n^2$. On trouve respectivement $\lambda$ et $\lambda/n$.

### Question 2.2

> [!INDICATION]
> Partir de la série définissant l’espérance. Les trois premiers indices ne contribuent pas.

#### Solution

Pour $k=0,1,2$, le produit $k(k-1)(k-2)$ est nul. Pour $k\ge3$, le quotient de ce produit par $k!$ vaut $1/(k-3)!$. En sommant avec les masses de la loi de Poisson et en posant $j=k-3$, l’espérance devient $\lambda^3 e^{-\lambda}\sum_{j\ge0}\lambda^j/j!=\lambda^3$. La convergence suit de celle de l’exponentielle.

### Question 2.3a

> [!INDICATION]
> Identifier l’événement complémentaire en gardant les inégalités strictes aux bonnes places.

#### Solution

La borne inférieure $M_n-a\le\lambda$ et la borne supérieure $\lambda\le M_n+a$ disent ensemble que la distance de $\lambda$ au centre $M_n$ est inférieure ou égale à $a$. Les bords de l’intervalle sont inclus. L’échec correspond donc à une distance strictement supérieure à $a$ et il doit avoir probabilité au plus $1-99/100=1/100$.

### Question 2.3b

> [!INDICATION]
> Employer la variance de la moyenne pour borner la probabilité d’un grand écart.

#### Solution

La moyenne $M_n$ est centrée autour de $\lambda$ avec variance $\lambda/n$. L’inégalité de Bienaymé–Tchebychev contrôle d’abord l’événement $|M_n-\lambda|\ge a$, qui contient celui de la question 3a. Imposer $\lambda/(na^2)\le1/100$ suffit. On peut donc choisir $a=10\sqrt{\lambda/n}$.

### Question 2.4

> [!INDICATION]
> Remplacer le paramètre inconnu par sa plus grande valeur autorisée dans la borne sur la demi-largeur.

#### Solution

On cherche une constante qui fonctionne simultanément pour tout $0<\lambda\le100$. La demi-largeur précédente s’écrit $(10\sqrt\lambda)/\sqrt n$ et son numérateur est au plus $100$. Avec $b=100$, la probabilité d’échec est donc au plus $\lambda/b^2\le100/10000=1/100$ pour tout $n\ge1$.

## Bilan

La droite des moindres carrés s’obtient en projetant le vecteur des observations sur le plan des graphes affines. Dans la borne probabiliste, seule la variance de la moyenne est nécessaire pour obtenir une garantie uniforme dès que le paramètre est majoré.
