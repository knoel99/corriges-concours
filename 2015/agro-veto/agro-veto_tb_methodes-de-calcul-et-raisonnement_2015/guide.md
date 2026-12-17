# Agro-Véto TB — Méthodes de calcul et raisonnement 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les trois exercices et toutes leurs sous-questions sont traités, avec les preuves d’indépendance, les bornes de la suite et les produits matriciels.

## Probabilités. Deux succès

### 1.1. Support

> [!INDICATION]
> Les deux piles peuvent être séparés par un nombre arbitraire de faces.

#### Solution

Le plus petit nombre de lancers est 2 et toute valeur entière supérieure est réalisable. Ainsi $U$ prend ses valeurs dans $\{2,3,\ldots\}$.

### 1.2. Lois des attentes

> [!INDICATION]
> Chaque période d’attente compte le lancer du succès qui la clôt.

#### Solution

$T_1$ et $T_2$ ont la loi géométrique de paramètre $p$ sur $\mathbb N^*$. Pour $k\ge1$, la masse vaut $q^{k-1}p$, l’espérance $1/p$ et la variance $q/p^2$.

### 1.3. Indépendance

> [!INDICATION]
> Comparer la probabilité d’une suite complète à celle des deux blocs d’attente.

#### Solution

Pour $i,j\ge1$, il faut $i-1$ faces, un pile, $j-1$ faces puis un pile. L’indépendance des lancers donne $(q^{i-1}p)(q^{j-1}p)=\mathbb P(T_1=i)\mathbb P(T_2=j)$, ce qui établit l’indépendance des deux attentes.

### 1.4. Espérance du temps total

> [!INDICATION]
> Juxtaposer les deux blocs et utiliser la linéarité.

#### Solution

$U=T_1+T_2$, d’où $\mathbb EU=2/p$.

### 1.5. Variance

> [!INDICATION]
> Utiliser l’indépendance justifiée en 1.3.

#### Solution

La covariance est nulle. $\operatorname{Var}(U)=\operatorname{Var}(T_1)+\operatorname{Var}(T_2)=2q/p^2$.

### 2.1. Probabilité jointe

> [!INDICATION]
> Multiplier les deux probabilités géométriques.

#### Solution

$\mathbb P(A_{ij})=\mathbb P(T_1=i,T_2=j)=p^2q^{i+j-2}$ pour $i,j\ge1$.

### 2.2. Décomposition d’un événement

> [!INDICATION]
> Affecter un rang possible au premier pile et en déduire la seconde attente.

#### Solution

$\{U=n\}=\bigcup_{i=1}^{n-1}A_{i,n-i}$ pour $n\ge2$. Ces événements sont deux à deux disjoints puisqu’ils imposent des valeurs distinctes de $T_1$.

### 2.3. Loi de $U$

> [!INDICATION]
> Toutes les contributions de la réunion ont même probabilité.

#### Solution

$\mathbb P(U=n)=(n-1)p^2q^{n-2}=(p/q)^2(n-1)q^n$ pour $n\ge2$.

### 2.4. Somme de série

> [!INDICATION]
> Choisir le paramètre qui fait apparaître la base $1/2$ puis utiliser l’espérance.

#### Solution

Pour $p=q=1/2$, $\mathbb P(U=n)=(n-1)/2^n$. Donc $\sum_{n\ge0}n(n-1)/2^n=\mathbb EU=2/p=4$, les deux premiers termes étant nuls.

### 3.1. Loi conditionnelle de $T_1$

> [!INDICATION]
> Au numérateur, la connaissance de $U$ et $T_1$ fixe $T_2$.

#### Solution

Pour $1\le k\le n-1$, $\mathbb P(T_1=k\mid U=n)=p^2q^{n-2}/[(n-1)p^2q^{n-2}]=1/(n-1)$.

### 3.2. Interprétation

> [!INDICATION]
> Reconnaître la loi sur les positions du premier succès.

#### Solution

Sachant que le second pile arrive au rang $n$, le premier est uniformément réparti entre les rangs 1 et $n-1$, indépendamment de la valeur de $p$.

## Analyse. Suite récurrente

### 1.1. Premiers termes

> [!INDICATION]
> Partir de $u_0=0$ dans $u_{n+1}=u_n+e^{-u_n}$.

#### Solution

On trouve $u_1=1$ puis $u_2=1+e^{-1}$.

### 1.2. Signe

> [!INDICATION]
> Chaque terme s’obtient en ajoutant une quantité positive au précédent.

#### Solution

La suite est positive ou nulle, et strictement positive pour $n\ge1$, par récurrence à partir de zéro.

### 1.3. Variations

> [!INDICATION]
> Calculer la différence de deux termes successifs.

#### Solution

$u_{n+1}-u_n=e^{-u_n}>0$. La suite est strictement croissante.

### 2.1. Exclusion d’une limite finie

> [!INDICATION]
> Passer à la limite dans la récurrence grâce à la continuité.

#### Solution

Une limite réelle $L$ devrait satisfaire $L=L+e^{-L}$. Cela impose $e^{-L}=0$, impossible pour un réel.

### 2.2. Divergence

> [!INDICATION]
> Appliquer le théorème de la limite monotone.

#### Solution

Si la suite croissante était majorée elle aurait une limite finie, exclue en 2.1. Elle diverge donc vers $+\infty$.

### 3.1. Suite exponentiée

> [!INDICATION]
> La composition avec une exponentielle conserve l’ordre.

#### Solution

$v_n=e^{u_n}\ge1$ et la suite est strictement croissante. Elle tend aussi vers $+\infty$.

### 3.2. Encadrement de l’exponentielle

> [!INDICATION]
> Écrire l’accroissement de $e^x$ comme une intégrale entre 0 et $x$.

#### Solution

Pour $0\le x\le1$, $1\le e^t\le e$ quand $0\le t\le x$. En intégrant, $x\le e^x-1\le ex$, soit $1+x\le e^x\le1+ex$.

### 3.3. Accroissement de $v_n$

> [!INDICATION]
> Appliquer l’encadrement à $1/v_n$, qui est dans $]0,1]$.

#### Solution

$e^{1/v_n}\ge1+1/v_n$ et $v_{n+1}=v_ne^{1/v_n}$. Il en résulte $v_{n+1}-v_n\ge1$.

### 3.4. Minoration de $u_n$

> [!INDICATION]
> Sommer les accroissements et revenir au logarithme.

#### Solution

Comme $v_0=1$, $v_n\ge1+n$, donc $u_n=\ln v_n\ge\ln(n+1)$.

### 3.5. Majoration de $u_n$

> [!INDICATION]
> Reprendre la preuve avec l’autre extrémité de l’encadrement de 3.2.

#### Solution

$v_{n+1}\le v_n(1+e/v_n)=v_n+e$. Après sommation $v_n\le1+ne$ et donc $u_n\le\ln(1+ne)$.

### 3.6. Équivalent

> [!INDICATION]
> Diviser les deux bornes par le terme dominant pour $n>1$.

#### Solution

$\ln(n+1)/\ln n$ et $\ln(1+ne)/\ln n$ tendent tous deux vers 1. Par encadrement $u_n\sim\ln n$.

## Algèbre. Une famille de matrices

### 1.a. Équation scalaire

> [!INDICATION]
> Développer puis factoriser par le facteur commun.

#### Solution

$(x-1)(x+2)+2=x^2+x=x(x+1)$. Les solutions sont $0$ et $-1$.

### 1.b. Inversibilité

> [!INDICATION]
> Calculer le déterminant à l’aide de l’expression précédente.

#### Solution

$\det M_a=(a-1)(a+2)+2=a(a+1)$. La matrice est inversible exactement lorsque $a
otin\{-1,0\}$.

### 1.c. Valeurs propres

> [!INDICATION]
> Décaler le paramètre $a$ de la valeur propre cherchée.

#### Solution

$\det(M_a-\lambda I)=(a-\lambda)(a-\lambda+1)$. Les valeurs propres sont $a$ et $a+1$, distinctes pour tout réel $a$.

### 2. Sous-espaces propres

> [!INDICATION]
> Résoudre successivement les systèmes pour les deux valeurs.

#### Solution

$M_a-aI$ impose $x+y=0$, donc $E_a$ a pour base $(1,-1)$. $M_a-(a+1)I$ impose $2x+y=0$, donc $E_{a+1}$ a pour base $(1,-2)$.

### 3. Une base commune

> [!INDICATION]
> Mettre les deux vecteurs trouvés dans les colonnes d’une matrice.

#### Solution

$P=\begin{pmatrix}1&1\\-1&-2\end{pmatrix}$ a pour déterminant $-1$. Ses colonnes étant propres pour chaque $a$, on a $P^{-1}M_aP=\operatorname{diag}(a,a+1)$.

### 4. Commutation

> [!INDICATION]
> Utiliser la base qui diagonalise les deux matrices à la fois.

#### Solution

Dans la base de $P$, les matrices $M_a,M_b$ deviennent deux diagonales, qui commutent. En conjuguant par $P$ on trouve $M_aM_b=M_bM_a$.

### 5. Produit des matrices

> [!INDICATION]
> Multiplier les diagonales puis effectuer le changement de base inverse.

#### Solution

Posons $s=n!$ et $t=(n+1)!$. Alors $A_n=P\operatorname{diag}(s,t)P^{-1}$ avec $P^{-1}=\begin{pmatrix}2&1\\-1&-1\end{pmatrix}$. Les quatre coefficients demandés sont $a_n=2s-t$, $b_n=s-t$, $c_n=2(t-s)$ et $d_n=2t-s$.

### 6. Suite matricielle

> [!INDICATION]
> Remarquer que le vecteur initial est déjà colinéaire à l’un des vecteurs propres communs.

#### Solution

Le couple initial vaut $(-2,4)=-2(1,-2)$. Le passage du rang $k$ au suivant multiplie ce vecteur propre par $k+1$. Au rang $n$, le couple vaut donc $-2n!(1,-2)$ et $u_n=-2n!$ pour $n\ge1$.
