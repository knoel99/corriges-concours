# Centrale-Supélec TSI — Maths 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8cf55d5fefe782c270c2c23127778ddc722c4fc3#diff-80aa9b1916cacc86e9c384fe54283483175d25bee8c3707e37dae1e80aa79c26) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3539a225c7a68808bb53aec147f51af1cd937e9f#diff-80aa9b1916cacc86e9c384fe54283483175d25bee8c3707e37dae1e80aa79c26) |

## Présentation du sujet

Comment ajuster une droite à des points lorsqu’aucune droite ne passe par tous ces points ? Le sujet remplace la recherche d’une solution exacte de $Ax=b$ par celle du vecteur $Ax$ le plus proche de $b$. Il faut alors distinguer **le vecteur ajusté**, qui vit dans l’espace des observations, et **ses coefficients**, qui déterminent la droite.

- **Partie A, Q1 à Q19.** Les colonnes décrivent l’image ; la transposée permet de tester l’orthogonalité à cette image. Deux décompositions orthogonales interviennent en Q11 à Q14 : c’est le passage le plus délicat de la partie.
- **Partie B, Q20 à Q25.** On calcule une projection même si la base fournie pour le sous-espace n’est pas orthonormée. Les outils sont le noyau, la norme euclidienne et l’inversion d’une matrice carrée.
- **Partie C, Q26 à Q48.** Le calcul du gradient désigne un candidat au minimum ; la projection prouve qu’il convient. Les sommes centrées donnent ensuite les coefficients de la droite. La fin du sujet mobilise la linéarité de l’espérance et l’invariance de la variance par translation.

**Gestion des 4 heures.** On peut réserver 1 h 20 à A, 30 min à B, 1 h 50 à C et 20 min à la relecture. Les questions Q4 à Q8 et Q26 à Q29 demandent des justifications courtes. En cas de blocage sur Q14, reprendre à Q15 en lisant les colonnes de la matrice ; la partie B utilise Q8, mais n’exige pas le calcul de $B$ de la partie A. La calculatrice est autorisée, mais les vérifications de dimensions et de signes sont ici plus utiles qu’un calcul approché.

## Partie A – L’égalité $(\operatorname{Im} A)^\perp=\ker(A^\top)$

On identifie $M_{r,1}(\mathbb R)$ à $\mathbb R^r$, avec des vecteurs écrits en colonnes. Pour une matrice de taille $n\times p$, les coefficients d’une combinaison de ses colonnes forment un vecteur de $\mathbb R^p$ ; le résultat appartient à $\mathbb R^n$.

### Q1
> [!INDICATION]
> Vérifier d’abord la taille du vecteur à placer à droite de $A$.

> [!INDICATION]
> Dans une combinaison linéaire des colonnes, quels coefficients sélectionner pour ne garder que la colonne de rang $j$ ?

#### Solution

Le produit d’une matrice à $p$ colonnes par un vecteur colonne requiert un vecteur à $p$ lignes. Il faut donc lire $E_j\in M_{p,1}(\mathbb R)$, et non $M_{n,1}(\mathbb R)$.

Prenons pour $E_j$ le vecteur dont la $j$-ième coordonnée est $1$ et dont toutes les autres sont nulles. La multiplication donne $AE_j=C_j$, donc chaque colonne est dans l’image. Pour un vecteur quelconque $Z=(z_1,\ldots,z_p)^\top$, la multiplication donne plus généralement
$$AZ=\sum_{j=1}^p z_j C_j.$$
L’image contient les colonnes et ne contient que leurs combinaisons linéaires. Ainsi **les colonnes engendrent $\operatorname{Im} A$.**

### I – Un premier exemple

### Q2
> [!INDICATION]
> Repérer les colonnes répétées. Pour les colonnes restantes, chercher un test d’indépendance dans $\mathbb R^3$.

#### Solution

La troisième colonne est la deuxième. Il suffit donc d’examiner la famille $(C_1,C_2,C_4)$, qui est encore génératrice de l’image. Elle comporte trois vecteurs de $\mathbb R^3$, et
$$\det\begin{pmatrix}1&1&1\\0&1&1\\1&0&1\end{pmatrix}=1.$$
Le déterminant étant non nul, **$(C_1,C_2,C_4)$ est une base de l’image**. Elle est aussi une base de $\mathbb R^3$, ce qui identifie complètement l’image.

### Q3
> [!INDICATION]
> Ne pas supposer l’identité générale que le sujet fera démontrer plus loin. Calculer les deux espaces séparément à partir de Q2 et des lignes de $A^\top$.

#### Solution

D’une part, un vecteur orthogonal à l’image est, par Q2, orthogonal à tout $\mathbb R^3$, donc à lui-même : il est nul. D’autre part, si $X=(x,y,z)^\top$, alors
$$A^\top X=\begin{pmatrix}x+z\\x+y\\x+y\\x+y+z\end{pmatrix}.$$
Pour que ce vecteur soit nul, la dernière équation moins la deuxième impose $z=0$. La première impose alors $x=0$, puis la deuxième $y=0$. Le vecteur nul convient bien. **Les deux espaces se réduisent à $\{0\}$.**

### II – Une démonstration

Le produit scalaire est écrit comme un produit de matrices. La preuve consiste à faire passer $A$ d’un vecteur à l’autre dans ce produit, puis à exploiter la portée du quantificateur « pour tout ».

### Q4
> [!INDICATION]
> Quelle est la taille de la matrice $X^\top Y$ ? Que fait la transposition sur une matrice de cette taille ?

#### Solution

Le produit d’une ligne par une colonne est de taille $1\times 1$. Il n’est donc pas modifié par transposition. Or
$$(X^\top Y)^\top=Y^\top X.$$
On obtient **$X^\top Y=Y^\top X$**, qui exprime ici la symétrie du produit scalaire réel.

### Q5
> [!INDICATION]
> Le choix de $Y$ est libre : chercher un test pour lequel le produit scalaire est une somme de carrés.

#### Solution

L’hypothèse est vraie en particulier pour $Y=X$. On en déduit $\sum_{i=1}^n x_i^2=0$. Tous les termes étant positifs ou nuls, chaque coordonnée est nulle. Ainsi **$X=0$.**

> [!METHODE]
> Pour exploiter « orthogonal à tout vecteur », vérifier si le vecteur étudié est lui-même un vecteur test autorisé. L’orthogonalité devient alors une condition sur une norme.

### Q6
> [!INDICATION]
> Transposer le produit entier avant de transposer ses facteurs.

#### Solution

Le vecteur $AZ$ appartient à $\mathbb R^n$, donc $X^\top AZ$ est un scalaire. Sa transposée lui est égale. La transposition du produit inverse l’ordre des facteurs, si bien que
$$\boxed{X^\top AZ=Z^\top A^\top X}.$$
Les deux membres représentent des produits scalaires, mais le premier est calculé dans $\mathbb R^n$ et le second dans $\mathbb R^p$.

### Q7
> [!INDICATION]
> Séparer les deux implications. Pour la réciproque, identifier dans Q6 le vecteur qui est orthogonal à tout $\mathbb R^p$.

#### Solution

Fixons $X$. Si $A^\top X=0$, le membre de droite de Q6 est nul quel que soit $Z$. On a donc $X^\top AZ=0$ pour tout $Z\in\mathbb R^p$.

Inversement, supposons cette dernière condition vérifiée. D’après Q6, $Z^\top A^\top X=0$ pour tout $Z\in\mathbb R^p$. On peut prendre $Z=A^\top X$, car ce vecteur a bien $p$ coordonnées. Sa norme au carré est donc nulle et $A^\top X=0$. **L’équivalence est établie.**

### Q8
> [!INDICATION]
> Décrire un élément quelconque de l’image de $A$, puis traduire la définition de l’orthogonal avec cet élément.

#### Solution

Pour $X\in\mathbb R^n$,
$$\begin{aligned}
X\in(\operatorname{Im} A)^\perp
&\ \Longleftrightarrow\ \forall Z\in\mathbb R^p,\ X^\top AZ=0\\
&\ \Longleftrightarrow\ A^\top X=0,
\end{aligned}$$
la dernière étape étant Q7. Les deux conditions définissent donc le même sous-espace de $\mathbb R^n$ :
$$\boxed{(\operatorname{Im} A)^\perp=\ker(A^\top)}.$$

### III – Une application

Ici $A$ est carrée. **Rappel de cours :** si $F$ est un sous-espace d’un espace euclidien, chaque $X$ se décompose de façon unique en une composante dans $F$ et une composante dans $F^\perp$. La première est le projeté orthogonal de $X$ sur $F$.

### Q9
> [!INDICATION]
> Appliquer le théorème de décomposition orthogonale au sous-espace image.

#### Solution

Prenons $F=\operatorname{Im} A$ dans $\mathbb R^n$. Son orthogonal est $\ker(A^\top)$ par Q8. Le théorème rappelé donne
$$\mathbb R^n=\ker(A^\top)\oplus\operatorname{Im} A.$$
**Les deux sous-espaces sont supplémentaires**, et même orthogonaux entre eux.

### Q10
> [!INDICATION]
> L’identité de Q8 s’applique à toute matrice réelle. Changer la matrice à laquelle on l’applique.

#### Solution

Avec $A^\top$ à la place de $A$, Q8 identifie l’orthogonal de $\operatorname{Im} A^\top$ au noyau de $(A^\top)^\top$, c’est-à-dire à $\ker A$. Ainsi
$$\boxed{\mathbb R^n=\ker A\oplus\operatorname{Im} A^\top}.$$
Il s’agit à nouveau d’une décomposition orthogonale.

> [!PIEGE]
> Ces deux décompositions ne disent pas que $\ker A$ et $\operatorname{Im} A$ sont supplémentaires. Le noyau qui accompagne l’image de $A$ est celui de la **transposée**.

### Q11
> [!INDICATION]
> Décomposer d’abord $X$ en utilisant Q9. La composante dans l’image a au moins un antécédent.

> [!INDICATION]
> Cet antécédent n’est pas nécessairement dans l’espace voulu. Lui appliquer la décomposition de Q10 et examiner ce que devient chaque terme après multiplication par $A$.

#### Solution

Q9 fournit $X=X'+Y$ avec $X'\in\ker(A^\top)$ et $Y\in\operatorname{Im} A$. Choisissons un antécédent $Z$ de $Y$. Q10 permet d’écrire $Z=K+X''$ avec $K\in\ker A$ et $X''\in\operatorname{Im} A^\top$. Le terme $K$ ne contribue pas à $AZ$, donc $Y=AX''$. On a bien
$$\boxed{X=X'+AX''}$$
avec les appartenances demandées.

On peut aussi vérifier l’unicité admise : Q9 fixe $X'$ et $AX''$. Deux choix de $X''$ auraient alors une différence appartenant à la fois à $\ker A$ et à $\operatorname{Im} A^\top$, donc nulle par Q10.

### Q12
> [!INDICATION]
> Former une combinaison linéaire de deux décompositions de Q11. À quoi sert l’unicité pour identifier l’image de cette combinaison par $u$ ?

#### Solution

Pour $X$ et $Y$, notons $X',X''$ et $Y',Y''$ les composantes de Q11. Pour tous réels $\lambda,\mu$,
$$\lambda X+\mu Y=(\lambda X'+\mu Y')+A(\lambda X''+\mu Y'').$$
Le premier terme est dans $\ker(A^\top)$ car c’est un sous-espace ; le vecteur auquel on applique $A$ est dans $\operatorname{Im} A^\top$ pour la même raison. C’est donc la décomposition de Q11 pour $\lambda X+\mu Y$. Par définition et unicité,
$$u(\lambda X+\mu Y)=\lambda u(X)+\mu u(Y).$$
L’application est linéaire, définie sur $\mathbb R^n$ et à valeurs dans $\mathbb R^n$ : **c’est un endomorphisme.**

### Q13
> [!INDICATION]
> Pour reconnaître le projeté, contrôler l’appartenance du vecteur proposé et celle de la différence avec $X$.

#### Solution

Le vecteur proposé est $AX''$ : il est dans l’image de $A$. La différence $X-AX''$ vaut $X'$, donc appartient à $\ker(A^\top)$. Par Q8 elle est orthogonale à toute l’image. Ce sont exactement les conditions qui caractérisent $p_{\operatorname{Im} A}(X)$.

Puisque $B$ représente $u$ dans la base canonique, $BX=X''$. Agir sur $X$ par la projection revient d’abord à appliquer $B$, puis $A$. Ainsi **la matrice cherchée est $AB$.**

### Q14
> [!INDICATION]
> Le produit $BA$ invite à utiliser la définition de $u$ avec **$AX$ comme donnée**, et non avec $X$.

> [!INDICATION]
> Avant de multiplier $X$ par $A$, décomposer $X$ de façon qu’une de ses composantes soit annulée par $A$.

#### Solution

Écrivons par Q10 $X=K+Z$, où $K\in\ker A$ et $Z\in\operatorname{Im} A^\top$. Les composantes étant orthogonales, $Z=p_{\operatorname{Im} A^\top}(X)$.

Multiplions maintenant par $A$. On obtient $AX=AZ$. Pour la donnée $AX$, le couple formé de $0\in\ker(A^\top)$ et de $Z\in\operatorname{Im} A^\top$ satisfait donc Q11. Par unicité, $u(AX)=Z$, d’où
$$BAX=p_{\operatorname{Im} A^\top}(X).$$
Cette égalité valant pour tout $X$, **$BA$ est la matrice du projecteur annoncé.**

### IV – Un deuxième exemple

Pour cette matrice creuse, calculer des produits de matrices entières serait inutile. On peut identifier chaque application par son action sur les vecteurs de la base canonique $\mathcal B_c=(e_1,\ldots,e_n)$.

### Q15
> [!INDICATION]
> Lire la colonne de rang $k$ de $A$. Pour $A^\top$, faire la même lecture avec les lignes de $A$.

#### Solution

La seule entrée non nulle de la colonne $k<n$ est $1/k$ en ligne $k+1$ ; la dernière colonne est nulle. Ainsi $Ae_k=e_{k+1}/k$ si $k<n$, et $Ae_n=0$. Les $n-1$ colonnes non nulles sont indépendantes et engendrent $\operatorname{Vect}(e_2,\ldots,e_n)$.

La transposée vérifie $A^\top e_1=0$ et $A^\top e_{k+1}=e_k/k$ pour $1\le k<n$. Son image est $\operatorname{Vect}(e_1,\ldots,e_{n-1})$. **Les deux matrices sont de rang $n-1$.**

### Q16
> [!INDICATION]
> Dans la base canonique orthonormée, écrire la condition d’orthogonalité à chacun des générateurs de l’image trouvée en Q15.

#### Solution

Être orthogonal à $e_2,\ldots,e_n$ impose que les coordonnées de rangs $2$ à $n$ soient nulles, sans condition sur la première. L’orthogonal de $\operatorname{Im} A$ est donc la droite $\operatorname{Vect}(e_1)$. Q8 identifie cette même droite à $\ker(A^\top)$. **La famille $(e_1)$ est une base pour les deux espaces.**

### Q17
> [!INDICATION]
> Écrire un candidat $Z$ dans $\operatorname{Im} A^\top$. Comparer ensuite les coordonnées de $AZ$ à celles de $X$ qui ne peuvent pas être portées par $X'$.

#### Solution

Par Q15, le candidat $Z$ doit s’écrire $\sum_{k=1}^{n-1} z_k e_k$ : il n’a pas de composante sur $e_n$. On calcule
$$AZ=\sum_{k=1}^{n-1}\frac{z_k}{k}\,e_{k+1}.$$
D’après Q16, pour que $X-AZ$ soit dans $\ker(A^\top)$, toutes ses coordonnées à partir de la deuxième doivent être nulles. Cela impose $z_k/k=x_{k+1}$ pour $1\le k<n$. Avec ces valeurs il reste bien $X-AZ=x_1e_1$. Les deux conditions de Q11 sont satisfaites, donc
$$\boxed{u(X)=\sum_{k=1}^{n-1} kx_{k+1}e_k}.$$

### Q18
> [!INDICATION]
> Pour remplir la colonne de rang $j$ de $B$, spécialiser Q17 au vecteur $X=e_j$.

#### Solution

L’image de $e_1$ est nulle. Si $X=e_{k+1}$ avec $1\le k<n$, le seul terme non nul dans Q17 est $k e_k$. Il faut donc inscrire $k$ à la ligne $k$, colonne $k+1$. Les autres coefficients sont nuls :
$$B=\begin{pmatrix}
0&1&0&\cdots&0\\
0&0&2&\ddots&\vdots\\
\vdots&\ddots&\ddots&\ddots&0\\
\vdots&&\ddots&0&n-1\\
0&\cdots&\cdots&0&0
\end{pmatrix}.$$

> [!PIEGE]
> Les coefficients non nuls de $A$ sont **sous** la diagonale. Ceux de $B$ sont **au-dessus** : $A$ avance d’un indice dans la base, tandis que $B$ recule d’un indice.

### Q19
> [!INDICATION]
> Suivre successivement l’effet de $A$ puis de $B$ sur $e_k$. Traiter séparément le vecteur de base annulé par $A$.

#### Solution

Pour $k<n$, l’image par $A$ est $e_{k+1}/k$ ; en appliquant $B$, on retrouve $e_k$. Pour $k=n$, l’image par $A$, et donc par $BA$, est nulle. Ainsi
$$BA=\operatorname{diag}(1,\ldots,1,0).$$
Le produit fixe $\operatorname{Vect}(e_1,\ldots,e_{n-1})$ et annule $\operatorname{Vect}(e_n)$. Le premier espace est $\operatorname{Im} A^\top$ et le second est son orthogonal : **on retrouve Q14**. En comparaison, le produit $AB$ annule $e_1$ et fixe $e_2,\ldots,e_n$ ; les deux projecteurs ne sont donc pas interchangeables.

## Partie B – Une expression de la matrice d’un projecteur orthogonal dans une base quelconque

La base $(f_1,\ldots,f_k)$ de $F$ est quelconque, mais les colonnes de $A$ et la matrice finale du projecteur sont exprimées dans la **base canonique** de $\mathbb R^p$. La matrice $A$ transforme une colonne de $k$ coefficients en un vecteur de $F$.

### Q20
> [!INDICATION]
> Traduire $AX=0$ en une relation entre les vecteurs de la base de $F$.

#### Solution

Pour $X=(x_1,\ldots,x_k)^\top$, on a $AX=\sum_{j=1}^k x_j f_j$. Si cette somme est nulle, la liberté des $f_j$ impose que chaque coefficient soit nul. Réciproquement, la colonne nulle appartient au noyau. Ainsi **$\ker A=\{0\}$**, c’est-à-dire que $A$ est injective sur l’espace des coefficients.

### Q21
> [!INDICATION]
> Partir de $A^\top AX=0$ et chercher une multiplication à gauche qui fasse apparaître un produit scalaire.

#### Solution

Si $X$ appartient à ce noyau, alors $X^\top(A^\top AX)=0$. Mais, en regroupant les facteurs autrement,
$$X^\top A^\top AX=(AX)^\top(AX).$$
Le membre de droite est le carré de la norme de $AX$. Ainsi $\|AX\|=0$, ce qui donne $AX=0$. L’injectivité établie en Q20 impose finalement **$X=0$.**

### Q22
> [!INDICATION]
> Préciser la taille du produit $A^\top A$ avant d’utiliser le résultat sur son noyau.

#### Solution

La matrice $A$ a $p$ lignes et $k$ colonnes. Le produit $A^\top A$ est donc carré d’ordre $k$. Q21 prouve que son noyau ne contient que zéro. Pour une matrice carrée, cela équivaut à l’inversibilité : **$A^\top A$ est inversible.**

> [!PIEGE]
> $A$ elle-même n’est pas nécessairement carrée. On n’a pas inversé $A$ pour démontrer que $A^\top A$ est inversible.

### Q23
> [!INDICATION]
> Revenir à la description de l’image donnée par Q1.

#### Solution

L’image de $A$ est l’ensemble de toutes les combinaisons des colonnes $f_1,\ldots,f_k$. Comme cette famille engendre $F$, on a **$\operatorname{Im} A=F$.** C’est ici le caractère générateur de la base qui intervient, alors que Q20 utilisait sa liberté.

### Q24
> [!INDICATION]
> Traduire séparément les deux informations contenues dans « $p_F(X)$ est le projeté orthogonal de $X$ sur $F$ ».

#### Solution

Première information : $p_F(X)$ appartient à $F$. D’après Q23 il existe donc $Y\in\mathbb R^k$ tel que $p_F(X)=AY$ ; ce sont les coordonnées du projeté dans la base des $f_j$.

Seconde information : $X-p_F(X)$ appartient à $F^\perp$. Par Q8, cet orthogonal est le noyau de $A^\top$. Pour le même $Y$, on a donc **$X-AY\in\ker(A^\top)$.**

### Q25
> [!INDICATION]
> Transformer l’orthogonalité du résidu de Q24 en une équation matricielle dont l’inconnue est $Y$.

> [!INDICATION]
> Après avoir déterminé les coordonnées, revenir à un vecteur de l’espace ambiant.

#### Solution

La condition $A^\top(X-AY)=0$ donne
$$A^\top A Y=A^\top X.$$
Par Q22, elle détermine $Y$ de façon unique :
$$Y=(A^\top A)^{-1}A^\top X.$$
Il reste à appliquer $A$ à cette colonne pour obtenir $p_F(X)$. Comme $X$ est quelconque, la matrice de la projection dans la base canonique est
$$\boxed{\operatorname{Mat}(p_F)=A(A^\top A)^{-1}A^\top}.$$

> [!METHODE]
> $A^\top X$ contient les produits scalaires avec les $f_j$. Si les $f_j$ sont orthonormés, ce sont déjà les coordonnées du projeté. Sinon, la matrice des produits scalaires $A^\top A$ intervient : c’est le système de Q25 qu’il faut résoudre.

## Partie C – Régression linéaire simple

Dans cette partie, $u$ désigne désormais le vecteur de $n$ uns, et $A$ a pour colonnes $u$ et $a$. Pour $x=(x_1,x_2)^\top$, le vecteur $Ax$ regroupe les ordonnées prédites par la droite d’équation $y=x_1+x_2 t$ aux abscisses $t=a_i$.

### I – Minimisation de $g$ sur un exemple

### Q26
> [!INDICATION]
> Calculer les trois coordonnées de $Ax-b$ avant de prendre la norme au carré.

#### Solution

Les trois prédictions sont $x_1+x_2$, $x_1-x_2$ et $x_1$. En leur retranchant respectivement $1$, $2$ et $3$, on trouve
$$g(x_1,x_2)=(x_1+x_2-1)^2+(x_1-x_2-2)^2+(x_1-3)^2.$$
Les termes en $x_1x_2$ des deux premiers carrés se compensent, et le développement donne
$$g(x_1,x_2)=3x_1^2+2x_2^2-12x_1+2x_2+14.$$
Ce polynôme de deux variables est **de classe $C^1$ sur $\mathbb R^2$.**

### Q27
> [!INDICATION]
> Dans le polynôme développé, dériver par rapport à une variable en tenant l’autre fixe.

#### Solution

Pour la première dérivée partielle, seuls $3x_1^2$ et $-12x_1$ interviennent ; pour la seconde, seuls $2x_2^2$ et $2x_2$ interviennent. On obtient
$$\begin{aligned}
\partial_1g(x_1,x_2)&=6x_1-12,\\
\partial_2g(x_1,x_2)&=4x_2+2.
\end{aligned}$$

### Q28
> [!INDICATION]
> Quelle condition doit satisfaire chacune des deux composantes du gradient en un point critique ?

#### Solution

Il faut annuler simultanément les deux expressions de Q27. La première impose $x_1=2$, la seconde $x_2=-1/2$. Ces valeurs satisfont bien les deux équations : **le seul point critique est $(2,-1/2)$.** Reste à déterminer sa nature ; l’annulation du gradient seule n’y suffit pas.

### Q29
> [!INDICATION]
> Regrouper d’un côté les termes en $x_1$ et de l’autre ceux en $x_2$. Compléter chaque carré.

> [!INDICATION]
> Pour contrôler la constante restante, évaluer l’expression au point critique.

#### Solution

Dans la première variable, $3x_1^2-12x_1=3(x_1-2)^2-12$. Dans la seconde, $2x_2^2+2x_2=2(x_2+1/2)^2-1/2$. En tenant compte de la constante $14$,
$$g(x_1,x_2)=3(x_1-2)^2+2(x_2+1/2)^2+\tfrac32.$$
Chaque carré est positif ou nul. Il faut, et il suffit, que les deux soient nuls pour atteindre la borne $3/2$. **C’est donc un minimum global, atteint uniquement en $(2,-1/2)$.**

### II – Minimisation de $g$ via une projection orthogonale

Le raisonnement précédent utilisait l’absence de terme mixte dans un exemple. Dans le cas général, c’est l’orthogonalité du résidu au sous-espace des prédictions qui permet de conclure.

### Q30
> [!INDICATION]
> Lire la ligne de rang $i$ de $A$ et développer le carré du résidu correspondant, avant de sommer.

#### Solution

La ligne de rang $i$ a pour coefficients $1$ et $a_i$. Le résidu à cette ligne vaut donc $x_1+a_i x_2-b_i$. La norme euclidienne au carré additionne les carrés de ces résidus :
$$\begin{aligned}
g(x_1,x_2)
&=\sum_{i=1}^n(x_1+a_ix_2-b_i)^2\\
&=\sum_{i=1}^n b_i^2-2\sum_{i=1}^n(x_1+a_i x_2)b_i+\sum_{i=1}^n(x_1+a_ix_2)^2.
\end{aligned}$$
Les $a_i$ et $b_i$ étant des données fixées, l’expression est un polynôme en $x_1,x_2$. **La régularité $C^1$ sur $\mathbb R^2$ en découle.**

### Q31
> [!INDICATION]
> La forme en somme de carrés de Q30 se dérive sans développer. Quel facteur apparaît en dérivant le résidu par rapport à $x_2$ ?

#### Solution

Posons $r_i=x_1+a_i x_2-b_i$. La dérivée de $r_i^2$ par rapport à $x_1$ vaut $2r_i$ car la dérivée de $r_i$ est $1$. Par rapport à $x_2$, elle vaut $2a_i r_i$. Le gradient, écrit en colonne dans l’ordre $(x_1,x_2)$, est donc
$$\nabla g(x_1,x_2)=2\begin{pmatrix}
\sum_{i=1}^n(x_1+a_ix_2-b_i)\\
\sum_{i=1}^n a_i(x_1+a_ix_2-b_i)
\end{pmatrix}.$$

### Q32
> [!INDICATION]
> Lire chacune des sommes de Q31 comme un produit scalaire entre le vecteur des résidus et une colonne de $A$.

#### Solution

Le vecteur des résidus est $r=Ax-b$. La première somme de Q31 est $u^\top r$ ; la seconde est $a^\top r$. Or ce sont précisément les deux composantes de $A^\top r$, puisque $u$ et $a$ sont les colonnes de $A$. Par distributivité du produit matriciel,
$$\begin{aligned}
\nabla g(x_1,x_2)&=2A^\top(Ax-b)\\
&=-2A^\top b+2A^\top A x.
\end{aligned}$$

### Q33
> [!INDICATION]
> Quelle hypothèse du préambule de C permet de considérer les deux colonnes comme une base de leur sous-espace engendré ?

#### Solution

Le vecteur $u$ est non nul et $a$ n’est pas colinéaire à $u$. Les deux colonnes sont donc libres et forment une base de $\operatorname{Im} A$. C’est l’hypothèse de la partie B sur la matrice des colonnes d’une base. Par Q22, **$A^\top A$ est inversible.** Cela exclut la situation où toutes les observations seraient faites à la même abscisse.

### Q34
> [!INDICATION]
> Quelle condition nécessaire d’extremum peut-on appliquer grâce à la régularité établie en Q30 ? Utiliser ensuite Q33.

#### Solution

Le domaine est tout $\mathbb R^2$, donc tout extremum est intérieur. Comme $g$ est de classe $C^1$ d’après Q30, son gradient doit s’y annuler. Si l’extremum est en $\alpha=(\alpha_1,\alpha_2)^\top$, Q32 impose les **équations normales**
$$A^\top A\alpha=A^\top b.$$
Par Q33, on en tire l’unique candidat
$$\boxed{\alpha=(A^\top A)^{-1}A^\top b}.$$

> [!PIEGE]
> L’unicité de la solution des équations normales fournit ici un seul point critique. Pour conclure que c’est un minimum, il faut encore un argument sur les valeurs de $g$ : ce sera l’objet de Q36.

### Q35
> [!INDICATION]
> Comparer la formule du candidat avec la matrice du projecteur de Q25. Le candidat et le projeté vivent-ils dans le même espace ?

#### Solution

Définissons $\alpha$ par la formule de Q34, indépendamment pour l’instant de sa propriété de minimum. Les colonnes de $A$ sont une base de $F=\operatorname{Im} A$. Par Q25,
$$\begin{aligned}
p_F(b)&=A(A^\top A)^{-1}A^\top b\\
&=A\alpha.
\end{aligned}$$
C’est **$A\alpha$** qui est le projeté dans $\mathbb R^n$ ; $\alpha$ en donne les deux coordonnées dans la base $(u,a)$ de $F$.

### Q36
> [!INDICATION]
> Comparer une prédiction quelconque $Ax$ au projeté de $b$. Décomposer l’écart $b-Ax$ en passant par ce projeté.

> [!INDICATION]
> Dans quels sous-espaces vivent les deux termes de la décomposition ? Utiliser le théorème de Pythagore.

#### Solution

On décompose
$$b-Ax=(b-A\alpha)+(A\alpha-Ax).$$
Le premier terme est orthogonal à $F$ d’après Q35 ; le second est une différence de deux éléments de $F$. Le carré de la norme de la somme vaut donc la somme des carrés :
$$g(x)=g(\alpha)+\|A(x-\alpha)\|^2.$$
Le dernier terme est toujours positif ou nul et s’annule pour $x=\alpha$. De plus, les colonnes de $A$ sont libres : si ce terme est nul, alors $x-\alpha=0$. **Le minimum est global et son point de réalisation est unique.**

> [!METHODE]
> Distinguer les deux rôles de l’orthogonalité : elle donne d’abord une équation pour trouver le projeté, puis une identité de Pythagore pour comparer sa distance à toutes les autres.

### III – Une autre expression de la solution du problème de minimisation de $g$

Les sommes ci-dessous portent sur $i$ de $1$ à $n$. Centrer une série de données consiste à soustraire sa moyenne à chaque terme. La somme des termes centrés est nulle ; cette propriété fait disparaître plusieurs termes dans les calculs.

### Q37
> [!INDICATION]
> Dans la définition de $S_{a,b}$, que devient le terme en $m_b$ lorsqu’on somme les $a_i-m_a$ ?

#### Solution

Puisque $\sum_i(a_i-m_a)=0$, le terme contenant $m_b$ disparaît :
$$\begin{aligned}
S_{a,b}
&=\sum_i(a_i-m_a)b_i\\
&=\sum_i a_ib_i-m_a\sum_i b_i\\
&=\sum_i a_i b_i-nm_a m_b.
\end{aligned}$$
Aucun facteur $1/n$ ne figure devant $S_{a,b}$ : le sujet utilise une **somme** de produits centrés.

### Q38
> [!INDICATION]
> Identifier la coordonnée de rang $i$ du vecteur dont le sujet demande de prendre la norme.

#### Solution

Toutes les coordonnées de $u$ valent $1$. Celles de $a-m_a u$ sont donc les données centrées $a_i-m_a$. Par la définition de la norme euclidienne,
$$\begin{aligned}
\|a-m_a u\|^2&=\sum_i(a_i-m_a)^2\\
&=S_{a,a}.
\end{aligned}$$
Géométriquement, ce vecteur centré est orthogonal à $u$, puisque le produit scalaire avec $u$ est la somme de ses coordonnées.

### Q39
> [!INDICATION]
> Raisonner par l’absurde sur la norme trouvée en Q38. Qu’impliquerait sa nullité pour les deux colonnes de $A$ ?

#### Solution

Une norme est nulle uniquement pour le vecteur nul. Si $S_{a,a}$ était nul, on aurait $a-m_a u=0$ ; toutes les entrées $a_i$ seraient identiques et $a$ serait colinéaire à $u$. C’est exclu. Comme il s’agit d’un carré de norme, on a même **$S_{a,a}>0$.**

### Q40
> [!INDICATION]
> Écrire les quatre coefficients de $A^\top A$ comme des produits scalaires. Calculer le déterminant avant de chercher l’inverse.

> [!INDICATION]
> Utiliser Q37 avec la même série dans les deux rôles pour reconnaître une somme centrée dans le déterminant.

#### Solution

Les colonnes sont $u$ et $a$, donc
$$A^\top A=\begin{pmatrix}n&\sum_i a_i\\\sum_i a_i&\sum_i a_i^2\end{pmatrix}.$$
Son déterminant s’écrit
$$\begin{aligned}
\det(A^\top A)&=n\sum_i a_i^2-\left(\sum_i a_i\right)^2\\
&=n\left(\sum_i a_i^2-nm_a^2\right)\\
&=nS_{a,a}.
\end{aligned}$$
Q39 garantit que ce nombre est non nul : $A^\top A$ est inversible. Pour inverser cette matrice d’ordre $2$, on échange les termes diagonaux, on change le signe des termes hors diagonale et on divise par le déterminant. Ainsi
$$(A^\top A)^{-1}=\frac{1}{n S_{a,a}}\begin{pmatrix}
\sum_i a_i^2&-\sum_i a_i\\
-\sum_i a_i&n
\end{pmatrix}.$$
On le contrôle par un produit : $A^\top A$ multipliée par la matrice entre parenthèses donne $nS_{a,a}I_2$. Les deux coefficients diagonaux du produit valent le déterminant et les deux autres sont nuls.

### Q41
> [!INDICATION]
> Pour calculer la pente, seule une ligne de l’inverse est nécessaire. Former d’abord la colonne $A^\top b$.

> [!INDICATION]
> Une fois la pente connue, la première équation normale donne l’autre coefficient sans développer un second produit.

#### Solution

La colonne $A^\top b$ a pour composantes $\sum_i b_i$ et $\sum_i a_i b_i$. On calcule la seconde coordonnée de $\alpha$ avec la deuxième ligne de l’inverse :
$$\begin{aligned}
\alpha_2
&=\frac{-(\sum_i a_i)(\sum_i b_i)+n\sum_i a_i b_i}{n S_{a,a}}\\
&=\frac{\sum_i a_i b_i-nm_a m_b}{S_{a,a}}\\
&=\frac{S_{a,b}}{S_{a,a}}.
\end{aligned}$$
La première ligne de $A^\top A\alpha=A^\top b$, divisée par $n$, donne $\alpha_1+m_a\alpha_2=m_b$. Donc
$$\boxed{\alpha_1=m_b-\alpha_2m_a}.$$

> [!METHODE]
> La première équation normale a une interprétation facile à contrôler : la droite ajustée passe par le point moyen $(m_a,m_b)$. Cela permet de retrouver l’ordonnée à l’origine sans mémoriser une seconde fraction.

### Q42
> [!INDICATION]
> Lire chaque terme comme le carré de $x_1+a_i x_2-b_i$. Faire attention au signe de $b_i$ et au terme où il n’y a pas de constante.

> [!INDICATION]
> Calculer les moyennes avant les sommes centrées : l’une d’elles simplifie les produits.

#### Solution

La lecture des cinq carrés fournit le tableau suivant.

$$\begin{array}{c|rrrr}
i & a_i & b_i & a_i^2 & a_i b_i\\ \hline
1 & 2 & 1 & 4 & 2\\
2 & 1 & 2 & 1 & 2\\
3 & 1 & 1 & 1 & 1\\
4 & -1 & 0 & 1 & 0\\
5 & -3 & 1 & 9 & -3\\ \hline
\text{Somme} & 0 & 5 & 16 & 2
\end{array}$$

Les abscisses ne sont pas toutes égales, donc $a$ n’est pas colinéaire à $u$ : les résultats de la partie C s’appliquent avec $n=5$.

On a $m_a=0$ et $m_b=1$. Par Q37, le centrage ne modifie ici ni la somme des produits $a_i b_i$, ni la somme des carrés $a_i^2$. La pente est donc $2/16=1/8$ ; l’ordonnée à l’origine est $m_b$, puisque $m_a=0$. Par Q36, le point de minimum est unique :
$$\boxed{(x_1,x_2)=(1,1/8)}.$$

### IV – Espérance des estimateurs de l’argmin

Les abscisses $a_i$ et les paramètres $x_1,x_2$ sont fixes. En revanche, répéter l’expérience change les observations, et donc les coefficients estimés $X_1,X_2$. Il faut distinguer ces variables aléatoires de leurs réalisations calculées sur un jeu de données.

### Q43
> [!INDICATION]
> Séparer dans le modèle de $B_i$ la partie déterministe et l’erreur. Quelle propriété d’une variable centrée utilise-t-on ?

#### Solution

Par hypothèse, $B_i=x_1+x_2a_i+\mathcal{E}_i$. L’espérance de la partie déterministe est cette partie elle-même et celle de $\mathcal{E}_i$ vaut zéro. Ainsi
$$\boxed{\mathbb E[B_i]=x_1+x_2a_i}.$$

> [!PIEGE]
> Le texte impose également une même loi pour tous les $B_i$. Cela impose une même espérance. Or deux abscisses au moins sont distinctes : la formule ci-dessus force alors $x_2=0$. Les calculs de cette partie sont donnés sous la forme valable pour le modèle à erreurs centrées ; sous toutes les hypothèses du texte, il faut les spécialiser à cette pente nulle.

### Q44
> [!INDICATION]
> Revenir à la variable centrée $B_i-\mathbb E[B_i]$ qui intervient dans la variance.

#### Solution

Par Q43, soustraire son espérance à $B_i$ laisse exactement $\mathcal{E}_i$. Puisque $\mathcal{E}_i$ est centrée, l’espérance de son carré est sa variance. Son écart type étant $\sigma$, il vient
$$\boxed{\operatorname{Var}(B_i)=\sigma^2}.$$
Aucune hypothèse d’indépendance entre observations n’intervient dans ce calcul pour une seule observation.

### Q45
> [!INDICATION]
> Utiliser la linéarité de l’espérance dans la définition de la moyenne des observations.

#### Solution

Les $B_i$ admettent une espérance et la somme est finie. En appliquant Q43 terme à terme,
$$\begin{aligned}
\mathbb E[m_B]
&=\frac1n\sum_{i=1}^n\mathbb E[B_i]\\
&=\frac1n\sum_{i=1}^n(x_1+x_2 a_i)\\
&=x_1+x_2m_a.
\end{aligned}$$
Cette expression est la valeur de la droite du modèle à l’abscisse moyenne.

### Q46
> [!INDICATION]
> Fixer une issue de l’expérience : à quelle question déterministe se ramène alors le calcul ?

#### Solution

Pour une issue donnée, les valeurs $B_i$ constituent un jeu d’observations numériques. Par définition des estimateurs, on leur applique la même matrice $(A^\top A)^{-1}A^\top$ qu’en Q34. Les identités de Q41 s’appliquent donc à chaque jeu d’observations réalisé :
$$\begin{aligned}
X_2&=\frac{S_{a,B}}{S_{a,a}},\\
X_1&=m_B-X_2m_a.
\end{aligned}$$
Ce sont bien des identités entre variables aléatoires. La division est toujours définie car $S_{a,a}$ ne dépend que des abscisses fixées et est strictement positif.

### Q47
> [!INDICATION]
> Distinguer ce qui est aléatoire et ce qui est déterministe dans le quotient de Q46.

> [!INDICATION]
> Dans le numérateur, les facteurs $a_i-m_a$ sont des constantes : il reste à calculer l’espérance de chaque différence $B_i-m_B$ avec Q43 et Q45.

#### Solution

Le calcul des espérances donne
$$\begin{aligned}
\mathbb E[B_i-m_B]
&=(x_1+x_2a_i)-(x_1+x_2m_a)\\
&=x_2(a_i-m_a).
\end{aligned}$$
Les coefficients $a_i-m_a$ sont fixes. Par linéarité,
$$\begin{aligned}
\mathbb E[S_{a,B}]
&=\sum_{i=1}^n(a_i-m_a)\mathbb E[B_i-m_B]\\
&=x_2\sum_{i=1}^n(a_i-m_a)^2\\
&=x_2 S_{a,a}.
\end{aligned}$$
Comme le dénominateur est une constante non nulle, **$\mathbb E[X_2]=x_2$** : la pente est estimée sans biais. Si l’on garde l’identité des lois des $B_i$, cette espérance vaut donc $0$ comme expliqué en Q43.

### Q48
> [!INDICATION]
> Prendre l’espérance de l’identité de Q46 pour l’ordonnée à l’origine. Le multiplicateur de $X_2$ est-il aléatoire ?

#### Solution

$m_a$ est une constante. Par Q45 et Q47,
$$\begin{aligned}
\mathbb E[X_1]
&=\mathbb E[m_B]-m_a\mathbb E[X_2]\\
&=x_1+x_2m_a-m_ax_2\\
&=x_1.
\end{aligned}$$
**L’ordonnée à l’origine est elle aussi estimée sans biais.** Pour vérifier les deux résultats à la fois, on peut appliquer la linéarité de l’espérance à chaque ligne du produit $(A^\top A)^{-1}A^\top B$. D’après Q43, la colonne des espérances des $B_i$ est $Ax$. On retrouve donc $(A^\top A)^{-1}A^\top Ax=x$.

## Bilan

- **Pour reconnaître une projection**, vérifier deux appartenances : le projeté est dans le sous-espace, le résidu dans son orthogonal. Q13 et Q35 sont deux applications de ce critère.
- **Pour calculer les coefficients**, écrire l’orthogonalité sous la forme $A^\top(b-A\alpha)=0$. C’est la liberté des colonnes, et non le seul fait que $A^\top A$ soit carrée, qui garantit une solution unique.
- **Pour prouver la minimalité**, refaire Q36 sans dériver : le surcoût d’une autre prédiction est exactement $\|A(x-\alpha)\|^2$. Un gradient nul ne donne pas à lui seul cette comparaison globale.
- **Pour traiter la régression simple**, retrouver la pente par les sommes centrées puis utiliser le passage par le point moyen. Pour l’espérance des estimateurs, repérer d’abord les coefficients déterministes : le centrage des erreurs suffit au calcul du biais, sans hypothèse d’indépendance.
