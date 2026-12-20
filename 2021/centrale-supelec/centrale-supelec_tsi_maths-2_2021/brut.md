# Centrale-Supélec TSI — Maths 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6fddb5eaeed9b91752e24a80785f0dd1ad79dc84#diff-f9617fc99ead002574a3b68fd593ec46733e626041b0aa109e5f9761f37158c3) |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrice autorisée. La partie I caractérise le commutant $C_A$ par changement de base, puis le compare aux polynômes en $A$. La partie II résout une récurrence linéaire d’ordre 3, d’abord par les puissances d’une matrice, puis par son équation caractéristique. On note $E_{ij}$ la matrice élémentaire $E_{i,j}^{(n)}$ de la taille considérée. Les calculs ci-dessous ne nécessitent pas de calculatrice.

## Partie I — Commutant d’une matrice

## I.A — Propriétés générales

### Q1
#### Solution

Par bilinéarité du produit matriciel, $L:M\mapsto AM-MA$ est un endomorphisme de $\mathcal M_n(\mathbb R)$. Or $C_A=\ker L$. **Le commutant est donc un sous-espace vectoriel de $\mathcal M_n(\mathbb R)$.**

### Q2
#### Solution

Pour $M,N\in C_A$, l’associativité et les deux relations de commutation donnent
$$
\begin{aligned}
A(MN)&=(AM)N\\
&=M(AN)\\
&=(MN)A.
\end{aligned}
$$
Ainsi **$MN\in C_A$**.

### Q3
#### Solution

Au rang zéro, $M^0=I_n$ commute avec $A$. Si $M^k\in C_A$, la Q2 appliquée à $M$ et $M^k$ donne $M^{k+1}\in C_A$. Par récurrence,
$$\boxed{\forall k\in\mathbb N,\quad M^k\in C_A.}$$

### Q4
#### Solution

Comme $A$ commute avec elle-même, toutes les puissances $A^k$ appartiennent à $C_A$ d’après Q3. Leurs combinaisons linéaires y appartiennent par Q1. Ainsi **$\Pi(A)\in C_A$ pour tout $\Pi\in\mathbb R[X]$.**

### Q5
#### Solution

En posant $M'=P^{-1}MP$, on a
$$A'M'-M'A'=P^{-1}(AM-MA)P.$$
Le membre de droite est nul si et seulement si $AM-MA$ est nul, puisque $P$ est inversible. Donc
$$\boxed{M\in C_A\ \Longleftrightarrow\ M'\in C_{A'}.}$$

### Q6
#### Solution

La Q5 assure que les deux applications ont les espaces d’arrivée annoncés. La multiplication à gauche et la multiplication à droite par une matrice fixée sont linéaires. Leurs composées et leurs restrictions aux commutants sont linéaires : **$\Phi$ et $\Psi$ sont linéaires.**

### Q7
#### Solution

Pour $H\in C_{A'}$, on obtient $(\Phi\circ\Psi)(H)=P^{-1}(PHP^{-1})P=H$. Pour $M\in C_A$, on a $(\Psi\circ\Phi)(M)=P(P^{-1}MP)P^{-1}=M$. Ainsi
$$
\begin{aligned}
\Phi\circ\Psi&=\operatorname{Id}_{C_{A'}},\\
\Psi\circ\Phi&=\operatorname{Id}_{C_A}.
\end{aligned}
$$

### Q8
#### Solution

D’après Q7, $\Phi$ et $\Psi$ sont bijectives et réciproques l’une de l’autre. Par Q6, **ce sont des isomorphismes d’espaces vectoriels**.

## I.B — Quelques exemples en dimension 3

## I.B.1) Premier exemple

### Q9
#### Solution

En développant $\det(XI_3-A)$ suivant la deuxième ligne, on trouve
$$
\begin{aligned}
\chi_A(X)&=(X+1)\big((X+1)(X-2)+2\big)\\
&=(X+1)X(X-1).
\end{aligned}
$$
Les trois valeurs propres réelles sont distinctes, donc **$A$ est diagonalisable sur $\mathbb R$**. Par multiplication par $A$, on vérifie que $(1,1,0)$, $(2,0,1)$ et $(1,0,1)$ sont des vecteurs propres associés respectivement à $-1,0,1$. On peut prendre
$$
\begin{aligned}
P_1&=\begin{pmatrix}1&2&1\\1&0&0\\0&1&1\end{pmatrix},\\
D&=\operatorname{diag}(-1,0,1).
\end{aligned}
$$
Les colonnes de $P_1$ forment une base propre et $AP_1=P_1D$, soit $A=P_1DP_1^{-1}$.

### Q10
#### Solution

Écrivons $M'=(m_{ij})$ et notons $d_i$ le $i$-ème coefficient diagonal de $D$. La commutation équivaut à $(d_i-d_j)m_{ij}=0$ pour tous $i,j$. Pour $i\ne j$, les $d_i$ étant distincts, $m_{ij}=0$. Les coefficients diagonaux sont libres. Réciproquement, deux matrices diagonales commutent. Ainsi **$C_D$ est l’ensemble des $\operatorname{diag}(a,b,c)$**.

### Q11
#### Solution

Toute matrice de $C_D$ s’écrit de manière unique $aE_{11}+bE_{22}+cE_{33}$. Une base est donc
$$\boxed{\mathcal B_D=(E_{11},E_{22},E_{33}).}$$

### Q12
#### Solution

L’isomorphisme $H\mapsto P_1HP_1^{-1}$ transporte la base de Q11 en la base $(P_1E_{ii}P_1^{-1})_{1\le i\le 3}$ de $C_A$. Explicitement, c’est la famille
$$
\left(
\begin{pmatrix}0&1&0\\0&1&0\\0&0&0\end{pmatrix},
\begin{pmatrix}2&-2&-2\\0&0&0\\1&-1&-1\end{pmatrix},
\begin{pmatrix}-1&1&2\\0&0&0\\-1&1&2\end{pmatrix}
\right).
$$
On en déduit $\boxed{\dim C_A=3}$.

## I.B.2) Deuxième exemple

### Q13
#### Solution

La matrice $B$ est symétrique réelle : par le théorème spectral, **elle est diagonalisable sur $\mathbb R$**. Pour expliciter la réduction, posons $z=(2,1,-1)^{\mathsf T}$. On vérifie que
$$B=3I_3+zz^{\mathsf T}.$$
Comme $z^{\mathsf T}z=6$, on a $Bz=9z$. Sur $z^\perp$, la matrice $B$ agit par multiplication par $3$. Les colonnes $p=(1,-1,1)^{\mathsf T}$ et $q=(0,1,1)^{\mathsf T}$ forment une base de ce plan. Ainsi
$$
\begin{aligned}
P_2&=\begin{pmatrix}1&0&2\\-1&1&1\\1&1&-1\end{pmatrix},\\
\Delta&=\operatorname{diag}(3,3,9).
\end{aligned}
$$
Les colonnes de $P_2$ forment une base, et $B=P_2\Delta P_2^{-1}$.

### Q14
#### Solution

L’égalité $\Delta M'=M'\Delta$ impose $m_{ij}=0$ exactement aux positions où les valeurs diagonales d’indices $i$ et $j$ diffèrent. Il faut et il suffit donc que $m_{13},m_{23},m_{31},m_{32}$ soient nuls. Ainsi **les matrices de $C_\Delta$ sont exactement les matrices**
$$\begin{pmatrix}a&b&0\\c&d&0\\0&0&e\end{pmatrix},\qquad (a,b,c,d,e)\in\mathbb R^5.$$

### Q15
#### Solution

Les cinq coefficients libres de Q14 donnent la base
$$\mathcal B_\Delta=(E_{11},E_{12},E_{21},E_{22},E_{33}).$$
Une base de $C_B$ est **la famille des $P_2HP_2^{-1}$, pour $H$ parcourant $\mathcal B_\Delta$**, par Q8. En particulier,
$$\boxed{\dim C_B=5.}$$

## I.B.3) Troisième exemple

### Q16
#### Solution

Le développement du déterminant donne
$$
\begin{aligned}
\chi_G(X)&=X(X^2-3)+2\\
&=(X+2)(X-1)^2.
\end{aligned}
$$
Pour une valeur propre $\lambda$, les deux premières lignes de $G(x,y,z)^{\mathsf T}=\lambda(x,y,z)^{\mathsf T}$ donnent $y=\lambda x$ et $z=\lambda^2x$. La troisième ligne est alors satisfaite puisque $\chi_G(\lambda)=0$. Les valeurs propres sont **$-2$ (simple) et $1$ (double)**, avec
$$
\begin{aligned}
E_{-2}(G)&=\operatorname{Vect}\big((1,-2,4)\big),\\
E_1(G)&=\operatorname{Vect}\big((1,1,1)\big).
\end{aligned}
$$

### Q17
#### Solution

Le polynôme caractéristique étant scindé sur $\mathbb R$, **$G$ est trigonalisable sur $\mathbb R$**. La somme des dimensions de ses sous-espaces propres vaut $1+1=2<3$, donc **$G$ n’est pas diagonalisable**.

### Q18
#### Solution

Sur chacune des deux droites propres de Q16, la première composante fixe le coefficient multiplicateur. Les vecteurs demandés sont
$$
\boxed{\begin{aligned}
u&=(1,-2,4),\\
v&=(1,1,1).
\end{aligned}}
$$

### Q19
#### Solution

Écrivons $w=(0,y,z)$. La relation demandée s’écrit $(y,z-y,3y-z)=(1,1,1)$. Les deux premières composantes imposent $y=1$ et $z=2$, qui satisfont la troisième. Donc
$$\boxed{w=(0,1,2).}$$

### Q20
#### Solution

La matrice de colonnes $u,v,w$ est
$$P_3=\begin{pmatrix}1&1&0\\-2&1&1\\4&1&2\end{pmatrix}.$$
Son déterminant vaut $9$, donc **$(u,v,w)$ est une base**. Les images sont $g(u)=-2u$, $g(v)=v$ et $g(w)=v+w$. La matrice de $g$ dans cette base est bien le $T$ de l’énoncé, d’où
$$\boxed{G=P_3TP_3^{-1}.}$$

### Q21
#### Solution

**L’équivalence énoncée dans le sujet est fausse : le coefficient $d$ doit être nul.** Écrivons
$$
\begin{aligned}
J&=\begin{pmatrix}1&1\\0&1\end{pmatrix},\\
T&=\begin{pmatrix}-2&0\\0&J\end{pmatrix},\\
M'&=\begin{pmatrix}a&L\\K&H\end{pmatrix}.
\end{aligned}
$$
La commutation équivaut aux trois conditions $L(J+2I_2)=0$, $(J+2I_2)K=0$ et $JH=HJ$. Comme $J+2I_2$ est inversible, $L$ et $K$ sont nuls. Pour le dernier bloc, on obtient
$$
H=\begin{pmatrix}b&c\\d&e\end{pmatrix}
\quad\Longrightarrow\quad
JH-HJ=\begin{pmatrix}d&e-b\\0&-d\end{pmatrix}.
$$
Il faut et il suffit que $d=0$ et $e=b$. La caractérisation correcte est donc
$$C_T=\left\{\begin{pmatrix}a&0&0\\0&b&c\\0&0&b\end{pmatrix}: (a,b,c)\in\mathbb R^3\right\}.$$
En particulier, $E_{32}$ est de la forme annoncée dans le sujet, mais $TE_{32}-E_{32}T=E_{22}-E_{33}\ne0$.

### Q22
#### Solution

La caractérisation corrigée de Q21 donne, par unicité des coefficients, la base
$$\boxed{\mathcal B_T=(E_{11},E_{22}+E_{33},E_{23}).}$$
Par Q8 et Q20, **une base de $C_G$** est
$$\big(P_3E_{11}P_3^{-1},\ P_3(E_{22}+E_{33})P_3^{-1},\ P_3E_{23}P_3^{-1}\big).$$
Les deux commutants sont de dimension $3$.

## I.C — Commutant d’une matrice d’ordre $n$ ayant $n$ valeurs propres distinctes

## I.C.1) Diagonalisation et polynômes

### Q23
#### Solution

Choisissons un vecteur propre non nul $p_i$ pour chaque $\lambda_i$. Ces vecteurs, associés à des valeurs propres distinctes, sont indépendants ; au nombre de $n$, ils forment une base de $\mathbb R^n$. La matrice $P_4$ de colonnes $p_1,\ldots,p_n$ est inversible et vérifie $AP_4=P_4D$. Donc
$$\boxed{A=P_4DP_4^{-1}.}$$

### Q24
#### Solution

Pour $k\ge 0$, la matrice $D^k$ est diagonale, de coefficients diagonaux $\lambda_i^k$ (tous égaux à $1$ au rang $0$). En prenant la combinaison linéaire définie par les coefficients de $\Pi$, il vient
$$\boxed{\Pi(D)=\operatorname{diag}\big(\Pi(\lambda_1),\ldots,\Pi(\lambda_n)\big).}$$

## I.C.2) Application d’évaluation

### Q25
#### Solution

Chaque évaluation $\Pi\mapsto\Pi(\lambda_i)$ est linéaire, donc $\Theta$ est linéaire. Un polynôme du noyau s’annule en $n$ points distincts alors qu’il est de degré au plus $n-1$ ; il est donc nul. **$\Theta$ est injective.**

### Q26
#### Solution

La base $(1,X,\ldots,X^{n-1})$ montre que $\mathbb R_{n-1}[X]$ est de dimension $n$, comme $\mathbb R^n$. L’application linéaire injective $\Theta$ est donc bijective. **Tout $(\mu_1,\ldots,\mu_n)$ possède un unique antécédent $Q\in\mathbb R_{n-1}[X]$**, ce qui donne les égalités demandées.

## I.C.3) Bases des commutants

### Q27
#### Solution

Si $m_{ij}=[M']_{i,j}$, la diagonalité de $D$ ne laisse qu’un terme dans chaque somme du produit matriciel :
$$
\begin{aligned}
[M'D]_{i,j}&=m_{ij}\lambda_j,\\
[DM']_{i,j}&=\lambda_i m_{ij}.
\end{aligned}
$$

### Q28
#### Solution

D’après Q27, il faut et il suffit que $(\lambda_i-\lambda_j)m_{ij}=0$ pour tous $i,j$. Pour $i\ne j$, la différence est non nulle ; pour $i=j$, la condition est automatique. Ainsi **$M'\in C_D$ si et seulement si $M'$ est diagonale**, de coefficients $\mu_1,\ldots,\mu_n$ quelconques.

### Q29
#### Solution

Les coefficients diagonaux donnent les coordonnées d’une matrice de $C_D$ dans la base $(E_{ii})_{1\le i\le n}$. Son image par l’isomorphisme de retour fournit la seconde base :
$$
\begin{aligned}
\mathcal B_D&=(E_{ii})_{1\le i\le n},\\
\mathcal B_A&=(P_4E_{ii}P_4^{-1})_{1\le i\le n}.
\end{aligned}
$$

### Q30
#### Solution

La base de Q29 compte $n$ éléments, donc $\boxed{\dim C_A=n}$. En Q12, la matrice d’ordre $3$ possède trois valeurs propres distinctes : **on retrouve la dimension $3$**.

## I.C.4) Description polynomiale

### Q31
#### Solution

Par Q5, $M'\in C_D$. Par Q28, écrivons $M'=\operatorname{diag}(\mu_1,\ldots,\mu_n)$. D’après Q26, il existe un polynôme $Q$ de degré au plus $n-1$ tel que $Q(\lambda_i)=\mu_i$ pour tout $i$. La Q24 donne alors **$M'=Q(D)$**.

### Q32
#### Solution

Notons $k$ l’exposant. Au rang zéro, $P_4I_nP_4^{-1}=I_n$. Si la formule est vraie au rang $k$, alors
$$
\begin{aligned}
(P_4DP_4^{-1})^{k+1}&=(P_4D^kP_4^{-1})(P_4DP_4^{-1})\\
&=P_4D^{k+1}P_4^{-1}.
\end{aligned}
$$
Par récurrence, $(P_4DP_4^{-1})^k=P_4D^kP_4^{-1}$ pour tout $k\ge 0$. En sommant les puissances avec les coefficients de $\Pi$, on obtient
$$\boxed{\Pi(P_4DP_4^{-1})=P_4\Pi(D)P_4^{-1}.}$$

### Q33
#### Solution

Par Q31 et Q32,
$$
\begin{aligned}
M&=P_4Q(D)P_4^{-1}\\
&=Q(A).
\end{aligned}
$$
Réciproquement, tout polynôme en $A$ commute avec $A$ par Q4. Ainsi
$$\boxed{C_A=\{\Pi(A):\Pi\in\mathbb R[X]\}=\{Q(A):Q\in\mathbb R_{n-1}[X]\}.}$$

## I.D — Commutant d’une matrice diagonalisable ayant deux valeurs propres

### Q34
#### Solution

Décomposons $M'$ en blocs de tailles adaptées aux multiplicités $n_1,n_2$. On obtient
$$
M'=\begin{pmatrix}H&K\\L&S\end{pmatrix}
\quad\Longrightarrow\quad
DM'-M'D=\begin{pmatrix}0&(\lambda_1-\lambda_2)K\\(\lambda_2-\lambda_1)L&0\end{pmatrix}.
$$
Comme $\lambda_1\ne\lambda_2$, la commutation équivaut à $K=0$ et $L=0$. **Les blocs diagonaux $H\in\mathcal M_{n_1}(\mathbb R)$ et $S\in\mathcal M_{n_2}(\mathbb R)$ sont arbitraires.**

### Q35
#### Solution

L’espace $C_D$ est isomorphe à $\mathcal M_{n_1}(\mathbb R)\times\mathcal M_{n_2}(\mathbb R)$ par lecture des blocs diagonaux. Par similitude,
$$\boxed{\dim C_A=n_1^2+n_2^2.}$$
En Q15, les dimensions propres étaient $2$ et $1$, d’où $2^2+1^2=5$, comme trouvé pour $C_B$.

## Partie II — Suites récurrentes linéaires d’ordre 3

## II.A — Étude du cas particulier $a=0$

### Q36
#### Solution

Les deux premières lignes de $G$ décalent les composantes de $U_n$ ; la dernière calcule $3u_{n+1}-2u_n=u_{n+3}$. Donc $U_{n+1}=GU_n$. Par récurrence à partir de $U_0$,
$$\boxed{U_n=G^nU_0.}$$

### Q37
#### Solution

Le bloc inférieur droit de $T$ est $J=I_2+N$, où $N$ a pour seul coefficient non nul un $1$ en position $(1,2)$. Comme $N^2=0$, le binôme donne $J^n=I_2+nN$, y compris pour $n=0$. Par blocs,
$$T^n=\begin{pmatrix}(-2)^n&0&0\\0&1&n\\0&0&1\end{pmatrix}.$$

### Q38
#### Solution

La décomposition demandée est
$$T^n=(-2)^nE_{11}+nE_{23}+(E_{22}+E_{33}).$$
D’après Q20, une récurrence immédiate donne $G^n=P_3T^nP_3^{-1}$, les facteurs $P_3^{-1}P_3$ se simplifiant. Posons $(s,t,h)^{\mathsf T}=P_3^{-1}U_0$. Avec Q36, $U_n=P_3T^n(s,t,h)^{\mathsf T}$.

Puisque la première ligne de $P_3$ est $(1,1,0)$, la première composante de $U_n$ est
$$\boxed{u_n=s(-2)^n+nh+t.}$$
Les trois coefficients sont indépendants de $n$.

### Q39
#### Solution

Les trois vérifications de (II.1) sont
$$
\begin{aligned}
3(-2)^{n+1}-2(-2)^n&=(-2)^{n+3},\\
3(n+1)-2n&=n+3,\\
3\cdot1-2\cdot1&=1.
\end{aligned}
$$
Comme la récurrence est linéaire homogène, **toute combinaison linéaire de ces trois suites la vérifie**.

## II.B — Étude du cas général

### Q40
#### Solution

L’extraction des trois premiers termes est linéaire. Pour chaque triplet de $\mathbb R^3$, la récurrence construit successivement tous les termes suivants, ce qui donne une suite de $F$. Elle est unique, chaque nouveau terme étant imposé par les trois précédents. Ainsi **$\varphi$ est un isomorphisme** et
$$\boxed{\dim F=3.}$$

### Q41
#### Solution

L’isomorphisme $\varphi$ transforme une base de $F$ en une base de $\mathbb R^3$, et réciproquement. Les images des trois suites ont pour colonnes leurs triplets initiaux. Le critère cherché est donc
$$\det\begin{pmatrix}u_0&v_0&w_0\\u_1&v_1&w_1\\u_2&v_2&w_2\end{pmatrix}\ne0.$$

### Q42
#### Solution

Pour $u_n=x^n$, la différence entre le membre de gauche et le membre de droite de la récurrence est
$$x^n\big(x^3-ax^2-(a+3)x+2(a+1)\big).$$
Pour $x\ne0$, elle est nulle pour tout $n$ si et seulement si le facteur entre parenthèses est nul. Ainsi **$(x^n)_{n\ge0}\in F$ si et seulement si $C(x)=0$**.

### Q43
#### Solution

On a $C(1)=1-a-(a+3)+2(a+1)=0$. La division par $X-1$, puis la factorisation du quotient donnent
$$
\begin{aligned}
C(X)&=(X-1)\big(X^2+(1-a)X-2(a+1)\big)\\
&=(X-1)(X+2)(X-(a+1)).
\end{aligned}
$$
**Toutes les racines sont réelles : $1,-2,a+1$, comptées avec multiplicité.**

### Q44
#### Solution

On peut choisir $r_1=-2$ et $r_2=a+1$. Ces deux réels sont distincts entre eux et différents de $1$ puisque $a\notin\{0,-3\}$. Les racines non nulles donnent des suites de $F$ par Q42.

Si $a=-1$, alors $r_2=0$ : la suite géométrique de raison nulle et de terme initial $1$ est $(1,0,0,\ldots)$. Elle vérifie la récurrence puisque le coefficient de $u_n$ est nul et que tous ses termes d’indice au moins $1$ sont nuls.

Le déterminant initial vaut, en retranchant la première colonne aux deux autres,
$$
\begin{aligned}
\det\begin{pmatrix}1&1&1\\1&r_1&r_2\\1&r_1^2&r_2^2\end{pmatrix}
&=(r_1-1)(r_2-1)(r_2-r_1)\\
&=-3a(a+3)\ne0.
\end{aligned}
$$
Par Q41, **les suites de termes généraux $1,r_1^n,r_2^n$ forment une base de $F$**.

### Q45
#### Solution

Pour $a=-3$, la factorisation devient $C(X)=(X-1)(X+2)^2$. Ainsi
$$
\boxed{\begin{aligned}
r_0&=-2\ \text{(racine double)},\\
r_1&=1\ \text{(racine simple)}.
\end{aligned}}
$$

### Q46
#### Solution

Notons $R_n$ le membre de gauche de l’identité à démontrer. En remplaçant $v_{n+k}$ par $(n+k)x^{n+k}$ et en regroupant les termes en $n$, on trouve
$$
\begin{aligned}
R_n&=x^n\big((n+3)x^3-a(n+2)x^2-(a+3)(n+1)x+2(a+1)n\big)\\
&=x^n\big(nC(x)+3x^3-2ax^2-(a+3)x\big)\\
&=x^n\big(nC(x)+xC'(x)\big).
\end{aligned}
$$

### Q47
#### Solution

Comme $r_0$ est racine double, $C(r_0)=C'(r_0)=0$. La Q46 donne donc **$(nr_0^n)_{n\ge0}\in F$**. Les suites de termes généraux $1$ et $(-2)^n$ appartiennent déjà à $F$ par Q42. Pour les trois suites de termes généraux $1,(-2)^n,n(-2)^n$, le déterminant initial est
$$\det\begin{pmatrix}1&1&0\\1&-2&-2\\1&4&8\end{pmatrix}=-18\ne0.$$
**Ces trois suites forment une base de $F$.**

### Q48
#### Solution

La récurrence correspond à $a=-3$. D’après Q47, écrivons $u_n=A+(B+Dn)(-2)^n$. Les conditions initiales donnent
$$
\begin{aligned}
A+B&=1,\\
A-2B-2D&=0,\\
A+4B+8D&=1.
\end{aligned}
$$
En éliminant $A$, on trouve $3B+2D=1$ et $3B+8D=0$, d’où $D=-1/6$, puis $B=4/9$ et $A=5/9$. La suite unique est
$$\boxed{u_n=\frac59+\left(\frac49-\frac n6\right)(-2)^n\qquad(n\in\mathbb N).}$$

## Bilan

À spectre réel simple, le commutant d’une matrice d’ordre $n$ est de dimension $n$ et se compose exactement des polynômes en cette matrice. Pour une matrice diagonalisable à deux valeurs propres, sa dimension devient $n_1^2+n_2^2$. Pour la récurrence, les trois données initiales déterminent toujours la solution. Aux deux valeurs de $a$ où une racine $r$ devient double, le terme $nr^n$ complète les suites géométriques.
