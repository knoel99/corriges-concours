# HEC Concours d’admission — Mathématiques II 1979 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | — |

## Partie I

### Question 1

Soient $D_x=\operatorname{diag}(-1,1,1)$ et $D_y=\operatorname{diag}(1,-1,1)$. Le sujet donne $B=AD_y$ et $C=AD_x$. On vérifie

$$A\begin{pmatrix}2&1&-2\\1&2&-2\\-2&-2&3\end{pmatrix}=\begin{pmatrix}4+1-4&2+2-4&-4-2+6\\2+2-4&1+4-4&-2-4+6\\4+2-6&2+4-6&-4-4+9\end{pmatrix}=I_3.$$

Ainsi la matrice du premier produit est **$A^{-1}=\begin{pmatrix}2&1&-2\\1&2&-2\\-2&-2&3\end{pmatrix}$**. Comme $D_x^2=D_y^2=I_3$, les autres inverses sont

$$\boxed{B^{-1}=\begin{pmatrix}2&1&-2\\-1&-2&2\\-2&-2&3\end{pmatrix},\qquad C^{-1}=\begin{pmatrix}-2&-1&2\\1&2&-2\\-2&-2&3\end{pmatrix}.}$$

### Question 2

Pour $V=(x,y,z)^{\mathsf T}$ et une matrice symétrique $J=(j_{ik})$, le coefficient de $x_i^2$ dans $V^{\mathsf T}JV$ est $j_{ii}$ et celui de $x_i x_k$ est $2j_{ik}$ pour $i<k$. L'identification avec $x^2+y^2-z^2$ impose donc, et fournit,

$$\boxed{J=\operatorname{diag}(1,1,-1).}$$

### Question 3

La relation $M^{\mathsf T}JM=J$ implique $(\det M)^2\det J=\det J$ ; comme $\det J=-1$, $M$ est inversible. L'identité appartient à $G$. Si $M,N\in G$, alors $(MN)^{\mathsf T}J(MN)=N^{\mathsf T}(M^{\mathsf T}JM)N=J$. En multipliant la relation de $M$ par $(M^{-1})^{\mathsf T}$ à gauche et par $M^{-1}$ à droite, on obtient aussi $(M^{-1})^{\mathsf T}JM^{-1}=J$. L'associativité étant celle des matrices, **$G$ est un groupe multiplicatif**.

### Question 4

On lit en I.1 que $A^{-1}=JA^{\mathsf T}J$. En multipliant à gauche par $J$ et à droite par $A$, on obtient $A^{\mathsf T}JA=J$. Les matrices $D_x$ et $D_y$ préservent également $J$, car elles changent uniquement le signe d'une coordonnée. Comme $G$ est stable par produit, **$A,B=AD_y,C=AD_x$ appartiennent à $G$.**

## Partie II

### Question 1

Le développement donne $x^2+y^2-z^2+2(x+z)(y+z)=(x+y+z)^2$ et $x^2+y^2-z^2+2(x-z)(y-z)=(x+y-z)^2$. Ce sont les **carrés des entiers naturels $|x+y+z|$ et $|x+y-z|$**.

### Question 2

On a $x_1=z_1-y-z$, $y_1=z_1-x-z$, et la troisième relation donne $z_1-x-y-2z=x+y+z$. Ainsi $z_1=2x+2y+3z$, $x_1=2x+y+2z$, $y_1=x+2y+2z$. Par substitution, ces formules vérifient les trois égalités initiales : **la matrice $H$ cherchée est $A$**.

### Question 3

Si $z>1$, les deux jambes sont positives : l'annulation de l'une imposerait que l'autre soit égale à $z$, en contradiction avec la primitivité. Ainsi $z<x+y\leq\sqrt2\,z$. D'après I.1, $z'=3z-2(x+y)$ est strictement positif car $3-2\sqrt2>0$, et $z'<z$. Étant entier, **$1\leq z'\leq z-1$**.
Le triplet transformé est entier, satisfait $x'^2+y'^2=z'^2$ puisque $A^{-1}\in G$, et est primitif : tout diviseur commun de ses coordonnées divise celles de $A(x',y',z')^{\mathsf T}=(x,y,z)^{\mathsf T}$. Il suffit enfin d'ajuster au plus un signe. Si $x\geq y$, alors

$$x'=2x+y-2z=y-\frac{2y^2}{z+x}=y\left(1-\frac{2y}{z+x}\right)\geq0.$$

Si $y\geq x$, la formule symétrique donne $y'\geq0$. On choisit donc l'un des trois triplets proposés, qui est **rectangulaire**.

### Question 4

Tant que $z>1$, appliquer $A^{-1}$ puis changer le signe de la seule jambe négative, s'il y en a une. C'est l'une des transformations $A^{-1},D_xA^{-1}=C^{-1},D_yA^{-1}=B^{-1}$. II.3 montre que l'hypoténuse entière décroît strictement et reste positive ; l'algorithme atteint donc $z=1$. Il reste $(0,1,1)$ ou $(1,0,1)$. Dans le second cas, $A^{-1}(1,0,1)^{\mathsf T}=(0,-1,1)^{\mathsf T}$, et le changement de signe $D_y$ donne $(0,1,1)$. **La descente termine dans tous les cas.**

### Question 5

Dix exemples distincts sont

$$(0,1,1),\ (1,0,1),\ (3,4,5),\ (5,12,13),\ (8,15,17),$$


$$(7,24,25),\ (20,21,29),\ (12,35,37),\ (9,40,41),\ (28,45,53).$$

Pour les huit derniers, on peut prendre successivement les couples $(m,n)=(2,1),(3,2),(4,1),(4,3),(5,2),(6,1),(5,4),(7,2)$ et utiliser $(m^2-n^2,2mn,m^2+n^2)$, en permutant les deux jambes lorsque nécessaire. Cette identité donne bien des triplets pythagoriciens. Les deux jambes de chaque exemple sont premières entre elles par inspection.

## Partie III

### Question 1

La relation linéaire $a_{n+3}=7a_{n+2}-7a_{n+1}+a_n$ assure la stabilité par combinaison linéaire. L'application $a\mapsto(a_0,a_1,a_2)$ est un isomorphisme avec $\mathbb R^3$, puisque toute donnée initiale se prolonge de manière unique par la récurrence. Le polynôme $p(t)=t^3-7t^2+7t-1=(t-1)(t^2-6t+1)$ a trois racines distinctes $1$, $r=3+2\sqrt2$, $s=3-2\sqrt2$. Les trois suites géométriques associées sont solutions et leurs trois valeurs initiales forment une matrice de Vandermonde de déterminant non nul. **$E$ est de dimension 3 et admet la base $(1,r^n,s^n)$.**

### Question 2

Notons $R=\{1,r,s\}$. Pour $t\in R$, appelons $b,c$ les deux autres racines et posons $d_t=(t-b)(t-c)$. Si une suite a pour valeurs initiales $(u,v,w)$, le coefficient de $t^n$ dans sa décomposition vaut $(w-(b+c)v+bc\,u)/d_t$. En effet, la combinaison $a_2-(b+c)a_1+bc\,a_0$ annule les contributions de $b^n,c^n$ et multiplie celle de $t^n$ par $d_t$.
Pour $(a_0,a_1,a_2)=(1,0,0)$, comme $1rs=1$, on trouve

$$\boxed{a_n=\sum_{t\in R}\frac{t^n}{t\,d_t}.}$$

La récurrence donne **$a_3=1$ et $a_4=7$**.

### Question 3

Pour $(a_0,a_1,a_2)=(0,0,1)$, chacun des numérateurs précédents vaut 1. Ainsi

$$\boxed{a_n=\sum_{t\in R}\frac{t^n}{d_t}.}$$

### Question 4

Pour $(a_0,a_1,a_2)=(0,1,0)$, le numérateur est $-(b+c)=t-7$. Donc

$$\boxed{a_n=\sum_{t\in R}\frac{(t-7)t^n}{d_t}.}$$

## Partie IV

### Question 1

La multiplication donne

$$A^2=\begin{pmatrix}9&8&12\\8&9&12\\12&12&17\end{pmatrix},\qquad A^3=\begin{pmatrix}50&49&70\\49&50&70\\70&70&99\end{pmatrix}.$$

En comparant les coefficients, on trouve **$A^3=7A^2-7A+I$**.

### Question 2

Prenons $u,v,w\in E$ avec les données initiales respectives $(1,0,0),(0,1,0),(0,0,1)$. La suite matricielle $u_nI+v_nA+w_nA^2$ a pour premiers termes $I,A,A^2$ et vérifie la récurrence de III.1. La suite $A^n$ vérifie cette même récurrence par multiplication de IV.1 par $A^n$ et a les mêmes premiers termes. Par récurrence,

$$\boxed{A^n=u_nI+v_nA+w_nA^2.}$$

### Question 3

On évalue les trois puissances $t^n$ pour $t\in R$. Avec les notations de III.2, cette méthode donne

$$\boxed{A^n=\sum_{t\in R}\frac{t^n}{d_t}\left(\frac1t I+(t-7)A+A^2\right).}$$

Pour un calcul entier itératif, on peut aussi partir de $I,A,A^2$ et appliquer la récurrence de IV.1 à chaque rang.

### Question 4

Posons **$f(n)=A^n(0,1,1)^{\mathsf T}$**. La matrice $A$ est à coefficients entiers positifs, appartient à $G$ et a un inverse entier. Par conséquent, à chaque rang, les coordonnées sont naturelles, vérifient l'identité de Pythagore et n'ont pas de diviseur commun supérieur à 1. De plus $z_{n+1}=2x_n+2y_n+3z_n>z_n$ puisque $z_n\geq1$. Deux rangs distincts fournissent donc des triplets distincts. **Il s'agit d'une injection de $\mathbb N$ dans l'ensemble des triplets rectangulaires.** Si l'on code le triplet par un couple de naturels, les deux jambes suffisent, car l'hypoténuse se retrouve comme racine carrée de la somme de leurs carrés.
