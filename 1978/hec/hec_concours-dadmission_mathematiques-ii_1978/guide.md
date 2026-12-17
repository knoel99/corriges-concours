# HEC Concours d’admission — Mathématiques II 1978 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Dans un triangle, que deviennent les coordonnées d'un point fixe quand on prend pour sommets les milieux des côtés ? La première partie donne trois façons de répondre, par récurrence scalaire ou par diagonalisation en dimensions deux et trois. La deuxième utilise les coordonnées barycentriques pour construire une configuration de dix points. La troisième ajoute un produit scalaire pour retrouver le centre du cercle circonscrit. On peut aborder les trois parties indépendamment en gardant la convention $\alpha+\beta+\gamma=1$.

## Partie I

Notons $e=\overrightarrow{AB}$ et $v=\overrightarrow{AC}$. Ils forment une base, de sorte que le triangle est non aplati.

### Question 1

> [!INDICATION]
> Écrire les vecteurs dans la base initiale, puis calculer deux déterminants.

#### Solution

Posons $e=\overrightarrow{AB}$, $v=\overrightarrow{AC}$. Les deux couples ont pour coordonnées $(v-e,-e)$ et $(-v,e-v)$. Leurs matrices colonnes dans $(e,v)$ sont respectivement $\begin{pmatrix}-1&-1\\1&0\end{pmatrix}$ et $\begin{pmatrix}0&1\\-1&-1\end{pmatrix}$. **Les deux déterminants valent 1**, donc les couples sont des bases.

### Question 2

> [!INDICATION]
> Exprimer l'écart de deux milieux comme la moitié d'un côté orienté.

#### Solution

Dans le repère $(A;e,v)$, $A'$ a pour coordonnées $(1/2,1/2)$, $B'$ a pour coordonnées $(0,1/2)$ et $C'$ a pour coordonnées $(1/2,0)$. Ainsi $\overrightarrow{A'B'}=-e/2$ et $\overrightarrow{A'C'}=-v/2$. La matrice des nouveaux vecteurs dans l'ancienne base est **$-I_2/2$**, inversible. Pour convertir les coordonnées anciennes d'un même vecteur en ses coordonnées nouvelles, on emploie la matrice inverse **$-2I_2$**.

### Question 3

> [!INDICATION]
> Remplacer chacun des nouveaux sommets par le barycentre de ses deux extrémités.

> [!INDICATION]
> Identifier le poids de chaque ancien sommet.

#### Solution

Dans le barycentre de $(A',B',C')$ de poids normalisés $(\alpha',\beta',\gamma')$, le poids de $A$ est $(\beta'+\gamma')/2=(1-\alpha')/2$. Les deux autres s'obtiennent par permutation. Par unicité des coordonnées dans le triangle,

$$\boxed{(\alpha',\beta',\gamma')=(1-2\alpha,1-2\beta,1-2\gamma).}$$

Ces trois poids ont bien pour somme 1.

### Question 4

> [!INDICATION]
> Chercher le point fixe de l'application affine d'une coordonnée.

> [!INDICATION]
> Soustraire cette valeur avant d'itérer la relation.

#### Solution

Par la question 3 à chaque étape, **$f(t)=1-2t$**. Un triplet constant impose trois fois $t=f(t)$, donc $(\alpha,\beta,\gamma)=(1/3,1/3,1/3)$. Le seul point fixe est le centre de gravité du triangle, qui est également celui de chaque triangle des milieux. Comme $f(t)-1/3=-2(t-1/3)$,

$$\boxed{\alpha_n=\tfrac13+(-2)^n(\alpha-\tfrac13)}$$

et de même pour $\beta_n,\gamma_n$. Écrite sous la forme $\alpha_n=\alpha u_n+(\beta+\gamma)v_n$, cette identité donne

$$\boxed{u_n=\frac{1+2(-2)^n}{3},\qquad v_n=\frac{1-(-2)^n}{3}.}$$

### Question 5

> [!INDICATION]
> La récurrence est aussi $\alpha_{n+1}=-\alpha_n+\beta_n+\gamma_n$.

> [!INDICATION]
> Diagonaliser la matrice qui agit sur la paire de coefficients.

#### Solution

Au rang 0, $(u_0,v_0)=(1,0)$. Si $\alpha_n=u_n\alpha+v_n(\beta+\gamma)$ et ses deux permutations sont vraies, alors $-\alpha_n+\beta_n+\gamma_n$ a pour coefficient de $\alpha$ la valeur $-u_n+2v_n$, et pour coefficients de $\beta,\gamma$ la valeur $u_n$. La forme est donc préservée avec $\binom{u_{n+1}}{v_{n+1}}=T\binom{u_n}{v_n}$, où $T=\begin{pmatrix}-1&2\\1&0\end{pmatrix}$.
On a $\det(tI-T)=t(t+1)-2=(t-1)(t+2)$. Le vecteur $(1,1)$ est propre pour 1 et $(-2,1)$ pour $-2$. Pour $P=\begin{pmatrix}1&-2\\1&1\end{pmatrix}$, on a $\det P=3$, $P^{-1}=\frac13\begin{pmatrix}1&2\\-1&1\end{pmatrix}$, $T=P\operatorname{diag}(1,-2)P^{-1}$. Posons $d=(-2)^n$. Ainsi

$$T^n=\frac13\begin{pmatrix}1&-2d\\1&d\end{pmatrix}\begin{pmatrix}1&2\\-1&1\end{pmatrix}=\frac13\begin{pmatrix}1+2d&2-2d\\1-d&2+d\end{pmatrix}.$$

La première colonne redonne **$(u_n,v_n)$**, et donc les trois coordonnées de la question 4.

### Question 6.a

> [!INDICATION]
> Séparer les vecteurs de coordonnées égales et ceux de somme nulle.

> [!INDICATION]
> Ces deux sous-espaces remplissent-ils tout l'espace ?

#### Solution

Écrivons $h_n=(\alpha_n,\beta_n,\gamma_n)^{\mathsf T}$. La récurrence donne $h_n=H^nh_0$. Posons $E$ la matrice de tous les 1. Alors $H=E-2I_3$. Sur $\mathbb R(1,1,1)$, $E$ multiplie par 3, donc $H$ a pour valeur propre 1. Sur le plan $x+y+z=0$, $E$ est nulle, donc $H$ a pour valeur propre $-2$. Ces deux sous-espaces sont supplémentaires ; ce sont les espaces propres entiers. L'équation caractéristique est **$(t-1)(t+2)^2=0$**.
Prenons $P=\begin{pmatrix}1&1&1\\1&-1&0\\1&0&-1\end{pmatrix}$, de déterminant 3. Ses colonnes sont des vecteurs propres, donc $P^{-1}HP=D=\operatorname{diag}(1,-2,-2)$. Ainsi $H^n=PD^nP^{-1}$. Le projecteur sur la première droite parallèlement au plan vaut $E/3$, et $H^n=E/3+(-2)^n(I_3-E/3)$. **Les termes diagonaux sont $u_n$ et les autres $v_n$**, ce qui restitue I.4.

### Question 6.b

> [!INDICATION]
> Multiplier la matrice de tous les 1 par elle-même.

> [!INDICATION]
> Dans la formule du binôme, isoler le seul terme indépendant de $E$.

#### Solution

Chaque coefficient de $E^2$ vaut 3, d'où **$E^n=3^{n-1}E$** pour $n\geq1$. En développant $(E-2I_3)^n$, la somme des termes d'ordre $k\geq1$ en $E$ a pour coefficient $\frac13\sum_{k=1}^n\binom nk3^k(-2)^{n-k}=(1-(-2)^n)/3$. Ainsi

$$\boxed{H^n=(-2)^n I_3+\frac{1-(-2)^n}{3}E.}$$

## Partie II

Les coordonnées barycentriques sont ici parfois données à un facteur non nul près. Diviser par leur somme retrouve les coordonnées normalisées du point.

### Question 1

> [!INDICATION]
> Partir de la relation vectorielle du barycentre et prendre $A$ pour origine.

#### Solution

Avec $\alpha+\beta+\gamma=1$, on a $\overrightarrow{AM}=\beta e+\gamma v$. **Les coordonnées cherchées sont $(\beta,\gamma)$.**

### Question 2

> [!INDICATION]
> Diviser chaque colonne de coefficients par sa somme.

> [!INDICATION]
> Utiliser l'aire orientée ou le déterminant usuel de trois points du plan.

#### Solution

Soit $s_i=\alpha_i+\beta_i+\gamma_i\ne0$. Les coordonnées affines de $M_i$ sont $x_i=\beta_i/s_i$, $y_i=\gamma_i/s_i$. L'alignement équivaut à l'annulation du déterminant de colonnes $(1,x_i,y_i)^{\mathsf T}$ : en soustrayant la première colonne aux deux autres, il reste le déterminant des deux vecteurs $\overrightarrow{M_1M_2}$ et $\overrightarrow{M_1M_3}$. Dans le déterminant donné, divisons chaque colonne par $s_i$, puis ajoutons les deux dernières lignes à la première. On obtient précisément le déterminant affine. Le facteur $s_1s_2s_3$ est non nul, ce qui établit **l'équivalence dans les deux sens**.

### Question 3

> [!INDICATION]
> Choisir un triangle et un point intérieur non placé sur une médiane.

> [!INDICATION]
> Construire d'abord les traces des trois droites issues des sommets, puis leurs intersections.

#### Solution

Prenons $A=(0,0)$, $B=(5,0)$, $C=(1,4)$ et le point $M$ de poids proportionnels à $(2,3,1)$. Posons $S=AM\cap BC$, $Q=BM\cap AC$ et $R=CM\cap AB$. Enfin construisons $I=RS\cap BM$, $J=QS\cap CM$ et $K=RQ\cap BC$. Le tracé donne dix points distincts. Les neuf droites prescrites sont $AB,AC,AM,CR,BQ,BC,RS,QS,RQ$.

![Dix points dans la configuration barycentrique, la droite IJK est en pointillés](figures/configuration-barycentrique.svg)

### Question 4

> [!INDICATION]
> Une coordonnée nulle place le point sur le côté opposé.

> [!INDICATION]
> Pour une intersection, prendre une combinaison des colonnes de coordonnées de deux points de chacune des droites.

#### Solution

En coordonnées homogènes, $S,Q,R$ s'obtiennent en annulant la coordonnée du sommet opposé. Notons les colonnes ainsi obtenues $s,q,r$. La colonne $r+s=(\alpha,2\beta,\gamma)^{\mathsf T}$ est sur $RS$ et représente aussi un point de $BM$, puisqu'elle est la somme de la colonne de $M$ et d'un multiple de celle de $B$. De même $q+s$ donne $J$, et $r-q$ donne $K$ sur $RQ$ et $BC$. On a donc le tableau suivant, chaque colonne représentant un point.

| Poids | $A$ | $B$ | $C$ | $S$ | $Q$ | $R$ | $I$ | $J$ | $K$ |
|---|---|---|---|---|---|---|---|---|---|
| de $A$ | $1$ | $0$ | $0$ | $0$ | $\alpha$ | $\alpha$ | $\alpha$ | $\alpha$ | $0$ |
| de $B$ | $0$ | $1$ | $0$ | $\beta$ | $0$ | $\beta$ | $2\beta$ | $\beta$ | $\beta$ |
| de $C$ | $0$ | $0$ | $1$ | $\gamma$ | $\gamma$ | $0$ | $\gamma$ | $2\gamma$ | $-\gamma$ |

Les hypothèses de la figure exigent des intersections finies et distinctes. En particulier, $\beta\ne\gamma$ est nécessaire pour que la colonne de $K$ ait une somme non nulle. L'exemple de II.3 satisfait ces conditions.

### Question 5

> [!INDICATION]
> Comparer directement les trois colonnes obtenues pour $I,J,K$.

#### Solution

La différence des colonnes de $I$ et $J$ vaut $(0,\beta,-\gamma)^{\mathsf T}$, qui est la colonne de $K$. Leur déterminant est donc nul. D'après II.2, **$I,J,K$ sont alignés**.

## Partie III

Le triangle est maintenant muni d'une norme euclidienne. Le point à égale distance des trois sommets se détermine en résolvant deux équations linéaires.

### Question 1

> [!INDICATION]
> Être sur la perpendiculaire au milieu équivaut à être équidistant des deux extrémités.

> [!INDICATION]
> La différence de deux distances au carré est une fonction affine du point.

#### Solution

Posons $a=BC$, $b=CA$, $c=AB$. La projection de $M$ sur $BC$ est son milieu exactement lorsque $MB^2-MC^2=0$. Cette différence est affine en $M$ puisque le terme quadratique commun s'annule. Ses valeurs en $A,B,C$ sont $c^2-b^2,-a^2,a^2$. En prenant leur combinaison barycentrique, on obtient la condition nécessaire et suffisante

$$\boxed{\alpha(c^2-b^2)+(\gamma-\beta)a^2=0.}$$

### Question 2

> [!INDICATION]
> Écrire l'égalité des distances à $A,B,C$ avec les deux vecteurs de base.

> [!INDICATION]
> Le système obtenu est la matrice des produits scalaires de ces deux vecteurs.

#### Solution

Posons $d=e\cdot v=(b^2+c^2-a^2)/2$. Un point de coordonnées $(\beta,\gamma)$ est à même distance des trois sommets exactement si

$$c^2\beta+d\gamma=c^2/2,\qquad d\beta+b^2\gamma=b^2/2.$$

Le déterminant $\Delta=b^2c^2-d^2$ est strictement positif car $e,v$ ne sont pas colinéaires. Il existe donc un unique point, centre du cercle circonscrit. En posant $D=4\Delta$, la règle de Cramer donne $\beta=b^2(c^2-d)/(2\Delta)$ et $\gamma=c^2(b^2-d)/(2\Delta)$. En simplifiant et par permutation cyclique,

$$\boxed{(\alpha,\beta,\gamma)=\frac1D\big(a^2(b^2+c^2-a^2),\ b^2(c^2+a^2-b^2),\ c^2(a^2+b^2-c^2)\big).}$$

Ici $D=2(a^2b^2+b^2c^2+c^2a^2)-a^4-b^4-c^4$, somme des trois numérateurs.

### Question 3

> [!INDICATION]
> Développer le carré de $\beta e+\gamma v$ et remplacer le produit scalaire.

> [!INDICATION]
> Calculer ensuite la différence des carrés pour $B$ et $C$.

#### Solution

Pour tout point de poids normalisés, $\overrightarrow{AM}=\beta e+\gamma v$, donc

$$\boxed{MA^2=\beta^2 c^2+\gamma^2 b^2+\beta\gamma(b^2+c^2-a^2).}$$

Remplacer $\beta$ par $\beta-1$ donne $MB^2$ et remplacer $\gamma$ par $\gamma-1$ donne $MC^2$. La différence vaut $c^2-b^2+2\beta(d-c^2)+2\gamma(b^2-d)$, soit $\alpha(c^2-b^2)+(\gamma-\beta)a^2$ avec $\alpha=1-\beta-\gamma$. Son annulation redonne III.1.

### Question 4

> [!INDICATION]
> Interpréter l'annulation de la somme des trois vecteurs en termes de poids égaux.

> [!INDICATION]
> Appliquer la condition de médiatrice successivement aux trois côtés.

#### Solution

La somme $\overrightarrow{MA}+\overrightarrow{MB}+\overrightarrow{MC}$ est nulle exactement pour le centre de gravité, de poids $(1/3,1/3,1/3)$. Si c'est aussi le centre du cercle circonscrit, III.1 donne $b=c$ et ses permutations donnent $a=b=c$. Réciproquement, si $a=b=c$, les trois coordonnées de III.2 sont égales. **Le centre de gravité et le centre du cercle circonscrit coïncident exactement pour un triangle équilatéral.**

## Bilan

Les poids normalisés conviennent aux applications affines et à l'itération du triangle des milieux. Les poids à un facteur près simplifient les intersections et les preuves d'alignement. Pour les distances, le produit scalaire de deux côtés, exprimé grâce au troisième, transforme une construction euclidienne en un système linéaire inversible.
