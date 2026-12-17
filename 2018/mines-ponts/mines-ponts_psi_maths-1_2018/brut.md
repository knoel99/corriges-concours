# Mines-Ponts PSI — Maths 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le sujet démontre le théorème de Komlós : la probabilité qu’une matrice carrée à coefficients indépendants uniformes sur $\{-1,1\}$ soit singulière tend vers zéro lorsque sa taille tend vers l’infini. Les parties A et B donnent des résultats préliminaires. La partie C étudie l’apparition d’une dépendance entre lignes ; les parties D et E en majorent la probabilité par dénombrement. La partie F combine les estimations.

On note $I_n=\{1,\ldots,n\}$ et $C_n=\{-1,1\}^n=\Omega_{1,n}$. À taille $n$ fixée, on abrège $L_i^{(n)}$ en $L_i$. Ces lignes sont indépendantes et uniformes sur $C_n$.

## Partie A — Coefficients binomiaux

### Q1
#### Solution

Pour $0\le k<n$,
$$\frac{\binom{n}{k+1}}{\binom{n}{k}}=\frac{n-k}{k+1}.$$
Ce rapport est supérieur ou égal à $1$ pour $k\le(n-1)/2$. Il y a donc croissance jusqu’à $\lfloor n/2\rfloor$. Par la symétrie $\binom{n}{k}=\binom{n}{n-k}$, on obtient, en notant $b_n=\binom{n}{\lfloor n/2\rfloor}$,
$$\boxed{\binom{n}{k}\le b_n\qquad(0\le k\le n).}$$

### Q2
#### Solution

Pour $n=2m$, la formule de Stirling donne
$$\begin{aligned}
b_{2m}&=\frac{(2m)!}{(m!)^2}\\
&\sim\frac{\sqrt{4\pi m}\,(2m/e)^{2m}}{2\pi m\,(m/e)^{2m}}\\
&=\frac{4^m}{\sqrt{\pi m}}.
\end{aligned}$$
Pour $n=2m+1$, on a $b_{2m+1}=\frac{2m+1}{m+1}b_{2m}$, où le facteur tend vers $2$. Dans les deux cas,
$$\boxed{b_n\sim 2^n\sqrt{\frac{2}{\pi n}}.}$$
Le rapport de $b_n$ à $2^n/\sqrt n$ tend vers $\sqrt{2/\pi}<1$. Il existe donc $n_0$ tel que
$$\boxed{b_n\le\frac{2^n}{\sqrt n}\qquad(n\ge n_0).}\tag{1}$$

### Q3
#### Solution

Pour $1\le k\le n$, les $k-1$ facteurs de $2$ à $k$ donnent $k!\ge 2^{k-1}$. Le numérateur de $\binom{n}{k}$ est un produit de $k$ entiers au plus égaux à $n$. Ainsi
$$\boxed{2^{k-1}\binom{n}{k}\le n^k.}$$
Pour $k=0$, l’inégalité se réduit à $1/2\le1$.

### Q4
#### Solution

Le vecteur $v=(1,\ldots,1)$ et le vecteur $v-2e_i$, dont seule la coordonnée $i$ vaut $-1$, appartiennent à $C_n$. Or
$$e_i=\frac{v-(v-2e_i)}{2}.$$
L’espace engendré contient donc tous les vecteurs de la base canonique :
$$\boxed{\operatorname{Vect}(C_n)=\mathbb R^n.}$$

## Partie B — Dimension 2

### Q5
#### Solution

Écrivons $M^{(2)}=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. Son déterminant est $X-Y$, où $X=ad$ et $Y=bc$. Chaque produit est centré, par indépendance des facteurs centrés. Par linéarité,
$$\boxed{\mathbb E[\det M^{(2)}]=0.}$$

### Q6
#### Solution

Les variables $X$ et $Y$ sont indépendantes, car elles dépendent de couples disjoints de coefficients. Chacune est centrée et de carré $1$, donc de variance $1$. Ainsi
$$\boxed{\operatorname{Var}(\det M^{(2)})=\operatorname{Var}(X)+\operatorname{Var}(Y)=2.}$$

### Q7
#### Solution

Les variables $X$ et $Y$, à valeurs dans $\{-1,1\}$ et centrées, sont des signes uniformes. Parmi les quatre couples $(X,Y)$ équiprobables, deux vérifient $X=Y$, condition de nullité du déterminant. Donc
$$\boxed{\mathbb P(\det M^{(2)}=0)=\frac12.}$$

## Partie C — Quelques bornes

### Q8
#### Solution

Conditionnellement à $L_1=x$, la ligne $L_2$ est uniforme sur $C_n$. Les deux valeurs favorables $x$ et $-x$ sont distinctes ; la probabilité conditionnelle ne dépend donc pas de $x$ et vaut $2/2^n$. Deux lignes égales ou opposées étant liées, on obtient
$$\boxed{\mathbb P(L_2\in\{L_1,-L_1\})=2^{1-n},}$$
puis
$$\boxed{\mathbb P(\det M^{(n)}=0)\ge 2^{1-n}.}$$

### Q9
#### Solution

Dans une relation linéaire non triviale entre $l_1,\ldots,l_n$, soit $r$ le plus grand indice de coefficient non nul. Comme $l_1\ne0$, on a $r\ge2$. En isolant $l_r$, on obtient $l_r\in\operatorname{Vect}(l_1,\ldots,l_{r-1})$. Réciproquement, une telle appartenance donne une relation non triviale, de coefficient $1$ devant $l_r$.

Posons $H_j=\operatorname{Vect}(L_1,\ldots,L_j)$ et $D_j=\{L_{j+1}\in H_j\}$. Les lignes sont non nulles ; l’événement de singularité est donc la réunion des $D_j$. Par sous-additivité,
$$\boxed{\mathbb P(\det M^{(n)}=0)\le\sum_{j=1}^{n-1}\mathbb P(D_j).}\tag{2}$$

### Q10
#### Solution

Prenons une base $(a_1,\ldots,a_{n-d})$ de $H^\perp$ et formons la matrice $A=(\alpha_{ij})$ dont la ligne $i$ est $a_i$. Puisque $H=(H^\perp)^\perp$, appartenir à $H$ équivaut à être orthogonal à chaque $a_i$. Pour le vecteur ligne $x$, cela s’écrit
$$\boxed{x\in H\ \Longleftrightarrow\ Ax^{\mathsf T}=0.}$$
La matrice $A$ est de rang $n-d$. Si $d=n$, le système ne comporte aucune équation.

### Q11
#### Solution

L’échelonnement de $A$ fait apparaître $n-d$ colonnes pivots. Notons $i_1<\cdots<i_d$ les indices des colonnes restantes. Pour toutes valeurs prescrites $x_{i_k}=y_k$, la remontée du système échelonné détermine une et une seule valeur de chaque inconnue pivot. Le système étant équivalent à celui de Q10, **la projection de $H$ sur ces $d$ coordonnées est bijective sur $\mathbb R^d$**.

### Q12
#### Solution

Cette projection est injective sur $H\cap C_n$ et n’y prend que des $d$-uplets de signes. Ainsi $|H\cap C_n|\le 2^d$. Par uniformité,
$$\boxed{\mathbb P(L_1\in H)\le 2^{d-n}.}$$

Fixons les valeurs des $j$ premières lignes. L’espace $H_j$ est alors déterminé, de dimension au plus $j$, et $L_{j+1}$ reste uniforme sur $C_n$ par indépendance. La probabilité conditionnelle de $D_j$ est au plus $2^{j-n}$. En moyennant,
$$\boxed{\mathbb P(D_j)\le 2^{j-n}.}\tag{3}$$

### Q13
#### Solution

Soit $B$ la matrice constituée des $q$ lignes données. Le système $Bz^{\mathsf T}=0$ a des coefficients rationnels ; son échelonnement sur $\mathbb Q$ donne au plus $q<n$ pivots. Fixons une inconnue libre à $1$ et les autres inconnues libres à $0$. La remontée fournit une solution rationnelle non nulle. En multipliant par un dénominateur commun, on obtient **un vecteur non nul de $\mathbb Z^n$ orthogonal à toutes les lignes**, donc à leur espace engendré.

## Partie D — Théorème de Erdös-Littlewood-Offord

### Q14
#### Solution

Deux parties distinctes de même cardinal ne peuvent être incluses l’une dans l’autre ; $\mathcal A_k$ est donc une **anti-chaîne**. Son cardinal vaut $\binom{n}{k}$. Par Q1, il est au plus $b_n$ pour tout $n$. Par Q2,
$$\boxed{|\mathcal A_k|\le b_n\le \frac{2^n}{\sqrt n}\qquad(n\ge n_0).}$$

### Q15
#### Solution

Posons $k=|A|$. Les $k$ premières images de la permutation ordonnent les éléments de $A$, les $n-k$ dernières ceux de son complément. Les deux ordres se choisissent librement, d’où
$$\boxed{|S_A|=k!(n-k)!.}$$

### Q16
#### Solution

Si $\sigma$ appartenait à $S_A\cap S_B$, les ensembles $A$ et $B$ seraient les images par $\sigma$ de deux segments initiaux de $I_n$. Ces segments sont emboîtés, leurs images aussi. Cela contredit l’incomparabilité de $A$ et $B$. Ainsi, pour $A\ne B$ dans l’anti-chaîne,
$$\boxed{S_A\cap S_B=\varnothing.}$$

### Q17
#### Solution

Les $S_A$ sont disjoints dans l’ensemble des $n!$ permutations. En regroupant leurs cardinaux selon la taille $k$ des parties, Q15 donne
$$\sum_{k=0}^n a_k\,k!(n-k)!\le n!.$$
Après division par $n!$,
$$\boxed{\sum_{k=0}^n\frac{a_k}{\binom{n}{k}}\le1.}$$

### Q18
#### Solution

Puisque $\binom{n}{k}\le b_n$, on a $a_k\le b_n a_k/\binom{n}{k}$. En sommant et en appliquant Q17,
$$\boxed{|\mathcal A|\le b_n=\binom{n}{\lfloor n/2\rfloor}.}$$

### Q19
#### Solution

La définition se réécrit $s_A=2\sum_{j\in A}v_j-\sum_{j=1}^n v_j$. Si $A\subsetneq B$, l’ensemble $B\setminus A$ est non vide et chaque $v_j$ est au moins égal à $1$. Par conséquent,
$$\boxed{s_B-s_A=2\sum_{j\in B\setminus A}v_j\ge2.}$$

### Q20
#### Solution

À chaque $\varepsilon\in C_n$ associons $A=\{j:\varepsilon_j=1\}$. C’est une bijection de $C_n$ sur $\mathcal P(I_n)$, et $\langle\varepsilon,v\rangle=s_A$. Pour $v_j\ge1$, la famille des $A$ tels que $s_A\in J$ est une anti-chaîne : d’après Q19, deux parties strictement emboîtées donnent des sommes distantes d’au moins $2$, impossibles dans le même intervalle ouvert de longueur $2$. Par Q18 et par uniformité, la probabilité cherchée est au plus $b_n/2^n$. Ainsi
$$\boxed{\mathbb P(\langle L_1,v\rangle\in J)\le\frac1{\sqrt n}\qquad(n\ge n_0).}$$

Si seulement $|v_j|\ge1$, l’application qui multiplie la coordonnée $j$ de $\varepsilon$ par le signe de $v_j$, pour tout $j$, permute $C_n$. Le produit scalaire a donc même loi que celui obtenu avec les coefficients $|v_j|$, auxquels s’applique la borne précédente.

## Partie E — Universalité

### Q21
#### Solution

Posons $V_d=\{L_1,\ldots,L_d\}$ et notons $U_d$ l’événement « $V_d$ est $k$-universel ». Pour $J=(j_1,\ldots,j_k)$ strictement croissant dans $I_n$ et $\eta\in C_k$, posons
$$F_{J,\eta}=\bigcap_{i=1}^d\bigcup_{m=1}^k\{M_{i,j_m}\ne\eta_m\}.$$
C’est l’événement où aucune des $d$ lignes ne réalise le motif $\eta$ sur $J$. Tout motif s’étend en un élément de $C_n$. Nier l’universalité donne donc même l’égalité
$$\boxed{U_d^c=\bigcup_J\bigcup_{\eta\in C_k}F_{J,\eta}.}$$
Dans la réunion sur les motifs de longueur $k$, c’est bien le signe $\eta_m$ qui correspond à la colonne $j_m$.

### Q22
#### Solution

Pour $J,\eta$ fixés, les $k$ coefficients d’une ligne situés dans $J$ sont indépendants : la ligne réalise $\eta$ avec probabilité $2^{-k}$. Par indépendance des $d$ lignes, $\mathbb P(F_{J,\eta})=(1-2^{-k})^d$. Il y a $\binom{n}{k}$ choix de colonnes et $2^k$ motifs. Par la borne de la réunion,
$$\boxed{\mathbb P(U_d^c)\le\binom{n}{k}2^k(1-2^{-k})^d.}$$

### Q23
#### Solution

Par Q3, $\binom{n}{k}2^k\le2n^k$. De plus, $1-x\le e^{-x}$. Pour $k\le\ln n$, on a $2^k\le n^{\ln 2}$ ; comme $d\ge n/2$, il vient
$$\mathbb P(U_d^c)\le 2\exp\left((\ln n)^2-\frac12 n^{1-\ln 2}\right).$$
Puisque $1-\ln 2>0$, la quantité $(\ln n)^2+\ln n+\ln 2$ est négligeable devant $n^{1-\ln 2}$. Le majorant est donc au plus $1/n$ pour $n$ assez grand, uniformément dans les indices considérés :
$$\boxed{\mathbb P(U_d^c)\le\frac1n.}\tag{4}$$

### Q24
#### Solution

Soit $S=\{j:v_j\ne0\}$ pour $v\in V^\perp\setminus\{0\}$. Si $|S|\le k$, on peut compléter $S$ en un ensemble de $k$ indices. Prescrivons-y les signes de $v_j$ sur $S$ et des signes arbitraires ailleurs. L’universalité donne un $x\in V$ réalisant ce motif. Alors $\langle x,v\rangle=\sum_{j\in S}|v_j|>0$, contrairement à l’orthogonalité. Ainsi
$$\boxed{|S|\ge k+1.}$$

### Q25
#### Solution

Comme $\operatorname{Vect}(V)\subset v^\perp$, l’appartenance à cet espace entraîne $\langle L_1,v\rangle=0$. Posons $m=|S|$ et $\delta=\min_{j\in S}|v_j|>0$. Sur les coordonnées de $S$, la ligne est uniforme sur $C_m$ et les poids $v_j/\delta$ ont un module au moins égal à $1$. La nullité du produit scalaire implique que la somme ainsi normalisée appartient à $(-1,1)$. Pour $k$ assez grand, Q24 permet d’appliquer Q20 en dimension $m$ ; la probabilité est au plus $m^{-1/2}$. Puisque $m\ge k+1$,
$$\boxed{\mathbb P(L_1\in\operatorname{Vect}(V))\le\mathbb P(\langle L_1,v\rangle=0)\le k^{-1/2}.}\tag{5}$$

### Q26
#### Solution

Comme $t_n=o(n)$, on a $n-t_n\ge n/2$ pour $n$ assez grand. Prenons $k=\lfloor\ln n\rfloor$. Pour tout indice $j$ de la somme, $j\ge n/2$ et $j<n$. Par (4), $\mathbb P(U_j^c)\le 1/n$.

Fixons les $j$ premières lignes. Sur $U_j$, leur ensemble $V_j$ est $k$-universel et $H_j$ est propre car sa dimension est au plus $j<n$. On peut donc appliquer (5) à $V_j$ et à la ligne indépendante $L_{j+1}$. La probabilité conditionnelle de $D_j$ est au plus $k^{-1/2}$ sur $U_j$, et au plus $1$ sur $U_j^c$. En moyennant,
$$\mathbb P(D_j)\le k^{-1/2}+\frac1n.$$
Ce majorant, multiplié par $\sqrt{\ln n}$, tend vers $1$ ; il est donc au plus $2/\sqrt{\ln n}$ pour $n$ assez grand. Il y a au plus $t_n$ indices dans la somme, d’où
$$\boxed{\sum_{j=n-t_n+1}^{n-1}\mathbb P(D_j)\le\frac{2t_n}{\sqrt{\ln n}}.}\tag{6}$$

## Partie F — Théorème de Komlós

### Q27
#### Solution

Choisissons $t_n=\lfloor(\ln n)^{1/4}\rfloor$ pour $n\ge1$. Cette suite croissante tend vers l’infini et vérifie $t_n=o(\sqrt{\ln n})$, donc aussi $t_n=o(n)$. Pour la première tranche d’indices, (3) donne
$$\begin{aligned}
\sum_{j=1}^{n-t_n}\mathbb P(D_j)
&\le\sum_{j=1}^{n-t_n}2^{j-n}\\
&=2^{1-t_n}-2^{1-n}.
\end{aligned}$$
Pour la seconde tranche, on dispose de (6). Ainsi, d’après (2),
$$0\le\mathbb P(\det M^{(n)}=0)\le 2^{1-t_n}+\frac{2t_n}{\sqrt{\ln n}}.$$
Les deux termes du majorant tendent vers zéro. On a démontré
$$\boxed{\lim_{n\to\infty}\mathbb P(\det M^{(n)}=0)=0.}$$

## Bilan

Pour les premières lignes, le nombre de sommets du cube dans un sous-espace est contrôlé par sa dimension. Pour les dernières, l’universalité impose de nombreux coefficients non nuls à toute équation de l’espace engendré ; le dénombrement des anti-chaînes majore alors la probabilité qu’une nouvelle ligne satisfasse cette équation. La coupure de Q27 permet de sommer les deux estimations.
