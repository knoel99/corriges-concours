# Centrale-Supélec PSI — Maths 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/87bfab99251fefbcd1d27e352be0a338e33d95a5#diff-b6fc29ed4fa6a6faaeba983589d5f2db46e0e030c62df0d03c6265842f25038c) |

On identifie une matrice colonne réelle de hauteur $n$ à un vecteur de $\mathbb R^n$. On note $\mathcal S=\mathcal V_{n,1}$ l'ensemble des colonnes de signes et $\mathcal R$ la loi uniforme sur $\{-1,1\}$.

## Partie I

**I.A – Quelques résultats préliminaires**

### Q1
#### Solution

La trace est une forme linéaire : c'est la somme des $n$ formes linéaires qui à une matrice associent chacun de ses coefficients diagonaux. De plus,
$$\begin{aligned}
\operatorname{tr}(AB)
&=\sum_{i=1}^n\sum_{j=1}^n a_{ij}b_{ji}\\
&=\sum_{j=1}^n(BA)_{jj}.
\end{aligned}$$
Ainsi $\boxed{\operatorname{tr}(AB)=\operatorname{tr}(BA)}$.

### Q2
#### Solution

Le calcul des coefficients diagonaux donne
$$\operatorname{tr}(A^\top B)=\sum_{i=1}^n\sum_{j=1}^n a_{ij}b_{ij}.$$
Cette expression est bilinéaire et symétrique. Pour $B=A$, c'est une somme de carrés réels, positive ou nulle, qui ne s'annule que si tous les $a_{ij}$ sont nuls. Il s'agit donc d'un **produit scalaire**.

### Q3
#### Solution

Si $A^\top A=0_n$, alors $\operatorname{tr}(A^\top A)=0$. Comme le produit scalaire de Q2 est défini positif, **$A=0_n$**.

**I.B – Quelques propriétés de $\mathcal N_n$**

### Q4
#### Solution

Soit $r\ge 1$ tel que $A^r=0_n$. La matrice $A$ n'est pas inversible, sans quoi $A^r$ le serait. Ainsi $0$ est valeur propre de $A$. Si $x\ne 0$ est un vecteur propre complexe associé à $\lambda$, alors $A^rx=\lambda^rx$. Le membre de gauche étant nul, on obtient $\lambda^r=0$. Par conséquent,
$$\boxed{\operatorname{Sp}_{\mathbb C}(A)=\{0\}}.$$

### Q5
#### Solution

D'après Q4, le polynôme caractéristique, unitaire et scindé sur $\mathbb C$, vaut $T^n$. La somme et le produit de ses racines comptées avec multiplicité donnent respectivement la trace et le déterminant. Donc
$$\boxed{(\operatorname{tr}(A),\det(A))=(0,0)}.$$

### Q6
#### Solution

Si $M^r=0_n$, alors $(M^2)^r$ est le produit de deux facteurs $M^r$, donc est nul. **$M^2$ est nilpotente.**

### Q7
#### Solution

Prenons $r,s\ge 1$ tels que $M^r=0_n$ et $N^s=0_n$. Par commutation, $(MN)^r=M^rN^r$, donc **$MN$ est nilpotente**.

Posons $h=r+s-1$. La commutation autorise la formule du binôme :
$$(M+N)^h=\sum_{\ell=0}^h\binom h\ell M^\ell N^{h-\ell}.$$
Si $\ell\ge r$, le facteur $M^\ell$ est nul ; sinon $h-\ell\ge s$ et le facteur $N^{h-\ell}$ est nul. Ainsi **$M+N$ est nilpotente**.

### Q8
#### Solution

On a
$$(M+N)^2-M^2-N^2=MN+NM.$$
Les trois carrés du membre de gauche sont nilpotents par Q6, donc de trace nulle par Q5. Par linéarité et par Q1, le membre de droite a pour trace $2\operatorname{tr}(MN)$. Ainsi $\boxed{\operatorname{tr}(MN)=0}$.

### Q9
#### Solution

L'implication directe résulte de Q5. Réciproquement, en dimension deux,
$$\chi_M(T)=T^2-\operatorname{tr}(M)T+\det(M).$$
Si la trace et le déterminant sont nuls, le théorème de Cayley-Hamilton donne $M^2=0_2$. **Les deux conditions sont donc nécessaires et suffisantes.**

### Q10
#### Solution

Par le théorème spectral, une matrice réelle symétrique est diagonalisable sur $\mathbb R$. Si elle est nilpotente, sa diagonale dans une base propre est nulle d'après Q4. **La matrice est donc nulle**, et la matrice nulle convient.

### Q11
#### Solution

La matrice $B=A^\top A$ est symétrique. Par antisymétrie de $A$, on a $B=-A^2$. Si $A^r=0_n$, alors $B^r=(-1)^rA^{2r}$ est nulle. Ainsi $B$ est symétrique réelle nilpotente ; Q10 donne **$A^\top A=0_n$**, puis Q3 donne **$A=0_n$**.

### Q12
#### Solution

Prenons $\boxed{D=\operatorname{diag}(1,-1,0,\ldots,0)}$ avec $n-2$ zéros. La somme des éléments diagonaux est nulle et leur produit aussi puisque $n\ge 3$. Cependant $1$ est valeur propre : par Q4, $D$ n'est pas nilpotente.

## Partie II — Matrices aléatoires à coefficients dans $\{-1,1\}$

**II.A – Quelques résultats algébriques**

### Q13
#### Solution

Pour chaque $i$,
$$\boxed{E_i=\tfrac12\bigl(V-(V-2E_i)\bigr)}.$$
Les deux colonnes $V$ et $V-2E_i$ appartiennent à $\mathcal S$. Ainsi $\operatorname{Vect}(\mathcal S)$ contient toute la base canonique, donc **coïncide avec $\mathcal M_{n,1}(\mathbb R)$**.

### Q14
#### Solution

Le premier préfixe $(C_1)$ est libre et le préfixe de longueur $n$ est lié. Soit $j$ la plus grande longueur d'un préfixe libre. On a $1\le j\le n-1$. Dans une relation non triviale entre les $j+1$ premières colonnes, le coefficient de $C_{j+1}$ ne peut être nul, par liberté des $j$ premières. Ainsi $C_{j+1}\in\operatorname{Vect}(C_1,\ldots,C_j)$.

Réciproquement, un indice satisfaisant les deux conditions termine un préfixe libre dont le prolongement est lié. Tous les préfixes plus longs sont alors liés : **cet indice est nécessairement $j$**.

### Q15
#### Solution

La matrice $B$ de colonnes $U_1,\ldots,U_d$ est de rang $d$. On peut donc en extraire $d$ lignes indépendantes, d'indices $i_1<\cdots<i_d$. Notons $B_I$ la matrice carrée inversible ainsi obtenue.

Chaque $x\in H$ s'écrit de manière unique $x=B\alpha$. La colonne de ses coordonnées d'indices $i_1,\ldots,i_d$ est $B_I\alpha$. Pour toute colonne $y\in\mathbb R^d$, l'unique antécédent est donc $BB_I^{-1}y$. **L'application est bijective.**

### Q16
#### Solution

Si $d=0$, l'intersection est vide. Sinon, Q15 fournit une projection sur $d$ coordonnées injective sur $\mathcal W$. Elle envoie $\mathcal W\cap\mathcal S$ dans $\{-1,1\}^d$, d'où
$$\boxed{\operatorname{card}(\mathcal W\cap\mathcal S)\le 2^d}.$$

**II.B – Une loi de probabilité**

### Q17
#### Solution

La variable $(X+1)/2$ vaut $0$ lorsque $X=-1$ et $1$ lorsque $X=1$, chaque cas ayant probabilité $1/2$. C'est une **loi de Bernoulli de paramètre $1/2$**.

### Q18
#### Solution

Les deux signes équiprobables se compensent dans l'espérance. Comme $X^2=1$, la formule de la variance donne
$$\boxed{(\mathbb E(X),\mathbb V(X))=(0,1)}.$$

### Q19
#### Solution

Le produit vaut $1$ si les deux signes sont égaux. Par indépendance, chacun des couples $(1,1)$ et $(-1,-1)$ a probabilité $1/4$. Le produit vaut donc $1$ avec probabilité $1/2$, et $-1$ avec la probabilité complémentaire $1/2$. Ainsi **$XY$ suit la loi $\mathcal R$**.

**II.C – Un premier procédé de génération de matrices aléatoires à coefficients dans $\{-1,1\}$**

### Q20
#### Solution

La trace $\tau_n$ est la somme des $n$ coefficients diagonaux, indépendants, chacun d'espérance nulle et de variance $1$. Par linéarité de l'espérance et additivité des variances de variables indépendantes,
$$\boxed{(\mathbb E(\tau_n),\mathbb V(\tau_n))=(0,n)}.$$

### Q21
#### Solution

Changer le signe de toute la première ligne préserve la loi de $M_n$, car les coefficients sont indépendants de loi $\mathcal R$. Cette opération change le signe du déterminant. Ainsi $\delta_n$ et $-\delta_n$ ont même loi et, leur support étant fini, même espérance. D'où $\boxed{\mathbb E(\delta_n)=0}$.

### Q22
#### Solution

Posons $s_n=\mathbb E(\delta_n^2)$, qui est la variance cherchée par Q21. On a $s_1=1$. Pour $n\ge 2$, notons $D_j$ le déterminant obtenu en supprimant la première ligne et la colonne $j$. Le développement suivant la première ligne donne
$$\delta_n=\sum_{j=1}^n(-1)^{1+j}m_{1j}D_j.$$
Pour $j\ne k$, le produit $m_{1j}m_{1k}$ dépend de la première ligne et $D_jD_k$ dépend des autres lignes. Le lemme des coalitions assure l'indépendance de ces deux produits, puisqu'ils sont fonctions de groupes disjoints de coefficients mutuellement indépendants. Les coefficients $m_{1j}$ et $m_{1k}$ étant eux-mêmes indépendants et centrés, il vient
$$\begin{aligned}
\mathbb E(m_{1j}m_{1k}D_jD_k)
&=\mathbb E(m_{1j}m_{1k})\,\mathbb E(D_jD_k)\\
&=0.
\end{aligned}$$
Pour les termes diagonaux, $m_{1j}^2=1$ et chaque $D_j$ a la loi de $\delta_{n-1}$. Le carré de la somme donne donc $s_n=ns_{n-1}$. Par récurrence,
$$\boxed{\mathbb V(\delta_n)=n!}.$$

### Q23
#### Solution

Écrivons $M_2=\begin{pmatrix}a&b\\c&d\end{pmatrix}$. La trace est nulle si et seulement si $d=-a$. Sous cette condition, le déterminant est nul si et seulement si $bc=-1$, soit $c=-b$.

Par Q9, la nilpotence est l'intersection des événements $\{ad=-1\}$ et $\{bc=-1\}$. Ils sont indépendants par le lemme des coalitions, car ils portent sur deux couples disjoints de signes indépendants. Chacun a probabilité $1/2$ d'après Q19. Par conséquent,
$$\boxed{\mathbb P(M_2\in\mathcal N_2)=\tfrac14}.$$

### Q24
#### Solution

Le déterminant est non nul si et seulement si $ad\ne bc$. Par Q19, les produits $ad$ et $bc$ sont des signes équiprobables. Ils sont indépendants par le lemme des coalitions, car ils portent sur deux groupes disjoints de coefficients indépendants. Ils diffèrent avec probabilité $1/2$. Ainsi
$$\boxed{\mathbb P(M_2\in\mathrm{GL}_2(\mathbb R))=\tfrac12}.$$

**II.D – Une généralisation**

**II.D.1)**

### Q25
#### Solution

Par indépendance, la probabilité demandée est le produit de $n$ facteurs égaux à $1/2$ :
$$\boxed{\mathbb P\left(\bigcap_{i=1}^n\{c_i=\varepsilon_i\}\right)=2^{-n}}.$$

### Q26
#### Solution

Pour chaque issue, $C$ et $C'$ sont non nulles. Elles sont liées exactement lorsque $C'=\lambda C$ pour un réel $\lambda$. Le rapport des premières coordonnées impose $\lambda=c'_1/c_1\in\{-1,1\}$. Inversement, chacune de ces deux proportionnalités donne une famille liée. **L'équivalence est établie pour chaque issue.**

### Q27
#### Solution

Les événements $\{C=v\}$ et $\{C'=w\}$ sont indépendants par le lemme des coalitions, car leurs indicatrices dépendent de groupes disjoints de signes indépendants. Ainsi, sachant $C=v$, la colonne $C'$ reste uniforme sur $\mathcal S$ par Q25. Les deux possibilités favorables de Q26 sont $v$ et $-v$, distinctes. La probabilité conditionnelle ne dépend pas de $v$, donc
$$\boxed{\mathbb P\bigl((C,C')\text{ est liée}\bigr)=2^{1-n}}.$$

**II.D.2)**

### Q28
#### Solution

La première colonne est toujours non nulle. Si la famille complète est libre, seul $R_n$ est réalisé ; sinon Q14 donne un unique $j<n$ pour lequel $R_j$ est réalisé. Les événements sont donc deux à deux disjoints et recouvrent $\Omega$.

Ils sont possibles : par Q13 on peut tirer une base de colonnes de signes, ou en tirer $j$ premiers vecteurs puis répéter le premier. Chaque prescription a une probabilité positive. Ainsi **$(R_1,\ldots,R_n)$ est un système complet d'événements**.

**II.D.3)**

### Q29
#### Solution

Notons $E_j=\{C_{j+1}\in\operatorname{Vect}(C_1,\ldots,C_j)\}$. La non-inversibilité de $M_n$ est la réunion disjointe des $R_j$ pour $j<n$, et $R_j\subset E_j$. Ainsi
$$\boxed{\mathbb P(M_n\notin\mathrm{GL}_n(\mathbb R))\le\sum_{j=1}^{n-1}\mathbb P(E_j)}.$$

### Q30
#### Solution

Pour $v=(v_1,\ldots,v_j)\in\mathcal S^j$, posons $F_v=\bigcap_{\ell=1}^j\{C_\ell=v_\ell\}$ et $H_v=\operatorname{Vect}(v_1,\ldots,v_j)$. Les $F_v$ forment une partition.

Sur $F_v$, l'événement $E_j$ revient à $\{C_{j+1}\in H_v\}$. Ce dernier est indépendant de $F_v$ par le lemme des coalitions, car leurs indicatrices dépendent de groupes disjoints de coefficients mutuellement indépendants. En sommant,
$$\boxed{\mathbb P(E_j)=\sum_{v\in\mathcal S^j}\mathbb P(C_{j+1}\in H_v)\,\mathbb P(F_v)}.$$

### Q31
#### Solution

Pour $v$ fixé, la colonne $C_{j+1}$ est uniforme sur $\mathcal S$. Comme $\dim H_v\le j$, Q16 donne
$$\begin{aligned}
\mathbb P(C_{j+1}\in H_v)
&=\frac{\operatorname{card}(H_v\cap\mathcal S)}{2^n}\\
&\le 2^{j-n}.
\end{aligned}$$
Les poids $\mathbb P(F_v)$ de Q30 ont pour somme $1$. Ainsi $\boxed{\mathbb P(E_j)\le 2^{j-n}}$.

### Q32
#### Solution

Par Q29 et Q31, on majore la probabilité de singularité par une somme géométrique de raison $2$.
$$\begin{aligned}
\mathbb P(M_n\notin\mathrm{GL}_n(\mathbb R))
&\le 2^{-n}\sum_{j=1}^{n-1}2^j\\
&=1-2^{1-n}.
\end{aligned}$$
En passant au complémentaire,
$$\boxed{\mathbb P(M_n\in\mathrm{GL}_n(\mathbb R))\ge\frac{1}{2^{n-1}}}.$$

## Partie III — Un autre procédé de construction de matrices aléatoires à coefficients dans $\{-1,1\}$

### Q33
#### Solution

```python
import numpy as np
import numpy.random as rd

def modifie_matrice(p, A):
    for i in range(A.shape[0]):
        for j in range(A.shape[1]):
            if A[i, j] == 1 and rd.binomial(1, p) == 1:
                A[i, j] = -1
```

Le tableau est **modifié en place** ; un tirage nouveau est effectué pour chaque coefficient encore égal à $1$.

### Q34
#### Solution

La somme minimale des éléments de `A` vaut `-A.size` et n'est atteinte que si tous les éléments valent $-1$.

```python
def nb_tours(p, n):
    A = np.ones((n, n), dtype=int)
    k = 0
    while A.sum() != -A.size:
        modifie_matrice(p, A)
        k += 1
    return k
```

À chaque test, `A` représente $A_k$. Le compteur renvoie donc le **premier rang d'atteinte** de la matrice voulue. Après $k$ étapes, la probabilité qu'il reste au moins un $1$ est majorée par $n^2(1-p)^k$, car chaque case est encore positive avec probabilité $(1-p)^k$. Cette borne tend vers zéro, donc la boucle termine avec probabilité $1$.

### Q35
#### Solution

Chaque appel à `nb_tours` repart de la matrice initiale. Pour obtenir la **moyenne empirique**, on divise la somme des durées par le nombre d'essais, qui doit être positif.

```python
def moyenne_tours(p, n, nbe):
    total = 0
    for _ in range(nbe):
        total += nb_tours(p, n)
    return total / nbe
```

## Partie IV — Vecteurs aléatoires unitaires

### Q36
#### Solution

Il existe au moins un couple d'indices distincts. Par Cauchy-Schwarz, la valeur absolue de chaque produit scalaire est au plus le produit des normes, soit $1$. L'ensemble considéré est non vide, majoré et contenu dans $[0,1]$. Il admet donc une borne supérieure réelle et $\boxed{0\le C(u)\le 1}$.

### Q37
#### Solution

Si $C(u)=0$, tous les produits scalaires entre indices distincts sont nuls. Toute sous-famille finie est orthonormale, donc libre, et possède au plus $n$ éléments. On ne peut donc choisir $n+1$ indices distincts. En particulier, **l'ensemble des vecteurs est fini, de cardinal au plus $n$**.

### Q38
#### Solution

Pour $k\ge 1$, le produit des facteurs pairs de $(2k)!$ est $2^kk!$, et les facteurs impairs sont au moins $1$. Ainsi $(2k)!\ge 2^kk!$, également vrai pour $k=0$. Par comparaison terme à terme de séries à termes positifs ou nuls,
$$\begin{aligned}
\operatorname{ch}(t)
&=\sum_{k=0}^\infty\frac{t^{2k}}{(2k)!}\\
&\le\sum_{k=0}^\infty\frac{(t^2/2)^k}{k!}\\
&=\exp(t^2/2).
\end{aligned}$$
**La majoration vaut pour tout réel $t$.**

### Q39
#### Solution

Posons $Z_i=X_iY_i$. Par Q19, ces variables suivent la loi $\mathcal R$. Or $\langle X\mid Y\rangle=n^{-1}\sum_i Z_i$. Pour tout réel $s$, l'espérance de $e^{sZ_i}$ vaut $(e^s+e^{-s})/2$.

Pour factoriser l'espérance du produit des exponentielles, on applique successivement le lemme des coalitions. À chaque étape, le dernier facteur et le produit des facteurs précédents dépendent de groupes disjoints de signes mutuellement indépendants. Avec $s=t/n$, on obtient
$$\boxed{\mathbb E\bigl(e^{t\langle X\mid Y\rangle}\bigr)=\bigl(\operatorname{ch}(t/n)\bigr)^n}.$$

### Q40
#### Solution

En appliquant Q38 en $t/n$ puis en élevant à la puissance $n$ dans Q39, on obtient
$$\boxed{\mathbb E\bigl(e^{t\langle X\mid Y\rangle}\bigr)\le\exp\left(\frac{t^2}{2n}\right)}.$$

### Q41
#### Solution

Pour $t>0$, l'événement $\{Z\ge\lambda\}$ s'écrit $\{e^{tZ}\ge e^{t\lambda}\}$. La variable $e^{tZ}$ est positive et d'espérance finie par hypothèse. L'inégalité de Markov au seuil $e^{t\lambda}>0$ donne
$$\begin{aligned}
\mathbb P(Z\ge\lambda)
&\le e^{-t\lambda}\mathbb E(e^{tZ})\\
&\le \exp\left(\frac{\sigma^2t^2}{2}-t\lambda\right).
\end{aligned}$$
À $t=0$, le majorant vaut $1$. **L'inégalité vaut donc pour tout $t\ge 0$.**

### Q42
#### Solution

Le trinôme $\sigma^2t^2/2-\lambda t$ atteint son minimum en $t=\lambda/\sigma^2>0$. Q41 donne alors $\mathbb P(Z\ge\lambda)\le \exp(-\lambda^2/(2\sigma^2))$. La même borne s'applique à $-Z$, puisque l'hypothèse sur l'espérance exponentielle vaut aussi en $-t$. La réunion des deux queues donne
$$\boxed{\mathbb P(|Z|\ge\lambda)\le 2\exp\left(-\frac{\lambda^2}{2\sigma^2}\right)}.$$

### Q43
#### Solution

Pour $Z=\langle X\mid Y\rangle$, Q40 vérifie l'hypothèse de Q42 avec $\sigma^2=1/n$. On prend $\lambda=\varepsilon$ si $\varepsilon>0$. Pour $\varepsilon=0$, la borne est triviale, car le membre de droite vaut $2$. Ainsi
$$\boxed{\mathbb P\bigl(|\langle X\mid Y\rangle|\ge\varepsilon\bigr)\le 2\exp(-n\varepsilon^2/2)}.$$

### Q44
#### Solution

Pour $i<j$, notons $B_{ij}=\{|\langle X^i\mid X^j\rangle|\ge\varepsilon\}$. Chaque paire de vecteurs est construite à partir de $2n$ signes indépendants, donc Q43 s'applique. Par majoration de la probabilité d'une réunion par la somme des probabilités, et puisqu'il y a $\binom N2$ paires,
$$\boxed{\mathbb P\left(\bigcup_{i<j}B_{ij}\right)\le N(N-1)\exp(-n\varepsilon^2/2)}.$$

### Q45
#### Solution

Pour $\varepsilon>0$, l'hypothèse donne $n\varepsilon^2/2\ge 2\ln N$, donc le facteur exponentiel de Q44 est au plus $N^{-2}$. Il vient
$$\mathbb P\left(\bigcup_{i<j}B_{ij}\right)\le\frac{N-1}{N}<1.$$
**La majoration est stricte**, même en cas d'égalité dans l'hypothèse sur $n$.

### Q46
#### Solution

Si $2\le N\le\exp(n\varepsilon^2/4)$, alors $\varepsilon>0$ et l'hypothèse de Q45 est vérifiée. L'événement complémentaire de la réunion de Q44 a une probabilité strictement positive ; choisissons-y une issue $\omega$. Les $u_i=X^i(\omega)$ sont unitaires, car chacune de leurs $n$ coordonnées a pour carré $1/n$. Pour chaque paire distincte, $|\langle u_i\mid u_j\rangle|<\varepsilon$. Le maximum sur les paires vérifie donc **$C(u)<\varepsilon$, en particulier $C(u)\le\varepsilon$**.

Pour $N=1$, on choisit n'importe quel vecteur unitaire : la condition sur les paires est vide. La définition de Q36 suppose au moins deux indices ; si l'on veut parler de cohérence pour un singleton, on la prolonge par $0$. Cela couvre $\varepsilon=0$, où seul $N=1$ est possible parmi les entiers strictement positifs. Si l'on inclut $N=0$, la même convention s'applique à la famille vide.
