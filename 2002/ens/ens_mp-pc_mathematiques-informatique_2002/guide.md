# ENS MP-PC — Mathématiques-informatique 2002 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Autour des carrés latins » (quatre heures, calculatrice interdite) est commune aux ENS de Paris et Lyon, filières MP et PC groupe I. Elle part de tableaux d’entiers et aboutit à la construction d’un tableau où chaque symbole est représenté avec la même multiplicité dans chaque tranche.

- La partie 1 construit la forme d’Hermite par opérations de colonnes, puis l’utilise pour résoudre des questions d’injectivité et de surjectivité modulo un entier ou un vecteur d’entiers.
- La partie 2 étudie les petits carrés latins, leur rapport aux tables de groupes et l’obtention de carrés magiques à partir de deux tables orthogonales.
- La partie 3 sépare deux problèmes. Elle énumère les tailles minimales à partir des exposants premiers, puis construit un hyper-rectangle latin pour toute taille compatible.

Les débuts de parties offrent des points d’appui assez rapides, notamment les opérations élémentaires, l’addition modulo $n$ et le comptage des tranches. Réservez du temps à la fin de la troisième partie. Les questions Q3.6 à Q3.9 préparent chacune une étape de la construction de Q3.10.

On écrit $u\wedge v$ pour le pgcd. Les indices commencent à zéro, et $\mathcal N_{\vec c}$ désigne la boîte entière caractérisée par $0\le x_i<c_i$ pour tout $i$.

## Partie 1 — Quelques propriétés des matrices carrées entières

**Rappel de cours.** Le pgcd engendre l’ensemble des combinaisons entières de deux entiers par l’identité de Bézout. Le reste euclidien d’un entier, même négatif, appartient à l’intervalle de $0$ au diviseur exclu. Une congruence est conservée par combinaison linéaire entière. Ces trois faits permettent de suivre les pivots sans quitter les matrices à coefficients entiers.

**Forme d’Hermite d’une matrice carrée entière**

### Q1.1

> [!INDICATION]
> Calculez la colonne $k$ de $AE_{i,j}$. Regardez pour quel indice $k$ elle peut être non nulle.

#### Solution

La multiplication à droite opère sur les colonnes. Si les indices sont distincts, $P_{i,j}$ échange les colonnes $i$ et $j$. La matrice $S_i$ oppose la colonne $i$.

La matrice $R_{i,j}$ retranche la colonne $i$ à la colonne $j$. Si $i=j$, $P_{i,i}$ est l’identité.

Les déterminants d’un échange et d’un changement de signe valent $-1$. Ceux de $R_{i,j}$ et de $P_{i,i}$ valent $1$. **Toutes ces matrices sont inversibles dans $\mathcal M_n(\mathbb Z)$.** Les échanges et les changements de signe sont leurs propres inverses.

Pour $R_{i,j}$, l’inverse ajoute la colonne $i$ à la colonne $j$.

$$R_{i,j}^{-1}=I+E_{i,j}$$

> [!METHODE]
> Le calcul élémentaire est utile quand l’indice de la colonne modifiée prête à confusion. La seule colonne potentiellement non nulle de $AE_{i,j}$ est celle d’indice $j$. Elle est égale à la colonne $i$ de $A$.
>
> On voit ainsi pourquoi le signe change dans $AS_i$ et pourquoi $AR_{i,j}$ agit sur la colonne $j$.

### Q1.2

> [!INDICATION]
> Cherchez quel invariant du théorème de la division euclidienne survit à chaque opération sur les colonnes.

> [!INDICATION]
> Comparez le pivot choisi à la passe suivante avec chacun des coefficients restés hors de la première colonne.

#### Solution

La figure 1 commence par rendre non négatifs les coefficients de la première ligne. Si cette ligne est nulle, la boucle ne s’exécute pas. Sinon, une passe met en colonne $0$ un coefficient positif $m$, minimal parmi les indices de $C$. Pour chaque colonne $j\ge1$, on calcule le quotient euclidien $q$ de $A(0,j)$ par le pivot.

L’algorithme retranche alors $q$ fois la colonne de pivot à la colonne $j$. Les nouveaux coefficients hors colonne $0$ sont donc des restes compris entre $0$ et $m-1$.

À la fin d’une passe, $C$ recense les restes non nuls. Si $C$ est non vide, le prochain pivot est strictement inférieur à $m$. La suite des pivots étant une suite strictement décroissante d’entiers positifs, **l’algorithme termine**.

Chaque nouveau coefficient d’une ligne est une combinaison entière d’anciens coefficients, donc tout diviseur commun des anciens coefficients divise les nouveaux. L’opération inverse donne la réciproque. Le pgcd de chaque ligne est ainsi invariant. En notant $g$ le pgcd initial de la première ligne, **la première ligne finale est $(g,0,\ldots,0)$**, y compris lorsque $g=0$.

Par exemple, pour une première ligne $(18,-12,8)$, le changement de signe donne $(18,12,8)$. La première passe donne $(8,4,2)$. La deuxième donne $(2,0,0)$. Les autres lignes subissent les mêmes opérations de colonnes, avec les quotients déterminés par la première ligne.

> [!PIEGE]
> Après la première passe, l’ensemble $C$ exclut l’indice $0$. Il sert à rechercher un **reste** non nul. Le pivot est toujours présent en colonne $0$, et la boucle peut s’arrêter alors que ce pivot est positif.

### Q1.3

> [!INDICATION]
> Après avoir traité la première ligne, identifiez les colonnes sur lesquelles vous pouvez encore agir tout en conservant les zéros obtenus.

> [!INDICATION]
> Pour réduire un coefficient sous la diagonale, cherchez une colonne dont les coefficients sont tous nuls dans les lignes déjà traitées.

#### Solution

Appliquons Q1.2 à la première ligne de $A$. Appliquons ensuite le même procédé au bloc obtenu en supprimant la première ligne et la première colonne. Les opérations correspondantes, faites sur les colonnes d’indices au moins $1$, conservent les zéros de la première ligne. Par récurrence sur la taille, on obtient une matrice $H$ triangulaire inférieure à diagonale positive ou nulle. Si $U$ est le produit des matrices des opérations, $H=AU$.

Ainsi **$A=HQ$ avec $Q=U^{-1}$ unimodulaire**.

Si $\det A\ne0$, tous les pivots diagonaux sont positifs. On traite les lignes dans l’ordre $i=1,\ldots,n-1$. Dans la ligne $i$, on calcule le quotient euclidien $q$ de $H(i,j)$ par le pivot pour chaque colonne précédente.

On retranche alors $q$ fois la colonne $i$ à la colonne $j$. La colonne $i$ s’annule au-dessus de son pivot, ce qui conserve les lignes déjà traitées. Le coefficient $H(i,j)$ devient son reste, et aucune diagonale n’est modifiée.

$$\boxed{H(i,j)\in[0,H(i,i)[}$$

> [!METHODE]
> Dans une triangularisation par colonnes, la première ligne joue le rôle habituellement dévolu à la première colonne dans une élimination par lignes. À l’étape $i$, les colonnes d’indices au moins $i$ ont toutes des zéros dans les lignes précédentes. Pour réduire les restes, il faut examiner les lignes du haut vers le bas. Une opération construite pour la ligne $i$ peut en effet modifier les lignes plus basses.

### Q1.4

> [!INDICATION]
> Prenez le déterminant dans la décomposition de Q1.3. Utilisez ensuite les bornes sur les restes.

#### Solution

Si $A$ est unimodulaire, $\det H=1$ dans la décomposition de Q1.3. Les pivots, entiers strictement positifs de produit $1$, valent tous $1$. Les coefficients sous la diagonale sont alors nuls et $H=I$. Ainsi $A=Q$, produit d’inverses de matrices élémentaires.

Les inverses de $P_{i,j}$ et $S_i$ sont élémentaires, et

$$R_{i,j}^{-1}=S_iR_{i,j}S_i.$$

Si une matrice possède un inverse entier, le produit de leurs déterminants entiers vaut $1$, donc son déterminant vaut $\pm1$. Réciproquement, un produit de matrices élémentaires a un inverse entier par Q1.1. **Les matrices unimodulaires sont exactement les produits de matrices élémentaires et les inversibles de $\mathcal M_n(\mathbb Z)$.**

> [!METHODE]
> Un entier strictement positif qui intervient dans un produit égal à $1$ vaut lui-même $1$. Une réduction euclidienne par $1$ donne toujours un reste nul. Ces deux observations suffisent à décrire la forme d’Hermite dans le cas unimodulaire.

### Q1.5

> [!INDICATION]
> Isolez le changement de colonnes qui fait passer de $H$ à $H'$. Examinez sa triangularité, son déterminant et le signe de sa diagonale.

> [!INDICATION]
> Dans une ligne où les lignes précédentes de ce changement sont déjà connues, comparez deux représentants dans le même intervalle de restes.

#### Solution

Supposons $A=HQ=H'Q'$, avec les conditions de Q1.3. La matrice

$$T=QQ'^{-1}$$

est entière et unimodulaire. Comme $T=H^{-1}H'$, elle est triangulaire inférieure à diagonale strictement positive. La diagonale de $T$ vaut donc $1$ en chaque position, puisque son produit vaut $1$.

Supposons que les lignes d’indice inférieur à $i$ de $T$ soient celles de l’identité. Pour $j<i$, la relation $H'=HT$ donne

$$H'(i,j)-H(i,j)=H(i,i)T(i,j).$$

Les deux coefficients du membre de gauche sont dans $[0,H(i,i)[$. Leur différence, multiple de $H(i,i)$, est donc nulle. En partant de la ligne $0$, qui est déjà celle de l’identité, on obtient $T=I$. **Les matrices $H$ et $Q$ sont uniques.**

> [!METHODE]
> Pour prouver une unicité, séparez les contraintes. La triangularité et l’intégralité forcent d’abord les pivots du changement de base. Les bornes euclidiennes règlent ensuite ses coefficients sous la diagonale. Dans l’égalité $H'=HT$, les lignes précédentes de $T$ fixent les contributions déjà connues du produit pour la ligne $i$.

> [!PIEGE]
> L’intégralité de $T$ se lit dans $QQ'^{-1}$. L’expression $H^{-1}H'$ fournit la triangularité, mais $H^{-1}$ peut avoir des coefficients rationnels.

**Équations en nombres entiers et opérations « modulo »**

### Q1.6

> [!INDICATION]
> Écrivez la différence de deux antécédents éventuels. Pour la réciproque, partagez chaque coordonnée entre sa partie positive et sa partie négative.

#### Solution

Si $u,v\in\mathcal N_{\vec c}$ ont la même image, $x=u-v$ vérifie

$$Ax\bmod\vec a=\vec 0.$$

Chacune de ses composantes vérifie $-c_i<x_i<c_i$, et $x\ne\vec 0$ si $u\ne v$. Réciproquement, tout vecteur dans ces bornes s’écrit $u-v$ en prenant $u_i=\max(x_i,0)$ et $v_i=\max(-x_i,0)$.

Ces deux vecteurs appartiennent à $\mathcal N_{\vec c}$ et ont la même image lorsque $Ax\bmod\vec a=\vec 0$. **L’injectivité équivaut à l’absence de solution non nulle dans la boîte des différences.**

Pour un seul côté de longueur $c$, les différences possibles sont les entiers de $-(c-1)$ à $c-1$. Cette observation s’applique aux coordonnées indépendamment. Si $c_i=1$, la coordonnée de la différence est donc forcément nulle. Les inégalités strictes incluent ce cas.

### Q1.7

> [!INDICATION]
> Réécrivez la condition modulo $\vec a$ sous la forme $Ax=Dy$ avec $y$ entier. La triangularité permet ensuite d’examiner le premier indice non nul.

#### Solution

Avec $D=\operatorname{diag}(\vec a)$, le noyau de la réduction modulo $\vec a$ est $A^{-1}D\mathbb Z^n$. Écrivons $A^{-1}D=HQ$ sous forme d’Hermite. Comme $Q$ permute bijectivement les vecteurs entiers, le noyau est $H\mathbb Z^n$.

Soit $x=Hz$ vérifiant les bornes de Q1.6, avec $z$ entier. Si $z$ est non nul, soit $i$ son premier indice non nul. La triangularité donne $x_i=c_i z_i$, ce qui contredit $|x_i|<c_i$. La restriction est donc injective. D’autre part,

$$\prod_{i=0}^{n-1}c_i=|\det(A^{-1}D)|,$$

$$|\det(A^{-1}D)|=\prod_{i=0}^{n-1}a_i.$$

Les deux boîtes ont la même cardinalité. **La restriction est bijective.**

> [!METHODE]
> La diagonale d’Hermite sert à deux endroits. Elle interdit les collisions grâce à la comparaison d’un coefficient avec la longueur d’un côté. Son produit compte les points de la boîte, et le déterminant donne alors la surjectivité. Le raisonnement accepte des modules différents d’une coordonnée à l’autre.

### Q1.8

> [!INDICATION]
> Regardez ce que la coprimalité du déterminant impose aux pivots de $H$. Pour la réciproque, utilisez la surjectivité sur les vecteurs de la base canonique.

#### Solution

Si $a=1$, la restriction relie deux singletons et $\det(A)\wedge1=1$. De plus, $B=0$ et $C=-I$ vérifient l’égalité demandée. Supposons donc $a\ge2$ et $\det(A)\wedge a=1$.

Alors $A$ est non singulière. Dans $A=HQ$, le produit des pivots de $H$ vaut $|\det A|$. Chacun est donc premier à $a$.

Si $Ax\equiv0\pmod a$, posons $y=Qx$. La première ligne de $Hy\equiv0\pmod a$ donne $y_0\equiv0\pmod a$. À chaque ligne suivante les termes précédents sont nuls modulo $a$, et le pivot est inversible modulo $a$.

On obtient $y\equiv0\pmod a$, puis $x\equiv0\pmod a$ puisque $Q^{-1}$ est entière. Q1.6 donne l’injectivité.

Réciproquement, la surjectivité de $A_{\vec a}$ permet de choisir, pour chaque vecteur de la base canonique, un antécédent entier modulo $a$. En les plaçant en colonnes d’une matrice $B$, on obtient une matrice entière $C$ telle que

$$AB=I+aC.$$

La réduction modulo $a$ est compatible avec le calcul du déterminant, d’où

$$\det(A)\det(B)\equiv1\pmod a.$$

Ainsi $\det(A)\wedge a=1$. On peut réduire tout vecteur entier modulo $a$ avant d’appliquer la matrice. La surjectivité sur $\mathbb Z^n$ équivaut donc à celle de la restriction à $\mathcal N_{\vec a}$. Sur cette boîte finie, injectivité et surjectivité sont équivalentes. **La restriction est bijective si et seulement si $\det(A)\wedge a=1$.**

> [!METHODE]
> Dans un calcul modulo $a$, Bézout remplace la division usuelle. Un coefficient premier avec $a$ possède un inverse modulo $a$, ce qui suffit pour résoudre une congruence ligne par ligne. Pour revenir à $\vec x$, l’inverse entier de $Q$ respecte lui aussi les congruences.

> [!PIEGE]
> Lorsque $a=1$, la coprimalité avec $a$ est automatique. Elle n’implique donc rien sur la non-nullité du déterminant. L’ensemble des résidus est alors un singleton, qui se traite directement.

## Partie 2 — Quelques propriétés des carrés latins

**Rappel de cours.** Fixer un argument dans une table latine donne une permutation des symboles. Dans une table de groupe, le neutre se reconnaît à la ligne et à la colonne qui reproduisent les étiquettes. Une bijection qui respecte le produit transporte le neutre, l’associativité et l’ordre des éléments.

**Carrés latins et groupes**

### Q2.1

> [!INDICATION]
> Pour le contre-exemple, pensez à une opération sur les résidus qui ne joue pas le même rôle à gauche et à droite. Pour réduire une table, ordonnez sa première ligne, puis sa première colonne.

> [!INDICATION]
> Pour compter les tables, demandez-vous quelles permutations sont entièrement déterminées par la première ligne et la première colonne.

#### Solution

Sur $\mathcal N_3$, la loi $x\star y=(x-y)\bmod 3$ a une table latine, car fixer l’un des arguments donne une permutation. Son seul neutre à droite est $0$, qui échoue à gauche puisque $0\star1=2$.

Dans un carré latin quelconque, on permute les colonnes pour ordonner la première ligne, puis les lignes autres que la première pour ordonner la première colonne. Le carré obtenu, dit réduit, a $0$ pour neutre. Ces permutations sont uniques si l’on impose de garder la ligne $0$ à sa place. Inversement, pour chaque carré réduit, il y a $n!$ ordres de colonnes et $(n-1)!$ ordres des autres lignes, tous distincts puisque la première ligne retrouve la permutation des colonnes et la première colonne celle des lignes.

En tailles $1$ et $2$, il n’existe qu’un carré réduit. En taille 3, le coefficient $(1,1)$ ne peut valoir ni 1 ni 0. Le 1 figure déjà dans la ligne et la colonne. Un 0 forcerait un 2 en case $(1,2)$, qui répéterait le symbole en haut de la colonne. Le coefficient $(1,1)$ vaut donc $2$, et le reste est imposé. **En tailles 1, 2 et 3, il y a une classe à chaque taille, et respectivement 1, 2 et 12 carrés latins.**

> [!METHODE]
> Une table est réduite dès que sa première ligne et sa première colonne affichent les étiquettes dans l’ordre. Ces deux exigences codent exactement les équations du neutre $0$ à gauche et à droite. Pour remonter d’une table réduite vers une table quelconque, permutez d’abord les lignes autres que la première, puis les colonnes. Le symbole lu au début d’une ligne, dans la colonne repérée par le $0$ de la première ligne, permet de retrouver laquelle a été déplacée.

### Q2.2

> [!INDICATION]
> Cherchez une loi sur les résidus telle que la variation d’un seul argument réalise une translation.

#### Solution

Pour chaque entier $n\ge1$, on prend la table d’addition modulo $n$.

$$\boxed{A(i,j)=(i+j)\bmod n}$$

Chaque ligne et chaque colonne est obtenue par translation de l’ensemble des résidus modulo $n$, donc contient exactement une fois chaque symbole.

La translation de pas $t$ a pour inverse la translation de pas $-t$ modulo $n$. C’est la même justification pour chaque ligne et pour chaque colonne, quel que soit $n$.

### Q2.3

> [!INDICATION]
> Développez l’associativité dans $H$ avec la définition de la loi, puis simplifiez par le $f$ extérieur.

> [!INDICATION]
> Choisissez d’abord les deux arguments extrêmes pour faire apparaître le neutre dans $G$, puis recommencez avec un seul de ces choix.

#### Solution

Le développement de $(x\star y)\star z=x\star(y\star z)$, suivi de l’application de $f^{-1}$, donne

$$g(f(g(x)\mathbin{\bullet}h(y)))\mathbin{\bullet}h(z)=g(x)\mathbin{\bullet}h(f(g(y)\mathbin{\bullet}h(z))).$$

Soit $e$ le neutre de $G$. En choisissant les arguments extrêmes de façon que $g(x)=e$ et $h(z)=e$, on obtient

$$\boxed{hfg=gfh}.$$

Notons $k$ cette bijection. Dans l’identité issue de l’associativité, prendre seulement $g(x)=e$ donne, pour tous $y,z$,

$$h(y\star z)=k(y)\mathbin{\bullet}h(z).$$

Avec $z_0=h^{-1}(e)$, on a $k(y)=h(y\star z_0)$. Par associativité de $\star$, $k(x\star y)=h(x\star(y\star z_0))$. Appliquer l’identité précédente à ce dernier terme donne

$$\boxed{k(x\star y)=k(x)\mathbin{\bullet}k(y)}.$$

Ainsi $k$ est un isomorphisme.

> [!PIEGE]
> À ce stade, la loi dans $G$ est seulement supposée avoir un neutre. L’associativité dont on dispose est celle de $\star$ dans $H$. Pour prouver que $k$ respecte les lois, on introduit un argument $z_0$ tel que $h(z_0)=e$.
>
> Cela permet d’effectuer le changement de parenthésage du côté de $H$. Une fois l’isomorphisme établi, l’associativité se transporte à $G$.

### Q2.4

> [!INDICATION]
> Normalisez les tables puis regardez quels symboles la ligne $1$ peut placer dans chaque colonne. Cherchez un invariant des tables de groupes pour distinguer les classes.

> [!INDICATION]
> Pour obtenir une table hors des classes de groupes, utilisez une table réduite et testez l’associativité sur trois éléments.

#### Solution

Dans un carré réduit de taille $4$, la ligne $0$ est $0123$. Les seuls choix de ligne 1 compatibles avec la ligne 0 et la colonne 0 sont 1032, 1230 et 1302. En imposant ensuite le premier symbole de la ligne $2$ et les symboles manquants dans ses colonnes, on obtient les complétions suivantes. La ligne $3$ est forcée par les colonnes.

| Ligne 1 | Ligne 2 | Ligne 3 |
|---|---|---|
| $1032$ | $2301$ | $3210$ |
| $1032$ | $2310$ | $3201$ |
| $1230$ | $2301$ | $3012$ |
| $1302$ | $2031$ | $3210$ |

La troisième table est celle du groupe cyclique d’ordre $4$. La deuxième et la quatrième s’en déduisent en renommant simultanément lignes, colonnes et symboles par les transpositions $(1\,2)$ et $(2\,3)$, respectivement. La première est la table de $(\mathbb Z/2\mathbb Z)^2$, en codant les éléments par leur écriture binaire. Les deux groupes diffèrent par le nombre d’éléments dont le carré est le neutre. Par Q2.3, une équivalence entre leurs tables donnerait un isomorphisme. **La première et la troisième table représentent donc les deux classes.**

Les carrés réduits de tailles $1$, $2$ et $3$ sont cycliques. En taille $5$, considérons

$$L=\begin{pmatrix}0&1&2&3&4\\1&0&3&4&2\\2&3&4&0&1\\3&4&1&2&0\\4&2&0&1&3\end{pmatrix}.$$

Les lignes et colonnes sont des permutations et $0$ est neutre. Or

$$(1\star1)\star2=2,$$

$$1\star(1\star2)=4.$$

Si cette table était équivalente à celle d’un groupe, Q2.3 donnerait un isomorphisme, qui imposerait l’associativité. **La taille minimale cherchée vaut $5$.**

Voici un détail du dénombrement. Lorsque la ligne 1 vaut 1032, la case $(2,1)$ vaut 3 et les deux autres cases libres se partagent 0 et 1. Lorsque la ligne 1 vaut 1230, la case $(2,3)$ vaut 1, puis la case $(2,2)$ vaut 0. Lorsque la ligne 1 vaut 1302, la case $(2,1)$ vaut 0 et la case $(2,3)$ vaut 1. Dans chaque cas, il suffit ensuite de compléter avec le symbole absent de la colonne.

> [!METHODE]
> Une équivalence de tables autorise trois permutations indépendantes. Pour conclure que les tables de deux groupes appartiennent à des classes distinctes, on a besoin de Q2.3, qui transforme l’équivalence en isomorphisme dès que les hypothèses de cette question s’appliquent.

**Carrés eulériens et carrés magiques**

### Q2.5

> [!INDICATION]
> Fixez une seconde composante $j$. Les cellules correspondantes de $B$ occupent exactement une place par ligne et par colonne.

> [!INDICATION]
> Pour la table cyclique d’ordre pair, calculez la somme des symboles de $A$ sur ces cellules de deux façons.

#### Solution

Fixons une valeur $j$ de $B$. Dans la ligne $i$, le symbole apparaît en une unique colonne $\sigma_j(i)$. Chaque colonne la contient une seule fois, donc $\sigma_j$ est une permutation.

Les couples $(A(i,k),B(i,k))$ sont distincts si et seulement si, pour chaque $j$, les couples dont la seconde composante est $j$ se distinguent par leur première composante. **C’est exactement le critère demandé sur les $A(i,\sigma_j(i))$.**

Prenons $A(i,k)=(i+k)\bmod 2p$. Si les valeurs $A(i,\sigma_j(i))$ étaient distinctes, leur somme serait celle de tous les résidus. Cette somme est congrue à $p$ modulo $2p$, puisque $\sum_{i=0}^{2p-1}i=p(2p-1)$. D’autre part, comme $\sigma_j$ est une permutation,

$$\sum_i(i+\sigma_j(i))=2\sum_i i.$$

Cette somme vaut $0$ modulo $2p$, d’où une contradiction. Un changement de noms transporte un éventuel orthogonal, car permuter les lignes ou les colonnes dans les deux carrés et renommer les symboles conserve la distinction des couples. **La table d’un groupe cyclique d’ordre pair n’a pas d’orthogonal.**

> [!METHODE]
> Sur des cellules choisies par une permutation, chaque indice de ligne et chaque indice de colonne interviennent une fois. Dans une table d’addition, leur contribution totale est donc fixée. Le changement vient de la parité de la taille. Pour un ordre pair, cette somme imposée est incompatible avec une occurrence unique de chaque symbole.

### Q2.6

> [!INDICATION]
> Codez un couple de symboles par quotient et reste. Calculez ensuite la contribution totale de chaque composante sur une ligne ou une diagonale.

#### Solution

Pour un carré eulérien diagonal $(A,B)$, formons

$$\boxed{M(i,j)=nA(i,j)+B(i,j)}.$$

La division euclidienne par $n$ restitue les deux chiffres $A(i,j)$ et $B(i,j)$. Les $n^2$ coefficients sont donc distincts et appartiennent à $\mathcal N_{n^2}$.

Sur chaque ligne, colonne ou diagonale, chacune des composantes $A$ et $B$ parcourt $\mathcal N_n$. Toutes les sommes demandées coïncident, avec

$$\boxed{k=\frac{n(n^2-1)}2}.$$

Chaque symbole apparaît une fois par alignement considéré, donc la somme des chiffres de chaque composante vaut $n(n-1)/2$. Dans le codage, le premier chiffre pèse $n$ fois plus que le second. La somme obtenue coïncide avec celle que l’on peut vérifier à partir de la somme de tous les entiers de $0$ à $n^2-1$ répartie entre les $n$ lignes.

### Q2.7

> [!INDICATION]
> Traitez séparément les trois propriétés à chaque ordre. En taille $3$, les deux diagonales ont une case commune. Comparez les symboles qui leur restent.

> [!INDICATION]
> Pour la taille $4$, essayez une construction avec deux bits par symbole, où l’addition se fait séparément sur chaque bit.

#### Solution

| Taille | Eulérien | Eulérien diagonal | Magique |
|---|---|---|---|
| 1 | Oui | Oui | Oui |
| 2 | Non | Non | Non |
| 3 | Oui | Non | Oui |
| 4 | Oui | Oui | Oui |

En taille $1$, prendre $A=B=(0)$ et $M=(0)$.

En taille $2$, Q2.1 et Q2.5 excluent un carré eulérien, puisque le carré réduit est cyclique et que l’existence d’un orthogonal se conserve par équivalence. La première ligne et la diagonale principale ont le coefficient supérieur gauche en commun. L’égalité de leurs sommes impose que les coefficients supérieur droit et inférieur droit soient égaux, ce qui est interdit dans un carré magique.

En taille $3$, prendre $A(i,j)=(i+j)\bmod 3$ et $B(i,j)=(i+2j)\bmod 3$. Les deux carrés sont latins. La différence $B(i,j)-A(i,j)$ donne $j$ modulo 3.

On retrouve ensuite $i$ à partir de $A(i,j)$. Ils sont donc orthogonaux. Si un carré latin de taille $3$ était diagonal, ses deux diagonales, qui partagent le centre, auraient le même ensemble de deux symboles aux coins. En notant les coins supérieurs $a,b$ et les coins inférieurs $d,e$, on aurait $\{a,e\}=\{b,d\}$.

Comme $a\ne b$, il faudrait $a=d$, ce qui est impossible dans la première colonne. En revanche,

$$M_3=\begin{pmatrix}7&0&5\\2&4&6\\3&8&1\end{pmatrix}$$

est magique, de somme $12$.

En taille $4$, un carré eulérien diagonal et le carré magique qu’il donne par Q2.6 sont

$$A=\begin{pmatrix}0&2&3&1\\1&3&2&0\\2&0&1&3\\3&1&0&2\end{pmatrix},$$

$$B=\begin{pmatrix}0&3&1&2\\1&2&0&3\\2&1&3&0\\3&0&2&1\end{pmatrix},$$

$$M_4=\begin{pmatrix}0&11&13&6\\5&14&8&3\\10&1&7&12\\15&4&2&9\end{pmatrix}.$$

Pour vérifier l’orthogonalité, identifions les symboles à $(\mathbb Z/2\mathbb Z)^2$ par leurs bits. Soit $T$ la permutation qui fixe 0 et fait le cycle des symboles 1, 2, 3 dans cet ordre. Les deux tables sont données par $i+T(j)$ et $i+T^2(j)$ en addition binaire. Pour $j$ non nul, ses deux images par le cycle et son carré sont les deux autres symboles non nuls. Leur somme vaut donc $j$.

Ainsi $A(i,j)+B(i,j)=j$ en addition binaire, ce qui permet de retrouver aussi $i$. La lecture des lignes, colonnes et diagonales des deux tables confirme la propriété latine diagonale. La somme magique de $M_4$ vaut $30$.

Pour reconstruire les deux tables d’ordre $4$, remarquez que le cycle $T$ et son carré sont des permutations, d’où la propriété latine des formules. La transformation $T$ est additive, car la somme de deux symboles non nuls distincts est le troisième, et la somme de deux symboles égaux vaut $0$. Sur la diagonale principale, les valeurs des deux tables sont $T^2(i)$ et $T(i)$ en tenant compte des sommes binaires.

L’anti-diagonale s’obtient en remplaçant $j=i$ par $j=i+3$ en addition binaire. Par additivité, cela ajoute une constante à chacune des suites de valeurs.

> [!PIEGE]
> Q2.6 donne une implication. En taille $3$, une construction directe du carré magique est possible même si les diagonales excluent tout carré eulérien diagonal.

### Q2.8

> [!INDICATION]
> Sur une ligne, une colonne et chacune des diagonales, écrivez le symbole comme fonction affine d’une seule coordonnée.

> [!INDICATION]
> Pour l’orthogonalité, réunissez les deux formules dans une seule application modulo $n$ et revenez à la partie 1.

#### Solution

Sur une ligne de $A(i,j)=(ai+bj)\bmod n$, on a une translation de la multiplication par $b$ modulo $n$. Sur une colonne, le coefficient multiplicateur est $a$. **La condition pour être latin est $a\wedge n=b\wedge n=1$.**

La diagonale a pour coefficient multiplicateur $a+b$. L’anti-diagonale s’obtient en remplaçant $j$ par $n-1-i$, ce qui donne le multiplicateur $a-b$ et une constante. **Pour être latin diagonal, il faut et il suffit de plus que $(a+b)\wedge n=(a-b)\wedge n=1$.**

Pour deux carrés latins de coefficients $(a,b)$ et $(c,d)$, l’application qui associe à $(i,j)$ le couple des symboles est celle de la matrice

$$U=\begin{pmatrix}a&b\\c&d\end{pmatrix}$$

modulo $n$. L’orthogonalité équivaut à sa bijectivité sur $\mathcal N_n^2$, donc par Q1.8 à

$$\boxed{(ad-bc)\wedge n=1}.$$

> [!METHODE]
> Une application affine des résidus a la même injectivité que sa partie linéaire, puisque toute translation est réversible. Pour un module supérieur à 1, la multiplication par $u$ est bijective exactement si $u$ est premier à $n$. Bézout donne l’inverse dans un sens. Dans l’autre, si $g=u\wedge n>1$, alors $0$ et $n/g$ ont la même image.
>
> Les critères restent vrais pour $n=1$ puisque le domaine est un singleton et que tout pgcd avec $1$ vaut $1$.

### Q2.9

> [!INDICATION]
> Cherchez deux formes linéaires de petits coefficients dont les critères de Q2.8 n’introduisent que les premiers $2$ et $3$.

#### Solution

Prenons $A(i,j)=(i+2j)\bmod n$ et $B(i,j)=(2i+j)\bmod n$. Les multiplicateurs dans les lignes, colonnes et diagonales sont, au signe près, $1$, $2$ ou $3$. Le déterminant de la matrice des deux formes linéaires vaut $-3$.

Si $n$ n’est multiple ni de $2$ ni de $3$, Q2.8 donne un carré eulérien diagonal et Q2.6 fournit le carré magique.

Pour $n=5$, la construction donne le carré suivant, **de somme magique $60$**.

$$M_5=\begin{pmatrix}0&11&22&8&19\\7&18&4&10&21\\14&20&6&17&3\\16&2&13&24&5\\23&9&15&1&12\end{pmatrix}.$$

Pour calculer la table de taille $5$ à la main, faites progresser les deux composantes séparément. Quand on avance d’une colonne, la première augmente de 2 et la seconde de 1, modulo 5. D’une ligne à l’autre, ces rôles s’échangent. Appliquez le codage de Q2.6 une fois les deux résidus obtenus.

## Partie 3 — Hyper-rectangles latins

**Rappel de cours.** Pour un premier $\alpha$, l’occurrence $v_\alpha$ d’un produit est la somme des occurrences. La divisibilité se vérifie sur ces occurrences, premier par premier. Dans une boîte de dimension $d$, fixer une coordonnée donne une tranche dont le nombre de points est le produit des $d-1$ côtés libres. La multi-bijectivité impose que ce nombre soit divisible par le cardinal de l’ensemble d’arrivée.

**Étude des tailles compatibles élémentaires**

### Q3.1

> [!INDICATION]
> Fixez l’occupation de la dernière boîte. Écrivez les conditions sur les boîtes restantes, d’abord quand la dernière est pleine, puis quand elle ne l’est pas.

> [!INDICATION]
> Associez chaque répartition à une suite de choix de la dernière boîte libre. Que lit-on dans le tableau quand il ne reste qu’une boîte ?

#### Solution

Il faut $0\le c\le d$ et $cm\le n\le dm$. Ces conditions suffisent. On remplit $c$ boîtes. On distribue ensuite les $n-cm$ boules restantes dans les $d-c$ autres boîtes, dont la capacité totale vaut $(d-c)m$.

Dans la figure 2, la procédure $P(n,m,c,d)$ fixe l’occupation de la boîte d’indice $d-1$. Pour $d=1$, la seule occupation possible est $n$, que la procédure écrit dans le tableau.

S’il y a plusieurs boîtes et si la dernière contient $i<m$ boules, les autres doivent accueillir $n-i$ boules et compter au moins $c$ boîtes pleines. Les choix possibles sont exactement

$$i\in[\max(0,n-m(d-1)),\,\min(m-1,n-cm)].$$

En particulier, si $c=d$, cet intervalle est vide. Si la dernière boîte est pleine, il faut $n\ge m$. Les nouvelles données sont $n-m$ boules et au moins $\max(0,c-1)$ boîtes pleines.

Elles satisfont les conditions de faisabilité pour $d-1$ boîtes, puisque $n\le dm$ et $n\ge cm$. Ce sont précisément les deux branches du code. **La procédure visite chaque répartition admissible une fois**, par récurrence sur $d$. Chaque répartition est présente dans le tableau à une feuille. Le code imprimé ne contient aucune instruction d’émission.

Les deux bornes de la boucle proviennent de contraintes différentes. Pour le minimum, l’occupation est non négative et il faut laisser au plus $m(d-1)$ boules aux autres boîtes. Pour le maximum, la dernière boîte est sous le seuil $m$, et il faut réserver au moins $cm$ boules pour les boîtes pleines des autres indices. Une répartition impose une branche unique à chaque niveau, ce qui explique l’absence de doublons.

> [!PIEGE]
> Le cas d’une boîte pleine se traite à part, car lui seul fait baisser le nombre minimal de boîtes pleines encore nécessaires. Le test $n\ge m$ garantit que cette branche dispose de suffisamment de boules.

### Q3.2

> [!INDICATION]
> Fixez un premier de $p$ et remplacez les côtés par leurs occurrences. Quel produit privé d’un côté a l’occurrence la plus faible ?

> [!INDICATION]
> Pour la minimalité, distinguez le cas où l’inégalité est stricte et celui d’un unique exposant maximal.

#### Solution

Fixons un facteur premier $\alpha$ de $p$ d’occurrence $r$. Posons $e_i=v_\alpha(c_i)$ et $s=\sum_i e_i$. Soit $m=\max_i e_i$.

L’occurrence de $\alpha$ dans le produit sans $c_i$ est $s-e_i$. Les conditions de compatibilité pour ce premier équivalent donc à

$$\boxed{s-m\ge r}.$$

Si $s>r+m$, diviser par $\alpha$ une composante d’exposant positif réduit chacune de ces occurrences d’au plus $1$. La compatibilité est préservée. Si le maximum $m$ est atteint une seule fois, diminuer de $1$ cet exposant diminue à la fois la somme et le maximum de $1$. La compatibilité est également préservée. Les autres premiers sont inchangés dans les deux cas.

**Pour une taille élémentaire, $s=r+m$ et au moins deux composantes ont l’occurrence $m$.**

Une taille élémentaire ne contient aucun premier étranger à $p$, puisqu’on pourrait retirer ce facteur. Réciproquement, si pour chaque premier de $p$ les deux conditions précédentes sont remplies, toute diminution d’un exposant positif laisse au moins une autre composante d’occurrence maximale. Le produit qui exclut cette composante perd alors une unité d’occurrence et cesse d’être divisible par $p$. Comme la compatibilité se conserve quand on augmente les tailles par des multiples, exclure ces divisions par un seul premier suffit à établir l’élémentarité.

> [!METHODE]
> La compatibilité fournit une inégalité pour chaque côté omis, mais pour un premier donné il suffit de la vérifier au côté de plus grande occurrence. Pour décider si une taille est minimale, testez les divisions d’un seul côté par un seul premier. Si une taille compatible plus petite existait au sens de la divisibilité, on pourrait rejoindre cette taille en une suite de divisions dont le premier pas serait encore compatible.

### Q3.3

> [!INDICATION]
> Interprétez les exposants comme des nombres de boules. Identifiez les quatre arguments de $P$ lorsque le maximum est fixé.

> [!INDICATION]
> Raisonnez séparément pour chaque premier de la factorisation. À quel moment faut-il conserver le contenu du tableau de la procédure ?

#### Solution

Pour $p=\alpha^r$, à maximum $m$ fixé, les exposants forment exactement les répartitions obtenues par $P(r+m,m,2,d)$, avec émission de la boîte à chaque feuille. En effet, ils ont pour somme $r+m$, sont au plus $m$ et atteignent $m$ au moins deux fois.

Le domaine de $m$ s’obtient par $2m\le r+m\le dm$.

$$m\in\left[\left\lceil\frac{r}{d-1}\right\rceil,r\right]$$

Voici une transcription en Python de $P$ avec l’émission ajoutée. La fonction `tailles_primaires` reçoit un premier `alpha`, une occurrence `r` strictement positive et la dimension `d` au moins égale à $2$.

```python
def tailles_primaires(alpha, r, d):
    boite = [0] * d

    def P(n, m, c, nombre_boites):
        indice = nombre_boites - 1
        if nombre_boites == 1:
            boite[0] = n
            yield tuple(alpha ** exposant for exposant in boite)
            return

        debut = max(0, n - m * indice)
        fin = min(m - 1, n - c * m)
        for occupation in range(debut, fin + 1):
            boite[indice] = occupation
            yield from P(n - occupation, m, c, indice)

        if n >= m:
            boite[indice] = m
            yield from P(n - m, m, max(0, c - 1), indice)

    premier_maximum = (r + d - 2) // (d - 1)
    for maximum in range(premier_maximum, r + 1):
        yield from P(r + maximum, maximum, 2, d)
```

Pour un entier quelconque $p$, on le factorise, on choisit une taille primaire pour chaque puissance première de la factorisation et on multiplie les tailles choisies composante par composante. **Ce procédé énumère exactement les tailles élémentaires**, par le critère de Q3.2 et l’unicité des exposants premiers. Pour $p=1$, il donne le seul $d$-uplet $(1,\ldots,1)$.

Par exemple, en dimension 3 pour $p=\alpha^2$, les maxima à essayer sont 1 et 2. Pour le premier, les trois exposants valent $1$, donnant $(\alpha,\alpha,\alpha)$. Pour le second, il y a deux exposants $2$ et un exposant $0$.

On obtient les trois placements du côté $1$ parmi deux côtés $\alpha^2$.

> [!PIEGE]
> Le tableau des boîtes est modifié lors du retour en arrière. Le programme émet un tuple construit à la feuille, ce qui préserve la répartition avant les modifications suivantes. Il traite des boîtes distinctes, donc les permutations des composantes correspondent à des tailles distinctes sauf si les composantes échangées sont égales.

**Une construction particulière d’hyper-rectangles latins de la forme $A_{\vec a}$**

### Q3.4

> [!INDICATION]
> Écrivez le produit $Ax$ comme somme de colonnes. Isolez la contribution de la coordonnée fixée et étudiez son effet sur les effectifs dans l’image.

#### Solution

Fixons l’indice de tranche $i$ et notons $A_i$ la colonne correspondante de $A$. Quand $x_i=k$, les coordonnées restantes parcourent $\mathcal N_{\vec b}$, et

$$A_{\vec a}(x)=(By+kA_i)\bmod\vec a,$$

où $y$ désigne le vecteur de ces coordonnées. L’ajout de $kA_i$ modulo $\vec a$ permute la boîte d’arrivée.

**Pour une coordonnée fixée, la multi-bijectivité de la tranche $k=0$ équivaut à celle de toutes les tranches parallèles.** Pour $k=0$, l’application est précisément $B_{\vec a}$ sur $\mathcal N_{\vec b}$. On obtient les trois équivalences.

> [!METHODE]
> Pour comparer deux tranches parallèles, réindexez les points par les coordonnées libres. L’application change seulement par une addition constante modulo $\vec a$. La multiplicité d’une valeur dans une tranche est celle de la valeur translatée dans l’autre, ce qui suffit pour étendre une preuve faite dans la tranche d’indice $0$.

### Q3.5

> [!INDICATION]
> Comptez les points d’une tranche de deux façons, puis comparez des tranches obtenues en omettant des côtés différents.

> [!INDICATION]
> Pour la construction, imaginez des équations qui associent deux variables voisines. Fixer l’une des variables doit permettre de retrouver les voisines de proche en proche.

#### Solution

Si chaque tranche est bijective vers un ensemble de cardinal $p$, alors, pour tout $i$,

$$\prod_{j\ne i}c_j=p.$$

En multipliant par $c_i$, on voit que $pc_i$ est indépendant de $i$. Ainsi tous les côtés valent le même entier $q$, et **$p=q^{d-1}$**.

Réciproquement, prenons comme ensemble d’arrivée $\mathcal N_q^{d-1}$ et définissons les sorties de la matrice bidiagonale par

$$y_j=(x_j+x_{j+1})\bmod q$$

pour $0\le j\le d-2$. Sur la tranche $x_i=k$, une sortie donnée détermine les coordonnées à gauche de $i$ par soustractions en remontant depuis $k$. Elle détermine ceux à droite par soustractions en descendant. À chaque étape, on prend l’unique résidu dans $\mathcal N_q$. **Chaque tranche est bijective** et la construction donne l’hyper-cube voulu.

Par exemple, en dimension 3, les deux sorties sont les sommes des variables d’indices 0 et 1 puis 1 et 2, modulo $q$. Sur la tranche $x_1=k$, les deux autres variables sont retrouvées en soustrayant $k$ aux deux sorties. Sur la tranche $x_0=k$, la première équation donne $x_1$, puis la seconde donne $x_2$. La chaîne de calcul reste de même nature quelle que soit la position de la coordonnée fixée.

### Q3.6

> [!INDICATION]
> Séparez les tranches qui laissent libre la dernière coordonnée de celles qui la fixent. Pour la première famille, comptez les antécédents des premières sorties puis complétez la dernière.

> [!INDICATION]
> Dans une tranche qui laisse libre $x_{d-1}$, fixez un antécédent des premières sorties. La dernière sortie parcourt des périodes complètes, même si son décalage varie selon cet antécédent.

#### Solution

Pour un vecteur ou une matrice, la notation soulignée renvoie ici aux données de dimension inférieure de l’énoncé. Écrivons $x=(\underline x,x_{d-1})$. Les $d-2$ premières sorties de $A_{\vec a}(x)$ proviennent de $\underline A_{\underline{\vec a}}(\underline x)$. La dernière sortie vaut

$$(z\cdot\underline x+x_{d-1})\bmod a_{d-2}.$$

Sur une tranche $x_i=0$ avec $i<d-1$, chaque valeur des premières sorties a le même nombre d’antécédents $\underline x$, par hypothèse. Pour chacun de ces antécédents, faire varier $x_{d-1}$ ajoute chaque résidu modulo $a_{d-2}$ exactement $c_{d-1}/a_{d-2}$ fois. La tranche est donc multi-bijective.

Celle d’indice $d-1$ est multi-bijective pour $x_{d-1}=0$ par hypothèse. **Q3.4 donne l’hyper-rectangle latin.**

> [!METHODE]
> Un comptage par étages peut multiplier deux nombres d’antécédents. Dans une tranche $x_i=0$ avec $i<d-1$, la récurrence fixe le premier nombre, qui concerne les coordonnées de sortie anciennes. La divisibilité règle le second nombre, identique quel que soit l’antécédent choisi pour ces premières sorties. La tranche $x_{d-1}=0$ demande une justification séparée et c’est elle qui motive la construction de Q3.10.

### Q3.7

> [!INDICATION]
> Introduisez les pgcd de $p$ avec les produits de fins de liste. Cherchez quels produits d’indices donnent des rapports télescopiques.

> [!INDICATION]
> Pour la dernière divisibilité, utilisez la compatibilité sur le produit où un côté bien choisi est omis, puis isolez les facteurs situés avant ce côté.

#### Solution

Posons $g=u\wedge v$. Extrayons le facteur $g$ du pgcd de $u$ et $vw$. Comme $u/g$ est premier à $v/g$, on trouve

$$\boxed{u\wedge(vw)=g\bigl((u/g)\wedge w\bigr)}.$$

Pour $1\le k\le d$, posons

$$G_k=p\wedge\prod_{j=k}^{d-1}c_j.$$

La compatibilité donne $G_1=p$ en omettant $c_0$, et $G_d=1$. La formule précédente donne

$$a_i=\frac{G_{i+1}}{G_{i+2}},$$

$$\frac{G_{i+1}}{G_{i+2}}=(p/G_{i+2})\wedge c_{i+1}.$$

Les $a_i$ sont donc des entiers strictement positifs qui divisent chacun $c_{i+1}$. Par télescopage, leur produit vaut $p$. On a ainsi les propriétés (1), (2) et (3).

Écrivons $g=p\wedge c_{d-1}$. Pour $k\le d-1$, la même identité donne

$$\frac{G_k}{g}=(p/g)\wedge\prod_{j=k}^{d-2}c_j.$$

Le rapport de deux termes consécutifs reproduit $a_i$ pour $i\le d-3$. C’est la propriété (4).

Pour (5), fixons $i\le d-2$ et notons $P_i$ le produit des composantes du préfixe sauf celle d’indice $i$. La compatibilité de $\vec c$ signifie en particulier que $p$ divise $P_i c_{d-1}$.

Après simplification par le pgcd $g$, le lemme de Gauss donne la divisibilité de $P_i$ par $p/g$. Ainsi $\underline{\vec c}$ est compatible avec $p/g$.

Enfin, omettons $c_{i+1}$ dans la condition de compatibilité. Le même argument montre que $\prod_{j=0}^ic_j$ est divisible par $p/G_{i+2}$. Ce dernier quotient vaut $\prod_{j=0}^ia_j$ par télescopage. **Les cinq propriétés sont établies.**

L’identité de pgcd peut se lire comme un mécanisme de répartition de facteurs. Une fois prélevé dans $u$ tout ce que le premier facteur peut donner, il reste à chercher dans $w$ la part encore disponible dans $u/g$. Dans la formule de l’énoncé, les $a_i$ mesurent successivement ce que chaque nouveau côté apporte en lisant les côtés depuis la droite.

> [!METHODE]
> Pour utiliser l’hypothèse de compatibilité, choisissez l’indice omis en fonction du produit que vous voulez contrôler. Omettre le premier côté donne le produit télescopique complet. Omettre $c_{i+1}$ laisse le produit des côtés d’indices au plus $i$ et le suffixe d’indices au moins $i+2$. Le pgcd de ce suffixe avec $p$ indique la part de divisibilité qui doit être fournie par le produit de gauche.

### Q3.8

> [!INDICATION]
> Commencez en taille $2$ par repérer une ligne dont vous pouvez calculer le pgcd. Son premier pivot étant connu, que reste-t-il à déterminer par le déterminant ?

> [!INDICATION]
> Pour généraliser, appliquez Bézout aux deux colonnes actives en partant de la droite. Suivez la première ligne et le premier coefficient non nul sous celle-ci.

#### Solution

La récurrence imprimée s’applique avec $v_{d-2}>0$ et tous les $s_i>0$, le cas utilisé ensuite. Si $C$ est inversible avec d’autres signes, on initialise avec $|v_{d-2}|$. La formule des pivots utilise alors $|s_i|$.

Si $v_{d-2}=0$ ou si un $s_i=0$, le déterminant est nul et la forme d’Hermite de Q1.5 ne s’applique pas.

En taille $2$, le premier pivot est $v_0\wedge v_1$ par Q1.2. Le second est $|s_0v_1|/(v_0\wedge v_1)$, puisque le produit des pivots vaut la valeur absolue du déterminant.

Dans le cas général, commençons à droite avec $r_{d-2}=|v_{d-2}|$, en changeant au besoin le signe de la dernière colonne. Au rang $i$ en descendant, on traite les colonnes $i$ et $i+1$. En première ligne, leurs coefficients sont $v_i$ et $r_{i+1}$.

Choisissons $x,y$ par Bézout avec $xv_i+yr_{i+1}=r_i$, où $r_i=v_i\wedge r_{i+1}$. Multiplions à droite ces deux colonnes par

$$U=\begin{pmatrix}x&r_{i+1}/r_i\\y&-v_i/r_i\end{pmatrix}.$$

Son déterminant vaut $-1$. La paire en ligne $0$ devient $(r_i,0)$. Avant l’opération, la colonne $i+1$ est une combinaison des colonnes initiales d’indices au moins $i+1$.

La paire en ligne $i+1$ est donc $(s_i,0)$. Les deux colonnes s’annulent aux lignes 1 à $i$. Le pivot de la nouvelle colonne $i+1$ vaut $s_i r_{i+1}/r_i$. Après toutes les étapes, on a un triangulaire inférieur. On rend ses pivots positifs, puis on réduit les coefficients sous la diagonale comme en Q1.3. Cette dernière opération conserve les pivots. **La diagonale est donnée par**

$$\boxed{h_{i+1}=\frac{|s_i|r_{i+1}}{r_i}}$$

pour $0\le i\le d-3$, avec

$$\boxed{h_0=r_0}.$$

> [!METHODE]
> L’opération de Bézout assemble le suffixe actif en une colonne, avec son pgcd en tête. L’autre colonne reçoit un zéro en tête et fournit un pivot en dessous. Le traitement de droite à gauche laisse ce pivot intact pour toutes les étapes suivantes. L’intérêt de la diagonale du bloc $S$ est que, juste avant une opération, le coefficient $s_i$ se lit dans la colonne originale d’indice $i$.

> [!PIEGE]
> Par exemple, si $v_0=0$, $v_1=-1$ et $s_0=1$, la matrice est unimodulaire. Sa forme d’Hermite est l’identité par Q1.4, tandis que la récurrence imprimée donnerait un second pivot égal à $-1$. Les valeurs absolues corrigent le signe dans le cas inversible.

### Q3.9

> [!INDICATION]
> Isolez le pgcd qui intervient au dénominateur de $w_i$. Utilisez la divisibilité $a_i\mid c_{i+1}$ pour simplifier celui qui définit $r_i$.

> [!INDICATION]
> Dans la récurrence descendante, formez le quotient entier donné par la propriété (5). Appliquez ensuite Gauss à la part de $r_{i+1}$ que $c_{i+1}$ ne peut pas fournir.

#### Solution

Fixons un indice de la récurrence et écrivons $R=r_{i+1}$, $g=R\wedge c_{i+1}$ et $t=R\wedge a_i$. Par Q3.7 (3), $a_i$ divise $c_{i+1}$, donc $a_i\wedge g=t$.

Comme $w_i=R/g$, on obtient

$$\boxed{r_i=\frac{Rt}{g}}.$$

Alors

$$h_{i+1}=\frac{g a_i}{t}.$$

C’est le ppcm de $g$ et $a_i$. Ces entiers divisent tous deux $c_{i+1}$, donc **$h_{i+1}$ divise $c_{i+1}$**.

Notons $F_i=\prod_{j=0}^ia_j$ et $C_i=\prod_{j=0}^ic_j$, avec $F_{-1}=1$. Au rang initial, le produit $r_iF_{i-1}$ vaut $F_i$, qui divise $C_i$ par Q3.7 (5).

Supposons maintenant que $r_{i+1}F_i$ divise $C_{i+1}$. Puisque $F_i$ divise $C_i$ par la même propriété (5), on a

$$r_{i+1}\mid (C_i/F_i)c_{i+1}.$$

Après simplification par $\gcd(r_{i+1},c_{i+1})$, le lemme de Gauss donne $w_i\mid C_i/F_i$. Or $r_i$ divise $a_iw_i$. Ainsi

$$\boxed{r_iF_{i-1}\mid C_i}.$$

Au rang $0$, **$r_0$ divise $c_0$**.

> [!METHODE]
> L’hypothèse $R\mid cx$ entraîne que $R/(R\wedge c)$ divise $x$. En effet, après division de $R$ et de $c$ par leur pgcd, les deux facteurs sont premiers entre eux. Dans la descente, cette règle explique directement le rôle de $w_i$.
>
> Le produit utilisé à l’étape précédente possède un côté supplémentaire, $c_{i+1}$, et ce quotient mesure ce qui doit encore diviser la partie conservée.

### Q3.10

> [!INDICATION]
> Recensez les tranches qui sont déjà traitées par Q3.6. Pour celle qui reste, essayez d’obtenir une bijection sur un pavé dont les côtés divisent ceux de la tranche.

> [!INDICATION]
> Pour choisir la dernière ligne, faites apparaitre dans $B^{-1}\operatorname{diag}(\vec a)$ la matrice de Q3.8. Quels coefficients permettent d’utiliser la récurrence de Q3.9 ?

#### Solution

On choisit $\vec a$ par la formule (1) de l’énoncé. Construisons $A$ par récurrence sur $d$ avec la propriété supplémentaire que supprimer sa première colonne laisse un bloc triangulaire inférieur à diagonale $1$.

En dimension $2$, on a $a_0=p$ et $p$ divise chacun des côtés. On prend la ligne $(1,1)$. Dans chaque tranche, la coordonnée libre parcourt un nombre entier de périodes modulo $p$, ce qui établit le résultat et la propriété du bloc.

Pour $d\ge3$, Q3.7 (4) et (5) permet d’appliquer la construction à $\underline{\vec c}$ et $p/(p\wedge c_{d-1})$. On obtient $\underline A=(u\mid T)$ et le modulo associé est $\underline{\vec a}$. Le bloc $T$ est triangulaire inférieur à diagonale 1.

Calculons la ligne $w$ par Q3.9. On pose

$$\boxed{A=\begin{pmatrix}u&T&0\\1-wu&-wT&1\end{pmatrix}}.$$

Le bloc sans première colonne est triangulaire inférieur à diagonale $1$, comme requis. Notons $B$ la matrice obtenue en retirant la dernière colonne, et $D=\operatorname{diag}(\vec a)$. Posons

$$L=\begin{pmatrix}1&0\\u&T\end{pmatrix},$$

$$M=\begin{pmatrix}w&1\\I&0\end{pmatrix}.$$

On a $MB=L$, par multiplication des blocs. La matrice $M$ permute les coordonnées en envoyant la dernière en tête, puis ajoute une combinaison des autres à la première. Elle est donc unimodulaire, comme $L$ et $B$. Il vient

$$B^{-1}D=L^{-1}MD.$$

La matrice $MD$ a la forme de Q3.8. Ses premiers coefficients de ligne $0$ sont $v_i=w_i a_i$, et le dernier est $v_{d-2}=a_{d-2}$. Dans le bloc diagonal, on a $s_i=a_i$.

Si $MD=HQ$ est sa décomposition d’Hermite, $L^{-1}H$ est triangulaire inférieure avec la même diagonale que $H$. Les réductions de Q1.3 et l’unicité de Q1.5 montrent donc que $B^{-1}D$ a les mêmes pivots $h_i$ que $MD$. Le même argument vaut pour toute multiplication à gauche par une matrice unimodulaire triangulaire inférieure, après avoir rétabli les signes positifs sur la diagonale par changements de signe de colonnes.

Par Q3.9, $h_0=r_0$ divise $c_0$. Chacun des pivots suivants $h_i$ divise le côté correspondant $c_i$.

Q1.7 donne une bijection de $\mathcal N_{\vec h}$ vers $\mathcal N_{\vec a}$ par $B_{\vec a}$. Pavons $\mathcal N_{\underline{\vec c}}$ par des translatés de $\mathcal N_{\vec h}$. Sur chaque pavé, la translation des entrées ajoute une constante modulo $\vec a$ aux sorties. Chaque pavé donne ainsi exactement un antécédent par valeur d’arrivée.

En particulier, $A_{\vec a}$ est multi-bijective sur la tranche $x_{d-1}=0$. Enfin $a_{d-2}$ divise $c_{d-1}$ par Q3.7 (3). **Q3.6 achève la récurrence.**

Le programme de la dernière page effectue cette construction ligne par ligne. La ligne d’indice $i$ part de $e_0+e_{i+1}$. On en retranche $w_j$ fois chacune des lignes précédentes, pour $j$ décroissant. Leurs coefficients sont tous nuls au-delà de la colonne $i$, ce qui justifie la borne de la boucle interne.

Prenons l’exemple $(15,10,6)$ mentionné dans l’énoncé, avec $p=30$. La formule (1) donne $\vec a=(5,6)$. Le problème réduit a pour côtés $(15,10)$ et pour module $5$, et il utilise la ligne $(1,1)$.

On calcule successivement $w_0=3$, $r_0=3$ et $h_1=10$. On obtient

$$A=\begin{pmatrix}1&1&0\\-2&-3&1\end{pmatrix}.$$

La tranche où la troisième coordonnée vaut $0$ se pave en cinq translatés d’une boîte de côtés $(3,10)$. Chacun contient exactement un antécédent par couple de résidus. Sur une tranche qui fixe la première ou la deuxième coordonnée, faire varier la troisième sur ses six valeurs couvre exactement une période du second module.

> [!METHODE]
> La donnée à construire est la dernière ligne. Le reste est dicté par la récurrence et par la dernière colonne de Q3.6. Construire la ligne via $B^{-1}D$ permet de contrôler la diagonale d’Hermite, puis d’agrandir la bijection locale par translations. L’invariant triangulaire du bloc $T$ sert à recommencer cette même opération à la dimension suivante.

## Bilan

Dans la première partie, retenez les deux usages du pivot positif. Il borne le reste d’une division euclidienne et il empêche les collisions dans une boîte lorsque le premier coefficient non nul est trop grand. Pour la seconde partie, une vérification sur des alignements se ramène souvent à une permutation de résidus. L’orthogonalité demande, elle, de retrouver une cellule à partir d’un couple de symboles.

Dans la troisième partie, les occurrences règlent la compatibilité, tandis que les translations transportent les bijections à tous les pavés d’une tranche. Pour refaire Q3.10, reconstruisez d’abord l’exemple de taille $(15,10,6)$, puis identifiez précisément la tranche qui exige le calcul de la diagonale d’Hermite.
