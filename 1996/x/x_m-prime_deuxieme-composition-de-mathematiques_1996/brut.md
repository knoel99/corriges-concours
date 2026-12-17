# X M prime — Deuxième composition de mathématiques 1996 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures étudie les sous-algèbres commutatives nilpotentes d'endomorphismes sur un corps commutatif arbitraire. Les quatre parties traitent successivement la dimension deux, le calcul par blocs, la triangularisation d'un endomorphisme nilpotent, puis la triangularisation simultanée et la structure des blocs d'une algèbre nilpotente. On écrit $ST=S\circ T$.

## Première partie

### Q1
#### Solution

**a)** L'endomorphisme $T$ est non nul et non injectif, puisque sa puissance $T^r$ est nulle. Le théorème du rang donne

$$
\boxed{\dim\ker T=1}.
$$

$$
\boxed{\dim\operatorname{Im}T=1}.
$$

**b)** La droite $\operatorname{Im}T$ est stable par $T$. La restriction de $T$ à cette droite est une homothétie nilpotente, donc nulle. Ainsi $T^2=0$ et **$r=2$**. Choisissons $u$ tel que $Tu\ne 0$. Si $\alpha u+\beta Tu=0$, l'application de $T$ donne $\alpha Tu=0$, puis $\alpha=\beta=0$. Dans la base $(u,Tu)$,

$$
\boxed{\operatorname{Mat}_{(u,Tu)}(T)=\begin{pmatrix}0&0\\1&0\end{pmatrix}}.
$$

### Q2
#### Solution

Prenons $T\in A$ non nul. Chaque élément de $A$ est nilpotent, donc la Q1 fournit une base $(u,Tu)$ de $E$. Pour $S\in A$, écrivons $Su=a u+bTu$. Comme $S$ commute avec $T$,

$$
S(Tu)=aTu.
$$

La nilpotence de $S$ et $Tu\ne 0$ imposent $a=0$. Ainsi $S=bT$. Réciproquement $bT\in A$ pour tout $b\in K$ puisque $A$ est un espace vectoriel. **Les matrices cherchées sont exactement**

$$
\boxed{\left\{\begin{pmatrix}0&0\\c&0\end{pmatrix}\ \middle|\ c\in K\right\}}.
$$

## Deuxième partie

### Q3
#### Solution

Pour $1\le i,j\le n$, on définit

$$
\boxed{T_{i,j}=P_i\circ T|_{E_j}}.
$$

Cette application est linéaire de $E_j$ vers $E_i$. Par linéarité de $P_i\circ T$ et décomposition de $z$ en ses composantes,

$$
(Tz)_i=\sum_{j=1}^n T_{i,j}(z_j).
$$

La formule appliquée à $z\in E_j$ impose la valeur de $T_{i,j}$, ce qui assure son unicité.

### Q4
#### Solution

Pour $x\in E_j$, la composante d'indice $k$ de $Tx$ vaut $T_{k,j}(x)$. En appliquant la Q3 à $S$ et à $Tx$, on obtient

$$
\boxed{(ST)_{i,j}=\sum_{k=1}^n S_{i,k}\circ T_{k,j}}.
$$

## Troisième partie

### Q5
#### Solution

Comme $T$ est non nul, $r\ge 2$. Choisissons $x$ tel que $T^{r-1}x\ne 0$. Ce vecteur appartient à $\operatorname{Im}T$ et $T$ l'annule. Ainsi $E_3\ne\{0\}$. Puisque $E_3\subseteq\ker T$ et que $T$ est non nul, $E_3\ne E$.

### Q6
#### Solution

L'égalité $E_3=\operatorname{Im}T$ équivaut à l'inclusion $\operatorname{Im}T\subseteq\ker T$, donc à $T^2=0$. Pour $T$ non nul, **cette égalité a lieu exactement pour $r=2$**.

### Q7
#### Solution

Pour $r\ge 3$, on a $\operatorname{Im}T=E_2\oplus E_3$ avec les supplémentaires choisis. Comme $T$ envoie $E$ dans $E_2\oplus E_3$, les blocs de la première ligne sont nuls. Comme $T$ annule $E_3$, ceux de la troisième colonne le sont également. D'où

$$
\boxed{(T_{i,j})=\begin{pmatrix}
0&0&0\\
T_{2,1}&T_{2,2}&0\\
T_{3,1}&T_{3,2}&0
\end{pmatrix}}.
$$

### Q8
#### Solution

Dans la décomposition de la Q7, la règle de la Q4 donne par récurrence, pour tout $m\ge 1$,

$$
(T^m)_{2,2}=(T_{2,2})^m.
$$

Pour $m=r$, le membre de gauche est nul. **Le bloc $T_{2,2}$ est nilpotent.**

Montrons par récurrence sur la dimension que tout endomorphisme nilpotent possède la base demandée, en incluant le cas de l'endomorphisme nul, pour lequel toute base convient. Si $r=2$, on place d'abord une base d'un supplémentaire de $\operatorname{Im}T$, puis une base de $\operatorname{Im}T$, que $T$ annule. Si $r\ge 3$, on applique l'hypothèse de récurrence à $T_{2,2}$ sur $E_2$, de dimension strictement inférieure à celle de $E$ puisque $E_3\ne\{0\}$. On concatène une base de $E_1$, la base ainsi obtenue de $E_2$ et une base de $E_3$. La forme de la Q7 donne **une matrice strictement triangulaire inférieure**.

### Q9
#### Solution

Dans la base $(v_1,\ldots,v_n)$ de la Q8, $T$ envoie $\operatorname{Vect}(v_j,\ldots,v_n)$ dans $\operatorname{Vect}(v_{j+1},\ldots,v_n)$, le dernier sous-espace étant nul pour $j=n$. Après $n$ applications, on obtient $T^n=0$. Ainsi

$$
\boxed{r\le n}.
$$

### Q10
#### Solution

Dans la base naturelle $(e_1,e_2,e_3,e_4)$ de $K^4$, la matrice donnée est

$$
\operatorname{Mat}_{(e_1,e_2,e_3,e_4)}(T)=\begin{pmatrix}
0&0&0&0\\
0&0&0&1\\
1&0&0&0\\
0&0&1&0
\end{pmatrix}.
$$

Elle envoie successivement $e_1$ sur $e_3$, $e_3$ sur $e_4$ et $e_4$ sur $e_2$, puis annule $e_2$. On a $T^3e_1=e_2\ne 0$ et $T^4$ annule chacun des quatre vecteurs de la base. **On a donc $r=4=n$.**

Les images de $e_1,e_3,e_4$ sont indépendantes. Il en résulte

$$
\operatorname{Im}T=\operatorname{Vect}(e_2,e_3,e_4).
$$

$$
\ker T=Ke_2.
$$

Comme $\ker T\subseteq\operatorname{Im}T$, on a $E_3=Ke_2$. On peut prendre $E_1=Ke_1$ et $E_2=\operatorname{Vect}(e_3,e_4)$. Dans la base $(e_3,e_4)$ de $E_2$, le bloc $T_{2,2}$ envoie $e_3$ sur $e_4$ et annule $e_4$, donc il est d'ordre de nilpotence $2$. Dans la base obtenue en suivant la chaîne,

$$
\boxed{\operatorname{Mat}_{(e_1,e_3,e_4,e_2)}(T)=\begin{pmatrix}
0&0&0&0\\
1&0&0&0\\
0&1&0&0\\
0&0&1&0
\end{pmatrix}}.
$$

## Quatrième partie

Dans cette partie, $\mathcal I(\mathcal S)$ est la somme des images des applications de $\mathcal S$, et $\mathcal K(\mathcal S)$ l'intersection de leurs noyaux. On pose $W=\mathcal I(A)$ et $E_3=W\cap\mathcal K(A)$.

### Q11
#### Solution

Puisque $A\ne\{0\}$ et que $r$ est minimal, il existe un produit non nul $P$ de $r-1$ éléments de $A$. Pour tout $S\in A$, les produits $SP$ et $PS$ sont nuls. Comme $P\in A$, son image est dans $W$. Les égalités $SP=0$ placent son image dans $\mathcal K(A)$, donc dans $E_3$. Les égalités $PS=0$ donnent $W\subseteq\ker P$. Puisque $P\ne 0$, son image est non nulle et son noyau est propre. **Ainsi $W\ne E$ et $E_3$ est non nul et propre.**

### Q12
#### Solution

L'égalité $E_3=W$ équivaut à ce que chaque $S\in A$ annule $W$. Comme $W$ est engendré par les images des $T\in A$, cela revient à l'annulation de tous les produits $ST$. Puisque $A\ne\{0\}$, **$E_3=W$ exactement lorsque $r=2$**.

### Q13
#### Solution

On suppose $r\ge 3$. Dans $E=E_1\oplus E_2\oplus E_3$, tout $T\in A$ a la forme suivante, puisque son image est dans $W$ et qu'il annule $E_3$.

$$
(T_{i,j})=\begin{pmatrix}
0&0&0\\
T_{2,1}&T_{2,2}&0\\
T_{3,1}&T_{3,2}&0
\end{pmatrix}.
$$

**a)** L'application $T\mapsto T_{2,2}$ est linéaire et vérifie

$$
(ST)_{2,2}=S_{2,2}T_{2,2}.
$$

Son image $A_{2,2}$ est donc une sous-algèbre commutative, et tout produit de $r$ de ses éléments est nul en relevant les facteurs dans $A$. Elle est nulle exactement lorsque tout $T\in A$ envoie $W$ dans $E_3$. Dans ce cas, tout produit de trois éléments de $A$ est nul, puisque le premier facteur appliqué envoie $E$ dans $W$ et le dernier annule $E_3$. Réciproquement, si tous ces produits sont nuls, alors pour tout $S,T\in A$, le produit $ST$ annule les images des éléments de $A$, donc $W$. On a ainsi $T(W)\subseteq W\cap\mathcal K(A)$. **Sous l'hypothèse $r\ge 3$, $A_{2,2}$ est nulle exactement pour $r=3$.**

**b)** Raisonnons par récurrence sur $\dim E$. Pour l'algèbre nulle, toute base convient. Si $r=2$, on a $E_3=W$ par la Q12. Une base d'un supplémentaire de $W$ suivie d'une base de $W$ convient, car chaque élément de $A$ envoie $E$ dans $W$ et annule $W$. Si $r\ge 3$, on applique l'hypothèse de récurrence à $A_{2,2}$ sur $E_2$, de dimension strictement inférieure à celle de $E$. En plaçant la base commune de $E_2$ entre une base de $E_1$ et une base de $E_3$, **on obtient des matrices strictement triangulaires inférieures pour tous les éléments de $A$**.

**c)** Dans cette base, chaque élément de $A$ fait passer du sous-espace engendré par les vecteurs d'indices au moins $j$ à celui des indices au moins $j+1$. Un produit de $n$ éléments de $A$ est donc nul, d'où

$$
\boxed{r\le n}.
$$

### Q14
#### Solution

On suppose désormais $r\ge 4$. Identifions $E_2$ à $W/E_3$ par la projection de $W$ sur $E_2$. Les blocs $T_{2,2}$ représentent alors les endomorphismes induits par $T$ sur ce quotient.

Soit $P$ un produit de $r-2$ éléments de $A$. Pour tout $U\in A$, le produit $PU$ a $r-1$ facteurs, donc son image est dans $E_3$ par le raisonnement de la Q11. En sommant sur les images des $U$, on obtient $P(W)\subseteq E_3$. Tout produit de $r-2$ blocs est donc nul sur $W/E_3$. Ainsi $r'\le r-2$.

Réciproquement, tout produit de $r'$ facteurs envoie $W$ dans $E_3$. Un produit de $r'+2$ facteurs envoie successivement $E$ dans $W$, puis dans $E_3$, puis dans $\{0\}$. Ainsi $r\le r'+2$, d'où

$$
\boxed{r'=r-2}.
$$

### Q15
#### Solution

Posons $F=\mathcal I(A_{2,1})$.

**a)** Pour $T,S\in A$, la multiplication des blocs donne

$$
T_{2,2}S_{2,1}=(TS)_{2,1}.
$$

Comme $TS\in A$, $T_{2,2}$ envoie l'image de chaque $S_{2,1}$ dans $F$. Donc **$T_{2,2}(F)\subseteq F$**.

**b)** Les composantes dans $E_2$ des images des $T\in A$ engendrent $E_2$, puisque ces images engendrent $W$. La forme par blocs donne alors

$$
E_2=F+\sum_{T\in A}T_{2,2}(E_2).
$$

Posons $V=E_2/F$ et notons $\overline T$ l'endomorphisme de $V$ induit par $T_{2,2}$ grâce à l'invariance de $F$. En projetant l'égalité précédente,

$$
V=\sum_{T\in A}\overline T(V).
$$

En substituant cette égalité à $V$ à droite, puis en itérant, on voit que $V$ est engendré par les images des produits de $m$ endomorphismes induits, pour tout $m\ge 1$. Pour $m=r'$, tous ces produits sont nuls. Donc $V=\{0\}$, d'où

$$
\boxed{\mathcal I(A_{2,1})=E_2}.
$$

### Q16
#### Solution

**a)** Soit $T\in A$ tel que $T_{2,1}=0$. Pour tout $S\in A$, l'égalité $TS=ST$ aux positions $(2,1)$ et $(3,1)$ donne

$$
T_{2,2}S_{2,1}=0.
$$

$$
T_{3,2}S_{2,1}=0.
$$

Les images des $S_{2,1}$ engendrent $E_2$ d'après la Q15. **Les deux blocs $T_{2,2}$ et $T_{3,2}$ sont donc nuls.**

**b)** Reprenons le produit non nul $P\in A$ de $r-1$ facteurs de la Q11. Son image est contenue dans $E_3$ et il annule $W$. Ainsi seul le bloc de position $(3,1)$ de $P$ peut être non nul. Comme $P\ne 0$, ce bloc est effectivement non nul, alors que $P_{2,1}=0$. **La réponse est négative pour toute algèbre du cadre considéré.**

## Bilan

La triangularisation simultanée se construit par récurrence à partir de l'image totale et du noyau commun. Elle borne l'ordre de nilpotence par la dimension. L'action sur $\mathcal I(A)/E_3$ abaisse cet ordre de deux, et les images des blocs $A_{2,1}$ engendrent $E_2$. La nullité de $T_{2,1}$ laisse donc pour seul bloc éventuellement non nul $T_{3,1}$.
