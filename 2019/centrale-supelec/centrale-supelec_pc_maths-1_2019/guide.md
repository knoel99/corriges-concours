# Centrale-Supélec PC — Maths 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment choisir une base qui simplifie non pas une matrice, mais **toutes les matrices d'une algèbre** ? Deux idées guident l'épreuve : comprendre une famille à partir d'une matrice qui l'engendre, ou trouver un sous-espace stable par toute la famille.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I | Q1–Q9 | Tester la stabilité par produit, compter des coefficients libres, distinguer réduction réelle et complexe. |
| II | Q10–Q22 | Reconnaître les matrices circulantes comme polynômes en un décalage cyclique et construire une base propre commune. |
| III | Q23–Q29 | Utiliser un orthogonal de matrices pour faire apparaître un sous-espace stable de colonnes ; en déduire une dimension maximale. |
| IV | Q30–Q35 | Appliquer le théorème de Burnside, admis dans cette partie, puis raisonner par récurrence sur deux blocs. |
| V | Q36–Q40 | Démontrer Burnside en construisant un endomorphisme de rang $1$, puis toutes les matrices élémentaires. |

**Gestion des 4 heures.** La calculatrice est autorisée, mais l'essentiel se joue sur les indices, les dimensions et les changements de base. Un partage possible est de consacrer 30 minutes à I, 50 à II, 45 à III, 35 à IV, 60 à V et 20 à la relecture. Les calculs sur les colonnes de Q10–Q13 et les questions de cours Q23–Q25 sont abordables indépendamment des conclusions plus difficiles. Il est utile de réserver du temps à Q29, Q37 et Q40 : chacune demande de relier plusieurs résultats déjà établis.

## Partie I — Exemples de sous-algèbres

**Rappel de définition.** Il faut vérifier deux stabilités : celle d'un sous-espace vectoriel et celle par produit. Il n'est pas demandé de trouver l'identité parmi les éléments de la famille.

### I.A — Exemples de sous-algèbres de $\mathcal M_n(\mathbb K)$

### Q1
> [!INDICATION]
> Pour la stabilité linéaire, repérer les coefficients imposés nuls. Pour le produit, chercher à quelles conditions sur $k$ le terme $a_{ik}b_{kj}$ peut être non nul.

#### Solution

Le zéro appartient aux deux familles, et une combinaison linéaire conserve les zéros imposés sous la diagonale, ainsi que ceux de la diagonale dans le cas strict.

Pour le produit de deux matrices triangulaires supérieures, le terme $a_{ik}b_{kj}$ ne peut contribuer que si l'on a simultanément $i\le k$ et $k\le j$. Lorsque $i>j$, aucun $k$ ne convient : le coefficient du produit est nul. Dans le cas strict, il faut même $i<k<j$ ; cette fois, les coefficients diagonaux du produit sont nuls eux aussi. **Les deux familles sont des sous-algèbres.**

### Q2
> [!INDICATION]
> Pour deux matrices symétriques, comparer le transposé de leur produit au produit initial.

> [!INDICATION]
> Essayer une projection sur un axe et l'échange des deux axes. Pour l'antisymétrie, il suffit de tester un carré.

#### Solution

Si $D,S$ sont symétriques, le transposé de $DS$ est $SD$ : la symétrie du produit exigerait que les facteurs commutent. Prenons $D=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ et $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Le produit
$$DS=\begin{pmatrix}0&1\\0&0\end{pmatrix}$$
n'est pas symétrique.

Pour la seconde famille, prenons $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Elle vérifie $R^\top=-R$, mais $R^2=-I_2$ a des coefficients diagonaux non nuls et n'est pas antisymétrique. **Aucune des deux familles n'est une sous-algèbre**, sur $\mathbb R$ comme sur $\mathbb C$.

### Q3
> [!INDICATION]
> Peut-on conserver un contre-exemple de taille $2$ sans que les $n-2$ autres coordonnées interviennent dans la multiplication ?

#### Solution

À une matrice $U$ de taille $2$, associons la matrice $\operatorname{diag}(U,0_{n-2})$. Transposer cette matrice revient à transposer $U$ dans son premier bloc. Multiplier deux matrices ainsi construites revient à multiplier leurs premiers blocs et à laisser tous les autres coefficients nuls. Avec $D,S$ de Q2, le premier bloc du produit n'est pas symétrique ; avec $R$, le premier bloc du carré n'est pas antisymétrique. **Ni $\mathrm S_n(\mathbb K)$ ni $\mathrm A_n(\mathbb K)$ n'est stable par produit.**

### I.B — Exemples de sous-algèbres de $\mathcal L(E)$

### Q4
> [!INDICATION]
> Partir d'un vecteur quelconque de $F$ et suivre ses images par une combinaison linéaire, puis par une composée.

#### Solution

L'application nulle envoie $F$ dans $F$. Pour $u,v\in\mathcal A_F$ et $x\in F$, les deux vecteurs $u(x),v(x)$ sont dans $F$ ; toute combinaison linéaire de ces images y est donc aussi. Cela montre que $\mathcal A_F$ est un sous-espace vectoriel. Enfin $v(x)\in F$, et $u$ stabilise $F$ : l'image $u(v(x))$ reste dans $F$. On obtient bien **une sous-algèbre**.

### Q5
> [!INDICATION]
> Placer une base de $F$ en tête d'une base de $E$. Que représente la $j$-ième colonne de la matrice d'un endomorphisme ?

> [!INDICATION]
> Compter les coefficients qui doivent être nuls plutôt que d'additionner les dimensions de tous les blocs libres.

#### Solution

Soit $(e_1,\ldots,e_n)$ une base de $E$ dont les $p$ premiers vecteurs forment une base de $F$. Pour que $u$ stabilise $F$, il faut et il suffit que les $n-p$ dernières coordonnées de $u(e_j)$ soient nulles pour $1\le j\le p$. Il n'y a aucune condition pour $j>p$.

Les matrices obtenues sont donc **exactement** celles de la forme
$$\begin{pmatrix}A&B\\0&D\end{pmatrix},$$
où le bloc inférieur gauche a $n-p$ lignes et $p$ colonnes. Les coefficients situés en dehors de ce bloc peuvent être prescrits indépendamment :
$$\boxed{\dim\mathcal A_F=n^2-p(n-p)=n^2-pn+p^2}.$$

> [!PIEGE]
> Le bloc supérieur droit n'a pas à s'annuler. La stabilité de $F$ ne dit rien sur celle d'un supplémentaire de $F$.

### Q6
> [!INDICATION]
> Examiner le terme $p(n-p)$ que l'on retranche à $n^2$. Comparer sa valeur en $p$ à sa valeur en $1$ en factorisant la différence.

#### Solution

Pour $1\le p\le n-1$, on a
$$p(n-p)-(n-1)=(p-1)(n-1-p).$$
Les deux facteurs de droite sont positifs ou nuls. La quantité retranchée est donc au moins $n-1$. Elle vaut $n-1$ aux extrémités, et seulement aux extrémités :
$$\boxed{\max_{1\le p\le n-1}(n^2-pn+p^2)=n^2-n+1\quad(n\ge2)}.$$
Géométriquement, les deux choix de dimension qui réalisent le maximum correspondent à **une droite ou un hyperplan**. Pour $n=1$, il n'y a aucune dimension $p$ dans l'intervalle demandé.

### I.C — Exemples de sous-algèbres de $\mathcal M_2(\mathbb K)$ diagonalisables et non diagonalisables

### Q7
> [!INDICATION]
> Séparer les contributions des paramètres $a$ et $b$. Quel produit de matrices faut-il vraiment calculer une fois cette séparation effectuée ?

#### Solution

La contribution de $a$ est $aI_2$, celle de $b$ est $bR$, avec $R$ de Q2. L'ensemble est donc le sous-espace engendré par $I_2$ et $R$. Pour la stabilité par produit, les produits avec $I_2$ ne posent aucune difficulté ; le seul autre à connaître est $R^2=-I_2$. En développant, on obtient
$$(aI_2+bR)(cI_2+dR)=(ac-bd)I_2+(ad+bc)R.$$
Le membre de droite appartient à $\Gamma(\mathbb K)$ : **c'est une sous-algèbre**.

### Q8
> [!INDICATION]
> Si une base réelle convenait à toute la famille, elle conviendrait en particulier au générateur non scalaire de Q7.

#### Solution

La matrice $R$ appartient à la famille considérée. Son polynôme caractéristique $X^2+1$ n'a pas de racine réelle ; $R$ n'a donc même pas de vecteur propre réel. Une base réelle diagonalisant tous les éléments diagonaliserait $R$, ce qui est impossible. **$\Gamma(\mathbb R)$ n'est pas diagonalisable sur $\mathbb R$.**

### Q9
> [!INDICATION]
> Chercher les deux directions propres de $R$ en autorisant des coordonnées complexes. Étudier ensuite l'action de $aI_2+bR$ sur ces directions.

#### Solution

Les deux racines de $X^2+1$ dans $\mathbb C$ sont $\mathrm i$ et $-\mathrm i$. Le vecteur $(1,-\mathrm i)^\top$ a pour image par $R$ le vecteur $(\mathrm i,1)^\top$ : c'est un vecteur propre pour $\mathrm i$. De même, $(1,\mathrm i)^\top$ est propre pour $-\mathrm i$. Les valeurs propres étant distinctes, les deux vecteurs forment une base de $\mathbb C^2$.

Soit $P$ la matrice ayant ces vecteurs pour colonnes dans cet ordre. Dans la nouvelle base,
$$P^{-1}(aI_2+bR)P=\begin{pmatrix}a+\mathrm i b&0\\0&a-\mathrm i b\end{pmatrix}.$$
**La diagonalisation est commune à tous les couples $(a,b)$.**

> [!METHODE]
> Une base propre d'une matrice est automatiquement une base propre pour chacun de ses polynômes. La partie II reprend cette idée avec un générateur de taille $n$.

## Partie II — Une sous-algèbre commutative de $\mathcal M_n(\mathbb R)$

Une matrice de permutation se comprend par ses colonnes. Ici, le déplacement d'une colonne se répète périodiquement ; les indices modulo $n$ permettent de décrire toutes les puissances sans effectuer de produits coefficient par coefficient.

### II.A — Calcul des puissances de $J$

### Q10
> [!INDICATION]
> Écrire successivement les images des vecteurs de base. Pour la seconde puissance, ne pas oublier le passage du dernier vecteur au premier.

#### Solution

Prolongeons les indices des vecteurs canoniques par la convention $e_{j+n}=e_j$. On lit $Je_j=e_{j+1}$, et une nouvelle application donne $J^2e_j=e_{j+2}$. Ces images sont exactement les colonnes cherchées.

- Pour $n=2$, $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Deux échanges ramènent chaque vecteur à lui-même : $J^2=I_2$.
- Pour $n>2$, en écrivant les colonnes entières dans les matrices,
$$\begin{aligned}
J&=\begin{pmatrix}e_2&\cdots&e_n&e_1\end{pmatrix},\\
J^2&=\begin{pmatrix}e_3&\cdots&e_n&e_1&e_2\end{pmatrix}.
\end{aligned}$$

### Q11
> [!INDICATION]
> Pour identifier $J^k$, suivre le vecteur initial $e_j$ pendant $k$ déplacements avant de lire le coefficient de ligne $i$.

#### Solution

Avec la convention périodique de Q10, une récurrence donne $J^ke_j=e_{j+k}$ : le passage de $k$ à $k+1$ ajoute un déplacement. En particulier, $J^n$ fixe chaque vecteur de base, donc
$$\boxed{J^n=I_n}.$$

La colonne $j$ de $J^k$ ne présente qu'un seul $1$, sur la ligne dont l'indice est congru à $j+k$ modulo $n$. Pour $2\le k\le n-1$, cela précise tous les coefficients :
$$(J^k)_{ij}=\begin{cases}1&\text{si }i-j\equiv k\pmod n,\\0&\text{sinon.}\end{cases}$$

### Q12
> [!INDICATION]
> Fixer une position $(i,j)$ et repérer la puissance qui y place un $1$. Quel coefficient doit-on attribuer à cette puissance ?

#### Solution

Parmi les entiers de $0$ à $n-1$, il existe exactement un représentant de la classe de $i-j$ modulo $n$. Notons-le $k$. À la position $(i,j)$, la matrice $J^k$ vaut $1$ et toutes les autres puissances de cette liste valent $0$. Dans la somme pondérée par les $a_k$, on lit donc $a_k$ à cette position. C'est précisément la règle de construction donnée par l'énoncé :
$$\boxed{J(a_0,\ldots,a_{n-1})=a_0 I_n+a_1J+\cdots+a_{n-1}J^{n-1}}.$$

### II.B — Une base de $\mathcal A$

### Q13
> [!INDICATION]
> Le caractère générateur se lit à la question précédente. Pour la liberté, chercher une seule colonne où les $n$ coefficients d'une combinaison peuvent se lire séparément.

#### Solution

Q12, où les $a_k$ parcourent librement $\mathbb R$, identifie $\mathcal A$ à l'espace engendré par les puissances de $J$ d'exposants $0$ à $n-1$. Dans une relation linéaire nulle entre ces matrices, appliquons les deux membres à $e_1$. Il vient
$$a_0 e_1+a_1 e_2+\cdots+a_{n-1}e_n=0.$$
La base canonique est libre, donc chaque coefficient est nul. **Les $n$ puissances constituent une base ; en particulier $\dim_{\mathbb R}\mathcal A=n$.**

> [!METHODE]
> Pour prouver la liberté d'endomorphismes, il suffit parfois d'un vecteur bien choisi dont leurs images sont libres. Ici, toutes les images nécessaires sont les déplacements successifs de $e_1$.

### Q14
> [!INDICATION]
> À partir de $MJ=JM$, faire passer $M$ à travers plusieurs facteurs $J$. Pour la réciproque, choisir un élément particulier de la famille.

#### Solution

Si $MJ=JM$, une récurrence sur $k$ donne $MJ^k=J^kM$, avec un départ immédiat pour $k=0$. En combinant ces relations à coefficients réels, on voit que $M$ commute avec tout élément de l'espace de Q13. Réciproquement, parmi les éléments de cet espace figure $J$ lui-même. Ainsi **commuter avec le générateur équivaut à commuter avec toute la famille**.

### Q15
> [!INDICATION]
> Vérifier le produit sur les éléments de la base. Comment revenir dans la liste de Q13 si l'exposant obtenu est trop grand ?

#### Solution

Le caractère de sous-espace vectoriel a été obtenu en Q13. Pour le produit, il suffit par bilinéarité de multiplier deux puissances de la base. Le produit $J^kJ^\ell$ est la puissance d'exposant $k+\ell$. Comme $J^n=I_n$, on peut remplacer cet exposant par le reste de sa division par $n$. Le produit appartient donc à la base. Enfin les puissances commutent deux à deux, donc leurs combinaisons linéaires commutent également. **$\mathcal A$ est une sous-algèbre commutative.**

**Complément.** On peut même identifier toutes les matrices réelles qui commutent avec $J$. Si $MJ=JM$, choisissons $A\in\mathcal A$ de même première colonne que $M$, ce que permet Q12. Comme $M$ et $A$ commutent avec $J$ et coïncident sur $e_1$, elles coïncident sur chaque $J^ke_1$, donc sur une base. Ainsi $M=A$.

### II.C — Diagonalisation de $J$

### Q16
> [!INDICATION]
> Dans $XI_n-J$, examiner la première ligne. Que deviennent les deux mineurs utiles lorsqu'on développe le déterminant suivant cette ligne ?

#### Solution

Adoptons la convention $\chi_J(X)=\det(XI_n-J)$. Seules les colonnes $1$ et $n$ interviennent dans le développement suivant la première ligne.

- Le premier coefficient est $X$. En supprimant sa ligne et sa colonne, il reste une matrice triangulaire inférieure de diagonale $X$. La contribution est $X^n$.
- Le dernier coefficient est $-1$. En supprimant sa ligne et sa colonne, il reste une matrice triangulaire supérieure de diagonale $-1$. Il faut aussi le signe du cofacteur ; la contribution vaut $(-1)(-1)^{1+n}(-1)^{n-1}=-1$.

En additionnant ces contributions,
$$\boxed{\chi_J(X)=X^n-1}.$$

> [!PIEGE]
> Savoir que $J^n=I_n$ fournit un polynôme **annulateur**. Cela ne suffit pas, à soi seul, pour identifier le polynôme caractéristique : $I_n$ vérifie aussi cette relation.

### Q17
> [!INDICATION]
> Compter les racines distinctes du polynôme caractéristique dans le corps sur lequel la diagonalisation est demandée.

#### Solution

Les nombres $\exp(2\pi\mathrm i k/n)$, pour $k$ allant de $0$ à $n-1$, sont $n$ racines complexes distinctes de $X^n-1$. La matrice de taille $n$ admet ainsi $n$ valeurs propres distinctes ; des vecteurs propres associés forment une famille libre de taille $n$. **$J$ est diagonalisable sur $\mathbb C$.**

### Q18
> [!INDICATION]
> Le changement de corps modifie-t-il le caractère scindé du polynôme ? Examiner séparément le plus petit entier $n$ admis dans cette partie.

#### Solution

Lorsque $n=2$, le polynôme caractéristique se factorise en $(X-1)(X+1)$, à racines réelles simples. Dans ce cas, $J$ est diagonalisable sur $\mathbb R$.

Pour $n>2$, l'angle $2\pi/n$ est strictement compris entre $0$ et $\pi$. Son exponentielle complexe $\exp(2\pi\mathrm i/n)$ n'est donc pas réelle. Une matrice diagonale réelle aurait toutes ses valeurs propres réelles : elle ne peut être semblable à $J$. **La réponse est positive exactement pour $n=2$.**

### Q19
> [!INDICATION]
> Calculer $Jx$ pour une colonne générale. Le déplacement des composantes de la colonne ne se lit pas de la même manière que celui des indices des vecteurs de base.

> [!INDICATION]
> Partir de la deuxième ligne de l'équation propre pour exprimer toutes les coordonnées à l'aide de $x_1$, puis vérifier la première ligne.

#### Solution

Notons $\lambda_k=\exp(2\pi\mathrm i k/n)$ les valeurs propres de Q17. Pour l'une d'elles, notée $\lambda$, la colonne $Jx$ s'écrit $(x_n,x_1,\ldots,x_{n-1})^\top$. À partir de la deuxième ligne, l'équation $Jx=\lambda x$ s'écrit $x_{j-1}=\lambda x_j$. Comme $\lambda\ne0$, on obtient
$$x_j=\lambda^{-(j-1)}x_1.$$
La première ligne impose $x_n=\lambda x_1$. Elle est satisfaite pour tout $x_1$ puisque $\lambda^{-(n-1)}=\lambda$. On peut donc prendre $x_1=1$ pour obtenir un générateur :
$$v_k=(1,\lambda_k^{-1},\ldots,\lambda_k^{-(n-1)})^\top.$$
Pour chacun des $n$ indices,
$$\boxed{\ker(J-\lambda_k I_n)=\mathbb C v_k}.$$

### II.D — Diagonalisation de $\mathcal A$

### Q20
> [!INDICATION]
> Il ne suffit pas de vérifier le produit : sur quel corps les combinaisons linéaires doivent-elles être autorisées ?

#### Solution

Les coefficients des matrices de $\mathcal A$ sont réels. Certes, on peut regarder ces matrices comme des matrices complexes, mais le multiple $\mathrm i I_n$ de $I_n\in\mathcal A$ n'appartient pas à $\mathcal A$. Ce n'est pas un sous-espace complexe, donc **ce n'est pas une sous-algèbre de $\mathcal M_n(\mathbb C)$ au sens de l'énoncé**.

### Q21
> [!INDICATION]
> Chercher un changement de base qui ne dépende que du décalage $J$, et non des coefficients de la matrice circulante.

#### Solution

Reprenons les $v_k$ de Q19. La matrice $P$ de colonnes $v_0,\ldots,v_{n-1}$ est inversible puisque ces vecteurs correspondent à des valeurs propres distinctes. Dans cette base, la matrice de $J$ est la diagonale de termes $\lambda_0,\ldots,\lambda_{n-1}$.

Pour une matrice quelconque $A$ de la famille, écrivons $A=Q(J)$ grâce à Q12. La conjugaison respecte les sommes, les produits et l'identité, donc
$$P^{-1}AP=Q(P^{-1}JP).$$
Un polynôme en une matrice diagonale est diagonal. **Le choix de $P$ convient simultanément à toutes les matrices**, bien que la famille initiale soit seulement un espace vectoriel réel.

### Q22
> [!INDICATION]
> Calculer l'action de $Q(J)$ sur chaque colonne de $P$. Les valeurs lues sur la diagonale sont-elles nécessairement distinctes ?

#### Solution

Sur le vecteur $v_k$, la puissance $J^\ell$ agit par multiplication par $\lambda_k^\ell$. La combinaison de ces actions avec les coefficients $a_\ell$ donne l'action de $Q(J)$ : le vecteur $v_k$ est multiplié par $Q(\lambda_k)$. On connaît ainsi toutes les entrées diagonales dans une base :
$$\boxed{\operatorname{Sp}_{\mathbb C}(J(a_0,\ldots,a_{n-1}))=\{Q(\exp(2\pi\mathrm i k/n)):0\le k<n\}}.$$
La multiplicité d'une valeur est le nombre d'indices qui la donnent. Par exemple, si $Q$ est constant, les $n$ vecteurs de la base correspondent tous à la même valeur propre.

## Partie III — Sous-algèbres strictes de $\mathcal M_n(\mathbb R)$ de dimension maximale

L'orthogonal de l'algèbre contient des **matrices**. En les appliquant à une même colonne, on va en tirer un espace de **vecteurs** stable, auquel s'appliquera le décompte de Q5.

### III.A — Un produit scalaire sur $\mathcal M_n(\mathbb R)$

### Q23
> [!INDICATION]
> Exprimer la trace à l'aide des coefficients avant de contrôler les propriétés d'un produit scalaire réel.

#### Solution

Le coefficient diagonal d'indice $j$ de $A^\top B$ est la somme des $a_{ij}b_{ij}$ sur $i$. En sommant sur $j$, on obtient
$$\langle A\mid B\rangle=\sum_{i,j=1}^n a_{ij}b_{ij}.$$
C'est le produit scalaire usuel des listes de $n^2$ coefficients : il est bilinéaire et symétrique. Plus explicitement, $\langle A\mid A\rangle$ est la somme des carrés de ces coefficients réels ; elle est positive ou nulle et ne s'annule que si tous les coefficients sont nuls. **L'application est un produit scalaire sur $\mathcal M_n(\mathbb R)$.**

### Q24
> [!INDICATION]
> Utiliser la décomposition d'un espace euclidien de dimension finie associée à un sous-espace et à son orthogonal.

#### Solution

On a la somme directe orthogonale
$$\mathcal M_n(\mathbb R)=\mathcal A\oplus\mathcal A^\perp.$$
Les dimensions s'ajoutent, d'où
$$\boxed{r=n^2-d}.$$
Ainsi $r$ mesure la codimension de l'algèbre. Comme celle-ci est stricte, $r$ est au moins égal à $1$.

### Q25
> [!INDICATION]
> Relier l'orthogonalité à une base à l'orthogonalité au sous-espace qu'elle engendre. Quel est ensuite le double orthogonal ?

#### Solution

Si $M\in\mathcal A$, alors $M$ est orthogonale à chaque élément de $\mathcal A^\perp$, en particulier à chacun des $A_i$. Dans l'autre sens, supposons nuls les produits scalaires de $M$ avec les $A_i$. Par linéarité, ils sont alors nuls pour toute combinaison linéaire des $A_i$, c'est-à-dire pour tout élément de $\mathcal A^\perp$. Ainsi $M$ appartient à $(\mathcal A^\perp)^\perp$, qui est $\mathcal A$ en dimension finie. **Les $r$ conditions de l'énoncé caractérisent donc $\mathcal A$.**

### Q26
> [!INDICATION]
> Tester le produit scalaire avec un élément arbitraire $M$ de $\mathcal A$. Quel produit faisant intervenir $M$ reste dans l'algèbre ?

#### Solution

Fixons $N\in\mathcal A$ et un indice $i$. Pour tout $M\in\mathcal A$, le calcul de trace donne
$$\begin{aligned}
\langle N^\top A_i\mid M\rangle
&=\operatorname{tr}\big((N^\top A_i)^\top M\big)\\
&=\operatorname{tr}(A_i^\top NM)\\
&=\langle A_i\mid NM\rangle .
\end{aligned}$$
La dernière quantité est nulle, puisque $NM\in\mathcal A$ et que $A_i$ est orthogonale à $\mathcal A$. Le test vaut pour tout $M$, donc **$N^\top A_i$ appartient à $\mathcal A^\perp$.**

### III.B — Conclusion

### Q27
> [!INDICATION]
> Distinguer l'effet de la transposition sur les combinaisons linéaires et son effet sur l'ordre des facteurs d'un produit.

#### Solution

La transposition est linéaire et sa propre réciproque. Elle envoie $\mathcal A$ sur un sous-espace de même dimension $d$. Restent les produits : deux éléments de l'image s'écrivent $M^\top,N^\top$ avec $M,N\in\mathcal A$. On a
$$M^\top N^\top=(NM)^\top.$$
Le produit dans l'ordre $NM$ est dans $\mathcal A$ ; son transposé est dans l'image. **$\mathcal A^\top$ est bien une sous-algèbre de dimension $d$**, sans hypothèse de commutativité.

### Q28
> [!INDICATION]
> Pour obtenir la stabilité d'un espace engendré, il suffit de traiter ses générateurs. Utiliser Q26 avant de multiplier par $X$.

#### Solution

Prenons un élément $N^\top$ de $\mathcal A^\top$. D'après Q26, il existe pour chaque $i$ des scalaires $c_{ji}$ tels que
$$N^\top A_i=\sum_{j=1}^r c_{ji}A_j.$$
Appliquons cette égalité matricielle à la colonne $X$ :
$$N^\top(A_iX)=\sum_{j=1}^r c_{ji}A_jX.$$
L'image de chaque générateur appartient à $F$. Par linéarité, **tout $F$ est envoyé dans $F$**. Les $A_iX$ n'ont pas besoin d'être indépendants pour cet argument.

### Q29
> [!INDICATION]
> Si la codimension $r$ est grande, peut-on conclure directement par Q24 ?

> [!INDICATION]
> Dans l'autre cas, choisir $X$ pour que l'espace de Q28 soit non nul. Quel majorant de sa dimension connaît-on avant tout calcul ?

> [!INDICATION]
> À quelle algèbre de la partie I peut-on comparer $\mathcal A^\top$ ? Pour prouver un maximum, penser aussi à donner un exemple qui l'atteint.

#### Solution

Plaçons-nous d'abord dans le cas $n\ge2$. On distingue deux situations.

**Si $r\ge n$**, la relation $d=n^2-r$ donne $d\le n^2-n$, ce qui suffit.

**Si $r<n$**, on sait aussi que $r\ge1$. Le premier élément $A_1$ de la base de l'orthogonal n'est pas nul : choisissons une colonne $X$ hors de son noyau. L'espace $F$ de Q28 contient alors le vecteur non nul $A_1X$. Comme il est engendré par $r$ colonnes, sa dimension $p$ vérifie $1\le p\le r<n$. Il s'agit donc bien d'un sous-espace non nul et propre.

Toute la transposée $\mathcal A^\top$ est incluse dans le stabilisateur de ce $F$. La première algèbre a pour dimension $d$ par Q27 ; la seconde a la dimension calculée en Q5. En utilisant Q6, il vient
$$d\le n^2-p(n-p)\le n^2-n+1.$$

**Atteinte de la borne.** Fixons une droite de $\mathbb R^n$. Son stabilisateur est une sous-algèbre et, avec $p=1$, sa dimension vaut $n^2-n+1$. Cette dimension est strictement inférieure à $n^2$ pour $n\ge2$. On a donc bien trouvé le **maximum $n^2-n+1$**, et non une simple borne supérieure. Si l'on inclut $n=1$, la seule sous-algèbre stricte est nulle et le maximum est $0$.

> [!PIEGE]
> On ne peut pas supposer dès le départ que toute algèbre réelle stricte stabilise une droite : $\Gamma(\mathbb R)$ de Q8 fournit un contre-exemple. Ici, c'est la condition de petite codimension qui garantit la construction d'un sous-espace stable non trivial pour la transposée.

## Partie IV — Réduction d'une algèbre nilpotente de $\mathcal M_n(\mathbb C)$

Le théorème de Burnside est disponible dans cette partie. Il fournit le sous-espace stable qui permet de diminuer la dimension ; la récurrence porte ensuite sur **deux** tailles de blocs, d'où l'intérêt d'une récurrence forte.

### Q30
> [!INDICATION]
> Décrire un endomorphisme d'une droite par un seul scalaire et écrire ce que signifie la nilpotence.

#### Solution

Dans une base d'un espace de dimension $1$, tout endomorphisme agit par multiplication par un scalaire $a$. Sa puissance $m$ agit par multiplication par $a^m$. Si cette puissance est nulle, alors $a=0$. L'algèbre est donc réduite au seul endomorphisme nul et **toute base convient pour la trigonaliser**. L'initialisation est acquise.

### Q31
> [!INDICATION]
> Comparer l'algèbre considérée à $\mathcal L(E)$ en testant un endomorphisme particulier. Dans quel sens utiliser le théorème admis ?

#### Solution

L'identité de $E$ a toutes ses puissances égales à elle-même ; elle n'est pas nilpotente et ne peut appartenir à $\mathcal A$. L'algèbre est donc stricte. Or, en dimension complexe $n\ge2$, Burnside affirme qu'une algèbre n'ayant aucun sous-espace stable non trivial est l'algèbre entière. Sa contraposée donne ici **un sous-espace $V$ stable par tous les éléments, non nul et différent de $E$.**

### Q32
> [!INDICATION]
> Chercher une base qui dépende de $V$, et non d'un endomorphisme particulier. Regarder les coordonnées des images des premiers vecteurs de cette base.

#### Solution

Choisissons une base de $V$ et complétons-la en une base $\mathcal B$ de $E$. Notons $r=\dim V$ et $s=n-r$. Pour tout $u\in\mathcal A$, l'image de chacun des $r$ premiers vecteurs est dans $V$, donc a ses $s$ dernières coordonnées nulles. Le bloc de taille $s\times r$ en bas à gauche s'annule :
$$\operatorname{Mat}_{\mathcal B}(u)=\begin{pmatrix}A(u)&B(u)\\0&D(u)\end{pmatrix}.$$
$A(u)$ est carrée de taille $r$, $D(u)$ carrée de taille $s$, et $B(u)$ a $r$ lignes et $s$ colonnes. La construction des vecteurs de base ne dépend que de $V$ ; **la forme par blocs est simultanée.**

> [!PIEGE]
> Le sous-espace engendré par les $s$ derniers vecteurs n'est pas nécessairement stable. On n'interprète donc pas $D(u)$ comme la matrice d'une restriction de $u$ à ce supplémentaire.

### Q33
> [!INDICATION]
> Observer les blocs diagonaux dans une somme et dans un produit. Puis prendre une puissance de la matrice complète qui soit nulle.

#### Solution

Extraire un bloc fixé est une opération linéaire. De plus, le zéro en bas à gauche donne, par multiplication par blocs,
$$\begin{aligned}
A(u\circ v)&=A(u)A(v),\\
D(u\circ v)&=D(u)D(v).
\end{aligned}$$
Comme les sommes, multiples scalaires et composées restent dans $\mathcal A$, chacune des deux images est un sous-espace stable par produit.

Fixons maintenant $u$ et choisissons $m$ tel que $u^m=0$. Les relations précédentes, itérées, montrent que la puissance $m$ de la matrice de $u$ a pour blocs diagonaux $A(u)^m$ et $D(u)^m$. Ces blocs sont donc nuls. **Chaque algèbre de blocs diagonaux est constituée uniquement de matrices nilpotentes.**

### Q34
> [!INDICATION]
> À quelles tailles peut-on appliquer l'hypothèse de récurrence ? Réunir les deux changements de base en un seul sans modifier la position du bloc nul.

#### Solution

Comme $V$ est non nul et propre, $r$ et $s$ sont strictement compris entre $0$ et $n$. Q33 permet d'appliquer la récurrence forte à chacune des deux algèbres. On trouve une matrice inversible $P$ de taille $r$ qui trigonalise toute la première, et une matrice inversible $S$ de taille $s$ qui trigonalise toute la seconde.

Conjuguons la matrice de Q32 par la matrice de changement de base $\operatorname{diag}(P,S)$. Le résultat est
$$\begin{pmatrix}P^{-1}A(u)P&P^{-1}B(u)S\\0&S^{-1}D(u)S\end{pmatrix}.$$
Les deux blocs diagonaux sont triangulaires supérieurs. Le bloc supérieur droit se trouve entièrement au-dessus de la diagonale générale, donc aucune condition supplémentaire sur ce bloc n'est nécessaire. La matrice entière est triangulaire supérieure, et le changement de base est indépendant de $u$. **L'hérédité est prouvée : $\mathcal A$ est trigonalisable en toute dimension.**

### Q35
> [!INDICATION]
> Dans la base qui vient d'être obtenue, lire la diagonale d'une puissance de la matrice d'un élément nilpotent.

#### Solution

Soit $T$ la matrice d'un élément de $\mathcal A$ dans la base commune de Q34. Pour une matrice triangulaire supérieure, le coefficient diagonal d'indice $j$ de $T^m$ est $(T_{jj})^m$. Comme un certain $T^m$ est nul, chaque $T_{jj}$ est nul. Cet argument s'applique à tous les éléments dans la même base, d'où **l'appartenance simultanée à $\mathrm T_n^+(\mathbb C)$.**

**Complément.** Dans cette base, chaque élément envoie l'espace des $j$ premiers vecteurs dans celui des $j-1$ premiers. Par conséquent, tout produit de $n$ éléments, même différents, est nul. C'est une conséquence de la base commune, plus forte que la seule nilpotence de chacun des éléments.

## Partie V — Le théorème de Burnside

On repart de l'irréductibilité, sans utiliser les résultats de la partie IV. Le premier objectif est de diminuer le rang d'un élément sans jamais le rendre nul. Le second est de transformer le rang $1$ ainsi obtenu en une base entière de matrices élémentaires.

### V.A — Recherche d'un élément de rang 1

### Q36
> [!INDICATION]
> L'ensemble des images de $x$ est l'image d'une application linéaire. Examiner sa stabilité par l'algèbre.

> [!INDICATION]
> Si toutes ces images étaient nulles, que deviendrait la droite portée par $x$ ?

#### Solution

Pour $x\ne0$, l'évaluation $u\mapsto u(x)$ est linéaire. Son image $W$ est un sous-espace de $E$. Si $w=u(x)\in W$ et $v\in\mathcal A$, alors $v(w)=(v\circ u)(x)$ appartient encore à $W$ par stabilité de l'algèbre pour la composition. L'irréductibilité ne laisse donc que deux possibilités : $\{0\}$ ou $E$.

Il faut exclure la première. Si $W=\{0\}$, toute l'algèbre annule $x$ et donc annule la droite $\mathbb C x$. Cette droite serait stable, alors qu'elle est non nulle et propre puisque $n\ge2$. Ainsi $W=E$, c'est-à-dire que **pour toute cible $y$ on peut trouver $u\in\mathcal A$ tel que $u(x)=y$.**

> [!PIEGE]
> Ne pas écrire que $W$ contient $x$ parce que l'identité appartient à l'algèbre : cette appartenance n'est pas une hypothèse. C'est la stabilité de la droite qui permet d'écarter $W=\{0\}$.

### Q37
> [!INDICATION]
> Travailler sur l'image $W$ de $v$ : c'est sa dimension qu'il faut faire décroître. Chercher sur $W$ un endomorphisme qui ne soit pas une homothétie.

> [!INDICATION]
> Partir de deux images indépendantes $v(x),v(y)$ et utiliser Q36 pour prescrire $u(v(x))$. À quoi peut servir ensuite une valeur propre de la restriction de $v\circ u$ ?

#### Solution

Posons $k=\operatorname{rg}v\ge2$. Il existe $x,y$ tels que $v(x),v(y)$ soient libres. En particulier, $v(x)$ est non nul, et Q36 fournit un $u\in\mathcal A$ envoyant $v(x)$ sur $y$.

L'application $v\circ u$ envoie $W=\operatorname{Im}v$ dans $W$ ; notons $T$ sa restriction à $W$. Alors $T(v(x))=v(y)$. Comme cette image n'est pas colinéaire à $v(x)$, **$T$ n'est pas scalaire**.

Sur l'espace complexe $W$ de dimension positive, $T$ admet une valeur propre $\lambda$. On dispose alors des deux informations voulues :

- $T-\lambda\operatorname{Id}_W$ a un noyau non nul, donc son rang est strictement inférieur à $k$ ;
- $T-\lambda\operatorname{Id}_W$ n'est pas l'application nulle, puisque $T$ n'est pas scalaire, donc son rang est strictement positif.

Pour revenir à $E$, observons la factorisation
$$v\circ u\circ v-\lambda v=(T-\lambda\operatorname{Id}_W)\circ v.$$
L'application $v$ parcourt tout $W$ ; composer à droite par $v$ ne change donc pas l'image de $T-\lambda\operatorname{Id}_W$. On a bien
$$\boxed{0<\operatorname{rg}(v\circ u\circ v-\lambda v)<\operatorname{rg}v}.$$

> [!METHODE]
> Les deux inégalités strictes ont des causes différentes : la valeur propre fait baisser le rang ; les deux vecteurs indépendants empêchent qu'il tombe à zéro.

### Q38
> [!INDICATION]
> Parmi les rangs non nuls effectivement atteints dans l'algèbre, choisir un rang extrémal et lui appliquer Q37 si possible.

#### Solution

Q36 appliquée avec $y=x\ne0$ fournit au moins un endomorphisme non nul de $\mathcal A$. L'ensemble des rangs positifs atteints est donc une partie non vide de $\{1,\ldots,n\}$ ; choisissons $v\in\mathcal A$ réalisant son minimum. Si ce minimum est au moins $2$, le nouvel endomorphisme de Q37 a un rang positif strictement plus petit. Or il appartient encore à $\mathcal A$ : les composées et les combinaisons linéaires y sont autorisées. Cela contredit la minimalité. **Il existe donc $u_0\in\mathcal A$ de rang $1$.**

### V.B — Conclusion

### Q39
> [!INDICATION]
> On souhaite conserver les zéros de $u_0$ sur les derniers vecteurs de base, mais déplacer l'image du premier vecteur. De quel côté faut-il composer ?

#### Solution

Le vecteur $\varepsilon_1$ n'est pas dans le noyau de $u_0$, car les $\varepsilon_2,\ldots,\varepsilon_n$ forment déjà une base de ce noyau. Ainsi $z=u_0(\varepsilon_1)$ est non nul. Pour chaque $i$, Q36 fournit $w_i\in\mathcal A$ qui envoie $z$ sur $\varepsilon_i$.

Posons $u_i=w_i\circ u_0$. Cet endomorphisme est dans l'algèbre. Sur $\varepsilon_1$, sa valeur est $\varepsilon_i$ ; sur les autres vecteurs de base, sa valeur est nulle puisque $u_0$ les annule. Son image est donc exactement la droite $\mathbb C\varepsilon_i$. En notant $E_{ij}$ la matrice ayant son unique coefficient non nul, égal à $1$, en position $(i,j)$, on obtient plus précisément
$$\boxed{\operatorname{Mat}_{\mathcal B}(u_i)=E_{i1}}.$$

### Q40
> [!INDICATION]
> Que reste-t-il d'une matrice $M$ lorsqu'on la multiplie à gauche par $E_{i1}$ ? Identifier la ligne dont il faut pouvoir prescrire les coefficients.

> [!INDICATION]
> Considérer l'espace de toutes les premières lignes disponibles. S'il a une dimension inférieure à $n$, chercher une colonne non nulle annulée par toutes ces lignes et revenir à Q36.

#### Solution

Écrivons $\mathcal M=\operatorname{Mat}_{\mathcal B}(\mathcal A)$. Le produit $E_{i1}M$ a toutes ses lignes nulles, sauf éventuellement la $i$-ième, qui recopie la première ligne de $M$. Pour obtenir $E_{ij}$, il suffit donc de trouver dans $\mathcal M$ une matrice dont la première ligne est la ligne canonique $e_j^\top$.

**Pourquoi toute première ligne est-elle disponible ?** Soit $L$ l'espace des premières lignes des matrices de $\mathcal M$ : c'est bien un espace, car extraire la première ligne est linéaire. Supposons que sa dimension $\ell$ soit strictement inférieure à $n$. En empilant les $\ell$ lignes d'une base de $L$, on obtient un système homogène à $n$ inconnues de rang inférieur à $n$. Il admet une solution $X\ne0$. Toute ligne de $L$ s'annule sur cette colonne. En particulier, pour toute $M\in\mathcal M$, la première coordonnée de $MX$ est nulle.

Mais Q36 permet d'envoyer le vecteur de coordonnées $X$ sur $\varepsilon_1$, dont la première coordonnée est $1$. C'est la contradiction cherchée. Ainsi $L$ a dimension $n$ et coïncide avec tout l'espace des lignes.

**Construction finale.** Choisissons $M_j\in\mathcal M$ de première ligne $e_j^\top$. Comme $E_{i1}\in\mathcal M$ par Q39 et que $\mathcal M$ est stable par produit, elle contient $E_{i1}M_j$, c'est-à-dire $E_{ij}$. Ces matrices élémentaires, pour tous $i,j$, engendrent l'espace des matrices complexes. L'identification par la base $\mathcal B$ donne enfin le théorème annoncé :
$$\boxed{\mathcal A=\mathcal L(E)}.$$

> [!PIEGE]
> Q36 permet de prescrire une image pour un vecteur non nul fixé. Elle ne permet pas d'affirmer directement qu'un même endomorphisme réalise plusieurs prescriptions à la fois. La construction des matrices élémentaires comble précisément cet écart.

## Bilan

- **Réduire une famille engendrée par une matrice.** Chercher d'abord une base propre du générateur, puis évaluer les polynômes sur ses valeurs propres. Les valeurs obtenues pour le polynôme peuvent se répéter.
- **Exploiter un sous-espace stable.** Une base adaptée impose un bloc nul. Pour un problème de dimension, on compte les coefficients ainsi perdus ; pour une récurrence, on travaille sur les deux blocs diagonaux.
- **Faire servir une petite codimension.** Q26–Q29 transforment une base de l'orthogonal en peu de colonnes engendrant un espace stable. Le choix de $X$ garantit que cet espace est utile, c'est-à-dire ni nul ni trop grand.
- **Passer de l'irréductibilité aux matrices élémentaires.** Retenir les trois étapes : prescrire une image, diminuer un rang positif, puis isoler une ligne arbitraire. Le passage par $\mathbb C$ intervient dans la diminution du rang, pour assurer l'existence d'une valeur propre.

Pour reprendre les passages les plus formateurs sans aide, refaire Q29 en distinguant borne et atteinte, puis Q37 en justifiant séparément les deux inégalités de rang, et enfin Q40 en expliquant pourquoi aucune colonne non nulle ne peut annuler toutes les premières lignes disponibles.
