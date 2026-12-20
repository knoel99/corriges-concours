# X-ENS M prime — Deuxième composition de mathématiques 1987 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/767d99d88f269b0e9b1fc7fd8dbc5b2c9181fe32#diff-9f355736c0234fa96133ea37c76437271e4585d70a9cf67c42e65675277a9975) |

## Présentation du sujet

Cette épreuve de quatre heures étudie les familles de quatre involutions qui anticommutent deux à deux dans $\mathcal A=\mathcal M_4(\mathbb C)$. On note $I$ la matrice identité et $\mathrm{Tr}$ la trace matricielle. Après l’étude de deux involutions, on construit une base de $\mathcal A$, puis on établit la similitude simultanée de deux familles. La dernière partie applique ce résultat à un système différentiel lié à l’équation des ondes.

Les 33 questions suivent l’option M′. Les repères de l’énoncé figurent au début des solutions. On traite la version par blocs de II.3 et la version de III.2.b à III.4.c réservée à M′.

## Partie I — Deux involutions qui anticommutent

### Q1

#### Solution

**I.1.a.** Pour $A=(a_{rs})$ et $B=(b_{rs})$, les indices variant de 1 à 4, on a

$$
\begin{aligned}
\mathrm{Tr}(AB)&=\sum_{r,s}a_{rs}b_{sr}\\
&=\sum_{s,r}b_{sr}a_{rs}\\
&=\mathrm{Tr}(BA).
\end{aligned}
$$

### Q2

#### Solution

**I.1.b.** Soit $a_{rs}$ un coefficient non nul de $A$. En notant $E_{sr}$ la matrice dont l’unique coefficient non nul est un 1 en position $(s,r)$, on choisit **$B=E_{sr}$**. En effet,

$$
\mathrm{Tr}(AE_{sr})=a_{rs}.
$$

### Q3

#### Solution

**I.2.a.** Supposons $A^2=I$, $B^2=I$ et $AB=-BA$. Par cyclicité, puis par anticommutation, on obtient respectivement

$$
\begin{aligned}
\mathrm{Tr}(BAB)&=\mathrm{Tr}(AB^2)\\
&=\mathrm{Tr}(A),\\
\mathrm{Tr}(BAB)&=-\mathrm{Tr}(AB^2)\\
&=-\mathrm{Tr}(A).
\end{aligned}
$$

Ainsi **la trace de $A$ est nulle**, et celle de $B$ aussi en échangeant les rôles.

### Q4

#### Solution

**I.2.b.** Les deux matrices sont annulées par le polynôme scindé à racines simples $X^2-1$. Elles sont donc diagonalisables. Pour chacune, les multiplicités de $1$ et de $-1$ ont pour somme 4 et pour différence la trace, nulle. **Les valeurs propres sont $1$ et $-1$, toutes deux doubles.**

### Q5

#### Solution

**I.2.c.** Posons $D=iAB$. Les relations de I.2.a donnent

$$
\begin{aligned}
D^2&=-ABAB\\
&=A^2B^2\\
&=I,\\
AD+DA&=i(B-B)\\
&=0,\\
BD+DB&=i(-A+A)\\
&=0.
\end{aligned}
$$

La cyclicité donne $\mathrm{Tr}(AB)=\mathrm{Tr}(BA)$, tandis que $BA=-AB$. Donc **$\mathrm{Tr}(AB)=0$**. Appliquons I.2.b au couple $(A,D)$. **Les valeurs propres de $iAB$ sont $1$ et $-1$, toutes deux doubles.**

### Q6

#### Solution

**I.3.a.** Soient $\alpha$ et $\beta$ les endomorphismes de $\mathbb C^4$ de l’énoncé. Leurs matrices dans la base choisie sont respectivement $A$ et $B$. Pour chacun de ces endomorphismes $u$, l’espace $P_u$ des points fixes est l’espace propre pour $1$. L’autre espace propre maximal $\Pi_u$ est celui associé à $-1$. D’après I.2.b, **les quatre espaces sont de dimension 2**.

### Q7

#### Solution

**I.3.b.** On a $\mathbb C^4=P_u\oplus\Pi_u$, car $1\neq-1$ donne $P_u\cap\Pi_u=\{0\}$ et $2+2=4$. Pour $x\in P_u$ et $y\in\Pi_u$,

$$
u(x+y)=x-y.
$$

Ainsi **$\alpha$ est la symétrie par rapport à $P_\alpha$ parallèlement à $\Pi_\alpha$**. De même, **$\beta$ est la symétrie par rapport à $P_\beta$ parallèlement à $\Pi_\beta$**.

### Q8

#### Solution

**I.3.c.** Les deux espaces propres d’un même endomorphisme sont supplémentaires. Si $\alpha x=\varepsilon x$ et $\beta x=\eta x$, avec les deux signes dans $\{-1,1\}$, alors

$$
\begin{aligned}
0&=(\alpha\beta+\beta\alpha)x\\
&=2\varepsilon\eta x.
\end{aligned}
$$

Il vient $x=0$. **Les six intersections deux à deux sont réduites à $\{0\}$.**

### Q9

#### Solution

**I.3.d.** Pour $x\in P_\beta$, l’anticommutation donne $\beta(\alpha x)=-\alpha x$. D’où $\alpha(P_\beta)\subset\Pi_\beta$. L’injectivité de $\alpha$ donne l’égalité des dimensions. Par le même argument pour $\beta$,

$$
\begin{aligned}
\boxed{\alpha(P_\beta)=\Pi_\beta}\\
\boxed{\beta(P_\alpha)=\Pi_\alpha}
\end{aligned}
$$

## Partie II — Une base de l’algèbre des matrices

On suppose que $A_1,\ldots,A_4$ sont de carré $I$ et anticommutent deux à deux.

### Q10

#### Solution

**II.1.a.** Chaque $A_p$ forme avec un autre générateur un couple de la partie I. Les matrices $A_5,\ldots,A_{10}$ sont les produits $iA_pA_{p'}$ pour les couples croissants pris dans l’ordre lexicographique. Par I.2.a à I.2.c, **les dix matrices sont de carré $I$, de trace nulle et de valeurs propres $1$ et $-1$, doubles**.

### Q11

#### Solution

**II.1.b.** Soit $A_s=iA_pA_{p'}A_{p''}$ pour l’un des triplets $234,134,124,123$, dans cet ordre. Trois échanges de facteurs distincts permettent de regrouper les facteurs identiques dans le carré. Ainsi

$$
\begin{aligned}
A_s^2&=i^2(-1)^3I\\
&=I.
\end{aligned}
$$

Le générateur d’indice absent $q$ franchit trois facteurs, donc $A_qA_s=-A_sA_q$. Les indices $q$ correspondant à $s$ de 11 à 14 sont respectivement $1,2,3,4$. D’après I.2, **chaque $A_s$ est de trace nulle et admet $1$ et $-1$ comme valeurs propres doubles**.

### Q12

#### Solution

**II.1.c.** Pour $A_{15}=A_1A_2A_3A_4$, le carré requiert six échanges. Ainsi $A_{15}^2=I$. Chacun des quatre générateurs anticommute avec les trois autres, donc avec $A_{15}$. Il s’ensuit que **$A_{15}$ est de trace nulle et de valeurs propres $1$ et $-1$ doubles**.

### Q13

#### Solution

**II.2.a.** Notons dès maintenant $A_0=I$. À chaque $A_j$ correspond l’ensemble $S_j$ des indices de ses facteurs, avec $S_0=\varnothing$. Les seize ensembles sont les seize parties de $\{1,2,3,4\}$.

Dans $A_jA_k$, les échanges de facteurs distincts ne changent que le signe, et les paires de facteurs égaux se suppriment. Le produit est donc un multiple non nul de la matrice dont l’ensemble d’indices est $S_j\mathbin{\triangle}S_k$, la différence symétrique. Pour $j\ne k$, cet ensemble est non vide et la trace est nulle. Pour $j=k$, le produit vaut $I$. Ainsi, y compris pour l’indice 0,

$$
\boxed{\mathrm{Tr}(A_jA_k)=4\delta_{jk}.}
$$

### Q14

#### Solution

**II.2.b.** Si $\sum_j x_j A_j=0$, on multiplie à gauche par $A_k$ et on prend la trace. II.2.a donne $4x_k=0$ pour tout $k$. La famille est libre et compte 16 éléments, soit la dimension de $\mathcal A$. **La famille $(A_0,\ldots,A_{15})$ est une base de $\mathcal A$.**

### Q15

#### Solution

**II.2.c.** Une matrice $Z$ qui commute avec les quatre générateurs commute avec leurs produits et donc, par II.2.b, avec toute matrice. La commutation avec chaque $E_{rr}$ impose que $Z$ soit diagonale. Celle avec $E_{rs}$ impose alors $z_{rr}=z_{ss}$. La réciproque est immédiate. **Le commutant cherché est $\mathbb C I$.**

### Q16

#### Solution

**II.3 — Option M′.** Les blocs de l’énoncé sont

$$
\begin{aligned}
m_1&=I_2,\\
m_2&=\begin{pmatrix}0&1\\1&0\end{pmatrix},\\
m_3&=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\\
m_4&=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.
\end{aligned}
$$

Chacun a pour carré $I_2$. Le calcul direct donne

$$
\begin{aligned}
m_2m_3&=i m_4,\\
m_3m_4&=i m_2,\\
m_4m_2&=i m_3.
\end{aligned}
$$

Les blocs étant hermitiens, le passage à l’adjoint donne les produits dans l’ordre inverse avec le signe opposé. Les matrices

$$
\begin{aligned}
H_1&=\begin{pmatrix}I_2&0\\0&-I_2\end{pmatrix},\\
H_p&=\begin{pmatrix}0&m_p\\m_p&0\end{pmatrix}
\end{aligned}
$$

pour $p$ de 2 à 4 ont donc toutes pour carré $I$. Pour ces mêmes indices,

$$
\begin{aligned}
H_1H_p&=\begin{pmatrix}0&m_p\\-m_p&0\end{pmatrix}\\
&=-H_pH_1,\\
H_pH_q&=\begin{pmatrix}m_pm_q&0\\0&m_pm_q\end{pmatrix}.
\end{aligned}
$$

La dernière formule donne $H_pH_q=-H_qH_p$ si $p\ne q$. **Les quatre matrices vérifient les hypothèses de II.1.**

## Partie III — Similitude simultanée

Les indices $h,j,k$ parcourent désormais les entiers de 0 à 15, et $p$ ceux de 1 à 4.

### Q17

#### Solution

**III.1.a.** La conjugaison $X\mapsto L^{-1}XL$ par une matrice inversible préserve l’addition, les produits et $I$. En l’appliquant aux relations de II.1, on trouve, pour $p$ et $q$ distincts,

$$
\begin{aligned}
(A'_p)^2&=I,\\
A'_pA'_q+A'_qA'_p&=0.
\end{aligned}
$$

**La famille conjuguée convient.**

### Q18

#### Solution

**III.1.b.** D’après II.1.c, $A_{15}$ est inversible et anticommute avec chaque $A_p$. On peut donc prendre **$L=A_{15}$**. Plus généralement, si $L$ convient, le produit $LA_{15}$ commute avec les quatre générateurs. Par II.2.c, **les choix possibles sont exactement les multiples non nuls de $A_{15}$**.

### Q19

#### Solution

**III.2.a.** Soient $B_1,\ldots,B_4$ quatre involutions qui anticommutent deux à deux. On pose $B_0=I$ et on définit les autres $B_k$ par les mêmes produits que les $A_k$.

Notons $h\star k$ l’indice associé à $S_h\mathbin{\triangle}S_k$. Les échanges, les suppressions de carrés et les facteurs $i$ de II.1 sont les mêmes pour les deux familles. Ainsi

$$
\begin{aligned}
A_hA_k&=\lambda_{h,k}A_{h\star k},\\
B_hB_k&=\lambda'_{h,k}B_{h\star k},\\
\lambda'_{h,k}&=\lambda_{h,k}.
\end{aligned}
$$

Le produit $(A_hA_k)(A_kA_h)$ vaut $I$. Comme $k\star h=h\star k$ et que $A_{h\star k}$ est de carré $I$, on en déduit

$$
\boxed{\lambda_{h,k}\lambda_{k,h}=1.}
$$

### Q20

#### Solution

**III.2.b — Option M′.** On considère les trois endomorphismes

$$
\begin{aligned}
\rho(X)&=\sum_k A_kXA_k,\\
\sigma(X)&=\sum_k A_kXB_k,\\
\tau(X)&=\sum_k B_kXA_k.
\end{aligned}
$$

Pour $h$ fixé, l’application $k\mapsto h\star k$ est sa propre réciproque, donc une permutation. Par III.2.a,

$$
\begin{aligned}
A_h\sigma(X)B_h&=\sum_k\lambda_{h,k}\lambda_{k,h}A_{h\star k}XB_{h\star k}\\
&=\sum_k A_{h\star k}XB_{h\star k}\\
&=\sigma(X).
\end{aligned}
$$

En remplaçant les $B_k$ par les $A_k$, puis en échangeant les deux familles dans le calcul initial, on obtient

$$
\begin{aligned}
A_h\rho(X)A_h&=\rho(X),\\
B_h\tau(X)A_h&=\tau(X).
\end{aligned}
$$

En sommant chacune des trois identités sur $h$, le premier membre donne $F(F(X))$ et le second $16F(X)$, puisqu’il ne dépend pas de $h$ : on a donc $F^2=16F$ pour chacun des trois endomorphismes $F$. **Un polynôme annulateur commun est $X(X-16)$.**

### Q21

#### Solution

**III.2.c.** Puisque les $A_h$ et les $B_h$ sont de carré $I$, les identités de III.2.b s’écrivent

$$
\begin{aligned}
A_h\rho(X)&=\rho(X)A_h,\\
A_h\sigma(X)&=\sigma(X)B_h,\\
B_h\tau(Y)&=\tau(Y)A_h.
\end{aligned}
$$

Ainsi $A_h\sigma(X)\tau(Y)=\sigma(X)\tau(Y)A_h$. Par II.2.c, **$\rho(X)$ et $\sigma(X)\tau(Y)$ sont des multiples de $I$ et commutent avec toute matrice.**

### Q22

#### Solution

**III.2.d.** Par cyclicité et puisque $A_k^2=I$,

$$
\begin{aligned}
\mathrm{Tr}(\rho(X))&=\sum_k\mathrm{Tr}(XA_k^2)\\
&=16\,\mathrm{Tr}(X).
\end{aligned}
$$

La trace de $I$ vaut 4, donc III.2.c donne

$$
\boxed{\rho(X)=4\,\mathrm{Tr}(X)I.}
$$

Ainsi $\rho(I)=16I$ et $\rho(A_j)=0$ pour $j$ non nul. On en déduit

$$
\begin{aligned}
\operatorname{Im}\rho&=\mathbb C I,\\
\ker\rho&=\ker\mathrm{Tr}\\
&=\operatorname{Vect}(A_1,\ldots,A_{15}),\\
\operatorname{Mat}_{(A_j)}(\rho)&=\begin{pmatrix}16&0\\0&0_{15}\end{pmatrix}.
\end{aligned}
$$

Le bloc $0_{15}$ est carré d’ordre 15. **Les valeurs propres sont 16, simple, et 0, de multiplicité 15.**

### Q23

#### Solution

**III.2.e.** Posons $S=\sigma(X)$. Comme $SB_k=A_kS$, on trouve

$$
\begin{aligned}
S\tau(Y)&=\sum_k SB_kYA_k\\
&=\rho(SY)\\
&=4\,\mathrm{Tr}(SY)I.
\end{aligned}
$$

En particulier,

$$
\boxed{\mathrm{Tr}(\sigma(X)\tau(Y))=16\,\mathrm{Tr}(\sigma(X)Y).}
$$

Si $S$ est non nulle, I.1.b fournit $Y$ tel que $\mathrm{Tr}(SY)\ne0$. Le produit $S\tau(Y)$ est alors inversible, donc **$S$ est inversible**.

### Q24

#### Solution

**III.2.f.** Par II.2.a, la coordonnée d’indice $j$ de $\sigma(X)$ dans la base $(A_j)$ est

$$
\boxed{x_j(\sigma(X))=\frac14\mathrm{Tr}(A_j\sigma(X)).}
$$

En sommant les coordonnées diagonales, puis en regroupant les termes d’indice $k$ fixé, on obtient la trace de l’endomorphisme

$$
\begin{aligned}
\operatorname{tr}_{\mathcal A}(\sigma)&=\frac14\sum_j\mathrm{Tr}(A_j\sigma(A_j))\\
&=\frac14\sum_{j,k}\mathrm{Tr}(A_jA_kA_jB_k)\\
&=\frac14\sum_k\mathrm{Tr}(\rho(A_k)B_k)\\
&=\frac14\mathrm{Tr}(16I)\\
&=16.
\end{aligned}
$$

Seul $k=0$ subsiste d’après III.2.d. Comme $\sigma/16$ est un projecteur de trace 1, **$\sigma$ a pour rang 1 et pour valeurs propres 16, simple, et 0, de multiplicité 15.**

### Q25

#### Solution

**III.3.a.** Par III.2.e et III.2.b, tout $M$ non nul de l’image de $\sigma$ est inversible et vérifie $A_pM=MB_p$. Ainsi $B_p=M^{-1}A_pM$ pour tout $p$.

Réciproquement, ces égalités de similitude s’étendent par produits aux seize matrices. Comme $A_kM=MB_k$ et $B_k^2=I$, on a $A_kMB_k=M$ pour chaque $k$. D’où $\sigma(M)=16M$, ce qui place $M$ dans l’image. Cette image est une droite par III.2.f. Si $P$ en est un élément non nul, **l’ensemble des solutions est $\operatorname{Im}\sigma\setminus\{0\}$, soit $\mathbb C^*P$.**

### Q26

#### Solution

**III.3.b.** En substituant $B_k=P^{-1}A_kP$ dans $\sigma$, il vient

$$
\begin{aligned}
\sigma(X)&=\rho(XP^{-1})P\\
&=4\,\mathrm{Tr}(XP^{-1})P.
\end{aligned}
$$

Le facteur $P$ est non nul. **Les matrices du noyau de $\sigma$ sont donc exactement celles qui vérifient $\mathrm{Tr}(XP^{-1})=0$.**

### Q27

#### Solution

**III.4.a.** Prenons

$$
\boxed{U=H_1H_2H_3.}
$$

Chacun des trois facteurs commute avec le produit puisqu’il franchit deux autres facteurs. En revanche $H_4$ en franchit trois, donc anticommute avec $U$. Chaque $H_p$ a pour déterminant 1 d’après II.1.a, d’où $\det U=1$. De plus $U$ est réelle et $U^2=-I$ par trois échanges.

Les trois premières matrices sont réelles et $\overline{H_4}=-H_4$. On a donc pour tout $p$

$$
\boxed{\overline{H_p}=U^{-1}H_pU.}
$$

### Q28

#### Solution

**III.4.b.** Soit $Q$ telle que $H_p=Q^{-1}A_pQ$, dont l’existence découle de III.3.a. Posons

$$
\boxed{V=QU(\overline Q)^{-1}.}
$$

On calcule

$$
\begin{aligned}
V^{-1}A_pV&=\overline Q\,U^{-1}Q^{-1}A_pQU(\overline Q)^{-1}\\
&=\overline Q\,U^{-1}H_pU(\overline Q)^{-1}\\
&=\overline Q\,\overline{H_p}(\overline Q)^{-1}\\
&=\overline{A_p}.
\end{aligned}
$$

Le déterminant de $V$ vaut $\det Q/\overline{\det Q}$, donc a pour module 1. Comme $U$ est réelle,

$$
\begin{aligned}
V\overline V&=QU^2Q^{-1}\\
&=-I.
\end{aligned}
$$

### Q29

#### Solution

**III.4.c.** Supposons les $A_p$ hermitiennes et notons $S^*$ l’adjointe de $S$. Soit $S$ inversible telle que $A_pS=SD_p$ pour les quatre indices. Si les matrices $D_p$ sont hermitiennes, l’adjonction donne $S^*A_p=D_pS^*$. Ainsi

$$
\begin{aligned}
A_pSS^*&=SD_pS^*\\
&=SS^*A_p.
\end{aligned}
$$

Par II.2.c, $SS^*=cI$ avec $c>0$, puisque $SS^*$ est hermitienne définie positive.

Pour $S=V$, les matrices $D_p=\overline{A_p}$ sont hermitiennes. Le déterminant donne $c^4=1$, donc $c=1$. Ainsi $V^*=V^{-1}$. Or III.4.b donne $\overline V=-V^{-1}$. Par conjugaison de $V^*=-\overline V$,

$$
\begin{aligned}
\boxed{V^{\mathsf T}=-V}\\
\boxed{V=(V^*)^{-1}}
\end{aligned}
$$

Pour $S=Q$, les matrices $D_p=H_p$ sont hermitiennes d’après II.3. On obtient $QQ^*=cI$ pour un réel strictement positif $c$. **La matrice $Q/\sqrt c$ est unitaire et réalise les mêmes similitudes.**

## Partie IV — Un système différentiel et l’équation des ondes

Dans cette partie, les indices spatiaux varient de 1 à 4. La matrice $T=(t_{p,q})$ est orthogonale réelle et $C_p=\sum_q t_{p,q}A_q$.

### Q30

#### Solution

**IV.1.a.** Les relations de II.1 s’écrivent $A_rA_s+A_sA_r=2\delta_{rs}I$. Par bilinéarité et orthonormalité des lignes de $T$,

$$
\begin{aligned}
C_pC_q+C_qC_p&=\sum_{r,s}t_{p,r}t_{q,s}(A_rA_s+A_sA_r)\\
&=2\Bigl(\sum_r t_{p,r}t_{q,r}\Bigr)I\\
&=2\delta_{pq}I.
\end{aligned}
$$

Ainsi **$C_p^2=I$** et, pour deux indices distincts, **$C_pC_q+C_qC_p=0$**.

### Q31

#### Solution

**IV.1.b.** Les quatre $C_p$ satisfont aux hypothèses de II.1. Par III.3.a appliqué à $B_p=C_p$, **il existe une même matrice inversible $R$** telle que, pour tout $p$,

$$
\boxed{C_p=R^{-1}A_pR.}
$$

### Q32

#### Solution

**IV.2.** Soit $\Omega$ un ouvert de $\mathbb R^5$. Notons $\partial_j$ la dérivation par rapport à $x_j$ et posons $D=\sum_p A_p\partial_p$. Soit $\Phi:\Omega\to\mathcal A$ une solution de $E_2$. Elle est de classe $\mathcal C^\infty$ et vérifie $D\Phi=\partial_0\Phi$. Les matrices sont constantes et, par le théorème de Schwarz, les dérivées mixtes commutent. Par suite,

$$
\begin{aligned}
D^2\Phi&=\sum_p A_p^2\partial_p^2\Phi+\sum_{p<q}(A_pA_q+A_qA_p)\partial_p\partial_q\Phi\\
&=\sum_p\partial_p^2\Phi.
\end{aligned}
$$

D’autre part,

$$
\begin{aligned}
D^2\Phi&=D\partial_0\Phi\\
&=\partial_0D\Phi\\
&=\partial_0^2\Phi.
\end{aligned}
$$

Ainsi **$\Phi$ vérifie $E_1$ sur $\Omega$**.

### Q33

#### Solution

**IV.3.** Écrivons $\Theta(x_0,x')=(x_0,Tx')$. L’ensemble $\Theta^{-1}(\Omega)$ est ouvert par continuité et $\Psi=R^{-1}(\Phi\circ\Theta)$ y est de classe $\mathcal C^\infty$. Pour $y=\Theta(x)$, la règle de la chaîne donne

$$
\begin{aligned}
\partial_0\Psi(x)&=R^{-1}(\partial_0\Phi)(y),\\
\partial_p\Psi(x)&=R^{-1}\sum_q t_{q,p}(\partial_q\Phi)(y).
\end{aligned}
$$

Or, par IV.1,

$$
\begin{aligned}
\sum_p t_{q,p}A_pR^{-1}&=C_qR^{-1}\\
&=R^{-1}A_q.
\end{aligned}
$$

En regroupant les termes selon $q$ et en utilisant $E_2$ en $y$, on obtient

$$
\begin{aligned}
D\Psi(x)&=\sum_q C_qR^{-1}(\partial_q\Phi)(y)\\
&=R^{-1}(D\Phi)(y)\\
&=R^{-1}(\partial_0\Phi)(y)\\
&=\partial_0\Psi(x).
\end{aligned}
$$

**$\Psi$ est donc solution de $E_2$ sur $\Theta^{-1}(\Omega)$.**

## Bilan

Les produits des quatre générateurs fournissent une base de $\mathcal A$ dans laquelle la trace extrait les coordonnées. L’endomorphisme $\sigma$ a pour image une droite dont chaque élément non nul conjugue simultanément les deux familles. Cette similitude permet de transporter les solutions de $E_2$ par tout changement orthogonal des variables spatiales. Le carré de l’opérateur spatial redonne le laplacien et conduit à l’équation des ondes $E_1$.
