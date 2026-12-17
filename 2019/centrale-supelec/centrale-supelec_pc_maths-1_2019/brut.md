# Centrale-Supélec PC — Maths 1 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Réduction de sous-algèbres de $\mathcal L(E)$ » dure 4 heures, calculatrice autorisée. Les 40 questions portent sur la stabilité par produit, les sous-espaces stables et la réduction dans une base commune. Les deux premières parties étudient des exemples ; la troisième détermine une dimension maximale sur $\mathbb R$. La quatrième applique le théorème de Burnside aux algèbres d'endomorphismes nilpotents sur $\mathbb C$ ; la cinquième démontre ce théorème. Une sous-algèbre n'est pas supposée contenir l'identité.

## Partie I — Exemples de sous-algèbres

### I.A — Exemples de sous-algèbres de $\mathcal M_n(\mathbb K)$

### Q1
#### Solution

Les zéros imposés aux coefficients définissent, dans les deux cas, un sous-espace vectoriel. Pour deux matrices triangulaires supérieures $A,B$, un terme non nul $a_{ik}b_{kj}$ dans $(AB)_{ij}$ impose $i\le k\le j$. Si les deux matrices sont strictement triangulaires supérieures, il impose $i<k<j$. Le produit a donc les zéros requis dans chaque cas. **$\mathrm T_n(\mathbb K)$ et $\mathrm T_n^+(\mathbb K)$ sont des sous-algèbres.**

### Q2
#### Solution

Les matrices $D=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ et $S=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ sont symétriques, mais leur produit
$$DS=\begin{pmatrix}0&1\\0&0\end{pmatrix}$$
ne l'est pas. La matrice $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ est antisymétrique, mais son carré $-I_2$ ne l'est pas. **Ni $\mathrm S_2(\mathbb K)$ ni $\mathrm A_2(\mathbb K)$ n'est une sous-algèbre.**

### Q3
#### Solution

Remplaçons chaque matrice $U$ de Q2 par $\operatorname{diag}(U,0_{n-2})$. Ce plongement respecte les produits et la transposition. Les mêmes défauts de symétrie ou d'antisymétrie subsistent dans le premier bloc du produit. **Aucun des deux ensembles n'est une sous-algèbre.**

### I.B — Exemples de sous-algèbres de $\mathcal L(E)$

### Q4
#### Solution

L'endomorphisme nul stabilise $F$. Si $u,v$ stabilisent $F$, toute combinaison linéaire de $u,v$ envoie $F$ dans $F$, car $F$ est un sous-espace vectoriel. De plus, pour $x\in F$, on a $v(x)\in F$, puis $u(v(x))\in F$. Ainsi **$\mathcal A_F$ est une sous-algèbre de $\mathcal L(E)$.**

### Q5
#### Solution

Complétons une base de $F$ en une base de $E$. La stabilité de $F$ équivaut, dans cette base, à la forme
$$\begin{pmatrix}A&B\\0&D\end{pmatrix},$$
avec $A$ de taille $p\times p$ et $D$ de taille $(n-p)\times(n-p)$. Les trois blocs $A,B,D$ sont arbitraires. Seuls les $p(n-p)$ coefficients du bloc inférieur gauche sont imposés, d'où
$$\boxed{\dim\mathcal A_F=n^2-pn+p^2}.$$

### Q6
#### Solution

Pour $n\ge2$ et $1\le p\le n-1$,
$$p(n-p)-(n-1)=(p-1)(n-1-p)\ge0.$$
Il y a égalité pour $p=1$ ou $p=n-1$, et seulement dans ces cas. Par conséquent,
$$\boxed{\max_{1\le p\le n-1}(n^2-pn+p^2)=n^2-n+1}.$$
Si $n=1$, l'ensemble des indices est vide et ce maximum n'est pas défini.

### I.C — Exemples de sous-algèbres de $\mathcal M_2(\mathbb K)$ diagonalisables et non diagonalisables

### Q7
#### Solution

Avec la matrice $R$ de Q2, $\Gamma(\mathbb K)=\operatorname{Vect}(I_2,R)$. Comme $R^2=-I_2$,
$$(aI_2+bR)(cI_2+dR)=(ac-bd)I_2+(ad+bc)R.$$
Ce sous-espace est stable par produit : **$\Gamma(\mathbb K)$ est une sous-algèbre.**

### Q8
#### Solution

Le polynôme caractéristique de $R$ est $X^2+1$, sans racine réelle. Ainsi $R\in\Gamma(\mathbb R)$ n'est pas diagonalisable sur $\mathbb R$. **Aucune base réelle ne diagonalise toute l'algèbre.**

### Q9
#### Solution

Sur $\mathbb C$, $R$ a deux valeurs propres distinctes $\mathrm i$ et $-\mathrm i$, associées respectivement aux vecteurs $(1,-\mathrm i)^\top$ et $(1,\mathrm i)^\top$. Ces vecteurs forment une base. Dans cette même base, $aI_2+bR$ a pour matrice $\operatorname{diag}(a+\mathrm i b,a-\mathrm i b)$. **$R$ est diagonalisable sur $\mathbb C$ et $\Gamma(\mathbb C)$ est simultanément diagonalisable.**

## Partie II — Une sous-algèbre commutative de $\mathcal M_n(\mathbb R)$

### II.A — Calcul des puissances de $J$

### Q10
#### Solution

Convenons que $e_{j+n}=e_j$. Par définition, les colonnes d'indice $j$ de $J$ et de $J^2$ sont respectivement $e_{j+1}$ et $e_{j+2}$. **Pour $n=2$**, on a $J=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ et $J^2=I_2$. **Pour $n>2$**, l'écriture par colonnes donne
$$\begin{aligned}
J&=\begin{pmatrix}e_2&\cdots&e_n&e_1\end{pmatrix},\\
J^2&=\begin{pmatrix}e_3&\cdots&e_n&e_1&e_2\end{pmatrix}.
\end{aligned}$$

### Q11
#### Solution

En itérant l'action de $J$, on trouve $J^k e_j=e_{j+k}$ pour tout entier $k\ge0$. Ainsi
$$\boxed{J^n=I_n}.$$
Pour $2\le k\le n-1$, les coefficients sont donnés par
$$(J^k)_{ij}=\begin{cases}1&\text{si }i-j\equiv k\pmod n,\\0&\text{sinon.}\end{cases}$$

### Q12
#### Solution

À la position $(i,j)$, une seule des matrices $J^k$, pour $0\le k<n$, a pour coefficient $1$ : celle pour laquelle $k\equiv i-j\pmod n$. Par la définition des coefficients de la matrice de l'énoncé,
$$\boxed{J(a_0,\ldots,a_{n-1})=\sum_{k=0}^{n-1}a_kJ^k}.$$

### II.B — Une base de $\mathcal A$

### Q13
#### Solution

Q12 donne $\mathcal A=\operatorname{Vect}_{\mathbb R}(I_n,J,\ldots,J^{n-1})$. Si une combinaison linéaire de ces puissances est nulle, sa première colonne l'est aussi :
$$\sum_{k=0}^{n-1}a_ke_{k+1}=0.$$
La liberté de la base canonique entraîne la nullité de tous les $a_k$. **La famille proposée est une base de $\mathcal A$.**

### Q14
#### Solution

Si $M$ commute avec $J$, une récurrence montre qu'elle commute avec chaque puissance de $J$, donc avec toute combinaison linéaire de ces puissances. Elle commute donc avec tout élément de $\mathcal A$. Réciproquement, $J\in\mathcal A$, d'où
$$\boxed{MJ=JM\ \Longleftrightarrow\ \forall A\in\mathcal A,\ MA=AM}.$$

### Q15
#### Solution

Les produits des matrices de la base de Q13 restent dans cette base : $J^kJ^\ell=J^{(k+\ell)\bmod n}$ par Q11. Ils sont inchangés lorsqu'on échange $k$ et $\ell$. Par bilinéarité du produit, **$\mathcal A$ est une sous-algèbre commutative de $\mathcal M_n(\mathbb R)$.**

### II.C — Diagonalisation de $J$

### Q16
#### Solution

Développons $\det(XI_n-J)$ suivant la première ligne. Le terme en position $(1,1)$ contribue pour $X^n$, car son mineur est triangulaire de diagonale $X$. Le terme $-1$ en position $(1,n)$ a un mineur triangulaire de diagonale $-1$ ; sa contribution est $(-1)(-1)^{1+n}(-1)^{n-1}=-1$. Ainsi
$$\boxed{\chi_J(X)=X^n-1}.$$

### Q17
#### Solution

Les racines de $\chi_J$ sont les $n$ racines $n$-ièmes de l'unité, deux à deux distinctes. Le polynôme caractéristique étant scindé à racines simples sur $\mathbb C$, **$J$ est diagonalisable sur $\mathbb C$.**

### Q18
#### Solution

Pour $n=2$, les racines $1$ et $-1$ sont réelles et distinctes. Pour $n>2$, la racine $\exp(2\pi\mathrm i/n)$ n'est pas réelle, donc le polynôme caractéristique n'est pas scindé sur $\mathbb R$. **Dans le domaine $n\ge2$ de cette partie, $J$ est diagonalisable sur $\mathbb R$ si et seulement si $n=2$.**

### Q19
#### Solution

Les valeurs propres sont $\lambda_k=\exp(2\pi\mathrm i k/n)$ pour $0\le k<n$. Pour $\lambda=\lambda_k$, l'équation $Jx=\lambda x$ donne $x_n=\lambda x_1$ et $x_{j-1}=\lambda x_j$ pour $2\le j\le n$. On en tire $x_j=\lambda^{-(j-1)}x_1$, la première équation étant vérifiée car $\lambda^n=1$. En posant $v_k=(1,\lambda_k^{-1},\ldots,\lambda_k^{-(n-1)})^\top$, on obtient
$$\boxed{\ker(J-\lambda_k I_n)=\mathbb C v_k}.$$

### II.D — Diagonalisation de $\mathcal A$

### Q20
#### Solution

**Non.** L'ensemble $\mathcal A$ contient $I_n$, mais pas $\mathrm i I_n$, puisque ses matrices sont réelles. Ce n'est pas un sous-espace vectoriel complexe de $\mathcal M_n(\mathbb C)$.

### Q21
#### Solution

Prenons pour $P$ la matrice de colonnes $v_0,\ldots,v_{n-1}$ de Q19. Ces vecteurs propres associés à des valeurs propres distinctes forment une base de $\mathbb C^n$. Ainsi $P$ est inversible et $P^{-1}JP$ est diagonale. Pour $A=Q(J)\in\mathcal A$, on a $P^{-1}AP=Q(P^{-1}JP)$. **La même matrice $P$ diagonalise donc tous les éléments de $\mathcal A$.**

### Q22
#### Solution

Comme $Q(J)v_k=Q(\lambda_k)v_k$, la liste des valeurs propres complexes, comptées avec leurs multiplicités, est
$$\boxed{\bigl(Q(\exp(2\pi\mathrm i k/n))\bigr)_{0\le k<n}}.$$
Des indices différents peuvent donner la même valeur : sa multiplicité est alors le nombre d'indices qui la donnent, puisque le calcul est fait dans une base propre.

## Partie III — Sous-algèbres strictes de $\mathcal M_n(\mathbb R)$ de dimension maximale

### III.A — Un produit scalaire sur $\mathcal M_n(\mathbb R)$

### Q23
#### Solution

Le développement de la trace donne
$$\operatorname{tr}(A^\top B)=\sum_{i=1}^n\sum_{j=1}^n a_{ij}b_{ij}.$$
L'expression est bilinéaire et symétrique. Pour $B=A$, c'est une somme de carrés réels, positive ou nulle et nulle seulement pour $A=0$. **C'est un produit scalaire.**

### Q24
#### Solution

La somme de $\mathcal A$ et de son orthogonal est directe et égale à l'espace euclidien $\mathcal M_n(\mathbb R)$. Par conséquent,
$$\boxed{d+r=n^2}.$$

### Q25
#### Solution

Être orthogonal à tous les $A_i$ équivaut, par linéarité, à être orthogonal à leur espace engendré $\mathcal A^\perp$. En dimension finie, $(\mathcal A^\perp)^\perp=\mathcal A$. D'où
$$\boxed{M\in\mathcal A\ \Longleftrightarrow\ \forall i\in\{1,\ldots,r\},\ \langle A_i\mid M\rangle=0}.$$

### Q26
#### Solution

Soit $N\in\mathcal A$. Pour tout $M\in\mathcal A$,
$$\begin{aligned}
\langle N^\top A_i\mid M\rangle
&=\operatorname{tr}(A_i^\top NM)\\
&=\langle A_i\mid NM\rangle\\
&=0,
\end{aligned}$$
car $NM\in\mathcal A$. Ainsi **$N^\top A_i\in\mathcal A^\perp$.**

### III.B — Conclusion

### Q27
#### Solution

La transposition est un isomorphisme linéaire de $\mathcal M_n(\mathbb R)$ sur lui-même. Son image de $\mathcal A$ est donc un sous-espace de dimension $d$. Pour $M,N\in\mathcal A$, le produit $M^\top N^\top=(NM)^\top$ appartient à $\mathcal A^\top$, car $NM\in\mathcal A$. **$\mathcal A^\top$ est une sous-algèbre de même dimension que $\mathcal A$.**

### Q28
#### Solution

Pour $N\in\mathcal A$, Q26 permet de développer $N^\top A_i$ dans la base $(A_1,\ldots,A_r)$ de $\mathcal A^\perp$. En multipliant cette décomposition à droite par $X$, on obtient $N^\top(A_iX)\in F$. Tous les générateurs de $F$ sont ainsi envoyés dans $F$ : **$F$ est stable par chaque élément de $\mathcal A^\top$.**

### Q29
#### Solution

Supposons $n\ge2$. Si $r\ge n$, Q24 donne déjà $d\le n^2-n$. Sinon, $1\le r<n$, car $\mathcal A$ est stricte. Comme $A_1\ne0$, choisissons $X$ tel que $A_1X\ne0$. L'espace $F$ de Q28 a une dimension $p$ vérifiant $1\le p\le r<n$. D'après Q27 et Q28, $d$ est la dimension d'une algèbre incluse dans le stabilisateur de $F$. Q5 et Q6 donnent donc
$$d\le n^2-p(n-p)\le n^2-n+1.$$

Le stabilisateur d'une droite est une sous-algèbre de dimension $n^2-n+1$ par Q4 et Q5. Elle est stricte puisque $n\ge2$. Ainsi
$$\boxed{\max_{\mathcal A\ \text{sous-algèbre stricte de }\mathcal M_n(\mathbb R)}\dim\mathcal A=n^2-n+1\quad(n\ge2)}.$$

Pour $n=1$, la seule sous-algèbre stricte est $\{0\}$ : l'inégalité demandée reste vraie, mais le maximum vaut $0$.

## Partie IV — Réduction d'une algèbre nilpotente de $\mathcal M_n(\mathbb C)$

### Q30
#### Solution

Sur une droite, un endomorphisme est une homothétie, nilpotente seulement si son rapport est nul. Ainsi $\mathcal A=\{0\}$, **trigonalisable dans toute base.**

### Q31
#### Solution

L'identité de $E$ n'est pas nilpotente. Elle n'appartient donc pas à $\mathcal A$, qui est ainsi distincte de $\mathcal L(E)$. Par contraposée du théorème de Burnside, applicable sur $\mathbb C$ pour $n\ge2$, **il existe un sous-espace commun stable $V$ distinct de $\{0\}$ et de $E$.**

### Q32
#### Solution

Complétons une base de $V$ en une base $\mathcal B$ de $E$. Les images des $r$ premiers vecteurs par tout $u\in\mathcal A$ sont dans $V$, donc leurs $s$ dernières coordonnées sont nulles. On a bien, pour cette **base commune**,
$$\operatorname{Mat}_{\mathcal B}(u)=\begin{pmatrix}A(u)&B(u)\\0&D(u)\end{pmatrix},$$
les tailles de $A(u),B(u),D(u)$ étant respectivement $r\times r$, $r\times s$ et $s\times s$.

### Q33
#### Solution

Les applications $u\mapsto A(u)$ et $u\mapsto D(u)$ sont linéaires. Le produit de deux matrices de Q32 montre que $A(u\circ v)=A(u)A(v)$ et $D(u\circ v)=D(u)D(v)$. Leurs images sont donc des sous-algèbres. Pour chaque $u$, il existe $m\ge1$ tel que $u^m=0$ ; les blocs diagonaux de la puissance $m$ donnent $A(u)^m=0$ et $D(u)^m=0$. **Les deux sous-algèbres sont constituées de matrices nilpotentes.**

### Q34
#### Solution

Les entiers $r$ et $s$ sont compris entre $1$ et $n-1$. Par hypothèse de récurrence appliquée aux deux algèbres de Q33, il existe $P\in\mathrm{GL}_r(\mathbb C)$ et $S\in\mathrm{GL}_s(\mathbb C)$ qui trigonalisent respectivement tous les blocs $A(u)$ et tous les blocs $D(u)$. Le changement de base de matrice $\operatorname{diag}(P,S)$ transforme la matrice de $u$ en
$$\begin{pmatrix}P^{-1}A(u)P&P^{-1}B(u)S\\0&S^{-1}D(u)S\end{pmatrix}.$$
Elle est triangulaire supérieure pour tout $u$. **$\mathcal A$ est trigonalisable**, ce qui achève la récurrence forte.

### Q35
#### Solution

Dans la base de Q34, chaque matrice est triangulaire supérieure. Si sa puissance $m$ est nulle, la puissance $m$ de chacun de ses coefficients diagonaux est nulle, donc chacun de ces coefficients est nul. **Les matrices de tous les éléments de $\mathcal A$ appartiennent à $\mathrm T_n^+(\mathbb C)$ dans cette même base.**

## Partie V — Le théorème de Burnside

### V.A — Recherche d'un élément de rang 1

### Q36
#### Solution

Pour $x\ne0$, l'ensemble $W=\{u(x):u\in\mathcal A\}$ est un sous-espace vectoriel, image de l'application linéaire d'évaluation en $x$. Il est stable par $\mathcal A$, car $v(u(x))=(v\circ u)(x)$. S'il était nul, la droite $\mathbb C x$ serait envoyée sur $\{0\}$ par toute l'algèbre ; elle serait donc stable, ce qui contredit l'irréductibilité puisque $n\ge2$. Ainsi $W\ne\{0\}$ et l'irréductibilité impose $W=E$. **Tout $y\in E$ s'écrit $u(x)$ pour un $u\in\mathcal A$.**

### Q37
#### Solution

Posons $W=\operatorname{Im}v$ et $k=\dim W\ge2$. Choisissons $x,y$ tels que $v(x),v(y)$ soient indépendants. D'après Q36, il existe $u\in\mathcal A$ tel que $u(v(x))=y$. L'endomorphisme $T$ de $W$ obtenu en restreignant $v\circ u$ vérifie $T(v(x))=v(y)$ ; il n'est donc pas une homothétie.

Sur l'espace complexe non nul $W$, $T$ admet une valeur propre $\lambda$. Alors $T-\lambda\operatorname{Id}_W$ n'est ni inversible ni nul. Comme $v$ est surjectif sur $W$, le composé $(T-\lambda\operatorname{Id}_W)\circ v$ a la même image que $T-\lambda\operatorname{Id}_W$. Il vient
$$\boxed{0<\operatorname{rg}(v\circ u\circ v-\lambda v)<\operatorname{rg}v}.$$

### Q38
#### Solution

Q36 assure que $\mathcal A$ contient un endomorphisme non nul. Choisissons-en un de rang positif minimal. Si ce rang valait au moins $2$, Q37 produirait un élément $v\circ u\circ v-\lambda v$ de $\mathcal A$ de rang positif strictement inférieur. C'est impossible. **Le rang minimal non nul vaut $1$.**

### V.B — Conclusion

### Q39
#### Solution

On a $z=u_0(\varepsilon_1)\ne0$. Pour chaque $i$, choisissons par Q36 un $w_i\in\mathcal A$ tel que $w_i(z)=\varepsilon_i$. Alors $u_i=w_i\circ u_0$ appartient à $\mathcal A$, envoie $\varepsilon_1$ sur $\varepsilon_i$ et annule tous les $\varepsilon_j$ pour $j\ge2$. **Il est de rang $1$, de matrice élémentaire $E_{i1}$ dans $\mathcal B$.**

### Q40
#### Solution

Notons $\mathcal M=\operatorname{Mat}_{\mathcal B}(\mathcal A)$ et $L$ le sous-espace des premières lignes des matrices de $\mathcal M$. Si $\dim L<n$, le système homogène ayant pour lignes une base de $L$ admet une solution colonne $X\ne0$. La première coordonnée de $MX$ est alors nulle pour tout $M\in\mathcal M$. Cela contredit Q36, appliquée au vecteur de coordonnées $X$ et à la cible $\varepsilon_1$. Ainsi $L$ est tout l'espace des lignes.

Pour chaque $j$, il existe donc $M_j\in\mathcal M$ de première ligne $e_j^\top$, où $e_j$ est la $j$-ième colonne canonique. Par Q39 et stabilité par produit, $E_{i1}M_j=E_{ij}$ appartient à $\mathcal M$ pour tous $i,j$. Les $E_{ij}$ forment une base de $\mathcal M_n(\mathbb C)$. En revenant aux endomorphismes,
$$\boxed{\mathcal A=\mathcal L(E)}.$$

## Bilan

Les matrices circulantes réelles sont les polynômes en le décalage cyclique $J$ et se diagonalisent dans une même base complexe. Pour $n\ge2$, le stabilisateur réel d'une droite réalise la dimension maximale $n^2-n+1$ des sous-algèbres strictes. Sur $\mathbb C$, l'irréductibilité impose au contraire l'algèbre entière ; par récurrence, une algèbre constituée de nilpotents admet une base commune de stricte trigonalisation.
