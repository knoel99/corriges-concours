# Centrale-Supélec TSI — Maths 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6fddb5eaeed9b91752e24a80785f0dd1ad79dc84#diff-14728aa7a1b42a5636b440b31b87474dd5c11d4ed7f66e5c3b608f1935f9d07f) |

## Présentation du sujet

**4 heures, 48 questions, calculatrice autorisée.** Que gagne-t-on à changer de base avant de résoudre une équation matricielle ? Dans la partie I, l’équation est $AM=MA$ et l’inconnue est toute la matrice $M$. Dans la partie II, l’inconnue est une suite, mais le calcul de ses termes revient d’abord à itérer une matrice de taille $3$.

- **I.A et I.B (Q1–Q22).** Après huit questions courtes sur les espaces vectoriels et les produits matriciels, trois exemples permettent de comparer des valeurs propres simples, une valeur propre double avec un plan propre, puis une valeur propre double avec seulement une droite propre.
- **I.C et I.D (Q23–Q35).** On passe à l’ordre $n$. Les outils décisifs sont l’évaluation des polynômes en des points distincts et la multiplication par blocs.
- **II (Q36–Q48).** On résout d’abord la récurrence pour $a=0$ à l’aide de I.B.3. L’étude pour $a$ quelconque utilise ensuite l’isomorphisme des conditions initiales, les racines d’un polynôme et un test de déterminant.

**Organisation possible.** Réserver environ 2 h 25 à la partie I, 1 h 20 à la partie II et 15 minutes aux vérifications. La difficulté tient moins à la longueur des calculs qu’aux distinctions à maintenir : matrice dans deux bases différentes, multiplicité d’une racine et dimension propre, suite de raison nulle et suite nulle. Les Q1–Q8, Q24–Q26 et Q40–Q42 sont accessibles sans calcul lourd. La forme annoncée en Q21 est inexacte (voir la solution de cette question) ; la partie II n’en dépend pas, car elle n’utilise que la réduction obtenue en Q20.

## Partie I — Commutant d’une matrice

On cherche une **description de toutes les solutions** de $AM=MA$. Produire quelques matrices qui commutent avec $A$ ne suffit donc pas : il faudra aussi prouver que les listes de paramètres ou les bases trouvées sont complètes. On abrège $E_{i,j}^{(n)}$ en $E_{ij}$ lorsque la taille est claire.

## I.A — Propriétés générales

### Q1
> [!INDICATION]
> Écrire l’équation de commutation avec un membre de droite nul. Quel type d’application obtient-on en considérant $A$ comme fixée ?

#### Solution

Posons $L(M)=AM-MA$. Si $s,t$ sont réels, la distributivité du produit matriciel donne
$$L(sM+tN)=s(AM-MA)+t(AN-NA).$$
Ainsi $L$ est linéaire. Les matrices cherchées sont exactement celles dont l’image par $L$ est nulle. Or le noyau de toute application linéaire est un sous-espace vectoriel. **$C_A=\ker L$ est donc un sous-espace de $\mathcal M_n(\mathbb R)$.**

### Q2
> [!INDICATION]
> Partir de $A(MN)$. Déplacer $A$ d’un facteur à la fois, en gardant $M$ et $N$ dans leur ordre initial.

#### Solution

La première commutation disponible est $AM=MA$, la seconde est $AN=NA$. Elles interviennent successivement :
$$
\begin{aligned}
A(MN)&=(AM)N\\
&=(MA)N\\
&=M(AN)\\
&=M(NA)\\
&=(MN)A.
\end{aligned}
$$
Ainsi **$MN$ appartient à $C_A$**.

> [!PIEGE]
> Rien ne dit que $M$ et $N$ commutent entre elles. Par exemple, si $A=I_n$, toutes les matrices appartiennent à $C_A$.

### Q3
> [!INDICATION]
> Utiliser la stabilité par produit dans une récurrence. Vérifier le premier rang demandé, et pas seulement le rang $1$.

#### Solution

L’initialisation porte sur $k=0$ : $M^0$ est $I_n$, qui commute avec $A$. Supposons maintenant que $M^k$ appartienne à $C_A$. Comme $M$ appartient aussi à $C_A$, la Q2 assure que leur produit $MM^k$ y appartient. Ce produit est $M^{k+1}$, d’où
$$\boxed{\forall k\ge0,\quad M^k\in C_A.}$$

### Q4
> [!INDICATION]
> À quelle matrice $M$ appliquer Q3 ? Interpréter ensuite l’évaluation d’un polynôme comme une opération d’espace vectoriel.

#### Solution

On a $AA=AA$, donc on peut choisir $M=A$ dans Q3. Cela donne $A^k\in C_A$ pour chaque $k$. Si $\Pi(X)=\sum_{k=0}^d a_kX^k$, alors
$$\Pi(A)=\sum_{k=0}^d a_kA^k.$$
La Q1 autorise cette combinaison linéaire dans $C_A$. On a prouvé **l’inclusion des polynômes en $A$ dans le commutant**, sans hypothèse sur les valeurs propres. Le terme constant du polynôme fournit bien $a_0I_n$.

### Q5
> [!INDICATION]
> Transformer la différence des deux produits, plutôt que de démontrer séparément les deux implications.

#### Solution

Dans $A'M'$, les facteurs centraux $P$ et $P^{-1}$ s’annulent. Il en va de même dans $M'A'$, d’où
$$A'M'-M'A'=P^{-1}(AM-MA)P.$$
Si $AM-MA=0$, le membre de gauche est nul. Réciproquement, si le membre de gauche est nul, on multiplie à gauche par $P$ et à droite par $P^{-1}$ pour retrouver $AM-MA=0$. Ainsi
$$\boxed{M\in C_A\ \Longleftrightarrow\ P^{-1}MP\in C_{A'}.}$$

> [!METHODE]
> Dans un changement de base, transformer **les deux matrices** de l’équation. Transformer seulement $A$ ne préserve pas l’équation que doit satisfaire $M$.

### Q6
> [!INDICATION]
> Distinguer deux vérifications : les images appartiennent-elles au bon espace, et que devient une combinaison linéaire ?

#### Solution

La Q5 montre que $M\mapsto P^{-1}MP$ envoie $C_A$ dans $C_{A'}$. Elle montre également, en prenant $M=PHP^{-1}$ pour $H\in C_{A'}$, que $\Psi$ prend ses valeurs dans $C_A$. Pour la linéarité,
$$P^{-1}(sM+tN)P=sP^{-1}MP+tP^{-1}NP.$$
Le même développement avec $P$ à gauche et $P^{-1}$ à droite vaut pour $\Psi$. **Les deux applications sont donc bien définies et linéaires.**

### Q7
> [!INDICATION]
> Choisir l’argument dans l’espace de départ de chaque composée, puis écrire les deux changements de base successifs.

#### Solution

Partant de $H\in C_{A'}$, on effectue d’abord $\Psi$, puis $\Phi$ :
$$
\begin{aligned}
(\Phi\circ\Psi)(H)&=P^{-1}(PHP^{-1})P\\
&=H.
\end{aligned}
$$
Partant de $M\in C_A$, on effectue les opérations dans l’ordre inverse :
$$
\begin{aligned}
(\Psi\circ\Phi)(M)&=P(P^{-1}MP)P^{-1}\\
&=M.
\end{aligned}
$$
La première composée est **l’identité de $C_{A'}$**, la seconde **l’identité de $C_A$**.

### Q8
> [!INDICATION]
> Que prouvent deux identités de composition, l’une dans chaque sens ?

#### Solution

Les identités de Q7 disent que chaque application est l’inverse de l’autre. Elles sont donc bijectives et, par Q6, linéaires. **$\Phi$ et $\Psi$ sont des isomorphismes réciproques.**

> [!METHODE]
> La suite du sujet utilise surtout le sens du retour : après avoir trouvé une base de $C_{A'}$, conjuguer chaque matrice $H$ de cette base en $PHP^{-1}$ pour obtenir une base de $C_A$. Il n’est pas nécessaire de redémontrer l’indépendance.

## I.B — Quelques exemples en dimension 3

Le premier exemple sépare trois droites propres. Le deuxième oblige à examiner ce qui peut se passer à l’intérieur d’un plan propre. Pour le troisième, il faudra compléter les vecteurs propres par un vecteur qui ne l’est pas.

## I.B.1) Premier exemple

### Q9
> [!INDICATION]
> Pour le polynôme caractéristique, développer le déterminant suivant la ligne qui contient deux zéros.

> [!INDICATION]
> Pour chaque racine $\lambda$, résoudre $(A-\lambda I_3)X=0$. Conserver le même ordre pour les colonnes de la matrice de passage et pour la diagonale.

#### Solution

Avec la convention $\chi_A(X)=\det(XI_3-A)$, le coefficient central de la deuxième ligne est $X+1$. Son mineur donne
$$
\begin{aligned}
\chi_A(X)&=(X+1)\big((X+1)(X-2)+2\big)\\
&=(X+1)X(X-1).
\end{aligned}
$$
Les racines $-1,0,1$ sont réelles et distinctes. Pour voir quelles colonnes choisir, écrivons les contraintes sur les coordonnées $(x,y,z)$ :

| Valeur propre | Contraintes | Un vecteur propre |
|---|---|---|
| $-1$ | $z=0$, $y=x$ | $(1,1,0)$ |
| $0$ | $y=0$, $x=2z$ | $(2,0,1)$ |
| $1$ | $y=0$, $z=x$ | $(1,0,1)$ |

Des vecteurs propres associés à trois valeurs propres distinctes sont indépendants. Ainsi **$A$ est diagonalisable**, et on choisit
$$
\begin{aligned}
P_1&=\begin{pmatrix}1&2&1\\1&0&0\\0&1&1\end{pmatrix},\\
D&=\operatorname{diag}(-1,0,1).
\end{aligned}
$$
L’égalité $AP_1=P_1D$ se lit colonne par colonne et entraîne $A=P_1DP_1^{-1}$.

### Q10
> [!INDICATION]
> Comparer le coefficient $(i,j)$ des deux produits : une diagonale multiplie-t-elle les lignes ou les colonnes ?

#### Solution

Si $D=\operatorname{diag}(d_1,d_2,d_3)$, multiplier $M'$ à gauche par $D$ multiplie la ligne $i$ par $d_i$. Multiplier à droite par $D$ multiplie la colonne $j$ par $d_j$. Ainsi le coefficient $m_{ij}$ doit satisfaire
$$(d_i-d_j)m_{ij}=0.$$
Pour $i=j$, il est libre. Pour $i\ne j$, le facteur entre parenthèses ne s’annule jamais dans cet exemple : $m_{ij}$ doit être nul. Inversement, une matrice diagonale satisfait toutes les équations. **Le commutant de $D$ est exactement l’espace des matrices diagonales d’ordre $3$.**

### Q11
> [!INDICATION]
> Interpréter les trois coefficients libres comme des coordonnées sur des matrices de la base canonique.

#### Solution

Une diagonale $\operatorname{diag}(a,b,c)$ s’écrit $aE_{11}+bE_{22}+cE_{33}$. Cette décomposition est unique, car les coefficients se lisent aux trois positions diagonales. L’existence donne une famille génératrice, l’unicité donne l’indépendance. Donc
$$\boxed{\mathcal B_D=(E_{11},E_{22},E_{33}).}$$

### Q12
> [!INDICATION]
> Utiliser l’application de Q8 dont l’espace de départ est le commutant de la diagonale.

> [!INDICATION]
> Pour expliciter un produit $P E_{ii} P^{-1}$, écrire $E_{ii}$ comme le produit d’une colonne canonique par sa transposée.

#### Solution

Comme $A=P_1DP_1^{-1}$, **une base de $C_A$ est $(P_1E_{ii}P_1^{-1})_{1\le i\le3}$**. Pour en lire les coefficients, notons que $P_1E_{ii}P_1^{-1}$ est le produit de la colonne $i$ de $P_1$ par la ligne $i$ de
$$P_1^{-1}=\begin{pmatrix}0&1&0\\1&-1&-1\\-1&1&2\end{pmatrix}.$$
Les trois matrices sont donc, dans l’ordre,
$$
\left(
\begin{pmatrix}0&1&0\\0&1&0\\0&0&0\end{pmatrix},
\begin{pmatrix}2&-2&-2\\0&0&0\\1&-1&-1\end{pmatrix},
\begin{pmatrix}-1&1&2\\0&0&0\\-1&1&2\end{pmatrix}
\right).
$$
La dimension est **$3$**. On peut contrôler les produits : la somme des matrices doit être $I_3$, puisque la somme des $E_{ii}$ est $I_3$.

## I.B.2) Deuxième exemple

### Q13
> [!INDICATION]
> Pour la diagonalisabilité seule, examiner la symétrie de $B$ ; aucun déterminant n’est nécessaire.

> [!INDICATION]
> Pour le calcul effectif, essayer le vecteur $(0,1,1)$, puis retrancher à $B$ le multiple de l’identité suggéré par son image.

#### Solution

$B$ est réelle et symétrique. Le théorème spectral suffit pour affirmer, **sans calcul**, qu’elle est diagonalisable sur $\mathbb R$.

Pour la seconde demande, $B(0,1,1)^{\mathsf T}=3(0,1,1)^{\mathsf T}$. La matrice $B-3I_3$ a des colonnes proportionnelles ; plus précisément, en posant $z=(2,1,-1)^{\mathsf T}$, on lit
$$B-3I_3=zz^{\mathsf T}.$$
L’image d’une colonne $x$ par cette différence est donc $(z^{\mathsf T}x)z$. Elle est nulle sur le plan d’équation $2x_1+x_2-x_3=0$. On peut choisir dans ce plan les deux colonnes indépendantes $p=(1,-1,1)^{\mathsf T}$ et $q=(0,1,1)^{\mathsf T}$. Enfin $z^{\mathsf T}z=6$, donc $Bz=9z$.

En rangeant $z$ en troisième position, on obtient
$$
\begin{aligned}
P_2&=\begin{pmatrix}1&0&2\\-1&1&1\\1&1&-1\end{pmatrix},\\
\Delta&=\operatorname{diag}(3,3,9).
\end{aligned}
$$
Les trois colonnes forment une base propre : **$B=P_2\Delta P_2^{-1}$**, avec le $9$ à la position imposée.

> [!PIEGE]
> Les colonnes choisies sont orthogonales, mais ne sont pas de norme $1$. On ne peut donc pas remplacer ici $P_2^{-1}$ par $P_2^{\mathsf T}$.

### Q14
> [!INDICATION]
> Reprendre l’équation coefficient par coefficient de Q10. Pour quels couples d’indices le facteur diagonal est-il nul, même hors de la diagonale ?

#### Solution

Notons $(d_1,d_2,d_3)=(3,3,9)$. La condition au coefficient $(i,j)$ reste $(d_i-d_j)m_{ij}=0$. Si $i,j\in\{1,2\}$, la différence est nulle : **tout le bloc supérieur gauche** est libre. Le coefficient $(3,3)$ est libre également. Si l’un des deux indices, mais pas l’autre, vaut $3$, la différence vaut $6$ ou $-6$, donc le coefficient doit s’annuler.

Ces conditions sont suffisantes puisqu’elles rendent tous les coefficients de $\Delta M'-M'\Delta$ nuls. Ainsi
$$C_\Delta=\left\{\begin{pmatrix}a&b&0\\c&d&0\\0&0&e\end{pmatrix}:(a,b,c,d,e)\in\mathbb R^5\right\}.$$

### Q15
> [!INDICATION]
> Choisir une matrice élémentaire pour chaque position libre. Revenir ensuite à la base d’origine.

#### Solution

Chaque coefficient de la forme obtenue en Q14 se lit sur une position différente. Il en résulte la base
$$\mathcal B_\Delta=(E_{11},E_{12},E_{21},E_{22},E_{33}).$$
L’image de cette famille par $H\mapsto P_2HP_2^{-1}$ constitue **une base de $C_B$**, donc $\boxed{\dim C_B=5}$.

On peut aussi expliciter cette base sans inverser de matrice. Les colonnes $p,q,z$ de Q13 étant orthogonales, les lignes de $P_2^{-1}$ sont leurs transposées divisées par leurs normes au carré. En multipliant chaque élément de la base transportée par un scalaire non nul pour supprimer son dénominateur, on obtient la base
$$\big(pp^{\mathsf T},\ pq^{\mathsf T},\ qp^{\mathsf T},\ qq^{\mathsf T},\ zz^{\mathsf T}\big).$$

## I.B.3) Troisième exemple

### Q16
> [!INDICATION]
> Développer $\det(XI_3-G)$ suivant la première ligne. Pour les vecteurs propres, commencer plutôt par les deux premières équations de $GX=\lambda X$.

#### Solution

La première ligne de $XI_3-G$ est $(X,-1,0)$. Son développement donne
$$
\begin{aligned}
\chi_G(X)&=X(X^2-3)+2\\
&=X^3-3X+2\\
&=(X-1)^2(X+2).
\end{aligned}
$$
On obtient **$1$ de multiplicité deux et $-2$ de multiplicité un**. Pour un vecteur propre de coordonnées $(x,y,z)$, les deux premières lignes de l’équation propre imposent $y=\lambda x$, puis $z=\lambda^2 x$. La dernière impose $-2x+3\lambda x=\lambda^3x$, qui est vérifiée pour les racines calculées. Toute la liberté est donc dans le seul coefficient $x$ :
$$
\begin{aligned}
E_1(G)&=\operatorname{Vect}\big((1,1,1)\big),\\
E_{-2}(G)&=\operatorname{Vect}\big((1,-2,4)\big).
\end{aligned}
$$

### Q17
> [!INDICATION]
> Pour triangulariser, regarder la factorisation du polynôme caractéristique sur le corps demandé. Pour diagonaliser, compter les vecteurs indépendants disponibles dans les espaces propres.

#### Solution

Le critère de trigonalisation sur $\mathbb R$ s’applique car $\chi_G$ y est scindé en facteurs du premier degré : **$G$ est trigonalisable**. Pour la diagonalisation, il faudrait une base de trois vecteurs propres. Les deux sous-espaces trouvés en Q16 sont des droites distinctes, et leur somme n’a que deux dimensions. **$G$ n’est donc pas diagonalisable.**

> [!PIEGE]
> Une racine double n’empêche pas à elle seule la diagonalisation : $B$ en Q13 en est la preuve. Ici, c’est la dimension $1$ au lieu de $2$ pour l’espace propre de $1$ qui l’empêche.

### Q18
> [!INDICATION]
> Partir des descriptions paramétriques de Q16 et appliquer la condition sur la première composante.

#### Solution

Un vecteur de la droite propre de $-2$ est de la forme $(s,-2s,4s)$. Sa première composante impose $s=1$. De même un vecteur de la droite propre de $1$ s’écrit $(t,t,t)$ et il faut $t=1$. Les vecteurs sont donc uniques :
$$
\boxed{\begin{aligned}
u&=(1,-2,4),\\
v&=(1,1,1).
\end{aligned}}
$$

### Q19
> [!INDICATION]
> La première coordonnée étant fixée, écrire l’image par $g-\operatorname{Id}$ d’un vecteur à deux coordonnées inconnues.

#### Solution

Pour $w=(0,y,z)$, le produit par $G$ donne $g(w)=(y,z,3y)$. L’équation $g(w)-w=v$ se lit
$$(y,z-y,3y-z)=(1,1,1).$$
Il vient $y=1$ à la première composante, puis $z=2$ à la deuxième. La dernière vaut bien $3-2=1$. **$w=(0,1,2)$** est donc l’unique solution ayant sa première composante nulle.

> [!METHODE]
> Sans la condition de première composante, on pourrait ajouter à $w$ n’importe quel multiple de $v$, car $(g-\operatorname{Id})(v)=0$. La condition sélectionne un représentant.

### Q20
> [!INDICATION]
> Former la matrice dont les colonnes sont écrites dans la base canonique. Pour la matrice de $g$ dans la nouvelle base, écrire au contraire les images dans cette nouvelle base.

#### Solution

Avec les vecteurs de Q18 et Q19, la matrice de passage est
$$P_3=\begin{pmatrix}1&1&0\\-2&1&1\\4&1&2\end{pmatrix}.$$
Le développement suivant sa première ligne donne $\det P_3=(2-1)-(-4-4)=9$. On a donc bien une base. Pour les colonnes de la matrice de $g$ dans cette base, les relations utiles sont
$$
\begin{aligned}
g(u)&=-2u,\\
g(v)&=v,\\
g(w)&=v+w.
\end{aligned}
$$
On lit ainsi les colonnes $(-2,0,0)$, $(0,1,0)$ et $(0,1,1)$ de $T$. Autrement dit, $GP_3=P_3T$, ce qui donne **$G=P_3TP_3^{-1}$**.

### Q21
> [!INDICATION]
> Tester d’abord la forme proposée sur un vecteur propre de $T$. Si $M'$ commute avec $T$, où doit se trouver l’image de ce vecteur par $M'$ ?

> [!INDICATION]
> Pour déterminer la dernière colonne, exploiter la relation entre la deuxième et la troisième colonne de $T-I_3$, plutôt que de résoudre neuf équations à la fois.

#### Solution

Notons $e_1,e_2,e_3$ les vecteurs colonnes canoniques de $\mathbb R^3$, sur lesquels agit $T$. Si $Tx=\lambda x$ et si $M'$ commute avec $T$, alors $T(M'x)=\lambda M'x$. Ainsi, **chaque sous-espace propre doit être stable par $M'$**.

Les espaces propres de $T$ se lisent sur ses coefficients : celui de $-2$ est $\mathbb R e_1$, celui de $1$ est $\mathbb R e_2$. On doit donc avoir $M'e_1=a e_1$ et $M'e_2=b e_2$. En particulier, la deuxième colonne ne peut pas comporter de terme non nul suivant $e_3$.

Il reste à écrire $M'e_3=(x,y,z)^{\mathsf T}$. Puisque $(T-I_3)e_3=e_2$, la commutation impose
$$(T-I_3)M'e_3=M'e_2.$$
À gauche, les composantes sont $(-3x,z,0)$ ; à droite, ce sont $(0,b,0)$. Donc $x=0$, $z=b$, et $y$ est libre. Réciproquement, ces relations assurent la commutation sur chacun des trois vecteurs de base, donc sur tout l’espace. La réponse correcte est
$$M'\in C_T\quad\Longleftrightarrow\quad M'=\begin{pmatrix}a&0&0\\0&b&c\\0&0&b\end{pmatrix}\quad\text{pour des réels }a,b,c.$$

**L’énoncé du sujet autorise à tort un coefficient $d$ libre en position $(3,2)$.** Un contre-exemple à sa réciproque est $E_{32}$ : cette matrice envoie $e_2$ sur $e_3$, qui n’appartient pas à l’espace propre de $1$.

### Q22
> [!INDICATION]
> Écrire la matrice effectivement obtenue en Q21 comme combinaison de matrices fixes. Deux coefficients égaux sur la diagonale correspondent à un seul paramètre.

#### Solution

La décomposition est
$$M'=aE_{11}+b(E_{22}+E_{33})+cE_{23}.$$
Elle est unique par lecture des positions $(1,1)$, $(2,2)$ et $(2,3)$. Ainsi **$\mathcal B_T=(E_{11},E_{22}+E_{33},E_{23})$ est une base de $C_T$**. En la conjuguant par $P_3$ et $P_3^{-1}$, on obtient **la base $(P_3HP_3^{-1})_{H\in\mathcal B_T}$ de $C_G$**.

Une autre base particulièrement simple de $C_G$ est $(I_3,G,G^2)$. En effet, ces trois matrices commutent avec $G$, et leurs premières lignes sont les trois vecteurs canoniques successifs : une combinaison nulle a donc ses trois coefficients nuls. Cette famille libre est une base puisque la dimension trouvée par transport est $3$.

## I.C — Commutant d’une matrice d’ordre $n$ ayant $n$ valeurs propres distinctes

Le calcul de Q10 se généralise à toute taille. La nouveauté est de relier les entrées d’une matrice diagonale à des **valeurs prescrites d’un polynôme** : c’est ce qui permettra de revenir de $M$ à un polynôme en $A$.

## I.C.1) Diagonalisation et polynômes

### Q23
> [!INDICATION]
> Choisir un vecteur non nul dans chaque espace propre. Quel théorème assure que ces choix peuvent être faits indépendamment ?

#### Solution

Pour chaque $i$, soit $p_i\ne0$ tel que $Ap_i=\lambda_i p_i$. Une famille de vecteurs propres associés à des valeurs propres deux à deux distinctes est libre. Cette famille comporte $n$ vecteurs dans $\mathbb R^n$, donc c’est une base. En prenant pour $P_4$ la matrice de ces colonnes, on obtient une matrice inversible. La colonne $i$ de $AP_4$ est $\lambda_i p_i$, qui est aussi la colonne $i$ de $P_4D$. Il vient **$A=P_4DP_4^{-1}$**.

### Q24
> [!INDICATION]
> Commencer avec un monôme, sans oublier le monôme constant ; recombiner ensuite les résultats.

#### Solution

Le produit de matrices diagonales est diagonal et multiplie les coefficients de même indice. Pour $k\ge1$, la diagonale de $D^k$ est donc formée des $\lambda_i^k$. Pour $k=0$, c’est la diagonale de $I_n$. Dès lors, si $\Pi(X)=\sum_k a_kX^k$, aucun coefficient hors diagonale n’apparaît dans $\Pi(D)$, et le coefficient diagonal d’indice $i$ est $\sum_k a_k\lambda_i^k$. On a bien
$$\boxed{\Pi(D)=\operatorname{diag}\big(\Pi(\lambda_1),\ldots,\Pi(\lambda_n)\big).}$$

## I.C.2) Application d’évaluation

### Q25
> [!INDICATION]
> Vérifier la linéarité composante par composante. Dans le noyau, comparer le nombre minimal de racines distinctes au degré maximal autorisé.

#### Solution

Pour deux polynômes $R,S$ et des réels $s,t$, la valeur de $sR+tS$ en $\lambda_i$ est $sR(\lambda_i)+tS(\lambda_i)$. Cette égalité vaut à chacun des $n$ indices, donc $\Theta$ est linéaire.

Soit $R\in\ker\Theta$. Les $n$ nombres $\lambda_i$ sont alors des racines de $R$. Un polynôme **non nul** de degré au plus $n-1$ n’a pas autant de racines distinctes. Ainsi $R=0$ et **$\Theta$ est injective**.

### Q26
> [!INDICATION]
> Compter les coefficients d’un polynôme de degré au plus $n-1$. Que manque-t-il pour passer de l’injectivité à la bijectivité ?

#### Solution

L’espace de départ a pour base les monômes de degrés $0$ à $n-1$ : sa dimension vaut $n$. C’est aussi la dimension de l’espace d’arrivée. Entre ces deux espaces, l’injection linéaire de Q25 est nécessairement surjective. Pour le vecteur des valeurs imposées, la surjectivité donne **l’existence** de $Q$ et l’injectivité son **unicité**.

Pour construire effectivement ce polynôme, on peut prendre
$$Q(X)=\sum_{i=1}^n\mu_i\prod_{\substack{1\le j\le n\\j\ne i}}\frac{X-\lambda_j}{\lambda_i-\lambda_j}.$$
Les dénominateurs sont non nuls. Au point $\lambda_k$, seul le terme d’indice $k$ peut subsister et son produit vaut $1$. Cette formule donne bien le polynôme de degré au plus $n-1$ trouvé par l’argument de dimension.

> [!PIEGE]
> L’unicité dépend de la borne de degré. Sans cette borne, on pourrait ajouter à $Q$ tout multiple de $\prod_{j=1}^n(X-\lambda_j)$ sans changer ses valeurs aux points prescrits.

## I.C.3) Bases des commutants

### Q27
> [!INDICATION]
> Dans la formule d’un coefficient de produit, repérer quelle valeur de l’indice de sommation survit dans chaque cas.

#### Solution

Notons $m_{ij}=[M']_{i,j}$. Pour le produit $M'D$, l’élément $D_{kj}$ est nul sauf si $k=j$. Pour $DM'$, l’élément $D_{ik}$ est nul sauf si $k=i$. D’où les deux résultats
$$
\begin{aligned}
[M'D]_{i,j}&=m_{ij}\lambda_j,\\
[DM']_{i,j}&=\lambda_i m_{ij}.
\end{aligned}
$$
L’indice qui porte la valeur propre est celui de la **colonne** pour le premier produit, celui de la **ligne** pour le second.

### Q28
> [!INDICATION]
> Séparer les positions $i=j$ et $i\ne j$. À quel moment précis intervient l’hypothèse sur les valeurs propres ?

#### Solution

D’après Q27, les deux produits sont égaux si et seulement si $(\lambda_i-\lambda_j)m_{ij}=0$ à chaque position. Pour $i\ne j$, l’hypothèse de valeurs propres distinctes impose $m_{ij}=0$. Pour $i=j$, l’équation est vérifiée quelle que soit la valeur de $m_{ii}$. En prenant $\mu_i=m_{ii}$, on obtient la caractérisation voulue :
$$\boxed{C_D=\{\operatorname{diag}(\mu_1,\ldots,\mu_n):(\mu_1,\ldots,\mu_n)\in\mathbb R^n\}.}$$
La liberté des $\mu_i$ justifie aussi le sens réciproque.

### Q29
> [!INDICATION]
> La base cherchée dans les coordonnées propres est celle qui permet de lire directement chaque $\mu_i$. Comment la transporter ?

#### Solution

Toute matrice diagonale est la somme $\sum_i\mu_iE_{ii}$, de manière unique. Ainsi $(E_{11},\ldots,E_{nn})$ est une base de $C_D$. Le retour aux coordonnées initiales s’effectue par $H\mapsto P_4HP_4^{-1}$ et donne
$$\boxed{\mathcal B_A=(P_4E_{ii}P_4^{-1})_{1\le i\le n}.}$$

> [!METHODE]
> Chaque matrice de cette dernière base garde la composante suivant une seule droite propre et annule les composantes suivant les autres. C’est la signification, dans la base d’origine, d’une matrice $E_{ii}$ dans la base propre.

### Q30
> [!INDICATION]
> Compter les matrices de la famille précédente. Vérifier que le premier exemple remplit bien l’hypothèse de I.C.

#### Solution

Il y a exactement une matrice de base par indice $i$, donc **$\dim C_A=n$**. La matrice de Q9 avait trois valeurs propres distinctes pour un ordre égal à $3$. La formule s’applique et donne $3$, conformément à Q12. Ce n’est donc pas la valeur particulière des trois nombres $-1,0,1$ qui importait, mais le fait qu’ils soient distincts.

## I.C.4) Description polynomiale

### Q31
> [!INDICATION]
> Chercher d’abord quelles valeurs le polynôme inconnu doit prendre aux points $\lambda_i$. Réunir ensuite Q24 et Q26.

#### Solution

De $M\in C_A$, la Q5 déduit $M'=P_4^{-1}MP_4\in C_D$. D’après Q28, $M'$ est une diagonale, disons de coefficients $\mu_1,\ldots,\mu_n$. Pour que $Q(D)$ lui soit égal, il suffit, d’après Q24, d’imposer $Q(\lambda_i)=\mu_i$ pour tout $i$. C’est exactement le problème résolu en Q26 : il existe un tel polynôme de degré au plus $n-1$. Ainsi **$M'=Q(D)$**.

### Q32
> [!INDICATION]
> Utiliser une autre lettre pour l’exposant que pour la taille de la matrice. Dans le produit de deux facteurs consécutifs, repérer l’identité qui apparaît au milieu.

#### Solution

Pour l’exposant $k=0$, les deux membres valent $I_n$. Supposons $(P_4DP_4^{-1})^k=P_4D^kP_4^{-1}$. Alors
$$
\begin{aligned}
(P_4DP_4^{-1})^{k+1}
&=P_4D^k(P_4^{-1}P_4)DP_4^{-1}\\
&=P_4D^{k+1}P_4^{-1}.
\end{aligned}
$$
La formule sur les puissances est établie par récurrence. Pour un polynôme $\Pi(X)=\sum_k a_kX^k$, on peut donc écrire
$$
\begin{aligned}
\Pi(P_4DP_4^{-1})&=\sum_k a_kP_4D^kP_4^{-1}\\
&=P_4\left(\sum_k a_kD^k\right)P_4^{-1}\\
&=P_4\Pi(D)P_4^{-1}.
\end{aligned}
$$
Cet argument inclut le coefficient constant.

### Q33
> [!INDICATION]
> Revenir de $M'$ à $M$. Pour conclure à une égalité d’ensembles, identifier l’inclusion déjà démontrée au début du sujet.

#### Solution

De Q31, on tire $M=P_4Q(D)P_4^{-1}$. Par Q32 et la définition de $A$, le membre de droite est $Q(A)$. Tout élément du commutant est donc un polynôme en $A$, que l’on peut même choisir de degré inférieur à $n$. La Q4 donne l’inclusion inverse, y compris pour les polynômes de degré quelconque. Ainsi
$$\boxed{C_A=\{\Pi(A):\Pi\in\mathbb R[X]\}.}$$

**Complément.** La famille $(I_n,A,\ldots,A^{n-1})$ engendre donc $C_A$. Comme elle a $n$ éléments et que l’espace est de dimension $n$, c’en est une autre base. Celle-ci ne nécessite pas de connaître les vecteurs propres.

## I.D — Commutant d’une matrice diagonalisable ayant deux valeurs propres

Le calcul précédent éliminait toutes les positions hors diagonale. Il faut maintenant distinguer une position hors diagonale **à l’intérieur d’un bloc propre** d’une position qui relie deux espaces propres différents.

### Q34
> [!INDICATION]
> Découper la matrice inconnue selon les deux espaces propres. Comparer les multiplicateurs d’un même bloc rectangulaire dans les produits à gauche et à droite.

#### Solution

Écrivons $M'=\begin{pmatrix}H&K\\L&S\end{pmatrix}$, où $H$ et $S$ sont carrés, de tailles $n_1$ et $n_2$. Les produits sont
$$
\begin{aligned}
DM'&=\begin{pmatrix}\lambda_1H&\lambda_1K\\\lambda_2L&\lambda_2S\end{pmatrix},\\
M'D&=\begin{pmatrix}\lambda_1H&\lambda_2K\\\lambda_1L&\lambda_2S\end{pmatrix}.
\end{aligned}
$$
Les blocs diagonaux coïncident dans tous les cas. Pour les deux autres, l’égalité impose que $K$ et $L$ multipliés par $\lambda_1-\lambda_2$ soient nuls. Ce scalaire n’est pas nul, donc les deux blocs sont nuls. Réciproquement, ces deux annulations suffisent. **$M'$ est diagonale par blocs, avec deux blocs carrés entièrement libres.**

> [!PIEGE]
> « Diagonale par blocs » n’impose pas aux blocs eux-mêmes d’être diagonaux. Sur chaque espace propre, $A$ agit comme un scalaire : toute application linéaire de cet espace dans lui-même commute avec cette action.

### Q35
> [!INDICATION]
> Compter les coefficients libres dans chaque bloc, puis utiliser l’invariance de la dimension par changement de base.

#### Solution

Un bloc d’ordre $n_i$ possède $n_i^2$ coefficients indépendants. Plus précisément, la lecture du couple $(H,S)$ est un isomorphisme de $C_D$ sur le produit des deux espaces de matrices carrées. La conjugaison par $P_5$ donne alors
$$\boxed{\dim C_A=n_1^2+n_2^2.}$$
Dans le deuxième exemple, la valeur $3$ a un plan propre et la valeur $9$ une droite propre. Le calcul donne $4+1=5$, la dimension obtenue en Q15.

**Comparaison avec I.C.** Un polynôme en $D$ est scalaire sur chacun des deux blocs. Dès qu’un bloc est de taille au moins $2$, une matrice non scalaire sur ce bloc peut donc commuter avec $D$ sans être un polynôme en $D$.

## Partie II — Suites récurrentes linéaires d’ordre 3

Une récurrence d’ordre $3$ fait évoluer un triplet de termes. On exploite d’abord la matrice d’évolution ; ensuite, on traite les triplets initiaux comme les coordonnées des suites dans un espace de dimension finie.

## II.A — Étude du cas particulier $a=0$

### Q36
> [!INDICATION]
> Écrire les trois composantes du prochain triplet dans l’ordre, en utilisant la récurrence pour la dernière seulement.

#### Solution

Le triplet suivant commence par $u_{n+1}$ et $u_{n+2}$, déjà présents dans $U_n$. Sa dernière composante est $-2u_n+3u_{n+1}$. Cela donne
$$U_{n+1}=\begin{pmatrix}0&1&0\\0&0&1\\-2&3&0\end{pmatrix}U_n.$$
Il s’agit de la matrice $G$ de I.B.3. Au rang $0$, $U_0=G^0U_0$. Si $U_n=G^nU_0$, la multiplication par $G$ donne le résultat au rang suivant. Ainsi **$U_n=G^nU_0$ pour tout $n\ge0$.**

### Q37
> [!INDICATION]
> Utiliser les deux blocs diagonaux de $T$. Dans le bloc d’ordre $2$, isoler la partie qui reste quand on retranche l’identité.

> [!INDICATION]
> Examiner le carré de cette partie avant d’entreprendre un développement par le binôme.

#### Solution

Le bloc d’ordre $1$ donne immédiatement $(-2)^n$. Le bloc d’ordre $2$ s’écrit $I_2+N$, avec
$$N=\begin{pmatrix}0&1\\0&0\end{pmatrix}.$$
Comme $N^2=0$, tous les termes du binôme contenant au moins deux facteurs $N$ disparaissent. L’identité commute avec $N$, de sorte que le binôme est applicable et donne $(I_2+N)^n=I_2+nN$. On obtient
$$T^n=\begin{pmatrix}(-2)^n&0&0\\0&1&n\\0&0&1\end{pmatrix}.$$
Au rang $0$, le coefficient hors diagonale est nul et la formule redonne bien $I_3$.

### Q38
> [!INDICATION]
> Séparer dans $T^n$ les coefficients selon leur dépendance en $n$. Les matrices de passage et le vecteur initial, eux, sont fixes.

> [!INDICATION]
> Pour obtenir $u_n$, seule une ligne du produit matriciel final est utile.

#### Solution

Avec les matrices élémentaires d’ordre $3$, la séparation est
$$T^n=(-2)^nE_{11}+nE_{23}+(E_{22}+E_{33}).$$
Passer de $T^n$ à $U_n$ consiste à multiplier à gauche par $P_3$ et à droite par la colonne fixe $P_3^{-1}U_0$ : en effet, les facteurs intermédiaires $P_3^{-1}P_3$ se simplifient dans $G^n$. Chacune des trois dépendances en $n$ est donc multipliée par un vecteur constant.

Plus explicitement, posons $P_3^{-1}U_0=(s,t,h)^{\mathsf T}$. On a
$$T^n\begin{pmatrix}s\\t\\h\end{pmatrix}
=\begin{pmatrix}s(-2)^n\\t+nh\\h\end{pmatrix}.$$
La première ligne de $P_3$ additionne les deux premières composantes. Ainsi
$$\boxed{u_n=s(-2)^n+t+nh.}$$

**Pour retrouver les coefficients**, on peut se dispenser du calcul de $P_3^{-1}$. La différence $u_2-2u_1+u_0$ élimine les termes constants et linéaires en $n$ ; elle vaut $9s$. Ensuite $t=u_0-s$ et $h=u_1-u_0+3s$.

### Q39
> [!INDICATION]
> La récurrence est linéaire homogène. Combien de vérifications individuelles suffisent pour traiter tous les choix de coefficients ?

#### Solution

Pour la suite géométrique, le membre de droite vaut
$$
\begin{aligned}
3(-2)^{n+1}-2(-2)^n&=(-6-2)(-2)^n\\
&=(-2)^{n+3}.
\end{aligned}
$$
Pour la suite de terme général $n$, il vaut $3(n+1)-2n=n+3$. Pour la constante $1$, il vaut $3-2=1$. Chacune des trois suites satisfait bien (II.1). Comme les solutions forment un sous-espace, **toutes leurs combinaisons linéaires sont solutions**.

Avec Q38, on a donc les deux sens : toute solution a la forme trouvée, et tout choix des trois coefficients fournit une solution.

## II.B — Étude du cas général

### Q40
> [!INDICATION]
> Distinguer le rôle des conditions initiales dans l’unicité de la suite et dans sa construction. A-t-on besoin de remonter la récurrence ?

#### Solution

L’application $\varphi$ est linéaire : les trois premiers termes d’une combinaison de suites sont les combinaisons correspondantes de leurs premiers termes.

- **Injectivité.** Si les trois premiers termes sont nuls, le calcul du quatrième donne $0$, puis tous les suivants sont nuls, de proche en proche. Le noyau est réduit à la suite nulle.
- **Surjectivité.** Pour tout triplet $(b_0,b_1,b_2)$, on pose $u_0=b_0$, $u_1=b_1$, $u_2=b_2$, puis on définit successivement les autres termes par la formule de récurrence. Par construction la suite obtenue appartient à $F$ et a le triplet imposé pour image.

Ainsi **$\varphi$ est un isomorphisme de $F$ sur $\mathbb R^3$**, et $\boxed{\dim F=3}$.

> [!METHODE]
> Même si le coefficient de $u_n$ s’annule, on sait encore calculer $u_{n+3}$ à partir des valeurs antérieures. L’argument de dimension n’exige donc aucune exception sur $a$.

### Q41
> [!INDICATION]
> Transporter la question de base dans l’espace d’arrivée de $\varphi$. Que représentent les trois colonnes du déterminant proposé ?

#### Solution

Par Q40, trois suites de $F$ forment une base si et seulement si leurs images forment une base de $\mathbb R^3$. Les coordonnées de ces images dans la base canonique sont respectivement les triplets initiaux des suites $u,v,w$. La matrice de ces trois colonnes est inversible exactement lorsque
$$\det\begin{pmatrix}u_0&v_0&w_0\\u_1&v_1&w_1\\u_2&v_2&w_2\end{pmatrix}\ne0.$$
C’est **le critère nécessaire et suffisant**.

> [!PIEGE]
> Le déterminant traite l’indépendance. Lorsqu’on propose trois suites comme base de $F$, il faut aussi avoir vérifié qu’elles satisfont la récurrence.

### Q42
> [!INDICATION]
> Substituer le terme géométrique dans la récurrence, puis factoriser la puissance de plus petit exposant.

#### Solution

En portant tous les termes à gauche, une suite de terme général $x^n$ fait apparaître
$$
\begin{aligned}
&x^{n+3}-ax^{n+2}-(a+3)x^{n+1}+2(a+1)x^n\\
&\hspace{1em}=x^n\big(x^3-ax^2-(a+3)x+2(a+1)\big).
\end{aligned}
$$
Le facteur $x^n$ est non nul sous l’hypothèse $x\ne0$. La récurrence est donc satisfaite pour tout $n$ si et seulement si le second facteur est nul, soit **$C(x)=0$**. La question de la raison $0$, qui n’est pas couverte par cette division, se présentera en Q44.

### Q43
> [!INDICATION]
> Évaluer en $1$ puis diviser par le facteur correspondant. Dans le quotient, chercher une racine entière qui ne dépende pas de $a$.

#### Solution

La substitution donne $C(1)=1-a-(a+3)+2(a+1)=0$. En divisant par $X-1$, il reste
$$X^2+(1-a)X-2(a+1).$$
En $-2$, ce quotient vaut $4-2(1-a)-2(a+1)=0$. Son autre facteur est donc du premier degré ; l’identification du coefficient de $X$ donne la factorisation complète :
$$\boxed{C(X)=(X-1)(X+2)(X-a-1).}$$
Les trois facteurs sont réels de degré un, donc **toutes les racines sont réelles**. La formule permet en outre de voir quand deux racines se confondent, sans discussion du signe d’un discriminant.

### Q44
> [!INDICATION]
> Comparer deux à deux les racines obtenues. Vérifier aussi si l’une d’elles peut échapper à l’hypothèse de Q42.

> [!INDICATION]
> Pour le test de Q41, soustraire la colonne de la suite constante aux deux autres. Factoriser les différences dans le déterminant d’ordre $2$ restant.

#### Solution

Prenons $r_1=-2$ et $r_2=a+1$. L’égalité $r_2=1$ correspond à $a=0$ ; l’égalité $r_2=r_1$ correspond à $a=-3$. Ces deux valeurs étant exclues, les racines sont distinctes. Pour toute racine non nulle, Q42 garantit que la suite géométrique associée appartient à $F$.

**Cas à ne pas perdre : $a=-1$.** La racine $r_2$ est alors nulle. On définit la suite géométrique de terme initial $1$ et de raison $0$ par $(1,0,0,\ldots)$, ce qui fixe le terme de rang $0$ dans l’écriture $r_2^n$. La récurrence devient $u_{n+3}=-u_{n+2}+2u_{n+1}$. Tous les indices qui y interviennent sont au moins $1$, donc cette suite la vérifie aussi.

Pour l’indépendance, les différences de colonnes suggérées donnent
$$
\begin{aligned}
\det\begin{pmatrix}1&1&1\\1&r_1&r_2\\1&r_1^2&r_2^2\end{pmatrix}
&=\det\begin{pmatrix}r_1-1&r_2-1\\r_1^2-1&r_2^2-1\end{pmatrix}\\
&=(r_1-1)(r_2-1)(r_2-r_1)\\
&=-3a(a+3).
\end{aligned}
$$
Ce nombre n’est pas nul, y compris pour $a=-1$. Par Q41, **les trois suites de termes généraux $1,(-2)^n,(a+1)^n$ forment une base de $F$** avec la convention précisée au rang $0$.

### Q45
> [!INDICATION]
> Spécialiser la factorisation, plutôt que de recommencer le calcul des racines du polynôme développé.

#### Solution

Pour $a=-3$, le facteur $X-a-1$ devient $X+2$, déjà présent une première fois. Il reste un unique facteur $X-1$. L’équation caractéristique s’écrit donc $(x+2)^2(x-1)=0$ et l’on a
$$
\boxed{\begin{aligned}
r_0&=-2\ \text{de multiplicité }2,\\
r_1&=1\ \text{de multiplicité }1.
\end{aligned}}
$$
On ne dispose ici que de deux suites géométriques distinctes alors que $F$ est de dimension $3$.

### Q46
> [!INDICATION]
> En remplaçant $v_{n+k}$ par son expression, séparer dans $n+k$ ce qui est commun aux quatre termes et ce qui dépend du décalage $k$.

> [!INDICATION]
> Autre voie : quelle opération sur le monôme $x^m$ fait apparaître le coefficient $m$ sans changer l’exposant final ?

#### Solution

On peut faire apparaître la dérivée sans la deviner dans un développement. Avant de choisir une racine, considérons l’identité polynomiale
$$R_n(x)=x^{n+3}-ax^{n+2}-(a+3)x^{n+1}+2(a+1)x^n=x^n C(x).$$
L’opération « dériver par rapport à $x$, puis multiplier par $x$ » transforme $x^{n+k}$ en $(n+k)x^{n+k}$, c’est-à-dire en $v_{n+k}$ après évaluation en $x$. Le membre de gauche demandé est donc $xR_n'(x)$. Pour $x\ne0$, la dérivation du produit donne
$$
\begin{aligned}
xR_n'(x)&=x\big(nx^{n-1}C(x)+x^nC'(x)\big)\\
&=x^n\big(nC(x)+xC'(x)\big).
\end{aligned}
$$
C’est l’identité cherchée pour tout $n\ge0$.

> [!PIEGE]
> On a dérivé une **identité de polynômes**, pas l’équation $C(x)=0$ en un point. Pour une racine simple, $C(x)$ s’annule au point choisi mais $C'(x)$ ne s’y annule pas.

### Q47
> [!INDICATION]
> Quelle information supplémentaire la multiplicité deux fournit-elle sur la dérivée ? Après avoir vérifié la récurrence, utiliser les trois premiers termes.

#### Solution

Pour la racine double $r_0=-2$, le polynôme et sa dérivée s’annulent tous deux. Le dernier membre de Q46 est donc nul pour tout $n$ en $x=r_0$. Cela prouve que **la suite $n(-2)^n$ appartient à $F$**.

Prenons dans l’ordre les suites de termes généraux $1$, $(-2)^n$ et $n(-2)^n$. Les deux premières sont solutions par Q42. La matrice des conditions initiales est
$$\begin{pmatrix}1&1&0\\1&-2&-2\\1&4&8\end{pmatrix}.$$
En soustrayant la première ligne à chacune des deux suivantes, le déterminant se ramène à $(-3)\times8-(-2)\times3=-18$. Il n’est pas nul. Par Q41, **cette famille de trois suites est une base de $F$**.

### Q48
> [!INDICATION]
> Identifier le paramètre de cette récurrence et choisir la base correspondante. Les données initiales déterminent les coefficients, pas les racines.

> [!INDICATION]
> Écrire les trois équations aux rangs $0,1,2$ puis éliminer le coefficient de la suite constante.

#### Solution

Les coefficients $-3,0,4$ de la récurrence correspondent à $a=-3$. Grâce à Q47, on sait avant tout calcul que la solution s’écrit
$$u_n=A+(B+Dn)(-2)^n.$$
Les trois valeurs initiales imposent
$$
\begin{aligned}
A+B&=1,\\
A-2B-2D&=0,\\
A+4B+8D&=1.
\end{aligned}
$$
La première donne $A=1-B$. Les deux autres deviennent $3B+2D=1$ et $3B+8D=0$. Par différence, $6D=-1$ ; on en tire $B=4/9$ puis $A=5/9$. La réponse est donc
$$\boxed{u_n=\frac59+\left(\frac49-\frac n6\right)(-2)^n.}$$
La formule satisfait la récurrence par construction, et Q40 assure l’unicité. Comme contrôle de signe, le terme suivant doit valoir $-3u_2+4u_0=1$, ce que donne aussi la formule au rang $3$.

## Bilan

- **Pour calculer un commutant**, réduire la matrice si possible, résoudre l’équation dans cette base puis transporter la base du commutant dans le bon sens. Pour une diagonale, le test $(\lambda_i-\lambda_j)m_{ij}=0$ décide à lui seul quelles positions sont libres.
- **Pour reconnaître un polynôme en $A$**, regarder son action sur les espaces propres. À spectre simple, il suffit de prescrire une valeur par droite propre et d’interpoler. Avec un plan propre, une action arbitraire dans ce plan n’est plus nécessairement scalaire.
- **Pour résoudre une récurrence**, séparer l’appartenance des suites proposées à l’espace des solutions, leur indépendance et enfin le calcul des coefficients initiaux. Les trois questions font intervenir respectivement la substitution, un déterminant et un système linéaire.
- **Lien entre les parties :** le coefficient $n$ dans la puissance du bloc de Q37 et l’apparition de $nr^n$ pour une racine double décrivent le même besoin : lorsque deux racines coïncident, répéter la même suite géométrique ne donne pas une nouvelle direction indépendante.
