# ENS MP — Mathématiques-informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve ULC 523, commune en MP aux ENS de Paris, Lyon et Cachan, dure **quatre heures** et comporte **26 questions**. Elle part d’un problème de comparaison. À total égal, comment distinguer une répartition uniforme d’une répartition qui concentre beaucoup de poids sur quelques coordonnées ? La majoration donne une réponse à partir des sommes des plus grandes valeurs.

- **Préliminaires.** Les trois premières questions expliquent comment lire les inégalités dans les deux sens et identifier le vecteur le moins dispersé.
- **Matrices doublement stochastiques.** On construit les transferts reliant deux vecteurs, puis on décompose une matrice en combinaison convexe de permutations. Q2.5 et Q2.8 sont les deux démonstrations les plus longues de la partie.
- **Applications aux graphes.** Les transferts deviennent des échanges de couleurs. L’étude des tournois aboutit à un algorithme de construction dont le tri est le point délicat.
- **Schur-croissance et polygones.** La convexité permet de comparer des aires, des longueurs d’arcs et un moment de rotation. On peut aborder cette partie en admettant Q2.6.

**Organisation possible.** Réserver 20 minutes aux préliminaires, 90 aux matrices, 55 aux graphes, 60 à la dernière partie et 15 à la relecture. En cas de blocage en Q2.8, on peut utiliser son équivalence pour Q2.9. Q3.1, Q3.4 et Q3.5 sont accessibles indépendamment de la décomposition de Birkhoff.

**Notations.** On travaille avec des vecteurs lignes de taille $n\ge 2$. On note $e_i$ le vecteur de base de rang $i$ et $e$ le vecteur dont toutes les coordonnées valent 1.

Le tri décroissant de $z$ est noté $z^\downarrow$. Les vecteurs déjà triés dans ce sens forment $\mathbb D^n$.

On note $S_k(z)$ la somme des $k$ premières coordonnées de $z$ dans leur ordre actuel. Par convention $S_0(z)=0$. On pose

$$L_k(z)=S_k(z^\downarrow).$$

Cette somme des $k$ plus grandes coordonnées est le maximum des sommes sur les parties à $k$ indices. En effet, remplacer un terme retenu par un terme plus grand ne diminue pas la somme. Ainsi $y\preccurlyeq x$ signifie que $L_k(y)\le L_k(x)$ à chaque rang, avec égalité au dernier.

## 1 — Préliminaires

**Rappel de cours.** Une relation d’ordre est réflexive, transitive et antisymétrique. L’antisymétrie signifie que deux éléments comparables dans les deux sens sont égaux. La relation étudiée ici se lit après tri décroissant, alors que l’égalité de deux vecteurs tient compte des positions.

Pour l’exemple de la première page, on obtient le tableau suivant.

| Vecteur | Tri décroissant | Sommes successives |
| --- | --- | --- |
| $(3,-8,1,1)$ | $(3,1,1,-8)$ | $3,\ 4,\ 5,\ -3$ |
| $(2,-2,-5,2)$ | $(2,2,-2,-5)$ | $2,\ 4,\ 2,\ -3$ |

La seconde ligne est majorée par la première. Le total peut être négatif.

### Q1.1

> [!INDICATION]
> Examiner séparément la réflexivité, la transitivité et l’antisymétrie. Quelle information le tri fait-il perdre ?

> [!INDICATION]
> Si deux suites ont les mêmes sommes partielles à chaque rang, comparer les sommes aux rangs consécutifs.

#### Solution

La réflexivité et la transitivité résultent des comparaisons des $L_k$. Deux vecteurs qui se majorent mutuellement ont les mêmes $L_k$. Par différences successives,

$$z_k^\downarrow=L_k(z)-L_{k-1}(z).$$

Les deux vecteurs triés sont donc égaux. Dans $\mathbb D^n$, ils coïncident avec les vecteurs initiaux, d’où l’antisymétrie. Dans $\mathbb R^n$, les vecteurs distincts $e_1$ et $e_2$ ont le même tri et se majorent mutuellement. **La relation est un ordre sur $\mathbb D^n$. Sur $\mathbb R^n$, l’antisymétrie échoue.**

> [!PIEGE]
> La double majoration détermine les valeurs avec leurs multiplicités. Par exemple, $(3,1,1)$ et $(1,3,1)$ donnent les mêmes sommes triées, mais leur première coordonnée diffère.

### Q1.2

> [!INDICATION]
> Écrire le total en séparant les $k+1$ derniers termes du vecteur décroissant. Repérer le nombre de termes du premier groupe.

#### Solution

Notons $B_m(z)$ la somme des $m$ plus petites coordonnées. Pour tout $m$ de 1 à $n$,

$$B_m(z)=S_n(z)-L_{n-m}(z).$$

À totaux égaux, soustraire les sommes de tête aux totaux renverse les inégalités, et l’opération est réversible. Ainsi $y\preccurlyeq x$ équivaut à **l’égalité des totaux** assortie, pour chaque $k$ de 0 à $n-2$, de l’inégalité

$$\boxed{B_{k+1}(y)\ge B_{k+1}(x)}.$$

C’est la condition de l’énoncé puisque

$$B_{k+1}(z)=\sum_{i=0}^{k} z^\downarrow_{n-i}.$$

> [!METHODE]
> Le choix du sens de lecture dépend de la question. Pour majorer un maximum, lire depuis la tête du vecteur décroissant. Pour minorer un minimum, lire depuis la fin. Dans un tournoi, le comptage des rencontres internes donnera justement des minorations.

### Q1.3

> [!INDICATION]
> Comparer la moyenne du premier groupe à celle du second en coupant le vecteur décroissant après le rang $k$. Où se place la moyenne de toutes les coordonnées ?

#### Solution

Pour $1\le k<n$, la moyenne des $k$ plus grandes coordonnées domine celle des autres, donc la moyenne générale, qui vaut 1. Ainsi $L_k(x)\ge k$. Or $L_k(e)=k$ et les deux totaux valent $n$. Il vient

$$\boxed{e\preccurlyeq x}.$$

Le même argument donne, pour tout vecteur $z$ de moyenne $\bar z$, la relation $\bar z e\preccurlyeq z$.

**Cas d’égalité.** Si une coupure non triviale donne deux moyennes égales, toutes les coordonnées sont égales. En effet, la plus petite valeur du premier groupe domine la plus grande du second. Les deux moyennes ne peuvent coïncider que si les deux groupes sont constants de même valeur.

> [!METHODE]
> Pour optimiser une fonction monotone pour la majoration à somme fixée, essayer d’abord le vecteur constant. Il fournit une borne pour tous les vecteurs admissibles. Il reste à vérifier qu’il correspond à un objet autorisé.

## 2 — Matrices doublement stochastiques

Cette partie fait le lien entre une comparaison de sommes et la construction effective d’une matrice. On établit d’abord l’effet de toute matrice doublement stochastique, puis on construit un produit de transformations qui a l’effet voulu.

**Rappel de cours.** Une combinaison convexe est une somme pondérée à coefficients positifs ou nuls dont la somme vaut 1. Une matrice doublement stochastique a des coefficients positifs ou nuls et chacune de ses lignes et colonnes a pour somme 1. Avec les vecteurs lignes du sujet, la sortie de rang $j$ se calcule par

$$(xP)_j=\sum_i x_iP_{ij}.$$

Ce sont donc les coefficients de la colonne $j$ qui servent de poids à cette moyenne. Une matrice de permutation possède un seul 1 par ligne et par colonne. Son inverse est sa transposée, qui est encore une matrice de permutation.

### Q2.1

> [!INDICATION]
> Multiplier la matrice d’un côté puis de l’autre par le vecteur rempli de 1, en adaptant son orientation. Que devient chaque égalité lors d’un produit de matrices ?

#### Solution

Les conditions sur les sommes des lignes et des colonnes s’écrivent respectivement

$$P e^{\mathsf T}=e^{\mathsf T},$$

$$eP=e.$$

La première égalité fournit un vecteur propre non nul pour **la valeur propre 1**. Les deux égalités se conservent par produit, par associativité. Les coefficients de $P_1P_2$ sont des sommes de produits de réels positifs ou nuls. **Le produit est donc doublement stochastique.**

> [!PIEGE]
> Le sujet fait agir $P$ sur des vecteurs lignes par multiplication à droite. L’écriture usuelle d’une équation propre emploie une colonne. C’est donc la somme des lignes qui fournit ici le vecteur propre colonne.

### Q2.2

> [!INDICATION]
> Déterminer d’abord les vecteurs que peut majorer un vecteur constant. Appliquer ensuite l’hypothèse aux vecteurs de la base canonique.

> [!INDICATION]
> Pour contrôler le signe de toute une ligne, isoler son plus petit coefficient à l’aide de Q1.2.

#### Solution

Par hypothèse, $eP\preccurlyeq e$. Sa plus grande coordonnée vaut au plus 1 et sa somme vaut $n$. Il faut donc que $eP=e$, ce qui règle les colonnes.

La somme des coordonnées de $eP$ atteint sa borne maximale sous la contrainte que chaque coordonnée est au plus égale à 1. La présence d’une seule valeur strictement inférieure à 1 suffirait à rendre la somme strictement inférieure à $n$.

Pour chaque $i$, la ligne $e_iP$ est majorée par $e_i$. Sa somme vaut donc 1 et sa plus petite composante est positive ou nulle par Q1.2, car le minimum de $e_i$ est nul. **Les trois conditions sont vérifiées.**

> [!METHODE]
> Pour comprendre les conditions imposées à une application linéaire par une propriété universelle, chercher des entrées dont l’image est très contrainte. Ici, le vecteur constant détermine toutes les sommes de colonnes en un essai, puis chaque vecteur de base donne accès à une ligne entière.

### Q2.3

> [!INDICATION]
> Introduire deux permutations de tri indépendantes. Partir de $y=xP$ et chercher de quel côté de $P$ doit intervenir l’inverse.

> [!INDICATION]
> Dans la somme des premières sorties, regrouper les contributions d’une même entrée. Comparer la masse perdue par les $k$ premières entrées à celle reçue des autres.

> [!INDICATION]
> Pour comparer les contributions malgré des coordonnées éventuellement négatives, soustraire partout la valeur qui sépare les deux groupes.

#### Solution

Choisissons des matrices de permutation $U,V$ telles que $xU=x^\downarrow$ et $yV=y^\downarrow$. Alors

$$y^\downarrow=x^\downarrow U^{-1}PV.$$

En effet, il faut d’abord annuler le tri de l’entrée en multipliant par $U^{-1}$, puis appliquer $P$, puis trier la sortie par $V$. La matrice $P'=U^{-1}PV$ est doublement stochastique par Q2.1.

Fixons $k<n$ et posons $a_i=\sum_{j=1}^k P'_{ij}$. Chaque $a_i$ est compris entre 0 et 1 par la condition sur les lignes. Les colonnes donnent $\sum_i a_i=k$.

Notons $I$ l’ensemble des $k$ premiers indices et $J$ son complémentaire. Les poids vérifient donc

$$\sum_{i\in I}(1-a_i)=\sum_{i\in J} a_i.$$

Sommons les $k$ premières coordonnées du vecteur obtenu par multiplication.

$$L_k(y)=\sum_{j\in I}\sum_i x_i^\downarrow P'_{ij}.$$

En regroupant selon $i$, on obtient $L_k(y)=\sum_i a_i x_i^\downarrow$.

Dans la différence avec $L_k(x)$, les entrées de $I$ ont le coefficient $1-a_i$. Celles de $J$ ont le coefficient $-a_i$.

En utilisant l’égalité des poids pour retrancher le seuil $x_k^\downarrow$, on obtient

$$
L_k(x)-L_k(y)=
\sum_{i\in I}(1-a_i)(x_i^\downarrow-x_k^\downarrow)
+\sum_{i\in J} a_i(x_k^\downarrow-x_i^\downarrow).
$$

Les deux sommes sont positives ou nulles. Le total est conservé puisque $Pe^{\mathsf T}=e^{\mathsf T}$. Ainsi **$y\preccurlyeq x$**.

> [!PIEGE]
> La seule borne $a_i\le 1$ ne permet pas de remplacer $a_ix_i^\downarrow$ par $x_i^\downarrow$ dans une majoration si cette coordonnée est négative. En retranchant le seuil commun, on maîtrise le signe des deux groupes de différences.

### Q2.4

> [!INDICATION]
> Écrire d’abord $xQ$. Dans la combinaison avec $x$, distinguer les indices fixes de ceux qui sont échangés.

#### Solution

Soit $Q$ la matrice qui échange les indices $i$ et $j$. La combinaison $xT=\lambda x+(1-\lambda)xQ$ laisse les autres coordonnées fixes et donne

$$\boxed{(xT)_i=\lambda x_i+(1-\lambda)x_j},$$

$$\boxed{(xT)_j=(1-\lambda)x_i+\lambda x_j}.$$

La somme des deux coordonnées est conservée.

La quantité retranchée à la composante d’indice $i$ vaut $(1-\lambda)(x_i-x_j)$. C’est le même nombre qui s’ajoute à la composante d’indice $j$. Pour $\lambda=1/2$, on obtient deux copies de la moyenne. Aux deux extrémités de l’intervalle des paramètres, on obtient respectivement l’échange et l’identité.

### Q2.5

> [!INDICATION]
> Comparer les premières coordonnées différentes, puis repérer le premier indice où la cible dépasse le vecteur de départ.

> [!INDICATION]
> Quelle quantité peut-on déplacer entre ces deux indices sans dépasser l’une des deux valeurs visées ? Étudier les sommes partielles touchées par l’opération.

> [!INDICATION]
> Écrire la variation de la première composante du couple dans Q2.4. En déduire le paramètre, puis justifier qu’il est admissible.

#### Solution

Nous utiliserons seulement le fait que $y$ est décroissant et que, **dans l’ordre courant de $x$**, les écarts

$$D_k=S_k(x)-S_k(y)$$

sont positifs ou nuls, avec $D_n=0$. Ces conditions sont vérifiées au départ.

Soit $i$ le premier indice où les vecteurs diffèrent. Comme $D_{i-1}=0$, on a $x_i>y_i$. L’égalité des totaux assure l’existence d’un premier indice $j$ après $i$ tel que $x_j<y_j$. Posons

$$\delta=\min(x_i-y_i,y_j-x_j).$$

Décomposons la différence entre le donneur et le receveur.

$$x_i-x_j=(x_i-y_i)+(y_i-y_j)+(y_j-x_j).$$

Les deux termes extrêmes sont strictement positifs. Le terme central est positif ou nul puisque $y$ est décroissant. Ainsi $x_i-x_j$ vaut au moins $2\delta$. Cette vérification garantit que le paramètre choisi appartient à $[1/2,1]$.

Prenons pour $Q$ la matrice de la transposition des indices $i,j$ et pour paramètre

$$\boxed{\lambda=1-\frac{\delta}{x_i-x_j}}.$$

Posons $T_1=\lambda I+(1-\lambda)Q$ et $x'=xT_1$. D’après Q2.4, on retranche $\delta$ à $x_i$ et on l’ajoute à $x_j$. Au moins une de ces deux coordonnées atteint sa cible. Aucune coordonnée déjà exacte n’a été modifiée.

Vérifions que la cible reste majorée. Une somme qui s’arrête avant $i$ ne voit aucune modification. Une somme qui s’arrête à partir de $j$ contient à la fois le retrait et le dépôt. Seule une somme qui s’arrête entre ces deux indices peut diminuer.

Pour $i\le k<j$, on a $D_k\ge x_i-y_i$ par définition de $j$. Ces écarts diminuent de $\delta$ et restent positifs ou nuls. Les autres sont inchangés. Le tri décroissant de $x'$ ne diminue aucune de ses sommes de tête. Ainsi **$y\preccurlyeq x'$ et le nombre de coordonnées exactes augmente strictement**.

**Exemple de transfert.** Prenons $x=(5,4,3,0)$ et $y=(3,3,3,3)$. L’excédent au rang 1 est de 2. Le premier déficit, de 3, se trouve au rang 4. On transfère 2, donc on prend $\lambda=3/5$.

$$x'=(3,4,3,2).$$

Les écarts des sommes dans cet ordre sont désormais $0,1,1,0$. Les rangs 1 et 3 ont atteint la cible.

> [!PIEGE]
> Le nouveau vecteur n’est plus décroissant dans cet exemple. Le retrier déplacerait le 3 que l’on vient de fixer au premier rang. Pour poursuivre, retenir les écarts de sommes dans l’ordre courant.

### Q2.6

> [!INDICATION]
> Commencer par des vecteurs triés. Relire la preuve de Q2.5 pour repérer exactement à quel vecteur on demande de rester décroissant.

> [!INDICATION]
> Identifier ce qui se conserve et ce qui progresse à chaque étape. Replacer les permutations initiale et finale dans le bon ordre.

#### Solution

Si $y\preccurlyeq x$, partons de $x^\downarrow$ et visons $y^\downarrow$. La preuve de Q2.5 conserve les inégalités de sommes dans l’ordre courant. On peut donc la répéter **sans trier de nouveau**. À chaque opération une coordonnée au moins est fixée définitivement. Dès que $n-1$ coordonnées conviennent, la dernière est imposée par la somme.

Avec les permutations de Q2.3, on obtient, en autorisant le produit vide,

$$y=xUT_1\cdots T_m V^{-1}.$$

Chaque $T_\ell$ est doublement stochastique comme combinaison convexe de deux matrices de permutation. Q2.1 donne la même propriété pour le produit total $P$. La réciproque est Q2.3. Ainsi **$y\preccurlyeq x$ équivaut à l’existence d’une matrice doublement stochastique $P$ telle que $y=xP$**.

Dans l’exemple de Q2.5, la seconde étape porte sur les rangs 2 et 4. La moyenne de 4 et 2 vaut 3. Ce mélange finit le travail sans toucher aux rangs 1 et 3.

> [!METHODE]
> Une construction itérative demande une propriété qui permet de recommencer et un entier qui garantit l’arrêt. Ici, les sommes dans l’ordre courant permettent de recommencer et le nombre de coordonnées encore incorrectes décroît strictement.

### Q2.7

> [!INDICATION]
> Traduire les deux recherches d’indices de Q2.5 en parcours du tableau. Partir de l’identité et ne modifier que les intersections des lignes et colonnes concernées.

#### Solution

Les données vérifient les hypothèses de Q2.5. Les indices Python commencent à zéro. On raisonne en arithmétique exacte, obtenue par exemple avec des entrées de type `Fraction` pour des rationnels.

```python
def Transf(x, y):
    n = len(x)
    i = next(k for k in range(n) if x[k] != y[k])
    j = next(k for k in range(i + 1, n) if x[k] < y[k])
    delta = min(x[i] - y[i], y[j] - x[j])
    part = delta / (x[i] - x[j])
    T = [[int(a == b) for b in range(n)] for a in range(n)]
    T[i][i] = T[j][j] = 1 - part
    T[i][j] = T[j][i] = part
    return T
```

Les deux recherches aboutissent et le dénominateur est strictement positif par Q2.5. La variable `part` vaut $1-\lambda$. La matrice renvoyée réalise donc **un transfert de Q2.5**. Dans le modèle des opérations arithmétiques à coût constant, l’écriture de la matrice dense prend $\Theta(n^2)$ en temps et en espace.

**Vérification sur l’exemple.** Pour des entrées rationnelles exactes, le programme de Q2.7 renvoie au premier appel

$$
T_1=\begin{pmatrix}
3/5&0&0&2/5\\
0&1&0&0\\
0&0&1&0\\
2/5&0&0&3/5
\end{pmatrix}.
$$

La première coordonnée de $xT_1$ vaut $5(3/5)+0(2/5)$, soit 3. La quatrième vaut 2. Une nouvelle ligne de la matrice est créée à chaque itération de la compréhension extérieure du programme, ce qui permet de modifier ses cases indépendamment.

> [!PIEGE]
> La fonction reçoit deux vecteurs distincts. Si les vecteurs sont déjà égaux, la première recherche n’a pas de solution. Dans une boucle de construction du produit complet, on teste donc l’égalité avant tout nouvel appel.

### Q2.8

> [!INDICATION]
> Interpréter un produit non nul comme un choix d’une case autorisée par colonne sans utiliser deux fois la même ligne.

> [!INDICATION]
> Pour un groupe de colonnes, recenser les lignes où une de ces colonnes autorise un choix. Que traduirait un manque de lignes ?

> [!INDICATION]
> Distinguer le cas où un sous-ensemble strict de colonnes dispose exactement du nombre nécessaire de lignes. Dans l’autre cas, essayer d’imposer un premier choix.

#### Solution

Une permutation de produit non nul choisit dans chaque colonne un coefficient non nul, tous les indices de ligne choisis étant distincts. Supposons qu’il existe un rectangle nul de taille $s\times t$ avec $s+t=n+1$. Ses $t$ colonnes ne disposent que de $t-1$ lignes hors du rectangle. **Tout produit est alors nul.**

Réciproquement, supposons qu’aucun tel rectangle n’existe. Pour un ensemble $J$ de colonnes, notons $N(J)$ l’ensemble des lignes contenant un coefficient non nul dans au moins une de ces colonnes. On a nécessairement

$$|N(J)|\ge |J|,$$

car sinon on pourrait prendre $n+1-|J|$ lignes nulles sur $J$. En effet, dans ce cas, les lignes hors de $N(J)$ sont au nombre d’au moins $n-(|J|-1)$. Le rectangle obtenu aurait le format interdit.

Montrons par récurrence que cette condition permet la sélection cherchée. C’est immédiat pour une seule colonne. Supposons le résultat établi aux tailles inférieures à $n$.

**Cas d’égalité.** Supposons qu’une partie propre non vide $J$ vérifie $|N(J)|=|J|$. Dans le carré formé par ces colonnes et les lignes de $N(J)$, toute sous-famille de colonnes conserve toutes ses lignes disponibles. La condition y est donc satisfaite.

Pour toute partie $K$ des autres colonnes, les lignes utilisables sur $J\cup K$ se répartissent en deux groupes disjoints.

$$|N(J\cup K)|=|N(J)|+|N(K)\setminus N(J)|.$$

Le terme de gauche vaut au moins $|J|+|K|$. Comme le premier terme de droite vaut exactement $|J|$, il reste

$$|N(K)\setminus N(J)|\ge |K|.$$

Le carré complémentaire vérifie donc lui aussi la condition. On réunit les deux sélections fournies par récurrence.

**Cas strict.** Sinon, pour chaque partie propre non vide, le nombre de lignes disponibles dépasse strictement celui des colonnes choisies. Choisissons un coefficient non nul dans la première colonne et supprimons sa ligne et sa colonne. Chaque ensemble non vide de colonnes restantes perd au plus une ligne disponible, donc la condition subsiste. La récurrence complète la sélection.

On a construit une permutation de produit non nul en l’absence de rectangle interdit. **L’équivalence en résulte par contraposition.**

> [!METHODE]
> Lorsque l’on veut réserver une ligne à une colonne, vérifier ce qui empêcherait les choix suivants. Un groupe de colonnes qui mobilise toutes ses lignes possibles doit être traité ensemble. En l’absence d’un tel groupe propre, la suppression d’une ligne laisse suffisamment de choix aux autres colonnes.

> [!PIEGE]
> Un déterminant nul ne suffit pas. La matrice carrée dont tous les coefficients valent 1 a un déterminant nul dès la taille 2, alors que chaque produit de permutation vaut 1. Des termes de signes contraires peuvent se compenser dans le déterminant.

### Q2.9

> [!INDICATION]
> Calculer de deux manières la masse que devraient porter les colonnes d’un rectangle nul de la taille de Q2.8.

> [!INDICATION]
> Vérifier séparément le signe des coefficients après soustraction et les nouvelles sommes des lignes. Comment les normaliser ?

#### Solution

Supposons que $P$ contienne le rectangle nul de Q2.8. Ses $t$ colonnes auraient une masse totale $t$. Celle-ci serait portée par $t-1$ lignes, chacune de masse 1, ce qui est impossible par positivité. Q2.8 donne donc une permutation $\sigma$ pour laquelle

$$\boxed{\prod_{i=1}^n P_{\sigma(i),i}>0}.$$

Le minimum $c$ des termes choisis est strictement positif et vaut au plus 1. La matrice $P-cQ(\sigma)$ est à coefficients positifs ou nuls et toutes ses sommes de lignes et de colonnes valent $1-c$. Pour $c\ne 1$, on peut prendre

$$\boxed{\mu=1-c},$$

$$\boxed{R=\frac{P-cQ(\sigma)}{1-c}}.$$

Alors $R$ est doublement stochastique. Si $c=1$, les sommes de lignes imposent $P=Q(\sigma)$.

**Exemple.** Prenons la matrice

$$
P=\begin{pmatrix}
1/2&1/2&0\\
1/2&1/4&1/4\\
0&1/4&3/4
\end{pmatrix}.
$$

La diagonale convient. On peut lui retirer $1/4$ sans rendre de coefficient négatif. La renormalisation par $3/4$ donne

$$
R=\begin{pmatrix}
1/3&2/3&0\\
2/3&0&1/3\\
0&1/3&2/3
\end{pmatrix}.
$$

La case centrale vient de s’annuler, ce qui prépare la récurrence suivante.

### Q2.10

> [!INDICATION]
> Appliquer Q2.9 de façon répétée. Quelle quantité entière associée aux cases de la matrice décroît strictement ?

> [!INDICATION]
> Trouver combien de cases non nulles sont indispensables, puis examiner le cas où ce minimum est atteint.

#### Solution

Soit $p$ le nombre de coefficients strictement positifs de $P$. Il y en a au moins un par ligne. Si $p=n$, chaque ligne et chaque colonne en contient exactement un, égal à 1. Une seule permutation suffit.

Si $p>n$, Q2.9 donne

$$P=cQ(\sigma)+(1-c)R$$

avec $0<c<1$. Les zéros de $P$ subsistent dans $R$ et au moins un coefficient qui valait $c$ devient nul. Par récurrence sur $p$, il suffit donc d’au plus $p-n+1$ permutations, en comptant celle de la dernière étape. Les poids sont positifs et de somme 1, puisque chaque étape est une combinaison convexe. Ainsi

$$\boxed{P=\sum_{\ell=1}^{k}\alpha_\ell Q_\ell},$$

$$\boxed{k\le n^2-n+1}.$$

**Décompte.** Si $R$ s’écrit avec des poids $b_\ell$, ceux-ci deviennent $(1-c)b_\ell$ après multiplication. Leur somme est $1-c$, à laquelle on ajoute $c$ pour la première permutation. Le nombre de termes croît donc de 1 quand on remonte d’une étape.

> [!PIEGE]
> La quantité $p-n$ borne le nombre de retraits suivis d’une division. La matrice qui reste à la fin représente encore un terme. C’est l’origine du $+1$ dans la borne.

### Q2.11

> [!INDICATION]
> Interpréter géométriquement le produit du vecteur par la décomposition obtenue en Q2.10. Penser aussi à la réciproque.

> [!INDICATION]
> Dans le plan de somme constante, écrire les deux inégalités de majoration comme des bornes sur les coordonnées. Chaque côté du contour correspond à une borne atteinte.

#### Solution

Q2.6 et Q2.10 donnent **l’enveloppe convexe des permutations de $x$**. Réciproquement, toute combinaison convexe de ces vecteurs s’écrit $xP$ avec $P$ combinaison convexe des matrices de permutation correspondantes, donc doublement stochastique.

Pour $x=(1,0,3)$, les deux inégalités portent sur le maximum et la somme des deux plus grandes coordonnées. À somme 4, elles imposent exactement que le maximum soit au plus égal à 3 et le minimum au moins 0. C’est la section du cube $[0,3]^3$ par le plan de somme 4.

Dans le plan de projection de la figure 1, prenons les vecteurs unitaires $(-1,1,0)/\sqrt2$ vers la droite et $(-1,-1,2)/\sqrt6$ vers le haut. Ils sont orthogonaux entre eux et à $(1,1,1)$. Pour $y=(a,b,c)$ dans la section, ses coordonnées projetées vérifient

$$\sqrt2 X=b-a,$$

$$\sqrt6 Y=3c-4.$$

| Sommet | Vecteur | $\sqrt2 X$ | $\sqrt6 Y$ |
| --- | --- | ---: | ---: |
| A | $(1,0,3)$ | $-1$ | $5$ |
| B | $(0,1,3)$ | $1$ | $5$ |
| C | $(0,3,1)$ | $3$ | $-1$ |
| D | $(1,3,0)$ | $2$ | $-4$ |
| E | $(3,1,0)$ | $-2$ | $-4$ |
| F | $(3,0,1)$ | $-3$ | $-1$ |

```text
          A─────────B
        ╱             ╲
      ╱                 ╲
    ╱          O          ╲
  F                         C
    ╲                     ╱
      E─────────────────D
```

Relier les sommets dans l’ordre du tableau et refermer en A, le point $x$ du sujet. Deux sommets consécutifs saturent une même contrainte du cube. **L’ensemble est l’hexagone plein, bord compris.**

**Contrôle du dessin.** Le segment AB est sur la face $c=3$ du cube, BC sur la face $a=0$, puis CD sur la face $b=3$. Les trois suivants sont sur les faces $c=0$, $a=3$ et $b=0$.

Le centre du dessin correspond à $(4/3,4/3,4/3)$ dans le plan de somme 4.

> [!PIEGE]
> Les coordonnées du tableau sont multipliées par deux facteurs différents pour éviter les radicaux. Pour un dessin à l’échelle, diviser la première colonne numérique par $\sqrt2$ et la seconde par $\sqrt6$. Les longueurs des côtés alternent entre $\sqrt2$ et $2\sqrt2$.

## 3 — Applications aux graphes · Colorations des arêtes d’un graphe

Une coloration propre des arêtes impose que deux arêtes distinctes incidentes au même sommet aient des couleurs différentes. On va transférer une unité d’un effectif à un autre en changeant éventuellement la couleur de plusieurs arêtes à la fois.

**Rappel de cours.** Dans un graphe fini simple dont tous les degrés sont au plus 2, une composante qui contient une arête est un chemin ou un cycle. En prolongeant un chemin simple maximal, on ne peut que s’arrêter ou revenir à l’autre extrémité. Un retour sur un sommet intérieur lui donnerait un troisième voisin. Pour la même raison, aucune arête ne peut rattacher un autre sommet à l’intérieur de ce chemin.

### Q3.1

> [!INDICATION]
> Étudier le degré maximal d’un sommet lorsque deux couleurs suffisent. Quelles formes peuvent prendre les composantes connexes ?

> [!INDICATION]
> Pour chaque composante, compter la différence des effectifs. Chercher où échanger les couleurs sans créer de conflit.

#### Solution

Chaque sommet a au plus deux arêtes incidentes, de couleurs distinctes s’il y en a deux. Les composantes non réduites à un sommet sont donc des chemins ou des cycles alternés. Un cycle contient autant d’arêtes de chaque couleur. Sur un chemin, l’écart des effectifs vaut 0 ou $\pm1$.

Comme $p_1>p_2$, il existe un chemin ayant une arête de plus de couleur 1. Échanger les deux couleurs sur cette composante préserve la coloration et donne **les effectifs $(p_1-1,p_2+1)$**.

**Lecture de la figure 2.** En ne gardant que les couleurs 1 et 3 du dessin, on obtient le chemin de sommets successifs

$$x_5,\ x_4,\ x_1,\ x_6,\ x_3,\ x_2.$$

Les couleurs rencontrées sont $1,3,1,3,1$. L’échange des deux couleurs le long du chemin fait passer les effectifs globaux de $(3,3,2)$ à $(2,3,3)$, sans modifier les arêtes de couleur 2.

### Q3.2

> [!INDICATION]
> Chercher un mélange de Q2.4 qui déplace une unité. À quoi sert l’intégralité de l’écart ?

#### Solution

Posons $d=q_j-q_i$. Par intégralité, $d\ge1$. Dans Q2.4, prenons la transposition des indices $i,j$ et le paramètre $\lambda=1-1/d$.

La quantité transférée de $j$ vers $i$ vaut $(1-\lambda)d$, soit exactement une unité. La matrice de cette transformation étant doublement stochastique, Q2.3 donne

$$\boxed{q-e_j+e_i\preccurlyeq q}.$$

Si $d=1$, on a simplement échangé les deux valeurs.

> [!PIEGE]
> Même avec une entrée décroissante, le résultat peut perdre cet ordre. Ainsi $(4,4,2)$ devient $(3,4,3)$ si l’on transfère du premier au dernier rang. La preuve matricielle de Q2.3 inclut le tri nécessaire à la comparaison.

### Q3.3

> [!INDICATION]
> Renommer les couleurs pour ordonner les effectifs. Reprendre les indices choisis en Q2.5 en ne déplaçant cette fois qu’une unité.

> [!INDICATION]
> Isoler les arêtes des deux couleurs choisies. Comme une seule unité ne garantit pas d’atteindre une cible, chercher une autre mesure de la progression.

#### Solution

En renommant les couleurs, partons des effectifs $p^\downarrow$ et visons $q^\downarrow$, que l’on note désormais $q$. Soit $u$ le vecteur courant. Comme en Q2.5, maintenons $S_k(u)\ge S_k(q)$ à tout rang et l’égalité des totaux.

Tant que la cible n’est pas atteinte, soit $i$ le premier indice d’écart et $j$ le premier indice de déficit qui le suit. Comme en Q2.5, on a $u_i>q_i$ et $u_j<q_j$. Par intégralité et décroissance de la cible,

$$u_i-u_j\ge 2.$$

Dans le sous-graphe des seules couleurs $i,j$, appliquons Q3.1. Les autres couleurs sont intactes, donc la coloration complète reste valable.

On réalise ainsi le même transfert unitaire qu’en Q3.2, qui demande seulement $u_i>u_j$. Il diminue d’une unité les seuls écarts de sommes de rang $i$ à $j-1$, tous au moins égaux à 1.

L’entier $\sum_\ell |u_\ell-q_\ell|$ diminue de 2 à chaque étape. On atteint donc la cible triée. Une dernière permutation des noms des couleurs rétablit l’ordre initialement demandé. **Le graphe est $(q_1,\ldots,q_n)$-colorable.**

> [!METHODE]
> Si un mouvement unique ne permet pas d’atteindre une coordonnée de la cible, mesurer la somme des erreurs absolues. Une unité enlevée à un excédent et affectée à un déficit fait disparaître deux unités d’erreur. Les sommes partielles, elles, servent à choisir un mouvement possible.

## 3 — Applications aux graphes · Tournois

Ici, chaque paire de sommets porte exactement un arc. L’arc va du vainqueur vers le perdant. La question finale demande de construire le tournoi à partir des seuls nombres de victoires.

**Rappel de cours.** Le score d’un sommet est son degré sortant, donc la somme d’une ligne de $M$. Entre $k$ sommets, il y a autant de matches que de paires non ordonnées. Il faut aussi surveiller le sens du tri. La procédure `Tri(s,i)` du sujet classe les $i-1$ premières coordonnées par ordre **croissant**.

### Q3.4

> [!INDICATION]
> Classer arbitrairement les sommets et choisir la même règle de victoire pour toutes les paires, à partir du classement.

#### Solution

Orientons l’arête de $x_i$ vers $x_j$ si et seulement si $i<j$. Chaque paire reçoit une orientation unique et $x_i$ gagne contre les $n-i$ sommets suivants. Le score est donc

$$\boxed{s=(n-1,n-2,\ldots,1,0)}.$$

La matrice construite a des 1 strictement au-dessus de la diagonale et des 0 ailleurs. Par exemple, pour quatre sommets,

$$
M=\begin{pmatrix}
0&1&1&1\\
0&0&1&1\\
0&0&0&1\\
0&0&0&0
\end{pmatrix}.
$$

Chaque ligne a un 1 de moins que la précédente.

### Q3.5

> [!INDICATION]
> Dans un groupe de $k$ équipes, compter les matches dont les deux protagonistes sont dans le groupe. Utiliser ensuite la formulation de Q1.2.

#### Solution

Notons $C_k=\binom{k}{2}$ et $v_n=(n-1,\ldots,0)$. Tout groupe de $k$ sommets remporte exactement $C_k$ victoires internes, auxquelles peuvent s’ajouter des victoires extérieures. En prenant les $k$ scores les plus faibles,

$$B_k(s)\ge C_k.$$

Or $B_k(v_n)=C_k$ et les deux totaux valent $C_n$, chaque paire fournissant une victoire. Par Q1.2,

$$\boxed{s\preccurlyeq v_n}.$$

La figure 3 donne un autre tournoi à quatre sommets. Le sommet $x_1$ gagne ses trois rencontres. Les trois autres sommets forment un cycle orienté et gagnent chacun une rencontre. Les sommes des scores lus du plus faible au plus fort sont $1,2,3,6$. On les compare aux seuils $0,1,3,6$.

> [!PIEGE]
> Compter seulement les matches entre les membres du groupe donne une borne inférieure. Pour la somme des victoires des plus forts, il faudrait aussi compter celles qu’ils peuvent remporter contre les autres équipes.

### Q3.6

> [!INDICATION]
> Les scores sont cette fois croissants. Commencer par compter les victoires à déduire sur chaque préfixe avant l’appel à `Tri`. Au-delà de la coupure, utiliser l’inégalité au rang suivant.

> [!INDICATION]
> Après le tri, soustraire à chaque somme de tête le nombre de matches internes correspondant. Si le minimum de ces écarts était négatif, comparer son premier point de réalisation à ses deux voisins.

> [!INDICATION]
> Quelle amplitude peut avoir une inversion créée en décrémentant certaines valeurs d’une suite croissante ? Comparer avec le saut entre les deux scores triés autour du minimum envisagé.

#### Solution

**Avant le tri.** Posons $d=s_n$. Par l’hypothèse et Q1.2, $S_k(s)\ge C_k$ pour tout $k$, avec égalité au dernier rang. De plus $0\le d\le n-1$.

Le sommet $n$ bat les $d$ premiers adversaires et perd contre les autres. Notons $H$ l’ensemble des adversaires qui le battent, d’indices $d+1$ à $n-1$. Pour chacun des sommets restants, le score à réaliser dans le tournoi réduit est

$$t_j=s_j-\mathbf 1_H(j).$$

Pour $1\le k<n$, on a

$$S_k(t)=S_k(s)-\max(0,k-d).$$

Si $k\le d$, cette somme est donc au moins $C_k$. Si $k>d$, on utilise $s_{k+1}\le d$ et l’on obtient

$$S_k(t)\ge C_{k+1}-d-(k-d).$$

Le membre de droite vaut $C_k$ puisque $C_{k+1}-C_k=k$. Enfin, le total des restes est $C_n-d-(n-1-d)$, soit $C_{n-1}$.

**Pourquoi une deuxième vérification ?** Le tri croissant place en tête les plus petits termes possibles. Il peut donc diminuer les sommes que l’on vient de minorer. En revanche, la soustraction d’une seule unité ne peut créer qu’un désordre limité.

**Après le tri.** Soit $u=(s'_1,\ldots,s'_{n-1})$ le tri croissant de $t$. Posons

$$F_k=S_k(u)-C_k.$$

Les valeurs aux deux extrémités $F_0$ et $F_{n-1}$ sont nulles. Supposons le minimum négatif et notons $k$ le premier rang où il est atteint. Ce rang est intérieur. Le nombre de nouvelles paires obtenues en ajoutant le $k$-ième sommet vaut $k-1$, donc

$$F_k-F_{k-1}=u_k-(k-1).$$

Au pas suivant,

$$F_{k+1}-F_k=u_{k+1}-k.$$

Les inégalités $F_k<F_{k-1}$ et $F_k\le F_{k+1}$ donnent

$$u_k<k-1,$$

$$u_{k+1}\ge k.$$

Il y aurait donc un saut strictement supérieur à 1. Or pour $p<q$, la croissance de $s$ impose $t_p\le t_q+1$. Aucun des $k$ plus petits restes ne pourrait alors avoir été précédé dans $t$ par l’un des autres.

Les $k$ premiers termes de $t$ seraient donc déjà les $k$ plus petits. Leur somme vaudrait $C_k+F_k$, strictement inférieure à $C_k$, en contradiction avec la minoration avant tri. Ainsi tous les $F_k$ sont positifs ou nuls, d’où, par Q1.2,

$$\boxed{(s'_{n-1},\ldots,s'_1)\preccurlyeq v_{n-1}}.$$

**Itération.** Au départ, $M$ est nulle et les demandes de victoires sont les scores donnés. Conservons la propriété suivante au début de chaque tour d’indice $i$.

Les paires encore à orienter sont exactement celles qui relient deux des $i$ sommets actifs. Le vecteur des demandes résiduelles de ces sommets est trié par ordre croissant et majoré par $v_i$. Pour chacun d’eux, la somme de la demande résiduelle et des victoires déjà inscrites vaut son score initial transporté par les tris.

Les lignes 2 et 3 orientent exactement une fois chaque paire encore libre contenant $i$. Le sommet $i$ obtient toutes ses victoires manquantes. Les adversaires vainqueurs voient chacun leur demande diminuée de 1. Le calcul précédent s’applique avec $i$ à la place de $n$.

Le remplacement de $M$ par $Q^{-1}MQ$ permute simultanément ses deux indices suivant le même changement de noms que $sQ$. En effet, pour $Q=Q(\sigma)$, le nouveau coefficient est

$$(Q^{-1}MQ)_{ab}=M_{\sigma(a),\sigma(b)}.$$

Le nouvel indice $a$ reçoit donc bien les deux informations attachées à l’ancien sommet d’indice $\sigma(a)$, sa demande restante et ses rencontres déjà jouées. Les sommets déjà traités sont fixés.

L’invariant est donc conservé. Pour un seul sommet actif, la demande restante est nulle. La diagonale est restée nulle et chaque paire a reçu un seul arc. **Les sommes des lignes de la matrice finale donnent les scores initiaux à permutation près.**

**Exécution sur cinq sommets.** Prenons cinq demandes égales à 2. L’indice 5 gagne contre les indices 1 et 2. Les indices 3 et 4 ont donc déjà une victoire. Voici les demandes successives, avec la numérotation en vigueur au début de chaque tour.

| Demandes actives | Restes avant tri | Restes après tri |
| --- | --- | --- |
| $(2,2,2,2,2)$ | $(2,2,1,1)$ | $(1,1,2,2)$ |
| $(1,1,2,2)$ | $(1,1,1)$ | $(1,1,1)$ |
| $(1,1,1)$ | $(1,0)$ | $(0,1)$ |
| $(0,1)$ | $(0)$ | $(0)$ |

Au premier tour, la somme des deux premiers restes passe de 4 à 2 lors du tri. Il faut donc réellement justifier la minoration après tri.

> [!METHODE]
> Pour comprendre le choix du premier minimum dans la preuve, regarder les accroissements de $F$. Au premier rang où le minimum négatif est atteint, l’accroissement entrant est strictement négatif et le sortant est positif ou nul. Or le seuil à soustraire augmente lui-même d’une unité entre ces deux pas. Cela force la séparation des deux groupes de restes.

> [!PIEGE]
> Le tableau des demandes est modifié en cours de calcul. Pour retrouver le score, sommer les lignes de la matrice finale. Lors d’un tri, permuter seulement les lignes changerait l’identité des vainqueurs sans changer celle de leurs adversaires.

## 4 — Schur-croissance et polygones

La première étape réduit une comparaison en dimension $n$ à l’effet d’un mélange entre deux coordonnées. Les applications géométriques demandent ensuite de choisir une fonction d’une variable qui décrit la contribution de chaque secteur.

**Rappel de cours.** Une fonction Schur-croissante respecte la majoration, qui compare des vecteurs à somme égale. Une fonction croissante au sens usuel respecte la comparaison coordonnée par coordonnée. Pour une fonction convexe $g$ sur un intervalle, des poids positifs ou nuls $a_i$ de somme 1 et des points $t_i$ de cet intervalle, on a

$$g\left(\sum_i a_i t_i\right)\le\sum_i a_i g(t_i).$$

Cette inégalité de Jensen s’obtient par récurrence en regroupant les termes d’une moyenne pondérée. Si $g$ est strictement convexe, l’égalité impose que tous les points de poids non nul coïncident. Pour une fonction concave, on renverse le sens de l’inégalité.

### Q4.1

> [!INDICATION]
> Comparer un vecteur avec une permutation de lui-même dans les deux sens. Pour la restriction, prolonger une opération sur deux coordonnées en laissant les autres fixes.

> [!INDICATION]
> Pour la réciproque, relire la construction de Q2.6. Quels sont les seuls types d’opérations dont il faut contrôler l’effet sur la fonction ?

#### Solution

Les vecteurs $x$ et $xQ$ ont le même tri pour toute matrice de permutation $Q$. Chacun majore donc l’autre. Une fonction Schur-croissante prend la même valeur sur eux, donc **elle est symétrique**.

Si un couple est majoré par un autre, Q2.6 fournit une matrice doublement stochastique d’ordre 2 qui transforme le second en le premier. En complétant par l’identité sur les autres coordonnées, on obtient une matrice doublement stochastique d’ordre $n$. Par Q2.3, la majoration est conservée en adjoignant les mêmes coordonnées aux deux couples. Toute restriction $f_x$ est donc Schur-croissante.

Réciproquement, supposons $f$ symétrique et Schur-croissante en ses deux premiers arguments. Par symétrie, cette propriété vaut pour tout couple de positions. Un mélange de Q2.4 remplace un couple par un couple qu’il majore, donc ne fait pas croître $f$. D’après la construction de Q2.6, on passe d’un vecteur à tout vecteur qu’il majore par des permutations et de tels mélanges. **Cela prouve la Schur-croissance de $f$.** Pour $n=2$, la restriction est la fonction elle-même.

> [!METHODE]
> La symétrie permet de déplacer n’importe quelle paire vers les deux premières positions, de la modifier, puis de revenir aux positions de départ. C’est ce qui rend suffisante une seule famille de restrictions à deux variables.

### Q4.2

> [!INDICATION]
> Représenter la majoration par une matrice. Appliquer l’inégalité de convexité à une colonne à la fois.

> [!INDICATION]
> Distinguer deux comparaisons, l’une coordonnée par coordonnée et l’autre à somme constante. Quelle hypothèse sur $\phi$ convient à chacune ?

#### Solution

Notons $G(z)=(g(z_1),\ldots,g(z_n))$. Si $x\preccurlyeq y$, écrivons $x=yP$ par Q2.6. Chaque colonne de $P$ fournit des poids positifs ou nuls de somme 1. La convexité donne

$$g(x_j)\le \sum_{i=1}^n P_{ij}g(y_i).$$

La croissance usuelle de $\phi$ entraîne $\psi(x)\le\phi(G(y)P)$. Or $G(y)P\preccurlyeq G(y)$ par Q2.3. La Schur-croissance de $\phi$ donne ensuite $\phi(G(y)P)\le\psi(y)$. Ainsi **$\psi$ est Schur-croissante**.

**Exemple.** En prenant pour $\phi$ la somme et pour $g$ la fonction carré, on voit qu’un mélange ne peut pas augmenter la somme des carrés. Cette observation reste valable lorsque certaines coordonnées sont négatives.

> [!PIEGE]
> La convexité de $g$ ne garantit pas l’égalité des totaux après composition. Ainsi $(1,1)$ est majoré par $(2,0)$, mais les deux sommes de carrés valent 2 et 4. C’est pourquoi la première comparaison utilise la croissance ordinaire de $\phi$.

### Q4.3

> [!INDICATION]
> Découper depuis le centre et déterminer l’intervalle des angles possibles. Étudier sur cet intervalle la courbure de la fonction qui intervient dans l’aire d’un triangle.

#### Solution

Les $\theta_i$ sont les écarts angulaires successifs dans le sens trigonométrique, de somme $2\pi$. Un écart d’au moins $\pi$ placerait tous les sommets dans un même demi-plan fermé bordé par la droite d’un diamètre. Comme $O$ est intérieur, chaque écart est donc strictement inférieur à $\pi$. Les triangles joignant $O$ aux côtés du polygone le recouvrent sans chevauchement de leurs intérieurs. Son aire vaut

$$\boxed{A(\theta)=\frac12\sum_{i=1}^n\sin\theta_i}.$$

La fonction $-\sin$ est convexe sur $[0,\pi]$. La somme des coordonnées est croissante et constante à total fixé, donc Schur-croissante. La preuve de Q4.2 s’applique sur cet intervalle, stable par moyenne pondérée. Ainsi $-A$ est Schur-croissante, donc **$A$ est Schur-décroissante** sur les angles considérés.

**Rappel de cours.** Deux côtés de longueurs $a,b$ forment un angle $\theta$ entre 0 et $\pi$. L’aire du triangle correspondant vaut $ab\sin(\theta)/2$. Dans la figure 4, ces deux côtés sont des rayons. Lorsque le centre est intérieur, l’ordre trigonométrique rend positifs les déterminants des couples de rayons consécutifs.

> [!PIEGE]
> Le sinus est concave sur $[0,\pi]$, mais sa courbure change de signe sur $[0,2\pi]$. L’hypothèse sur le centre garantit que la dérivée seconde du sinus garde le même signe sur l’intervalle des angles.

### Q4.4

> [!INDICATION]
> Commencer par un centre intérieur et examiner le cas d’égalité. Quelle configuration échappe encore à Q4.3 ?

> [!INDICATION]
> Trianguler depuis un sommet du polygone pour justifier une somme d’aires orientées. Comparer ensuite la contribution d’un grand écart et d’un autre écart à celle obtenue en les égalisant.

#### Solution

**Aire orientée.** Justifions la formule d’aire même lorsque $O$ n’est pas intérieur. En posant $v_i=\overrightarrow{OA_i}$ et $v_{n+1}=v_1$, on triangule depuis $A_1$. Pour chaque triangle du découpage, aux rangs $i$ de 2 à $n-1$, la bilinéarité et l’antisymétrie donnent

$$
\det(v_i-v_1,v_{i+1}-v_1)=
\det(v_i,v_{i+1})+\det(v_1,v_i)-\det(v_1,v_{i+1}).
$$

En sommant, les deux derniers termes se télescopent. Restent $\det(v_1,v_2)$ et $\det(v_n,v_1)$, ce qui complète la somme cyclique. On trouve

$$2A=\sum_{i=1}^n\det(v_i,v_{i+1}).$$

Chaque déterminant vaut $\sin\theta_i$, avec son signe.

**Centre intérieur ou sur le bord.** Si tous les écarts sont inférieurs ou égaux à $\pi$, la stricte concavité du sinus sur $[0,\pi]$ donne, en prenant la moyenne des angles,

$$A(\theta)\le\frac n2\sin\frac{2\pi}{n}.$$

L’égalité exige que tous les écarts soient égaux.

**Centre extérieur.** Si un écart $a$ dépasse $\pi$, choisissons un autre écart $b$. Il reste au moins un angle positif, donc $a+b<2\pi$. Remplaçons $a,b$ par leur moyenne commune. L’augmentation d’aire vaut

$$\Delta A=\sin\frac{a+b}{2}\left(1-\cos\frac{a-b}{2}\right).$$

Elle est strictement positive et tous les nouveaux écarts sont inférieurs à $\pi$. La borne précédente est donc stricte dans ce cas. **Seul le polygone régulier, à rotation près, atteint le maximum**

$$\boxed{A_{\max}=\frac n2\sin\frac{2\pi}{n}}.$$

> [!METHODE]
> Pour la stricte inégalité, comparer les deux termes de la somme des sinus à somme d’angles fixée. L’identité $\sin a+\sin b=2\sin((a+b)/2)\cos((a-b)/2)$ montre pourquoi le signe dépend de la demi-somme. La présence d’au moins un troisième angle assure que la demi-somme est comprise strictement entre 0 et $\pi$.

> [!PIEGE]
> Si les sommets se trouvent sur un petit arc, l’un des écarts successifs dépasse $\pi$. Remplacer cet écart par le plus petit angle géométrique ferait perdre à la fois la somme $2\pi$ et le signe de la contribution à l’aire.

### Q4.5

> [!INDICATION]
> Pour $r>1$, écrire la condition imposée à une direction par une seule tangente. Sur le cercle de rayon $r$, quelle portion de part et d’autre de la normale est exclue ?

> [!INDICATION]
> Restreindre le calcul à l’intervalle entre deux normales voisines. Envisager le recouvrement des zones exclues et chercher une écriture convexe de la longueur restante.

#### Solution

Les côtés du polygone circonscrit sont tangents au cercle unité aux points $A_i$ de la figure 5. Le polygone est donc l’intersection des demi-plans $\overrightarrow{OA_i}\cdot\overrightarrow{OM}\le 1$. Les normales unitaires successives ont des écarts strictement inférieurs à $\pi$. En effet, si un écart atteignait ou dépassait $\pi$, sa direction médiane ferait un angle au moins droit avec chaque normale. La demi-droite issue de $O$ dans cette direction vérifierait toutes les inégalités, en contradiction avec le caractère borné du polygone.

Pour $0\le r\le1$, le cercle entier est admis et $h_r=2\pi r$. Pour $r>1$, posons

$$\beta=\arccos(1/r).$$

Écrivons $\varphi$ pour l’angle polaire du point et $\varphi_i$ pour celui de la normale en $A_i$. Le demi-plan associé impose

$$r\cos(\varphi-\varphi_i)\le 1.$$

En prenant pour distance angulaire le plus petit écart modulo $2\pi$, on se ramène à la décroissance du cosinus sur $[0,\pi]$. Un point du cercle est admis si sa direction est à distance angulaire au moins $\beta$ de chaque normale.

Entre deux normales successives, la plus proche est l’une des deux, puisque tout trajet angulaire vers une autre normale passe par une extrémité de l’intervalle. On retranche donc $\beta$ à chaque extrémité et on conserve une longueur nulle si les exclusions se recouvrent. Avec $t_+=\max(t,0)$,

$$\boxed{h_r(\theta)=r\sum_{i=1}^n(\theta_i-2\beta)_+}.$$

La fonction $t\mapsto r(t-2\beta)_+$ est convexe comme maximum de deux fonctions affines. Q4.2 appliquée à la somme montre que **$h_r$ est Schur-croissante**. Cette formule pour $r>1$ et la constante pour $r\le1$ définissent les prolongements à $\mathbb R^n$ demandés.

**Contrôle sur un carré.** Les quatre écarts valent $\pi/2$. Au rayon 1, le cercle entier est contenu dans le carré. Au rayon $\sqrt2$, on a $\beta=\pi/4$. Les quatre intervalles restants se réduisent aux directions des sommets, de longueur totale nulle. Au-delà, le cercle et le carré sont disjoints.

> [!PIEGE]
> L’énoncé donne un sens géométrique à $h_r$ pour des angles admissibles seulement. L’expression par parties positives fournit une fonction sur tout $\mathbb R^n$. On établit la Schur-croissance de cette fonction, et donc aussi de sa restriction.

### Q4.6

> [!INDICATION]
> Décomposer les deux intégrales en couronnes centrées en $O$. Quelle mesure d’une tranche est déjà fournie par $h_r$ ?

> [!INDICATION]
> Pour discuter l’égalité, chercher un rayon où le seuil de Q4.5 coïncide avec la moyenne des écarts. Comparer les longueurs à ce rayon puis au voisinage.

#### Solution

Notons $J$ le moment demandé. À rayon $r>0$ fixé, notons $E_r$ l’ensemble des angles polaires qui conduisent à un point du polygone. C’est une réunion finie d’intervalles, éventuellement réduits à des points. Sa longueur angulaire $|E_r|$ vérifie

$$h_r(\theta)=r\,|E_r|.$$

En coordonnées polaires, l’intégrande du moment devient $r^2$, et l’élément d’aire vaut $r\,d\varphi\,dr$. L’intégration en $\varphi$ donne donc $r^2 h_r(\theta)$ pour le moment et $h_r(\theta)$ pour l’aire.

Le bord ne contribue pas aux intégrales. On obtient

$$J=\int_0^\infty r^2 h_r(\theta)\,dr,$$

$$A=\int_0^\infty h_r(\theta)\,dr.$$

Les intégrandes s’annulent au-delà du sommet le plus éloigné de $O$. D’après Q1.3, le vecteur constant $\theta^*=(2\pi/n)e$ est majoré par tout vecteur d’angles admissible. Q4.5 donne donc $h_r(\theta^*)\le h_r(\theta)$ pour tout rayon. L’intégration donne les deux minima pour le polygone régulier.

Si les angles diffèrent, l’un dépasse $2\pi/n$. Pour $r_*=1/\cos(\pi/n)$, le seuil $2\beta$ vaut précisément $2\pi/n$. La longueur conservée est nulle pour le polygone régulier et strictement positive pour l’autre. La différence reste strictement positive sur un intervalle autour de ce rayon par continuité. Les deux intégrales sont donc strictement plus grandes. **À nombre de côtés fixé, le polygone régulier est l’unique minimiseur des deux quantités, à rotation près.**

Pour calculer les valeurs, posons $\alpha=\pi/n$ et $t=\tan\alpha$.

Dans l’un des $n$ secteurs centrés sur une normale, prenons pour origine des angles cette normale. Le rayon maximal à l’angle $u$ est $1/\cos u$ pour $|u|\le\alpha$. Pour l’aire, l’intégrale radiale de $r$ donne le carré du rayon maximal divisé par 2. Pour le moment, on intègre $r^3$ et on obtient sa quatrième puissance divisée par 4.

Le changement de variable $v=\tan u$ transforme $du/\cos^2 u$ en $dv$. Pour le moment, il reste un facteur $1/\cos^2 u$, soit $1+v^2$. On obtient

$$A_{\min}=\frac n2\int_{-\alpha}^{\alpha}\frac{du}{\cos^2 u},$$

$$\boxed{A_{\min}=nt},$$

$$J_{\min}=\frac n4\int_{-t}^{t}(1+v^2)\,dv,$$

$$\boxed{J_{\min}=\frac n2\left(t+\frac{t^3}{3}\right)}.$$

**Contrôle des valeurs.** Pour un carré de côté 2, les formules donnent une aire de 4 et un moment de $8/3$. Sur le carré $[-1,1]^2$, les intégrales de $x^2$ et $y^2$ sont en effet égales. Chacune vaut $4/3$.

> [!PIEGE]
> On raisonne ici à nombre de côtés fixé. Si on le laissait varier, le disque unité donnerait des bornes inférieures strictes pour chaque polygone circonscrit. Quand le nombre de côtés tend vers l’infini, $\tan(\pi/n)$ est équivalent à $\pi/n$. Les polygones réguliers approcheraient donc les bornes $\pi$ pour l’aire et $\pi/2$ pour le moment, sans les atteindre.

## Bilan

**Trois façons de reconnaître la majoration.** Pour comparer deux listes numériques, trier et vérifier les sommes partielles suffit. Pour construire une transformation précise, les mélanges de deux coordonnées de Q2.5 donnent un produit de matrices. Pour décrire tout l’ensemble des solutions, Q2.10 et Q2.11 donnent l’enveloppe convexe des permutations.

| Problème rencontré | Réflexe à réutiliser |
| --- | --- |
| On sait minorer les contributions des plus petits éléments | Passer aux sommes de fin par complément au total, comme en Q1.2 et Q3.5. |
| On veut imposer des effectifs entiers | Choisir un excédent et un déficit, vérifier les inégalités conservées, puis mesurer la baisse de l’erreur, comme en Q3.3. |
| Un tri intervient dans une boucle | Prouver la propriété voulue pour les valeurs triées et suivre les indices des objets déjà construits, comme en Q3.6. |
| On cherche un extremum à somme fixée | Comparer au vecteur constant, vérifier son admissibilité et établir séparément le cas d’égalité, comme en Q4.4 et Q4.6. |

**Pour retravailler le sujet**, refaire Q2.3 avec des entrées négatives et Q3.6 avec des scores égaux. En géométrie, reprendre le passage des directions admissibles aux longueurs, puis des longueurs aux intégrales. À nombre de côtés fixé, la régularité maximise l’aire du polygone inscrit et minimise l’aire et le moment de rotation du polygone circonscrit.
