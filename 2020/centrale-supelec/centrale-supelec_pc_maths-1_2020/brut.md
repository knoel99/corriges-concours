# Centrale-Supélec PC — Maths 1 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures avec calculatrice autorisée, porte sur l'étude de certaines matrices symplectiques. Les parties I à III caractérisent ces matrices en dimension deux, étudient leurs colonnes dans le cas orthogonal et établissent les propriétés de produit et d'inversion. Les parties IV et V traitent la réduction des matrices symplectiques respectivement symétriques et antisymétriques, avec un exemple de chaque type en dimension quatre.

On identifie les vecteurs colonnes à ceux de $V=\mathbb R^{2n}$ et on abrège $J_n$ en $J$ lorsque la dimension est fixée.

## Partie I — Cas des matrices de taille 2 × 2

### Q1
#### Solution

Le produit par blocs et la transposition donnent respectivement
$$\boxed{J^2=-I_{2n}}$$
et $J^\top=-J$. Ainsi $J^\top J=I_{2n}$, d'où $J^\top J J=J$. **La matrice $J$ est antisymétrique et symplectique** ; elle est aussi orthogonale.

### Q2
#### Solution

Pour $M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$, le calcul donne
$$M^\top J_1M=\begin{pmatrix}0&ad-bc\\bc-ad&0\end{pmatrix}.$$
Cette matrice est $(\det M)J_1$. Comme $J_1$ est non nulle,
$$\boxed{M\in\operatorname{Sp}_2(\mathbb R)\ \Longleftrightarrow\ \det M=1.}$$

### Q3
#### Solution

Écrivons $M_1=(x_1,x_2)^\top$. Le vecteur $-J_1M_1=(-x_2,x_1)^\top$ est unitaire et perpendiculaire à $M_1$. Les colonnes de $M$ étant orthonormées, $M_2$ est l'un des deux vecteurs $\pm(-J_1M_1)$. Or
$$\det(M_1,-J_1M_1)=x_1^2+x_2^2=1.$$
Par Q2, **$M$ est symplectique si et seulement si $M_2=-J_1M_1$**.

### Q4
#### Solution

Pour $X_1=(u,v)^\top$ unitaire, les colonnes de
$$P=\begin{pmatrix}u&-v\\v&u\end{pmatrix}$$
sont orthonormées. Son déterminant vaut $u^2+v^2$, soit $1$. Par Q2, **$P$ est orthogonale et symplectique**.

### Q5
#### Solution

Par le théorème spectral, $M$ est diagonalisable dans une base orthonormée réelle. Le produit de ses deux valeurs propres, comptées avec multiplicité, est son déterminant, égal à $1$ par Q2. **Les valeurs propres sont donc de la forme $\lambda$ et $1/\lambda$.**

Prenons une base orthonormée de vecteurs propres. Si la matrice de ses colonnes a pour déterminant $-1$, changeons le signe du second vecteur. La matrice $P$ obtenue est toujours orthogonale et diagonalise toujours $M$ ; de plus, son déterminant vaut $1$. **Elle est donc aussi symplectique.**

### Q6
#### Solution

Toute matrice antisymétrique réelle de taille deux s'écrit $tJ_1$. Son déterminant vaut $t^2$. Par Q2, **les seules solutions sont $J_1$ et $-J_1$**. Leur carré vaut $-I_2$ : une valeur propre réelle $\lambda$ vérifierait $\lambda^2=-1$. Ces matrices **ne sont pas diagonalisables sur $\mathbb R$**.

## Partie II — Cas des matrices symplectiques et orthogonales

### Q7
#### Solution

Pour tous vecteurs $X,U,Y,W$ et tous réels $a,b$, la linéarité de la transposition et la distributivité du produit matriciel donnent
$$\begin{aligned}
\varphi(aX+bU,Y)&=aX^\top KY+bU^\top KY,\\
\varphi(X,aY+bW)&=aX^\top KY+bX^\top KW.
\end{aligned}$$
Ce sont les deux relations de linéarité requises. **$\varphi$ est bilinéaire.**

### Q8
#### Solution

Le scalaire $s=X^\top KX$ vérifie $s^\top=s$. D'autre part, la transposition du produit donne $s^\top=X^\top K^\top X$, soit $s^\top=-s$. Donc $s=0$ : **$\varphi$ est alternée**. De même,
$$\begin{aligned}
\varphi(X,Y)&=(X^\top KY)^\top\\
&=Y^\top K^\top X\\
&=-\varphi(Y,X).
\end{aligned}$$
Ainsi **$\varphi$ est antisymétrique**. Désormais $K=J$.

### Q9
#### Solution

Décomposons $X=\begin{pmatrix}u\\v\end{pmatrix}$ et $Y=\begin{pmatrix}s\\t\end{pmatrix}$ en blocs de taille $n$. Alors $JY=\begin{pmatrix}t\\-s\end{pmatrix}$, donc $\varphi(X,Y)=u^\top t-v^\top s$. En coordonnées,
$$\boxed{\varphi(X,Y)=\sum_{k=1}^n(x_k y_{k+n}-x_{k+n}y_k).}$$

### Q10
#### Solution

Le scalaire $e_i^\top Je_j$ est le coefficient $(i,j)$ de $J$. Il vaut $1$ pour $j=i+n$, $-1$ pour $i=j+n$ et $0$ sinon. Ainsi
$$\boxed{\varphi(e_i,e_j)=\delta_{i+n,j}-\delta_{i,j+n}.}$$

### Q11
#### Solution

Le produit scalaire $\langle X,JX\rangle$ vaut $\varphi(X,X)$, qui est nul par Q8. Donc **$JX\in X^\perp$**. D'autre part, l'orthogonalité de $J$ donne
$$\boxed{\varphi(JX,X)=(JX)^\top JX=\|X\|^2.}$$

### Q12
#### Solution

Comme $J^\top=-J$, on a $\varphi(X,Z)=-\langle JX,Z\rangle$. L'annulation du membre de gauche équivaut à celle du membre de droite, d'où
$$\boxed{X^{J_n}=(JX)^\perp.}$$

### Q13
#### Solution

Les coefficients de $P^\top P$ sont les $\langle X_i,X_j\rangle$. Cette matrice étant l'identité, **les colonnes sont unitaires et deux à deux orthogonales**. De même, les coefficients de $P^\top JP$ sont les $\varphi(X_i,X_j)$. Comme $P^\top JP=J$, Q10 donne
$$\boxed{\varphi(X_i,X_j)=\delta_{i+n,j}-\delta_{i,j+n}.}$$

### Q14
#### Solution

Écrivons $Z=\sum_{j=1}^{2n}a_jX_j$ dans la base orthonormée des colonnes. Pour $1\le i\le n$, Q13 donne $\varphi(X_i,Z)=a_{i+n}$. Or $a_{i+n}=\langle X_{i+n},Z\rangle$. Ces deux formes linéaires ont donc le même noyau :
$$\boxed{X_i^{J_n}=X_{i+n}^\perp.}$$

### Q15
#### Solution

Pour une matrice orthogonale $P$, la relation $P^\top JP=J$ équivaut à $JP=PJ$. Appliquons cette dernière égalité à $e_i$, pour $1\le i\le n$. Comme $Je_i=-e_{i+n}$, il vient
$$\boxed{X_{i+n}=-JX_i.}$$
Réciproquement, si les colonnes d'une matrice orthogonale sont ainsi appariées, $JP=PJ$ se vérifie sur les $e_i$ et sur les $e_{i+n}$, car $J^2=-I_{2n}$ et $Je_{i+n}=e_i$. Cette matrice est alors symplectique.

## Partie III — Quelques généralités sur les matrices symplectiques

### Q16
#### Solution

En prenant le déterminant de $M^\top JM=J$, on obtient $(\det M)^2\det J=\det J$. Or $J$ est inversible par Q1. Ainsi
$$\boxed{\det M\in\{-1,1\}.}$$

### Q17
#### Solution

Par Q16, $M$ est inversible. Multiplier $M^\top JM=J$ à gauche par $(M^{-1})^\top$ et à droite par $M^{-1}$ donne
$$J=(M^{-1})^\top JM^{-1}.$$
**L'inverse de $M$ est symplectique.**

### Q18
#### Solution

Pour deux matrices symplectiques $M,N$,
$$\begin{aligned}
(MN)^\top J(MN)&=N^\top(M^\top JM)N\\
&=N^\top JN\\
&=J.
\end{aligned}$$
**Le produit est symplectique.** En revanche, la matrice nulle n'est pas symplectique ; **$\operatorname{Sp}_{2n}(\mathbb R)$ n'est pas un sous-espace vectoriel.**

## Partie IV — Réduction des matrices symétriques et symplectiques

### IV.A – Propriété

### Q19
#### Solution

La symétrie de $M$ donne $MJM=J$, donc $MJ=JM^{-1}$. Si $MX=\lambda X$ avec $X\ne0$, alors $\lambda\ne0$ et
$$M(JX)=\lambda^{-1}JX.$$
Comme $JX\ne0$, **$1/\lambda$ est valeur propre, avec pour vecteur propre $JX$.**

### Q20
#### Solution

Par Q19, $J$ envoie $E_\lambda$ dans $E_{1/\lambda}$ et $E_{1/\lambda}$ dans $E_\lambda$. Son inverse $-J$ envoie donc $E_{1/\lambda}$ dans $E_\lambda$. Ainsi $J$ induit un isomorphisme de $E_\lambda$ sur $E_{1/\lambda}$. **La famille $(JX_1,\ldots,JX_p)$ est une base de $E_{1/\lambda}$** et
$$\boxed{\dim E_{1/\lambda}=\dim E_\lambda.}$$

### Q21
#### Solution

Sous l'hypothèse de la question, pour tout $i$,
$$\begin{aligned}
\langle JY,Y_i\rangle&=-\langle Y,JY_i\rangle=0,\\
\langle JY,JY_i\rangle&=\langle Y,Y_i\rangle=0.
\end{aligned}$$
De plus $\langle JY,Y\rangle=0$ par Q11. **$JY$ est donc orthogonal à tous les générateurs de l'espace indiqué.**

### Q22
#### Solution

L'espace $E_1$ est stable par $J$ d'après Q19. Partons de la famille vide. Si les couples orthonormés déjà construits $(X_i,JX_i)$ n'engendrent pas $E_1$, prenons dans $E_1$ un vecteur unitaire $Y$ orthogonal à leur espace engendré. Le vecteur $JY$ reste dans $E_1$, est unitaire et, par Q21, est orthogonal à la famille précédente et à $Y$. On peut donc ajouter un couple.

La dimension étant finie, la construction termine et ne peut s'arrêter qu'avec une base. **Ainsi $\dim E_1=2p$ et, après rangement, on obtient la base orthonormée $(X_1,\ldots,X_p,JX_1,\ldots,JX_p)$.**

### Q23
#### Solution

Comme $(-1)^{-1}=-1$, **$E_{-1}$ est lui aussi stable par $J$**. La construction de Q22 y ajoute à chaque étape un couple unitaire orthogonal $(Y,JY)$. **Sa dimension est paire et il admet une base orthonormée de la même forme.** Si le noyau de $M+I_{2n}$ est nul, sa dimension est bien paire.

### Q24
#### Solution

Le théorème spectral décompose $V$ en somme orthogonale des espaces propres de $M$.

- Pour chaque valeur propre $\lambda$ de module supérieur à $1$, prenons une base orthonormée de $E_\lambda$. Ses images par $-J$ forment une base orthonormée de $E_{1/\lambda}$ par Q20 et l'orthogonalité de $J$. Cela traite chaque paire de valeurs propres distinctes une seule fois.
- Dans les espaces propres de valeurs $1$ et $-1$, utilisons Q22 et Q23 et changeons le signe des partenaires $JX_i$.

La base orthonormée propre ainsi construite se range en $n$ vecteurs $U_1,\ldots,U_n$ suivis de $-JU_1,\ldots,-JU_n$. Sa matrice $P$ est orthogonale et, par la réciproque de Q15, symplectique. En notant $d_i$ la valeur propre de $U_i$, on obtient
$$\boxed{P^\top MP=\operatorname{diag}(d_1,\ldots,d_n,d_1^{-1},\ldots,d_n^{-1}).}$$

### IV.B – Mise en application sur un exemple

### Q25
#### Solution

Écrivons $A=\frac18\begin{pmatrix}C&D\\D&C\end{pmatrix}$ avec
$$C=\begin{pmatrix}9&1\\1&9\end{pmatrix},\qquad D=\begin{pmatrix}3&3\\3&3\end{pmatrix}.$$
La matrice $A$ est symétrique. Les produits $CD$ et $DC$ ont tous leurs coefficients égaux à $30$, et $C^2-D^2=64I_2$. D'où
$$\begin{aligned}
A^\top J_2 A
&=\frac1{64}\begin{pmatrix}CD-DC&C^2-D^2\\D^2-C^2&DC-CD\end{pmatrix}\\
&=J_2.
\end{aligned}$$
**$A$ est symétrique et symplectique.**

### Q26
#### Solution

Prenons $u=(1,1,1,1)^\top/2$ et $v=(1,-1,0,0)^\top/\sqrt2$. Le calcul donne $Au=2u$ et $Av=v$. Par Q19, $-J_2u$ et $-J_2v$ sont propres pour $1/2$ et $1$ respectivement. Les quatre colonnes de
$$P=(u\ \ v\ \ {-J_2u}\ \ {-J_2v})
=\frac12\begin{pmatrix}
1&\sqrt2&-1&0\\
1&-\sqrt2&-1&0\\
1&0&1&\sqrt2\\
1&0&1&-\sqrt2
\end{pmatrix}$$
sont unitaires et deux à deux orthogonales, comme le montrent leurs coordonnées. Leur appariement assure que $P$ est symplectique par Q15. Ainsi
$$\boxed{P^\top AP=\operatorname{diag}(2,1,1/2,1).}$$

## Partie V — Étude du cas des matrices antisymétriques

### V.A – Un peu de théorie

### Q27
#### Solution

Pour un vecteur propre réel non nul $X$ de valeur propre $\lambda$, on aurait $\lambda\|X\|^2=X^\top MX$. Ce dernier scalaire est nul par antisymétrie de $M$ (Q8). Il faudrait donc $\lambda=0$, ce que l'inversibilité de $M$ exclut. Ainsi
$$\boxed{\operatorname{sp}_{\mathbb R}(M)=\varnothing.}$$

### Q28
#### Solution

La transposée de $M^2$ est $(M^\top)^2$, donc $M^2$ puisque $M^\top=-M$. De plus $M^2$ est symplectique par Q18. On peut appliquer Q24 à $M^2$ : **il existe $P$ orthogonale et symplectique telle que**
$$\boxed{P^\top M^2P=\operatorname{diag}(d_1,\ldots,d_n,d_1^{-1},\ldots,d_n^{-1}).}$$

### Q29
#### Solution

Comme $M$ commute avec son carré, $M^2(MX)=\lambda MX$. Appliquons Q19 à la matrice symétrique symplectique $M^2$, pour chacun des vecteurs $X$ et $MX$. Les matrices $J$ et $M$ étant inversibles, les vecteurs obtenus sont non nuls. **Les valeurs propres associées à $MX$, $JX$ et $JMX$ sont respectivement $\lambda$, $1/\lambda$ et $1/\lambda$.**

### Q30
#### Solution

L'antisymétrie transforme la relation symplectique en $MJM=-J$, soit $MJ=-JM^{-1}$. Comme $M^{-1}X=\lambda^{-1}MX$, il vient
$$\begin{aligned}
M(MX)&=\lambda X,\\
M(JX)&=-\lambda^{-1}JMX,\\
M(JMX)&=-JX.
\end{aligned}$$
Ces images, ainsi que $MX$, appartiennent à $F$. Par ailleurs, $J$ envoie $X,MX$ sur $JX,JMX$, puis ceux-ci sur $-X,-MX$. **$F$ est stable par $M$ et par $J$.**

### Q31
#### Solution

Toutes les valeurs propres de $M^2$ sont réelles par symétrie. Pour tout vecteur propre unitaire $X$ de $M^2$ de valeur propre $\lambda$,
$$\begin{aligned}
\lambda&=X^\top M^2X\\
&=-\|MX\|^2.
\end{aligned}$$
L'inversibilité de $M$ assure $MX\ne0$. **Toute valeur propre de $M^2$ est strictement négative.**

### Q32
#### Solution

Posons $s=\sqrt{-\lambda}$. Lorsque $\lambda\ne-1$, les valeurs propres $\lambda$ et $1/\lambda$ sont distinctes. Par symétrie de $M^2$ et par Q29, le couple $(X,MX)$ est orthogonal au couple $(JX,JMX)$. En outre, $X\perp MX$ par antisymétrie de $M$ ; par isométrie de $J$, on a aussi $JX\perp JMX$. Enfin $\|MX\|=s$ par Q31.

Les quatre générateurs sont donc non nuls et orthogonaux. **$F$ est de dimension quatre**, avec pour base orthonormée
$$\mathcal B=(b_1,b_2,b_3,b_4)=(X,-MX/s,-JX,JMX/s).$$
Les formules de Q30 donnent
$$\begin{aligned}
Mb_1&=-s b_2,\\
Mb_2&=s b_1,\\
Mb_3&=-s^{-1} b_4,\\
Mb_4&=s^{-1} b_3.
\end{aligned}$$
D'où la matrice par blocs
$$\boxed{\operatorname{Mat}_{\mathcal B}(m_F)=\operatorname{diag}(sJ_1,s^{-1}J_1).}$$

### Q33
#### Solution

Soit $T$ l'une des matrices $M,J$. Pour $Y\in F^\perp$ et $Z\in F$, on a $TZ\in F$ par Q30. Puisque $T^\top=-T$, il vient $\langle TY,Z\rangle=-\langle Y,TZ\rangle=0$. Ainsi **$F^\perp$ est stable par $M$ et par $J$**.

### Q34
#### Solution

Partons de $H=V$. Dans tout sous-espace non nul $H$ stable par $M$ et $J$, la restriction de $M^2$ est symétrique. Elle admet donc un vecteur propre unitaire $X$, de valeur propre $\lambda<0$.

- **Si $\lambda\ne-1$**, le sous-espace $F$ de Q30 est inclus dans $H$. Il est stable par $M,J$, de dimension quatre, et la matrice induite est celle de Q32 dans la base indiquée.
- **Si $\lambda=-1$**, posons $E=H\cap\ker(M^2+I_{2n})$. Cet espace non nul est stable par $M$ et par $J$ d'après Q29. Sur $E$, on a $M^{-1}=-M$, donc $MJ=JM$ par Q30. Ainsi $S=MJ$ vérifie $S^2=I$ sur $E$. Il y existe un vecteur unitaire $Z$ tel que $SZ=\varepsilon Z$, avec $\varepsilon\in\{-1,1\}$ : pour $U\ne0$ dans $E$, l'un au moins des vecteurs $U+SU$ et $U-SU$ est non nul et convient après normalisation. On en déduit $MZ=-\varepsilon JZ$. Le plan $F=\operatorname{Vect}(Z,MZ)$ est donc stable par $J$ et par $M$. En effet il est aussi engendré par $Z,JZ$, et $M^2Z=-Z$. Dans la base orthonormée $(Z,-MZ)$, la matrice induite par $M$ est **$J_1$**.

On retient cet espace comme $F_i$ et on remplace $H$ par $H\cap F_i^\perp$. Ce nouveau sous-espace est stable, puisque $F_i^\perp$ l'est par l'argument de Q33. À chaque étape la dimension diminue de $2$ ou $4$. On obtient donc, en un nombre fini $q\ge1$ d'étapes, **une somme directe orthogonale égale à $V$**, ce qui donne (a). Les constructions donnent (b), (c), (e) et les matrices de (f). Enfin, pour $i\ne j$, $Y\in F_i$ et $Z\in F_j$, les deux vecteurs $Z$ et $JZ$ sont dans $F_j$. Ils sont orthogonaux à $Y$, d'où **$\langle Y,Z\rangle=0$ et $\varphi(Y,Z)=0$**, comme demandé en (d).

### V.B – Mise en application

### Q35
#### Solution

Posons $w=(1,1,1,1)^\top$. La multiplication donne $Bw=(-2,2,-2,2)^\top$. En multipliant encore par $B$, on trouve
$$\boxed{B^2w=-4w.}$$

### Q36
#### Solution

Avec $X=w/2$, prenons les colonnes $c_1=X$, $c_2=-BX/2$, $c_3=-J_2X$, $c_4=J_2BX/2$. On obtient
$$P=\frac12\begin{pmatrix}
1&1&-1&-1\\
1&-1&-1&1\\
1&1&1&1\\
1&-1&1&-1
\end{pmatrix}.$$
Les colonnes sont orthonormées et les deux dernières sont les images des deux premières par $-J_2$. Ainsi $P$ est orthogonale et symplectique. Un produit direct donne
$$\begin{aligned}
Bc_1&=-2c_2,\\
Bc_2&=2c_1,\\
Bc_3&=-c_4/2,\\
Bc_4&=c_3/2.
\end{aligned}$$
Il en résulte $P^\top BP=\operatorname{diag}(2J_1,\tfrac12J_1)$. **La matrice $P$ ci-dessus et $a=2$ conviennent.**

## Bilan

Dans une base orthonormée dont la matrice est symplectique, la seconde moitié des colonnes est imposée par la première. Pour une matrice symétrique symplectique, cet appariement place en regard les valeurs propres réciproques. Pour une matrice antisymétrique symplectique, c'est le carré qui admet une telle diagonalisation ; la matrice elle-même se réduit sur des sous-espaces stables de dimension deux ou quatre.
