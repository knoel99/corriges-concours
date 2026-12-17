# Mines-Ponts PC — Maths 1 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment prouver qu'une loi de présence dans le labyrinthe est la *seule* à rester inchangée au cours du temps ? Vérifier qu'une loi convient ne prend qu'un produit matriciel. Pour établir l'unicité, le sujet construit un projecteur à partir des puissances de la matrice de transition.

- **I — Premiers pas (Q1–Q5).** Traduire la règle de déplacement en récurrence sur les probabilités ; distinguer égalité des lois et indépendance.
- **II — Convergence dans $M_n(\mathbb R)$ (Q6–Q10).** Étudier une moyenne d'itérés sur deux sous-espaces, puis les reconnaître comme supplémentaires. Les outils sont le télescopage, une majoration en norme et le théorème du rang.
- **III — Matrices stochastiques (Q11–Q22).** Appliquer la partie II avec la norme infinie. Les étapes décisives sont un raisonnement sur la plus grande coordonnée d'un vecteur fixe, puis l'identification des lignes du projecteur limite.
- **IV — Application au labyrinthe (Q23–Q24).** Reprendre la loi trouvée en I, cette fois avec un résultat d'unicité.

**Gestion des trois heures, sans calculatrice.** Une répartition possible est de consacrer 25 minutes à I, 35 à II, 85 à III, 20 à IV et 15 à la relecture. Les Q11–Q14 sont accessibles directement par les définitions. En Q20 et Q22, mieux vaut revenir à l'image et au noyau du projecteur que tenter un calcul de déterminant. Les deux dernières questions sont courtes si l'on a bien repéré le rôle de la transposition.

**Pour remplacer le dessin dans l'extrait :** 1 est reliée aux quatre autres salles ; les tubes entre salles périphériques forment le cycle $2$–$3$–$4$–$5$–$2$. La revue explique comment lever l'ambiguïté laissée par la disparition des traits.

## Partie I — Premiers pas

La loi est écrite en **colonne**. Pour garder le bon ordre des indices, on peut toujours revenir à l'expérience suivante : partir d'une salle certaine et regarder quelle colonne de la matrice décrit le pas suivant.

### Q1
> [!INDICATION]
> Partitionner l'événement d'arrivée suivant la salle occupée juste avant le déplacement.

> [!INDICATION]
> Pour chaque départ possible, compter les tubes qui mènent en 1 et les rapporter au nombre de sorties de ce départ.

#### Solution

Notons $x_j(k)=\mathbb P(S_k=j)$ et $b_{ij}$ la probabilité prévue par la règle de déplacement pour passer de $j$ à $i$. Les cinq possibilités pour $S_k$ sont incompatibles et exhaustives. On a donc
$$
\begin{aligned}
\mathbb P(S_{k+1}=1)
&=\sum_{j=1}^5\mathbb P(S_{k+1}=1,\ S_k=j)\\
&=\sum_{j=1}^5 b_{1j}x_j(k).
\end{aligned}
$$

Le départ de la salle 1 ne contribue pas : le rat doit la quitter. Pour tout départ périphérique, exactement un des trois tubes conduit en 1. Ainsi,
$$\boxed{\mathbb P(S_{k+1}=1)=\frac13\bigl(x_2(k)+x_3(k)+x_4(k)+x_5(k)\bigr)}$$

> [!PIEGE]
> La salle 1 a quatre voisines, mais on ne divise pas par quatre pour y **arriver**. Le dénominateur se lit dans la salle d'où part le rat.

### Q2
> [!INDICATION]
> Prendre provisoirement $X_k=e_j$, le $j$-ième vecteur de la base canonique. Que représente alors le produit $Be_j$ ?

#### Solution

Pour un départ certain de $j$, le vecteur des probabilités d'arrivée est $Be_j$, donc la colonne $j$ de $B$. On peut la remplir à l'aide du tableau suivant.

| Départ | Arrivées possibles | Probabilité de chaque arrivée possible |
|---|---|---|
| 1 | 2, 3, 4, 5 | $1/4$ |
| 2 | 1, 3, 5 | $1/3$ |
| 3 | 1, 2, 4 | $1/3$ |
| 4 | 1, 3, 5 | $1/3$ |
| 5 | 1, 2, 4 | $1/3$ |

Pour un départ de loi quelconque, les probabilités totales pondèrent ces colonnes par les $x_j(k)$. On obtient bien $X_{k+1}=BX_k$, avec
$$
B=
\begin{pmatrix}
0&1/3&1/3&1/3&1/3\\
1/4&0&1/3&0&1/3\\
1/4&1/3&0&1/3&0\\
1/4&0&1/3&0&1/3\\
1/4&1/3&0&1/3&0
\end{pmatrix}.
$$

> [!METHODE]
> Relire la deuxième colonne : elle doit redonner exactement l'exemple de l'énoncé. C'est un contrôle du sens des transitions, plus discriminant que la seule vérification des coefficients non nuls.

### Q3
> [!INDICATION]
> Chercher comment écrire simultanément les cinq sommes de colonnes à l'aide de la matrice transposée.

#### Solution

Soit $U=\begin{pmatrix}1&1&1&1&1\end{pmatrix}^{\mathsf T}$. Pour tout $j$,
$$(B^{\mathsf T}U)_j=\sum_{i=1}^5 b_{ij}.$$

La somme de droite vaut 1 : c'est la probabilité d'arriver dans l'une des cinq salles en partant de $j$. Ainsi $B^{\mathsf T}U=U$. La colonne $U$ étant non nulle, **1 est valeur propre de $B^{\mathsf T}$ et $U$ est un vecteur propre associé.**

### Q4
> [!INDICATION]
> La même matrice actualise la loi à chaque instant. Quelle vérification portant sur un seul pas suffirait ?

> [!INDICATION]
> Calculer la masse reçue par la salle centrale, puis par une salle périphérique : ces deux types de salles n'ont pas les mêmes voisines.

#### Solution

Notons $\pi=\frac1{16}\begin{pmatrix}4&3&3&3&3\end{pmatrix}^{\mathsf T}$ la loi proposée. La salle 1 reçoit une contribution de chacune des quatre salles périphériques :
$$
\begin{aligned}
(B\pi)_1
&=4\cdot\frac13\cdot\frac3{16}\\
&=\frac14.
\end{aligned}
$$

Une salle périphérique $i$ reçoit une contribution de la salle 1 et deux contributions d'autres salles périphériques :
$$
\begin{aligned}
(B\pi)_i
&=\frac14\cdot\frac14+2\cdot\frac13\cdot\frac3{16}\\
&=\frac3{16}.
\end{aligned}
$$

On a retrouvé $B\pi=\pi$. Si $X_k=\pi$, la récurrence donne donc $X_{k+1}=\pi$. L'initialisation est l'hypothèse de la question : **toutes les variables $S_k$ ont la loi $\pi$.**

> [!METHODE]
> Ce calcul se généralise aux déplacements équiprobables sur les voisins d'un sommet dans un graphe non orienté. Si la masse d'une salle est proportionnelle à son nombre de sorties, la quantité envoyée par tube est la même partout. Chaque salle reçoit alors exactement la masse qu'elle a envoyée.

### Q5
> [!INDICATION]
> Chercher un couple départ-arrivée impossible bien que chacune des deux salles considérées ait une probabilité de présence non nulle.

#### Solution

Prenons les événements $C=\{S_0=1\}$ et $D=\{S_1=1\}$. On a $\mathbb P(C\cap D)=0$ : il n'y a pas de tube permettant de rester en 1. Pourtant, d'après Q4,
$$\mathbb P(C)\mathbb P(D)=\frac1{16}.$$

La condition de factorisation n'est pas satisfaite. **$S_0$ et $S_1$ ne sont pas indépendantes.**

> [!PIEGE]
> Une loi inchangée décrit ce qu'on observe à un instant isolé. L'indépendance porte sur ce qu'on apprend d'un instant en observant l'autre.

## Partie II — Convergence dans $M_n(\mathbb R)$

L'inégalité $\|u(x)\|\leq\|x\|$ permet de borner les itérés ; elle n'affirme pas qu'ils convergent. C'est la **moyenne** des itérés qui va avoir une limite. Posons $K=\ker(u-I_E)$ et $F=\operatorname{Im}(u-I_E)$.

### Q6
> [!INDICATION]
> Comparer les termes successifs de la moyenne lorsque son argument est un point fixe.

#### Solution

Pour $x\in K$, l'égalité $u(x)=x$ donne par récurrence $u^\ell(x)=x$ pour tout entier $\ell\geq 0$, y compris pour l'exposant zéro. Dans $r_k(x)$, on additionne donc $k$ copies de $x$ et on divise par $k$. La suite est constante, de limite
$$\boxed{\lim_{k\to\infty}r_k(x)=x}$$

### Q7
> [!INDICATION]
> Traduire l'appartenance à l'image de $u-I_E$ en faisant intervenir un antécédent $y$.

> [!INDICATION]
> Écrire les premiers termes de la somme obtenue. Une fois les simplifications faites, appliquer l'hypothèse de norme.

#### Solution

Puisque $x\in F$, il existe $y$ tel que $x=u(y)-y$. Par linéarité,
$$u^\ell(x)=u^{\ell+1}(y)-u^\ell(y).$$

En sommant de $\ell=0$ à $k-1$, chaque terme intermédiaire apparaît une fois avec chaque signe. Il reste
$$r_k(x)=\frac{u^k(y)-y}{k}.$$

Par récurrence, $\|u^k(y)\|\leq\|y\|$ : un pas de plus ne peut pas augmenter la norme. On en déduit
$$
\begin{aligned}
\|r_k(x)\|
&\leq\frac{\|u^k(y)\|+\|y\|}{k}\\
&\leq\frac{2\|y\|}{k}.
\end{aligned}
$$

Le majorant tend vers zéro, d'où **$r_k(x)\to 0_E$**.

> [!METHODE]
> Pour la moyenne de différences successives, ce ne sont pas les termes individuels qui doivent tendre vers zéro. Après télescopage, il suffit que les deux termes de bord restent bornés.

### Q8
> [!INDICATION]
> Si un vecteur appartenait aux deux sous-espaces, que diraient les deux questions précédentes de la même suite ?

> [!INDICATION]
> Une fois l'intersection connue, il reste à justifier que la somme remplit $E$. Utiliser un théorème de dimension.

#### Solution

Prenons $x\in K\cap F$. Par Q6, $r_k(x)$ converge vers $x$ et, par Q7, vers $0_E$. Une suite convergente n'ayant qu'une limite, $x=0_E$. La somme de $K$ et $F$ est donc directe.

Appliqué à l'endomorphisme $u-I_E$, le théorème du rang donne
$$\dim K+\dim F=\dim E.$$

La somme directe a ainsi toute la dimension de $E$. Par conséquent,
$$\boxed{E=K\oplus F}$$

> [!PIEGE]
> Le théorème du rang seul ne suffit pas. Par exemple, pour l'application $(x,y)\mapsto(y,0)$ sur $\mathbb R^2$, le noyau et l'image ont bien des dimensions de somme 2, mais ils sont la même droite.

### Q9
> [!INDICATION]
> Utiliser la décomposition unique de Q8, puis étudier séparément les deux composantes de l'argument de $r_k$.

#### Solution

Écrivons $x=a+b$ avec $a\in K$ et $b\in F$. La somme d'endomorphismes définissant $r_k$ est linéaire, donc
$$r_k(x)=a+r_k(b).$$

D'après Q7, le second terme tend vers zéro. La limite $p(x)$ est ainsi la composante $a$ de la décomposition. L'application qui conserve cette composante et efface l'autre est **la projection sur $K$ parallèlement à $F$**. Elle est linéaire, d'image $K$, de noyau $F$, et vérifie $p^2=p$.

Il n'est pas question ici de projection *orthogonale* : aucun produit scalaire n'a été utilisé.

### Q10
> [!INDICATION]
> Pour contrôler toutes les colonnes d'une matrice, à quels vecteurs suffit-il de l'appliquer ?

#### Solution

Sur $\mathbb R^n$, prenons $u:X\mapsto AX$. L'hypothèse de la question est exactement celle de Q6–Q9. Soit $P$ la matrice du projecteur $p$ de Q9 dans la base canonique. Pour chaque vecteur $e_j$ de cette base, $R_ke_j=r_k(e_j)$ tend vers $Pe_j$.

Autrement dit, chaque colonne converge ; il en est donc de même de chaque coefficient. En dimension finie, cela donne la convergence de la suite de matrices, quelle que soit la norme choisie sur $M_n(\mathbb R)$. Enfin, $p^2=p$ se traduit matriciellement par
$$\boxed{P^2=P}$$

**La limite de $R_k$ est le projecteur matriciel sur $\ker(A-I_n)$ parallèlement à $\operatorname{Im}(A-I_n)$.**

> [!PIEGE]
> Ce résultat de la partie II ne porte pas sur la suite $A^k$. Par exemple, $A=-I_n$ respecte l'hypothèse de norme ; ses puissances alternent, tandis que leurs moyennes convergent vers zéro.

## Partie III — Matrices stochastiques

Les matrices sont désormais stochastiques **par lignes** : chaque ligne contient des coefficients positifs ou nuls de somme 1. Pour Q15 à Q22 s'ajoute une hypothèse sur une puissance $A^p$ ; la lettre $p$ y désigne un entier strictement positif.

### Q11
> [!INDICATION]
> Développer la coordonnée d'indice $i$ du produit $AU$.

#### Solution

Toutes les coordonnées de $U$ valent 1. Par définition du produit matriciel,
$$(AU)_i=\sum_{j=1}^n a_{ij}.$$

Demander que $AU$ soit égal à $U$ revient donc à demander que chacune de ces sommes soit égale à 1. **C'est exactement la condition (4)**, mais pas à elle seule toute la définition de la stochasticité : il faut aussi la condition de signe (3).

### Q12
> [!INDICATION]
> Pour un produit de deux matrices, vérifier séparément les signes des coefficients et l'action sur $U$.

#### Solution

Soient $A$ et $C$ stochastiques. Tout coefficient du produit s'écrit
$$(AC)_{ij}=\sum_{h=1}^n a_{ih}c_{hj}.$$

Chaque terme est positif ou nul. D'autre part,
$$
\begin{aligned}
(AC)U
&=A(CU)\\
&=AU\\
&=U.
\end{aligned}
$$

Les deux conditions sont remplies, donc **$AC$ est stochastique**.

### Q13
> [!INDICATION]
> Pour la fermeture, examiner une suite convergente de matrices stochastiques. Pour la convexité, examiner un point du segment entre deux telles matrices.

#### Solution

Soit $(A_m)$ une suite de matrices stochastiques qui converge vers $A$. Chaque coefficient de $A$ est limite de réels positifs ou nuls et reste positif ou nul. Dans chaque ligne, on peut passer à la limite dans la somme, puisqu'elle ne comporte que $n$ termes. La somme limite reste égale à 1. Par caractérisation séquentielle, **l'ensemble des matrices stochastiques est fermé**.

Pour la convexité, prenons $t\in[0,1]$ et deux matrices stochastiques $A,C$. Les coefficients de $tA+(1-t)C$ sont positifs ou nuls. La somme de chaque ligne est la moyenne pondérée, de poids $t$ et $1-t$, des deux sommes de lignes correspondantes : elle vaut encore 1. **Tout le segment est dans l'ensemble**, qui est donc convexe.

### Q14
> [!INDICATION]
> Au lieu de majorer chaque coefficient de $A$ par 1, garder les poids de la ligne jusqu'à la fin de l'estimation.

#### Solution

Chaque coordonnée de $X$ a une valeur absolue inférieure ou égale à $\|X\|_\infty$. Comme les coefficients de $A$ sont positifs ou nuls, l'inégalité triangulaire donne
$$
\begin{aligned}
\left|\sum_{j=1}^n a_{ij}x_j\right|
&\leq\sum_{j=1}^n a_{ij}|x_j|\\
&\leq\left(\sum_{j=1}^n a_{ij}\right)\|X\|_\infty\\
&=\|X\|_\infty.
\end{aligned}
$$

Cette borne vaut pour chaque ligne. En prenant le maximum des valeurs absolues à gauche, il vient
$$\boxed{\|AX\|_\infty\leq\|X\|_\infty}$$

> [!METHODE]
> Une coordonnée de sortie est une moyenne pondérée des coordonnées d'entrée. C'est pourquoi la norme infinie fournit ici la constante 1, exactement celle qu'exige la partie II.

### Q15
> [!INDICATION]
> Travailler avec une ligne de $A^p$ correspondant à une coordonnée maximale du vecteur fixe.

> [!INDICATION]
> Soustraire la moyenne pondérée à ce maximum. Quels sont les signes des termes de la différence ?

#### Solution

Notons $C=A^p$. Par stabilité par produit, cette matrice est stochastique ; par hypothèse, tous les $c_{ij}$ sont strictement positifs. Soit $X$ un vecteur fixe de $C$, et soit $s$ un indice où $x_s$ est maximal. L'égalité $CX=X$ à la ligne $s$ s'écrit
$$x_s=\sum_{j=1}^n c_{sj}x_j.$$

Remplaçons à gauche $x_s$ par $\sum_j c_{sj}x_s$, ce que permet la somme de ligne égale à 1. On obtient
$$\sum_{j=1}^n c_{sj}(x_s-x_j)=0.$$

Aucun terme n'est négatif. Aucun poids n'est nul. Il faut donc que chaque différence $x_s-x_j$ soit nulle. Ainsi $X=x_sU$. Réciproquement, toute colonne constante est fixe puisque $CU=U$. On a établi
$$\boxed{\ker(A^p-I_n)=\operatorname{Vect}(U)}$$

Comme $U\ne 0$, la dimension demandée est **1**.

> [!PIEGE]
> Avec un poids nul, l'égalité de la moyenne au maximum ne renseignerait pas sur la coordonnée correspondante. C'est bien la stricte positivité de $A^p$, et non la seule stochasticité de $A$, qui fait fonctionner cette preuve.

### Q16
> [!INDICATION]
> Itérer l'égalité de point fixe pour obtenir une inclusion entre les noyaux. Chercher ensuite un vecteur non nul dans le plus petit.

#### Solution

Tout $X$ fixé par $A$ est encore fixé après $p$ applications de $A$. Le noyau de $A-I_n$ est donc contenu dans celui de $A^p-I_n$, qui est la droite de Q15. Or $AU=U$ par stochasticité. Le premier noyau contient donc déjà cette droite. Ainsi,
$$\boxed{\ker(A-I_n)=\operatorname{Vect}(U)}$$

### Q17
> [!INDICATION]
> Identifier chacun des termes de la moyenne, y compris celui d'exposant zéro, puis examiner les poids qui leur sont affectés.

#### Solution

La moyenne porte sur $I_n,A,\ldots,A^{k-1}$. L'identité est stochastique ; les puissances d'exposant non nul le sont par Q12. Les $k$ poids valent $1/k$, sont positifs et ont pour somme 1. La convexité prouvée en Q13 montre que **$R_k$ est stochastique**, y compris pour $k=1$ où la moyenne se réduit à $I_n$.

### Q18
> [!INDICATION]
> Réunir Q10 et Q14. Pour déterminer le rang de la limite, reprendre la description géométrique de Q9.

> [!INDICATION]
> Quelle propriété de l'ensemble des matrices stochastiques permet de conserver la stochasticité au passage à la limite ?

#### Solution

La majoration en norme infinie assure l'hypothèse de la partie II. Les moyennes $R_k$ convergent donc vers une matrice $P$. Celle-ci représente un projecteur dont on connaît les deux sous-espaces :
$$
\begin{aligned}
\operatorname{Im}P&=\ker(A-I_n),\\
\ker P&=\operatorname{Im}(A-I_n).
\end{aligned}
$$

L'image est la droite engendrée par $U$ d'après Q16 ; le rang est donc 1. Par Q17, chaque $R_k$ est stochastique. La fermeture établie en Q13 assure que $P$ l'est aussi. Ainsi **$R_k$ converge vers une matrice stochastique de rang 1**.

> [!PIEGE]
> Le rang ne se transmet pas en général par passage à la limite. Ici, le rang de $P$ se lit sur son **image**, pas sur les rangs des matrices $R_k$.

### Q19
> [!INDICATION]
> Écrire chaque colonne de $P$ comme l'image d'un vecteur de la base canonique. Où cette image doit-elle se trouver ?

#### Solution

La colonne $j$ est $Pe_j$. Elle appartient à $\operatorname{Vect}(U)$ : il existe donc un scalaire $\lambda_j$ tel que $Pe_j=\lambda_j U$. Rangeons ces scalaires dans la ligne $L=\begin{pmatrix}\lambda_1&\cdots&\lambda_n\end{pmatrix}$. La colonne $j$ du produit $UL$ est précisément $\lambda_j U$, d'où
$$\boxed{P=UL}$$

Cela signifie que la *colonne* $j$ est constante, de valeur $\lambda_j$, et que chaque *ligne* est une copie de $L$. Puisque $P$ est stochastique par lignes, **$L$ est stochastique**. En particulier $LU=1$, relation de normalisation qui servira pour l'unicité.

### Q20
> [!INDICATION]
> Reprendre le noyau du projecteur : que fait $P$ à un vecteur de la forme $(A-I_n)X$ ?

> [!INDICATION]
> Pour l'unicité, partir d'une ligne invariante quelconque et la multiplier successivement par les puissances, par leur moyenne, puis par la limite.

#### Solution

Par Q18, tout vecteur de $\operatorname{Im}(A-I_n)$ est annulé par $P$. On a donc $P(A-I_n)=0$, autrement dit
$$\boxed{PA=P}$$

Les lignes de $PA$ sont égales à $LA$ ; celles de $P$ sont égales à $L$. Par identification, $LA=L$, ce qui donne l'existence d'une ligne stochastique invariante.

Pour l'unicité, soit $M$ une ligne stochastique telle que $MA=M$. Une récurrence donne $MA^\ell=M$ pour tout $\ell\geq 0$. En prenant la moyenne, on obtient $MR_k=M$. La multiplication par $M$ étant continue, $MP=M$.

Utilisons maintenant la normalisation : $MU$ est la somme des coefficients de $M$, soit 1. Alors
$$
\begin{aligned}
MP
&=M(UL)\\
&=(MU)L\\
&=L.
\end{aligned}
$$

En comparant les deux expressions de $MP$, on obtient $M=L$. **La ligne invariante stochastique est unique.**

> [!METHODE]
> On peut aussi retrouver $PA=P$ par le télescopage $R_kA-R_k=(A^k-I_n)/k$. Les coefficients de $A^k$ sont dans $[0,1]$, donc ce décalage d'un terme ne modifie pas la limite de la moyenne.

### Q21
> [!INDICATION]
> Choisir la puissance qui permet d'exploiter l'hypothèse de stricte positivité, puis examiner la coordonnée $j$ de la ligne invariante.

#### Solution

L'invariance $LA=L$ donne $LA^p=L$. Pour une colonne $j$ fixée, posons $m_j=\min_i(A^p)_{ij}$. C'est un minimum d'un nombre fini de réels strictement positifs, donc $m_j>0$. Comme les $\lambda_i$ sont positifs ou nuls,
$$
\begin{aligned}
\lambda_j
&=\sum_{i=1}^n\lambda_i(A^p)_{ij}\\
&\geq m_j\sum_{i=1}^n\lambda_i\\
&=m_j.
\end{aligned}
$$

Ainsi **$\lambda_j>0$ pour chaque $j$**. La normalisation seule ne l'aurait pas assuré : une ligne stochastique peut, en général, contenir des zéros.

### Q22
> [!INDICATION]
> Pour connaître la multiplicité dans le polynôme caractéristique, chercher une décomposition en sous-espaces stables, pas seulement la dimension d'un espace propre.

> [!INDICATION]
> Étudier les éventuels vecteurs fixes de la restriction de $A$ à $\operatorname{Im}(A-I_n)$.

#### Solution

Q8 est applicable grâce à Q14. Avec Q16, elle donne
$$\mathbb R^n=\operatorname{Vect}(U)\oplus F,\qquad F=\operatorname{Im}(A-I_n).$$

La droite engendrée par $U$ est stable et $A$ y agit comme l'identité. Le supplémentaire $F$ est également stable : si $Z=(A-I_n)Y$, alors $AZ=(A-I_n)AY$, qui appartient encore à $F$.

Dans une base formée de $U$ puis d'une base de $F$, la matrice de l'application est donc de la forme
$$
\begin{pmatrix}
1&0\\
0&D
\end{pmatrix},
$$
où $D$ représente la restriction à $F$. Un vecteur fixe de cette restriction serait à la fois dans $F$ et dans $\ker(A-I_n)$ ; il serait donc nul. Par conséquent, $\chi_D(1)\ne 0$. Or la forme par blocs donne
$$\chi_A(t)=(t-1)\chi_D(t).$$

Il y a exactement un facteur $t-1$ : **1 est valeur propre simple de $A$.**

> [!PIEGE]
> Q16 donne une multiplicité **géométrique** égale à 1. Pour obtenir la multiplicité **algébrique**, il fallait encore exclure que le second bloc fournisse un autre facteur $t-1$.

## Partie IV — Application au labyrinthe

La partie I actualisait une colonne de probabilités par $B$. La partie III caractérise une **ligne** invariante pour une matrice stochastique par lignes : c'est ici qu'intervient $A=B^{\mathsf T}$.

### Q23
> [!INDICATION]
> Transposer la relation de point fixe obtenue en Q4. À quel objet de la partie III la ligne obtenue peut-elle être identifiée ?

#### Solution

Les coefficients de $A$ sont positifs ou nuls et ses lignes sont les colonnes de $B$, de somme 1. La matrice $A$ est donc stochastique. L'énoncé admet la stricte positivité de $A^2$ : les résultats de Q15–Q22 s'appliquent avec $p=2$.

La loi $\pi=\frac1{16}\begin{pmatrix}4&3&3&3&3\end{pmatrix}^{\mathsf T}$ vérifie $B\pi=\pi$. En transposant,
$$\pi^{\mathsf T}A=\pi^{\mathsf T}.$$

La ligne $\pi^{\mathsf T}$ est stochastique. Par Q20, c'est donc $L$. Le produit $UL$ répète cette ligne cinq fois. **La limite demandée** est
$$
P=\frac1{16}
\begin{pmatrix}
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3
\end{pmatrix}.
$$

> [!PIEGE]
> On moyenne ici les puissances de $A$, pas celles de $B$. La matrice dont toutes les **colonnes** seraient égales à $\pi$ serait $P^{\mathsf T}$.

### Q24
> [!INDICATION]
> Écrire la condition que doit satisfaire une loi initiale dès le premier déplacement. Vérifier qu'elle suffit pour tous les déplacements suivants.

#### Solution

Soit $Y=X_0$ une colonne de probabilités. Si toutes les positions ont la même loi, on doit avoir $X_1=Y$. La récurrence se traduit donc au premier pas par $BY=Y$. Réciproquement, si cette égalité est satisfaite, une récurrence immédiate donne $X_k=Y$ à tout instant.

On cherche donc exactement les colonnes de probabilités dont la transposée vérifie $Y^{\mathsf T}A=Y^{\mathsf T}$. Or, d'après Q20 et Q23, il existe une et une seule telle ligne : $\pi^{\mathsf T}$. **L'unique loi initiale convenable attribue la probabilité $1/4$ à la salle 1 et $3/16$ à chacune des salles 2 à 5.**

L'égalité demandée est une égalité *au cours du temps*, salle par salle. Elle n'impose pas que toutes les salles soient équiprobables.

## Bilan

Trois méthodes sont réutilisables : choisir une convention de transition et la vérifier sur un départ certain ; étudier une moyenne d'itérés d'abord sur les vecteurs fixes, puis sur les différences $u(y)-y$ ; exploiter le cas d'égalité d'une moyenne pondérée à son maximum. Les prérequis à maîtriser sont le théorème du rang, la caractérisation d'un projecteur par son image et son noyau, et la factorisation du polynôme caractéristique sur une somme de sous-espaces stables.

**Complément : que donne le projecteur si l'on ne part pas de la loi stationnaire ?** Pour une loi initiale quelconque $Y$, la moyenne des **lois** jusqu'à l'instant $k-1$ est
$$\frac1k\sum_{\ell=0}^{k-1}X_\ell=R_k^{\mathsf T}Y.$$

Elle converge vers $P^{\mathsf T}Y$, donc vers $\pi$ puisque $P^{\mathsf T}=\pi U^{\mathsf T}$ et $U^{\mathsf T}Y=1$. C'est une conclusion sur les lois moyennées, distincte de la Q24, qui demandait quand la loi est déjà la même à chaque instant.
