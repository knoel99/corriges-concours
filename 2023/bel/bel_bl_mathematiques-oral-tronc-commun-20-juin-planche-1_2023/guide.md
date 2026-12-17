# B/L · Mathématiques · 20 juin 2023 · Planche 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Pour la première fonction, écrire séparément le domaine, la dérivée et les quatre limites. Pour l’algèbre, distinguer la base des antécédents et celle des images. Le jury identifie le cas où le paramètre tend vers 1 comme la difficulté de la dernière question.

## Exercice 1 · Signe d’une différence exponentielle

On étudie la fonction $f(x)=x-e^{-1/x}$ et le signe de sa dérivée.

### Question 1.1

> [!INDICATION]
> Sur quel intervalle le carré conserve-t-il l’ordre ?

#### Solution

Le carré est strictement croissant sur les réels positifs. De $2<e$ on déduit $4<e^2$. La fonction inverse est strictement décroissante sur ce même intervalle, donc $1/e^2<1/4$.

### Question 1.2

> [!INDICATION]
> Examiner d’abord l’exposant à chaque extrémité des deux intervalles de définition.

#### Solution

Le quotient $-1/x$ interdit la seule valeur $0$. Aux deux infinis, $-1/x$ tend vers $0$, donc $e^{-1/x}$ tend vers $1$. Ainsi la limite de $f$ vaut $-\infty$ à gauche et $+\infty$ à droite à l’infini. Près de zéro, le signe de $x$ devient déterminant. Par valeurs négatives, l’exponentielle diverge vers $+\infty$, donc $f\to-\infty$. Par valeurs positives, ses deux termes tendent vers zéro, donc $f\to0$.

### Question 1.3

> [!INDICATION]
> Calculer séparément la dérivée de l’exposant et celle de sa composée avec l’exponentielle.

#### Solution

La fonction inverse est de classe $C^1$ sur chacun des deux intervalles du domaine, et l’exponentielle est de classe $C^1$ sur $\mathbb R$. Ces propriétés se conservent par composition et par différence. Comme $(-1/x)'=1/x^2$, on obtient $f'(x)=1-(1/x)^2\exp(-1/x)$. Le choix $g(t)=t^2e^{-t}$ fournit la forme demandée.

### Question 1.4

> [!INDICATION]
> Factoriser la dérivée de g et comparer sa valeur au maximum de sa branche positive au niveau 1.

#### Solution

En dérivant $t^2e^{-t}$, on obtient $g'(t)=e^{-t}t(2-t)$. Le facteur exponentiel est toujours positif. Le signe est donc négatif avant $0$, positif entre $0$ et $2$, puis négatif après $2$. On calcule $g(0)=0$ et $g(2)=4e^{-2}$. À gauche, $t^2$ et $e^{-t}$ divergent vers $+\infty$. À droite, $t^2/e^t\to0$. Ces valeurs et les sens de variation sont reportés dans le tableau. La continuité et la décroissance stricte sur $]-\infty,0]$ donnent une unique solution du niveau $1$ dans cet intervalle. Sur $[0,+\infty[$, le maximum est $4e^{-2}<1$ par la question 1, ce qui exclut toute autre solution.

![Variations de g sur la droite réelle. Le sommet de la branche positive a pour valeur 4e⁻².](figures/variations-g.svg)

### Question 1.5

> [!INDICATION]
> Utiliser la position de g par rapport à 1 lorsque son argument est positif.

#### Solution

Si $x>0$ alors $1/x>0$, et la partie positive du tableau de $g$ reste strictement sous le niveau $1$. Il vient $f'(x)>0$. La stricte croissance et la limite nulle au bord donnent le résultat. Plus précisément, $0\le f(x/2)<f(x)$, la première inégalité venant de la limite en $0^+$ et de la croissance.

## Exercice 2 · Rang d’une matrice aléatoire

L’endomorphisme $u$ a pour matrice $M$ dans la base canonique $(e_i)$ de $\mathbb R^n$. À la ligne $i$, tous les coefficients situés à partir de la diagonale valent $a_i$, ceux à sa gauche sont nuls.

### Question 2.1

> [!INDICATION]
> Retrouver chaque vecteur canonique en additionnant les différences successives.

#### Solution

On a $e'_1=e_1$, puis $e'_1+e'_2=e_2$, et toutes les sommes successives vérifient $\sum_{i=1}^j e'_i=e_j$. Tous les éléments de la base canonique sont ainsi dans le sous-espace engendré. Une famille génératrice ayant exactement $n$ vecteurs dans $\mathbb R^n$ est une base.

### Question 2.2

> [!INDICATION]
> Comparer les colonnes consécutives de M.

#### Solution

La première colonne contient seulement $a_1$ en haut, donc $u(e'_1)=a_1e_1$. Dans les colonnes $j$ et $j-1$, les $j-1$ premières entrées coïncident et toutes les entrées après $j$ sont nulles. Pour leur différence il reste exactement $a_j$ au rang $j$. Par linéarité, $u(e'_j)=u(e_j)-u(e_{j-1})=a_j e_j$.

### Question 2.3

> [!INDICATION]
> Exprimer un antécédent dans la nouvelle base, puis son image dans la base canonique.

#### Solution

La base des $e'_j$ permet de choisir indépendamment chaque coefficient $t_j$. Dans l’image, la coordonnée $j$ vaut $a_jt_j$. Elle est libre si $a_j\ne0$ et forcée à zéro sinon. Une base de l’image est donc la famille des $e_j$ correspondant aux coefficients non nuls. À l’inverse, dans un vecteur du noyau, les seuls $t_j$ libres correspondent aux coefficients nuls. Les $e'_j$ correspondants en donnent une base. Si $r$ coefficients sont non nuls, les dimensions sont $r$ pour l’image et $n-r$ pour le noyau. Une famille vide convient pour l’espace nul.

### Question 2.4

> [!INDICATION]
> Interpréter le rang comme un nombre de succès.

#### Solution

Le rang compte les indices $j$ pour lesquels $a_j=1$. L’indépendance et le même paramètre $p$ donnent pour ce compte une loi binomiale $\mathcal B(n,p)$, de moyenne $np$. Aux extrémités, le rang est toujours $0$ lorsque $p=0$ et toujours $n$ lorsque $p=1$.

### Question 2.5

> [!INDICATION]
> Écrire la probabilité d’un rang maximal, puis étudier son logarithme lorsque le paramètre limite vaut un.

#### Solution

Pour chaque $n$, on doit obtenir $n$ succès indépendants de paramètre $p_n$, donc la probabilité cherchée est $(\alpha-\beta n^{-\gamma})^n$. Si $\alpha<1$, elle est comprise entre $0$ et $\alpha^n$, qui tend vers zéro. Si $\alpha=1$, la base tend vers un et ne suffit plus à déterminer la limite. Pour $n$ assez grand, elle est strictement positive. Posons $h_n=\beta n^{-\gamma}$. Comme $\log(1-h_n)/(-h_n)\to1$, le logarithme de la probabilité est équivalent à $-\beta n^{1-\gamma}$. Il tend vers $-\infty$ si $\gamma<1$, vers $-\beta$ si $\gamma=1$, et vers $0$ si $\gamma>1$. Les trois probabilités limites sont donc respectivement $0$, $e^{-\beta}$ et $1$.

## Bilan

Les variations de la fonction auxiliaire répondent à la question de signe sur le demi-axe positif. Après changement de base dans les antécédents, le rang aléatoire se lit par un simple comptage des coefficients non nuls.
