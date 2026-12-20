# X-ENS PC — Maths 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/be076d896385de4c49e4037dea0cd007393f3d0c#diff-72f63026a0c7fb3cca2dcf961c89b3b8d9410e6b56eb659bde9cbec0acceeac7) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/05239f95b402b3096bbce2173b08af7b60f4a56b#diff-72f63026a0c7fb3cca2dcf961c89b3b8d9410e6b56eb659bde9cbec0acceeac7) |

## Présentation du sujet

Une matrice de rang un envoie tous les vecteurs sur une même droite. Comment son addition à une matrice symétrique peut-elle déplacer toutes les valeurs propres ? Peut-elle rendre inversible une matrice singulière ? L’épreuve du 14 avril 2025 étudie ces deux phénomènes en **27 questions**, à traiter en **quatre heures sans calculatrice**.

- **Première partie, Q1 à Q6.** On passe des colonnes d’une matrice à son action sur un vecteur. Cette description permet de décider si la matrice est diagonalisable et de reconnaître les projections orthogonales sur des droites.
- **Deuxième partie, Q7 à Q12.** Un produit par blocs prépare les formules du déterminant et de l’inverse. Cette partie se traite indépendamment de la première.
- **Troisième partie, Q13 à Q19.** Le théorème spectral ramène la recherche des valeurs propres à l’étude d’une fonction réelle. Q19 demande de réunir les résultats d’algèbre et d’analyse.
- **Quatrième partie, Q20 à Q23.** On choisit la direction au hasard dans une base orthonormée. Il faut distinguer la base du tirage de la base propre de la matrice.
- **Cinquième partie, Q24 à Q27.** On compare deux traces pour savoir si une valeur propre a franchi un seuil. On peut aborder cette partie indépendamment de la quatrième.

**Gestion du temps.** On peut consacrer environ une heure aux deux premières parties, une heure et demie à la troisième, puis une demi-heure à la quatrième et quarante minutes à la cinquième. Il reste vingt minutes pour reprendre un calcul ou contrôler les signes. Q13, Q14, Q20 et Q24 offrent des occasions de repartir après une difficulté. L’énoncé autorise à admettre un résultat en le signalant clairement.

On écrit les vecteurs de $\mathbb R^n$ en colonnes. On utilise le produit scalaire et la norme usuels de cet espace euclidien.

## Première partie

Une matrice de rang un envoie tous les vecteurs sur une même droite. On cherche à décrire à la fois cette droite et le coefficient qui donne la position du vecteur image sur la droite.

**Rappel de cours.** Le rang est la dimension de l’image, engendrée par les colonnes de la matrice. Pour prouver qu’une image est une droite donnée, on peut établir l’inclusion dans cette droite puis exhiber une image non nulle.

### Q1

> [!INDICATION]
> Écrire les dimensions des deux facteurs. Pour déterminer l’image, appliquer le produit à une colonne arbitraire en effectuant d’abord la multiplication de droite.

> [!INDICATION]
> Choisir ensuite une colonne pour laquelle le produit scalaire obtenu ne s’annule pas.

#### Solution

La colonne $\mathbf{u}$ est de taille $n\times 1$. La transposée $\mathbf{v}^{\mathsf T}$ est une ligne de taille $1\times n$. Leur produit $M$ est donc bien **une matrice carrée d’ordre $n$**.

Pour toute colonne $\mathbf{z}$, le produit $\mathbf{v}^{\mathsf T}\mathbf{z}$ est un scalaire. Par associativité,

$$M\mathbf{z}=\langle \mathbf{v},\mathbf{z}\rangle \mathbf{u}.$$

L’image est contenue dans $\operatorname{Vect}(\mathbf{u})$. Pour vérifier qu’elle remplit cette droite, prenons $\mathbf{z}=\mathbf{v}$. On trouve

$$M\mathbf{v}=\|\mathbf{v}\|^2\mathbf{u}.$$

Ce vecteur est non nul puisque $\mathbf{u}$ et $\mathbf{v}$ le sont. L’image est donc la droite tout entière, d’où

$$\boxed{\operatorname{rg}(M)=1}.$$

> [!PIEGE]
> Le produit $\mathbf{u}\mathbf{v}^{\mathsf T}$ comporte $n^2$ coefficients. Le produit dans l’autre ordre $\mathbf{v}^{\mathsf T}\mathbf{u}$ est un scalaire qui peut même être nul lorsque les deux vecteurs sont non nuls.

### Q2

> [!INDICATION]
> Que faut-il mettre dans les deux colonnes de Q1 pour que chaque produit de coordonnées vaille un ?

#### Solution

Notons $\mathbf{e}$ la colonne dont toutes les coordonnées valent $1$. Le coefficient d’indices $(i,j)$ de $\mathbf{e}\mathbf{e}^{\mathsf T}$ est le produit $e_i e_j$. Il vaut toujours un. Ainsi $J=\mathbf{e}\mathbf{e}^{\mathsf T}$.

La colonne $\mathbf{e}$ étant non nulle, Q1 donne

$$\boxed{\operatorname{rg}(J)=1}.$$

On peut le vérifier directement en observant que toutes les colonnes sont égales à la même colonne non nulle.

### Q3

> [!INDICATION]
> Partir d’une colonne non nulle de $K$. Combien de colonnes indépendantes peut-on en extraire ?

> [!INDICATION]
> Dans un produit colonne par ligne, lire la colonne d’indice $j$ en fonction du coefficient d’indice $j$ de la ligne.

#### Solution

Notons $\mathbf{c}_1,\ldots,\mathbf{c}_n$ les colonnes de $K$. Le rang vaut un, donc l’une d’elles, disons $\mathbf{c}_p$, est non nulle. Posons $\mathbf{u}=\mathbf{c}_p$. Ce seul vecteur forme une base de l’espace des colonnes.

Pour chaque $j$, il existe donc un réel $v_j$ tel que $\mathbf{c}_j=v_j\mathbf{u}$. En particulier $v_p=1$, donc le vecteur $\mathbf{v}$ de coordonnées $v_j$ est non nul. L’assemblage des colonnes donne

$$K=\begin{pmatrix}v_1\mathbf{u}&\cdots&v_n\mathbf{u}\end{pmatrix}.$$

C’est précisément le produit demandé,

$$\boxed{K=\mathbf{u}\mathbf{v}^{\mathsf T}}.$$

### Q4

> [!INDICATION]
> L’égalité des matrices entraîne celle de leurs images. Exploiter Q1 pour comparer les premiers facteurs.

> [!INDICATION]
> Après substitution, choisir une ligne dont le coefficient multiplicateur est non nul.

#### Solution

**Sens direct.** Supposons $\mathbf{u}\mathbf{v}^{\mathsf T}=\mathbf{x}\mathbf{y}^{\mathsf T}$. Par Q1, les images des deux membres sont respectivement les droites engendrées par $\mathbf{u}$ et par $\mathbf{x}$. Elles coïncident. Comme ces deux vecteurs sont non nuls, il existe un réel $\lambda\ne 0$ tel que

$$\mathbf{u}=\lambda \mathbf{x}.$$

La substitution donne $\mathbf{x}(\lambda \mathbf{v}-\mathbf{y})^{\mathsf T}=0$. Choisissons un indice $i$ tel que $x_i\ne 0$. En lisant la ligne d’indice $i$ et en divisant par $x_i$, on obtient $\lambda \mathbf{v}=\mathbf{y}$, soit

$$\mathbf{v}=\frac1\lambda \mathbf{y}.$$

**Réciproque.** Si les deux relations précédentes sont vérifiées avec $\lambda$ non nul, la bilinéarité donne

$$(\lambda \mathbf{x})\left(\frac1\lambda \mathbf{y}\right)^{\mathsf T}=\mathbf{x}\mathbf{y}^{\mathsf T}.$$

Ainsi **les deux décompositions ne diffèrent que par des facteurs scalaires inverses l’un de l’autre**.

> [!METHODE]
> Pour simplifier une égalité de produits matriciels, préciser ce qui autorise la simplification. Ici une seule coordonnée non nulle ramène le problème à une division par un réel.

### Q5

> [!INDICATION]
> Pour (a), regarder les coefficients diagonaux. Pour (b), regrouper les deux facteurs du milieu en respectant leur ordre.

> [!INDICATION]
> Pour (c), transformer la relation de (b) en polynôme annulateur. Examiner séparément le cas où ses deux racines coïncident.

#### Solution

**(a)** *Calcul de la trace.* Le coefficient d’indices $(i,j)$ de $K$ est $u_i v_j$. La trace est la somme des coefficients pour lesquels $j=i$, ce qui donne

$$\operatorname{Tr}(K)=\sum_{i=1}^n u_i v_i.$$

On reconnaît le produit scalaire usuel,

$$\boxed{\operatorname{Tr}(K)=\langle \mathbf{v},\mathbf{u}\rangle}.$$

**(b)** *Carré de la matrice.* L’associativité permet d’écrire

$$K^2=\mathbf{u}\bigl(\mathbf{v}^{\mathsf T}\mathbf{u}\bigr)\mathbf{v}^{\mathsf T}.$$

Le facteur entre parenthèses est le scalaire calculé en (a). On peut donc le placer devant le produit restant, d’où

$$\boxed{K^2=\operatorname{Tr}(K)K}.$$

**(c)** *Diagonalisation.* Posons $t=\operatorname{Tr}(K)$. La relation de (b) signifie que le polynôme $P(X)=X(X-t)$ annule $K$.

Si $t\ne 0$, ce polynôme est scindé sur $\mathbb R$ à racines simples. Le critère de diagonalisation par un polynôme annulateur s’applique.

Si $t=0$, on sait que $K^2=0$. Supposons $K$ semblable à une matrice diagonale $D$. Alors $D^2=0$, donc le carré de chaque coefficient diagonal est nul. Il s’ensuit que $D$ puis $K$ sont nulles, ce qui contredit le rang un.

Ainsi **$K$ est diagonalisable si et seulement si $\operatorname{Tr}(K)\ne 0$**.

> [!PIEGE]
> Le fait d’avoir trouvé un polynôme annulateur à racine double ne suffit pas à exclure la diagonalisation. Par exemple, la matrice nulle est diagonalisable et annulée par $X^2$. Ici c’est le rang de $K$ qui permet de conclure.

### Q6

> [!INDICATION]
> Choisir une base orthonormée de la droite image, puis décomposer un vecteur en sa projection et un reste orthogonal à cette droite.

> [!INDICATION]
> Dans l’autre sens, calculer l’action de la matrice proposée sur la droite et sur son orthogonal.

#### Solution

**Sens direct.** Si $P$ est un projecteur orthogonal de rang un, son image est une droite. Choisissons sur cette droite un vecteur $\mathbf{y}$ de norme un. Pour tout $\mathbf{z}$, il existe un scalaire $a$ tel que $P\mathbf{z}=a\mathbf{y}$. Le reste $\mathbf{z}-a\mathbf{y}$ est orthogonal à $\mathbf{y}$, donc

$$\langle \mathbf{y},\mathbf{z}\rangle-a\|\mathbf{y}\|^2=0.$$

Comme $\mathbf{y}$ est unitaire, on trouve $a=\mathbf{y}^{\mathsf T}\mathbf{z}$. Ainsi $P\mathbf{z}=\mathbf{y}\mathbf{y}^{\mathsf T}\mathbf{z}$ pour tout $\mathbf{z}$, ce qui établit

$$\boxed{P=\mathbf{y}\mathbf{y}^{\mathsf T}}.$$

**Réciproque.** Pour $\mathbf{y}$ unitaire, la matrice $\mathbf{y}\mathbf{y}^{\mathsf T}$ envoie $\mathbf{y}$ sur lui-même. Elle annule tout vecteur de $\{\mathbf{y}\}^{\perp}$. Ces deux actions la déterminent sur la somme directe orthogonale de la droite et de son orthogonal, soit sur tout l’espace. C’est donc **le projecteur orthogonal sur la droite engendrée par $\mathbf{y}$**, de rang un.

> [!METHODE]
> Pour une droite engendrée par un vecteur quelconque $\mathbf{a}$ non nul, commencer par le normaliser. Le projecteur obtenu est $\mathbf{a}\mathbf{a}^{\mathsf T}/\|\mathbf{a}\|^2$.

## Deuxième partie

On fixe $A\in GL_n(\mathbb R)$. Les vecteurs $\mathbf{u}$ et $\mathbf{v}$ peuvent maintenant être nuls. Les questions Q7 et Q8 traitent le cas de l’identité, puis Q9 permet de passer à une matrice inversible quelconque.

**Rappel de cours.** Le déterminant d’une matrice triangulaire par blocs est le produit des déterminants des blocs diagonaux carrés. Cette règle s’applique même si un bloc diagonal est singulier. Dans un produit par blocs, il faut conserver l’ordre des facteurs.

### Q7

> [!INDICATION]
> Commencer par les deux matrices de droite. Surveiller particulièrement le signe du bloc inférieur gauche de la dernière matrice.

> [!INDICATION]
> Au moment de multiplier par la première matrice, distinguer le produit d’une colonne par une ligne et celui d’une ligne par une colonne.

#### Solution

Les blocs diagonaux sont de tailles $n$ et $1$. Notons les trois facteurs, dans l’ordre de l’énoncé,

$$
L=\begin{pmatrix}
I_n & 0\\
\mathbf{v}^{\mathsf T} & 1
\end{pmatrix},
$$

$$
D=\begin{pmatrix}
I_n+\mathbf{u}\mathbf{v}^{\mathsf T} & \mathbf{u}\\
0 & 1
\end{pmatrix},
$$

$$
R=\begin{pmatrix}
I_n & 0\\
-\mathbf{v}^{\mathsf T} & 1
\end{pmatrix}.
$$

Dans le bloc supérieur gauche de $DR$, le produit $\mathbf{u}(-\mathbf{v}^{\mathsf T})$ compense le terme ajouté à l’identité. Le produit des deux facteurs de droite vaut donc

$$
DR=\begin{pmatrix}
I_n & \mathbf{u}\\
-\mathbf{v}^{\mathsf T} & 1
\end{pmatrix}.
$$

La multiplication à gauche par $L$ laisse inchangée la première ligne de blocs. En bas à gauche, les lignes $\mathbf{v}^{\mathsf T}$ et $-\mathbf{v}^{\mathsf T}$ se compensent. En bas à droite, il reste le scalaire $\mathbf{v}^{\mathsf T}\mathbf{u}+1$. Ainsi

$$
\boxed{LDR=\begin{pmatrix}
I_n & \mathbf{u}\\
0 & 1+\langle \mathbf{v},\mathbf{u}\rangle
\end{pmatrix}}.
$$

### Q8

> [!INDICATION]
> Calculer le déterminant du produit précédent de deux façons. Quels facteurs ont une diagonale particulièrement simple ?

#### Solution

Les matrices triangulaires inférieures $L$ et $R$ ont tous leurs coefficients diagonaux égaux à $1$. Leurs déterminants valent donc $1$. Par multiplicativité,

$$\det(LDR)=\det D.$$

Dans $D$, les blocs diagonaux sont $I_n+\mathbf{u}\mathbf{v}^{\mathsf T}$ et le scalaire $1$. Comme $D$ est triangulaire supérieure par blocs,

$$\det D=\det(I_n+\mathbf{u}\mathbf{v}^{\mathsf T}).$$

La matrice obtenue à la fin de Q7 est elle aussi triangulaire supérieure par blocs, avec cette fois $I_n$ en haut à gauche. On en déduit

$$\boxed{\det(I_n+\mathbf{u}\mathbf{v}^{\mathsf T})=1+\langle \mathbf{v},\mathbf{u}\rangle}.$$

> [!METHODE]
> L’ajout d’une ligne et d’une colonne permet de retrouver la même quantité dans deux matrices triangulaires par blocs. Dans la première, le déterminant cherché apparaît dans le grand bloc. Dans la seconde, tout le calcul se concentre dans le bloc de taille un.

### Q9

> [!INDICATION]
> Faire apparaître une identité à la place de $A$ en sortant un facteur inversible à gauche. Sur lequel des deux vecteurs ce choix fait-il agir l’inverse ?

#### Solution

Puisque $A$ est inversible, on peut écrire

$$A+\mathbf{u}\mathbf{v}^{\mathsf T}=A\bigl(I_n+(A^{-1}\mathbf{u})\mathbf{v}^{\mathsf T}\bigr).$$

La décomposition se vérifie en distribuant $A$ à gauche. Le vecteur colonne du second facteur est maintenant $A^{-1}\mathbf{u}$. Le vecteur ligne demeure $\mathbf{v}^{\mathsf T}$. Par multiplicativité et Q8,

$$\boxed{\det(A+\mathbf{u}\mathbf{v}^{\mathsf T})=\det(A)\bigl(1+\langle \mathbf{v},A^{-1}\mathbf{u}\rangle\bigr)}.$$

> [!PIEGE]
> Rien ne garantit ici que $A$ soit symétrique. Pour déplacer $A^{-1}$ sur l’autre argument du produit scalaire, il faudrait prendre sa transposée.

### Q10

> [!INDICATION]
> Parmi les deux facteurs du déterminant de Q9, repérer celui dont la non-nullité est assurée par les hypothèses.

#### Solution

Une matrice carrée est inversible exactement lorsque son déterminant est non nul. Or $\det(A)\ne 0$. En posant

$$d=1+\langle \mathbf{v},A^{-1}\mathbf{u}\rangle,$$

on voit par Q9 que l’inversibilité de la matrice perturbée équivaut à $d\ne 0$. Ainsi **$A+\mathbf{u}\mathbf{v}^{\mathsf T}$ est inversible si et seulement si**

$$\boxed{\langle \mathbf{v},A^{-1}\mathbf{u}\rangle\ne -1}.$$

### Q11

> [!INDICATION]
> Pour retrouver la formule, résoudre le système de matrice $A+\mathbf{u}\mathbf{v}^{\mathsf T}$ et de second membre arbitraire $\mathbf{b}$.

> [!INDICATION]
> Multiplier d’abord par $A^{-1}$. Isoler ensuite le scalaire $\mathbf{v}^{\mathsf T}\mathbf{z}$, où $\mathbf{z}$ est l’inconnue du système, en multipliant à gauche par $\mathbf{v}^{\mathsf T}$.

#### Solution

L’inversibilité supposée assure que le scalaire $d$ de Q10 est non nul. Pour tout second membre $\mathbf{b}$, notons $\mathbf{z}$ l’unique solution de

$$(A+\mathbf{u}\mathbf{v}^{\mathsf T})\mathbf{z}=\mathbf{b}.$$

Posons $s=\mathbf{v}^{\mathsf T}\mathbf{z}$. Après multiplication par $A^{-1}$ et passage du terme en $s$ à droite,

$$\mathbf{z}=A^{-1}\mathbf{b}-sA^{-1}\mathbf{u}.$$

Multiplions cette égalité à gauche par $\mathbf{v}^{\mathsf T}$. En regroupant les termes en $s$, on obtient l’équation scalaire

$$\bigl(1+\mathbf{v}^{\mathsf T}A^{-1}\mathbf{u}\bigr)s=\mathbf{v}^{\mathsf T}A^{-1}\mathbf{b}.$$

Le coefficient de $s$ est précisément $d$. Il suffit de diviser puis de reporter dans l’expression de $\mathbf{z}$,

$$\mathbf{z}=A^{-1}\mathbf{b}-\frac{(A^{-1}\mathbf{u})(\mathbf{v}^{\mathsf T}A^{-1}\mathbf{b})}{d}.$$

La matrice qui envoie tout $\mathbf{b}$ sur la solution $\mathbf{z}$ est l’inverse cherché. En factorisant $\mathbf{b}$ à droite, on lit

$$\boxed{(A+\mathbf{u}\mathbf{v}^{\mathsf T})^{-1}=A^{-1}-\frac{A^{-1}\mathbf{u}\mathbf{v}^{\mathsf T}A^{-1}}{1+\langle \mathbf{v},A^{-1}\mathbf{u}\rangle}}.$$

> [!METHODE]
> Pour calculer une matrice inverse, on peut déterminer son action sur un vecteur arbitraire. Dans ce problème, toute l’influence du terme ajouté sur le système passe par l’unique inconnue scalaire $s$.

### Q12

> [!INDICATION]
> Chercher une matrice diagonale presque inversible. Quelle modification d’un seul coefficient diagonal permettrait de la rendre inversible ?

#### Solution

**Non.** Notons $\mathbf{e}_1$ le premier vecteur de la base canonique. La matrice $\mathbf{e}_1\mathbf{e}_1^{\mathsf T}$ a pour seul coefficient non nul un $1$ en première position diagonale. Prenons

$$C=I_n-\mathbf{e}_1\mathbf{e}_1^{\mathsf T}.$$

La première colonne de $C$ est nulle, donc $\det(C)=0$. En choisissant pour chacun des deux vecteurs de la perturbation le vecteur $\mathbf{e}_1$, on rétablit précisément la colonne manquante. On a donc

$$C+\mathbf{u}\mathbf{v}^{\mathsf T}=I_n,$$

d’où

$$\boxed{\det(C+\mathbf{u}\mathbf{v}^{\mathsf T})=1}.$$

> [!PIEGE]
> La formule de Q9 exige une matrice de départ inversible. L’image de la matrice perturbée est incluse dans $\operatorname{Im}(C)+\operatorname{Vect}(\mathbf{u})$. Le rang peut donc augmenter d’au plus une unité. Si le rang initial est au plus $n-2$, aucune perturbation de cette forme ne peut rendre la matrice inversible.

## Troisième partie

La matrice $A$ est désormais symétrique réelle et $\mathbf{u}$ est unitaire. On étudie $B=A+\mathbf{u}\mathbf{u}^{\mathsf T}$. D’après Q6, le terme ajouté est la projection orthogonale sur la droite engendrée par $\mathbf{u}$.

**Rappel de cours.** Le théorème spectral fournit, pour toute matrice symétrique réelle, une base orthonormée de vecteurs propres. Dans cette base, la matrice est diagonale et la dimension de chaque sous-espace propre est égale à la multiplicité de la valeur propre correspondante.

### Q13

> [!INDICATION]
> Transposer le terme ajouté en tenant compte de l’ordre des facteurs.

#### Solution

La transposition d’un produit renverse l’ordre des facteurs et la double transposition rend la matrice initiale. Ainsi

$$(\mathbf{u}\mathbf{u}^{\mathsf T})^{\mathsf T}=\mathbf{u}\mathbf{u}^{\mathsf T}.$$

Comme $A^{\mathsf T}=A$, la somme vérifie $B^{\mathsf T}=B$, d’où **$B\in S_n(\mathbb R)$**. On pourra donc aussi appliquer le théorème spectral à $B$.

### Q14

> [!INDICATION]
> Appliquer la somme de matrices à un vecteur de la base donnée. Combien de termes peuvent agir sur ce vecteur ?

#### Solution

Soit $(\mathbf{v}_1,\ldots,\mathbf{v}_n)$ une base orthonormée. Notons $S$ la somme de matrices proposée. En appliquant la formule de Q1 à chaque terme, on trouve

$$S\mathbf{v}_j=\sum_{k=1}^n\langle \mathbf{v}_k,\mathbf{v}_j\rangle \mathbf{v}_k.$$

Si $k\ne j$, le produit scalaire est nul. Pour $k=j$, il vaut $1$. On a donc $S\mathbf{v}_j=\mathbf{v}_j$ pour tout indice $j$.

Deux applications linéaires qui coïncident sur une base coïncident sur tout l’espace. En comparant $S$ à l’identité, on conclut

$$\boxed{I_n=\sum_{k=1}^n\mathbf{v}_k\mathbf{v}_k^{\mathsf T}}.$$

> [!METHODE]
> Appliquée à un vecteur quelconque, cette identité redonne sa décomposition en projections orthogonales sur les droites de la base. C’est aussi ce qui rend efficace la multiplication à gauche en Q15.

### Q15

> [!INDICATION]
> Pour (a), appliquer Q14 dans une base propre et multiplier l’égalité par $A$ du côté qui permet d’utiliser l’équation propre.

> [!INDICATION]
> Pour (b), déterminer d’abord l’action de $xI_n-A$ sur chaque vecteur propre. Que fait son inverse sur ce même vecteur ?

#### Solution

**(a)** *Décomposition de $A$.* Choisissons une base orthonormée $(\mathbf{w}_1,\ldots,\mathbf{w}_n)$ de vecteurs propres de $A$. On range les valeurs propres correspondantes $\lambda_k$ par ordre croissant au sens large, en répétant chacune selon sa multiplicité. En multipliant la formule de Q14 à gauche par $A$, on obtient

$$A=\sum_{k=1}^n(A\mathbf{w}_k)\mathbf{w}_k^{\mathsf T}.$$

Chaque facteur $A\mathbf{w}_k$ peut être remplacé par $\lambda_k\mathbf{w}_k$. Ainsi

$$\boxed{A=\sum_{k=1}^n\lambda_k\mathbf{w}_k\mathbf{w}_k^{\mathsf T}}.$$

**(b)** *Décomposition de l’inverse.* Pour tout indice $k$, on a

$$(xI_n-A)\mathbf{w}_k=(x-\lambda_k)\mathbf{w}_k.$$

Supposons $x$ distinct de toutes les valeurs propres. La matrice $xI_n-A$ est alors inversible et chaque facteur $x-\lambda_k$ est non nul. En appliquant l’inverse aux deux membres puis en divisant, on trouve

$$(xI_n-A)^{-1}\mathbf{w}_k=\frac{1}{x-\lambda_k}\mathbf{w}_k.$$

On peut donc reprendre le calcul de (a) avec cette nouvelle matrice pour obtenir

$$\boxed{(xI_n-A)^{-1}=\sum_{k=1}^n\frac{\mathbf{w}_k\mathbf{w}_k^{\mathsf T}}{x-\lambda_k}}.$$

### Q16

> [!INDICATION]
> Sur le sous-espace propre $E$, combien de conditions linéaires impose l’orthogonalité à $\mathbf{u}$ ? Utiliser le théorème du rang sur $E$.

> [!INDICATION]
> Calculer ensuite l’action de $B$ sur les vecteurs qui satisfont cette condition. Relier dimension du sous-espace propre et multiplicité.

#### Solution

**(a)** *Dimension de l’intersection.* Par le théorème spectral, $E=\ker(A-\lambda I_n)$ est de dimension $m$. Considérons la forme linéaire $\varphi$ définie sur $E$ par

$$\varphi(\mathbf{z})=\langle \mathbf{u},\mathbf{z}\rangle.$$

Son noyau est exactement $E\cap\{\mathbf{u}\}^{\perp}$. Son image est un sous-espace de $\mathbb R$, donc son rang vaut zéro ou un. Par le théorème du rang,

$$\dim\bigl(E\cap\{\mathbf{u}\}^{\perp}\bigr)=m-\operatorname{rg}(\varphi).$$

On en déduit

$$\boxed{\dim\bigl(E\cap\{\mathbf{u}\}^{\perp}\bigr)\ge m-1}.$$

**(b)** *Conservation d’une valeur propre.* Prenons $\mathbf{z}$ dans cette intersection. Il vérifie $A\mathbf{z}=\lambda \mathbf{z}$ et $\mathbf{u}^{\mathsf T}\mathbf{z}=0$. En substituant dans la définition de $B$, on obtient

$$B\mathbf{z}=\lambda \mathbf{z}.$$

Ainsi $\ker(B-\lambda I_n)$ contient l’intersection de (a). Comme $m\ge 2$, cette intersection contient au moins un vecteur non nul. La matrice $B$ étant symétrique, la dimension de son sous-espace propre est la multiplicité cherchée. Ainsi **$\lambda$ reste valeur propre de $B$ avec multiplicité au moins $m-1$**.

> [!PIEGE]
> La forme linéaire peut être nulle sur $E$, même si $\mathbf{u}$ est unitaire. Cela arrive lorsque $\mathbf{u}$ est orthogonal à tout $E$. Dans ce cas, tout le sous-espace propre est conservé et l’intersection de (a) est de dimension $m$.

### Q17

> [!INDICATION]
> Écrire d’abord la matrice dont le déterminant est $\chi_B(x)$. Repérer la matrice inversible à laquelle appliquer Q9 et faire porter le signe de la perturbation sur un seul vecteur.

> [!INDICATION]
> Remplacer ensuite l’inverse à l’aide de Q15(b). Que devient chaque projecteur quand on le multiplie par $\mathbf{u}^{\mathsf T}$ à gauche et $\mathbf{u}$ à droite ?

#### Solution

On prend $x$ hors du spectre de $A$. Par définition de $B$,

$$xI_n-B=(xI_n-A)+(-\mathbf{u})\mathbf{u}^{\mathsf T}.$$

La matrice $xI_n-A$ est inversible. On lui applique Q9 avec $-\mathbf{u}$ pour premier vecteur et $\mathbf{u}$ pour second vecteur. Il vient

$$\chi_B(x)=\chi_A(x)\left(1-\mathbf{u}^{\mathsf T}(xI_n-A)^{-1}\mathbf{u}\right).$$

Développons le scalaire à l’aide de Q15(b),

$$\mathbf{u}^{\mathsf T}(xI_n-A)^{-1}\mathbf{u}=\sum_{k=1}^n\frac{(\mathbf{u}^{\mathsf T}\mathbf{w}_k)(\mathbf{w}_k^{\mathsf T}\mathbf{u})}{x-\lambda_k}.$$

Les deux facteurs du numérateur sont égaux par symétrie du produit scalaire réel. On obtient donc

$$\boxed{\chi_B(x)=\chi_A(x)\left(1-\sum_{k=1}^n\frac{\langle \mathbf{w}_k,\mathbf{u}\rangle^2}{x-\lambda_k}\right)}.$$

> [!PIEGE]
> Pour $x=\lambda_k$, le facteur $\chi_A(x)$ est nul mais au moins un dénominateur s’annule aussi. La formule telle quelle ne permet aucune substitution en ce point. Q18 utilise directement les vecteurs propres.

### Q18

> [!INDICATION]
> Écrire les coordonnées de $\mathbf{u}$ dans la base propre et utiliser sa norme pour traiter (a). Pour (b), examiner l’action de la projection sur un vecteur dont l’indice n’appartient pas à $J$.

> [!INDICATION]
> Pour (c), déterminer les valeurs possibles de l’unique coordonnée non nulle. Examiner séparément la direction correspondante et les autres directions de la base.

#### Solution

**(a)** Cette fois $J$ est l’ensemble des indices des coordonnées non nulles de $\mathbf{u}$ dans la base propre. Comme cette base est orthonormée et $\mathbf{u}$ unitaire, le théorème de Pythagore donne

$$\sum_{k=1}^n\langle \mathbf{w}_k,\mathbf{u}\rangle^2=1.$$

Toutes les coordonnées ne peuvent donc pas être nulles, d’où **$J\ne\varnothing$**.

**(b)** Si $\ell\notin J$, alors $\mathbf{w}_\ell$ est orthogonal à $\mathbf{u}$. La perturbation l’annule. Il vient

$$B\mathbf{w}_\ell=\lambda_\ell \mathbf{w}_\ell.$$

Comme $\mathbf{w}_\ell$ est de norme un, **$\lambda_\ell$ est valeur propre de $B$**.

**(c)** Supposons $J=\{j\}$. Il ne reste qu’un terme dans la décomposition de $\mathbf{u}$,

$$\mathbf{u}=\langle \mathbf{w}_j,\mathbf{u}\rangle \mathbf{w}_j.$$

D’après (a), le coefficient vaut $1$ ou $-1$. Les deux signes donnent le même projecteur $\mathbf{w}_j\mathbf{w}_j^{\mathsf T}$. Ce projecteur fixe $\mathbf{w}_j$, si bien que

$$B\mathbf{w}_j=(\lambda_j+1)\mathbf{w}_j.$$

Par (b), tous les autres vecteurs de la base gardent leur valeur propre. On a ainsi une base propre complète pour $B$. La liste de ses valeurs propres, comptées avec multiplicités, est

$$\boxed{(\lambda_1,\ldots,\lambda_{j-1},\lambda_j+1,\lambda_{j+1},\ldots,\lambda_n)}.$$

> [!PIEGE]
> La liste suit l’ordre des vecteurs de la base. Elle peut avoir besoin d’être réordonnée. Une coïncidence est également possible. Par exemple, supposons qu’en dimension deux les valeurs propres de $A$ soient $0$ et $1$. Ajouter le projecteur orthogonal sur le noyau donne deux fois la valeur propre $1$.

### Q19

> [!INDICATION]
> Repérer l’effet de chacune des deux hypothèses sur les fractions qui définissent $f$. Étudier le signe de la dérivée sur chaque intervalle du domaine.

> [!INDICATION]
> Près de chaque valeur propre, isoler le seul terme non borné. À droite de la plus grande valeur propre, déterminer aussi la limite à l’infini.

> [!INDICATION]
> Pour (c), comparer le nombre de solutions déjà obtenues au degré du polynôme caractéristique. Est-il nécessaire d’évaluer la formule de Q17 aux points exclus ?

#### Solution

**(a)** *Régularité et variations.* Dans cette question, les $\lambda_k$ sont deux à deux distincts. Posons $a_k=\langle \mathbf{w}_k,\mathbf{u}\rangle^2$. Tous les indices appartiennent à $J$, donc tous les $a_k$ sont strictement positifs. La fonction

$$f(x)=\sum_{k=1}^n\frac{a_k}{x-\lambda_k}$$

est de classe $\mathcal C^\infty$ sur $\mathbb R\setminus\{\lambda_1,\ldots,\lambda_n\}$, comme somme finie de fonctions rationnelles sans pôle sur cet ensemble. La dérivation terme à terme donne

$$\boxed{f'(x)=-\sum_{k=1}^n\frac{a_k}{(x-\lambda_k)^2}}.$$

Chaque terme de cette dérivée est strictement négatif. La fonction est donc strictement décroissante sur chacun des intervalles de son domaine.

**(b)** *Résolution de l’équation.* Au voisinage de $\lambda_\ell$, isolons la fraction d’indice $\ell$,

$$f(x)=\frac{a_\ell}{x-\lambda_\ell}+\sum_{k\ne\ell}\frac{a_k}{x-\lambda_k}.$$

Les valeurs propres sont distinctes, donc la somme restante admet une limite finie. La fraction isolée a un numérateur strictement positif. On obtient

$$
\begin{aligned}
\lim_{x\to\lambda_\ell^-}f(x)&=-\infty,\\
\lim_{x\to\lambda_\ell^+}f(x)&=+\infty.
\end{aligned}
$$

Sur $]\lambda_\ell,\lambda_{\ell+1}[$, la fonction continue décroît strictement de $+\infty$ vers $-\infty$. Le théorème des valeurs intermédiaires assure l’existence d’une solution de $f(x)=1$, et la stricte décroissance assure son unicité.

Quand $x$ tend vers $\lambda_n$ par valeurs supérieures, la limite est $+\infty$. Chaque fraction tend vers zéro à l’infini, donc la somme finie aussi. Comme $1$ est strictement compris entre ces limites, il y a encore **une unique solution sur $]\lambda_n,+\infty[$**.

Enfin, à gauche de $\lambda_1$, toutes les fractions sont négatives. Il n’y a donc aucune solution supplémentaire de l’équation dans cet intervalle.

**(c)** *Identification des valeurs propres.* Les $n-1$ intervalles bornés et le dernier intervalle fournissent $n$ solutions distinctes. En chacune, le facteur $1-f(x)$ s’annule dans Q17. Ce sont donc $n$ racines du polynôme $\chi_B$.

Un polynôme de degré $n$ ayant déjà $n$ racines distinctes n’en possède aucune autre, et elles sont toutes simples. En particulier, aucune des valeurs propres de $A$ ne peut s’ajouter à cette liste.

Ces solutions sont donc exactement les valeurs propres de $B$. La $k$-ième dans l’ordre croissant est le $\mu_k$ de l’énoncé. Pour tout indice $k$ de $1$ à $n$, sa position dans son intervalle donne

$$\boxed{\lambda_k<\mu_k}.$$

Pour les $n-1$ premiers indices, l’extrémité droite de l’intervalle donne en outre

$$\boxed{\mu_k<\lambda_{k+1}}.$$

Ces deux inégalités donnent **l’entrelacement strict**. Si $n=1$, seul le dernier intervalle intervient et la première inégalité suffit.

> [!METHODE]
> Lorsqu’une identité avec des fractions exclut certains points, compter les racines déjà trouvées peut régler le sort de tous les points exclus. Ici, les intervalles ouverts fournissent à eux seuls autant de racines distinctes que le degré le permet.

## Quatrième partie

On tire $\mathbf{U}$ uniformément dans une base orthonormée $(\mathbf{u}_1,\ldots,\mathbf{u}_n)$, puis on forme $B=A+\mathbf{U}\mathbf{U}^{\mathsf T}$. La matrice $A$ est symétrique et fixée. À chaque tirage correspond un polynôme caractéristique. Pour un réel $x$ fixé, c’est sa valeur $\chi_B(x)$ dont on calcule l’espérance.

**Rappel de cours.** Si une variable suit la loi uniforme sur un ensemble fini, on calcule l’espérance d’une fonction de cette variable en évaluant la fonction en chaque élément de l’ensemble, puis en faisant la moyenne des valeurs obtenues. La linéarité permet de prendre l’espérance d’une somme finie terme à terme, sans hypothèse d’indépendance.

### Q20

> [!INDICATION]
> Développer l’espérance en parcourant les issues du tirage. Dans quelle base les produits scalaires obtenus sont-ils les coordonnées de $\mathbf{w}$ ?

#### Solution

Pour chaque indice $i$, l’événement $\mathbf{U}=\mathbf{u}_i$ a pour probabilité $1/n$. En appliquant la formule de transfert à la fonction $\mathbf{z}\mapsto\langle \mathbf{z},\mathbf{w}\rangle^2$, on obtient

$$\mathbb E\bigl[\langle \mathbf{U},\mathbf{w}\rangle^2\bigr]=\frac1n\sum_{i=1}^n\langle \mathbf{u}_i,\mathbf{w}\rangle^2.$$

Les nombres $\langle \mathbf{u}_i,\mathbf{w}\rangle$ sont les coordonnées de $\mathbf{w}$ dans une base orthonormée. La somme de leurs carrés vaut donc $\|\mathbf{w}\|^2$. On conclut

$$\boxed{\mathbb E\bigl[\langle \mathbf{U},\mathbf{w}\rangle^2\bigr]=\frac{\|\mathbf{w}\|^2}{n}}.$$

> [!PIEGE]
> On élève au carré avant de faire la moyenne. Par exemple, si $\mathbf{w}=\mathbf{u}_1$, un seul tirage donne un produit scalaire non nul. La moyenne des carrés vaut $1/n$ et le carré de la moyenne vaut $1/n^2$.

### Q21

> [!INDICATION]
> Vérifier d’abord que l’espérance existe. Appliquer ensuite Q17 pour chaque possibilité de tirage et repérer les seuls termes qui dépendent du hasard.

> [!INDICATION]
> Utiliser Q20 avec les vecteurs d’une base propre orthonormée. Pour reconnaître la somme de fractions restante, dériver le produit des facteurs linéaires du polynôme caractéristique.

#### Solution

La variable $\mathbf{U}$ n’a que $n$ valeurs possibles. Pour tout réel $x$, la variable réelle $\chi_B(x)$ possède donc un ensemble fini de valeurs possibles. Elle est bornée et admet **une espérance finie**.

Soit maintenant $x$ distinct de toutes les valeurs propres de $A$. Fixons une base propre orthonormée $(\mathbf{w}_1,\ldots,\mathbf{w}_n)$ de $A$. Chaque réalisation de $\mathbf{U}$ est unitaire, donc la formule de Q17 s’applique. Par linéarité de l’espérance,

$$\mathbb E[\chi_B(x)]=\chi_A(x)\left(1-\sum_{k=1}^n\frac{\mathbb E[\langle \mathbf{w}_k,\mathbf{U}\rangle^2]}{x-\lambda_k}\right).$$

Comme les $\mathbf{w}_k$ sont unitaires, Q20 donne $1/n$ pour chaque espérance au numérateur. Ainsi

$$\mathbb E[\chi_B(x)]=\chi_A(x)\left(1-\frac1n\sum_{k=1}^n\frac{1}{x-\lambda_k}\right).$$

Pour simplifier cette expression, écrivons le polynôme caractéristique en répétant chaque valeur propre selon sa multiplicité,

$$\chi_A(x)=\prod_{k=1}^n(x-\lambda_k).$$

Dans la dérivation du produit, chaque terme s’obtient en remplaçant successivement l’un des facteurs par sa dérivée, égale à $1$. Il vient

$$\chi_A'(x)=\sum_{k=1}^n\prod_{j\ne k}(x-\lambda_j).$$

Hors du spectre, le produit d’indice $k$ est le quotient de $\chi_A(x)$ par $x-\lambda_k$. On reconnaît donc dans l’espérance le terme correctif annoncé,

$$\boxed{\mathbb E[\chi_B(x)]=\chi_A(x)-\frac1n\chi_A'(x)}.$$

> [!METHODE]
> L’indice $i$ de Q20 parcourt les valeurs du tirage. L’indice $k$ de Q21 parcourt les vecteurs propres de $A$. Les deux bases peuvent être différentes, et Q20 s’applique à chaque $\mathbf{w}_k$ fixé. Voilà pourquoi le résultat est indépendant du choix de la base de tirage.

### Q22

> [!INDICATION]
> Revenir à l’espérance comme moyenne finie avant toute division. Quelle est la nature de cette moyenne en tant que fonction de $x$ ?

> [!INDICATION]
> Combien de points communs deux polynômes distincts peuvent-ils avoir sur leurs graphes ?

#### Solution

Pour chaque réalisation $\mathbf{U}=\mathbf{u}_i$, le polynôme caractéristique de $B$ est celui de la matrice fixe $A+\mathbf{u}_i\mathbf{u}_i^{\mathsf T}$. La fonction moyenne $P$ est donc définie pour tout réel $x$ par

$$P(x)=\frac1n\sum_{i=1}^n\chi_{A+\mathbf{u}_i\mathbf{u}_i^{\mathsf T}}(x).$$

Il s’agit d’un polynôme. D’après Q21, le polynôme $P-\chi_A+\chi_A'/n$ s’annule en tout point extérieur au spectre de $A$. Il a une infinité de racines, donc il est nul. L’égalité

$$P(x)=\chi_A(x)-\frac1n\chi_A'(x)$$

est ainsi valable y compris aux valeurs propres. En utilisant $\chi_A(\lambda_k)=0$, on trouve

$$\boxed{\mathbb E[\chi_B(\lambda_k)]=-\frac1n\chi_A'(\lambda_k)}.$$

> [!METHODE]
> Pour une valeur propre multiple, la dérivée de $\chi_A$ s’annule aussi. On retrouve alors Q16, qui montre que cette valeur propre reste présente pour chaque tirage. Le déterminant évalué en ce point est donc nul avant même le calcul de la moyenne.

### Q23

> [!INDICATION]
> Comparer les degrés des deux termes de l’identité polynomiale obtenue en Q22. Que devient le terme dominant ?

#### Solution

Le polynôme $\chi_A$ est unitaire de degré $n$, alors que sa dérivée est de degré $n-1$. Le polynôme moyen $P$ de Q22 est donc unitaire de degré $n$. Il admet au plus $n$ racines réelles, ce qui prouve **l’existence d’un réel $x$ tel que $\mathbb E[\chi_B(x)]\ne 0$**.

On peut même choisir n’importe quel $x<\lambda_1$. Dans la formule de Q21, chaque terme $1/(x-\lambda_k)$ est alors négatif. Le facteur entre parenthèses est strictement supérieur à $1$ et le facteur $\chi_A(x)$ est non nul.

## Cinquième partie

On revient à un vecteur unitaire fixé $\mathbf{u}$ et à $B=A+\mathbf{u}\mathbf{u}^{\mathsf T}$. Les $m$ premières valeurs propres de $A$ sont nulles et celles qui suivent sont strictement positives. Le seuil $\varepsilon$ appartient à $]0,\lambda_{m+1}[$. On note $\mu_1,\ldots,\mu_n$ les valeurs propres de $B$ rangées dans l’ordre croissant, avec répétitions. L’énoncé admet l’entrelacement au sens large, que l’on utilisera en Q27.

**Rappel de cours.** La trace ne change pas par similitude. Lorsqu’une matrice est diagonalisable, sa trace est donc la somme de ses valeurs propres comptées avec multiplicité. Pour calculer la trace d’un inverse, on peut inverser les coefficients diagonaux dans une base propre.

### Q24

> [!INDICATION]
> Relier la présence d’un vecteur non nul dans le noyau de la matrice décalée à la définition d’une valeur propre.

#### Solution

Si $A-\varepsilon I_n$ était singulière, il existerait une colonne non nulle $\mathbf{z}$ telle que

$$A\mathbf{z}=\varepsilon \mathbf{z}.$$

Le nombre $\varepsilon$ serait alors valeur propre de $A$. Or les $m$ premières valeurs propres sont nulles, donc strictement inférieures à $\varepsilon$. Les autres sont au moins égales à $\lambda_{m+1}$, donc strictement supérieures à $\varepsilon$. Cela exclut cette éventualité et **$A-\varepsilon I_n$ est inversible**.

### Q25

> [!INDICATION]
> Regrouper dans $B-\varepsilon I_n$ les termes qui forment la matrice de Q24. Appliquer le critère de Q10 en utilisant la nouvelle hypothèse.

#### Solution

Posons $R=(A-\varepsilon I_n)^{-1}$, qui existe d’après Q24. On veut étudier la perturbation

$$B-\varepsilon I_n=(A-\varepsilon I_n)+\mathbf{u}\mathbf{u}^{\mathsf T}.$$

D’après Q10, il suffit de vérifier la non-nullité du nombre

$$d=1+\langle \mathbf{u},R\mathbf{u}\rangle.$$

L’hypothèse $\langle \mathbf{u},R\mathbf{u}\rangle<-1$ entraîne $d<0$. Le critère est donc vérifié et **$B-\varepsilon I_n$ est inversible**.

> [!METHODE]
> Garder en mémoire le signe de $d$. La non-nullité suffit ici, mais le signe déterminera le sens de la comparaison en Q26.

### Q26

> [!INDICATION]
> Appliquer Q11 aux matrices décalées, puis soustraire les inverses avant de prendre la trace.

> [!INDICATION]
> Utiliser la symétrie de l’inverse de Q24 pour reconnaître au numérateur un produit de la forme étudiée en Q5(a). Vérifier pourquoi sa trace est strictement positive.

#### Solution

Les deux inverses sont définis grâce à Q24 et Q25. Avec les notations de Q25, la formule de Q11 s’écrit

$$(B-\varepsilon I_n)^{-1}-R=-\frac{R\mathbf{u}\mathbf{u}^{\mathsf T}R}{d}.$$

La transposée d’un inverse est l’inverse de la transposée. Comme $A-\varepsilon I_n$ est symétrique, on a $R^{\mathsf T}=R$. En posant $\mathbf{z}=R\mathbf{u}$, on peut alors écrire

$$R\mathbf{u}\mathbf{u}^{\mathsf T}R=\mathbf{z}\mathbf{z}^{\mathsf T}.$$

Le vecteur $\mathbf{z}$ est non nul car $R$ est inversible et $\mathbf{u}$ unitaire. Q5(a) donne $\operatorname{Tr}(\mathbf{z}\mathbf{z}^{\mathsf T})=\|\mathbf{z}\|^2$. Par linéarité,

$$\operatorname{Tr}\bigl((B-\varepsilon I_n)^{-1}\bigr)-\operatorname{Tr}(R)=-\frac{\|R\mathbf{u}\|^2}{d}.$$

Le carré de norme est strictement positif et $d$ strictement négatif. Avec le signe moins de la formule de l’inverse, la différence est donc strictement positive. Finalement,

$$\boxed{\operatorname{Tr}\bigl((B-\varepsilon I_n)^{-1}\bigr)>\operatorname{Tr}\bigl((A-\varepsilon I_n)^{-1}\bigr)}.$$

> [!PIEGE]
> On compare les traces des inverses. Inverser une trace donnerait une autre quantité. Pour une matrice diagonale inversible, on somme ici les inverses de ses coefficients diagonaux.

### Q27

> [!INDICATION]
> Écrire la différence de traces de Q26 comme une somme en utilisant deux bases propres, une pour chaque matrice. Que garantit le signe strict de la somme sur au moins un terme ?

> [!INDICATION]
> Pour un indice fixé, réduire la différence de fractions au même dénominateur. L’entrelacement contrôle le signe du numérateur.

> [!INDICATION]
> Examiner séparément les indices strictement inférieurs à $m$ et ceux strictement supérieurs à $m$. De quel côté du seuil sont alors placées les deux valeurs propres de même indice ?

#### Solution

Notons $\Delta$ la trace de l’inverse associé à $B$ moins celle de l’inverse associé à $A$, comme en Q26. Dans une base propre de $B$, les coefficients diagonaux de $(B-\varepsilon I_n)^{-1}$ sont les nombres $1/(\mu_k-\varepsilon)$. On procède de même dans une base propre de $A$ avec les $\lambda_k$. Il vient

$$\Delta=\sum_{k=1}^n\left(\frac{1}{\mu_k-\varepsilon}-\frac{1}{\lambda_k-\varepsilon}\right).$$

Par Q26, $\Delta>0$. Il existe donc **au moins un indice $k$ pour lequel la différence entre parenthèses est strictement positive**. Les dénominateurs sont non nuls d’après Q24 et Q25. Pour cet indice,

$$\frac{1}{\mu_k-\varepsilon}-\frac{1}{\lambda_k-\varepsilon}=\frac{\lambda_k-\mu_k}{(\mu_k-\varepsilon)(\lambda_k-\varepsilon)}.$$

L’entrelacement admis donne $\lambda_k\le\mu_k$. Le numérateur est donc négatif ou nul. Puisque le quotient est strictement positif, le dénominateur est nécessairement strictement négatif. Les deux valeurs propres sont de part et d’autre du seuil, dans l’ordre

$$
\begin{aligned}
\lambda_k&<\varepsilon,\\
\mu_k&>\varepsilon.
\end{aligned}
$$

Reste à identifier cet indice.

- Si $k<m$, l’entrelacement impose $\mu_k\le\lambda_{k+1}$. Or $\lambda_{k+1}=0$ dans ce cas. On ne peut donc pas avoir $\mu_k>\varepsilon$.
- Si $k>m$, alors $\lambda_k\ge\lambda_{m+1}$. Comme $\lambda_{m+1}>\varepsilon$, cela exclut la première inégalité.

Le seul indice possible est donc $m$, ce qui donne

$$\boxed{\mu_m>\varepsilon}.$$

> [!PIEGE]
> La fonction $t\mapsto 1/(t-\varepsilon)$ est décroissante sur chacun des deux intervalles de son domaine. On ne peut pas comparer ses valeurs par décroissance lorsque les arguments encadrent $\varepsilon$. C’est précisément ce qui explique le terme strictement positif de la somme.

## Bilan

**Trois méthodes à retenir.**

- **Passer d’une matrice à son action sur un vecteur.** En Q1, cette lecture donne l’image. En Q11, elle transforme un système en une seule équation scalaire supplémentaire. En Q14 et Q15, il suffit de tester l’action sur une base bien choisie.
- **Garder la trace des points exclus d’une formule.** En Q19, les racines de $\chi_B$ trouvées hors du spectre de $A$ sont déjà aussi nombreuses que le degré de $\chi_B$. En Q22, la moyenne finie des polynômes permet de prolonger l’identité aux points exclus.
- **Exploiter le signe d’une somme.** En Q27, la positivité de la somme impose l’existence d’un terme positif. L’entrelacement permet ensuite d’en retrouver l’indice. Le même raisonnement reste valable si $m=1$ ou si $m=n-1$.

**Pour s’entraîner**, reprendre Q5 en expliquant précisément pourquoi le cas de trace nulle exige un argument à part. Refaire ensuite Q21 en distinguant les indices du tirage et ceux de la base propre. Enfin, essayer de retrouver Q27 par l’absurde en supposant que $\mu_m$ reste strictement sous le seuil.
