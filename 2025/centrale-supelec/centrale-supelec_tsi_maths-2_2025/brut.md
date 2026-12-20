# Centrale-Supélec TSI — Maths 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8cf55d5fefe782c270c2c23127778ddc722c4fc3#diff-494be516f9ad7c2c52ff167b7c1ef32980670f5ec9b8dfd267f6051fc245baa6) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3539a225c7a68808bb53aec147f51af1cd937e9f#diff-494be516f9ad7c2c52ff167b7c1ef32980670f5ec9b8dfd267f6051fc245baa6) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. Ses 48 questions relient trois problèmes : décrire l’orthogonal de l’image d’une matrice, calculer une projection orthogonale, puis ajuster une droite à des observations par la méthode des moindres carrés. La dernière partie étudie l’espérance des coefficients estimés. On identifie $M_{r,1}(\mathbb R)$ à l’espace euclidien $\mathbb R^r$ des vecteurs colonnes.

## Partie A – L’égalité $(\operatorname{Im} A)^\perp=\ker(A^\top)$

### Q1
#### Solution

Pour que $AE_j$ soit défini, $E_j$ doit appartenir à $M_{p,1}(\mathbb R)$, et non à $M_{n,1}(\mathbb R)$ comme indiqué dans la question. On prend **le $j$-ième vecteur de la base canonique de $\mathbb R^p$** : sa seule coordonnée non nulle vaut $1$ en position $j$. Alors $AE_j=C_j$.

Chaque $C_j$ appartient donc à l’image. Réciproquement, pour $Z$ de coordonnées $z_1,\ldots,z_p$, on a $AZ=\sum_{j=1}^p z_jC_j$. Ainsi
$$\boxed{\operatorname{Im} A=\operatorname{Vect}(C_1,\ldots,C_p)}.$$

### I – Un premier exemple

### Q2
#### Solution

On a $C_3=C_2$. Les colonnes $C_1,C_2,C_4$ sont indépendantes car
$$\det\begin{pmatrix}1&1&1\\0&1&1\\1&0&1\end{pmatrix}=1.$$
Ainsi **$(C_1,C_2,C_4)$ est une base de l’image de $A$, qui est égale à $\mathbb R^3$.**

### Q3
#### Solution

D’après Q2, l’orthogonal de l’image est réduit à zéro. Pour $X=(x,y,z)^\top$, on a
$$A^\top X=\begin{pmatrix}x+z\\x+y\\x+y\\x+y+z\end{pmatrix}.$$
Si cette colonne est nulle, la différence entre la dernière et la deuxième coordonnée donne $z=0$, puis la première donne $x=0$ et la deuxième $y=0$. **Les deux espaces sont donc égaux à $\{0\}$.**

### II – Une démonstration

### Q4
#### Solution

La matrice $X^\top Y$ est d’ordre $1$, donc égale à sa transposée. Or cette transposée est $Y^\top X$. Ainsi $\boxed{X^\top Y=Y^\top X}$.

### Q5
#### Solution

En prenant $Y=X$ dans l’hypothèse, on obtient $\|X\|^2=0$. La norme euclidienne ne s’annule qu’en zéro, donc **$X=0$.**

### Q6
#### Solution

Le produit $X^\top AZ$ est un scalaire. En le transposant et en renversant l’ordre des facteurs, on obtient
$$\boxed{X^\top AZ=Z^\top A^\top X}.$$

### Q7
#### Solution

Si $A^\top X=0$, Q6 donne $X^\top AZ=0$ pour tout $Z\in\mathbb R^p$. Réciproquement, si cette dernière condition est vérifiée, Q6 appliquée à $Z=A^\top X$ donne $\|A^\top X\|^2=0$. D’où
$$\boxed{A^\top X=0\ \Longleftrightarrow\ \forall Z\in\mathbb R^p,\ X^\top AZ=0}.$$

### Q8
#### Solution

Appartenir à $(\operatorname{Im} A)^\perp$ signifie être orthogonal à tous les $AZ$ lorsque $Z$ parcourt $\mathbb R^p$. D’après Q7, c’est exactement la condition $A^\top X=0$. Ainsi
$$\boxed{(\operatorname{Im} A)^\perp=\ker(A^\top)}.$$

### III – Une application

### Q9
#### Solution

Dans un espace euclidien, un sous-espace et son orthogonal sont supplémentaires. Pour $F=\operatorname{Im} A$, Q8 donne donc la **somme directe orthogonale**
$$\mathbb R^n=\ker(A^\top)\oplus\operatorname{Im} A.$$

### Q10
#### Solution

En appliquant Q8 à $A^\top$, on obtient $(\operatorname{Im} A^\top)^\perp=\ker A$. Par conséquent,
$$\boxed{\mathbb R^n=\ker A\oplus\operatorname{Im} A^\top}.$$

### Q11
#### Solution

Par Q9, on peut écrire $X=X'+Y$ avec $X'\in\ker(A^\top)$ et $Y\in\operatorname{Im} A$. Il existe $Z\in\mathbb R^n$ tel que $Y=AZ$. Par Q10, écrivons $Z=K+X''$ avec $K\in\ker A$ et $X''\in\operatorname{Im} A^\top$. Alors $AZ=AX''$, d’où la **décomposition demandée**
$$X=X'+AX''.$$

### Q12
#### Solution

Soient $X,Y\in\mathbb R^n$ et $\lambda,\mu\in\mathbb R$. Avec les décompositions de Q11,
$$\lambda X+\mu Y=(\lambda X'+\mu Y')+A(\lambda X''+\mu Y'').$$
Les deux combinaisons entre parenthèses appartiennent respectivement à $\ker(A^\top)$ et à $\operatorname{Im} A^\top$. Par unicité du couple, $u(\lambda X+\mu Y)=\lambda u(X)+\mu u(Y)$. À valeurs dans $\mathbb R^n$, **$u$ est un endomorphisme de $\mathbb R^n$.**

### Q13
#### Solution

Le vecteur $AX''$ appartient à $\operatorname{Im} A$. De plus, $X-AX''=X'$ appartient à $\ker(A^\top)$, orthogonal de cette image d’après Q8. Ces deux propriétés caractérisent le projeté orthogonal :
$$p_{\operatorname{Im} A}(X)=AX''.$$
Comme $X''=BX$, **$AB$ est la matrice de la projection orthogonale sur $\operatorname{Im} A$.**

### Q14
#### Solution

Écrivons $X=K+Z$ suivant Q10, avec $K\in\ker A$ et $Z\in\operatorname{Im} A^\top$. Cette décomposition étant orthogonale, $Z$ est le projeté de $X$ sur $\operatorname{Im} A^\top$.

Or $AX=0+AZ$ est la décomposition de Q11 pour le vecteur $AX$, avec $0\in\ker(A^\top)$. Son unicité donne $u(AX)=Z$. Ainsi **$BA$ est la matrice de la projection orthogonale sur $\operatorname{Im} A^\top$.**

### IV – Un deuxième exemple

### Q15
#### Solution

Pour $1\le k<n$, la matrice donnée vérifie $Ae_k=e_{k+1}/k$, et $Ae_n=0$. Les colonnes non nulles engendrent donc $\operatorname{Vect}(e_2,\ldots,e_n)$. De même, $A^\top e_{k+1}=e_k/k$ et $A^\top e_1=0$, donc l’image de $A^\top$ est $\operatorname{Vect}(e_1,\ldots,e_{n-1})$. **Chaque rang vaut $n-1$.**

### Q16
#### Solution

La base canonique étant orthonormée, l’orthogonal de $\operatorname{Vect}(e_2,\ldots,e_n)$ est $\operatorname{Vect}(e_1)$. Par Q8, c’est également $\ker(A^\top)$. **Une base de chacun des deux espaces est $(e_1)$.**

### Q17
#### Solution

Posons $Z=\sum_{k=1}^{n-1}k x_{k+1}e_k$. Ce vecteur appartient à $\operatorname{Im} A^\top$ d’après Q15. De plus,
$$AZ=\sum_{k=1}^{n-1}x_{k+1}e_{k+1}.$$
Il reste $X-AZ=x_1e_1\in\ker(A^\top)$. Par unicité dans Q11,
$$\boxed{u(X)=\sum_{k=1}^{n-1}k x_{k+1}e_k}.$$

### Q18
#### Solution

D’après Q17, $u(e_1)=0$ et $u(e_{k+1})=k e_k$ pour $1\le k<n$. La **matrice de $u$** est donc
$$B=\begin{pmatrix}
0&1&0&\cdots&0\\
0&0&2&\ddots&\vdots\\
\vdots&\ddots&\ddots&\ddots&0\\
\vdots&&\ddots&0&n-1\\
0&\cdots&\cdots&0&0
\end{pmatrix}.$$
Autrement dit, $B_{k,k+1}=k$ pour $1\le k<n$ et tous les autres coefficients sont nuls.

### Q19
#### Solution

Pour $k<n$, on a $BAe_k=B(e_{k+1}/k)=e_k$. De plus, $BAe_n=0$. Ainsi
$$\boxed{BA=\operatorname{diag}(1,\ldots,1,0)}.$$
Dans la base canonique orthonormée, cette matrice conserve les composantes sur $\operatorname{Im} A^\top$ et annule la composante sur son orthogonal $\operatorname{Vect}(e_n)$, ce qui vérifie Q14.

## Partie B – Une expression de la matrice d’un projecteur orthogonal dans une base quelconque

### Q20
#### Solution

Si $AX=0$, les coordonnées de $X$ vérifient $\sum_{j=1}^k x_jf_j=0$. Les $f_j$ formant une base de $F$, ils sont indépendants : tous les $x_j$ sont nuls. Ainsi $\boxed{\ker A=\{0\}}$.

### Q21
#### Solution

Pour $X\in\ker(A^\top A)$, on a
$$\|AX\|^2=X^\top(A^\top AX)=0.$$
Donc **$\|AX\|=0$**, ce qui impose $AX=0$, puis **$X=0$** par Q20.

### Q22
#### Solution

La matrice $A^\top A$ est carrée d’ordre $k$ et son noyau est nul d’après Q21. **Elle est donc inversible.**

### Q23
#### Solution

L’image de $A$ est engendrée par ses colonnes d’après Q1. Or ces colonnes forment une base de $F$. Donc $\boxed{\operatorname{Im} A=F}$.

### Q24
#### Solution

Puisque $p_F(X)\in F$, Q23 donne un $Y\in\mathbb R^k$ tel que $p_F(X)=AY$. Le résidu $X-p_F(X)$ appartient à $F^\perp$, égal à $\ker(A^\top)$ par Q8. Ainsi **$p_F(X)=AY$ et $X-AY\in\ker(A^\top)$.**

### Q25
#### Solution

La deuxième propriété de Q24 s’écrit $A^\top A Y=A^\top X$. Par Q22, elle donne $Y=(A^\top A)^{-1}A^\top X$. En reportant dans $p_F(X)=AY$, on obtient, dans la base canonique de $\mathbb R^p$,
$$\boxed{\operatorname{Mat}(p_F)=A(A^\top A)^{-1}A^\top}.$$

## Partie C – Régression linéaire simple

On note $x=(x_1,x_2)^\top$ et on écrit aussi $g(x)$ pour $g(x_1,x_2)$. Les colonnes de $A$ sont le vecteur $u$ de coordonnées toutes égales à $1$ et le vecteur $a$ des entrées.

### I – Minimisation de $g$ sur un exemple

### Q26
#### Solution

Les trois composantes de $Ax-b$ donnent
$$\begin{aligned}
g(x_1,x_2)
&=(x_1+x_2-1)^2+(x_1-x_2-2)^2+(x_1-3)^2\\
&=3x_1^2+2x_2^2-12x_1+2x_2+14.
\end{aligned}$$
**La fonction $g$ est de classe $C^1$ sur $\mathbb R^2$** car elle est polynomiale.

### Q27
#### Solution

En dérivant le polynôme de Q26, on trouve
$$\begin{aligned}
\partial_1 g(x_1,x_2)&=6x_1-12,\\
\partial_2 g(x_1,x_2)&=4x_2+2.
\end{aligned}$$

### Q28
#### Solution

Les deux dérivées s’annulent simultanément si et seulement si $x_1=2$ et $x_2=-1/2$. **L’unique point critique est $(2,-1/2)$.**

### Q29
#### Solution

La mise sous forme canonique donne
$$\boxed{g(x_1,x_2)=3(x_1-2)^2+2(x_2+1/2)^2+\tfrac32}.$$
Les coefficients des deux carrés sont strictement positifs. **Le minimum vaut $3/2$ et n’est atteint qu’en $(2,-1/2)$.**

### II – Minimisation de $g$ via une projection orthogonale

### Q30
#### Solution

La $i$-ième composante de $Ax-b$ est $x_1+a_ix_2-b_i$. Par définition de la norme,
$$\begin{aligned}
g(x_1,x_2)&=\sum_{i=1}^n(x_1+a_ix_2-b_i)^2\\
&=\sum_{i=1}^n b_i^2-2\sum_{i=1}^n(x_1+a_ix_2)b_i+\sum_{i=1}^n(x_1+a_ix_2)^2.
\end{aligned}$$
**$g$ est de classe $C^1$ sur $\mathbb R^2$**, comme polynôme.

### Q31
#### Solution

Notons $r_i=x_1+a_ix_2-b_i$. Ses dérivées partielles sont $1$ et $a_i$, respectivement. En dérivant la somme des $r_i^2$, on obtient le **gradient**
$$\nabla g(x_1,x_2)=2\begin{pmatrix}\sum_{i=1}^n r_i\\ \sum_{i=1}^n a_i r_i\end{pmatrix}.$$

### Q32
#### Solution

Les deux lignes de $A^\top$ sont $u^\top$ et $a^\top$. Appliquées à $Ax-b$, elles donnent les deux sommes de Q31. En développant $2A^\top(Ax-b)$, on trouve
$$\boxed{\nabla g(x_1,x_2)=-2A^\top b+2A^\top A x}.$$

### Q33
#### Solution

Les colonnes $u$ et $a$ ne sont pas colinéaires : elles forment une base de $\operatorname{Im} A$. Q22 s’applique, donc **$A^\top A$ est inversible.**

### Q34
#### Solution

D’après Q30, $g$ est de classe $C^1$ sur l’ouvert $\mathbb R^2$. Son gradient s’annule donc en tout extremum. D’après Q32, la colonne $\alpha=(\alpha_1,\alpha_2)^\top$ vérifie alors $A^\top A\alpha=A^\top b$. Par Q33,
$$\boxed{\alpha=(A^\top A)^{-1}A^\top b}.$$

### Q35
#### Solution

Définissons $\alpha$ par la formule de Q34. Pour $F=\operatorname{Im} A$, la formule de projection de Q25, appliquée à $b$, donne
$$\boxed{p_F(b)=A\alpha}.$$

### Q36
#### Solution

Le résidu $b-A\alpha$ est orthogonal à $F$, tandis que $A(x-\alpha)\in F$. Par Pythagore,
$$g(x)=g(\alpha)+\|A(x-\alpha)\|^2.$$
Ainsi **$g(\alpha)$ est le minimum de $g$**. L’égalité $g(x)=g(\alpha)$ n’a lieu que pour $x=\alpha$, car les colonnes de $A$ sont indépendantes.

### III – Une autre expression de la solution du problème de minimisation de $g$

Dans les sommes sans bornes de cette sous-partie, $i$ varie de $1$ à $n$.

### Q37
#### Solution

En développant puis en utilisant les définitions des deux moyennes,
$$\begin{aligned}
S_{a,b}&=\sum_i a_ib_i-m_b\sum_i a_i-m_a\sum_i b_i+n m_a m_b\\
&=\sum_i a_ib_i-n m_a m_b.
\end{aligned}$$

### Q38
#### Solution

Les composantes de $a-m_a u$ sont les $a_i-m_a$. La somme de leurs carrés est $S_{a,a}$, donc
$$\boxed{S_{a,a}=\|a-m_a u\|^2}.$$

### Q39
#### Solution

Si $S_{a,a}=0$, Q38 impose $a=m_a u$, contrairement à la non-colinéarité supposée. On a donc **$S_{a,a}>0$.**

### Q40
#### Solution

Les produits scalaires des colonnes de $A$ donnent
$$A^\top A=\begin{pmatrix}n&\sum_i a_i\\ \sum_i a_i&\sum_i a_i^2\end{pmatrix}.$$
Son déterminant est $n\sum_i a_i^2-(\sum_i a_i)^2$, soit $n S_{a,a}$ par Q37 appliquée à $b=a$. Il est strictement positif par Q39. **La matrice est inversible**, d’inverse
$$(A^\top A)^{-1}=\frac{1}{nS_{a,a}}\begin{pmatrix}\sum_i a_i^2&-\sum_i a_i\\-\sum_i a_i&n\end{pmatrix}.$$
En effet, le produit de $A^\top A$ par la matrice entre parenthèses vaut $nS_{a,a}I_2$ : ses deux coefficients diagonaux sont égaux au déterminant et les deux autres sont nuls.

### Q41
#### Solution

Les coordonnées de $A^\top b$ sont $\sum_i b_i$ et $\sum_i a_ib_i$. La deuxième ligne de l’inverse de Q40 donne
$$\begin{aligned}
\alpha_2&=\frac{n\sum_i a_ib_i-(\sum_i a_i)(\sum_i b_i)}{nS_{a,a}}\\
&=\frac{S_{a,b}}{S_{a,a}}.
\end{aligned}$$
La première équation de $A^\top A\alpha=A^\top b$ s’écrit $n\alpha_1+(\sum_i a_i)\alpha_2=\sum_i b_i$. Ainsi
$$\boxed{\alpha_1=m_b-\alpha_2 m_a}.$$

### Q42
#### Solution

Les couples $(a_i,b_i)$ sont $(2,1),(1,2),(1,1),(-1,0),(-3,1)$. Les $a_i$ ne sont pas tous égaux, donc $a$ n’est pas colinéaire à $u$ et les résultats de la partie C s’appliquent.

Les moyennes sont $m_a=0$ et $m_b=1$. Comme $m_a=0$, on a $S_{a,a}=\sum_i a_i^2=16$ et $S_{a,b}=\sum_i a_i b_i=2$. Par Q41 et Q36, **le minimum est atteint uniquement au point**
$$\boxed{(\alpha_1,\alpha_2)=(1,1/8)}.$$

### IV – Espérance des estimateurs de l’argmin

### Q43
#### Solution

Les nombres $x_1,x_2,a_i$ sont déterministes et $\mathcal{E}_i$ est centrée. Par linéarité,
$$\boxed{\mathbb E[B_i]=x_1+x_2 a_i}.$$
Si l’on impose aussi, comme dans le texte, que les $B_i$ aient tous la même loi, leurs espérances sont égales. Les $a_i$ n’étant pas tous égaux, cela impose $x_2=0$. Les formules du modèle à erreurs centrées restent valables avec cette restriction.

### Q44
#### Solution

Ajouter une constante ne change pas la variance. Comme $\mathcal{E}_i$ a pour écart type $\sigma$, on obtient
$$\boxed{\operatorname{Var}(B_i)=\sigma^2}.$$

### Q45
#### Solution

Par linéarité de l’espérance et d’après Q43,
$$\begin{aligned}
\mathbb E[m_B]&=\frac1n\sum_{i=1}^n(x_1+x_2a_i)\\
&=x_1+x_2m_a.
\end{aligned}$$

### Q46
#### Solution

Pour chaque réalisation de $B$, le produit $(A^\top A)^{-1}A^\top B$ se calcule comme en Q41, avec les coordonnées réalisées de $B$ à la place des $b_i$. Comme $S_{a,a}>0$, on obtient les identités de variables aléatoires
$$\begin{aligned}
X_2&=\frac{S_{a,B}}{S_{a,a}},\\
X_1&=m_B-X_2m_a.
\end{aligned}$$

### Q47
#### Solution

La différence des espérances calculées en Q43 et Q45 donne $\mathbb E[B_i-m_B]=x_2(a_i-m_a)$. Ainsi
$$\begin{aligned}
\mathbb E[S_{a,B}]&=\sum_{i=1}^n(a_i-m_a)x_2(a_i-m_a)\\
&=x_2 S_{a,a}.
\end{aligned}$$
Le dénominateur de $X_2$ étant déterministe, $\boxed{\mathbb E[X_2]=x_2}$, soit zéro si l’on conserve l’hypothèse de même loi des $B_i$.

### Q48
#### Solution

Par Q45 à Q47,
$$\begin{aligned}
\mathbb E[X_1]&=\mathbb E[m_B]-m_a\mathbb E[X_2]\\
&=x_1+x_2m_a-m_a x_2\\
&=x_1.
\end{aligned}$$
**Les deux estimateurs sont sans biais.**

## Bilan

L’orthogonalité du résidu donne les équations normales $A^\top A\alpha=A^\top b$. Lorsque les colonnes de $A$ sont libres, leur solution est unique et $A\alpha$ est le projeté orthogonal de $b$ sur l’image de $A$. En régression simple, le centrage des entrées et des observations fournit la pente $S_{a,b}/S_{a,a}$ et l’ordonnée à l’origine $m_b-\alpha_2m_a$. Le centrage des erreurs assure l’absence de biais.
