# HEC Option scientifique — Mathématiques II 2000 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème étudie le nombre de comparaisons d’un tri par pivot. La partie I résout une récurrence à l’aide d’une somme harmonique. La partie II retrouve cette récurrence pour une espérance et minore le plus petit coût possible. La partie III justifie le modèle probabiliste pour une permutation uniforme et construit des tableaux réalisant les coûts extrêmes.

## Partie I — Étude d’une suite réelle

Le premier terme $u_1$ est fixé et, pour $n\ge 2$,
$$u_n=n-1+\frac{2}{n}\sum_{i=1}^{n-1}u_i.$$

### Q1
#### Solution

**1) a)** Aux rangs 2 et 3, la relation donne $u_2=1+u_1$, puis $u_3=2+\frac23(u_1+u_2)$. Ainsi :
$$\boxed{(u_2,u_3)=\left(1+u_1,\frac{8+4u_1}{3}\right)}$$

### Q2
#### Solution

**1) b)** Pour $n\ge 3$, on dispose des deux égalités
$$\begin{aligned}
nu_n&=n(n-1)+2\sum_{i=1}^{n-1}u_i,\\
(n-1)u_{n-1}&=(n-1)(n-2)+2\sum_{i=1}^{n-2}u_i.
\end{aligned}$$
Par soustraction, le second membre se réduit à $2(n-1)+2u_{n-1}$. En regroupant les termes en $u_{n-1}$ :
$$\boxed{nu_n-(n+1)u_{n-1}=2n-2}$$

### Q3
#### Solution

**2) a)** Comme $v_n=u_n/(n+1)$ et $v_{n-1}=u_{n-1}/n$, il suffit de diviser l’égalité précédente par $n(n+1)$ :
$$\boxed{v_n-v_{n-1}=\frac{2n-2}{n(n+1)}\qquad(n\ge 3)}$$

### Q4
#### Solution

**2) b)** La réduction au même dénominateur donne le numérateur $(\alpha+\beta)x+\alpha$. Son identification à $2x-2$ impose $\alpha=-2$ et $\alpha+\beta=2$. Ainsi :
$$\boxed{(\alpha,\beta)=(-2,4)}$$

### Q5
#### Solution

**2) c)** D’après les deux questions précédentes,
$$v_k-v_{k-1}=\frac2k+4\left(\frac1{k+1}-\frac1k\right)\qquad(k\ge 3).$$
On somme de $3$ à $n$, avec une somme vide si $n=2$. En utilisant $v_2=(1+u_1)/3$, il vient
$$\begin{aligned}
v_n&=\frac{1+u_1}{3}+2\sum_{k=3}^n\frac1k+4\left(\frac1{n+1}-\frac13\right),\\
v_n&=2\sum_{k=2}^n\frac1k+\frac{u_1}{3}-2+\frac4{n+1}.
\end{aligned}$$

### Q6
#### Solution

**3) a)** Avec $h_n=\sum_{k=2}^n 1/k$, on multiplie l’expression de $v_n$ par $n+1$ :
$$\boxed{u_n=(n+1)\left(2h_n+\frac{u_1}{3}-2\right)+4}$$

### Q7
#### Solution

**3) b)** Par définition, $z_k=1/k-\ln(k/(k-1))$. La somme des logarithmes vaut $\ln n$, puisque le produit des $k/(k-1)$ de $k=2$ à $n$ vaut $n$. D’où
$$\boxed{h_n=\sum_{k=2}^n z_k+\ln n}$$

### Q8
#### Solution

**3) c)** La décroissance de $t\mapsto 1/t$ donne
$$0\le -z_n=\int_{n-1}^n\left(\frac1t-\frac1n\right)\,dt\le\frac1{n-1}-\frac1n.$$
Le majorant est le terme général d’une série télescopique convergente. **La série $\sum_{n\ge 2}z_n$ converge absolument.**

### Q9
#### Solution

**3) d)** En notant $C$ la somme de cette série, on a $h_n=\ln n+C+o(1)$. Comme $\ln n$ tend vers $+\infty$,
$$\boxed{h_n\sim\ln n}$$

### Q10
#### Solution

**3) e)** L’expression de Q6 donne $u_n=2(n+1)h_n+O(n)$. Le premier terme est équivalent à $2n\ln n$ et domine le reste, d’où
$$\boxed{u_n\sim 2n\ln n}$$

## Partie II — Étude d’une suite de variables aléatoires

### Q11
#### Solution

**A.** Pour le système complet d’événements $(A_j)_{1\le j\le q}$ de probabilités non nulles, on a
$$\begin{aligned}
\sum_{j=1}^q P(A_j)E(Z\mid A_j)
&=\sum_{i=1}^p z_i\sum_{j=1}^q P(\{Z=z_i\}\cap A_j)\\
&=\sum_{i=1}^p z_i P(Z=z_i)\\
&=E(Z).
\end{aligned}$$
La deuxième égalité résulte de la partition de $\{Z=z_i\}$ par les $A_j$.

### Q12
#### Solution

**B.1) a)** Pour chacune des deux valeurs de $I_2$, la loi conditionnelle de $X_2$ est celle de $1+X_1$, constante égale à 1. Par les probabilités totales, **$P(X_2=1)=1$.**

### Q13
#### Solution

**B.1) b)** Si $I_3$ vaut 1 ou 3, le coût a la loi de $2+X_2$, donc vaut 3 presque sûrement. Si $I_3=2$, les deux variables ajoutées à 2 ont la loi de $X_1$, donc sont nulles presque sûrement. L’uniformité de $I_3$ donne
$$\begin{aligned}
P(X_3=2)&=\frac13,\\
P(X_3=3)&=\frac23.
\end{aligned}$$
Par conséquent :
$$\boxed{U_3=2\cdot\frac13+3\cdot\frac23=\frac83}$$

### Q14
#### Solution

**B.2)** Les rangs 1 et 4, de probabilité totale $1/2$, donnent la loi de $3+X_3$. Les rangs 2 et 3 donnent la valeur 4 presque sûrement, car les deux variables ajoutées à 3 ont les lois de $X_1$ et de $X_2$, à l’ordre près. La loi complète est donc :

| $x$ | $4$ | $5$ | $6$ |
|---|---:|---:|---:|
| $P(X_4=x)$ | $1/2$ | $1/6$ | $1/3$ |

Ainsi :
$$\boxed{U_4=4\cdot\frac12+5\cdot\frac16+6\cdot\frac13=\frac{29}{6}}$$

### Q15
#### Solution

**B.3)** Posons $M_m=m(m-1)/2$ pour $m\ge 0$ et convenons qu’une taille nulle a un coût nul. Au rang 1, $X_1=0=M_1$. Supposons le résultat acquis à tous les rangs strictement inférieurs à $n$.

Conditionnellement à $I_n=i$, les tailles des deux sous-problèmes sont $\ell=i-1$ et $r=n-i$, dont l’une est nulle aux rangs extrêmes. Par hypothèse de récurrence et par les lois conditionnelles, $X_n$ est alors presque sûrement entier, non négatif et majoré par
$$n-1+M_\ell+M_r=M_n-\ell r\le M_n,$$
car $\ell+r=n-1$. Le résultat vaut pour chaque $i$, donc aussi sans conditionnement. Par récurrence :
$$\boxed{P\left(X_n\in\left\{0,\ldots,\frac{n(n-1)}2\right\}\right)=1}$$

### Q16
#### Solution

**B.4) a)** Les espérances existent d’après Q15. Avec la convention $U_0=0$, la linéarité de l’espérance donne, y compris aux deux rangs extrêmes,
$$E(X_n\mid I_n=i)=n-1+U_{i-1}+U_{n-i}.$$
La formule de la partie II.A et l’uniformité de $I_n$ conduisent à
$$\begin{aligned}
U_n&=n-1+\frac1n\sum_{i=1}^n(U_{i-1}+U_{n-i})\\
&=n-1+\frac2n\sum_{i=1}^{n-1}U_i.
\end{aligned}$$

### Q17
#### Solution

**B.4) b)** C’est la récurrence de la partie I, avec $U_1=0$. En posant $H_n=\sum_{k=1}^n 1/k$, on obtient pour $n\ge 2$ :
$$\begin{aligned}
U_n&=(n+1)(2h_n-2)+4\\
&=2(n+1)H_n-4n.
\end{aligned}$$
La dernière expression vaut aussi au rang 1. D’après Q10 :
$$\boxed{U_n\sim 2n\ln n}$$

### Q18
#### Solution

**B.5) a)** Pour $n\ge 3$, les probabilités totales donnent
$$P(X_n=k)=\frac2nP(n-1+X_{n-1}=k)+\frac1n\sum_{i=2}^{n-1}P(n-1+Z_{n,i}+T_{n,i}=k).$$
Les poids sont strictement positifs et les probabilités sont positives ou nulles. **Le membre de gauche est donc nul si et seulement si chacune des probabilités du membre de droite est nulle.**

Posons $a_0=0$ pour représenter une taille vide. Dans le cas du rang $i$, le coût est presque sûrement au moins $n-1+a_{i-1}+a_{n-i}$. Tout entier strictement inférieur au minimum de ces seuils a donc une probabilité nulle :
$$\boxed{a_n\ge n-1+\min_{1\le i\le n}(a_{i-1}+a_{n-i})}$$
Aux rangs extrêmes, le seuil est $n-1+a_{n-1}$, comme dans l’énoncé.

### Q19
#### Solution

**B.5) b) i)** Pour $x>0$, on a $g(x)=x\log_2 x-2x+2$. Ses dérivées sont
$$\begin{aligned}
g'(x)&=\log_2 x+\frac1{\ln 2}-2,\\
g''(x)&=\frac1{x\ln 2}>0.
\end{aligned}$$
La fonction est strictement convexe. L’inégalité de convexité au milieu des points $i$ et $n+1-i$ donne
$$\boxed{g(i)+g(n+1-i)\ge 2g\left(\frac{n+1}{2}\right)}$$

### Q20
#### Solution

**B.5) b) ii)** Comme $\ln 2=\int_1^2 dt/t>1/2$, on a $g'(x)<\log_2 x$. Le théorème des accroissements finis sur $[n,n+1]$ et la croissance du logarithme donnent
$$\boxed{g(n+1)-g(n)<\log_2(n+1)}$$

Pour $n\ge 3$, on a $n+1\le 2^{n-1}$ par récurrence : il y a égalité pour $n=3$, et $n+2\le 2(n+1)$ assure l’hérédité. Ainsi $\log_2(n+1)\le n-1$.

Enfin, $g(2)-g(1)=0$, tandis que $g(3)-g(2)=3\log_2 3-4<1$ puisque $27<32$. On obtient donc
$$\boxed{g(n+1)-g(n)\le n-1\qquad(n\ge 1)}$$
L’égalité a lieu pour $n=1$ et l’inégalité est stricte pour $n\ge 2$.

### Q21
#### Solution

**B.6)** Montrons par récurrence forte que $a_n\ge g(n+1)$. On a $a_1=0=g(2)$ et $a_2=1>g(3)$. Soit $n\ge 3$ et supposons la minoration acquise aux rangs inférieurs.

Pour un rang extrême, le seuil $n-1+a_{n-1}$ est au moins $n-1+g(n)$, donc au moins $g(n+1)$ par Q20. Pour un rang intérieur, Q19 donne
$$\begin{aligned}
n-1+a_{i-1}+a_{n-i}
&\ge n-1+g(i)+g(n+1-i)\\
&\ge n-1+2g\left(\frac{n+1}{2}\right)\\
&=g(n+1).
\end{aligned}$$
La dernière égalité vient de l’identité $g(2x)=2g(x)+2x-2$. Tous les seuils de Q18 conviennent, d’où
$$\boxed{a_n\ge (n+1)\log_2(n+1)-2n\qquad(n\ge 1)}$$

## Partie III — Étude d’un algorithme de tri

### Q22
#### Solution

**A.1)** Pour chaque $j$, il y a $(n-1)!$ permutations dont le premier élément est $e_j$, sur $n!$ permutations équiprobables. Ainsi **$T_1$ est uniforme sur $E$** :
$$\boxed{P(T_1=e_j)=\frac1n\qquad(1\le j\le n)}$$

### Q23
#### Solution

**A.2) a)** Une liste strictement croissante est déterminée par l’ensemble de ses termes. Il y a donc **$\binom{n-1}{k}$ listes** : on choisit $k$ positions dans $\{2,\ldots,n\}$.

### Q24
#### Solution

**A.2) b)** Posons $D_\alpha=\bigcap_{j=1}^k\{T'_j=\alpha_j\}$. Lorsque $T_1=e_{k+1}$, il y a exactement $k$ éléments inférieurs au pivot. Pour réaliser aussi $D_\alpha$, on choisit leurs $k$ positions, que l’on remplit dans l’ordre imposé des $\alpha_j$. Les $n-1-k$ autres valeurs sont disposées librement. Par équiprobabilité,
$$\begin{aligned}
P(D_\alpha\cap\{T_1=e_{k+1}\})
&=\frac{\binom{n-1}{k}(n-1-k)!}{n!}\\
&=\frac1{n\,k!}.
\end{aligned}$$

### Q25
#### Solution

**A.2) c)** En divisant la probabilité conjointe par $P(T_1=e_{k+1})=1/n$, on obtient
$$\boxed{P(D_\alpha\mid T_1=e_{k+1})=\frac1{k!}}$$
La loi conditionnelle du vecteur des petits éléments est donc uniforme sur les $k!$ ordres possibles.

### Q26
#### Solution

**B.1) a)** Dans `Tri(T,i,i)`, le test `fin > deb` est faux. **Le tableau reste inchangé** et il n’y a aucun appel à `Placer`.

### Q27
#### Solution

**B.1) b)** Voici les appels dans leur ordre d’exécution. Pour `Tri`, l’état est indiqué à l’entrée ; pour `Placer`, il est indiqué à la sortie. Chaque appel de `Tri` possède sa propre variable `pl`.

| Appel | Affectation de `pl` | État de `T` |
|---|---|---|
| `Tri(T,1,5)` | aucune à l’entrée | `[2,9,6,1,5]` |
| `Placer(T,1,5,pl)` | `pl := 2` | `[1,2,9,6,5]` |
| `Tri(T,1,1)` | aucune | `[1,2,9,6,5]` |
| `Tri(T,3,5)` | aucune à l’entrée | `[1,2,9,6,5]` |
| `Placer(T,3,5,pl)` | `pl := 5` | `[1,2,6,5,9]` |
| `Tri(T,3,4)` | aucune à l’entrée | `[1,2,6,5,9]` |
| `Placer(T,3,4,pl)` | `pl := 4` | `[1,2,5,6,9]` |
| `Tri(T,3,3)` | aucune | `[1,2,5,6,9]` |

Les retours ne produisent aucune affectation supplémentaire. **Le tableau final est `[1,2,5,6,9]`.**

### Q28
#### Solution

**B.1) c)** `Placer` fixe le premier élément à sa place entre les valeurs plus petites et les valeurs plus grandes. Les appels récursifs portent sur les seules portions non vides situées de part et d’autre, sans le pivot. Leurs longueurs sont strictement inférieures à la longueur initiale ; à la taille 1 il n’y a plus de récursion. **L’algorithme termine.**

Par récurrence sur la longueur, les deux portions sont triées à leur retour. Leur séparation par le pivot assure alors que le sous-tableau entier est trié. Aucun élément extérieur n’est modifié. **`Tri(T,deb,fin)` trie en ordre croissant la portion demandée.**

### Q29
#### Solution

**B.2) a)** Posons $I_n=i$ lorsque $T_1=e_i$. Ce rang est uniforme par Q22, et $X_1=0$. Conditionnellement à $I_n=i$, les $(n-1)!$ dispositions de la suite sont équiprobables. Fixons un ordre pour les $\ell=i-1$ petits et un ordre pour les $r=n-i$ grands. Il y a $\binom{n-1}{\ell}$ façons d’entrelacer ces ordres. Leur probabilité conjointe conditionnelle est donc
$$\frac{\binom{n-1}{\ell}}{(n-1)!}=\frac1{\ell!\,r!}.$$
C’est le produit des probabilités uniformes des deux ordres : **ils sont indépendants sous le conditionnement**.

`Placer` préserve ces ordres et effectue $n-1$ comparaisons. Le coût ultérieur ne dépend que des rangs relatifs des éléments. Si $i=1$ ou $i=n$, la loi conditionnelle du total est donc celle de $n-1+X_{n-1}$. Sinon, c’est celle de $n-1+Z_{n,i}+T_{n,i}$ avec deux variables indépendantes de lois respectives celles de $X_{i-1}$ et $X_{n-i}$. Les hypothèses de II.B sont ainsi vérifiées en loi. D’après Q17 :
$$\boxed{E(X_n)\sim 2n\ln n}$$

### Q30
#### Solution

**B.2) b)** Prenons **$[1,2,\ldots,n]$**. Le premier élément est toujours le minimum du sous-tableau courant ; seule subsiste la portion droite, déjà croissante. Les tailles traitées vont de $n$ à 2. Le coût est donc
$$\boxed{\sum_{m=2}^n(m-1)=\frac{n(n-1)}2}$$

### Q31
#### Solution

**B.2) c)** Prenons **$[4,2,1,3,6,5,7]$**. Le pivot 4 demande 6 comparaisons et laisse les listes $[2,1,3]$ et $[6,5,7]$. Chacune demande 2 comparaisons : son pivot est sa médiane et laisse deux singletons. Le total est **$6+2+2=10$ comparaisons**.

### Q32
#### Solution

**B.2) d)** Posons $n_p=2^p-1$ pour $p\ge 1$. Partant de $L_1=[1]$, formons $L_{p+1}$ en concaténant le pivot $2^p$, la liste $L_p$, puis la liste $L_p$ dont chaque valeur est augmentée de $2^p$. On obtient une permutation de $\{1,\ldots,n_{p+1}\}$. Après placement du pivot, les deux portions ont le même ordre relatif que $L_p$.

Le coût $C_p$ de $L_p$ vérifie donc $C_1=0$ et
$$C_{p+1}=2^{p+1}-2+2C_p.$$
Or $g(2)=0$ et l’identité de Q21 donne $g(2^{p+1})=2g(2^p)+2^{p+1}-2$. Par récurrence, $C_p=g(2^p)$. **La suite $n_p=2^p-1$ convient**, avec le coût exact
$$\boxed{C_p=g(n_p+1)=(p-2)2^p+2}$$

## Bilan

Sous la loi uniforme sur les permutations, le nombre moyen de comparaisons est $2(n+1)H_n-4n$, équivalent à $2n\ln n$. Le maximum $n(n-1)/2$ est atteint sur un tableau déjà croissant. À l’autre extrême, tout tableau demande au moins $g(n+1)$ comparaisons ; cette borne est atteinte aux tailles $2^p-1$ par des choix successifs de pivots médians.
