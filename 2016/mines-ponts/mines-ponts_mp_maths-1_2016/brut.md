# Mines-Ponts MP — Maths 1 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème, prévu pour trois heures, porte sur l’inégalité de Hoffman-Wielandt. La partie A étudie une marche aléatoire sur un cycle. La partie B caractérise les matrices bistochastiques comme les combinaisons convexes de matrices de permutation. La partie C applique ce résultat à la comparaison des spectres de deux matrices symétriques réelles, puis à celle de deux lois de probabilité.

On note $e_1,\ldots,e_n$ les vecteurs de la base canonique et $\mathbf{1}$ le vecteur colonne dont toutes les coordonnées valent $1$.

## Partie A — Un exemple

### Q1
#### Solution

Les colonnes de $J$ donnent $Je_1=e_n$ et $Je_j=e_{j-1}$ pour $2\le j\le n$. Ainsi, **$J=M_\sigma$**, où $\sigma(1)=n$ et $\sigma(j)=j-1$ pour $j\ge 2$.

Pour un vecteur colonne $x$, l’équation $Jx=\lambda x$ s’écrit
$$
\begin{aligned}
x_{i+1}&=\lambda x_i &&(1\le i<n),\\
x_1&=\lambda x_n.
\end{aligned}
$$
Si $x$ est non nul, alors $x_1\ne 0$ et la dernière équation impose $\lambda^n=1$. Réciproquement, pour toute racine $n$-ième de l’unité, le choix $x_1=1$ fournit par la récurrence une solution non nulle.

En posant $\omega=\exp(2\pi\mathrm{i}/n)$, on obtient
$$\boxed{\operatorname{Sp}_{\mathbb C}(J)=\{\omega^k:0\le k<n\}.}$$
Les valeurs propres réelles sont **$1$ si $n$ est impair, $1$ et $-1$ si $n$ est pair**. Les $n$ valeurs propres complexes étant distinctes, **$J$ est diagonalisable sur $\mathbb C$**.

### Q2
#### Solution

Pour $0\le k<n$, posons
$$
v_k=\begin{pmatrix}
1\\
\omega^k\\
\vdots\\
\omega^{(n-1)k}
\end{pmatrix}.
$$
Les équations de Q1 donnent $Jv_k=\omega^k v_k$. Ces $n$ vecteurs propres sont associés à des valeurs propres distinctes : **$(v_0,\ldots,v_{n-1})$ est une base de $\mathbb C^n$**.

### Q3
#### Solution

On a **$U_0=e_1$**. En notant $p_m(k)=\mathbb P(X_m=k)$ et en lisant les états modulo $n$, la formule des probabilités totales donne
$$
p_{m+1}(k)=\frac12\bigl(p_m(k-1)+p_m(k+1)\bigr).
$$
Les deux décalages sont représentés par $J$ et $J^{-1}$. Comme $J$ permute la base canonique, $J^{-1}=J^{\mathsf T}$. Ainsi $U_{m+1}=AU_m$ avec
$$\boxed{A=\frac12(J+J^{-1}).}$$

### Q4
#### Solution

Le vecteur $v_k$ est propre pour $J^{-1}$ avec la valeur propre $\omega^{-k}$. La base de Q2 diagonalise donc $A$, avec les valeurs propres, comptées avec multiplicité,
$$\boxed{c_k=\cos(2\pi k/n)\qquad(0\le k<n).}$$
En effet, $c_k=(\omega^k+\omega^{-k})/2$. Comme $n$ est impair, $|c_k|<1$ pour $1\le k<n$. La valeur propre de module maximal est donc **$1$, simple** ; les autres valeurs sont doubles, les indices $k$ et $n-k$ donnant le même cosinus. Un vecteur propre réel unitaire pour $1$ est
$$\boxed{u=\frac{1}{\sqrt n}\mathbf{1}.}$$

### Q5
#### Solution

La matrice $A$ est symétrique réelle. Dans une base orthonormée de vecteurs propres commençant par $u$, toutes les valeurs propres autres que $1$ ont des puissances qui tendent vers zéro. Ainsi $A^m$ tend vers le projecteur orthogonal $uu^{\mathsf T}$. Comme $U_m=A^m e_1$ et $u^{\mathsf T}e_1=1/\sqrt n$,
$$\boxed{\lim_{m\to+\infty}U_m=\frac1n\mathbf{1}.}$$

## Partie B — Théorème de Birkhoff-Von Neumann

### Q6
#### Solution

Une combinaison convexe de deux matrices bistochastiques reste à coefficients positifs ou nuls et conserve des sommes de lignes et de colonnes égales à $1$. Donc $B_n$ est convexe.

Les conditions sur les coefficients et sur les sommes définissent des fermés, par continuité des applications coordonnées et des formes linéaires de somme. Leur intersection $B_n$ est fermée. Chaque coefficient étant compris entre $0$ et $1$, elle est bornée, donc compacte en dimension finie. Enfin, la matrice nulle n’appartient pas à $B_n$.

**$B_n$ est convexe et compact, mais n’est pas un sous-espace vectoriel.**

### Q7
#### Solution

Une matrice $M_\sigma$ a un seul $1$ par ligne et par colonne, et tous ses autres coefficients sont nuls. Ainsi **$P_n\subset B_n$**. De l’identité $M_\sigma e_j=e_{\sigma(j)}$, on tire
$$
\begin{aligned}
M_\sigma M_\tau&=M_{\sigma\circ\tau},\\
M_{\mathrm{id}}&=I_n,\\
M_\sigma^{-1}&=M_{\sigma^{-1}}.
\end{aligned}
$$
Donc **$P_n$ est un sous-groupe multiplicatif de $\mathrm{GL}_n(\mathbb R)$**.

Toute permutation est d’ordre fini $d$. La matrice associée est annulée par $X^d-1$, polynôme scindé à racines simples sur $\mathbb C$. **Tout élément de $P_n$ est donc diagonalisable sur $\mathbb C$.**

Enfin, le milieu de $I_n$ et de la matrice de la transposition $(1\,2)$ a pour première colonne $(e_1+e_2)/2$. Ce n’est pas une matrice de permutation : **$P_n$ n’est pas convexe**.

### Q8
#### Solution

Supposons $M_\sigma=tM+(1-t)N$, avec $M,N\in B_n$ et $0<t<1$. À chaque position où $M_\sigma$ est nulle, la positivité des poids et la non-négativité des coefficients imposent que $M$ et $N$ soient nulles aussi. Dans la colonne $j$ de chacune, il ne reste que la position $\sigma(j)$, dont le coefficient vaut donc $1$. Ainsi $M=N=M_\sigma$ : **toute matrice de permutation est extrémale dans $B_n$**.

### Q9
#### Solution

Si tous les coefficients de $A$ valaient $0$ ou $1$, les contraintes de sommes en feraient une matrice de permutation. Il existe donc un coefficient dans $]0,1[$. Sur sa ligne, la somme restante est strictement comprise entre $0$ et $1$ : il existe au moins un autre coefficient de $]0,1[$. Il en va de même sur sa colonne.

Considérons le graphe qui relie la ligne $L_i$ à la colonne $C_j$ lorsque $0<A_{ij}<1$. Il a au moins une arête et tout sommet incident à une arête a au moins deux voisins. Prenons un chemin de longueur maximale parmi ceux dont les sommets sont distincts. Son dernier sommet a un voisin autre que son prédécesseur ; ce voisin est déjà sur le chemin, par maximalité. On obtient ainsi un cycle simple.

Le cycle alterne colonnes et lignes. Écrivons-le dans l’ordre
$$
C_{j_1},L_{i_1},C_{j_2},L_{i_2},\ldots,C_{j_r},L_{i_r},C_{j_1}.
$$
On a $r\ge 2$, les indices de ligne sont distincts, et les indices de colonne aussi. **Les deux coefficients $A_{i_k,j_k}$ et $A_{i_k,j_{k+1}}$ appartiennent à $]0,1[$** pour tout $k$, avec $j_{r+1}=j_1$.

### Q10
#### Solution

La matrice $B$ de l’énoncé a un $+1$ et un $-1$ dans chaque ligne et chaque colonne du cycle. Toutes ses sommes de lignes et de colonnes sont nulles. Posons
$$
\varepsilon=\frac12\min_{B_{ij}\ne 0} A_{ij}>0.
$$
Les matrices $A+\varepsilon B$ et $A-\varepsilon B$ sont à coefficients positifs ou nuls et gardent les sommes de $A$ : elles appartiennent à $B_n$. Elles sont distinctes puisque $B\ne 0$, et leur milieu est $A$. Ainsi $A$ n’est pas extrémale. Avec Q8 :
$$\boxed{\operatorname{Ext}(B_n)=P_n.}$$

### Q11
#### Solution

Supposons nulle la sous-matrice de $A$ d’ensembles de lignes $I$ et de colonnes $H$, de cardinaux $p$ et $q$ tels que $p+q=n+1$. Alors
$$
\begin{aligned}
p&=\sum_{j\notin H}\sum_{i\in I}A_{ij}\\
&\le \sum_{j\notin H}\sum_{i=1}^n A_{ij}\\
&=n-q.
\end{aligned}
$$
Or $n-q=p-1$, d’où une contradiction. Par le résultat admis, **$A$ admet un chemin strictement positif**.

### Q12
#### Solution

Le minimum $\lambda_0$ sur le chemin est strictement positif. S’il valait $1$, tous les coefficients du chemin vaudraient $1$ et les sommes de colonnes imposeraient $A=M_\sigma$. Donc $0<\lambda_0<1$ et $A_0$ est bien définie.

Sur le chemin, on ne retranche à chaque coefficient que le minimum $\lambda_0$ ; ailleurs, on ne retranche rien. La matrice $A-\lambda_0 M_\sigma$ est donc à coefficients positifs ou nuls, et ses sommes de lignes et de colonnes valent $1-\lambda_0$. La division par $1-\lambda_0$ donne **$A_0\in B_n$**. Les anciens zéros, situés hors du chemin, sont conservés, et une position réalisant le minimum devient nulle : **$A_0$ possède au moins un zéro de plus que $A$**.

### Q13
#### Solution

Raisonnons par récurrence forte sur le nombre $h$ de coefficients strictement positifs d’une matrice bistochastique. On a $h\ge n$. Si $h=n$, chaque ligne et chaque colonne contient un unique coefficient positif, nécessairement égal à $1$. La matrice est alors sa propre décomposition, avec poids $1$.

Pour $h>n$, Q12 permet d’écrire $A=\lambda_0 M_\sigma+(1-\lambda_0)A_0$, où $A_0$ a moins de $h$ coefficients positifs. Par récurrence, $A_0=\sum_{k=1}^s\mu_k M_k$, avec des poids strictement positifs de somme $1$. En posant $M_0=M_\sigma$ et $\lambda_k=(1-\lambda_0)\mu_k$ pour $k\ge 1$, on obtient
$$\boxed{A=\sum_{k=0}^s\lambda_k M_k.}$$
Les poids sont strictement positifs et leur somme vaut $\lambda_0+(1-\lambda_0)=1$.

### Q14
#### Solution

L’ensemble $P_n$ est fini et non vide. La forme linéaire $\varphi$ y atteint donc un minimum $m$, en une matrice $M_*$. Par Q13, l’image par $\varphi$ d’une matrice bistochastique est une moyenne pondérée de valeurs de $\varphi$ sur $P_n$ : elle est au moins égale à $m$. Comme $M_*\in B_n$,
$$\boxed{\inf_{M\in B_n}\varphi(M)=\min_{M\in P_n}\varphi(M).}$$
L’infimum à gauche est atteint en $M_*$.

## Partie C — Inégalité de Hoffman-Wielandt

### Q15
#### Solution

Pour $P,Q$ orthogonales, par orthogonalité puis cyclicité de la trace,
$$
\begin{aligned}
\|PAQ\|^2
&=\operatorname{tr}(Q^{\mathsf T}A^{\mathsf T}P^{\mathsf T}PAQ)\\
&=\operatorname{tr}(Q^{\mathsf T}A^{\mathsf T}AQ)\\
&=\operatorname{tr}(A^{\mathsf T}AQQ^{\mathsf T})\\
&=\|A\|^2.
\end{aligned}
$$
Les normes étant positives ou nulles, **$\|PAQ\|=\|A\|$**.

### Q16
#### Solution

Par le théorème spectral réel, il existe des matrices orthogonales $U,V$ telles que $D_A=U^{\mathsf T}AU$ et $D_B=V^{\mathsf T}BV$ soient diagonales réelles. Posons $P=U^{\mathsf T}V$, qui est orthogonale. Alors
$$
\begin{aligned}
U^{\mathsf T}(A-B)V
&=D_A U^{\mathsf T}V-U^{\mathsf T}V D_B\\
&=D_AP-PD_B.
\end{aligned}
$$
La Q15 donne
$$\boxed{\|A-B\|^2=\|D_AP-PD_B\|^2.}$$

### Q17
#### Solution

Les lignes et les colonnes de $P$ sont unitaires. Par conséquent, la matrice $R$ de coefficients $R_{ij}=P_{ij}^2$ est à coefficients positifs ou nuls, de sommes de lignes et de colonnes égales à $1$ : **$R\in B_n$**.

Indexons les valeurs propres dans l’ordre des diagonales de $D_A$ et $D_B$. On a
$$
(D_AP-PD_B)_{ij}=(\lambda_i(A)-\lambda_j(B))P_{ij}.
$$
La norme au carré étant la somme des carrés des coefficients, Q16 donne
$$\boxed{\|A-B\|^2=\sum_{i,j=1}^n R_{ij}|\lambda_i(A)-\lambda_j(B)|^2.}$$

### Q18
#### Solution

Appliquons Q14 à la forme linéaire
$$
\varphi(H)=\sum_{i,j=1}^n H_{ij}|\lambda_i(A)-\lambda_j(B)|^2.
$$
D’après Q17, $\|A-B\|^2=\varphi(R)$ avec $R\in B_n$. Cette valeur est donc au moins égale au minimum des $\varphi(M_\sigma)$. La colonne $j$ de $M_\sigma$ sélectionne la ligne $\sigma(j)$, d’où
$$\boxed{\min_{\sigma\in\mathfrak S_n}\sum_{j=1}^n|\lambda_{\sigma(j)}(A)-\lambda_j(B)|^2\le \|A-B\|^2.}$$

### Q19
#### Solution

On compte les valeurs **avec multiplicité** : $P_1=\frac1n\sum_i\delta_{a_i}$ et $P_2=\frac1n\sum_j\delta_{b_j}$. Pour réaliser le couplage annoncé, on suppose que l’espace fixé porte un indice uniforme sur $\{1,\ldots,n\}$ ; on peut aussi définir l’infimum sur toutes les lois conjointes de marginales $P_1,P_2$.

Soit $(X,Y)$ un couple de ces marginales. Notons $\gamma(u,v)=\mathbb P(X=u,Y=v)$, et $m(u),\ell(v)$ les multiplicités de $u,v$ dans les familles respectives. La matrice
$$
H_{ij}=\frac{n\,\gamma(a_i,b_j)}{m(a_i)\ell(b_j)}
$$
est bistochastique : la somme de la ligne $i$ vaut $n\,\mathbb P(X=a_i)/m(a_i)=1$, et de même pour les colonnes. En regroupant les termes par valeurs puis en appliquant Q14, on obtient
$$
\begin{aligned}
n\,\mathbb E(|X-Y|^2)
&=\sum_{i,j=1}^n H_{ij}|a_i-b_j|^2\\
&\ge \min_{\sigma\in\mathfrak S_n}\sum_{j=1}^n|a_{\sigma(j)}-b_j|^2.
\end{aligned}
$$

Rangeons les $b_j$ par ordre croissant. Pour $x\le x'$ et $y\le y'$, on a
$$
|x-y'|^2+|x'-y|^2-|x-y|^2-|x'-y'|^2
=2(x'-x)(y'-y)\ge 0.
$$
Échanger deux termes voisins en inversion dans la liste des $a$ appariés aux $b$ ne peut donc qu’abaisser le coût ou le conserver. En triant cette liste, on atteint le minimum, égal à $\sum_i|a_{(i)}-b_{(i)}|^2$.

Pour un indice uniforme $K$, prenons $X=a_{(K)}$ et $Y=b_{(K)}$. Ces variables ont les marginales voulues et réalisent le coût minimal divisé par $n$. Ainsi
$$\boxed{d_2(P_1,P_2)=\frac1n\sum_{i=1}^n|a_{(i)}-b_{(i)}|^2.}$$
Pour les valeurs propres de $A,B$, Q18 majore ce minimum de permutation par $\|A-B\|^2$, d’où
$$\boxed{n\,d_2(P_1,P_2)\le \|A-B\|^2.}$$

**Réserve sur l’énoncé littéral.** Sur un espace arbitraire fixé, le couplage optimal n’est pas toujours réalisable. Par exemple, sur deux atomes de masses $2/3$ et $1/3$, prenons les familles $(0,0,1)$ et $(0,1,1)$. Avec les multiplicités, les deux variables sont forcées de prendre des valeurs opposées en $0$ et $1$ sur chaque atome : leur coût vaut $1$, contre $1/3$ pour la formule triée. Par ailleurs, si « uniforme » désignait la loi sur les seules valeurs *distinctes*, ces deux listes définiraient la même loi, contrairement à la convention nécessaire à la formule.

## Bilan

Sur le cycle impair, la loi de la marche converge vers la loi uniforme. Pour les matrices bistochastiques, les points extrémaux sont exactement les matrices de permutation, et toute matrice bistochastique est une combinaison convexe de celles-ci. La minimisation d’une forme linéaire se ramène donc à un choix de permutation. Appliquée aux écarts quadratiques entre valeurs propres, elle donne l’inégalité de Hoffman-Wielandt, dont le membre spectral se calcule en rangeant les deux spectres dans le même ordre.
