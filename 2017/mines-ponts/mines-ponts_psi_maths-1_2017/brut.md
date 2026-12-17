# Mines-Ponts PSI — Maths 1 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème « Marche aléatoire dans un labyrinthe » comporte 24 questions, à traiter en 3 heures sans calculatrice. La partie I décrit l'évolution d'une loi de probabilité par une matrice. La partie II établit la convergence des moyennes des puissances d'un endomorphisme sous une hypothèse de norme. La partie III identifie la projection obtenue pour une matrice stochastique dont une puissance est strictement positive. La partie IV en déduit l'unicité de la loi stationnaire du labyrinthe.

## Partie I — Premiers pas

### Q1
#### Solution

Notons $p_i(k)=\mathbb P(S_k=i)$, $d_j$ le nombre de salles voisines de $j$, et $j\sim i$ la présence d'un tube entre $j$ et $i$. En conditionnant sur la salle occupée à l'instant $k$, la formule des probabilités totales donne
$$
p_i(k+1)=\sum_{j\sim i}\frac{p_j(k)}{d_j}.
$$
En effet, chaque voisine de la salle de départ $j$ est choisie avec la probabilité $1/d_j$.

Les traits du schéma manquent dans l'extrait. Pour les reconstituer, on peut utiliser la stationnarité annoncée en Q4 comme contrainte sur les voisinages, puis la vérifier directement. Pour des poids stationnaires $w_i$, la formule précédente impose
$$
\frac{w_i}{d_i}=\frac1{d_i}\sum_{j\sim i}\frac{w_j}{d_j}.
$$
En une salle où le rapport $w_i/d_i$ est maximal, tous les voisins ont donc le même rapport. Le graphe est connexe puisque, d'après la partie IV, toute salle est accessible de toute autre en deux pas. Les rapports sont ainsi tous égaux. Pour les poids de (1), le rapport en salle 2 vaut $1/16$, car cette salle a trois voisines. Il s'ensuit que $d_1=4$ et que les quatre autres degrés valent 3. La salle 1 communique donc avec toutes les autres, d'où
$$
\boxed{p_1(k+1)=\frac13\sum_{j=2}^{5}p_j(k)}.
$$

### Q2
#### Solution

Les voisines de 2 sont 1, 3 et 5. La salle 4, qui n'est pas reliée à 2, doit donc avoir pour trois voisines 1, 3 et 5. Tous les degrés sont alors atteints.

Le coefficient $b_{ij}$ vaut $1/d_j$ si $i\sim j$, et zéro sinon : la colonne indique le départ. **La matrice de la récurrence $X_{k+1}=BX_k$ est**
$$
B=\frac1{12}
\begin{pmatrix}
0&4&4&4&4\\
3&0&4&0&4\\
3&4&0&4&0\\
3&0&4&0&4\\
3&4&0&4&0
\end{pmatrix}.
$$

### Q3
#### Solution

Soit $U=\begin{pmatrix}1&1&1&1&1\end{pmatrix}^{\mathsf T}$. La coordonnée $i$ de $B^{\mathsf T}U$ est la somme des coefficients de la colonne $i$ de $B$, qui vaut 1. Ainsi
$$
\boxed{B^{\mathsf T}U=U}.
$$
Comme $U\ne0$, **1 est valeur propre de $B^{\mathsf T}$, de vecteur propre $U$.**

### Q4
#### Solution

Notons $\pi$ la colonne donnée en (1). Dans $B\pi$, la salle 1 reçoit de chacune de ses quatre voisines la masse $(3/16)/3$, soit $1/16$. Chaque salle extérieure reçoit $(1/4)/4$ de la salle 1 et $1/16$ de chacune de ses deux voisines extérieures. Les masses obtenues sont donc $4/16$ en salle 1 et $3/16$ dans chaque autre salle. Cela vérifie directement $B\pi=\pi$.

Comme $X_0=\pi$, la récurrence de Q2 donne
$$
\boxed{X_k=\pi\quad\text{pour tout }k\in\mathbb N}.
$$
Les variables $S_k$ ont toutes la même loi.

### Q5
#### Solution

L'événement $S_0=2$ a une probabilité strictement positive. Sachant cet événement, la probabilité que $S_1=1$ vaut $1/3$, alors que la probabilité non conditionnelle que $S_1=1$ vaut $1/4$ d'après Q4. **Les variables $S_0$ et $S_1$ ne sont pas indépendantes.**

## Partie II — Convergence dans $M_n(\mathbb R)$

### Q6
#### Solution

Si $u(x)=x$, alors $u^\ell(x)=x$ pour tout $\ell\in\mathbb N$. La moyenne $r_k(x)$ vaut donc $x$ pour tout $k\ge1$, d'où
$$
\boxed{\lim_{k\to\infty}r_k(x)=x}.
$$

### Q7
#### Solution

Écrivons $x=(u-I_E)(y)$. Par télescopage,
$$
\begin{aligned}
k r_k(x)&=\sum_{\ell=0}^{k-1}\bigl(u^{\ell+1}(y)-u^\ell(y)\bigr)\\
&=u^k(y)-y.
\end{aligned}
$$
L'hypothèse sur $u$, itérée, donne $\|u^k(y)\|\le\|y\|$. Ainsi $\|r_k(x)\|\le 2\|y\|/k$, donc
$$
\boxed{\lim_{k\to\infty}r_k(x)=0_E}.
$$

### Q8
#### Solution

Posons $F=\ker(u-I_E)$ et $G=\operatorname{Im}(u-I_E)$. Pour $x\in F\cap G$, la suite $(r_k(x))$ a pour limite $x$ par Q6 et $0_E$ par Q7. L'intersection est donc réduite à $\{0_E\}$. Le théorème du rang appliqué à $u-I_E$ donne $\dim F+\dim G=\dim E$. Par conséquent,
$$
\boxed{E=\ker(u-I_E)\oplus\operatorname{Im}(u-I_E)}.
$$

### Q9
#### Solution

Tout $x\in E$ s'écrit de façon unique $x=f+g$, avec $f\in F$ et $g\in G$. Par linéarité de $r_k$ et d'après Q6 et Q7, $r_k(x)$ tend vers $f$. Ainsi $p(f+g)=f$ : **$p$ est la projection sur $\ker(u-I_E)$ parallèlement à $\operatorname{Im}(u-I_E)$.**

### Q10
#### Solution

Appliquons Q9 à l'endomorphisme $X\mapsto AX$ de $\mathbb R^n$. Notons $P$ la matrice de la projection obtenue dans la base canonique. Pour chaque vecteur $e_j$ de cette base, $R_ke_j$ tend vers $Pe_j$. Chaque colonne converge, donc chaque coefficient converge, ce qui donne la convergence dans $M_n(\mathbb R)$ en dimension finie. Ainsi
$$
\boxed{R_k\longrightarrow P}.
$$
Comme $p$ est une projection, **$P^2=P$**. Son image est $\ker(A-I_n)$ et son noyau est $\operatorname{Im}(A-I_n)$.

## Partie III — Matrices stochastiques

### Q11
#### Solution

Pour la colonne $U$ de taille $n$ dont tous les coefficients valent 1, on a
$$
(AU)_i=\sum_{j=1}^{n}a_{ij}.
$$
**La condition (4) équivaut donc à $AU=U$.**

### Q12
#### Solution

Soient $C,D$ stochastiques. Chaque coefficient de $CD$ est une somme de produits de réels positifs ou nuls. De plus, comme $DU=U$, on a $(CD)U=CU$, qui vaut $U$. D'après Q11, **$CD$ est stochastique**.

### Q13
#### Solution

Si une suite de matrices stochastiques converge vers $A$, la convergence coefficient par coefficient préserve la positivité au sens large et les sommes de lignes égales à 1. Sa limite est donc stochastique.

Si $C,D$ sont stochastiques et $t\in[0,1]$, la matrice $tC+(1-t)D$ est à coefficients positifs ou nuls et chaque somme de ligne vaut $t+(1-t)$, soit 1. **L'ensemble des matrices stochastiques est fermé et convexe.**

### Q14
#### Solution

Pour tout indice $i$, la positivité des coefficients et la somme de la ligne donnent
$$
\begin{aligned}
|(AX)_i|&\le\sum_{j=1}^n a_{ij}|x_j|\\
&\le\|X\|_\infty\sum_{j=1}^n a_{ij}\\
&=\|X\|_\infty.
\end{aligned}
$$
En prenant le maximum sur $i$, on obtient
$$
\boxed{\|AX\|_\infty\le\|X\|_\infty}.
$$

### Q15
#### Solution

La matrice $C=A^p$ est stochastique par Q12 et ses coefficients $c_{ij}$ sont strictement positifs. Si $CX=X$, choisissons $s$ tel que $x_s$ soit la plus grande coordonnée de $X$. L'équation de la ligne $s$ donne
$$
\sum_{j=1}^{n}c_{sj}(x_s-x_j)=0.
$$
Chaque terme est positif ou nul ; puisque chaque $c_{sj}$ est strictement positif, tous les $x_j$ sont égaux à $x_s$. Réciproquement, $CU=U$. Ainsi
$$
\boxed{\ker(A^p-I_n)=\operatorname{Vect}(U)}.
$$
Cet espace est **de dimension 1**.

### Q16
#### Solution

Tout vecteur fixé par $A$ est fixé par $A^p$. Ainsi $\ker(A-I_n)$ est inclus dans la droite de Q15. Comme $AU=U$, il contient cette droite. Donc
$$
\boxed{\ker(A-I_n)=\operatorname{Vect}(U)}.
$$

### Q17
#### Solution

La matrice $I_n$ est stochastique, ainsi que toutes les puissances de $A$ par Q12. Leur moyenne $R_k$ est une combinaison convexe de matrices stochastiques. Par Q13, **$R_k$ est stochastique pour tout $k\ge1$.**

### Q18
#### Solution

Par Q14, on peut appliquer Q10 avec la norme infinie : $R_k$ converge vers le projecteur $P$ d'image $\ker(A-I_n)$. Cette image est de dimension 1 par Q16. De plus, $P$ est stochastique par Q17 et fermeture de l'ensemble des matrices stochastiques. **La limite $P$ est donc stochastique et de rang 1.**

### Q19
#### Solution

Chaque colonne $Pe_j$ appartient à $\operatorname{Vect}(U)$ ; écrivons-la $\lambda_j U$. En posant $L=\begin{pmatrix}\lambda_1&\cdots&\lambda_n\end{pmatrix}$, on obtient
$$
\boxed{P=UL}.
$$
Chaque ligne de $P$ est égale à $L$. Comme $P$ est stochastique, **$L$ est une ligne stochastique**.

### Q20
#### Solution

D'après Q10, $P$ s'annule sur $\operatorname{Im}(A-I_n)$. On a donc $P(A-I_n)=0$, soit
$$
\boxed{PA=P}.
$$
En identifiant la première ligne des deux membres, on obtient $LA=L$.

Soit $H$ une ligne stochastique telle que $HA=H$. Par itération, $HA^\ell=H$ pour tout $\ell\ge0$. En prenant la moyenne, puis la limite, on obtient d'abord $HR_k=H$, puis $HP=H$. Or $HP=(HU)L$, et $HU=1$ par normalisation. Donc $H=L$ : **$L$ est la seule ligne stochastique invariante par multiplication à droite par $A$.**

### Q21
#### Solution

Comme $LA^p=L$, pour tout $j$,
$$
\lambda_j=\sum_{i=1}^n\lambda_i(A^p)_{ij}.
$$
Il existe au moins un indice $i_0$ pour lequel $\lambda_{i_0}>0$, puisque les $\lambda_i$ sont positifs ou nuls et de somme 1. Le terme d'indice $i_0$ est strictement positif dans chaque colonne, et les autres sont positifs ou nuls. Ainsi
$$
\boxed{\lambda_j>0\quad(1\le j\le n)}.
$$

### Q22
#### Solution

Posons $G=\operatorname{Im}(A-I_n)$. Par Q8, Q14 et Q16,
$$
\mathbb R^n=\operatorname{Vect}(U)\oplus G.
$$
Le sous-espace $G$ est stable par $A$, car $A$ commute avec $A-I_n$. La restriction de $A$ à $G$ n'a pas 1 pour valeur propre : un vecteur fixé dans $G$ appartiendrait aussi à $\operatorname{Vect}(U)$ et serait donc nul.

Sur la droite $\operatorname{Vect}(U)$, $A$ agit comme l'identité. Dans une base adaptée à la somme directe, le polynôme caractéristique se factorise donc en
$$
\chi_A(t)=(t-1)\chi_{A_{\mid G}}(t).
$$
Le second facteur ne s'annule pas en 1. **La valeur propre 1 est de multiplicité algébrique 1.**

## Partie IV — Application au labyrinthe

### Q23
#### Solution

La matrice $A=B^{\mathsf T}$ est stochastique et $A^2$ est à coefficients strictement positifs d'après l'énoncé. Les résultats de la partie III s'appliquent. En transposant $B\pi=\pi$ de Q4, on obtient $\pi^{\mathsf T}A=\pi^{\mathsf T}$. Par Q20, la ligne $L$ est donc $\pi^{\mathsf T}$. Puisque $P=UL$, **la limite explicite est**
$$
P=\frac1{16}
\begin{pmatrix}
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3\\
4&3&3&3&3
\end{pmatrix}.
$$

### Q24
#### Solution

Soit $X$ la colonne d'une loi initiale. La loi reste constante à tous les instants si et seulement si $BX=X$ : la condition est nécessaire dès le premier pas et suffisante par récurrence. Par transposition, cela équivaut à $X^{\mathsf T}A=X^{\mathsf T}$. Comme $X^{\mathsf T}$ est une ligne stochastique, Q20 impose $X^{\mathsf T}=L$. Réciproquement, la loi correspondante convient par Q4.

**L'unique loi cherchée attribue $1/4$ à la salle 1 et $3/16$ à chacune des salles 2, 3, 4 et 5.**

## Bilan

La moyenne des puissances conserve les vecteurs fixes et annule à la limite la composante dans l'image de $A-I_n$. Pour le labyrinthe, la projection limite a cinq lignes identiques, égales à la loi stationnaire écrite en ligne. Cette stationnarité est une propriété des lois à chaque instant, non une indépendance des positions successives.
