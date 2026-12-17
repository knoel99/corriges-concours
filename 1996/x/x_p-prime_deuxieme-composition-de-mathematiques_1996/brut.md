# X P prime — Deuxième composition de mathématiques 1996 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures comporte treize questions réparties en trois parties. La première construit la racine carrée symétrique positive et l’endomorphisme $|A|=(A^*A)^{1/2}$. La deuxième étudie les isométries partielles et les utilise pour relier $A$ à $|A|$. La dernière caractérise un maximum de trace et construit une norme sur $\operatorname{End}E$.

## Première partie

### Q1

#### Solution

**a)** D'après le théorème spectral, il existe une base orthonormée $(e_i)_{1\le i\le n}$ de vecteurs propres de $A$. Notons $\lambda_i$ la valeur propre associée à $e_i$. Pour $x=\sum_i x_i e_i$, on a

$$
\langle Ax,x\rangle=\sum_{i=1}^n\lambda_i x_i^2.
$$

En prenant $x=e_i$, on voit que la positivité impose $\lambda_i\ge 0$ pour chaque $i$. La somme ci-dessus donne la réciproque. **Un endomorphisme symétrique est positif si et seulement si toutes ses valeurs propres sont positives ou nulles.**

**b)** Supposons $B^2=A$ avec $B$ symétrique positif. Dans une base orthonormée de vecteurs propres de $B$, un vecteur de valeur propre $\mu$ pour $B$ a pour valeur propre $\mu^2$ pour $A$. Comme tous les $\mu$ sont positifs ou nuls, deux d'entre eux ont le même carré seulement s'ils sont égaux. En regroupant les vecteurs de base pour chaque valeur propre de $A$, on obtient, pour tout $\mu$ dans le spectre de $B$,

$$
\boxed{\ker(B-\mu I_E)=\ker(A-\mu^2 I_E)}.
$$

Chaque valeur propre de $A$ est un carré de cette forme. **Les deux familles de sous-espaces propres coïncident.**

**c)** Sur le sous-espace propre de $A$ associé à $\lambda$, faisons agir $B$ par multiplication par $\sqrt{\lambda}$. Ces sous-espaces forment une somme directe orthogonale égale à $E$, donc $B$ est symétrique. Ses valeurs propres sont positives ou nulles et son carré agit comme $A$ sur chaque sous-espace. La question b) impose cette action à toute racine carrée symétrique positive de $A$. **Il existe une unique telle racine, notée $A^{1/2}$.**

### Q2

#### Solution

En dimension $2$, prenons l'endomorphisme $J$ de matrice

$$
[J]=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
$$

Pour $x$ de coordonnées $(s,t)$, on a

$$
\langle Jx,x\rangle=(-t)s+st.
$$

Ce produit est nul pour tout $x$. **L'endomorphisme $J$ est donc positif et sa matrice montre qu'il est non symétrique.** En dimension supérieure, on le prolonge par zéro sur l'orthogonal du plan. En dimension $1$, tout endomorphisme est symétrique.

### Q3

#### Solution

**a)** Le calcul de l'adjoint donne

$$
(A^*A)^*=A^*A.
$$

De plus, pour tout $x$,

$$
\langle A^*Ax,x\rangle=\|Ax\|^2.
$$

Ainsi $A^*A$ est symétrique positif. Si $A^*Ax=0$, l'identité précédente donne $Ax=0$. L'implication réciproque est immédiate, d'où

$$
\boxed{\ker(A^*A)=\ker A}.
$$

Puisque $\operatorname{Im}T^*=(\ker T)^\perp$ pour tout endomorphisme $T$, les images de $A^*A$ et de $A^*$ sont toutes deux égales à $(\ker A)^\perp$. Ainsi

$$
\boxed{\operatorname{Im}(A^*A)=\operatorname{Im}A^*}.
$$

**b)** Pour $k\in\mathbb R$, on a

$$
(kA)^*(kA)=k^2 A^*A.
$$

L'endomorphisme $|k|\,|A|$ est symétrique positif et son carré vaut $k^2A^*A$. Par unicité de la racine,

$$
\boxed{|kA|=|k|\,|A|}.
$$

### Q4

#### Solution

La matrice de l'énoncé, lue sur le PDF local, est

$$
[A]=\begin{pmatrix}
0&\alpha&0\\
\beta&0&0\\
0&0&0
\end{pmatrix}.
$$

Dans la base naturelle orthonormée, la matrice de $A^*A$ est la matrice de Gram des colonnes de $[A]$. Ces colonnes sont deux à deux orthogonales, d'où

$$
[A^*A]=\begin{pmatrix}
\beta^2&0&0\\
0&\alpha^2&0\\
0&0&0
\end{pmatrix}.
$$

En prenant les racines positives ou nulles des coefficients diagonaux, on trouve

$$
\boxed{[\,|A|\,]=\begin{pmatrix}
|\beta|&0&0\\
0&|\alpha|&0\\
0&0&0
\end{pmatrix}}.
$$

## Deuxième partie

### Q5

#### Solution

Posons $F=(\ker U)^\perp$ et notons $P_F$ le projecteur orthogonal sur $F$.

**a)** Pour $x,y\in F$, les deux vecteurs $x+y$ et $x-y$ appartiennent encore à $F$. La polarisation donne

$$
\begin{aligned}
4\langle Ux,Uy\rangle
&=\|U(x+y)\|^2-\|U(x-y)\|^2\\
&=\|x+y\|^2-\|x-y\|^2\\
&=4\langle x,y\rangle.
\end{aligned}
$$

Donc **$U$ conserve le produit scalaire sur $F$.**

**b)** Puisque $U$ s'annule sur $F^\perp$, on peut remplacer $Ux$ et $Uy$ par $UP_Fx$ et $UP_Fy$. Par a), pour tous $x,y\in E$,

$$
\begin{aligned}
\langle U^*Ux,y\rangle
&=\langle UP_Fx,UP_Fy\rangle\\
&=\langle P_Fx,P_Fy\rangle\\
&=\langle P_Fx,y\rangle.
\end{aligned}
$$

Il vient

$$
\boxed{U^*U=P_F}.
$$

**c)** L'égalité $\ker U^*=(\operatorname{Im}U)^\perp$ suit de la définition de l'adjoint. Chaque $z\in\operatorname{Im}U$ s'écrit $z=Ux$ avec $x\in F$, puisque $U=UP_F$. D'après b),

$$
U^*z=x.
$$

Puisque $\|Ux\|=\|x\|$ sur $F$, cela prouve que $U^*$ est partiellement isométrique. Sur $\operatorname{Im}U$, l'endomorphisme $UU^*$ fixe $z$ puisque $UU^*z=Ux$. Il s'annule sur $(\operatorname{Im}U)^\perp$. On a ainsi

$$
\boxed{UU^*=P_{\operatorname{Im}U}}.
$$

### Q6

#### Solution

Supposons que $P=U^*U$ soit un projecteur. Il est symétrique d'après Q3a), donc orthogonal. Son noyau est $\ker U$, toujours d'après Q3a). Il fixe donc chaque $x\in(\ker U)^\perp$. Pour un tel $x$,

$$
\begin{aligned}
\|Ux\|^2
&=\langle Px,x\rangle\\
&=\|x\|^2.
\end{aligned}
$$

**L'endomorphisme $U$ est partiellement isométrique.**

### Q7

#### Solution

En dimension $n\ge 2$, prenons deux vecteurs orthonormés $e_1,e_2$ et posons $w=(e_1+e_2)/\sqrt{2}$. Soient $P$ et $Q$ les projecteurs orthogonaux sur les droites engendrées par $e_1$ et $w$, respectivement. Chacun est partiellement isométrique puisqu'il fixe l'orthogonal de son noyau. Pour tout $x\in E$,

$$
PQx=\frac{\langle x,w\rangle}{\sqrt{2}}e_1.
$$

Le noyau de $PQ$ est donc $w^\perp$. Or $w$ est unitaire et

$$
\|PQw\|=\frac{1}{\sqrt{2}}.
$$

**Ainsi le produit $PQ$ n'est pas partiellement isométrique.** En dimension $1$, les seuls endomorphismes partiellement isométriques sont les multiplications par $0$, $1$ et $-1$, qui sont stables par produit.

### Q8

#### Solution

**a)** Écrivons $S=|A|$. Pour tout $x\in E$,

$$
\begin{aligned}
\|Sx\|^2
&=\langle S^2x,x\rangle\\
&=\|Ax\|^2.
\end{aligned}
$$

En particulier $\ker S=\ker A$. Sur $\operatorname{Im}A$, posons

$$
U(Ax)=Sx.
$$

Si $Ax=Ay$, alors $x-y\in\ker A$ et donc $Sx=Sy$. La définition est ainsi indépendante du choix de l'antécédent. Elle donne une application linéaire qui conserve la norme sur $\operatorname{Im}A$. Prolongeons-la par zéro sur $(\operatorname{Im}A)^\perp$. Comme la restriction à $\operatorname{Im}A$ est injective, le noyau de $U$ est exactement $(\operatorname{Im}A)^\perp$. Ainsi $U$ est partiellement isométrique et vérifie

$$
\boxed{UA=|A|}.
$$

$$
\boxed{(\ker U)^\perp=\operatorname{Im}A}.
$$

D'après Q5b), $U^*U$ est le projecteur orthogonal sur $\operatorname{Im}A$. Ce projecteur fixe chaque $Ax$, d'où

$$
\boxed{U^*UA=A}.
$$

**b)** La relation $UA=|A|$ fixe $U$ sur $\operatorname{Im}A$. La seconde condition fixe son noyau, donc son action nulle sur $(\operatorname{Im}A)^\perp$. **La somme directe de ces deux sous-espaces assure l'unicité de $U$.**

### Q9

#### Solution

Avec les notations de Q4, la matrice de $A$ montre que $Ae_1=\beta e_2$ et $Ae_2=\alpha e_1$. Comme $\alpha$ et $\beta$ sont non nuls, l'image de $A$ est le plan engendré par $e_1$ et $e_2$, et $Ue_3=0$. En appliquant $UA=|A|$ à $e_1$, puis à $e_2$, on obtient

$$
Ue_2=\frac{|\beta|}{\beta}e_1.
$$

$$
Ue_1=\frac{|\alpha|}{\alpha}e_2.
$$

La matrice cherchée, obtenue en rangeant ces images par colonnes, est

$$
\boxed{[U]=\begin{pmatrix}
0&\beta/|\beta|&0\\
\alpha/|\alpha|&0&0\\
0&0&0
\end{pmatrix}}.
$$

## Troisième partie

### Q10

#### Solution

**a)** Dans une base orthonormée $(e_i)$, notons $t_{ij}$ les coefficients de $T$. Pour $i<j$, soit $R_\theta$ la rotation d'angle $\theta$ dans le plan orienté par $(e_i,e_j)$, qui fixe son orthogonal. En calculant les deux termes diagonaux modifiés, on obtient

$$
\operatorname{Tr}(R_\theta T)-\operatorname{Tr}T
= (\cos\theta-1)(t_{ii}+t_{jj}) + \sin\theta(t_{ij}-t_{ji}).
$$

La fonction de $\theta$ à gauche atteint son maximum en $0$. Sa dérivée en $0$ s'annule, d'où $t_{ij}=t_{ji}$. Cette égalité vaut pour tout couple $i<j$, donc **$T$ est symétrique**, y compris en dimension $1$.

**b)** Pour tout vecteur unitaire $x$, notons $P_x$ le projecteur orthogonal sur $\mathbb R x$. La réflexion $I_E-2P_x$ est orthogonale. L'hypothèse donne

$$
\operatorname{Tr}T-2\operatorname{Tr}(P_xT)\leq \operatorname{Tr}T.
$$

Dans une base orthonormée commençant par $x$, le seul terme diagonal éventuellement non nul de $P_xT$ vaut $\langle Tx,x\rangle$. Ainsi, $\langle Tx,x\rangle\geq 0$ pour tout $x$ unitaire. Par homogénéité, **$T$ est positif**.

### Q11

#### Solution

D'après les Q5 et Q6, l'ensemble $G$ est défini par les deux équations

$$
(V^*V)^2=V^*V.
$$

$$
V^*VA=A.
$$

Ces équations polynomiales en les coefficients de $V$ donnent un ensemble fermé. De plus, tout $V$ partiellement isométrique est contractant. En effet, décomposons $x=x_0+x_1$ suivant $\ker V$ et $(\ker V)^\perp$. Comme $Vx=Vx_1$,

$$
\begin{aligned}
\lVert Vx\rVert &= \lVert x_1\rVert \\
&\leq \lVert x\rVert.
\end{aligned}
$$

Chaque coefficient de $V$ est donc de valeur absolue au plus $1$ en base orthonormée. Ainsi, $G$ est compact. Il contient $I_E$, et $f$ est continue puisque linéaire en les coefficients de $V$. **La fonction $f$ est bornée et atteint son maximum sur $G$.**

Soit $V_0$ un maximiseur. Pour tout automorphisme orthogonal $R$, on a

$$
(RV_0)^*(RV_0)=V_0^*V_0.
$$

Il en résulte que $RV_0\in G$, donc

$$
\operatorname{Tr}(RV_0A)\leq \operatorname{Tr}(V_0A).
$$

La Q10 montre que $T=V_0A$ est symétrique positif. De plus,

$$
\begin{aligned}
T^2 &= T^*T \\
     &= A^*V_0^*V_0A \\
     &= A^*A.
\end{aligned}
$$

L'unicité de la racine carrée symétrique positive donne

$$
\boxed{V_0A=|A|}.
$$

### Q12

#### Solution

**a)** Par cyclicité de la trace,

$$
\operatorname{Tr}(V^*AV)=\operatorname{Tr}(AVV^*).
$$

D'après la Q5c, $VV^*$ est le projecteur orthogonal sur $\operatorname{Im}V$. Soit $(e_i)$ une base orthonormée dont les $r$ premiers vecteurs forment une base de $\operatorname{Im}V$. Comme tous les $\langle Ae_i,e_i\rangle$ sont positifs ou nuls,

$$
\begin{aligned}
\operatorname{Tr}(AVV^*) &= \sum_{i=1}^r \langle Ae_i,e_i\rangle \\
&\leq \sum_{i=1}^n \langle Ae_i,e_i\rangle \\
&= \operatorname{Tr}A.
\end{aligned}
$$

**b)** Posons $S=A^{1/2}$ et prenons une base orthonormée $(e_i)$. Écrivons $A=S^2$ dans la trace et faisons passer $UV$ puis $S$ de l’autre côté du produit scalaire. On obtient

$$
\operatorname{Tr}(UVA)=\sum_{i=1}^n\langle S e_i,S V^*U^*e_i\rangle.
$$

Cauchy–Schwarz dans $E^n$ donne

$$
\operatorname{Tr}(UVA)
\leq
\left(\sum_{i=1}^n\lVert S e_i\rVert^2\right)^{1/2}
\left(\sum_{i=1}^n\lVert S V^*U^*e_i\rVert^2\right)^{1/2}.
$$

La première somme vaut $\operatorname{Tr}A$. La seconde vaut $\operatorname{Tr}(UVAV^*U^*)$. L'endomorphisme $VAV^*$ est symétrique positif, car sa forme quadratique en $x$ vaut $\langle AV^*x,V^*x\rangle$. La Q12a appliquée à $U^*$ avec $VAV^*$, puis à $V^*$ avec $A$, donne

$$
\begin{aligned}
\operatorname{Tr}(UVAV^*U^*) &\leq \operatorname{Tr}(VAV^*) \\
&\leq \operatorname{Tr}A.
\end{aligned}
$$

Comme $\operatorname{Tr}A\geq 0$, il vient

$$
\boxed{\operatorname{Tr}(UVA)\leq\operatorname{Tr}A}.
$$

### Q13

#### Solution

Pour tout $A\in\operatorname{End}E$, posons

$$
\boxed{N(A)=\operatorname{Tr}|A|}.
$$

Les valeurs propres de $|A|$ sont positives ou nulles. Ainsi $N(A)\geq0$, avec égalité seulement si $|A|=0$. Or $\ker |A|=\ker A$, donc cela équivaut à $A=0$. La Q3b donne, pour tout réel $k$,

$$
N(kA)=|k|N(A).
$$

Pour tout endomorphisme $X$, notons $U_X$ l'isométrie partielle de la Q8. On a $|X|=U_X X$ et $X=U_X^*|X|$. Pour $A,B\in\operatorname{End}E$, on en déduit

$$
\begin{aligned}
N(A+B) &= \operatorname{Tr}\bigl(U_{A+B}(A+B)\bigr) \\
&= \operatorname{Tr}(U_{A+B}U_A^*|A|)
 + \operatorname{Tr}(U_{A+B}U_B^*|B|) \\
&\leq \operatorname{Tr}|A|+\operatorname{Tr}|B|.
\end{aligned}
$$

La dernière inégalité découle de la Q12b, puisque $U_A^*$ et $U_B^*$ sont partiellement isométriques. Ainsi, **$N$ est une norme**. Si $A$ est symétrique positif, alors $A$ est lui-même la racine carrée symétrique positive de $A^*A$. On a donc **$N(A)=\operatorname{Tr}A$**.

## Bilan

L’endomorphisme $|A|$ est la racine carrée symétrique positive de $A^*A$. Il s’obtient aussi comme produit $UA$, où $U$ est l’unique isométrie partielle dont l’orthogonal du noyau est $\operatorname{Im}A$ et qui vérifie cette égalité. Les inégalités de trace donnent la norme $A\mapsto\operatorname{Tr}|A|$, qui coïncide avec la trace sur les endomorphismes symétriques positifs.
