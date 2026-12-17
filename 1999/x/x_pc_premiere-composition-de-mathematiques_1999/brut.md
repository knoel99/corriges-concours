# X PC — Première composition de mathématiques 1999 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie la somme parallèle de deux matrices symétriques positives à partir d'un problème de minimisation. La première partie relie le spectre d'une matrice symétrique aux extrema de sa forme quadratique et établit un résultat de minimisation. La deuxième construit la somme parallèle et l'interprète comme une résistance généralisée. La troisième en déduit des inégalités de formes quadratiques, de traces et de valeurs propres.

## Première partie — Propriétés des matrices symétriques

### Q1

#### Solution

La sphère unité $S$ est non vide puisque $n\ge 1$. Elle est fermée comme image réciproque de $\{1\}$ par la norme et elle est bornée. Elle est donc compacte dans $\mathbb R^n$.

La fonction $q_M$ est polynomiale en les coordonnées de $x$, donc continue. **Elle est bornée sur $S$ et y atteint ses deux bornes.**

### Q2

#### Solution

Par le théorème spectral, il existe une base orthonormée $(e_1,\ldots,e_n)$ de vecteurs propres de $M$, associés aux valeurs propres $\lambda_1,\ldots,\lambda_n$. Pour $x=\sum_{k=1}^n x_ke_k$ dans $S$, on a

$$
q_M(x)=\sum_k\lambda_kx_k^2.
$$

Les coefficients $x_k^2$ sont positifs ou nuls et leur somme vaut $1$. Par conséquent, $q_M(x)$ est compris entre $\lambda_{\min}(M)$ et $\lambda_{\max}(M)$. Chacune de ces bornes est atteinte en prenant un vecteur propre unitaire associé à la valeur propre correspondante. Ainsi

$$
\boxed{\alpha=\lambda_{\min}(M).}
$$

$$
\boxed{\beta=\lambda_{\max}(M).}
$$

### Q3

#### Solution

**a)** Pour $x\ne 0$, l'homogénéité donne

$$
q_M(x)=\lVert x\rVert^2 q_M\!\left(\frac{x}{\lVert x\rVert}\right).
$$

Il suffit donc de tester la positivité de $q_M$ sur $S$. D'après Q2, **$M$ est positive si et seulement si $\lambda_{\min}(M)\ge 0$.**

**b)** Si $\lambda_{\min}(M)>0$, la même identité donne $q_M(x)>0$ pour tout $x\ne 0$. Réciproquement, si $M$ est définie positive, $q_M$ est strictement positive au point de $S$ où elle atteint son minimum.

**$M$ est définie positive si et seulement si $\lambda_{\min}(M)>0$.**

**c)** Une matrice positive a toutes ses valeurs propres positives ou nulles. Elle est inversible exactement lorsque aucune d'elles n'est nulle. D'après b), **$M$ est définie positive si et seulement si elle est positive et inversible.**

### Q4

#### Solution

**a)** La symétrie de $M$ donne, pour tous $x,h\in\mathbb R^n$,

$$
\mathrm df_M(x)[h]=2(Mx+c\mid h).
$$

La différentielle est nulle exactement lorsque $Mx+c=0$. Comme $M$ est inversible par Q3c, **l'unique point critique** est

$$
\boxed{x_0=-M^{-1}c.}
$$

**b)** Développons $f_M(x_0+h)-f_M(x_0)$ pour $h\in\mathbb R^n$. Le terme linéaire en $h$ est nul, puisque $Mx_0+c=0$. Il reste

$$
f_M(x_0+h)-f_M(x_0)=q_M(h).
$$

Ce terme est positif ou nul et ne s'annule que pour $h=0$. La borne inférieure est donc atteinte uniquement en $x_0$ et vaut

$$
\boxed{\inf_{x\in\mathbb R^n} f_M(x)=r-(c\mid M^{-1}c).}
$$

## Deuxième partie — L’addition parallèle

### Q5

#### Solution

**a)** La contrainte impose $z=x-y$. On complète le carré

$$
ay^2+b(x-y)^2=(a+b)\left(y-\frac{bx}{a+b}\right)^2+\frac{ab}{a+b}x^2.
$$

Comme $a+b>0$, **le minimum vaut $(a//b)x^2$.**

**b)** Le carré s'annule pour une seule valeur de $y$. L'unique couple réalisant le minimum est

$$
\boxed{(y_0,z_0)=\left(\frac{b}{a+b}x,\frac{a}{a+b}x\right).}
$$

**c)** Les deux branches ont la même tension $U$. La loi d'Ohm impose $ay=bz$, tandis que la loi des nœuds impose $y+z=x$. Le couple de b) vérifie ces deux conditions et correspond à l'unique répartition physique. La tension est donnée par

$$
\boxed{U=(a//b)x.}
$$

La **résistance équivalente est $a//b$**. La puissance totale dissipée, $ay_0^2+bz_0^2$, est minimale parmi les répartitions de courant de somme $x$. Si une résistance est nulle, elle reçoit tout le courant et la tension commune est nulle.

### Q6

#### Solution

**a)** Posons $T=A+B$. Pour $x\ne 0$, le terme correspondant à une matrice définie positive dans $q_T(x)=q_A(x)+q_B(x)$ est strictement positif et l'autre est positif ou nul. Ainsi $T$ est définie positive, donc inversible. En utilisant $B=T-A$, on trouve

$$
AT^{-1}B=A-AT^{-1}A.
$$

Le membre de droite est symétrique. Par transposition, puis en écrivant $A=T-B$, on obtient

$$
BT^{-1}A=AT^{-1}B.
$$

$$
BT^{-1}A=B-BT^{-1}B.
$$

**b)** Pour $x$ fixé, la quantité à minimiser est

$$
q_A(y)+q_B(x-y)=q_T(y)-2(Bx\mid y)+q_B(x).
$$

Par Q4, l'unique minimiseur est $y_0=T^{-1}Bx$. La valeur minimale est $q_B(x)-(Bx\mid T^{-1}Bx)$. Comme $B$ est symétrique, il s'agit de $q_M(x)$ avec

$$
\boxed{M=B-BT^{-1}B.}
$$

Cette matrice est symétrique car $B$ et $T^{-1}$ le sont. Pour tout $x$, la valeur minimale est la somme de deux quantités positives ou nulles. Ainsi **$M$ est positive**.

**c)** Notons $a$ et $b$ les uniques coefficients des matrices d'ordre un. Le produit de a) se réduit à $ab/(a+b)$. **La somme parallèle a pour seul coefficient $a//b$.**

### Q7

#### Solution

**a)** En échangeant $A$ et $B$ dans la formule de Q6, on obtient l'autre produit de Q6a. D'où **$A//B=B//A$.**

**b)** Si $A$ est définie positive, elle est inversible et l'on a $BA^{-1}+I=TA^{-1}$. En inversant ce produit, il vient

$$
\boxed{A//B=(BA^{-1}+I)^{-1}B.}
$$

**c)** Si $A$ et $B$ sont définies positives, $AT^{-1}B$ est un produit de matrices inversibles. Son inverse s'écrit

$$
(A//B)^{-1}=B^{-1}TA^{-1}.
$$

En remplaçant $T$ par $A+B$, on obtient $(A//B)^{-1}=B^{-1}+A^{-1}$. Par conséquent

$$
\boxed{A//B=(A^{-1}+B^{-1})^{-1}.}
$$

### Q8

#### Solution

**a)** Notons $a_i$ le coefficient diagonal de rang $i$ de la première matrice et $b_i$ celui de la seconde. Chaque somme $a_i+b_i$ est strictement positive puisque $A+B$ est définie positive. La formule de Q6 donne

$$
\boxed{A//B=\operatorname{diag}(a_1//b_1,\ldots,a_n//b_n).}
$$

**b)** Soit $E_\lambda$ un espace propre de $A$. La commutation donne $A(Bu)=\lambda Bu$ pour $u\in E_\lambda$. L'espace $E_\lambda$ est donc stable par $B$.

La restriction de $B$ à $E_\lambda$ est symétrique pour le produit scalaire induit et admet une base orthonormée de vecteurs propres. Les espaces propres de $A$ étant orthogonaux, la réunion de ces bases donne une base orthonormée commune. **Dans cette base, $A//B$ est diagonale**, avec, sur chaque direction propre commune, la somme parallèle des deux valeurs propres correspondantes.

### Q9

#### Solution

Par Q6 et Q7c, $A//B$ est positive et inversible, donc définie positive. De plus, $B//C$ est positive par Q6. Les deux sommes parallèles de l'énoncé sont donc définies.

Fixons $x\in\mathbb R^n$. Notons $m(x)$ la borne inférieure du coût $q_A(u)+q_B(v)+q_C(w)$ sur les triplets de somme $x$.

Pour un couple $(s,w)$ de somme $x$, Q6b donne le coût minimal parmi les triplets tels que $u+v=s$. Ce coût vaut $q_{A//B}(s)+q_C(w)$. En le minimisant sur les couples de somme $x$, Q6b donne

$$
m(x)=q_{(A//B)//C}(x).
$$

On peut aussi fixer $(u,t)$ de somme $x$. On minimise alors d'abord sur les couples $(v,w)$ tels que $v+w=t$. Le coût minimal intérieur vaut alors $q_A(u)+q_{B//C}(t)$. En le minimisant sur les couples de somme $x$, on obtient

$$
m(x)=q_{A//(B//C)}(x).
$$

Les deux matrices symétriques ont donc la même forme quadratique. Par polarisation,

$$
\boxed{(A//B)//C=A//(B//C).}
$$

### Q10

#### Solution

D'après Q6b, l'égalité des formes quadratiques de l'énoncé n'est réalisée que pour le couple minimisant. Celui-ci est donné par

$$
\boxed{y_0=T^{-1}Bx.}
$$

En soustrayant cette expression de $x$ et en utilisant $T=A+B$, on obtient

$$
\boxed{z_0=T^{-1}Ax.}
$$

On a bien $y_0+z_0=x$. Par les deux expressions du produit établies en Q6a,

$$
Ay_0=(A//B)x.
$$

$$
Bz_0=(A//B)x.
$$

**Le couple ainsi obtenu est l'unique solution des trois conditions.**

### Q11

#### Solution

Pour deux réseaux en parallèle, le courant total se répartit suivant $I=I_1+I_2$ et les tensions correspondantes des deux branches sont communes. D'après Q10, l'unique partage qui satisfait la loi d'Ohm généralisée avec cette tension commune vérifie

$$
\boxed{U=(A//B)I.}
$$

En effet, Q10 fournit $AI_1=U$ et $BI_2=U$. Réciproquement, le partage du courant et l'égalité des tensions imposent $(A+B)I_1=BI$, qui fixe $I_1$ de façon unique. La puissance totale dissipée est

$$
P=(AI_1\mid I_1)+(BI_2\mid I_2).
$$

**Pour un courant total fixé, le partage physique minimise cette puissance.** La valeur minimale est $(U\mid I)$.

Q9 signifie que **trois réseaux montés en parallèle ont la même résistance généralisée équivalente quel que soit le regroupement**. On peut ainsi commencer par remplacer le premier et le deuxième réseau, ou le deuxième et le troisième, par leur parallèle équivalent.

## Troisième partie — Quelques propriétés de la somme parallèle

### Q12

#### Solution

On prolonge l'opération scalaire par la convention **$0//0=0$**. Elle conserve la formule de Q5a, puisque le coût est alors identiquement nul. Elle donne aussi le prolongement continu à l'origine, car $0\le ab/(a+b)\le\min(a,b)$ si $a+b>0$.

**a)** Pour $x$ fixé, on restreint les décompositions de Q6b à celles de la forme $y=tx$ et $z=(1-t)x$, où le paramètre parcourt les réels. On obtient

$$
q_{A//B}(x)\le\inf_{t\in\mathbb R}\bigl(t^2 q_A(x)+(1-t)^2q_B(x)\bigr).
$$

En appliquant Q5a au membre de droite avec courant total $1$, on trouve

$$
\boxed{q_{A//B}(x)\le q_A(x)//q_B(x).}
$$

**b)** Pour toute décomposition $y+z=x$, Q6b minore $q_A(y)+q_C(z)$ par $q_{A//C}(x)$. De même, Q6b minore $q_B(y)+q_D(z)$ par $q_{B//D}(x)$. En additionnant, on en déduit

$$
q_{A//C}(x)+q_{B//D}(x)\le q_{A+B}(y)+q_{C+D}(z).
$$

On minimise le membre de droite sur les décompositions de $x$. Comme $A+B$ est définie positive et $C+D$ positive, Q6b donne

$$
\boxed{q_{A//C}(x)+q_{B//D}(x)\le q_{(A+B)//(C+D)}(x).}
$$

En série, le courant vectoriel est le même dans les deux réseaux et leurs tensions s'ajoutent. La résistance généralisée équivalente est donc la somme ordinaire. Le membre de gauche est la puissance à courant fixé dans la mise en série des deux parallèles $A//C$ et $B//D$. Leurs partages internes sont libres de différer.

Le membre de droite est la puissance dans la mise en parallèle des deux séries $A+B$ et $C+D$. Le courant traversant $A$ traverse aussi $B$. Le courant traversant $C$ traverse aussi $D$. **Cette contrainte de partage commun ne peut que relever le minimum de puissance.**

**c)** Dans les deux formules suivantes, les sommes portent sur les indices de $1$ à $k$. Pour tout $t\in\mathbb R$, Q5a appliquée à chaque paire avec courant total $1$ donne

$$
\sum_i(\alpha_i//\beta_i)\le\left(\sum_i\alpha_i\right)t^2+\left(\sum_i\beta_i\right)(1-t)^2.
$$

En minimisant à droite et en appliquant encore Q5a, on obtient

$$
\boxed{\sum_i(\alpha_i//\beta_i)\le\left(\sum_i\alpha_i\right)//\left(\sum_i\beta_i\right).}
$$

**d)** Soit $(e_1,\ldots,e_n)$ une base orthonormée. Pour une matrice $N$, sa trace est la somme des $(Ne_i\mid e_i)$. On applique a) à chaque $e_i$, puis c) aux suites $(q_A(e_i))$ et $(q_B(e_i))$, constituées de réels positifs ou nuls. Il vient

$$
\operatorname{Tr}(A//B)\le \sum_i\bigl(q_A(e_i)//q_B(e_i)\bigr).
$$

$$
\boxed{\operatorname{Tr}(A//B)\le(\operatorname{Tr}A)//(\operatorname{Tr}B).}
$$

### Q13

#### Solution

**a)** Soit $v$ un vecteur propre commun, tel que $Av=av$ et $Bv=bv$. Alors $Tv=(a+b)v$ et $a+b>0$ puisque $T$ est définie positive.

En appliquant le produit $AT^{-1}B$ à $v$, on obtient

$$
\boxed{(A//B)v=(a//b)v.}
$$

**b)** Posons $a=\lambda_{\min}(A)$ et $b=\lambda_{\min}(B)$. Par Q2 et homogénéité, toute décomposition $x=y+z$ vérifie

$$
q_A(y)+q_B(z)\ge a\lVert y\rVert^2+b\lVert z\rVert^2.
$$

Le minimum du membre de droite à somme fixée est $(a//b)\lVert x\rVert^2$, d'après Q6 et Q8a appliquées à $aI$ et $bI$. Ces matrices satisfont bien les hypothèses, car l'une au moins de $a$ et $b$ est strictement positive. Il suit que, pour tout $x$,

$$
q_{A//B}(x)\ge(a//b)\lVert x\rVert^2.
$$

En prenant le minimum sur la sphère unité et en utilisant Q2, on conclut

$$
\boxed{\lambda_{\min}(A//B)\ge\lambda_{\min}(A)//\lambda_{\min}(B).}
$$

**c)** **L'inégalité peut être stricte.** Prenons

$$
A=\begin{pmatrix}1&0\\0&2\end{pmatrix}.
$$

$$
B=\begin{pmatrix}2&0\\0&1\end{pmatrix}.
$$

Les deux valeurs propres minimales valent $1$. Par Q8a, $A//B=\frac23 I_2$. Or

$$
\lambda_{\min}(A)//\lambda_{\min}(B)=\frac12.
$$

La valeur propre minimale de $A//B$, égale à $\frac23$, est donc strictement supérieure au membre de droite.

## Bilan

La réduction orthogonale contrôle les formes quadratiques par les valeurs propres extrêmes. La minimisation sous une contrainte de somme construit la résistance équivalente et détermine le partage des courants. Elle donne aussi l'associativité par regroupement des variables, les inégalités de Q12 par restriction des choix, et la borne spectrale de Q13 par minoration du coût.
