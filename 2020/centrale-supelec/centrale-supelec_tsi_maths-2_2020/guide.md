# Centrale-Supélec TSI — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve comporte **44 questions en 4 heures**, calculatrice autorisée. Les deux problèmes sont indépendants, mais ils ont une idée commune : choisir une base dans laquelle les coefficients d’un vecteur ou d’un polynôme se lisent facilement.

- **Décompositions de matrices (Q1 à Q12).** Un calcul de Gram-Schmidt fournit les deux facteurs de $P=QR$. Il faut ensuite comprendre ce que représentent leurs colonnes pour démontrer l’existence, l’unicité, puis une trigonalisation dans une base orthonormée.
- **Calcul approché d’intégrales par quadrature (Q13 à Q44).** L’interpolation de Lagrange fixe les poids de la quadrature. Le théorème de Rolle donne un contrôle de l’erreur ; une récurrence, des identités trigonométriques et la formule de Stirling permettent finalement de comparer les nœuds équidistants aux racines de Tchebychev.

**Organisation possible :** consacrer 1 h au problème I, 1 h 20 à la construction et à l’erreur de quadrature, 1 h 25 à la comparaison des nœuds, et garder 15 min pour la relecture. Q10 et Q25–Q27 demandent de bien choisir l’objet auquel appliquer un résultat antérieur. En cas de blocage, les aires de Q18–Q19 et les questions de trigonométrie Q33–Q37 peuvent se traiter séparément. Pour Q41, la méthode de lecture est donnée ; les tracés eux-mêmes ne sont pas reproduits dans l’extrait.

## Partie I — Décompositions de matrices

Dans la première partie, une matrice sera décrite par ses **colonnes**. Il faut distinguer les vecteurs géométriques, qui ne changent pas, et les colonnes de coordonnées, qui dépendent de la base.

### I.A – Un exemple introductif

### Q1
> [!INDICATION]
> Chercher un seul calcul qui teste l’indépendance des trois colonnes. Dans le développement suivant la première ligne, observer le mineur du coefficient central.

#### Solution

La matrice étudiée est
$$
P=\begin{pmatrix}1&-3&4\\2&0&-1\\-2&3&1\end{pmatrix}.
$$
Les mineurs de la première ligne ont pour valeurs $3$, $0$ et $6$, respectivement. En tenant compte des signes des cofacteurs,
$$
\begin{aligned}
\det P&=1\cdot3-(-3)\cdot0+4\cdot6\\
&=27.
\end{aligned}
$$
Le déterminant étant non nul, $P$ est inversible. Une relation linéaire entre ses colonnes s’écrirait $Px=0$, avec pour composantes de $x$ les coefficients de la relation. Le noyau de $P$ étant nul, ces trois colonnes sont libres. **Elles forment donc une base de $\mathbb R^3$.**

### Q2
> [!INDICATION]
> Garder les colonnes dans l’ordre de l’énoncé. À chaque étape, retirer au nouveau vecteur sa projection sur les directions déjà construites.

> [!INDICATION]
> Pour la troisième colonne, calculer séparément ses produits scalaires avec les deux premiers vecteurs unitaires : il peut ne pas être nécessaire de soustraire deux termes non nuls.

#### Solution

Le premier vecteur s’obtient par normalisation : le carré de la norme de $c_1$ vaut $1+4+4$, d’où $u_1=(1,2,-2)/3$.

Pour $c_2=(-3,0,3)$, le produit scalaire avec $u_1$ vaut $(-3-6)/3$, soit $-3$. On soustrait la projection **avec son signe** :
$$
\begin{aligned}
v_2&=c_2-\langle u_1\mid c_2\rangle u_1\\
&=c_2+3u_1\\
&=(-2,2,1).
\end{aligned}
$$
Sa norme vaut $3$. On prend $u_2=(-2,2,1)/3$.

Pour $c_3=(4,-1,1)$, le numérateur du produit scalaire avec $u_1$ vaut $4-2-2$, donc ce produit est nul. Avec $u_2$, le produit vaut $(-8-2+1)/3$, soit $-3$. Il reste donc
$$
\begin{aligned}
v_3&=c_3+3u_2\\
&=(2,1,2).
\end{aligned}
$$
Après division par sa norme, encore égale à $3$, la **base orthonormée $\mathcal B_2$** est
$$
\mathcal B_2=\left(\tfrac13(1,2,-2),\ \tfrac13(-2,2,1),\ \tfrac13(2,1,2)\right).
$$

> [!METHODE]
> Conserver au brouillon les coefficients de projection et les normes des vecteurs avant normalisation. Ils serviront à exprimer les anciennes colonnes dans la nouvelle base, sans aucun nouveau produit matriciel.

### Q3
> [!INDICATION]
> Écrire les vecteurs de la nouvelle base en colonnes. Quel produit scalaire lit-on à la position $(i,j)$ du produit de la transposée par la matrice ?

#### Solution

Par convention, la matrice de passage de $\mathcal B$ à $\mathcal B_2$ a pour colonnes les vecteurs de $\mathcal B_2$ exprimés dans $\mathcal B$. C’est donc
$$
Q=\frac13\begin{pmatrix}1&-2&2\\2&2&1\\-2&1&2\end{pmatrix}.
$$
La multiplication matricielle donne $(Q^\top Q)_{ij}=\langle u_i\mid u_j\rangle$. L’orthonormalité de Q2 assure alors $Q^\top Q=I_3$. Puisque $Q$ est carrée, son inverse à gauche est son inverse :
$$\boxed{Q^{-1}=Q^\top}$$

> [!PIEGE]
> L’expression « passage de $\mathcal B$ à $\mathcal B_2$ » désigne la matrice des **nouveaux vecteurs dans l’ancienne base**. Elle transforme donc les coordonnées d’un vecteur selon $[v]_{\mathcal B}=Q[v]_{\mathcal B_2}$, et non dans l’autre sens.

### Q4
> [!INDICATION]
> Cette fois, quels sont les vecteurs de la base d’arrivée ? Pour les exprimer dans la base de départ, relire à l’envers les soustractions effectuées en Q2.

#### Solution

La première colonne de $R$ contient les coordonnées de $c_1$ dans $\mathcal B_2$. Comme $c_1=3u_1$, seule sa première composante est non nulle.

Pour les colonnes suivantes, les résidus $v_2$ et $v_3$ valent $3u_2$ et $3u_3$. Les identités de Q2 se réécrivent donc
$$
\begin{aligned}
c_2&=-3u_1+3u_2,\\
c_3&=-3u_2+3u_3.
\end{aligned}
$$
En rangeant les coefficients **en colonnes**, il vient
$$
R=\begin{pmatrix}3&-3&0\\0&3&-3\\0&0&3\end{pmatrix}.
$$
L’absence de $u_3$ dans la décomposition de $c_2$ explique le zéro en position $(3,2)$ ; la construction progressive explique de même toute la partie nulle sous la diagonale.

### Q5
> [!INDICATION]
> Partir des coordonnées d’un vecteur dans $\mathcal B_1$ et les convertir en coordonnées canoniques en passant par $\mathcal B_2$. Dans quel ordre les matrices agissent-elles ?

#### Solution

Pour tout vecteur $v$, la matrice $R$ donne $[v]_{\mathcal B_2}=R[v]_{\mathcal B_1}$. Il reste à appliquer $Q$ pour obtenir les coordonnées canoniques :
$$
\begin{aligned}
[v]_{\mathcal B}&=Q[v]_{\mathcal B_2}\\
&=QR[v]_{\mathcal B_1}.
\end{aligned}
$$
Or la matrice qui convertit directement les coordonnées dans $\mathcal B_1$ en coordonnées canoniques est $P$, puisque ses colonnes sont les $c_j$. Ainsi
$$\boxed{P=QR}$$

### I.B – Cas général : décomposition $QR$

Il ne s’agit plus de calculer les produits scalaires, mais de comprendre **où ils se placent**. La positivité de la diagonale, qui vient des normalisations, interviendra dans la preuve d’unicité.

### Q6
> [!INDICATION]
> Appliquer le procédé de Q2 aux colonnes $p_1,\ldots,p_n$ de $P$. Pourquoi aucun vecteur à normaliser ne peut-il être nul ?

> [!INDICATION]
> À l’étape $j$, écrire $p_j$ comme la somme de sa projection sur l’espace précédent et du vecteur qui reste à normaliser. Lire les coefficients de cette égalité.

#### Solution

À l’étape $j$, si $u_1,\ldots,u_{j-1}$ ont été construits, posons
$$
v_j=p_j-\sum_{i=1}^{j-1}\langle u_i\mid p_j\rangle u_i.
$$
Pour $j=1$, la somme est vide. À chaque étape, les vecteurs unitaires précédents engendrent le même espace que les colonnes précédentes : en effet, soustraire une combinaison des vecteurs déjà construits puis normaliser ne change pas l’espace engendré lorsqu’on ajoute la nouvelle direction. Si $v_j$ était nul, $p_j$ serait dans l’espace des $j-1$ premières colonnes, contrairement à l’inversibilité de $P$.

On peut donc poser $u_j=v_j/\|v_j\|$. Le résidu $v_j$ est orthogonal aux $u_i$ précédents par la formule de projection. Après les $n$ étapes, la matrice $Q$ de colonnes $u_1,\ldots,u_n$ est orthogonale.

Revenons à la colonne $p_j$ :
$$
p_j=\sum_{i=1}^{j-1}\langle u_i\mid p_j\rangle u_i+\|v_j\|u_j.
$$
La colonne de coordonnées correspondante a pour composantes
$$
r_{ij}=\begin{cases}
\langle u_i\mid p_j\rangle & \text{si }i<j,\\
\|v_j\| & \text{si }i=j,\\
0 & \text{si }i>j.
\end{cases}
$$
En juxtaposant ces colonnes, on obtient **$R$ triangulaire supérieure, de diagonale strictement positive**. Chacune des égalités vectorielles précédentes est l’égalité de deux colonnes de $P$ et $QR$. Elles établissent $P=QR$.

### Q7
> [!INDICATION]
> Isoler le facteur triangulaire en utilisant l’orthogonalité. Dans le nouveau système, par quelle ligne peut-on commencer sans connaître d’autre inconnue ?

#### Solution

Le système initial s’écrit $QRx=b$. La multiplication par $Q^\top$ est réversible et élimine le facteur $Q$. On calcule donc d’abord $y=Q^\top b$, puis on résout $Rx=y$.

La dernière ligne se réduit à $r_{nn}x_n=y_n$. La ligne précédente ne fait intervenir que $x_{n-1}$ et l’inconnue $x_n$ désormais connue. De proche en proche, la formule est
$$
x_i=\frac{y_i-\sum_{j=i+1}^n r_{ij}x_j}{r_{ii}}
$$
pour $i=n,n-1,\ldots,1$. Les divisions sont licites par la propriété de la diagonale. **Une multiplication matrice-vecteur et une remontée suffisent une fois $Q$ et $R$ connus.**

> [!METHODE]
> Si plusieurs seconds membres sont proposés pour une même matrice, garder les facteurs $Q$ et $R$. Seules la transformation du second membre et la remontée sont à répéter.

### Q8
> [!INDICATION]
> Distinguer les trois contraintes : les zéros imposés par la forme triangulaire, les zéros imposés par l’orthogonalité aux colonnes précédentes et le signe imposé par la diagonale.

#### Solution

Notons $C_j$ la colonne $j$ de $M$. Par triangularité, $C_1=m_{11}e_1$. La norme unité de $C_1$ donne $|m_{11}|=1$, et la positivité impose $m_{11}=1$.

Supposons maintenant $C_i=e_i$ pour $1\le i<j$. Puisque $C_j$ est orthogonale à chacun de ces $C_i$, sa composante $i$ est nulle pour chaque $i<j$. Ses composantes d’indice $i>j$ étaient déjà nulles par triangularité. Par conséquent $C_j=m_{jj}e_j$ ; comme pour la première colonne, sa norme et le signe diagonal imposent $C_j=e_j$. Ceci achève la récurrence :
$$\boxed{M=I_n}$$

> [!PIEGE]
> Sans la stricte positivité, la norme unité ne permettrait pas de choisir entre $e_j$ et $-e_j$. Les matrices diagonales de signes montrent que cette hypothèse n’est pas accessoire.

### Q9
> [!INDICATION]
> Regrouper les facteurs orthogonaux d’un côté de l’égalité et les facteurs triangulaires de l’autre, sans permuter les facteurs. Quelle question s’applique à la matrice commune ?

#### Solution

Multiplions $Q_1R_1=Q_2R_2$ à gauche par $Q_2^\top$ et à droite par $R_1^{-1}$ ; ce dernier inverse existe car la diagonale de $R_1$ ne s’annule pas. On obtient
$$
Q_2^\top Q_1=R_2R_1^{-1}.
$$
Le membre de gauche est un produit de matrices orthogonales, donc orthogonal. Le membre de droite est triangulaire supérieur. Sur la diagonale d’un produit triangulaire, les coefficients diagonaux se multiplient ; en particulier, ceux de $R_1^{-1}$ sont les inverses de ceux de $R_1$. Les coefficients diagonaux du membre de droite sont donc tous positifs.

Q8 impose à la matrice commune d’être $I_n$. L’égalité à gauche redonne $Q_1=Q_2$, celle à droite $R_1=R_2$. **La décomposition obtenue en Q6 est unique.**

### I.C – Décomposition d’une matrice dont le polynôme caractéristique est scindé sur $\mathbb R$

### Q10
> [!INDICATION]
> Que garantit le caractère scindé du polynôme caractéristique, même en présence de valeurs propres multiples ?

> [!INDICATION]
> Dans l’écriture par similitude ainsi obtenue, une matrice est nécessairement inversible, même si $A$ ne l’est pas. Appliquer Q6 à cette matrice.

#### Solution

Le critère de trigonalisation donne une matrice inversible $S$ et une matrice triangulaire supérieure réelle $U$ telles que $A=SUS^{-1}$. Rappelons pourquoi le caractère scindé suffit : on choisit un vecteur propre réel et on le complète en une base. Dans cette base, la matrice a la forme
$$
\begin{pmatrix}\lambda&L\\0&B\end{pmatrix}.
$$
Le polynôme caractéristique est le produit de $X-\lambda$ par celui de $B$. Ce dernier est encore scindé, de sorte que l’on peut trigonaliser le bloc $B$ par récurrence sur la dimension, la dimension $1$ étant immédiate.

On décompose maintenant la matrice de changement de base : $S=QR$. En substituant et en tenant compte de l’ordre des facteurs dans l’inverse, il vient
$$
\begin{aligned}
A&=(QR)U(R^{-1}Q^\top)\\
&=Q(RUR^{-1})Q^\top.
\end{aligned}
$$
Le produit $RUR^{-1}$ est triangulaire supérieur, ses trois facteurs l’étant. Il suffit donc de prendre **$T=RUR^{-1}$** : les colonnes de $Q$ constituent une base orthonormée dans laquelle $A$ est triangulaire supérieure.

> [!PIEGE]
> Ce n’est pas $A$ que l’on factorise par Q6. D’une part $A$ peut être singulière, d’autre part une factorisation $A=QR$ n’est pas une relation de similitude.

### Q11
> [!INDICATION]
> Partir d’une matrice déjà triangulaire. Pour garantir sa diagonalisabilité sans calcul de vecteurs propres, agir sur ses coefficients diagonaux.

#### Solution

Prenons pour $T$ la matrice
$$
T=\begin{pmatrix}1&1&0\\0&2&0\\0&0&3\end{pmatrix}.
$$
Comme elle est triangulaire, ses valeurs propres sont $1,2,3$. Elles sont distinctes : en dimension $3$, des vecteurs propres associés constituent une base, donc $T$ est diagonalisable.

En posant $A=T$ et $Q=I_3$, on a la décomposition demandée. **Le coefficient en position $(1,2)$ rend $T$ non diagonale**, sans modifier ni sa diagonale positive ni ses valeurs propres.

> [!METHODE]
> « Diagonalisable » signifie qu’il existe une base qui diagonalise, et non que toutes les bases qui trigonalisent doivent diagonaliser. Ici, la base canonique suffit pour la décomposition demandée.

### Q12
> [!INDICATION]
> Pour construire un exemple, on peut choisir la diagonale et la base orthonormée avant de calculer la matrice dans la base canonique.

#### Solution

Choisissons $T=\operatorname{diag}(3,1,2)$. Comme colonnes de $Q$, prenons les vecteurs unitaires portés par $(1,1,0)$ et $(1,-1,0)$, puis le troisième vecteur canonique. Ils sont deux à deux orthogonaux, d’où la matrice orthogonale
$$
Q=\frac1{\sqrt2}\begin{pmatrix}1&1&0\\1&-1&0\\0&0&\sqrt2\end{pmatrix}.
$$
La matrice définie par $A=QTQ^\top$ vaut
$$
A=\begin{pmatrix}2&1&0\\1&2&0\\0&0&2\end{pmatrix}.
$$
L’égalité $Q^{-1}AQ=T$ vérifie directement que **$A$ est diagonalisable, ici dans une base orthonormée et avec des valeurs propres positives**. Le choix plus simple $Q=I_3$ avec $A=T$ aurait également convenu.

## Partie II — Calcul approché d’intégrales par quadrature

Les nœuds sont d’abord fixés et les poids inconnus. Une fois les poids déterminés, on ne modifiera plus leur règle de calcul : c’est le déplacement des **nœuds** qui permettra d’améliorer l’estimation de l’erreur.

### II.A – Méthode de quadrature

**II.A.1) Détermination des poids $(\omega_i)$**

### Q13
> [!INDICATION]
> Avant de remplacer $X$ par $r_j$, vérifier que les fractions sont définies. Repérer ensuite si le facteur d’indice $j$ est présent ou absent du produit.

#### Solution

Les nœuds sont distincts, donc $r_i-r_k\ne0$ pour $k\ne i$. Au point $r_i$, chaque quotient dans le produit définissant $A_i$ a le même numérateur que son dénominateur. Le produit vaut $1$. Pour $j\ne i$, le facteur de numérateur $X-r_j$ est présent et s’annule en $r_j$. Ainsi
$$\boxed{A_i(r_j)=\delta_{i,j}}$$
Lorsque $n=0$, il n’y a qu’un seul polynôme, $A_0$, et sa définition par produit vide donne bien la constante $1$.

### Q14
> [!INDICATION]
> Au lieu de développer les polynômes dans la base des monômes, évaluer une relation linéaire aux bons points.

> [!INDICATION]
> Une fois la liberté prouvée, utiliser la dimension. Reprendre ensuite les mêmes évaluations avec un polynôme $P$ au lieu du polynôme nul.

#### Solution

Chaque $A_i$ est un produit de $n$ facteurs affines à des constantes multiplicatives près, donc appartient à $\mathbb R_n[X]$. Supposons $\sum_{i=0}^n a_i A_i=0$. Pour un $j$ donné, Q13 ne laisse subsister que le terme $a_j$ lorsqu’on évalue en $r_j$. On obtient ainsi $a_j=0$ pour tout $j$.

Les $n+1$ polynômes sont libres dans un espace de dimension $n+1$, donc en forment une base. Si $P$ a pour coordonnées $a_i$ dans cette base, le même calcul donne cette fois $a_j=P(r_j)$. Ainsi
$$\boxed{P(X)=\sum_{i=0}^n P(r_i)A_i(X)}$$

> [!METHODE]
> Dans la base des monômes, les coordonnées sont les coefficients usuels. Dans la base de Lagrange adaptée aux nœuds, ce sont les **valeurs aux nœuds**. C’est ce dernier choix qui convient à une somme de quadrature.

**a) Analyse**

### Q15
> [!INDICATION]
> L’égalité d’exactitude est supposée vraie pour tout polynôme de degré au plus $n$. Choisir un polynôme test qui isole un seul poids.

#### Solution

Fixons $i$ et utilisons $P=A_i$ dans l’égalité supposée. À droite, toutes les évaluations sauf celle d’indice $i$ s’annulent. Il reste
$$
\begin{aligned}
\int_{-1}^1 A_i(x)\,dx
&=\sum_{k=0}^n\omega_k A_i(r_k)\\
&=\omega_i.
\end{aligned}
$$
Le poids associé à $r_i$ **doit être l’intégrale de son polynôme de Lagrange**. Cette expression dépend de tout le jeu des nœuds à travers $A_i$.

### Q16
> [!INDICATION]
> Imaginer deux listes de poids satisfaisant l’exigence du sujet. Peuvent-elles différer sur une coordonnée après Q15 ?

#### Solution

Pour des nœuds fixés, $A_i$ est fixé et son intégrale est un nombre déterminé. Deux listes satisfaisant l’égalité proposée ont, par Q15, ce même nombre pour $i$-ième coordonnée. Cela vaut pour chaque indice : **si une liste de poids convient, elle est unique**.

À ce stade, il reste à vérifier que les nombres ainsi imposés conviennent simultanément pour tous les polynômes demandés. C’est le rôle de la synthèse.

**b) Synthèse**

### Q17
> [!INDICATION]
> Partir maintenant d’un polynôme quelconque, écrit dans la base de Q14. Que devient sa décomposition quand on l’intègre terme à terme ?

#### Solution

Définissons effectivement $\omega_i=I(A_i)$, où $I$ est l’intégrale sur $[-1,1]$. Pour $P\in\mathbb R_n[X]$, la décomposition de Q14 est une somme finie ; par linéarité,
$$
\begin{aligned}
I(P)&=\sum_{i=0}^n P(r_i)I(A_i)\\
&=\sum_{i=0}^n\omega_iP(r_i).
\end{aligned}
$$
Ce calcul vérifie l’exactitude sur **tout** l’espace, et pas seulement sur les polynômes tests. L’existence est établie ; avec Q16, on a existence et unicité.

> [!METHODE]
> Pour vérifier une égalité entre deux formes linéaires, il suffit de la vérifier sur une base. En particulier, en prenant ensuite le polynôme constant $1$, on dispose du contrôle $\sum_{i=0}^n\omega_i=2$.

### Q18
> [!INDICATION]
> Avec un seul nœud, le polynôme interpolant est constant. Quelle figure délimite son graphe au-dessus du segment d’intégration ?

#### Solution

Pour $n=0$, le polynôme $A_0$ est constant égal à $1$, et son intégrale sur $[-1,1]$ vaut $2$. Le nœud est le milieu de l’intervalle. La somme de quadrature est donc
$$
\Sigma_r(f)=2f(0).
$$
Comme $f(0)\ge0$, c’est **l’aire du rectangle de largeur $2$ et de hauteur $f(0)$**. Le bord supérieur du rectangle passe par le point du graphe d’abscisse $0$. Son aire n’est pas en général l’aire exacte sous le graphe de $f$.

### Q19
> [!INDICATION]
> Tracer mentalement le graphe de la fonction affine qui prend les mêmes valeurs que $f$ aux deux extrémités. Quels côtés de la figure obtenue sont parallèles ?

#### Solution

Les polynômes de Lagrange aux extrémités sont
$$
\begin{aligned}
A_0(X)&=\frac{1-X}{2},\\
A_1(X)&=\frac{1+X}{2}.
\end{aligned}
$$
Chaque terme constant s’intègre en $1$ et le terme linéaire en $0$ : les poids valent donc $1$ et $1$. On obtient $\Sigma_r(f)=f(-1)+f(1)$.

Le segment entre les deux points du graphe est au-dessus de l’axe des abscisses, puisque ses deux extrémités y sont ou sont au-dessus. Avec les deux verticales d’extrémité et l’axe, il forme **un trapèze dont les côtés parallèles ont pour longueurs $f(-1)$ et $f(1)$**. Leur moyenne multipliée par leur distance, égale à $2$, redonne exactement la somme de quadrature.

### II.A.2) Majoration de l’erreur

La quadrature est exacte pour les polynômes de degré au plus $n$. Pour l’étudier sur une fonction plus générale, on va remplacer cette fonction par le polynôme de même degré maximal ayant les mêmes valeurs aux nœuds. Toute l’erreur proviendra de ce remplacement.

### Q20
> [!INDICATION]
> Pour justifier un maximum et non une simple borne supérieure, vérifier à la fois la régularité de la fonction considérée et la nature de son domaine.

#### Solution

L’hypothèse $f\in\mathcal C^{n+1}([-1,1])$ garantit la continuité de sa dérivée d’ordre $n+1$. Le polynôme $Q_r$ est lui aussi continu. En composant avec la valeur absolue, on obtient deux fonctions continues sur le compact $[-1,1]$. Chacune y atteint un maximum fini : **les deux quantités notées $N(f^{(n+1)})$ et $N(Q_r)$ existent.**

### Q21
> [!INDICATION]
> Pour l’existence, calculer la valeur du polynôme proposé en un nœud. Pour l’unicité, soustraire deux candidats et comparer nombre de racines et degré.

#### Solution

Le candidat
$$
T_{r,f}=\sum_{k=0}^n f(r_k)A_k
$$
est de degré au plus $n$ comme combinaison linéaire des $A_k$. En $r_i$, seule la composante $k=i$ subsiste, donc $T_{r,f}(r_i)=f(r_i)$.

Supposons qu’un autre polynôme $H$ de degré au plus $n$ convienne. Le polynôme $H-T_{r,f}$ s’annule en chacun des $n+1$ points distincts. S’il n’était pas nul, son degré serait au moins $n+1$, ce qui est impossible. On a donc **$H=T_{r,f}$**.

> [!PIEGE]
> C’est le degré de la **différence des deux polynômes** qui intervient dans l’unicité. On ne peut pas appliquer un argument de nombre de racines à $f-T_{r,f}$ : $f$ n’est pas supposée polynomiale.

### Q22
> [!INDICATION]
> Ranger les zéros dans l’ordre croissant avant d’utiliser Rolle. Comment s’assurer que les points trouvés pour la dérivée sont distincts ?

#### Solution

Choisissons $n+2$ zéros distincts et notons-les $a_0<\cdots<a_{n+1}$. Pour chaque $i$ de $0$ à $n$, $g$ est continue sur $[a_i,a_{i+1}]$, dérivable dans l’intervalle ouvert, et ses deux valeurs aux bornes sont égales.

Le théorème de Rolle fournit un point $b_i\in]a_i,a_{i+1}[$ vérifiant $g'(b_i)=0$. Les intervalles **ouverts** où se trouvent les $b_i$ sont deux à deux disjoints et inclus dans $]-1,1[$, y compris lorsque l’un des $a_i$ est une extrémité du segment. Cela donne **au moins $n+1$ zéros distincts** de $g'$ dans l’intervalle demandé.

### Q23
> [!INDICATION]
> Suivre deux quantités après $k$ dérivations : le nombre minimal de zéros encore disponibles et l’ordre de dérivation encore autorisé par la régularité de $g$.

#### Solution

Au départ, on dispose de $n+2$ zéros. Après une dérivation, Q22 en fournit au moins $n+1$ à l’intérieur de l’intervalle. À chaque étape ultérieure, on peut choisir des zéros distincts, les ordonner et appliquer Rolle entre deux voisins : on conserve au moins un zéro de moins que le nombre retenu à l’étape précédente.

Plus précisément, au rang $k$, le nombre minimal obtenu est $n+2-k$. Tant que $k<n+1$, la fonction $g^{(k)}$ est encore dérivable, car $g$ est de classe $\mathcal C^{n+1}$. On peut donc aller au rang $k=n+1$, où il reste **au moins un zéro de $g^{(n+1)}$ dans $]-1,1[$**.

### Q24
> [!INDICATION]
> Examiner le premier membre de l’inégalité au nœud lui-même, avant d’utiliser une quelconque formule de dérivation.

#### Solution

Pour $x=r_i$, la propriété d’interpolation de Q21 donne $f(x)-T_{r,f}(x)=0$. Le majorant de (II.1) est un quotient de quantités positives ou nulles par une factorielle strictement positive. **L’inégalité est donc vraie à chaque nœud.** Ce cas séparé permettra ensuite de diviser par le polynôme nodal sans risque.

### Q25
> [!INDICATION]
> Fixer l’abscisse $x$ et écrire l’unique condition à satisfaire sur le nombre $\lambda_x$. Pourquoi le coefficient de cette inconnue ne s’annule-t-il pas ?

#### Solution

Hors des nœuds, chacun des facteurs $x-r_k$ est non nul ; leur produit $Q_r(x)$ est donc non nul. La condition $g_x(x)=0$ s’écrit
$$
\lambda_x Q_r(x)=f(x)-T_{r,f}(x).
$$
Il existe ainsi un seul choix possible, qui convient par substitution :
$$\boxed{\lambda_x=\frac{f(x)-T_{r,f}(x)}{Q_r(x)}}$$
L’intérêt de cette correction par un multiple de $Q_r$ est qu’elle ne change **aucune** des valeurs aux nœuds, où $Q_r$ s’annule, tout en imposant un zéro supplémentaire en $x$.

### Q26
> [!INDICATION]
> Compter les zéros de la fonction auxiliaire en incluant le point que l’on vient d’ajouter. Quelle dérivée de cette fonction peut-on alors annuler ?

> [!INDICATION]
> Lors de la dérivation en $t$, $x$ est fixé. Identifier ce qui reste de chacun des deux polynômes après $n+1$ dérivations.

#### Solution

La fonction de la variable $t$ donnée par $g_x=f-T_{r,f}-\lambda_xQ_r$ est de classe $\mathcal C^{n+1}$. Aux nœuds, les deux premiers termes se compensent et le troisième est nul. En $x$, c’est le choix de $\lambda_x$ qui donne l’annulation. Comme $x$ n’est pas un nœud, cela fait au moins $n+2$ zéros distincts.

Q23 fournit un point $c_x\in]-1,1[$ où $g_x^{(n+1)}$ s’annule. À cet ordre, le polynôme de degré au plus $n$ disparaît. Le polynôme nodal est de la forme $X^{n+1}$ plus des termes de degré au plus $n$, donc sa dérivée d’ordre $n+1$ vaut $(n+1)!$. Il reste l’équation
$$
0=f^{(n+1)}(c_x)-\lambda_x(n+1)!.
$$
On en tire **$\lambda_x=f^{(n+1)}(c_x)/(n+1)!$**. Avec Q25, cela donne la formule ponctuelle du reste
$$
f(x)-T_{r,f}(x)=\frac{f^{(n+1)}(c_x)}{(n+1)!}\,Q_r(x).
$$
On n’a pas besoin de connaître $c_x$ : la valeur absolue de la dérivée y est majorée par son maximum sur tout le segment. On majore aussi $|Q_r(x)|$ par $N(Q_r)$. En joignant le cas de Q24, on a pour tout $x\in[-1,1]$
$$\boxed{|f(x)-T_{r,f}(x)|\le\frac{N(f^{(n+1)})N(Q_r)}{(n+1)!}}$$

> [!PIEGE]
> Le point $c_x$ peut dépendre de $x$. Rien ne permet de remplacer toutes les valeurs de la dérivée par sa valeur en un même point fixé ; le passage au maximum, lui, donne bien une borne uniforme.

### Q27
> [!INDICATION]
> La quadrature ne voit que les valeurs aux nœuds. Par quelle intégrale exacte peut-on alors remplacer $\Sigma_r(f)$ ?

#### Solution

Les valeurs de $f$ et de $T_{r,f}$ sont identiques aux nœuds. Par ailleurs, $T_{r,f}$ a le degré requis pour l’exactitude de Q17. Ainsi
$$
\begin{aligned}
\Sigma_r(f)&=\Sigma_r(T_{r,f})\\
&=I(T_{r,f}).
\end{aligned}
$$
L’erreur de quadrature est donc exactement l’intégrale de $f-T_{r,f}$. Sa valeur absolue est majorée par l’intégrale de la valeur absolue. En intégrant la borne constante de Q26 sur un intervalle de longueur $2$, on obtient
$$\boxed{|I(f)-\Sigma_r(f)|\le\frac{2N(f^{(n+1)})}{(n+1)!}\,N(Q_r)}$$

> [!METHODE]
> Dans ce majorant, distinguer la régularité de $f$, mesurée par la dérivée, et la géométrie des nœuds, mesurée par $N(Q_r)$. C’est uniquement le second facteur que les questions suivantes vont comparer.

### II.B – Choix d’un jeu de nœuds

**II.B.1) Nœuds équidistants**

On cherche une **minoration** de la norme du polynôme nodal équidistant, non une majoration supplémentaire de l’erreur. Elle servira de borne inférieure pour le dénominateur d’un rapport.

### Q28
> [!INDICATION]
> Écrire le nœud d’indice $k$ avec la même origine et la même unité que $x$. Compter combien de fois le pas du maillage sort du produit.

#### Solution

Un maillage équidistant de $n+1$ points entre les deux extrémités comporte $n$ intervalles ; ici $n\ge1$. Avec le pas $h=2/n$, le nœud d’indice $k$ vaut $s_k=-1+kh$. En écrivant $x=-1+th$, on obtient $x-s_k=h(t-k)$. Par conséquent
$$
\begin{aligned}
|Q_s(x)|&=\prod_{k=0}^n h|t-k|\\
&=h^{n+1}\varphi_{n+1}(t).
\end{aligned}
$$
L’exposant est **$n+1$**, nombre de nœuds, et non $n$, nombre d’intervalles.

### Q29
> [!INDICATION]
> Pour l’existence du maximum, regarder le domaine. Pour sa localisation, réfléchir le maillage entier par rapport à son milieu.

#### Solution

Les valeurs absolues de fonctions affines sont continues, de même que leur produit $\varphi_{n+1}$. Le maximum est donc atteint sur le segment $[0,n]$.

Si on remplace $t$ par $n-t$, la distance au point $k$ devient la distance de $t$ au point $n-k$. Ces indices parcourent exactement le même ensemble que les indices initiaux :
$$
\begin{aligned}
\varphi_{n+1}(n-t)&=\prod_{k=0}^n |t-(n-k)|\\
&=\varphi_{n+1}(t).
\end{aligned}
$$
Si un point de maximum est dans la moitié droite, son image par réflexion est un point de maximum dans la moitié gauche. **Il y a donc au moins un maximiseur dans $[0,n/2]$.**

> [!PIEGE]
> La symétrie suffit pour la moitié de l’intervalle, pas pour le seul intervalle $[0,1]$ lorsque $n>2$. Cette localisation plus précise est admise dans la suite du sujet.

### Q30
> [!INDICATION]
> Supprimer les valeurs absolues sur l’intervalle imposé. Un changement de variable centré au point $1$ simplifie la dérivée.

#### Solution

Sur $[0,1]$, les distances aux trois nœuds $0,1,2$ sont $t$, $1-t$ et $2-t$. Posons $u=1-t$, qui parcourt aussi $[0,1]$. Le produit devient
$$
\begin{aligned}
\varphi_3(1-u)&=(1-u)u(1+u)\\
&=u-u^3.
\end{aligned}
$$
La dérivée en $u$ vaut $1-3u^2$. Son signe passe de positif à négatif en $u=1/\sqrt3$, ce qui donne le maximum global sur le segment. En ce point, $u-u^3=u(1-1/3)$, donc
$$\boxed{\max_{[0,1]}\varphi_3=\frac{2}{3\sqrt3}}$$
L’abscisse dans la variable d’origine est $t=1-1/\sqrt3$.

### Q31
> [!INDICATION]
> Initialiser avec le nombre de nœuds correspondant à $n=1$. Pour passer au rang suivant, comparer les deux produits **au même point**, sans chercher le nouveau maximiseur.

> [!INDICATION]
> Choisir pour ce point un maximiseur de l’ancien produit dans $[0,1]$, comme l’autorise le résultat admis. Minorer sa distance au nouveau nœud.

#### Solution

Notons $M_n=\max_{[0,n]}\varphi_{n+1}$. Au premier rang, $\varphi_2(t)=t(1-t)$ sur $[0,1]$. En écrivant cette expression comme $1/4-(t-1/2)^2$, on trouve $M_1=1/4$, soit le minorant voulu puisque $0!=1$.

Supposons $M_n\ge(n-1)!/4$. Soit $t_n\in[0,1]$ tel que $\varphi_{n+1}(t_n)=M_n$. Le produit au rang suivant a un facteur de plus, $|t_n-(n+1)|$. Ce facteur vaut $n+1-t_n$ et est au moins égal à $n$. D’où
$$
\begin{aligned}
M_{n+1}&\ge\varphi_{n+2}(t_n)\\
&=(n+1-t_n)M_n\\
&\ge nM_n\\
&\ge n!/4.
\end{aligned}
$$
L’hérédité est prouvée, et **$M_n\ge(n-1)!/4$ pour tout $n\ge1$.**

> [!METHODE]
> Pour minorer un maximum, il suffit d’évaluer la fonction en un seul point bien choisi. Ici, le point qui maximisait l’ancien produit est un point test pour le nouveau, sans être nécessairement son maximiseur.

### Q32
> [!INDICATION]
> Passer de l’égalité ponctuelle de Q28 à une égalité de maxima. Vérifier que le changement de variable parcourt bien tout le segment.

#### Solution

L’application $t\mapsto-1+th$ est une bijection de $[0,n]$ sur $[-1,1]$. De plus, le facteur $h^{n+1}$ de Q28 est constant et positif. Le maximum de $|Q_s|$ est donc $h^{n+1}M_n$. En insérant le minorant de Q31,
$$\boxed{N(Q_s)\ge\frac14\left(\frac2n\right)^{n+1}(n-1)!}$$
Cette borne est strictement positive. On pourra donc utiliser son inverse pour **majorer** l’inverse de $N(Q_s)$.

### II.B.2) Zéros des polynômes de Tchebychev

Le changement de variable utile est désormais $x=\cos\theta$ avec $\theta\in[0,\pi]$. Il transforme $T_n$ en un cosinus d’angle multiple : les racines seront régulièrement espacées en **angle**, non en abscisse.

### Q33
> [!INDICATION]
> Dans la composition définissant $T_n$, quelle opération impose une condition à l’entrée $x$ ?

#### Solution

La fonction $\arccos$ est l’inverse de la restriction du cosinus à $[0,\pi]$, dont l’image est $[-1,1]$. Une fois l’angle $\arccos x$ défini, sa multiplication par $n$ puis la prise du cosinus sont toujours possibles. La définition du sujet donne donc
$$\boxed{D_{T_n}=[-1,1]}$$
On distinguera ce domaine initial du domaine sur lequel on pourra évaluer le **polynôme** obtenu en Q38.

### Q34
> [!INDICATION]
> Écrire les cosinus d’angles multiples en fonction de $\cos\theta$. Pour l’angle triple, on peut partir de $2\theta+\theta$.

#### Solution

Fixons $x\in[-1,1]$ et posons $\theta=\arccos x$. Le cosinus de l’angle nul vaut $1$ et celui de $\theta$ vaut $x$. Pour l’angle double, $\cos(2\theta)=2\cos^2\theta-1$. Pour l’angle triple, l’addition donne
$$
\begin{aligned}
\cos(3\theta)&=\cos(2\theta)\cos\theta-\sin(2\theta)\sin\theta\\
&=(2x^2-1)x-2x(1-x^2)\\
&=4x^3-3x.
\end{aligned}
$$
Les **quatre premières expressions** sont donc
$$
\begin{aligned}
T_0(x)&=1,\\
T_1(x)&=x,\\
T_2(x)&=2x^2-1,\\
T_3(x)&=4x^3-3x.
\end{aligned}
$$

### Q35
> [!INDICATION]
> Repérer les trois angles de $[0,\pi]$ dont les cosinus sont les abscisses proposées, puis distinguer les cas selon $n$ si nécessaire.

#### Solution

L’abscisse $-1$ correspond à l’angle $\pi$. L’abscisse $0$ correspond à l’angle $\pi/2$ et l’abscisse $1$ à l’angle nul. On lit donc directement dans la définition
$$
\begin{aligned}
T_n(-1)&=(-1)^n,\\
T_n(0)&=\cos(n\pi/2),\\
T_n(1)&=1.
\end{aligned}
$$
Au centre, les valeurs se répètent selon le cycle $1,0,-1,0$ lorsque $n$ part de zéro. En particulier, **l’origine est une racine exactement lorsque $n$ est impair.**

### Q36
> [!INDICATION]
> Si $\theta$ appartient à $[0,\pi]$, chercher dans ce même intervalle l’angle dont le cosinus est $-\cos\theta$.

#### Solution

Avec $\theta=\arccos x$, l’angle $\pi-\theta$ est dans $[0,\pi]$ et a pour cosinus $-x$. Par unicité de l’arccosinus dans cet intervalle, $\arccos(-x)=\pi-\theta$. Ainsi
$$
\begin{aligned}
T_n(-x)&=\cos(n\pi-n\theta)\\
&=\cos(n\pi)\cos(n\theta)+\sin(n\pi)\sin(n\theta)\\
&=(-1)^n T_n(x).
\end{aligned}
$$
Sur le domaine symétrique $[-1,1]$, c’est la définition de la **parité paire pour $n$ pair, impaire pour $n$ impair**.

### Q37
> [!INDICATION]
> Dans les deux termes de la somme, isoler l’angle $n\theta$. Additionner les formules du cosinus d’une somme et d’une différence.

#### Solution

Pour $n\ge1$, les deux indices $n+1$ et $n-1$ sont définis. Prenons $\theta=\arccos x$. Les termes contenant des sinus s’annulent dans l’addition :
$$
\begin{aligned}
\cos(n\theta+\theta)+\cos(n\theta-\theta)
&=2\cos(n\theta)\cos\theta\\
&=2T_n(x)x.
\end{aligned}
$$
En revenant aux indices des fonctions, on en déduit
$$\boxed{T_{n+1}(x)+T_{n-1}(x)=2xT_n(x)}$$

### Q38
> [!INDICATION]
> La relation de Q37 fait intervenir deux rangs antérieurs. Suivre le terme de plus haut degré à chaque étape : pourrait-il être annulé lors de la soustraction ?

#### Solution

Les rangs $0$ et $1$ sont connus : $T_0=1$ et $T_1=X$ sur le segment. Supposons que $T_{n-1}$ et $T_n$ s’identifient à des polynômes de degrés respectifs $n-1$ et $n$. Alors
$$
T_{n+1}=2XT_n-T_{n-1}
$$
est encore polynomial. Le premier terme est de degré $n+1$, le second seulement de degré $n-1$ : le coefficient de degré $n+1$ ne disparaît pas. Ceci prouve par récurrence que **$\deg T_n=n$**.

Notons $a_n$ le coefficient dominant. Pour $n\ge1$, le même calcul donne $a_{n+1}=2a_n$. Avec $a_1=1$, on obtient
$$\boxed{a_n=2^{n-1}\quad(n\ge1)}$$
Le cas $n=0$ est distinct : le coefficient dominant du polynôme constant $1$ est $1$.

> [!PIEGE]
> La relation de récurrence ne démarre pas au rang $0$, puisque le sujet n’a pas défini $T_{-1}$. On ne prolonge donc pas la formule $2^{n-1}$ au polynôme $T_0$.

### Q39
> [!INDICATION]
> Résoudre d’abord l’équation en angle dans l’intervalle $[0,\pi]$. Il reste à vérifier que les angles retenus donnent des abscisses différentes.

#### Solution

L’équation en angle est $\cos((n+1)\theta)=0$. Les zéros du cosinus sont de la forme $\pi/2+k\pi$. Lorsque $\theta$ parcourt $[0,\pi]$, les angles solutions sont donc
$$
\theta_k=\frac{(2k+1)\pi}{2(n+1)},\qquad k=0,\ldots,n.
$$
Aucun n’est une extrémité et ils sont tous différents. Comme $\cos$ est strictement décroissant sur $[0,\pi]$, leurs images sont $n+1$ points distincts de $]-1,1[$ :
$$\boxed{c_k=\cos\left(\frac{(2k+1)\pi}{2(n+1)}\right)}$$
À chaque point, $\arccos c_k=\theta_k$, donc $T_{n+1}(c_k)=0$. Le degré étant $n+1$, il n’y a pas d’autre racine et toutes celles-ci sont simples.

### Q40
> [!INDICATION]
> Identifier ce que contient le tableau `T` avant le calcul de `U`. Est-il nécessaire de retrouver les angles à partir de leurs cosinus ?

#### Solution

Pour une composante d’indice $k$, notons $\theta_k$ l’angle contenu dans `T`. Le programme construit $u_k=\cos\theta_k$. Comme $\theta_k\in[\pi/2,\pi]$, on est sur la branche où $\arccos(\cos\theta_k)=\theta_k$. Il faut donc calculer le cosinus de l’angle $n\theta_k$ pour chacune des 1 000 composantes.

```python
import numpy as np

def Tchebychev(n):
    T = np.linspace(np.pi/2, np.pi, 1000)
    U = np.cos(T)
    Y = np.cos(n * T)
    return U, Y
```

> [!PIEGE]
> `U` contient des abscisses, `T` contient des angles en radians. Multiplier `U` par `n` à la place de `T` ne donnerait pas les ordonnées demandées. Le tracé ne couvre que la moitié $[-1,0]$ du domaine.

### Q41
> [!INDICATION]
> Compter les intersections avec l’axe des abscisses dans l’intervalle **ouvert** $]-1,0[$. Comment reconstituer les racines de l’autre moitié, et comment traiter le point $0$ lui-même ?

#### Solution

Pour $n\ge1$, Q39 appliquée au polynôme de degré $n$ donne $n$ racines distinctes, toutes intérieures à $[-1,1]$. Par Q36, à chaque racine dans $]-1,0[$ correspond une unique racine dans $]0,1[$. Appelons $m$ le nombre d’intersections visibles strictement entre $-1$ et $0$. Les racines non nulles sont donc au nombre de $2m$.

Il faut ensuite lire l’ordonnée en $0$ :

- si la courbe y vaut $1$ ou $-1$, il n’y a pas de racine supplémentaire, et **$n=2m$** ;
- si elle y vaut $0$, il faut ajouter cette racine une seule fois, et **$n=2m+1$**.

La règle couvre aussi $T_0$, constant sans racine. Une vérification possible consiste à regarder le signe en $-1$, positif pour un degré pair et négatif pour un degré impair d’après Q35.

**Application aux courbes 1 et 2 :** dans l’extrait disponible, il reste les titres et les graduations, mais aucun trait de courbe exploitable. On ne peut donc lire ni $m$ pour chaque courbe ni sa valeur à l’origine. Les deux degrés ne sont pas déterminés par les seules graduations.

### Q42
> [!INDICATION]
> Deux polynômes de même degré ayant les mêmes racines simples sont proportionnels. Quelle normalisation distingue le polynôme nodal ? Où le cosinus atteint-il effectivement sa borne ?

#### Solution

Le produit $Q_c(X)=\prod_{k=0}^n(X-c_k)$ est unitaire. D’après Q39, $T_{n+1}$ possède toutes ces racines ; d’après Q38, son coefficient dominant est $2^n$. On a donc l’identité polynomiale
$$
T_{n+1}=2^n Q_c.
$$
La définition trigonométrique garantit $|T_{n+1}(x)|\le1$ pour tout $x$ du segment. La valeur en $x=1$ est exactement $1$, ce n’est donc pas seulement une borne supérieure non atteinte. En divisant le maximum par le coefficient dominant, on trouve
$$\boxed{N(Q_c)=\frac1{2^n}}$$

> [!METHODE]
> Pour évaluer une norme maximale, donner à la fois une borne valable partout et un point où elle est atteinte. La seule inégalité $|\cos|\le1$ ne justifierait pas, à elle seule, l’égalité du maximum à $1$.

### II.B.3) Comparaison des deux jeux de nœuds

### Q43
> [!INDICATION]
> On ne connaît pas la valeur exacte du dénominateur du rapport. Vérifier dans quel sens agit son minorant, puis faire apparaître $n!$ pour appliquer Stirling.

#### Solution

Le numérateur vaut $2^{-n}$. Le dénominateur est au moins égal au minorant strictement positif de Q32. Ainsi
$$
\begin{aligned}
0\le \frac{N(Q_c)}{N(Q_s)}
&\le 2^{-n}\frac{4}{(n-1)!}\left(\frac n2\right)^{n+1}\\
&=\frac{2n^{n+2}}{4^n n!}.
\end{aligned}
$$
Pour la dernière écriture, on a utilisé $n!=n(n-1)!$. En appliquant Stirling **au majorant**, il vient
$$
\frac{2n^{n+2}}{4^n n!}\sim
\frac{2}{\sqrt{2\pi}}\,n^{3/2}\left(\frac e4\right)^n.
$$
Le facteur géométrique tend vers zéro plus vite que ne croît la puissance de $n$, puisque $0<e/4<1$. Par le théorème d’encadrement,
$$\boxed{\lim_{n\to+\infty}\frac{N(Q_c)}{N(Q_s)}=0}$$

> [!PIEGE]
> On n’a pas obtenu d’équivalent du rapport lui-même : la minoration de Q32 n’était pas une équivalence. Un majorant qui tend vers zéro suffit ici.

### Q44
> [!INDICATION]
> Dans la borne de Q27, comparer à nombre de nœuds égal et pour la même fonction. Distinguer le majorant théorique de l’erreur réellement commise.

#### Solution

Pour $f$ de classe $\mathcal C^{n+1}$, posons $K_n(f)=2N(f^{(n+1)})/(n+1)!$. La borne obtenue pour le jeu $s$ est $K_n(f)N(Q_s)$, celle pour le jeu $c$ est $K_n(f)N(Q_c)$. Le facteur dépendant de la dérivée est identique. Lorsqu’il est non nul, le rapport des deux bornes, dans l’ordre $c$ sur $s$, est exactement le rapport de Q43. Lorsqu’il est nul, les deux quadratures sont exactes d’après Q27.

**Le choix de Tchebychev est donc asymptotiquement plus favorable pour cette estimation a priori** : à nombre de nœuds égal, son facteur géométrique devient négligeable devant celui du choix équidistant. Il ne s’agit pas d’une inégalité entre erreurs réelles valable pour chaque fonction.

Pour voir la différence, prenons $n=1$ et $f(x)=5x^4-6x^2+1$. Son intégrale sur $[-1,1]$ est nulle, de même que ses deux valeurs en $-1$ et $1$ : le trapèze donne ici le résultat exact. Aux deux nœuds de Tchebychev $\pm1/\sqrt2$, la valeur est au contraire $-3/4$. Comme les poids ont pour somme $2$, cette quadrature donne $-3/2$. Une compensation propre à la fonction peut donc avantager la règle dont le **majorant** est le moins bon.

## Bilan

- **Changer de base dans le bon sens.** Dans $P=QR$, $Q$ contient les nouveaux vecteurs unitaires, $R$ les coordonnées des anciennes colonnes dans cette base. Dans $A=QTQ^\top$, il s’agit cette fois de représenter un même endomorphisme dans deux bases.
- **Tester une identité linéaire sur une base adaptée.** Les polynômes de Lagrange isolent chacun un poids. L’intégrale de l’interpolant donne alors la somme de quadrature sans qu’il soit nécessaire de développer l’interpolant.
- **Construire une fonction auxiliaire pour appliquer Rolle.** Le multiple de $Q_r$ impose un zéro de plus sans perdre ceux déjà présents. Le degré et le coefficient dominant de $Q_r$ expliquent exactement la factorielle du reste.
- **Comparer ce qui a réellement été estimé.** La minoration dans le cas équidistant et le calcul exact dans le cas de Tchebychev suffisent pour conclure sur le rapport des bornes. Ils ne calculent pas l’erreur d’une fonction particulière.
