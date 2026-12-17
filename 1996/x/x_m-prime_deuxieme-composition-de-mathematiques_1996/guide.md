# X M prime — Deuxième composition de mathématiques 1996 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie la nilpotence sur un corps commutatif arbitraire $K$. Les Q1 et Q2 traitent la dimension deux, les Q3 et Q4 fixent le calcul des blocs, puis les Q5 à Q10 construisent une base de triangularisation pour un endomorphisme. Les Q11 à Q16 passent à un espace entier d'endomorphismes et demandent une base qui convient à tous. On écrit $ST=S\circ T$, avec le facteur de droite appliqué en premier.

Les Q1, Q3 à Q7 et Q12 se ramènent à des arguments courts. Le calcul de la Q4 sert dans les deux dernières parties, en particulier pour les positions $(2,2)$, $(2,1)$ et $(3,1)$. Il vaut la peine de réserver du temps aux Q14 et Q15, où il est utile de suivre les images de sous-espaces avant de développer les produits.

## Première partie

**Rappel de cours.** En dimension finie, le rang et la dimension du noyau s'additionnent pour donner la dimension de l'espace de départ. Si un endomorphisme nilpotent stabilise une droite, il y agit par un scalaire dont une puissance est nulle, donc il annule la droite.

### Q1

> [!INDICATION]
> Encadrer le rang de $T$ en utilisant à la fois $T\ne 0$ et l'annulation d'une de ses puissances.

> [!INDICATION]
> Étudier l'action de $T$ sur son image. Partir ensuite d'un vecteur dont l'image est non nulle et utiliser cette image comme second vecteur de base.

#### Solution

**a)** Si $T$ était injectif, toute puissance de $T$ le serait aussi. Or $T^r$ est nul sur un espace de dimension deux. Ainsi le noyau est non nul. L'image est non nulle car $T\ne 0$. Le théorème du rang donne

$$
\boxed{\dim\ker T=1}
$$

$$
\boxed{\dim\operatorname{Im}T=1}
$$

**b)** Pour $y\in \operatorname{Im}T$, $Ty$ appartient encore à $\operatorname{Im}T$. La restriction de $T$ à cette droite est nilpotente puisque la restriction de $T^r$ y est nulle. Elle est donc nulle. Ainsi $T^2=0$ et **$r=2$**.

Prenons $u$ tel que $Tu\ne 0$. Dans une relation $\alpha u+\beta Tu=0$, appliquer $T$ donne $\alpha Tu=0$, donc $\alpha=0$. La relation initiale donne alors $\beta=0$. Les deux vecteurs forment une base. La première colonne de la matrice a pour coordonnées celles de $Tu$, le second vecteur de la base. La seconde est nulle car $T^2u=0$. D'où

$$
\boxed{\operatorname{Mat}_{(u,Tu)}(T)=\begin{pmatrix}0&0\\1&0\end{pmatrix}}
$$

> [!PIEGE]
> L'ordre $(u,Tu)$ fixe la position du coefficient $1$. Il se lit dans la première colonne, puisqu'il provient de l'image de $u$.

### Q2

> [!INDICATION]
> Choisir un élément non nul de $A$ et reprendre la base construite à la question précédente. Pour un autre élément, commencer par écrire l'image du premier vecteur de cette base.

> [!INDICATION]
> Utiliser la commutation pour obtenir l'image du second vecteur et la nilpotence pour étudier l'action sur la droite qu'il engendre.

#### Solution

Chaque $S\in A$ est nilpotent puisque la définition de la nilpotence de l'algèbre s'applique au produit dont tous les facteurs valent $S$. Prenons $T\in A$ non nul et une base $(u,Tu)$ comme à la Q1. Pour $S\in A$, écrivons $Su=a u+bTu$. La commutation et $T^2u=0$ donnent

$$
S(Tu)=T(Su)
$$

$$
T(Su)=aTu
$$

Le scalaire de l'action de $S$ sur $KTu$ est donc $a$, et la nilpotence de $S$ impose $a=0$. Sur $u$, $S$ et $bT$ valent tous deux $bTu$. Sur $Tu$, les deux s'annulent. Il s'ensuit que $S=bT$. Comme $A$ contient $T$ et est un espace vectoriel, toute valeur $b\in K$ est réalisée. **Les matrices des éléments de $A$ sont exactement**

$$
\boxed{\left\{\begin{pmatrix}0&0\\c&0\end{pmatrix}\ \middle|\ c\in K\right\}}
$$

## Deuxième partie

**Rappel de cours.** Une somme directe donne une décomposition unique de chaque vecteur. Le projecteur associé sur $E_i$ extrait sa composante dans $E_i$. Dans un tableau de blocs, le second indice désigne l'espace de départ, tandis que le premier désigne l'espace d'arrivée.

### Q3

> [!INDICATION]
> Commencer par un vecteur de $E_j$ et extraire la composante dans $E_i$ de son image. Passer ensuite à la somme des composantes d'un vecteur quelconque.

#### Solution

Pour $x\in E_j$, la composante dans $E_i$ de $Tx$ vaut $P_i(Tx)$. Cela donne la seule définition possible du bloc demandé

$$
\boxed{T_{i,j}=P_i\circ T|_{E_j}}
$$

Chaque bloc est linéaire comme composée d'une restriction linéaire et d'une projection. Pour $z\in E$, la décomposition $z=\sum_j z_j$ et la linéarité donnent

$$
(Tz)_i=\sum_{j=1}^n P_i(Tz_j)
$$

$$
(Tz)_i=\sum_{j=1}^n T_{i,j}(z_j)
$$

### Q4

> [!INDICATION]
> Prendre un vecteur de $E_j$. Suivre ses composantes après l'application de $T$, puis leur contribution à la composante d'indice $i$ après l'application de $S$.

#### Solution

Fixons $x\in E_j$. Pour chaque $k$, la composante dans $E_k$ de $Tx$ est $T_{k,j}(x)$. En appliquant $S$, cette composante contribue à la sortie dans $E_i$ par l'application $S_{i,k}$. On somme ces contributions et on obtient, comme identité entre applications de $E_j$ vers $E_i$,

$$
\boxed{(ST)_{i,j}=\sum_{k=1}^n S_{i,k}\circ T_{k,j}}
$$

> [!METHODE]
> Pour calculer un bloc de produit, fixer le départ et l'arrivée puis faire varier l'indice intermédiaire. Ici $T_{k,j}$ arrive dans l'espace $E_k$, qui est le domaine de $S_{i,k}$.

## Troisième partie

**Rappel de cours.** Dans une base ordonnée $(v_1,\ldots,v_n)$, une matrice est strictement triangulaire inférieure si chaque $v_j$ a une image dans le sous-espace engendré par les vecteurs d'indices strictement supérieurs à $j$. Les images des vecteurs de base se lisent dans les colonnes.

### Q5

> [!INDICATION]
> Utiliser la minimalité de $r$ pour choisir un vecteur dont un itéré d'ordre élevé est encore non nul. Tester cet itéré dans l'image et dans le noyau.

#### Solution

L'endomorphisme $T$ est non nul, donc $r\ge 2$. Par minimalité de $r$, $T^{r-1}$ est non nul. Choisissons donc $x\in E$ tel que $y=T^{r-1}x$ soit non nul. Comme $r-1\ge 1$, $y$ est l'image par $T$ de $T^{r-2}x$. De plus,

$$
Ty=T^rx
$$

Ce dernier vecteur est nul. Ainsi $y$ est un élément non nul de $E_3$. Enfin $E_3$ est inclus dans $\ker T$, sous-espace propre puisque $T\ne 0$. **Le sous-espace $E_3$ est non nul et propre.**

### Q6

> [!INDICATION]
> Reformuler l'égalité de l'intersection avec l'image comme une condition sur l'action de $T$ sur cette image.

#### Solution

L'intersection $E_3=\operatorname{Im}T\cap\ker T$ est égale à $\operatorname{Im}T$ exactement quand $T$ annule tous les vecteurs de la forme $Tx$. Autrement dit $T^2=0$. Or $T$ n'est pas nul. **La condition cherchée est exactement $r=2$.**

### Q7

> [!INDICATION]
> Pour repérer les blocs nuls, distinguer ce qu'impose l'espace d'arrivée de $T$ de ce qu'impose son action sur $E_3$.

#### Solution

Dans le cas $r\ge 3$ traité ici, la définition des supplémentaires donne deux sommes directes

$$
E=E_1\oplus\operatorname{Im}T
$$

$$
\operatorname{Im}T=E_2\oplus E_3
$$

La projection de $Tx$ sur $E_1$ est nulle pour tout $x\in E$. La première ligne de blocs est donc nulle. D'autre part, $T$ annule le sous-espace $E_3$ tout entier. La troisième colonne, qui représente les composantes des images de vecteurs de $E_3$, est donc nulle. On obtient

$$
\boxed{(T_{i,j})=\begin{pmatrix}
0&0&0\\
T_{2,1}&T_{2,2}&0\\
T_{3,1}&T_{3,2}&0
\end{pmatrix}}
$$

### Q8

> [!INDICATION]
> Calculer le bloc $(2,2)$ de $T^2$, puis chercher une récurrence pour les puissances suivantes.

> [!INDICATION]
> Pour construire la base, traiter d'abord le cas où $T$ annule son image. Dans le cas de la Q7, regarder quel bloc diagonal doit encore être triangulé.

#### Solution

Dans la situation de la Q7, la première ligne et la dernière colonne de blocs restent nulles pour les puissances d'exposant positif. Dans le calcul du bloc $(2,2)$ de $T^m T$, le terme intermédiaire d'indice $1$ est nul à cause de la première ligne de $T$. Celui d'indice $3$ est nul à cause de la dernière colonne de $T^m$. La récurrence issue de la Q4 donne

$$
(T^m)_{2,2}=(T_{2,2})^m
$$

pour tout $m\ge 1$. Pour $m=r$, le membre de gauche est nul. **Le bloc $T_{2,2}$ est nilpotent.** Géométriquement, ce bloc représente l'action induite par $T$ sur $\operatorname{Im}T/E_3$, identifié à $E_2$ par le choix du supplémentaire.

Raisonnons par récurrence sur la dimension pour l'existence d'une base de triangularisation de tout endomorphisme nilpotent. Pour l'endomorphisme nul, toute base convient, ce qui couvre notamment la dimension zéro. Si $T$ est d'ordre $2$, les images des vecteurs d'un supplémentaire de $\operatorname{Im}T$ appartiennent toutes à $\operatorname{Im}T$, et les vecteurs de $\operatorname{Im}T$ sont annulés. On concatène les bases de ces deux espaces dans cet ordre. Dans cette situation, un éventuel bloc $E_2$ serait de dimension zéro puisque $E_3=\operatorname{Im}T$.

Si $r\ge 3$, alors $E_2$ est de dimension inférieure à celle de $E$, car $E_3$ est non nul. On applique l'hypothèse de récurrence à $T_{2,2}$. On place la base obtenue entre une base de $E_1$ et une base de $E_3$. Les blocs hors de la diagonale qui peuvent être non nuls sont tous en dessous de celle-ci. Le bloc diagonal central est strictement triangulaire inférieur par construction et les deux autres blocs diagonaux sont nuls. **La matrice entière est donc strictement triangulaire inférieure.**

> [!PIEGE]
> Le sous-espace $E_2$ peut ne pas être stable par $T$. Le bloc $T_{2,2}$ applique $T$ puis projette le résultat sur $E_2$.

### Q9

> [!INDICATION]
> Dans la base de la Q8, suivre le plus petit indice susceptible de porter une composante après chaque application de $T$.

#### Solution

Posons $F_j=\operatorname{Vect}(v_j,\ldots,v_n)$ dans la base de la Q8, et $F_{n+1}=\{0\}$. La structure de la matrice donne, pour tout $1\le j\le n$,

$$
T(F_j)\subseteq F_{j+1}
$$

En partant de $F_1=E$ et en itérant $n$ fois, on obtient $T^n(E)\subseteq F_{n+1}$. D'où

$$
\boxed{r\le n}
$$

Une preuve directe de la borne consiste à reprendre $x$ tel que $T^{r-1}x\ne 0$. Dans une relation linéaire entre $x,Tx,\ldots,T^{r-1}x$, soit $j$ le premier indice dont le coefficient est non nul. L'application de $T^{r-1-j}$ annule tous les termes d'indice supérieur et laisse un multiple non nul de $T^{r-1}x$, contradiction. On obtient ainsi une famille libre de $r$ vecteurs.

### Q10

> [!INDICATION]
> Lire les colonnes de la matrice comme des images des vecteurs de la base naturelle. Rechercher une chaîne d'images assez longue pour fournir une base.

> [!INDICATION]
> Déduire l'image des colonnes non nulles. Calculer le noyau avant de choisir les deux supplémentaires.

#### Solution

La matrice de l'énoncé, en dimension quatre, est

$$
\operatorname{Mat}_{(e_1,e_2,e_3,e_4)}(T)=\begin{pmatrix}
0&0&0&0\\
0&0&0&1\\
1&0&0&0\\
0&0&1&0
\end{pmatrix}
$$

Le coefficient $1$ de la première colonne est à la troisième ligne, donc $Te_1=e_3$. Puis $Te_3=e_4$ et $Te_4=e_2$. La seconde colonne est nulle, donc $Te_2=0$. La chaîne issue de $e_1$ contient ainsi les quatre vecteurs de la base. En particulier $T^3e_1=e_2\ne 0$, alors que $T^4$ annule la base entière. **On atteint la borne de la Q9, avec $r=4=n$.**

L'image est engendrée par les trois colonnes non nulles. Ces colonnes sont indépendantes, donc le noyau est de dimension un. Puisqu'il contient $e_2$, on a

$$
\operatorname{Im}T=\operatorname{Vect}(e_2,e_3,e_4)
$$

$$
\ker T=Ke_2
$$

L'image contient le noyau et $E_3=Ke_2$. On peut prendre $E_1=Ke_1$, puis $E_2=\operatorname{Vect}(e_3,e_4)$. Sur $E_2$, le bloc $T_{2,2}$ envoie $e_3$ sur $e_4$ et annule $e_4$ parce que $Te_4$ est dans $E_3$. Ce bloc est nilpotent d'ordre deux.

La base $(e_1,e_3,e_4,e_2)$ est à la fois adaptée à la décomposition et ordonnée suivant la chaîne. La matrice dans cette base est

$$
\boxed{\operatorname{Mat}_{(e_1,e_3,e_4,e_2)}(T)=\begin{pmatrix}
0&0&0&0\\
1&0&0&0\\
0&1&0&0\\
0&0&1&0
\end{pmatrix}}
$$

## Quatrième partie

Pour un ensemble $\mathcal S$ d'applications linéaires, $\mathcal I(\mathcal S)$ désigne la somme de leurs images, et $\mathcal K(\mathcal S)$ l'intersection de leurs noyaux. Ici on pose $W=\mathcal I(A)$ et $E_3=W\cap\mathcal K(A)$. La somme des images est le plus petit sous-espace contenant toutes les sorties des éléments de $A$. Pour établir qu'une application linéaire annule cette somme, il suffit de vérifier qu'elle annule chaque image.

**Rappel de cours.** Si un endomorphisme de $X$ stabilise un sous-espace $U$, il induit un endomorphisme sur $X/U$ en envoyant la classe de $x$ sur la classe de son image. Il suffit de choisir un supplémentaire de $U$ pour calculer cette action par projection. Les produits d'endomorphismes induisent les produits correspondants sur le quotient.

### Q11

> [!INDICATION]
> Choisir un produit non nul dont la longueur est maximale. Étudier ce qui se passe quand on lui adjoint un facteur à gauche ou à droite.

#### Solution

L'algèbre étant non nulle, on a $r\ge 2$. Par minimalité de $r$, il existe $P\ne 0$ produit de $r-1$ éléments de $A$. Par stabilité de $A$ par multiplication, $P\in A$, donc $\operatorname{Im}P\subseteq W$. Pour tout $S\in A$, on a

$$
SP=0
$$

Il s'ensuit que chaque $S$ annule les vecteurs de $\operatorname{Im}P$. Ainsi

$$
\operatorname{Im}P\subseteq E_3
$$

Comme $P$ est non nul, $E_3$ est non nul. La multiplication dans l'autre ordre donne, pour tout $S\in A$,

$$
PS=0
$$

Cela signifie que $P$ annule chaque $\operatorname{Im}S$, donc leur somme $W$. Or $P\ne 0$ et $\ker P$ est un sous-espace propre de $E$. **On a $W\ne E$, et $E_3$, inclus dans $W$, est propre.**

> [!METHODE]
> Une multiplication à gauche teste quelles applications annulent l'image d'un produit. Une multiplication à droite teste quelles images sont dans son noyau. Ici la longueur maximale donne les deux informations.

### Q12

> [!INDICATION]
> Traduire l'égalité de sous-espaces en un énoncé sur l'action d'un élément quelconque de $A$ sur l'image d'un autre.

#### Solution

L'égalité $E_3=W$ signifie que $W\subseteq\mathcal K(A)$. Comme $W$ est la somme des images des $T\in A$, elle équivaut à ce que tout $S\in A$ annule chacune de ces images. C'est l'annulation de tout produit $ST$ de deux facteurs. Comme des produits à un facteur sont non nuls, **l'égalité a lieu exactement lorsque $r=2$.**

### Q13

> [!INDICATION]
> Appliquer le calcul de la Q4 au bloc central. Pour savoir quand ce bloc est toujours nul, traduire son annulation en une inclusion portant sur l'image de $W$.

> [!INDICATION]
> Reprendre la récurrence de la Q8 en cherchant cette fois une base commune pour les blocs centraux. Examiner à part le cas où tous les produits de deux facteurs s'annulent.

#### Solution

Sous l'hypothèse $r\ge 3$, on a $W=E_2\oplus E_3$ et $E=E_1\oplus E_2\oplus E_3$. Tout $T\in A$ envoie $E$ dans $W$ et annule $E_3$. Les mêmes arguments qu'à la Q7 donnent

$$
(T_{i,j})=\begin{pmatrix}
0&0&0\\
T_{2,1}&T_{2,2}&0\\
T_{3,1}&T_{3,2}&0
\end{pmatrix}
$$

**a)** L'application $T\mapsto T_{2,2}$ est linéaire. Dans le produit $ST$, seuls les blocs d'indice intermédiaire $2$ contribuent à la position $(2,2)$, puisque $T_{1,2}=0$ et $S_{2,3}=0$. On obtient

$$
(ST)_{2,2}=S_{2,2}T_{2,2}
$$

Le bloc est donc multiplicatif. En particulier, l'image $A_{2,2}$ est stable par produit et ses éléments commutent puisque ceux de $A$ commutent. Pour un produit de $r$ blocs, choisir un antécédent dans $A$ pour chaque facteur. Le produit des blocs est le bloc $(2,2)$ du produit des antécédents, qui est nul. Cela prouve la nilpotence de $A_{2,2}$.

Pour $T\in A$, la composante dans $E_2$ de $T(w)$ pour $w\in W$ ne dépend que de la composante dans $E_2$ de $w$, car $T$ annule $E_3$. Ainsi $T_{2,2}=0$ équivaut à $T(W)\subseteq E_3$. Si cette condition vaut pour chaque $T$, tout produit de trois facteurs est nul. Le facteur de droite envoie $E$ dans $W$, celui du milieu envoie $W$ dans $E_3$, celui de gauche annule $E_3$.

Inversement, si tous les produits de trois facteurs sont nuls, pour tout $S,T\in A$ l'application $ST$ annule les images des éléments de $A$, donc $W$. Chaque $T$ envoie alors $W$ dans $\mathcal K(A)$. Comme $T(W)\subseteq W$, on a bien $T(W)\subseteq E_3$. **Dans le régime $r\ge 3$, l'algèbre $A_{2,2}$ est nulle exactement lorsque $r=3$.**

**b)** Raisonnons par récurrence sur la dimension de l'espace ambiant. Pour l'algèbre nulle, toute base convient, ce qui couvre notamment la dimension zéro. Si $r=2$, la Q12 dit que $W=E_3$ et que tous les éléments de $A$ annulent $W$. Toute base d'un supplémentaire de $W$ suivie d'une base de $W$ donne alors la forme voulue pour tout $T\in A$.

Si $r\ge 3$, le sous-espace $E_2$ est de dimension strictement inférieure à celle de $E$, car $E_3\ne\{0\}$. La question **a)** permet d'appliquer l'hypothèse de récurrence à $A_{2,2}$. On obtient une seule base de $E_2$ dans laquelle tous les blocs $T_{2,2}$ sont strictement triangulaires inférieurs. On la place entre une base de $E_1$ et une base de $E_3$. Les autres blocs diagonaux sont nuls, et chaque bloc hors diagonale susceptible d'être non nul est sous la diagonale. **Toutes les matrices sont strictement triangulaires inférieures dans la même base.**

**c)** Dans la base commune $(v_1,\ldots,v_n)$, chaque $T\in A$ vérifie, avec $F_j=\operatorname{Vect}(v_j,\ldots,v_n)$ et $F_{n+1}=\{0\}$,

$$
T(F_j)\subseteq F_{j+1}
$$

La famille de sous-espaces $F_j$ étant commune, chaque facteur d'un produit fait avancer d'un cran, même si les facteurs diffèrent. Après $n$ facteurs, le produit annule $E$. Ainsi

$$
\boxed{r\le n}
$$

> [!PIEGE]
> Pour majorer $r$, il faut contrôler tous les produits de $n$ facteurs. Calculer seulement la puissance $T^n$ pour chaque $T$ laisse de côté les produits de facteurs différents.

### Q14

> [!INDICATION]
> Interpréter le bloc $(2,2)$ comme l'action sur un quotient de $W$. Un produit de blocs nul signifie que le produit correspondant envoie $W$ dans un certain sous-espace.

> [!INDICATION]
> Étudier ce que font un facteur placé avant et un facteur placé après un tel produit. Pour l'autre sens, repartir d'un produit maximal et utiliser que $W$ est engendré par des images.

#### Solution

On suppose désormais $r\ge 4$ et on note $r'$ l'ordre de nilpotence de $A_{2,2}$. Le sous-espace $W$ est stable par $A$, et $E_3$ est annulé par $A$. Via l'identification de $W/E_3$ à $E_2$, l'action induite par $T$ sur ce quotient est $T_{2,2}$. Un produit de blocs est donc nul exactement quand le produit correspondant d'éléments de $A$ envoie $W$ dans $E_3$.

Soit $P$ un produit de $r-2$ éléments de $A$. Pour $U\in A$, $PU$ a $r-1$ facteurs. Son image est dans $W$, et pour tout $S\in A$, $SPU=0$ car il y a $r$ facteurs. Ainsi $\operatorname{Im}(PU)\subseteq E_3$. En prenant la somme des images de tous les $U$, on obtient

$$
P(W)\subseteq E_3
$$

Tout produit de $r-2$ blocs se relève en un tel produit $P$. Il est donc nul, et $r'\le r-2$.

Pour l'inégalité réciproque, prenons un produit quelconque de $r'+2$ facteurs. Le premier facteur appliqué, à droite, envoie $E$ dans $W$. Les $r'$ facteurs centraux envoient $W$ dans $E_3$ d'après la définition de $r'$. Le facteur à gauche annule $E_3$. Le produit entier est donc nul. Par définition de $r$, on a $r\le r'+2$. Les deux inégalités donnent

$$
\boxed{r'=r-2}
$$

### Q15

> [!INDICATION]
> Pour l'invariance, chercher dans un produit $TS$ le bloc où intervient la composée $T_{2,2}S_{2,1}$. Utiliser la stabilité de $A$ par multiplication.

> [!INDICATION]
> Projeter $W$ sur $E_2$, puis examiner ce qui reste des images en passant au quotient par $\mathcal I(A_{2,1})$.

> [!INDICATION]
> Dans le quotient, si les images des endomorphismes induits engendrent tout l'espace, répéter cette propriété à l'intérieur de chaque image et utiliser la nilpotence.

#### Solution

Posons $F=\mathcal I(A_{2,1})$.

**a)** Le calcul de la position $(2,1)$ dans $TS$ donne, pour $T,S\in A$,

$$
T_{2,2}S_{2,1}=(TS)_{2,1}
$$

Comme $TS$ appartient à $A$, le membre de droite a son image dans $F$. Cela vaut pour chaque $S$, donc l'application $T_{2,2}$ envoie dans $F$ la somme des images des $S_{2,1}$. **Le sous-espace $F$ est stable par $T_{2,2}$ pour tout $T\in A$.**

**b)** Projetons $W=\sum_{T\in A}\operatorname{Im}T$ sur $E_2$ parallèlement à $E_3$. La projection de $W$ est $E_2$. Pour un $T$ fixé, la projection de son image est la somme des images de $T_{2,1}$ et de $T_{2,2}$, puisque les entrées de $E_1$ et $E_2$ peuvent varier indépendamment et que $T(E_3)=\{0\}$. On obtient

$$
E_2=F+\sum_{T\in A}T_{2,2}(E_2)
$$

Passons au quotient $V=E_2/F$. Pour $T\in A$, notons $B_T$ l'endomorphisme induit sur $V$ par $T_{2,2}$, qui existe d'après le **a)**. Dans la décomposition suggérée par l'énoncé, on place le supplémentaire de $F$ en premier, puis $F$. Le bloc diagonal supérieur gauche représente $B_T$, car il applique $T_{2,2}$ puis projette sur le supplémentaire parallèlement à $F$. Dans le quotient, l'égalité précédente devient

$$
V=\sum_{T\in A}B_T(V)
$$

Chaque $B_T$ est linéaire. On peut donc substituer le membre de droite à $V$ à l'intérieur de chaque terme. En itérant, on obtient, pour tout $m\ge 1$,

$$
V=\sum_{T_1,\ldots,T_m\in A}B_{T_1}\cdots B_{T_m}(V)
$$

Pour $m=r'$, le produit des $B_{T_i}$ est nul puisqu'il est induit par un produit de $r'$ éléments de $A_{2,2}$. La somme est alors nulle et $V=\{0\}$. Il s'ensuit que

$$
\boxed{\mathcal I(A_{2,1})=E_2}
$$

> [!METHODE]
> Une famille nilpotente ne peut engendrer un espace non nul par la somme de ses images. Dès qu'une identité de ce type apparaît, l'itérer avec la famille entière permet d'employer la nilpotence au rang voulu.

### Q16

> [!INDICATION]
> Comparer les blocs de la première colonne de $TS$ et $ST$ qui contiennent $S_{2,1}$. Utiliser ensuite le résultat de la Q15.

> [!INDICATION]
> Pour le dernier bloc, revenir au produit non nul choisi à la Q11 et localiser à la fois son image et son action sur $W$.

#### Solution

**a)** Soit $T\in A$ tel que $T_{2,1}=0$. Pour tout $S\in A$, la commutation appliquée au bloc $(2,1)$ donne

$$
T_{2,2}S_{2,1}=S_{2,2}T_{2,1}
$$

La même comparaison au bloc $(3,1)$ donne

$$
T_{3,2}S_{2,1}=S_{3,2}T_{2,1}
$$

Dans chacune des deux identités, le membre de droite est nul. Ainsi $T_{2,2}$ et $T_{3,2}$ annulent l'image de chaque $S_{2,1}$. La somme de ces images est $E_2$ par la Q15. **Les deux blocs sont donc nuls sur tout $E_2$.**

**b)** Le produit non nul $P$ de $r-1$ éléments de $A$ choisi à la Q11 appartient à $A$. Son image est incluse dans $E_3$, donc seules des composantes sur la troisième ligne peuvent subsister. Il annule $W=E_2\oplus E_3$, donc seules des composantes sur la première colonne peuvent subsister. Par conséquent $P_{2,1}=0$. Comme $P$ est non nul, **son bloc $P_{3,1}$ est non nul**, ce qui donne une réponse négative pour toute algèbre considérée.

Pour le voir sur un exemple dans le régime $r\ge 4$, prenons $N$ sur $K^4$ qui envoie $e_j$ sur $e_{j+1}$ pour $1\le j\le 3$ et annule $e_4$. L'espace $A=\operatorname{Vect}(N,N^2,N^3)$ est une algèbre commutative. Tout produit de quatre de ses éléments est nul parce que chaque terme du développement contient au moins quatre facteurs $N$. Or $N^3e_1=e_4\ne 0$, donc $r=4$. On a $W=\operatorname{Vect}(e_2,e_3,e_4)$ et $E_3=Ke_4$. En prenant $E_1=Ke_1$ et $E_2=\operatorname{Vect}(e_2,e_3)$, l'élément $N^3$ envoie $e_1$ sur $e_4$ et annule $W$. Son bloc $(3,1)$ est le seul non nul.

## Bilan

Pour isoler un sous-espace commun, partir d'un produit non nul de longueur maximale et tester sa multiplication à gauche et à droite. Pour triangulariser, organiser la base en suivant la destination des images, puis traiter le quotient central par récurrence. Le calcul par blocs permet ensuite de distinguer les deux usages d'un produit dans la dernière partie, mesurer la durée de l'action sur un quotient (Q14) et forcer l'annulation d'un quotient engendré par des images (Q15). Le théorème du rang, les sommes directes, la composition par blocs et les actions induites suffisent sur tout corps commutatif.
