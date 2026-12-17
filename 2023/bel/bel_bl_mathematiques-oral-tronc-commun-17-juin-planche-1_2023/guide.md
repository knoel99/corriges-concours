# B/L · Mathématiques · 17 juin 2023 · Planche 1 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · vitesse non renseignée | 02/12/2026 | — |

## Préparation à l’oral

Une paire de blocs de $k$ coordonnées permet de calculer les trois projections au tableau. Pour le second exercice, marquer la valeur centrale sur la liste des issues avant de regrouper les probabilités. Le rapport du jury signale que l’obstruction en dimension impaire et les deux calculs de probabilité ou d’espérance ont demandé le plus de travail.

## Exercice 1 · Trois projections successives

Lorsque $n=2k$, notons $(x,y)$ les deux blocs de $k$ coordonnées dans la base $(e_1,\ldots,e_{2k})$ de l’énoncé. Les espaces $E_1$ et $E_2$ correspondent respectivement à $y=0$ et à $x=0$. Les vecteurs $e'_i=e_i+e_{k+i}$ engendrent la diagonale $E_3=\{(z,z)\mid z\in\mathbb R^k\}$.

### Question 1.1a

> [!INDICATION]
> Séparer les coordonnées liées aux premiers vecteurs de base de celles liées aux derniers.

#### Solution

On a $(x,y)=(x,0)+(0,y)$ avec le premier terme dans $E_1$, le second dans $E_2$. Un vecteur appartenant aux deux aurait ses deux blocs nuls. Ainsi la somme est tout l’espace et l’intersection est réduite au vecteur nul, d’où $\mathbb R^{2k}=E_1\oplus E_2$.

### Question 1.1b

> [!INDICATION]
> Retrouver chacun des anciens vecteurs de base à partir de la famille proposée.

#### Solution

La famille contient déjà $e_1,\ldots,e_k$. Elle permet aussi de former $e_{k+i}=e'_i-e_i$ pour chaque $i$. Elle engendre donc $\mathbb R^{2k}$ et possède exactement $2k$ éléments. C’est une base. En séparant ses deux groupes de $k$ vecteurs, l’unicité des coordonnées donne $\mathbb R^{2k}=E_1\oplus E_3$. Dans la notation par blocs, on retrouve la décomposition unique $(x,y)=(x-y,0)+(y,y)$.

### Question 1.1c

> [!INDICATION]
> Pour chaque application, le point d’arrivée appartient à l’image et le déplacement jusqu’à ce point appartient à la direction de projection.

#### Solution

Pour $u$, le point cherché sur $E_2$ garde la deuxième coordonnée, donc $u(x,y)=(0,y)$. Pour $v$, le déplacement est dans $E_2$, donc le premier bloc reste $x$. Le seul point de $E_3$ convenable est $(x,x)$. Pour $w$, soustrayons le vecteur diagonal $(y,y)$ pour que le second bloc disparaisse. Il reste $w(x,y)=(x-y,0)$. Avec des blocs de taille $k$ et $I$ la matrice identité, cela donne, dans l’ordre $u,v,w$,
$$
\begin{pmatrix}0&0\\0&I\end{pmatrix},\qquad
\begin{pmatrix}I&0\\I&0\end{pmatrix},\qquad
\begin{pmatrix}I&-I\\0&0\end{pmatrix}.
$$

![Dans le cas k égal à un, les pointillés relient P à ses trois projections selon les directions prescrites.](figures/trois-projections.svg)

### Question 1.1d

> [!INDICATION]
> Identifier dans les formules précédentes les vecteurs atteints et ceux envoyés sur zéro.

#### Solution

L’application $u$ atteint tous les $(0,y)$ et s’annule exactement sur les $(x,0)$. L’application $v$ atteint tous les $(x,x)$ et s’annule quand $x=0$. Enfin $w$ atteint tous les $(z,0)$, par exemple en partant de $(z,0)$, et s’annule quand $x=y$. Ainsi l’image de $u$ et le noyau de $v$ sont $E_2$, l’image de $v$ et le noyau de $w$ sont $E_3$, l’image de $w$ et le noyau de $u$ sont $E_1$.

### Question 1.2

> [!INDICATION]
> Le théorème du rang donne trois équations. Comparer les rangs avant de chercher à construire des applications.

#### Solution

Supposons que de tels endomorphismes existent. Écrivons $r_u,r_v,r_w$ pour les dimensions de leurs images. De $\operatorname{Im}u=\ker v$ on tire $r_u=n-r_v$. Les deux autres égalités donnent $r_v=n-r_w$ et $r_w=n-r_u$. Les premières imposent $r_u=r_w$, puis la dernière donne $n=2r_u$. Un entier impair ne peut être le double d’une dimension entière. L’hypothèse conduit donc à une contradiction pour tous les endomorphismes, y compris ceux qui ne sont pas des projections.

## Exercice 2 · Symétrie d’une loi binomiale

La variable $X_n$ compte les succès au cours de $n\ge1$ essais indépendants de probabilité $1/2$.

### Question 2.1a

> [!INDICATION]
> Examiner ce que devient une sélection de $j$ éléments quand on marque les éléments qui restent.

#### Solution

Toute partie de $j$ éléments possède un complémentaire de $n-j$ éléments. L’opération est sa propre réciproque, donc réalise une bijection entre les deux collections, même lorsque $j=0$ ou $j=n$. Ainsi $\binom nj=\binom n{n-j}$.

### Question 2.1b

> [!INDICATION]
> Comparer d’abord les deux événements stricts de part et d’autre du seuil. Une valeur peut rester isolée.

#### Solution

La loi $\mathbb P(X_n=j)=2^{-n}\binom nj$ et la question précédente donnent des masses égales en $j$ et $n-j$. Les deux côtés stricts de $n/2$ ont donc même probabilité. Si $n$ est impair, aucune issue ne se trouve au seuil. Chacun des côtés porte $1/2$ et $\mathbb P(X_n\le n/2)=1/2$.

Si $n$ est pair, l’issue centrale porte $p=2^{-n}\binom n{n/2}$. La partie strictement sous le seuil porte $(1-p)/2$. Puisque la question inclut l’égalité, on ajoute toute la masse centrale. Le résultat vaut
$$
\frac{1-p}{2}+p=\frac12+\frac1{2^{n+1}}\binom n{n/2}.
$$
Pour $n=2$, on retrouve $3/4$, car seul le résultat de deux succès sur deux dépasse le seuil.

### Question 2.2a

> [!INDICATION]
> Représenter $i$ sur le cercle unité et observer ce que la puissance fait à son argument.

#### Solution

Le nombre $i$ a module $1$ et argument $\pi/2$. Pour tout entier $j$, positif, nul ou négatif, $i^j=\exp(ij\pi/2)$. La formule d’Euler donne $\operatorname{Re}(i^j)=\cos(j\pi/2)$.

### Question 2.2b

> [!INDICATION]
> Remplacer le cosinus par une partie réelle et reconnaître un développement binomial dans la somme complexe.

#### Solution

Le coefficient de $i^j$ dans la moyenne est la probabilité réelle $2^{-n}\binom nj$. Comme la somme est finie, on peut prendre la partie réelle une fois tous les termes réunis. Le binôme donne
$$
\mathbb E\bigl(\cos(\pi X_n/2)\bigr)
=2^{-n}\operatorname{Re}\left(\sum_{j=0}^n\binom nj i^j\right)
=2^{-n}\operatorname{Re}\bigl((1+i)^n\bigr).
$$
Or $1+i=\sqrt2\,\exp(i\pi/4)$. En élevant cette expression à la puissance $n$, puis en prenant la partie réelle, on obtient $2^{-n/2}\cos(n\pi/4)$.

## Bilan

Les trois rangs rendent compte de l’obstruction de parité du premier exercice. Dans le second, les issues symétriques ont la même masse. L’issue centrale, lorsqu’elle existe, explique à elle seule l’écart de la probabilité cherchée à $1/2$.
