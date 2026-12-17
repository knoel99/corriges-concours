# ENS MP-PC — Mathématiques-informatique 2002 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Autour des carrés latins », commune aux ENS de Paris et Lyon, dure quatre heures. La calculatrice est interdite. Les trois parties relient les opérations sur les matrices entières, les carrés latins et magiques, puis la construction d’hyper-rectangles latins.

On écrit $u\wedge v$ pour le pgcd. Les indices des lignes, des colonnes et des composantes commencent à zéro, et $\mathcal N_{\vec c}$ désigne la boîte entière définie par $0\le x_i<c_i$ pour tout $i$.

## Partie 1 — Quelques propriétés des matrices carrées entières

**Forme d’Hermite d’une matrice carrée entière**

### Q1.1

#### Solution

La multiplication à droite opère sur les colonnes. Si les indices sont distincts, $P_{i,j}$ échange les colonnes $i$ et $j$. La matrice $S_i$ oppose la colonne $i$.

La matrice $R_{i,j}$ retranche la colonne $i$ à la colonne $j$. Si $i=j$, $P_{i,i}$ est l’identité.

Les déterminants d’un échange et d’un changement de signe valent $-1$. Ceux de $R_{i,j}$ et de $P_{i,i}$ valent $1$. **Toutes ces matrices sont inversibles dans $\mathcal M_n(\mathbb Z)$.** Les échanges et les changements de signe sont leurs propres inverses.

Pour $R_{i,j}$, l’inverse ajoute la colonne $i$ à la colonne $j$.

$$R_{i,j}^{-1}=I+E_{i,j}$$

### Q1.2

#### Solution

La figure 1 commence par rendre non négatifs les coefficients de la première ligne. Si cette ligne est nulle, la boucle ne s’exécute pas. Sinon, une passe met en colonne $0$ un coefficient positif $m$, minimal parmi les indices de $C$. Pour chaque colonne $j\ge1$, on calcule le quotient euclidien $q$ de $A(0,j)$ par le pivot.

L’algorithme retranche alors $q$ fois la colonne de pivot à la colonne $j$. Les nouveaux coefficients hors colonne $0$ sont donc des restes compris entre $0$ et $m-1$.

À la fin d’une passe, $C$ recense les restes non nuls. Si $C$ est non vide, le prochain pivot est strictement inférieur à $m$. La suite des pivots étant une suite strictement décroissante d’entiers positifs, **l’algorithme termine**.

Chaque nouveau coefficient d’une ligne est une combinaison entière d’anciens coefficients, donc tout diviseur commun des anciens coefficients divise les nouveaux. L’opération inverse donne la réciproque. Le pgcd de chaque ligne est ainsi invariant. En notant $g$ le pgcd initial de la première ligne, **la première ligne finale est $(g,0,\ldots,0)$**, y compris lorsque $g=0$.

### Q1.3

#### Solution

Appliquons Q1.2 à la première ligne de $A$. Appliquons ensuite le même procédé au bloc obtenu en supprimant la première ligne et la première colonne. Les opérations correspondantes, faites sur les colonnes d’indices au moins $1$, conservent les zéros de la première ligne. Par récurrence sur la taille, on obtient une matrice $H$ triangulaire inférieure à diagonale positive ou nulle. Si $U$ est le produit des matrices des opérations, $H=AU$.

Ainsi **$A=HQ$ avec $Q=U^{-1}$ unimodulaire**.

Si $\det A\ne0$, tous les pivots diagonaux sont positifs. On traite les lignes dans l’ordre $i=1,\ldots,n-1$. Dans la ligne $i$, on calcule le quotient euclidien $q$ de $H(i,j)$ par le pivot pour chaque colonne précédente.

On retranche alors $q$ fois la colonne $i$ à la colonne $j$. La colonne $i$ s’annule au-dessus de son pivot, ce qui conserve les lignes déjà traitées. Le coefficient $H(i,j)$ devient son reste, et aucune diagonale n’est modifiée.

$$\boxed{H(i,j)\in[0,H(i,i)[}$$

### Q1.4

#### Solution

Si $A$ est unimodulaire, $\det H=1$ dans la décomposition de Q1.3. Les pivots, entiers strictement positifs de produit $1$, valent tous $1$. Les coefficients sous la diagonale sont alors nuls et $H=I$. Ainsi $A=Q$, produit d’inverses de matrices élémentaires.

Les inverses de $P_{i,j}$ et $S_i$ sont élémentaires, et

$$R_{i,j}^{-1}=S_iR_{i,j}S_i.$$

Si une matrice possède un inverse entier, le produit de leurs déterminants entiers vaut $1$, donc son déterminant vaut $\pm1$. Réciproquement, un produit de matrices élémentaires a un inverse entier par Q1.1. **Les matrices unimodulaires sont exactement les produits de matrices élémentaires et les inversibles de $\mathcal M_n(\mathbb Z)$.**

### Q1.5

#### Solution

Supposons $A=HQ=H'Q'$, avec les conditions de Q1.3. La matrice

$$T=QQ'^{-1}$$

est entière et unimodulaire. Comme $T=H^{-1}H'$, elle est triangulaire inférieure à diagonale strictement positive. La diagonale de $T$ vaut donc $1$ en chaque position, puisque son produit vaut $1$.

Supposons que les lignes d’indice inférieur à $i$ de $T$ soient celles de l’identité. Pour $j<i$, la relation $H'=HT$ donne

$$H'(i,j)-H(i,j)=H(i,i)T(i,j).$$

Les deux coefficients du membre de gauche sont dans $[0,H(i,i)[$. Leur différence, multiple de $H(i,i)$, est donc nulle. En partant de la ligne $0$, qui est déjà celle de l’identité, on obtient $T=I$. **Les matrices $H$ et $Q$ sont uniques.**

**Équations en nombres entiers et opérations « modulo »**

### Q1.6

#### Solution

Si $u,v\in\mathcal N_{\vec c}$ ont la même image, $x=u-v$ vérifie

$$Ax\bmod\vec a=\vec 0.$$

Chacune de ses composantes vérifie $-c_i<x_i<c_i$, et $x\ne\vec 0$ si $u\ne v$. Réciproquement, tout vecteur dans ces bornes s’écrit $u-v$ en prenant $u_i=\max(x_i,0)$ et $v_i=\max(-x_i,0)$.

Ces deux vecteurs appartiennent à $\mathcal N_{\vec c}$ et ont la même image lorsque $Ax\bmod\vec a=\vec 0$. **L’injectivité équivaut à l’absence de solution non nulle dans la boîte des différences.**

### Q1.7

#### Solution

Avec $D=\operatorname{diag}(\vec a)$, le noyau de la réduction modulo $\vec a$ est $A^{-1}D\mathbb Z^n$. Écrivons $A^{-1}D=HQ$ sous forme d’Hermite. Comme $Q$ permute bijectivement les vecteurs entiers, le noyau est $H\mathbb Z^n$.

Soit $x=Hz$ vérifiant les bornes de Q1.6, avec $z$ entier. Si $z$ est non nul, soit $i$ son premier indice non nul. La triangularité donne $x_i=c_i z_i$, ce qui contredit $|x_i|<c_i$. La restriction est donc injective. D’autre part,

$$\prod_{i=0}^{n-1}c_i=|\det(A^{-1}D)|,$$

$$|\det(A^{-1}D)|=\prod_{i=0}^{n-1}a_i.$$

Les deux boîtes ont la même cardinalité. **La restriction est bijective.**

### Q1.8

#### Solution

Si $a=1$, la restriction relie deux singletons et $\det(A)\wedge1=1$. De plus, $B=0$ et $C=-I$ vérifient l’égalité demandée. Supposons donc $a\ge2$ et $\det(A)\wedge a=1$.

Alors $A$ est non singulière. Dans $A=HQ$, le produit des pivots de $H$ vaut $|\det A|$. Chacun est donc premier à $a$.

Si $Ax\equiv0\pmod a$, posons $y=Qx$. La première ligne de $Hy\equiv0\pmod a$ donne $y_0\equiv0\pmod a$. À chaque ligne suivante les termes précédents sont nuls modulo $a$, et le pivot est inversible modulo $a$.

On obtient $y\equiv0\pmod a$, puis $x\equiv0\pmod a$ puisque $Q^{-1}$ est entière. Q1.6 donne l’injectivité.

Réciproquement, la surjectivité de $A_{\vec a}$ permet de choisir, pour chaque vecteur de la base canonique, un antécédent entier modulo $a$. En les plaçant en colonnes d’une matrice $B$, on obtient une matrice entière $C$ telle que

$$AB=I+aC.$$

La réduction modulo $a$ est compatible avec le calcul du déterminant, d’où

$$\det(A)\det(B)\equiv1\pmod a.$$

Ainsi $\det(A)\wedge a=1$. On peut réduire tout vecteur entier modulo $a$ avant d’appliquer la matrice. La surjectivité sur $\mathbb Z^n$ équivaut donc à celle de la restriction à $\mathcal N_{\vec a}$. Sur cette boîte finie, injectivité et surjectivité sont équivalentes. **La restriction est bijective si et seulement si $\det(A)\wedge a=1$.**

## Partie 2 — Quelques propriétés des carrés latins

**Carrés latins et groupes**

### Q2.1

#### Solution

Sur $\mathcal N_3$, la loi $x\star y=(x-y)\bmod 3$ a une table latine, car fixer l’un des arguments donne une permutation. Son seul neutre à droite est $0$, qui échoue à gauche puisque $0\star1=2$.

Dans un carré latin quelconque, on permute les colonnes pour ordonner la première ligne, puis les lignes autres que la première pour ordonner la première colonne. Le carré obtenu, dit réduit, a $0$ pour neutre. Ces permutations sont uniques si l’on impose de garder la ligne $0$ à sa place. Inversement, pour chaque carré réduit, il y a $n!$ ordres de colonnes et $(n-1)!$ ordres des autres lignes, tous distincts puisque la première ligne retrouve la permutation des colonnes et la première colonne celle des lignes.

En tailles $1$ et $2$, il n’existe qu’un carré réduit. En taille 3, le coefficient $(1,1)$ ne peut valoir ni 1 ni 0. Le 1 figure déjà dans la ligne et la colonne. Un 0 forcerait un 2 en case $(1,2)$, qui répéterait le symbole en haut de la colonne. Le coefficient $(1,1)$ vaut donc $2$, et le reste est imposé. **En tailles 1, 2 et 3, il y a une classe à chaque taille, et respectivement 1, 2 et 12 carrés latins.**

### Q2.2

#### Solution

Pour chaque entier $n\ge1$, on prend la table d’addition modulo $n$.

$$\boxed{A(i,j)=(i+j)\bmod n}$$

Chaque ligne et chaque colonne est obtenue par translation de l’ensemble des résidus modulo $n$, donc contient exactement une fois chaque symbole.

### Q2.3

#### Solution

Le développement de $(x\star y)\star z=x\star(y\star z)$, suivi de l’application de $f^{-1}$, donne

$$g(f(g(x)\mathbin{\bullet}h(y)))\mathbin{\bullet}h(z)=g(x)\mathbin{\bullet}h(f(g(y)\mathbin{\bullet}h(z))).$$

Soit $e$ le neutre de $G$. En choisissant les arguments extrêmes de façon que $g(x)=e$ et $h(z)=e$, on obtient

$$\boxed{hfg=gfh}.$$

Notons $k$ cette bijection. Dans l’identité issue de l’associativité, prendre seulement $g(x)=e$ donne, pour tous $y,z$,

$$h(y\star z)=k(y)\mathbin{\bullet}h(z).$$

Avec $z_0=h^{-1}(e)$, on a $k(y)=h(y\star z_0)$. Par associativité de $\star$, $k(x\star y)=h(x\star(y\star z_0))$. Appliquer l’identité précédente à ce dernier terme donne

$$\boxed{k(x\star y)=k(x)\mathbin{\bullet}k(y)}.$$

Ainsi $k$ est un isomorphisme.

### Q2.4

#### Solution

Dans un carré réduit de taille $4$, la ligne $0$ est $0123$. Les seuls choix de ligne 1 compatibles avec la ligne 0 et la colonne 0 sont 1032, 1230 et 1302. En imposant ensuite le premier symbole de la ligne $2$ et les symboles manquants dans ses colonnes, on obtient les complétions suivantes. La ligne $3$ est forcée par les colonnes.

| Ligne 1 | Ligne 2 | Ligne 3 |
|---|---|---|
| $1032$ | $2301$ | $3210$ |
| $1032$ | $2310$ | $3201$ |
| $1230$ | $2301$ | $3012$ |
| $1302$ | $2031$ | $3210$ |

La troisième table est celle du groupe cyclique d’ordre $4$. La deuxième et la quatrième s’en déduisent en renommant simultanément lignes, colonnes et symboles par les transpositions $(1\,2)$ et $(2\,3)$, respectivement. La première est la table de $(\mathbb Z/2\mathbb Z)^2$, en codant les éléments par leur écriture binaire. Les deux groupes diffèrent par le nombre d’éléments dont le carré est le neutre. Par Q2.3, une équivalence entre leurs tables donnerait un isomorphisme. **La première et la troisième table représentent donc les deux classes.**

Les carrés réduits de tailles $1$, $2$ et $3$ sont cycliques. En taille $5$, considérons

$$L=\begin{pmatrix}0&1&2&3&4\\1&0&3&4&2\\2&3&4&0&1\\3&4&1&2&0\\4&2&0&1&3\end{pmatrix}.$$

Les lignes et colonnes sont des permutations et $0$ est neutre. Or

$$(1\star1)\star2=2,$$

$$1\star(1\star2)=4.$$

Si cette table était équivalente à celle d’un groupe, Q2.3 donnerait un isomorphisme, qui imposerait l’associativité. **La taille minimale cherchée vaut $5$.**

**Carrés eulériens et carrés magiques**

### Q2.5

#### Solution

Fixons une valeur $j$ de $B$. Dans la ligne $i$, le symbole apparaît en une unique colonne $\sigma_j(i)$. Chaque colonne la contient une seule fois, donc $\sigma_j$ est une permutation.

Les couples $(A(i,k),B(i,k))$ sont distincts si et seulement si, pour chaque $j$, les couples dont la seconde composante est $j$ se distinguent par leur première composante. **C’est exactement le critère demandé sur les $A(i,\sigma_j(i))$.**

Prenons $A(i,k)=(i+k)\bmod 2p$. Si les valeurs $A(i,\sigma_j(i))$ étaient distinctes, leur somme serait celle de tous les résidus. Cette somme est congrue à $p$ modulo $2p$, puisque $\sum_{i=0}^{2p-1}i=p(2p-1)$. D’autre part, comme $\sigma_j$ est une permutation,

$$\sum_i(i+\sigma_j(i))=2\sum_i i.$$

Cette somme vaut $0$ modulo $2p$, d’où une contradiction. Un changement de noms transporte un éventuel orthogonal, car permuter les lignes ou les colonnes dans les deux carrés et renommer les symboles conserve la distinction des couples. **La table d’un groupe cyclique d’ordre pair n’a pas d’orthogonal.**

### Q2.6

#### Solution

Pour un carré eulérien diagonal $(A,B)$, formons

$$\boxed{M(i,j)=nA(i,j)+B(i,j)}.$$

La division euclidienne par $n$ restitue les deux chiffres $A(i,j)$ et $B(i,j)$. Les $n^2$ coefficients sont donc distincts et appartiennent à $\mathcal N_{n^2}$.

Sur chaque ligne, colonne ou diagonale, chacune des composantes $A$ et $B$ parcourt $\mathcal N_n$. Toutes les sommes demandées coïncident, avec

$$\boxed{k=\frac{n(n^2-1)}2}.$$

### Q2.7

#### Solution

| Taille | Eulérien | Eulérien diagonal | Magique |
|---|---|---|---|
| 1 | Oui | Oui | Oui |
| 2 | Non | Non | Non |
| 3 | Oui | Non | Oui |
| 4 | Oui | Oui | Oui |

En taille $1$, prendre $A=B=(0)$ et $M=(0)$.

En taille $2$, Q2.1 et Q2.5 excluent un carré eulérien, puisque le carré réduit est cyclique et que l’existence d’un orthogonal se conserve par équivalence. La première ligne et la diagonale principale ont le coefficient supérieur gauche en commun. L’égalité de leurs sommes impose que les coefficients supérieur droit et inférieur droit soient égaux, ce qui est interdit dans un carré magique.

En taille $3$, prendre $A(i,j)=(i+j)\bmod 3$ et $B(i,j)=(i+2j)\bmod 3$. Les deux carrés sont latins. La différence $B(i,j)-A(i,j)$ donne $j$ modulo 3.

On retrouve ensuite $i$ à partir de $A(i,j)$. Ils sont donc orthogonaux. Si un carré latin de taille $3$ était diagonal, ses deux diagonales, qui partagent le centre, auraient le même ensemble de deux symboles aux coins. En notant les coins supérieurs $a,b$ et les coins inférieurs $d,e$, on aurait $\{a,e\}=\{b,d\}$.

Comme $a\ne b$, il faudrait $a=d$, ce qui est impossible dans la première colonne. En revanche,

$$M_3=\begin{pmatrix}7&0&5\\2&4&6\\3&8&1\end{pmatrix}$$

est magique, de somme $12$.

En taille $4$, un carré eulérien diagonal et le carré magique qu’il donne par Q2.6 sont

$$A=\begin{pmatrix}0&2&3&1\\1&3&2&0\\2&0&1&3\\3&1&0&2\end{pmatrix},$$

$$B=\begin{pmatrix}0&3&1&2\\1&2&0&3\\2&1&3&0\\3&0&2&1\end{pmatrix},$$

$$M_4=\begin{pmatrix}0&11&13&6\\5&14&8&3\\10&1&7&12\\15&4&2&9\end{pmatrix}.$$

Pour vérifier l’orthogonalité, identifions les symboles à $(\mathbb Z/2\mathbb Z)^2$ par leurs bits. Soit $T$ la permutation qui fixe 0 et fait le cycle des symboles 1, 2, 3 dans cet ordre. Les deux tables sont données par $i+T(j)$ et $i+T^2(j)$ en addition binaire. Pour $j$ non nul, ses deux images par le cycle et son carré sont les deux autres symboles non nuls. Leur somme vaut donc $j$.

Ainsi $A(i,j)+B(i,j)=j$ en addition binaire, ce qui permet de retrouver aussi $i$. La lecture des lignes, colonnes et diagonales des deux tables confirme la propriété latine diagonale. La somme magique de $M_4$ vaut $30$.

### Q2.8

#### Solution

Sur une ligne de $A(i,j)=(ai+bj)\bmod n$, on a une translation de la multiplication par $b$ modulo $n$. Sur une colonne, le coefficient multiplicateur est $a$. **La condition pour être latin est $a\wedge n=b\wedge n=1$.**

La diagonale a pour coefficient multiplicateur $a+b$. L’anti-diagonale s’obtient en remplaçant $j$ par $n-1-i$, ce qui donne le multiplicateur $a-b$ et une constante. **Pour être latin diagonal, il faut et il suffit de plus que $(a+b)\wedge n=(a-b)\wedge n=1$.**

Pour deux carrés latins de coefficients $(a,b)$ et $(c,d)$, l’application qui associe à $(i,j)$ le couple des symboles est celle de la matrice

$$U=\begin{pmatrix}a&b\\c&d\end{pmatrix}$$

modulo $n$. L’orthogonalité équivaut à sa bijectivité sur $\mathcal N_n^2$, donc par Q1.8 à

$$\boxed{(ad-bc)\wedge n=1}.$$

### Q2.9

#### Solution

Prenons $A(i,j)=(i+2j)\bmod n$ et $B(i,j)=(2i+j)\bmod n$. Les multiplicateurs dans les lignes, colonnes et diagonales sont, au signe près, $1$, $2$ ou $3$. Le déterminant de la matrice des deux formes linéaires vaut $-3$.

Si $n$ n’est multiple ni de $2$ ni de $3$, Q2.8 donne un carré eulérien diagonal et Q2.6 fournit le carré magique.

Pour $n=5$, la construction donne le carré suivant, **de somme magique $60$**.

$$M_5=\begin{pmatrix}0&11&22&8&19\\7&18&4&10&21\\14&20&6&17&3\\16&2&13&24&5\\23&9&15&1&12\end{pmatrix}.$$

## Partie 3 — Hyper-rectangles latins

**Étude des tailles compatibles élémentaires**

### Q3.1

#### Solution

Il faut $0\le c\le d$ et $cm\le n\le dm$. Ces conditions suffisent. On remplit $c$ boîtes. On distribue ensuite les $n-cm$ boules restantes dans les $d-c$ autres boîtes, dont la capacité totale vaut $(d-c)m$.

Dans la figure 2, la procédure $P(n,m,c,d)$ fixe l’occupation de la boîte d’indice $d-1$. Pour $d=1$, la seule occupation possible est $n$, que la procédure écrit dans le tableau.

S’il y a plusieurs boîtes et si la dernière contient $i<m$ boules, les autres doivent accueillir $n-i$ boules et compter au moins $c$ boîtes pleines. Les choix possibles sont exactement

$$i\in[\max(0,n-m(d-1)),\,\min(m-1,n-cm)].$$

En particulier, si $c=d$, cet intervalle est vide. Si la dernière boîte est pleine, il faut $n\ge m$. Les nouvelles données sont $n-m$ boules et au moins $\max(0,c-1)$ boîtes pleines.

Elles satisfont les conditions de faisabilité pour $d-1$ boîtes, puisque $n\le dm$ et $n\ge cm$. Ce sont précisément les deux branches du code. **La procédure visite chaque répartition admissible une fois**, par récurrence sur $d$. Chaque répartition est présente dans le tableau à une feuille. Le code imprimé ne contient aucune instruction d’émission.

### Q3.2

#### Solution

Fixons un facteur premier $\alpha$ de $p$ d’occurrence $r$. Posons $e_i=v_\alpha(c_i)$ et $s=\sum_i e_i$. Soit $m=\max_i e_i$.

L’occurrence de $\alpha$ dans le produit sans $c_i$ est $s-e_i$. Les conditions de compatibilité pour ce premier équivalent donc à

$$\boxed{s-m\ge r}.$$

Si $s>r+m$, diviser par $\alpha$ une composante d’exposant positif réduit chacune de ces occurrences d’au plus $1$. La compatibilité est préservée. Si le maximum $m$ est atteint une seule fois, diminuer de $1$ cet exposant diminue à la fois la somme et le maximum de $1$. La compatibilité est également préservée. Les autres premiers sont inchangés dans les deux cas.

**Pour une taille élémentaire, $s=r+m$ et au moins deux composantes ont l’occurrence $m$.**

Une taille élémentaire ne contient aucun premier étranger à $p$, puisqu’on pourrait retirer ce facteur. Réciproquement, si pour chaque premier de $p$ les deux conditions précédentes sont remplies, toute diminution d’un exposant positif laisse au moins une autre composante d’occurrence maximale. Le produit qui exclut cette composante perd alors une unité d’occurrence et cesse d’être divisible par $p$. Comme la compatibilité se conserve quand on augmente les tailles par des multiples, exclure ces divisions par un seul premier suffit à établir l’élémentarité.

### Q3.3

#### Solution

Pour $p=\alpha^r$, à maximum $m$ fixé, les exposants forment exactement les répartitions obtenues par $P(r+m,m,2,d)$, avec émission de la boîte à chaque feuille. En effet, ils ont pour somme $r+m$, sont au plus $m$ et atteignent $m$ au moins deux fois.

Le domaine de $m$ s’obtient par $2m\le r+m\le dm$.

$$m\in\left[\left\lceil\frac{r}{d-1}\right\rceil,r\right]$$

Voici une transcription en Python de $P$ avec l’émission ajoutée. La fonction `tailles_primaires` reçoit un premier `alpha`, une occurrence `r` strictement positive et la dimension `d` au moins égale à $2$.

```python
def tailles_primaires(alpha, r, d):
    boite = [0] * d

    def P(n, m, c, nombre_boites):
        indice = nombre_boites - 1
        if nombre_boites == 1:
            boite[0] = n
            yield tuple(alpha ** exposant for exposant in boite)
            return

        debut = max(0, n - m * indice)
        fin = min(m - 1, n - c * m)
        for occupation in range(debut, fin + 1):
            boite[indice] = occupation
            yield from P(n - occupation, m, c, indice)

        if n >= m:
            boite[indice] = m
            yield from P(n - m, m, max(0, c - 1), indice)

    premier_maximum = (r + d - 2) // (d - 1)
    for maximum in range(premier_maximum, r + 1):
        yield from P(r + maximum, maximum, 2, d)
```

Pour un entier quelconque $p$, on le factorise, on choisit une taille primaire pour chaque puissance première de la factorisation et on multiplie les tailles choisies composante par composante. **Ce procédé énumère exactement les tailles élémentaires**, par le critère de Q3.2 et l’unicité des exposants premiers. Pour $p=1$, il donne le seul $d$-uplet $(1,\ldots,1)$.

**Une construction particulière d’hyper-rectangles latins de la forme $A_{\vec a}$**

### Q3.4

#### Solution

Fixons l’indice de tranche $i$ et notons $A_i$ la colonne correspondante de $A$. Quand $x_i=k$, les coordonnées restantes parcourent $\mathcal N_{\vec b}$, et

$$A_{\vec a}(x)=(By+kA_i)\bmod\vec a,$$

où $y$ désigne le vecteur de ces coordonnées. L’ajout de $kA_i$ modulo $\vec a$ permute la boîte d’arrivée.

**Pour une coordonnée fixée, la multi-bijectivité de la tranche $k=0$ équivaut à celle de toutes les tranches parallèles.** Pour $k=0$, l’application est précisément $B_{\vec a}$ sur $\mathcal N_{\vec b}$. On obtient les trois équivalences.

### Q3.5

#### Solution

Si chaque tranche est bijective vers un ensemble de cardinal $p$, alors, pour tout $i$,

$$\prod_{j\ne i}c_j=p.$$

En multipliant par $c_i$, on voit que $pc_i$ est indépendant de $i$. Ainsi tous les côtés valent le même entier $q$, et **$p=q^{d-1}$**.

Réciproquement, prenons comme ensemble d’arrivée $\mathcal N_q^{d-1}$ et définissons les sorties de la matrice bidiagonale par

$$y_j=(x_j+x_{j+1})\bmod q$$

pour $0\le j\le d-2$. Sur la tranche $x_i=k$, une sortie donnée détermine les coordonnées à gauche de $i$ par soustractions en remontant depuis $k$. Elle détermine ceux à droite par soustractions en descendant. À chaque étape, on prend l’unique résidu dans $\mathcal N_q$. **Chaque tranche est bijective** et la construction donne l’hyper-cube voulu.

### Q3.6

#### Solution

Pour un vecteur ou une matrice, la notation soulignée renvoie ici aux données de dimension inférieure de l’énoncé. Écrivons $x=(\underline x,x_{d-1})$. Les $d-2$ premières sorties de $A_{\vec a}(x)$ proviennent de $\underline A_{\underline{\vec a}}(\underline x)$. La dernière sortie vaut

$$(z\cdot\underline x+x_{d-1})\bmod a_{d-2}.$$

Sur une tranche $x_i=0$ avec $i<d-1$, chaque valeur des premières sorties a le même nombre d’antécédents $\underline x$, par hypothèse. Pour chacun de ces antécédents, faire varier $x_{d-1}$ ajoute chaque résidu modulo $a_{d-2}$ exactement $c_{d-1}/a_{d-2}$ fois. La tranche est donc multi-bijective.

Celle d’indice $d-1$ est multi-bijective pour $x_{d-1}=0$ par hypothèse. **Q3.4 donne l’hyper-rectangle latin.**

### Q3.7

#### Solution

Posons $g=u\wedge v$. Extrayons le facteur $g$ du pgcd de $u$ et $vw$. Comme $u/g$ est premier à $v/g$, on trouve

$$\boxed{u\wedge(vw)=g\bigl((u/g)\wedge w\bigr)}.$$

Pour $1\le k\le d$, posons

$$G_k=p\wedge\prod_{j=k}^{d-1}c_j.$$

La compatibilité donne $G_1=p$ en omettant $c_0$, et $G_d=1$. La formule précédente donne

$$a_i=\frac{G_{i+1}}{G_{i+2}},$$

$$\frac{G_{i+1}}{G_{i+2}}=(p/G_{i+2})\wedge c_{i+1}.$$

Les $a_i$ sont donc des entiers strictement positifs qui divisent chacun $c_{i+1}$. Par télescopage, leur produit vaut $p$. On a ainsi les propriétés (1), (2) et (3).

Écrivons $g=p\wedge c_{d-1}$. Pour $k\le d-1$, la même identité donne

$$\frac{G_k}{g}=(p/g)\wedge\prod_{j=k}^{d-2}c_j.$$

Le rapport de deux termes consécutifs reproduit $a_i$ pour $i\le d-3$. C’est la propriété (4).

Pour (5), fixons $i\le d-2$ et notons $P_i$ le produit des composantes du préfixe sauf celle d’indice $i$. La compatibilité de $\vec c$ signifie en particulier que $p$ divise $P_i c_{d-1}$.

Après simplification par le pgcd $g$, le lemme de Gauss donne la divisibilité de $P_i$ par $p/g$. Ainsi $\underline{\vec c}$ est compatible avec $p/g$.

Enfin, omettons $c_{i+1}$ dans la condition de compatibilité. Le même argument montre que $\prod_{j=0}^ic_j$ est divisible par $p/G_{i+2}$. Ce dernier quotient vaut $\prod_{j=0}^ia_j$ par télescopage. **Les cinq propriétés sont établies.**

### Q3.8

#### Solution

La récurrence imprimée s’applique avec $v_{d-2}>0$ et tous les $s_i>0$, le cas utilisé ensuite. Si $C$ est inversible avec d’autres signes, on initialise avec $|v_{d-2}|$. La formule des pivots utilise alors $|s_i|$.

Si $v_{d-2}=0$ ou si un $s_i=0$, le déterminant est nul et la forme d’Hermite de Q1.5 ne s’applique pas.

En taille $2$, le premier pivot est $v_0\wedge v_1$ par Q1.2. Le second est $|s_0v_1|/(v_0\wedge v_1)$, puisque le produit des pivots vaut la valeur absolue du déterminant.

Dans le cas général, commençons à droite avec $r_{d-2}=|v_{d-2}|$, en changeant au besoin le signe de la dernière colonne. Au rang $i$ en descendant, on traite les colonnes $i$ et $i+1$. En première ligne, leurs coefficients sont $v_i$ et $r_{i+1}$.

Choisissons $x,y$ par Bézout avec $xv_i+yr_{i+1}=r_i$, où $r_i=v_i\wedge r_{i+1}$. Multiplions à droite ces deux colonnes par

$$U=\begin{pmatrix}x&r_{i+1}/r_i\\y&-v_i/r_i\end{pmatrix}.$$

Son déterminant vaut $-1$. La paire en ligne $0$ devient $(r_i,0)$. Avant l’opération, la colonne $i+1$ est une combinaison des colonnes initiales d’indices au moins $i+1$.

La paire en ligne $i+1$ est donc $(s_i,0)$. Les deux colonnes s’annulent aux lignes 1 à $i$. Le pivot de la nouvelle colonne $i+1$ vaut $s_i r_{i+1}/r_i$. Après toutes les étapes, on a un triangulaire inférieur. On rend ses pivots positifs, puis on réduit les coefficients sous la diagonale comme en Q1.3. Cette dernière opération conserve les pivots. **La diagonale est donnée par**

$$\boxed{h_{i+1}=\frac{|s_i|r_{i+1}}{r_i}}$$

pour $0\le i\le d-3$, avec

$$\boxed{h_0=r_0}.$$

### Q3.9

#### Solution

Fixons un indice de la récurrence et écrivons $R=r_{i+1}$, $g=R\wedge c_{i+1}$ et $t=R\wedge a_i$. Par Q3.7 (3), $a_i$ divise $c_{i+1}$, donc $a_i\wedge g=t$.

Comme $w_i=R/g$, on obtient

$$\boxed{r_i=\frac{Rt}{g}}.$$

Alors

$$h_{i+1}=\frac{g a_i}{t}.$$

C’est le ppcm de $g$ et $a_i$. Ces entiers divisent tous deux $c_{i+1}$, donc **$h_{i+1}$ divise $c_{i+1}$**.

Notons $F_i=\prod_{j=0}^ia_j$ et $C_i=\prod_{j=0}^ic_j$, avec $F_{-1}=1$. Au rang initial, le produit $r_iF_{i-1}$ vaut $F_i$, qui divise $C_i$ par Q3.7 (5).

Supposons maintenant que $r_{i+1}F_i$ divise $C_{i+1}$. Puisque $F_i$ divise $C_i$ par la même propriété (5), on a

$$r_{i+1}\mid (C_i/F_i)c_{i+1}.$$

Après simplification par $\gcd(r_{i+1},c_{i+1})$, le lemme de Gauss donne $w_i\mid C_i/F_i$. Or $r_i$ divise $a_iw_i$. Ainsi

$$\boxed{r_iF_{i-1}\mid C_i}.$$

Au rang $0$, **$r_0$ divise $c_0$**.

### Q3.10

#### Solution

On choisit $\vec a$ par la formule (1) de l’énoncé. Construisons $A$ par récurrence sur $d$ avec la propriété supplémentaire que supprimer sa première colonne laisse un bloc triangulaire inférieur à diagonale $1$.

En dimension $2$, on a $a_0=p$ et $p$ divise chacun des côtés. On prend la ligne $(1,1)$. Dans chaque tranche, la coordonnée libre parcourt un nombre entier de périodes modulo $p$, ce qui établit le résultat et la propriété du bloc.

Pour $d\ge3$, Q3.7 (4) et (5) permet d’appliquer la construction à $\underline{\vec c}$ et $p/(p\wedge c_{d-1})$. On obtient $\underline A=(u\mid T)$ et le modulo associé est $\underline{\vec a}$. Le bloc $T$ est triangulaire inférieur à diagonale 1.

Calculons la ligne $w$ par Q3.9. On pose

$$\boxed{A=\begin{pmatrix}u&T&0\\1-wu&-wT&1\end{pmatrix}}.$$

Le bloc sans première colonne est triangulaire inférieur à diagonale $1$, comme requis. Notons $B$ la matrice obtenue en retirant la dernière colonne, et $D=\operatorname{diag}(\vec a)$. Posons

$$L=\begin{pmatrix}1&0\\u&T\end{pmatrix},$$

$$M=\begin{pmatrix}w&1\\I&0\end{pmatrix}.$$

On a $MB=L$, par multiplication des blocs. La matrice $M$ permute les coordonnées en envoyant la dernière en tête, puis ajoute une combinaison des autres à la première. Elle est donc unimodulaire, comme $L$ et $B$. Il vient

$$B^{-1}D=L^{-1}MD.$$

La matrice $MD$ a la forme de Q3.8. Ses premiers coefficients de ligne $0$ sont $v_i=w_i a_i$, et le dernier est $v_{d-2}=a_{d-2}$. Dans le bloc diagonal, on a $s_i=a_i$.

Si $MD=HQ$ est sa décomposition d’Hermite, $L^{-1}H$ est triangulaire inférieure avec la même diagonale que $H$. Les réductions de Q1.3 et l’unicité de Q1.5 montrent donc que $B^{-1}D$ a les mêmes pivots $h_i$ que $MD$. Le même argument vaut pour toute multiplication à gauche par une matrice unimodulaire triangulaire inférieure, après avoir rétabli les signes positifs sur la diagonale par changements de signe de colonnes.

Par Q3.9, $h_0=r_0$ divise $c_0$. Chacun des pivots suivants $h_i$ divise le côté correspondant $c_i$.

Q1.7 donne une bijection de $\mathcal N_{\vec h}$ vers $\mathcal N_{\vec a}$ par $B_{\vec a}$. Pavons $\mathcal N_{\underline{\vec c}}$ par des translatés de $\mathcal N_{\vec h}$. Sur chaque pavé, la translation des entrées ajoute une constante modulo $\vec a$ aux sorties. Chaque pavé donne ainsi exactement un antécédent par valeur d’arrivée.

En particulier, $A_{\vec a}$ est multi-bijective sur la tranche $x_{d-1}=0$. Enfin $a_{d-2}$ divise $c_{d-1}$ par Q3.7 (3). **Q3.6 achève la récurrence.**

Le programme de la dernière page effectue cette construction ligne par ligne. La ligne d’indice $i$ part de $e_0+e_{i+1}$. On en retranche $w_j$ fois chacune des lignes précédentes, pour $j$ décroissant. Leurs coefficients sont tous nuls au-delà de la colonne $i$, ce qui justifie la borne de la boucle interne.

## Bilan

Les opérations entières réversibles donnent une forme triangulaire qui contrôle les congruences sur une boîte. Elles permettent de découper chaque tranche de l’hyper-rectangle en pavés où l’application modulo est bijective. La construction finale établit que la condition de compatibilité des côtés suffit, en toute dimension.
