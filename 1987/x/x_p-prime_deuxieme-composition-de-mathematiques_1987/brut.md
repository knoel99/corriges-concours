# X-ENS P prime — Deuxième composition de mathématiques 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/70548b2c5d542b1005336be14d1d38a9f85c4d3d#diff-8fd9ab8d77daeb90cf2f2c9cdc9e6e598e79be635a49895ffe458bd385ce619a) |

## Présentation du sujet

En quatre heures, on étudie des matrices complexes d'ordre quatre, de carré identité, qui anticommutent deux à deux. On construit une base de $\mathcal A=\mathcal M_4(\mathbb C)$, puis on établit la similitude simultanée de deux tels quadruplets. La dernière partie applique ce résultat à une équation aux dérivées partielles.

Les repères Q1 à Q26 suivent le parcours P′. On note $I$ l'identité de $\mathcal A$. La matrice $E_{rs}$ a pour seule entrée non nulle un $1$ en position $(r,s)$.

## Partie I — Deux involutions qui anticommutent

### Q1

#### Solution

**I.1.a.** Pour $A=(a_{rs})$ et $B=(b_{rs})$, la somme des coefficients diagonaux du produit donne

$$
\begin{aligned}
\operatorname{Tr}(AB)&=\sum_{r,s}a_{rs}b_{sr}\\
&=\sum_{s,r}b_{sr}a_{rs}\\
&=\operatorname{Tr}(BA).
\end{aligned}
$$

**La trace est donc invariante par permutation circulaire des facteurs.**

### Q2

#### Solution

**I.1.b.** Choisissons un coefficient $a_{rs}\ne 0$. Le produit $AE_{sr}$ place la colonne d'indice $s$ du premier facteur en position $r$ et annule les autres colonnes. Ainsi, en prenant **$B=E_{sr}$**, on obtient

$$
\operatorname{Tr}(AB)=a_{rs}.
$$

### Q3

#### Solution

**I.2.a.** On suppose désormais que $A^2=I$, que $B^2=I$ et que $AB=-BA$. Par cyclicité,

$$
\begin{aligned}
\operatorname{Tr}(BAB)&=\operatorname{Tr}(AB^2)\\
&=\operatorname{Tr}(A).
\end{aligned}
$$

Or $BAB=-B^2A$, donc $\operatorname{Tr}(BAB)=-\operatorname{Tr}(A)$. On conclut, puis on échange les rôles de $A$ et $B$.

$$
\begin{aligned}
\boxed{\operatorname{Tr}(A)=0}\\
\boxed{\operatorname{Tr}(B)=0}
\end{aligned}
$$

### Q4

#### Solution

**I.2.b.** Les deux matrices sont annulées par le polynôme scindé à racines simples $(X-1)(X+1)$. Elles sont donc diagonalisables. Pour chacune, soit $m$ la multiplicité de $1$. Celle de $-1$ vaut alors $4-m$. La nullité de la trace donne $m-(4-m)=0$.

**Chacune des deux matrices a pour valeurs propres $1$ et $-1$, toutes deux de multiplicité deux.**

### Q5

#### Solution

**I.2.c.** Posons $C=iAB$. En échangeant les deux facteurs centraux dans $ABAB$, il vient

$$
\begin{aligned}
C^2&=-ABAB\\
&=A^2B^2\\
&=I.
\end{aligned}
$$

Les produits dans les deux ordres sont

$$
\begin{aligned}
AC&=iB,\\
CA&=-iB,\\
BC&=-iA,\\
CB&=iA.
\end{aligned}
$$

Ainsi $C$ anticommute avec $A$ et $B$. Par Q1, les traces de $AB$ et de $BA$ sont égales, alors que ces matrices sont opposées. Donc

$$
\boxed{\operatorname{Tr}(AB)=0}.
$$

La trace de $C$ est nulle. Comme en Q4, **les valeurs propres de $iAB$ sont $1$ et $-1$, de multiplicité deux chacune**.

### Q6

#### Solution

**I.3.a.** Dans $\mathbb C^4$, notons $\alpha$ et $\beta$ les endomorphismes du sujet. Leurs matrices respectives sont $A$ et $B$. Pour chacun, le plan des points fixes est l'espace propre pour $1$ et l'autre espace propre maximal est celui pour $-1$. D'après Q4, **les quatre espaces $P_\alpha,P_\beta,\Pi_\alpha,\Pi_\beta$ sont de dimension deux**.

### Q7

#### Solution

**I.3.b.** Dans la décomposition $\mathbb C^4=P_\alpha\oplus\Pi_\alpha$, pour $u\in P_\alpha$ et $v\in\Pi_\alpha$, on a

$$
\alpha(u+v)=u-v.
$$

Ainsi **$\alpha$ est la symétrie par rapport à $P_\alpha$ parallèlement à $\Pi_\alpha$**. De même, **$\beta$ est la symétrie par rapport à $P_\beta$ parallèlement à $\Pi_\beta$**.

### Q8

#### Solution

**I.3.c.** Les deux espaces propres d'un même endomorphisme sont ici supplémentaires. Pour les intersections restantes, prenons deux signes $\varepsilon,\eta\in\{-1,1\}$. Supposons que $\alpha(x)=\varepsilon x$ et $\beta(x)=\eta x$. L'anticommutation donne

$$
\begin{aligned}
0&=(\alpha\beta+\beta\alpha)(x)\\
&=2\varepsilon\eta x.
\end{aligned}
$$

Il vient $x=0$. **Les six intersections deux à deux sont réduites à $\{0\}$.**

### Q9

#### Solution

**I.3.d.** Si $x\in P_\beta$, alors $\beta(\alpha(x))=-\alpha(x)$. Donc $\alpha(P_\beta)$ est inclus dans $\Pi_\beta$. L'inversibilité de $\alpha$ assure que l'image de $P_\beta$ est de dimension deux. L'inclusion est une égalité. En échangeant ensuite $\alpha$ et $\beta$, on obtient

$$
\begin{aligned}
\boxed{\alpha(P_\beta)=\Pi_\beta}\\
\boxed{\beta(P_\alpha)=\Pi_\alpha}
\end{aligned}
$$

## Partie II — Une base de l'algèbre des matrices

Soient $A_1,\ldots,A_4$ quatre matrices de carré $I$ qui anticommutent deux à deux.

### Q10

#### Solution

**II.1.a.** Les matrices $A_5,\ldots,A_{10}$ sont les produits $iA_pA_{p'}$ associés aux couples d'indices strictement croissants. Leur ordre est $(1,2), (1,3), (1,4), (2,3), (2,4), (3,4)$. Les résultats de Q3 à Q5 s'appliquent à chaque couple. Chaque $A_p$, avec $p\le 4$, appartient aussi à un couple de générateurs anticommutants, auquel Q3 et Q4 s'appliquent. Ainsi **les dix matrices sont de carré $I$ et de trace nulle, avec $1$ et $-1$ comme valeurs propres doubles**.

### Q11

#### Solution

**II.1.b.** Les matrices $A_{11},\ldots,A_{14}$ sont les produits $A_s=iA_pA_{p'}A_{p''}$ associés, dans l'ordre, aux triplets $(2,3,4), (1,3,4), (1,2,4), (1,2,3)$. Il faut trois échanges pour regrouper les facteurs identiques dans le carré du produit. Ainsi

$$
\begin{aligned}
A_s^2&=i^2(-1)^3 A_p^2A_{p'}^2A_{p''}^2\\
&=I.
\end{aligned}
$$

Le facteur d'indice **$q=s-10$** est absent du triplet. Son passage à travers le produit introduit trois changements de signe, donc $A_qA_s=-A_sA_q$. D'après Q3 et Q4, **chaque $A_s$ est de trace nulle et admet $1$ et $-1$ comme valeurs propres doubles**.

### Q12

#### Solution

**II.1.c.** Le carré de $A_{15}=A_1A_2A_3A_4$ se réduit en six échanges, donc $A_{15}^2=I$. Chacun des quatre générateurs $A_p$ anticommute avec les trois autres. Il en résulte

$$
A_pA_{15}=-A_{15}A_p.
$$

Par Q3 et Q4, **$A_{15}$ a une trace nulle et deux valeurs propres doubles, $1$ et $-1$**.

### Q13

#### Solution

**II.2.a.** Notons $S_j$ l'ensemble des indices des générateurs présents dans le produit qui définit $A_j$. Les quinze ensembles ainsi obtenus sont les quinze parties non vides de $\{1,2,3,4\}$.

Dans $A_jA_k$, on ordonne les facteurs et l'on efface les paires $A_p^2$. Il reste, à un facteur non nul près, le produit associé à la différence symétrique $S_j\mathbin{\triangle}S_k$, ensemble des indices présents dans un seul des deux produits. Si $j\ne k$, cette partie est non vide et la trace est donc nulle d'après Q10 à Q12. Si $j=k$, le produit vaut $I$. Avec le symbole de Kronecker,

$$
\boxed{\operatorname{Tr}(A_jA_k)=4\delta_{jk}}.
$$

### Q14

#### Solution

**II.2.b.** Posons $A_0=I$ et $S_0=\varnothing$. La formule de Q13 reste valable pour les indices de $0$ à $15$ puisque les quinze autres matrices ont une trace nulle. Dans une relation $\sum_j c_jA_j=0$, multiplions à gauche par $A_k$ et prenons la trace. On obtient $4c_k=0$ pour chaque $k$.

La famille est libre et comporte seize éléments, soit la dimension de $\mathcal A$ sur $\mathbb C$. **Les matrices $A_0,\ldots,A_{15}$ forment une base de $\mathcal A$.**

### Q15

#### Solution

**II.2.c.** Toute matrice $D$ commutant avec les quatre générateurs commute avec leurs produits, puis avec toute combinaison linéaire des $A_j$. Elle commute donc avec toutes les matrices élémentaires.

La commutation avec $E_{rr}$ assure que $D$ préserve la droite engendrée par le $r$-ième vecteur de base. Ainsi $D$ est diagonale. Si ses coefficients diagonaux sont $d_r$, la commutation avec $E_{rs}$ donne $d_rE_{rs}=d_sE_{rs}$. Ils sont tous égaux. Réciproquement, tout multiple de $I$ convient. **L'ensemble cherché est $\mathbb C I$.**

### Q16

#### Solution

**II.3 — Option P′.** Découpons les matrices données en blocs d'ordre deux. On lit $H_1$ et, pour $p$ de $2$ à $4$, $H_p$ :

$$
\begin{aligned}
H_1&=\begin{pmatrix}I_2&0\\0&-I_2\end{pmatrix},\\
H_p&=\begin{pmatrix}0&D_p\\D_p&0\end{pmatrix}.
\end{aligned}
$$

Les blocs sont

$$
\begin{aligned}
D_2&=\begin{pmatrix}0&1\\1&0\end{pmatrix},\\
D_3&=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\\
D_4&=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\end{aligned}
$$

On vérifie que $D_2$ et $D_3$ ont pour carré $I_2$ et que

$$
\begin{aligned}
D_2D_3&=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\\
&=-D_3D_2.
\end{aligned}
$$

Or $D_4=iD_3D_2$. Le calcul de Q5, valable en toute taille pour le carré et l'anticommutation, donne $D_4^2=I_2$ et l'anticommutation de $D_4$ avec les deux autres blocs.

On a $H_1^2=I$. Pour $p,q$ de $2$ à $4$, le calcul par blocs donne

$$
\begin{aligned}
H_1H_p&=\begin{pmatrix}0&D_p\\-D_p&0\end{pmatrix}\\
&=-H_pH_1,\\
H_pH_q&=\begin{pmatrix}D_pD_q&0\\0&D_pD_q\end{pmatrix}.
\end{aligned}
$$

En distinguant $p=q$ et $p\ne q$, on obtient bien **quatre matrices de carré $I$ qui anticommutent deux à deux**.

## Partie III — Similitude simultanée

### Q17

#### Solution

**III.1.a.** Soit $L$ inversible. Pour $A'_p=L^{-1}A_pL$, les facteurs centraux $L$ et $L^{-1}$ se simplifient dans chaque produit. Ainsi $(A'_p)^2=L^{-1}A_p^2L$, soit $(A'_p)^2=I$. Pour $p\ne q$,

$$
\begin{aligned}
A'_pA'_q+A'_qA'_p&=L^{-1}(A_pA_q+A_qA_p)L\\
&=0.
\end{aligned}
$$

**Les hypothèses de II.1 sont conservées.**

### Q18

#### Solution

**III.1.b.** D'après Q12, **$L=A_{15}$ convient**. En effet, $L$ est son propre inverse et anticommute avec chaque générateur. Ainsi $L^{-1}A_pL=-A_p$ pour les quatre indices.

Plus généralement, si $L$ convient, $LA_{15}$ commute avec les quatre générateurs et est donc scalaire par Q15. Les choix possibles sont exactement les multiples non nuls de $A_{15}$.

### Q19

#### Solution

**III.2.a.** Soient $B_1,\ldots,B_4$ quatre autres matrices de carré $I$ qui anticommutent deux à deux. Construisons les $B_j$ suivant les conventions de II.1 et posons $B_0=I$. Dans la suite de cette partie, les indices $h,k$ parcourent les entiers de $0$ à $15$. Notons $\ell(h,k)$ l'indice associé à $S_h\mathbin{\triangle}S_k$.

D'après la réduction de Q13, le coefficient du produit dépend des facteurs $i$ dans les définitions et du nombre d'échanges nécessaires au rangement des indices. Ces données sont identiques pour les deux familles. En posant $\ell=\ell(h,k)$, il vient

$$
\begin{aligned}
A_hA_k&=\lambda_{h,k}A_\ell,\\
B_hB_k&=\lambda'_{h,k}B_\ell.
\end{aligned}
$$

Par conséquent,

$$
\boxed{\lambda'_{h,k}=\lambda_{h,k}}.
$$

L'indice $\ell$ est le même dans l'ordre inverse. Comme toutes les matrices de la base sont de carré $I$,

$$
\begin{aligned}
I&=(A_hA_k)(A_kA_h)\\
&=\lambda_{h,k}\lambda_{k,h}A_\ell^2.
\end{aligned}
$$

Ainsi

$$
\boxed{\lambda_{h,k}\lambda_{k,h}=1}.
$$

### Q20

#### Solution

**III.2.b — Option P′.** Pour $X\in\mathcal A$, sommons sur les seize indices en posant

$$
M(X)=\sum_k A_kXB_k.
$$

À $h$ fixé, l'application $k\mapsto\ell(h,k)$ est une permutation, car prendre deux fois la différence symétrique avec $S_h$ redonne la partie initiale. D'après Q19,

$$
\begin{aligned}
A_hM(X)B_h&=\sum_k(A_hA_k)X(B_kB_h)\\
&=\sum_k\lambda_{h,k}\lambda_{k,h}A_{\ell(h,k)}XB_{\ell(h,k)}\\
&=\sum_k A_{\ell(h,k)}XB_{\ell(h,k)}.
\end{aligned}
$$

Par changement d'indice, avec $M=M(X)$,

$$
\boxed{A_hMB_h=M}.
$$

### Q21

#### Solution

**III.2.c — Option P′.** Fixons une ligne $r$. Le coefficient d'indice $(r,s)$ de $A_kE_{rs}B_k$ vaut $(A_k)_{rr}(B_k)_{ss}$. On somme sur les quatre colonnes.

$$
\begin{aligned}
\sum_s\bigl(M(E_{rs})\bigr)_{rs}&=\sum_k(A_k)_{rr}\operatorname{Tr}(B_k)\\
&=4.
\end{aligned}
$$

En effet, seul $B_0$ a une trace non nulle et $A_0$ est l'identité. Au moins un terme de la somme est non nul. **Il existe donc une matrice élémentaire $X$ telle que $M(X)\ne 0$.**

### Q22

#### Solution

**III.2.d — Option P′.** Pour $Y\in\mathcal A$, posons

$$
N=\sum_k B_kYA_k.
$$

En appliquant Q20 aux deux familles puis en les échangeant, on obtient $A_hM=MB_h$ et $B_hN=NA_h$. Il s'ensuit que

$$
\begin{aligned}
A_hMN&=MB_hN\\
&=MNA_h.
\end{aligned}
$$

Ainsi $MN$ commute avec tous les $A_h$ et est scalaire par Q15. Par cyclicité et Q20,

$$
\begin{aligned}
\operatorname{Tr}(MN)&=\sum_k\operatorname{Tr}(MB_kYA_k)\\
&=\sum_k\operatorname{Tr}(A_kMB_kY)\\
&=16\operatorname{Tr}(MY).
\end{aligned}
$$

Puisque $\operatorname{Tr}(I)=4$, on en déduit

$$
\boxed{MN=4\operatorname{Tr}(MY)I}.
$$

Choisissons $X$ par Q21 pour que $M\ne 0$. Q2 fournit alors $Y$ tel que $\operatorname{Tr}(MY)\ne 0$. Le produit $MN$ est inversible, donc $M$ l'est aussi, par multiplicativité du déterminant. De $A_hM=MB_h$ on tire, pour les seize indices,

$$
\boxed{B_h=M^{-1}A_hM}.
$$

## Partie IV — Changements orthogonaux et équations aux dérivées partielles

### Q23

#### Solution

**IV.1.a.** Soit $T=(t_{p,q})$ orthogonale réelle d'ordre quatre. Posons $C_p=\sum_r t_{p,r}A_r$, les indices spatiaux allant de $1$ à $4$. Les relations de II.1 s'écrivent $A_rA_s+A_sA_r=2\delta_{rs}I$. En développant et en utilisant l'orthonormalité des lignes de $T$,

$$
\begin{aligned}
C_pC_q+C_qC_p&=\sum_{r,s}t_{p,r}t_{q,s}(A_rA_s+A_sA_r)\\
&=2\left(\sum_r t_{p,r}t_{q,r}\right)I\\
&=2\delta_{pq}I.
\end{aligned}
$$

Pour $p=q$, on obtient **$C_p^2=I$**. Pour $p\ne q$, on a **$C_pC_q+C_qC_p=0$**.

### Q24

#### Solution

**IV.1.b.** Le quadruplet des $C_p$ vérifie donc les hypothèses de II.1. En prenant $B_p=C_p$ dans Q22, on obtient une même matrice inversible $R\in\mathcal A$ telle que, pour les quatre indices,

$$
\boxed{C_p=R^{-1}A_pR}.
$$

### Q25

#### Solution

**IV.2.** Notons $\partial_p$ la dérivée par rapport à $x_p$ et posons $D=\sum_p A_p\partial_p$, les matrices agissant à gauche. Soit $\Omega$ un ouvert de $\mathbb R^5$. Considérons une solution $\Phi$ de $E_2$ sur $\Omega$. On a $\partial_0\Phi=D\Phi$. Les matrices sont constantes et les dérivées mixtes commutent puisque $\Phi$ est de classe $\mathcal C^\infty$. Regroupons les termes mixtes suivant les six paires non ordonnées d'indices distincts.

$$
\begin{aligned}
\partial_0^2\Phi&=D\partial_0\Phi\\
&=D^2\Phi\\
&=\sum_p A_p^2\partial_p^2\Phi+\sum_{\{p,q\}}(A_pA_q+A_qA_p)\partial_p\partial_q\Phi.
\end{aligned}
$$

La somme sur les paires s'annule et les carrés valent $I$. On obtient exactement $E_1$ sur $\Omega$,

$$
\boxed{\sum_p\partial_p^2\Phi=\partial_0^2\Phi}.
$$

### Q26

#### Solution

**IV.3.** Écrivons $\Theta(x_0,x')=(x_0,Tx')$ pour $x'\in\mathbb R^4$. L'ensemble $\Theta^{-1}(\Omega)$ est ouvert par continuité. La fonction $\Psi=R^{-1}(\Phi\circ\Theta)$ y est de classe $\mathcal C^\infty$.

Pour $x$ dans cet ouvert, posons $y=\Theta(x)$. Par la règle de dérivation des fonctions composées, pour chaque indice spatial $p$,

$$
\begin{aligned}
\partial_p\Psi(x)&=R^{-1}\sum_q t_{q,p}(\partial_q\Phi)(y),\\
\partial_0\Psi(x)&=R^{-1}(\partial_0\Phi)(y).
\end{aligned}
$$

D'après Q24, $C_qR^{-1}=R^{-1}A_q$. Regroupons les termes suivant $q$ et appliquons $E_2$ au point $y$.

$$
\begin{aligned}
\sum_p A_p\partial_p\Psi(x)&=\sum_q\left(\sum_p t_{q,p}A_p\right)R^{-1}(\partial_q\Phi)(y)\\
&=\sum_q C_qR^{-1}(\partial_q\Phi)(y)\\
&=R^{-1}\sum_q A_q(\partial_q\Phi)(y)\\
&=R^{-1}(\partial_0\Phi)(y)\\
&=\partial_0\Psi(x).
\end{aligned}
$$

**La fonction $\Psi$ est donc solution de $E_2$ sur $\Theta^{-1}(\Omega)$.**

## Bilan

La trace permet d'établir que les seize produits normalisés forment une base de $\mathcal M_4(\mathbb C)$. La somme de III.2 fournit ensuite une même matrice de passage pour les quatre générateurs. L'anticommutation élimine les dérivées mixtes dans le carré de $D$, tandis que la similitude simultanée assure l'invariance de $E_2$ sous le changement de variables de IV.3.
