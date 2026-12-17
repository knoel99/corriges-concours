# B/L · Mathématiques · 15 juin 2023 · Planche 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

La préparation dure 90 minutes. Pour les 10 à 15 minutes initiales conseillées, on peut présenter les deux intégrations par parties, puis donner la somme de ligne et la différence des coefficients qui suffisent à décrire les puissances. Les deux exercices sont à présenter dans l’ordre choisi.

## Exercice 1 · Une variable de loi exponentielle

Les trois questions sont indépendantes. La variable $X$ suit la loi exponentielle de taux 2, de densité $2e^{-2x}$ pour $x\ge0$ et nulle ailleurs.

### Question 1.1

> [!INDICATION]
> Reconnaître le paramètre de taux de la loi exponentielle.

#### Solution

L’énoncé demande de rappeler les valeurs. Pour une loi exponentielle de paramètre $\lambda$, l’espérance vaut $1/\lambda$ et la variance $1/\lambda^2$. En remplaçant $\lambda$ par 2, on obtient respectivement $1/2$ et $1/4$.

### Question 1.2

> [!INDICATION]
> Factoriser le trinôme puis utiliser le support de la variable.

#### Solution

Le trinôme $x^2-4x+3$ s’annule en 1 et 3 et est positif à l’extérieur de ces racines. Les deux événements $X\le1$ et $X\ge3$ sont disjoints. Pour $t\ge0$, la loi donne $\mathbb P(X>t)=e^{-2t}$. Comme $\mathbb P(X=3)=0$, on peut sommer $1-e^{-2}$ et $e^{-6}$.

### Question 1.3

> [!INDICATION]
> Introduire les intégrales du sinus et du cosinus avec le même poids exponentiel. Intégrer ce poids à chaque intégration par parties.

#### Solution

La formule de transfert donne $\mathbb E(\sin X)=2\int_0^\infty e^{-2x}\sin x\,dx$. Notons $I$ l’intégrale sans le facteur 2. Sur un intervalle fini, intégrons $e^{-2x}$ et dérivons $\sin x$. Le terme de bord tend vers zéro quand la borne supérieure tend vers l’infini, et vaut zéro en $0$. Il reste $I=J/2$ avec $J=\int_0^\infty e^{-2x}\cos x\,dx$.

Pour fermer le calcul, intégrons encore $e^{-2x}$, cette fois en dérivant le cosinus. Le terme de bord $[-e^{-2x}\cos(x)/2]_0^\infty$ vaut $1/2$, et la dérivée du cosinus fournit le signe moins dans $J=1/2-I/2$. Les passages à l’infini sont permis car les deux intégrandes sont dominés en valeur absolue par $e^{-2x}$. Il vient $5I=1$ et l’espérance vaut $2/5$.

## Exercice 2 · Puissances de matrices à deux coefficients

Pour $n\ge1$, $E$ désigne l’ensemble des matrices réelles de taille $n+1$ dont les coefficients diagonaux valent tous $a$ et les autres tous $b$. À partir de 2.3a, chaque ligne de $M$ a une somme égale à 1 et ses coefficients sont positifs ou nuls.

### Question 2.1

> [!INDICATION]
> Séparer la diagonale et les coefficients hors diagonale.

#### Solution

La matrice $I$ permet de régler le coefficient diagonal $a$ sans changer les autres. La matrice $K$, nulle sur la diagonale et égale à 1 ailleurs, permet de régler $b$. Ainsi toute matrice s’écrit $aI+bK$, et réciproquement toute combinaison de $I,K$ a la forme requise. Cela prouve déjà que $E$ est un sous-espace. La décomposition est unique en lisant une case diagonale et une autre hors diagonale. On a donc une base à deux éléments.

### Question 2.2

> [!INDICATION]
> Dans le produit de deux matrices de cette forme, séparer une case diagonale et une case hors diagonale.

#### Solution

Supposons que la puissance de rang $k$ ait déjà une diagonale constante $a_k$ et une valeur commune $b_k$ ailleurs. À la case $(i,i)$, la somme de produits met en jeu $a_ka_1$ pour l’indice $i$, puis $n$ fois $b_kb_1$. À la case $(i,j)$ où $i\ne j$, l’indice $i$ donne $a_kb_1$, l’indice $j$ donne $b_ka_1$, et chacun des $n-1$ indices restants donne $b_kb_1$. On obtient $a_{k+1}=a_ka_1+nb_kb_1$ et $b_{k+1}=a_kb_1+b_ka_1+(n-1)b_kb_1$. Comme $M^0=I$ est de cette forme, la propriété vaut à tous les rangs.

### Question 2.3a

> [!INDICATION]
> Soustraire les deux formules de produit et factoriser par la différence des coefficients de M.

#### Solution

Dans la différence, les $nb_kb_1$ de la première ligne et les $(n-1)b_kb_1$ de la seconde laissent un exemplaire de $b_kb_1$. En regroupant les termes qui portent $a_k$ puis $b_k$, on trouve $(a_k-b_k)(a_1-b_1)$. Ainsi les écarts successifs forment une suite géométrique de raison $d=a_1-b_1$, initialisée par $a_0-b_0=1$.

### Question 2.3b

> [!INDICATION]
> Déduire de la somme des lignes l’intervalle des valeurs de la raison. Examiner les deux extrémités de module un.

#### Solution

Les hypothèses $a_1+nb_1=1$ et $a_1,b_1\ge0$ donnent $0\le b_1\le1/n$. La raison géométrique vaut alors $d=1-(n+1)b_1$. Ses valeurs extrêmes sont $1$ et $-1/n$. Dès que $-1<d<1$, l’écart tend vers zéro. Si $d=1$, on a $b_1=0$ et $M=I$, donc l’écart vaut toujours 1. Pour que $d=-1$, il faut $n=1$ et $b_1=1$, d’où $a_1=0$. L’écart est alors $(-1)^k$. Ces deux cas sont signalés dans le rapport du jury.

### Question 2.4a

> [!INDICATION]
> Observer la somme des coefficients sur une ligne de la matrice et sur une ligne de ses puissances.

#### Solution

Toutes les lignes de $M$ ont la même somme, fixée à 1. Multiplier $M$ par la colonne de 1 restitue cette colonne, donc appliquer $M$ successivement la laisse fixe. La même opération avec $M^k$ calcule ses sommes de lignes, toutes égales à $a_k+nb_k$. Cette quantité est donc exactement 1 pour chaque $k\ge0$.

### Question 2.4b

> [!INDICATION]
> Résoudre en a et b à partir de la somme conservée et de la différence géométrique. Reprendre les deux exceptions.

#### Solution

Soustrayons la relation $a_k-b_k=d^k$ de la somme $a_k+nb_k=1$. On obtient $(n+1)b_k=1-d^k$. En rajoutant $d^k$, on trouve $a_k=(1+nd^k)/(n+1)$. Ainsi, quand $|d|<1$, toutes les cases convergent vers $1/(n+1)$. La matrice limite remplace chaque coordonnée d’un vecteur par la moyenne de ses coordonnées.

![Écart entre coefficients diagonaux et hors diagonale au rang k. Les points représentent les puissances de quatre raisons possibles.](figures/ecarts-des-coefficients.svg)

Si $d=1$, les coefficients restent $a_k=1,b_k=0$, donc la limite est $I$. Si $d=-1$, le format est $2\times2$ et les coefficients alternent entre $(1,0)$ et $(0,1)$. Les sous-suites paires et impaires ont des limites différentes. La suite des matrices ne converge pas.

## Bilan

L’intégration par parties fait réapparaître la même intégrale et donne une équation pour l’espérance. Dans le second exercice, deux nombres suffisent à déterminer les puissances de la matrice. La somme de ligne reste fixe et la différence suit une progression géométrique.
