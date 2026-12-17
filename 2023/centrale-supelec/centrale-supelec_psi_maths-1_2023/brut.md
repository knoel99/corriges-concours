# Centrale-Supélec PSI — Maths 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f93728976473b670f34fec5474f6d5b26ccaa290#diff-33d2e08a1462fe49236a338a310eff096343eec3524596f6c115cad0c8acbb6c) |

## Présentation du sujet

L'épreuve dure 4 heures et comporte 49 questions. Sur $E=\mathcal M_n(\mathbb R)$, il s'agit de déterminer quelles applications linéaires conservent le rang, le déterminant ou le polynôme caractéristique. Les parties I et II étudient les changements de bases et des transformations candidates. La partie III fournit une forme normale de rang donné. La partie IV établit la classification pour le rang en dimension matricielle $2$ ; la partie V en déduit les deux autres classifications, en utilisant les extensions admises par l'énoncé.

On prend $\chi_M(X)=\det(XI_n-M)$. On note $[x]_{\mathcal B}$ la colonne des coordonnées de $x$ dans la base $\mathcal B$.

## Partie I — Résultats préliminaires

**I.A — Matrices dans plusieurs bases**

### Q1
#### Solution

Par linéarité, $[f(x)]_{\mathcal F}=\mathrm M_{\mathcal E,\mathcal F}(f)[x]_{\mathcal E}$ : le produit à droite forme la combinaison des colonnes de la matrice avec les coordonnées de $x$. En appliquant cette identité à $g$ et à $f(x)$, on obtient
$$[g(f(x))]_{\mathcal G}=\mathrm M_{\mathcal F,\mathcal G}(g)\,\mathrm M_{\mathcal E,\mathcal F}(f)[x]_{\mathcal E}.$$
Comme $[x]_{\mathcal E}$ parcourt $\mathbb R^n$,
$$\boxed{\mathrm M_{\mathcal E,\mathcal G}(g\circ f)=\mathrm M_{\mathcal F,\mathcal G}(g)\,\mathrm M_{\mathcal E,\mathcal F}(f)}$$

### Q2
#### Solution

Appliquons Q1 à $\mathrm{Id}\circ f\circ\mathrm{Id}$ en utilisant successivement les bases $\mathcal F,\mathcal E,\mathcal E,\mathcal G$. Il vient
$$\boxed{\mathrm M_{\mathcal F,\mathcal G}(f)=P\,\mathrm M_{\mathcal E}(f)\,Q}$$
avec $P=\mathrm M_{\mathcal E,\mathcal G}(\mathrm{Id})$ et $Q=\mathrm M_{\mathcal F,\mathcal E}(\mathrm{Id})$. Ces deux matrices sont inversibles car elles représentent des isomorphismes.

**I.B — Valeurs propres et polynômes annulateurs**

### Q3
#### Solution

Pour $k=0$, les deux membres valent $X$. Si $M^kX=\lambda^kX$, multiplier par $M$ donne $M^{k+1}X=\lambda^kMX$, soit $\lambda^{k+1}X$. Par récurrence,
$$\boxed{\forall k\in\mathbb N,\quad M^kX=\lambda^kX}$$

### Q4
#### Solution

En combinant les identités de Q3 avec les coefficients de $\Pi$, on obtient $\Pi(M)X=\Pi(\lambda)X$. Si $\Pi(M)=0_n$, alors $\Pi(\lambda)X=0$. Comme $X\ne0$, **$\Pi(\lambda)=0$**.

## Partie II — Étude de quelques endomorphismes de $\mathcal M_n(\mathbb R)$

**II.A — Multiplication à gauche par une matrice donnée**

### Q5
#### Solution

Pour $M,N\in E$ et $s,t\in\mathbb R$,
$$A(sM+tN)=sAM+tAN.$$
Les produits étant dans $E$, **$\Gamma_A$ est un endomorphisme de $E$**.

### Q6
#### Solution

On a $\operatorname{Im}(AM)=A(\operatorname{Im}M)$. Si $A$ est inversible, sa restriction à $\operatorname{Im}M$ est un isomorphisme sur cette image transformée. Les dimensions sont égales : **$\Gamma_A$ conserve le rang**.

### Q7
#### Solution

Pour $s,t\in\mathbb R$, la distributivité donne $\Gamma_{sA+tB}(M)=s\Gamma_A(M)+t\Gamma_B(M)$ pour tout $M$. D'où la linéarité de $\Gamma$. Si $\Gamma_A=0$, son évaluation en $I_n$ donne $A=0_n$. Ainsi **$\Gamma$ est linéaire et injective**.

### Q8
#### Solution

L'associativité donne $\Gamma_{AB}=\Gamma_A\circ\Gamma_B$. D'autre part, $\Gamma_{I_n}=\mathrm{Id}_E$. La formule de composition, appliquée par récurrence à $A^{k+1}=AA^k$, donne
$$\boxed{\Gamma_{A^k}=(\Gamma_A)^k\quad(k\in\mathbb N)}$$

### Q9
#### Solution

Pour $\Pi=\sum_{k=0}^p a_k X^k$, la linéarité de $\Gamma$ et Q8 donnent
$$
\begin{aligned}
\Gamma_{\Pi(A)}&=\sum_{k=0}^p a_k\Gamma_{A^k}\\
&=\sum_{k=0}^p a_k(\Gamma_A)^k\\
&=\Pi(\Gamma_A).
\end{aligned}
$$

### Q10
#### Solution

Par Q7 et Q9, $\Pi(\Gamma_A)=0$ équivaut à $\Pi(A)=0_n$. Un endomorphisme est diagonalisable sur $\mathbb R$ si et seulement s'il admet un polynôme annulateur scindé à racines simples sur $\mathbb R$. Les polynômes annulateurs étant les mêmes, **$A$ est diagonalisable si et seulement si $\Gamma_A$ l'est**.

### Q11
#### Solution

Le théorème de Cayley-Hamilton donne $\chi_A(A)=0_n$. Par Q9, **$\chi_A(\Gamma_A)=0$**. Le même théorème appliqué à $\Gamma_A$ donne $\chi_{\Gamma_A}(\Gamma_A)=0$. Par l'équivalence de Q10, **$\chi_{\Gamma_A}(A)=0_n$**.

### Q12
#### Solution

Par Q4 et Q11, toute valeur propre complexe de $\Gamma_A$ est racine de $\chi_A$, donc valeur propre de $A$. Réciproquement, toute valeur propre complexe de $A$ est racine de $\chi_{\Gamma_A}$, donc valeur propre de $\Gamma_A$. Ainsi
$$\boxed{\operatorname{Sp}_{\mathbb C}(\Gamma_A)=\operatorname{Sp}_{\mathbb C}(A)}$$

**II.B — Multiplication à gauche et à droite par des matrices inversibles avec ou sans transposition préalable**

### Q13
#### Solution

Pour $P,Q,R,S$ inversibles, l'associativité et la transposition d'un produit donnent
$$
\begin{aligned}
\Phi_{P,Q}\circ\Phi_{R,S}&=\Phi_{PR,SQ},\\
\Phi_{P,Q}\circ\Psi_{R,S}&=\Psi_{PR,SQ},\\
\Psi_{P,Q}\circ\Phi_{R,S}&=\Psi_{PS^\top,R^\top Q},\\
\Psi_{P,Q}\circ\Psi_{R,S}&=\Phi_{PS^\top,R^\top Q}.
\end{aligned}
$$
Tous les facteurs obtenus sont inversibles : **$\mathcal L_1\cup\mathcal L_2$ est stable par composition**.

**II.B.1 — Propriétés des deux familles**

### Q14
#### Solution

L'équation $N=PMQ$ a pour unique solution $M=P^{-1}NQ^{-1}$. L'équation $N=PM^\top Q$ a pour unique solution $M=(Q^{-1})^\top N^\top(P^{-1})^\top$. Ce sont donc deux automorphismes, de réciproques
$$
\begin{aligned}
(\Phi_{P,Q})^{-1}&=\Phi_{P^{-1},Q^{-1}},\\
(\Psi_{P,Q})^{-1}&=\Psi_{(Q^{-1})^\top,(P^{-1})^\top}.
\end{aligned}
$$

### Q15
#### Solution

La surjectivité de $Q$ donne $\operatorname{Im}(MQ)=\operatorname{Im}M$. Le facteur inversible $P$ à gauche préserve la dimension de l'image par Q6. Enfin, transposer ne change pas le rang. **$\Phi_{P,Q}$ et $\Psi_{P,Q}$ conservent le rang**.

### Q16
#### Solution

Dans les deux cas, le déterminant de l'image de $M$ vaut $\det(PQ)\det M$. Il suffit donc que $\det(PQ)=1$ et, en prenant $M=I_n$, cette condition est nécessaire. La condition cherchée est
$$\boxed{\det(PQ)=1}$$

### Q17
#### Solution

$PMP^{-1}$ est semblable à $M$ et $PM^\top P^{-1}$ est semblable à $M^\top$. Or $\det(XI_n-M^\top)=\det((XI_n-M)^\top)$ vaut $\chi_M(X)$. Par invariance du polynôme caractéristique par similitude, **les deux applications le conservent**.

**II.B.2 — Séparation des deux familles pour $n\ge2$**

### Q18
#### Solution

On a $\mathcal T=\Psi_{I_n,I_n}\in\mathcal L_2$. Notons $E_{ij}$ les matrices élémentaires. Les images de $E_{11}$ et de $E_{12}$ sont la même droite $\mathbb R e_1$. Pour toute $\Phi_{P,Q}$, les deux matrices transformées ont donc la même image $P(\mathbb R e_1)$. En revanche, leurs transposées ont pour images $\mathbb R e_1$ et $\mathbb R e_2$, distinctes. Ainsi **$\mathcal T\notin\mathcal L_1$**.

### Q19
#### Solution

Si $\Phi_{P,Q}=\Psi_{R,S}$, le membre de droite vaut $\Phi_{R,S}\circ\mathcal T$. Il en résulte que $\mathcal T=(\Phi_{R,S})^{-1}\circ\Phi_{P,Q}$ appartient à $\mathcal L_1$ par Q13 et Q14. C'est contraire à Q18 :
$$\boxed{\mathcal L_1\cap\mathcal L_2=\varnothing\quad(n\ge2)}$$

## Partie III — Endomorphismes de rang donné

**III.A — Cas d'un isomorphisme**

### Q20
#### Solution

Le vecteur $f(e_j)$ est le $j$-ième vecteur de $\mathcal B'$. La $j$-ième colonne est donc la $j$-ième colonne de l'identité :
$$\boxed{\mathrm M_{\mathcal B,\mathcal B'}(f)=I_n}$$

**III.B — Cas d'un endomorphisme non nul de noyau non trivial**

### Q21
#### Solution

Si $\sum_{i=1}^k t_i f(e_i)=0$, alors $x=\sum_{i=1}^k t_i e_i$ appartient à $\ker f$. Or $\operatorname{Vect}(e_1,\ldots,e_k)$ est un supplémentaire de $\ker f$ par construction de $\mathcal B$. Ainsi $x=0$, puis tous les $t_i$ sont nuls. **La famille des $f(e_i)$ est libre**.

### Q22
#### Solution

La base $\mathcal B_2$ contient $\dim\ker f$ vecteurs, d'où $k=n-\dim\ker f$. Le noyau étant non trivial, **$k<n$**.

### Q23
#### Solution

Les $k$ premières images sont les $k$ premiers vecteurs de $\mathcal B'$ ; les suivantes sont nulles. D'où
$$\boxed{\mathrm M_{\mathcal B,\mathcal B'}(f)=\operatorname{diag}(I_k,0_{n-k})}$$

**III.C — Forme normale de rang $r$**

### Q24
#### Solution

Si $0<r<n$, appliquons Q23 à l'endomorphisme de matrice canonique $M$. Le théorème du rang donne $k=r$. D'après Q2, on a $J_{n,r}=P_0 M Q_0$ avec $P_0,Q_0$ inversibles. Il suffit donc de prendre $P=P_0^{-1}$ et $Q=Q_0^{-1}$.

Si $r=0$, prendre $P=Q=I_n$ puisque $M=J_{n,0}=0_n$. Si $r=n$, prendre $P=M$ et $Q=I_n$. Dans tous les cas,
$$\boxed{M=\Phi_{P,Q}(J_{n,r})}$$

**III.D — Deux matrices de rang un en dimension deux**

### Q25
#### Solution

Choisissons $x$ tel que $Ax\ne0$ et $y$ non nul dans $\ker A$. Alors $(x,y)$ est une base. Pour $v$ non nul dans $\operatorname{Im}B$, $(Ax,v)$ est aussi une base car les deux droites images sont distinctes. Posons $S=\begin{pmatrix}x&y\end{pmatrix}$ et $P_2=\begin{pmatrix}Ax&v\end{pmatrix}$, par colonnes.

Dans ces bases, $A$ envoie $x$ sur $Ax$ et $y$ sur zéro, tandis que $Bx=\alpha v$ et $By=\beta v$. Le couple $(\alpha,\beta)$ est non nul car $B\ne0$. Avec **$Q_2=S^{-1}$**, on obtient
$$
\begin{aligned}
A&=P_2\begin{pmatrix}1&0\\0&0\end{pmatrix}Q_2,\\
B&=P_2\begin{pmatrix}0&0\\\alpha&\beta\end{pmatrix}Q_2.
\end{aligned}
$$

## Partie IV — Endomorphismes de $\mathcal M_2(\mathbb R)$ conservant le rang

**IV.A — Matrices dans la base canonique**

### Q26
#### Solution

$\mathcal T$ fixe $B_1,B_4$ et échange $B_2,B_3$. Sa matrice est
$$T=\begin{pmatrix}1&0&0&0\\0&0&1&0\\0&1&0&0\\0&0&0&1\end{pmatrix}.$$

### Q27
#### Solution

La transposition est involutive. Le polynôme $(X-1)(X+1)$ annule donc $T$ ; il est scindé à racines simples sur $\mathbb R$. **$T$ est diagonalisable**.

### Q28
#### Solution

Par Q27 et Q4, seules les racines de $X^2-1$ peuvent être des valeurs propres de $\mathcal T$.
Les matrices fixées sont les symétriques ; celles envoyées sur leur opposée sont les antisymétriques. Ainsi
$$
\begin{aligned}
\ker(\mathcal T-\mathrm{Id})&=\operatorname{Vect}(B_1,B_4,B_2+B_3),\\
\ker(\mathcal T+\mathrm{Id})&=\operatorname{Vect}(B_2-B_3).
\end{aligned}
$$
Ces espaces ont respectivement dimensions $3$ et $1$. **Les valeurs propres sont $1$ et $-1$**.

### Q29
#### Solution

Notons $L_1,L_2$ les deux lignes de $M$. Les coordonnées de $M$ s'obtiennent en empilant $L_1^\top,L_2^\top$. La multiplication à droite remplace $L_i^\top$ par $Q^\top L_i^\top$. La multiplication à gauche combine les deux lignes avec les coefficients de $P$. Il vient
$$\mathrm M_{\mathcal B_{\mathrm{ca}}}(\Phi_{P,Q})=\begin{pmatrix}aU&bU\\cU&dU\end{pmatrix},$$
où **$U=Q^\top$**, soit $U=\begin{pmatrix}e&g\\f&h\end{pmatrix}$.

**IV.B — Normalisation d'une application conservant le rang**

### Q30
#### Solution

Si $\Phi(M)=0_2$, la conservation du rang impose $\operatorname{rg}M=0$, donc $M=0_2$. L'endomorphisme $\Phi$ est injectif en dimension finie : **c'est un automorphisme**.

### Q31
#### Solution

Les rangs cherchés sont **$1$, $1$ et $2$**, car $B_1,B_4$ ont rang un et $B_1+B_4=I_2$. Si $\Phi(B_1)$ et $\Phi(B_4)$ avaient la même droite image, leur somme aurait son image dans cette droite, ce qui contredit son rang deux.

Q25 s'applique donc à ces deux matrices. En prenant les inverses des facteurs de Q25, soit $P_1=P_2^{-1}$ et $Q_1=Q_2^{-1}$, la composée $\Phi'=\Phi_{P_1,Q_1}\circ\Phi$ vérifie
$$
\begin{aligned}
\Phi'(B_1)&=B_1,\\
\Phi'(B_4)&=\begin{pmatrix}0&0\\\alpha&\beta\end{pmatrix},
\end{aligned}
$$
avec $(\alpha,\beta)\ne(0,0)$. Par Q14 et Q15, $\Phi'$ reste un automorphisme conservant le rang.

### Q32
#### Solution

En lisant les coordonnées ligne par ligne dans Q31, on trouve
$$
\begin{aligned}
C_1&=(1,0,0,0)^\top,\\
C_4&=(0,0,\alpha,\beta)^\top .
\end{aligned}
$$

### Q33
#### Solution

Chaque $B'_i=\begin{pmatrix}a_i&b_i\\c_i&d_i\end{pmatrix}$ a rang un, comme $B_i$. Son déterminant est nul :
$$\boxed{a_i d_i-b_i c_i=0\quad(1\le i\le4)}$$

### Q34
#### Solution

Pour $i=2,3$, $B_1+B_i$ a rang un : seule sa première ligne ou sa première colonne est non nulle. Son image $B'_1+B'_i$ a donc déterminant nul. Or
$$
\begin{aligned}
\det(B'_1+B'_i)&=(1+a_i)d_i-b_i c_i\\
&=d_i+\det B'_i.
\end{aligned}
$$
Par Q33, **$d_2=d_3=0$**, puis $b_2c_2=b_3c_3=0$.

**IV.C — Cas $c_2=0$**

### Q35
#### Solution

Compte tenu de Q32 et Q34, l'hypothèse $c_2=0$ donne
$$M'=\begin{pmatrix}1&a_2&a_3&0\\0&b_2&b_3&0\\0&0&c_3&c_4\\0&0&0&d_4\end{pmatrix}.$$
Son déterminant $b_2c_3d_4$ est non nul car $\Phi'$ est un automorphisme. Ainsi **$b_2,c_3,d_4$ sont tous non nuls**.

### Q36
#### Solution

De $b_3c_3=0$ et $c_3\ne0$ on déduit $b_3=0$. Les matrices $B_3+B_4$, $B_2+B_4$ et $\sum_{i=1}^4 B_i$ ont toutes rang un : la première n'a qu'une ligne non nulle, la deuxième qu'une colonne non nulle, la troisième a deux lignes égales non nulles. Les déterminants de leurs images sont donc nuls.

Le premier déterminant donne $a_3d_4=0$, donc $a_3=0$. Les deux autres donnent alors
$$
\begin{aligned}
a_2 d_4-b_2 c_4&=0,\\
(1+a_2)d_4-b_2(c_3+c_4)&=0.
\end{aligned}
$$
Par soustraction, $d_4=b_2c_3$, puis, puisque $b_2\ne0$, $c_4=a_2c_3$. **La matrice obtenue est**
$$M'=\begin{pmatrix}1&a_2&0&0\\0&b_2&0&0\\0&0&c_3&c_4\\0&0&0&d_4\end{pmatrix}.$$

### Q37
#### Solution

Posons $U=\begin{pmatrix}1&a_2\\0&b_2\end{pmatrix}$. Q36 donne $M'=\operatorname{diag}(U,c_3U)$. Par Q29, c'est la matrice de $\Phi_{P,Q}$ avec $P=\operatorname{diag}(1,c_3)$ et $Q=U^\top$. Ces deux facteurs sont inversibles par Q35. Ainsi $\Phi'=\Phi_{P,Q}$, puis $\Phi=(\Phi_{P_1,Q_1})^{-1}\circ\Phi'$ appartient à **$\mathcal L_1$** par Q13 et Q14.

**IV.D — Cas $c_2\ne0$**

### Q38
#### Solution

Ici $b_2=0$ par Q34. La précomposition par $\mathcal T$ échange les colonnes $2$ et $3$ de $M'$ et laisse les autres en place. Par Q32 et Q34,
$$
\begin{aligned}
\mathrm M_{\mathcal B_{\mathrm{ca}}}(\Phi'\circ\mathcal T)&=M'T\\
&=\begin{pmatrix}1&a_3&a_2&0\\0&b_3&0&0\\0&c_3&c_2&c_4\\0&0&0&d_4\end{pmatrix}.
\end{aligned}
$$

### Q39
#### Solution

La matrice de Q38 est inversible, donc sa deuxième ligne n'est pas nulle. Ainsi $b_3\ne0$. Comme $b_3c_3=0$ par Q34, **$c_3=0$**.

### Q40
#### Solution

L'application $\Phi\circ\mathcal T$ conserve le rang. Comme $\mathcal T$ fixe $B_1$ et $B_4$, les mêmes facteurs qu'en Q31 la normalisent en $\Phi'\circ\mathcal T$. Dans la matrice de Q38, le troisième coefficient de la deuxième colonne vaut $c_3$, nul par Q39. C'est le cas de IV.C, donc $\Phi\circ\mathcal T=\Phi_{R,S}$ pour certains $R,S$ inversibles. Puisque $\mathcal T^2=\mathrm{Id}$,
$$\boxed{\Phi=\Phi_{R,S}\circ\mathcal T=\Psi_{R,S}\in\mathcal L_2}$$

## Partie V — Endomorphisme de $\mathcal M_n(\mathbb R)$ conservant le déterminant ou le polynôme caractéristique

**V.A — Conservation du déterminant**

### Q41
#### Solution

La conservation du déterminant donne $\det A=\det\Phi(A)=0$. La matrice $A$ étant non nulle et d'ordre deux, **son rang est $1$**.

### Q42
#### Solution

D'une part $A+N=PQ$ est inversible, donc son déterminant est non nul. D'autre part $\Phi(A+N)=\Phi(N)$ car $\Phi(A)=0_2$. Il en résulte
$$
\begin{aligned}
\det(A+N)&=\det\Phi(A+N)\\
&=\det\Phi(N)\\
&=\det N.
\end{aligned}
$$
Or $N$ a rang un, comme $I_2-J_{2,1}$, donc $\det N=0$. Cette contradiction exclut tout $A\ne0_2$ du noyau : **$\Phi$ est un automorphisme** par dimension finie.

### Q43
#### Solution

Le rang zéro est conservé par linéarité. Le rang deux est caractérisé par un déterminant non nul, donc conservé. Une matrice de rang un a un déterminant nul et est non nulle ; son image est singulière et non nulle par Q42, donc de rang un. **$\Phi$ conserve le rang**.

### Q44
#### Solution

Pour $n\ge2$, la conservation du déterminant entraîne celle du rang (Q43 pour $n=2$, résultat admis au-delà). Par IV et l'extension admise, l'endomorphisme est de type $\Phi_{P,Q}$ ou $\Psi_{P,Q}$. La condition supplémentaire nécessaire et suffisante est donnée par Q16.

Ainsi, **les solutions sont exactement les $\Phi_{P,Q}$ et les $\Psi_{P,Q}$ avec $P,Q$ inversibles et $\det(PQ)=1$**. Pour $n=1$, le déterminant est le scalaire lui-même ; seule l'identité convient, ce que donne aussi cette description.

**V.B.1 — Propriétés de la trace**

### Q45
#### Solution

La trace, somme des coefficients diagonaux, est une forme linéaire. Pour $A=(a_{ij})$ et $B=(b_{ij})$,
$$
\begin{aligned}
\operatorname{tr}(AB)&=\sum_{i,j=1}^n a_{ij}b_{ji}\\
&=\sum_{j,i=1}^n b_{ji}a_{ij}\\
&=\operatorname{tr}(BA).
\end{aligned}
$$

### Q46
#### Solution

On a $\operatorname{tr}(A^\top B)=\sum_{i,j=1}^n a_{ij}b_{ij}$. L'expression est bilinéaire et symétrique. Pour $B=A$, c'est une somme de carrés réels, positive ou nulle, et nulle seulement si $A=0_n$. Il s'agit donc d'un **produit scalaire**.

### Q47
#### Solution

Prenons $M=A^\top$. L'hypothèse donne $\operatorname{tr}(AA^\top)=0$, carré de la norme de $A^\top$ pour le produit scalaire de Q46. Ainsi $A^\top=0_n$, soit **$A=0_n$**.

**V.B.2 — Application à la caractérisation des endomorphismes conservant le polynôme caractéristique**

### Q48
#### Solution

Le coefficient de $X^{n-1}$ dans $\chi_M$ vaut $-\operatorname{tr}M$ et le terme constant vaut $(-1)^n\det M$. L'égalité $\chi_{\Phi(M)}=\chi_M$ donne donc, pour tout $M$, **la conservation de la trace et du déterminant**.

### Q49
#### Solution

D'après Q44 et Q48, on peut écrire $\Phi(M)=PNQ$ avec $P,Q$ inversibles, où soit $N=M$ pour tout $M$, soit $N=M^\top$ pour tout $M$. Dans les deux cas, $N$ parcourt $E$ et a la même trace que $M$. Par Q45, la conservation de la trace s'écrit alors
$$\forall N\in E,\qquad \operatorname{tr}\big((QP-I_n)N\big)=0.$$
Q47 impose $QP=I_n$, donc $Q=P^{-1}$. Réciproquement, Q17 assure la conservation du polynôme caractéristique pour ces deux formes. **Les solutions sont exactement les $\Phi_{P,P^{-1}}$ et les $\Psi_{P,P^{-1}}$, avec $P\in\mathrm{GL}_n(\mathbb R)$.**

## Bilan

Les transformations conservant le rang sont les multiplications à gauche et à droite par des inversibles, précédées ou non d'une transposition. Conserver le déterminant impose en plus $\det(PQ)=1$. Conserver le polynôme caractéristique impose $Q=P^{-1}$. Il reste les conjugaisons, avec ou sans transposition préalable. Les deux familles sont disjointes pour $n\ge2$ ; en ordre un la transposition est l'identité.
