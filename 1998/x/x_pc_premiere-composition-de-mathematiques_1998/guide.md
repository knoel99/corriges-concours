# X PC — Première composition de mathématiques 1998 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, étudie une famille de symétries construites à partir d’une forme bilinéaire symétrique $B$. Les questions mobilisent la réduction des endomorphismes, la géométrie euclidienne du plan, les changements de base et les déterminants.

- La première partie passe d’une symétrie sur $E$ au produit de deux symétries sur le plan qu’engendrent leurs directions. Le produit peut être non diagonalisable ou devenir une rotation suivant la valeur de $b_{ij}$. La question 5 utilise ensuite la trace pour étudier l’intégralité des matrices.
- La deuxième partie prépare le calcul d’une autre trace, celle du produit de toutes les symétries. La question 6 exploite une base adaptée au produit ordonné. La question 7 réduit le calcul d’un déterminant cyclique à celui de déterminants tridiagonaux.
- La troisième partie utilise la structure du cycle de deux façons. La construction d’une base entière impose de fermer le cycle des changements d’échelle. Le calcul de trace fournit une contrainte valable dans toute base.

Q1, Q3 et Q5.a offrent des points d’entrée courts. Q7 est indépendante et peut se traiter si le changement de base de Q6 bloque. Pour aborder Q9, isoler d’abord le coefficient exact du déterminant qui donne la trace. Le calcul de tout le polynôme est superflu.

## Première partie

Une projection $P$ vérifie $P^2=P$. Tout vecteur se décompose alors en une composante de $\ker P$ et une composante de $\operatorname{Im}P$. La symétrie associée conserve la première et change le signe de la seconde. Un produit scalaire est une forme bilinéaire symétrique définie positive. La positivité sur un sous-espace suffit à y faire de la géométrie euclidienne, même quand la forme donnée sur l’espace entier est quelconque.

### Q1

> [!INDICATION]
> Isoler l’endomorphisme de rang un qui intervient dans $\sigma_i$. Calculer son carré en évaluant $B(e_i,e_i)$.

> [!INDICATION]
> Pour les sous-espaces propres, séparer la direction $e_i$ du noyau de la forme linéaire. Pour l’invariance, développer les deux arguments de $B$ et regrouper les termes de même type.

#### Solution

**a)** L’application $P_i$ définie par $P_i(u)=B(u,e_i)e_i$ est linéaire par bilinéarité de $B$. Donc $\sigma_i=1_E-2P_i$ est un endomorphisme de $E$.

**b)** Comme $B(e_i,e_i)=1$, on a $P_i^2=P_i$. En développant $(1_E-2P_i)^2$, il vient

$$\boxed{\sigma_i^2=1_E}$$

**c)** La forme linéaire $u\mapsto B(u,e_i)$ prend la valeur $1$ en $e_i$. Son rang vaut $1$, donc le théorème du rang donne

$$\boxed{\dim F_i=n-1}$$

**d)** L’endomorphisme $\sigma_i$ fixe $F_i$ point par point et envoie $e_i$ sur $-e_i$. Comme $e_i\notin F_i$, on a $E=F_i\oplus\mathbb R e_i$. Les valeurs propres sont donc **$1$ sur $F_i$ et $-1$ sur $\mathbb R e_i$**. Géométriquement, $\sigma_i$ est la symétrie par rapport à l’hyperplan $F_i$, parallèlement à $\mathbb R e_i$.

**e)** Pour $u,v\in E$, le développement par bilinéarité, la symétrie de $B$ et $B(e_i,e_i)=1$ donnent

$$B(\sigma_i(u),\sigma_i(v))-B(u,v)=(-2-2+4)B(u,e_i)B(v,e_i)$$

Ainsi, **$\sigma_i$ préserve $B$**.

> [!METHODE]
> Pour une symétrie donnée par une formule, isoler la projection fournit une preuve commune de l’involution et de la décomposition en sous-espaces propres. Ici, on peut décomposer explicitement $u$ en $u-P_i(u)$ dans le noyau et $P_i(u)$ sur la droite. La première composante est fixée et la seconde est renversée.

> [!PIEGE]
> La conservation de $B$ se démontre par un calcul bilinéaire. Elle n’autorise à parler de symétrie orthogonale au sens euclidien que sur un sous-espace où $B$ est un produit scalaire.

### Q2

> [!INDICATION]
> Commencer par déterminer où chacun des deux facteurs envoie $e_i$ et $e_j$. Dans le produit, vérifier l’ordre d’application.

> [!INDICATION]
> Dans le cas limite $|b_{ij}|=1$, soustraire l’identité à la matrice et calculer le carré de la différence. Reprendre cette différence pour étudier les puissances.

#### Solution

**a)** Posons $b=b_{ij}$. Pour $u\in E_{ij}$, les vecteurs $\sigma_i(u)$ et $\sigma_j(u)$ diffèrent de $u$ par des multiples de $e_i$ et $e_j$, respectivement. Le plan est donc stable par les deux facteurs et par leur produit. En appliquant $\sigma_j$ puis $\sigma_i$ à chacun des deux vecteurs de base, on obtient

$$\operatorname{Mat}_{(e_i,e_j)}(\rho_{ij})=\begin{pmatrix}4b^2-1&2b\\-2b&-1\end{pmatrix}$$

**b)** Si $|b|=1$, la matrice de $D=\rho_{ij}-1_{E_{ij}}$ est

$$\operatorname{Mat}_{(e_i,e_j)}(D)=2\begin{pmatrix}1&b\\-b&-1\end{pmatrix}$$

Cette matrice est de rang $1$ et son carré est nul puisque $b^2=1$. Toute valeur propre de $\rho_{ij}$ vaut donc $1$. La première ligne impose $x+by=0$ et la seconde lui est proportionnelle. L’unique sous-espace propre est

$$\boxed{\ker(\rho_{ij}-1_{E_{ij}})=\mathbb R(e_i-b e_j)}$$

Sa dimension vaut $1$ dans un plan. **$\rho_{ij}$ n’est pas diagonalisable.**

**c)** Pour tout entier $k\ge 1$, la formule du binôme donne $\rho_{ij}^k=1_{E_{ij}}+kD$. Comme $D\ne 0$, cette puissance diffère de l’identité sur $E_{ij}$. **Aucune puissance strictement positive de $\sigma_i\sigma_j$ n’est égale à $1_E$.**

> [!METHODE]
> Une matrice de la forme $I+D$ avec $D^2=0$ est un cas où les puissances se calculent directement. Dans le binôme, les termes commençant avec $D^2$ disparaissent. Sur $\mathbb R$, les multiples $kD$ restent tous non nuls pour $k\ge 1$ si $D\ne0$.

> [!PIEGE]
> Une valeur propre double ne suffit pas à décider si la matrice est diagonalisable. En dimension deux, avec une seule valeur propre, la dimension du sous-espace propre distingue la matrice scalaire du cas étudié ici.

### Q3

> [!INDICATION]
> Compléter le carré dans $B(xe_i+ye_j,xe_i+ye_j)$ et utiliser l’hypothèse stricte sur $b_{ij}$.

> [!INDICATION]
> Pour décomposer $u$, chercher un vecteur du plan dont les deux produits avec $e_i$ et $e_j$ coïncident avec ceux de $u$. Écrire le système linéaire correspondant.

#### Solution

**a)** Posons $b=b_{ij}$. Pour $u=xe_i+ye_j$, la bilinéarité donne

$$B(u,u)=(x+by)^2+(1-b^2)y^2$$

Les deux carrés ne s’annulent simultanément que pour $x=y=0$, puisque $|b|<1$. Avec la symétrie de $B$, cela prouve que **$B_{ij}$ est un produit scalaire**.

**b)** L’application $L\colon E\to\mathbb R^2$ définie par $L(u)=(B(u,e_i),B(u,e_j))$ a pour noyau $F_i\cap F_j$. La matrice de $L|_{E_{ij}}$ dans les bases naturelles est

$$\begin{pmatrix}1&b\\b&1\end{pmatrix}$$

Son déterminant $1-b^2$ est strictement positif. Pour tout $u\in E$, il existe donc un unique $w\in E_{ij}$ tel que $L(w)=L(u)$. Alors $u-w\in F_i\cap F_j$, ce qui donne

$$\boxed{E=E_{ij}\oplus(F_i\cap F_j)}$$

> [!METHODE]
> La méthode de Q3.b revient à résoudre le système de matrice de Gram des deux vecteurs. On démontre la transversalité par l’injectivité sur le plan, et l’existence d’une décomposition par la surjectivité vers $\mathbb R^2$. Cette démarche s’applique également à une famille plus longue dont la matrice de Gram est inversible.

> [!PIEGE]
> Le fait que les vecteurs $e_i,e_j$ soient unitaires pour $B$ ne suffit pas pour conclure à la positivité sur leur plan. Le terme $1-b^2$ dans le carré complété explique le rôle de l’hypothèse stricte.

### Q4

> [!INDICATION]
> Sur le plan euclidien, les vecteurs $e_i,e_j$ donnent les normales des deux axes. Passer de l’angle des normales à l’angle de la composée en tenant compte de l’ordre.

> [!INDICATION]
> Reprendre la décomposition de Q3. Étudier la puissance sur chaque terme de la somme directe.

#### Solution

**a)** Posons $\alpha=\pi/N_{ij}$. Les restrictions de $\sigma_i$ et $\sigma_j$ sont les symétries orthogonales du plan de normales $e_i$ et $e_j$, d’après Q1 et Q3. Les normales étant unitaires, l’angle orienté de $e_i$ vers $e_j$ dans $]0,\pi[$ vaut $\pi-\alpha$. L’angle de la composée $\sigma_i\sigma_j$ est le double de l’angle de l’axe de $\sigma_j$ vers celui de $\sigma_i$. Il vaut donc

$$-2(\pi-\alpha)\equiv 2\alpha\pmod{2\pi}$$

**$\rho_{ij}$ est la rotation d’angle $2\pi/N_{ij}$** dans l’orientation prescrite.

**b)** Sur $E_{ij}$, la puissance $k$ est la rotation d’angle $2k\pi/N_{ij}$. Elle est l’identité exactement lorsque $N_{ij}$ divise $k$. Les deux symétries fixent $F_i\cap F_j$ point par point. La somme directe de Q3 donne donc l’**ordre exact $N_{ij}$** de $\sigma_i\sigma_j$ sur $E$.

> [!METHODE]
> Pour vérifier le signe de l’angle, identifier le plan à $\mathbb C$ dans un repère orthonormé direct. La réflexion d’axe d’angle $\theta$ s’écrit $z\mapsto e^{2\mathrm i\theta}\overline z$, en ramenant l’axe à l’horizontale. Si $\theta_i$ et $\theta_j$ désignent les angles des axes, la composée multiplie donc $z$ par $e^{2\mathrm i(\theta_i-\theta_j)}$. Intervertir les deux facteurs inverse le sens de rotation.

> [!PIEGE]
> L’égalité d’une puissance à l’identité sur le plan ne donne l’égalité sur $E$ qu’après avoir vérifié son action sur le complément. Ici, ce complément est fixé point par point par les deux facteurs.

### Q5

> [!INDICATION]
> Calculer séparément le coefficient hors diagonale de chacune des deux matrices dans la base étirée. La borne inférieure sur $\mu$ permet de majorer l’un d’eux.

> [!INDICATION]
> Pour les figures, choisir un repère orthonormé d’axe horizontal $e_1$ et placer d’abord $f_2$. Utiliser ensuite la réflexion par rapport à l’axe perpendiculaire à $e_1$ et l’expression de $\sigma_2(e_1)$.

> [!INDICATION]
> Pour la réciproque, appliquer Q4 au produit des deux matrices et utiliser l’invariance de la trace.

#### Solution

**a)** Posons $N=N_{12}$ et $a=2\cos(\pi/N)$. Pour $f_2=\mu e_2$, les matrices dans la base $(e_1,f_2)$ sont

$$\operatorname{Mat}_{(e_1,f_2)}(\sigma_1)=\begin{pmatrix}-1&a\mu\\0&1\end{pmatrix}$$

$$\operatorname{Mat}_{(e_1,f_2)}(\sigma_2)=\begin{pmatrix}1&0\\a/\mu&-1\end{pmatrix}$$

Si $N=2$, alors $a=0$ et **tous les $\mu\in[1,2[$ conviennent**. Si $N\in\{3,4,6\}$, alors $a$ vaut respectivement $1$, $\sqrt2$, $\sqrt3$. L’entier positif $a/\mu$ est strictement inférieur à $2$, puisque $\mu\ge 1$. Il vaut donc $1$, ce qui impose $\mu=a$. Ce choix est admissible puisque $a\in[1,2[$ et $a^2\in\mathbb Z$. **La base est unique dans chacun de ces trois cas.**

**b)** On trace les vecteurs depuis $O$ dans le repère orthonormé direct dont le premier vecteur est $e_1$. Posons $\alpha=\pi/N$ et $h=\mu\sin\alpha$. Dans ce repère, $e_2=(-\cos\alpha,\sin\alpha)$. On note $A,B$ les extrémités de $e_1,f_2$, $C,D$ celles de leurs images par $\sigma_1$ et $E,F$ celles de leurs images par $\sigma_2$.

Ainsi $A$ et $C$ ont pour coordonnées $(1,0)$ et $(-1,0)$. Les extrémités $B,D,F$ sont respectivement $(-\mu\cos\alpha,h)$, $(\mu\cos\alpha,h)$ et $(\mu\cos\alpha,-h)$. Pour $E$, l’égalité $\sigma_2(e_1)=e_1+a e_2$ donne le point $(1-a\cos\alpha,a\sin\alpha)$. Les tracés indiquent $2x$ en colonne et $y/h$ en ligne. Deux lettres dans une case représentent des extrémités confondues. Chaque vecteur est la flèche joignant $O$ à son extrémité.

```text
N = 2   (h = μ, avec 1 ≤ μ < 2)
y/h     | -3  | -2  | -1  |  0  |  1  |  2  |  3  | 2x
 +1     |     |     |     | B,D |     |     |     |
  0     |     |  C  |     |  O  |     | A,E |     |
 -1     |     |     |     |  F  |     |     |     |

N = 3   (h = √3/2)
y/h     | -3  | -2  | -1  |  0  |  1  |  2  |  3  | 2x
 +1     |     |     |  B  |     | D,E |     |     |
  0     |     |  C  |     |  O  |     |  A  |     |
 -1     |     |     |     |     |  F  |     |     |

N = 4   (h = 1)
y/h     | -3  | -2  | -1  |  0  |  1  |  2  |  3  | 2x
 +1     |     |  B  |     |  E  |     |  D  |     |
  0     |     |  C  |     |  O  |     |  A  |     |
 -1     |     |     |     |     |     |  F  |     |

N = 6   (h = √3/2)
y/h     | -3  | -2  | -1  |  0  |  1  |  2  |  3  | 2x
 +1     |  B  |     |  E  |     |     |     |  D  |
  0     |     |  C  |     |  O  |     |  A  |     |
 -1     |     |     |     |     |     |     |  F  |
```

**c)** Dans une base commune où les deux matrices sont entières, leur produit est entier et sa trace aussi. Or la trace de la rotation de Q4 vaut

$$\operatorname{tr}(\sigma_1\sigma_2)=2\cos(2\pi/N)$$

Pour $N\ge 2$, l’angle $2\pi/N$ appartient à $]0,\pi]$. Les seules valeurs entières possibles de la trace sont $-2,-1,0,1$. La stricte décroissance du cosinus sur $[0,\pi]$ donne les angles correspondants $\pi,2\pi/3,\pi/2,\pi/3$. Ainsi, **$N\in\{2,3,4,6\}$ est nécessaire**, et Q5.a montre que cette condition est suffisante.

> [!METHODE]
> Les deux coefficients non diagonaux de Q5.a varient en sens inverse lorsque l’on change l’échelle. Leur produit vaut toujours $a^2$. Dans Q5.b, on peut contrôler chaque tracé en vérifiant que $F$ est à l’opposé de $B$ et que le milieu du segment joignant $B$ à $D$ est sur l’axe de $\sigma_1$. En Q5.c, l’argument par la trace vaut pour une base quelconque, même si la construction de Q5.a étire uniquement $e_2$.

> [!PIEGE]
> Le repère des tracés est orthonormé pour $B_{12}$. La base $(e_1,f_2)$ dans laquelle on a calculé les matrices est oblique pour $N=3,4,6$. Un dessin plaçant $e_1$ et $f_2$ sur deux axes perpendiculaires donnerait donc des directions de réflexion erronées.

## Deuxième partie

Rappel sur les changements de base. Une matrice de passage dont les colonnes sont les coordonnées des vecteurs d’une base d’arrivée dans la base de départ convertit les coordonnées de l’arrivée vers le départ. On peut éviter toute convention sur ces noms en précisant le rôle de chaque colonne et le sens dans lequel la matrice agit. Pour le déterminant, un développement selon une ligne ou une colonne où figurent peu d’entrées non nulles permet souvent d’obtenir une récurrence.

### Q6

> [!INDICATION]
> Introduire tous les produits préfixes $\sigma_1\cdots\sigma_k$. Exprimer le passage d’un préfixe au suivant sur un vecteur fixé, puis sommer.

> [!INDICATION]
> Repérer la valeur du préfixe qui s’arrête précisément à $\sigma_i$ lorsqu’on l’applique à $e_i$. Dans les deux formules obtenues, lire ensuite les coordonnées colonne par colonne.

#### Solution

**a)** Posons $A_0=1_E$ et $A_k=\sigma_1\cdots\sigma_k$ pour $1\le k\le n$. Par définition, $\varepsilon_k=A_{k-1}(e_k)$. Pour tout $v\in E$,

$$A_k(v)-A_{k-1}(v)=-2B(v,e_k)\varepsilon_k$$

En prenant $v=e_i$ et en sommant de $k=1$ à $i-1$, on obtient

$$\boxed{e_i=\varepsilon_i+2\sum_{k=1}^{i-1}b_{ik}\varepsilon_k}$$

La somme est vide pour $i=1$. La famille $(\varepsilon_1,\ldots,\varepsilon_n)$ engendre les $e_i$ et contient $n$ vecteurs. **C’est une base de $E$.**

**b)** On a $A_i(e_i)=-\varepsilon_i$ puisque $\sigma_i(e_i)=-e_i$. En sommant cette fois de $k=i+1$ à $n$ l’identité de Q6.a appliquée à $e_i$, on trouve

$$\boxed{\tau(e_i)=-\varepsilon_i-2\sum_{k=i+1}^{n} b_{ik}\varepsilon_k}$$

**c)** La matrice $I_n+C$ est triangulaire supérieure à diagonale unité. Elle est donc inversible et de déterminant $1$. D’après Q6.a, la colonne $i$ de $I_n+C$ contient les coordonnées de $e_i$ dans la base $(\varepsilon_1,\ldots,\varepsilon_n)$, car $b_{ki}=b_{ik}$. D’après Q6.b, la colonne $i$ de $-(I_n+C^{\mathsf T})$ contient celles de $\tau(e_i)$ dans la même base. Pour les exprimer dans $(e_1,\ldots,e_n)$, on multiplie à gauche par l’inverse de $I_n+C$. Il vient

$$\boxed{T=-(I_n+C)^{-1}(I_n+C^{\mathsf T})}$$

**d)** En multipliant $\lambda I_n-T$ par $I_n+C$ à gauche, on obtient

$$(I_n+C)(\lambda I_n-T)=(\lambda+1)I_n+\lambda C+C^{\mathsf T}$$

Comme $\det(I_n+C)=1$, il en résulte

$$\boxed{\det(\lambda I_n-T)=\det\bigl((\lambda+1)I_n+\lambda C+C^{\mathsf T}\bigr)}$$

> [!METHODE]
> Dans le télescopage, la forme $B(v,e_k)$ est évaluée sur le vecteur initial $v$. Cela tient à la factorisation $A_k-A_{k-1}=A_{k-1}(\sigma_k-1_E)$. Elle évite le calcul des coordonnées des images successives.

> [!PIEGE]
> Les colonnes données en Q6.b utilisent les $e_i$ en entrée et les $\varepsilon_i$ pour exprimer les sorties. Avant de former $\lambda I_n-T$, il faut que les deux côtés utilisent la même base. C’est le rôle de la multiplication à gauche par $(I_n+C)^{-1}$.

### Q7

> [!INDICATION]
> Pour la taille trois, distinguer les contributions selon le nombre de facteurs diagonaux retenus.

> [!INDICATION]
> Sans les deux coins, développer par la dernière ligne et suivre uniquement les deux plus hauts degrés. Rétablir ensuite les coins par multilinéarité dans les deux colonnes extrêmes.

> [!INDICATION]
> Séparer les situations où un seul coin intervient et où les deux interviennent. Dans le premier cas, repérer la diagonale du mineur après suppression de la ligne et de la colonne.

#### Solution

**a)** Pour $n=3$, le déterminant demandé est celui de la matrice

$$\begin{pmatrix}\lambda+1&\lambda\beta_1&\lambda\beta_3\\\beta_1&\lambda+1&\lambda\beta_2\\\beta_3&\beta_2&\lambda+1\end{pmatrix}$$

Le développement donne le produit diagonal, trois termes précédés d’un signe moins contenant chacun un carré $\beta_i^2$ et deux termes précédés d’un signe plus contenant le produit des trois $\beta_i$. On obtient

$$\boxed{P_{(\beta_1,\beta_2,\beta_3)}(\lambda)=(\lambda+1)^3-\lambda(\lambda+1)(\beta_1^2+\beta_2^2+\beta_3^2)+\lambda(\lambda+1)\beta_1\beta_2\beta_3}$$

**b)** Pour $\beta_n=0$, notons $D_m$ le déterminant du bloc tridiagonal des $m$ premiers indices, avec $D_0=1$ et $D_1=\lambda+1$. Le développement par la dernière ligne donne, pour $2\le m\le n$,

$$D_m=(\lambda+1)D_{m-1}-\lambda\beta_{m-1}^2D_{m-2}$$

La récurrence montre que $D_m$ est unitaire de degré $m$. Si $d_m$ désigne son coefficient de degré $m-1$, alors $d_1=1$ et

$$d_m=d_{m-1}+1-\beta_{m-1}^2$$

On en déduit

$$d_n=n-\sum_{i=1}^{n-1}\beta_i^2$$

Rétablissons les entrées $(n,1)$ et $(1,n)$. Notons $D_{2:n-1}$ le déterminant du bloc tridiagonal des indices $2$ à $n-1$. Par multilinéarité dans les colonnes $1$ et $n$, le terme où les deux coins interviennent est $-\lambda\beta_n^2D_{2:n-1}$. Le signe est celui d’un échange des deux indices extrêmes.

Dans chaque terme à un seul coin, l’autre coin est mis à zéro. Le mineur du coin $(n,1)$ est alors triangulaire inférieur, de diagonale $(\lambda\beta_1,\ldots,\lambda\beta_{n-1})$. Celui du coin $(1,n)$ est triangulaire supérieur, de diagonale $(\beta_1,\ldots,\beta_{n-1})$. Le facteur de signe du cofacteur vaut $(-1)^{n-1}$ dans les deux cas. Ainsi,

$$P_{(\beta_1,\ldots,\beta_n)}(\lambda)=D_n-\lambda\beta_n^2 D_{2:n-1}+(-1)^{n-1}(\lambda^{n-1}+\lambda)\prod_{i=1}^n\beta_i$$

Le déterminant $D_{2:n-1}$ est unitaire de degré $n-2$ par la même récurrence. Puisque $n\ge 3$, le terme de degré $1$ de la dernière contribution est sous le degré recherché. Finalement,

$$\boxed{a_{(\beta_1,\ldots,\beta_n)}=n-\sum_{i=1}^n\beta_i^2+(-1)^{n-1}\prod_{i=1}^n\beta_i}$$

> [!METHODE]
> Pour la récurrence tridiagonale, la dernière ligne donne un terme $(\lambda+1)D_{m-1}$. Dans l’autre terme, le mineur a une dernière colonne contenant une seule entrée, $\lambda\beta_{m-1}$. Le produit des deux entrées symétriques explique le carré et le cofacteur donne le signe négatif. De même, lorsque les deux coins sont choisis, développer par la colonne $1$ au rang $n$, puis par la dernière colonne au rang $1$ du mineur, donne le signe $(-1)^{n+1}(-1)^n$.

> [!PIEGE]
> Les coins ont des puissances différentes de $\lambda$, et c’est aussi le cas des deux mineurs qui leur correspondent. Seul le terme qui sélectionne le coin inférieur gauche et les entrées immédiatement au-dessus de la diagonale contribue au degré $n-1$ parmi les termes à un coin. Pour contrôler le calcul, le coefficient en $\lambda^2$ trouvé en Q7.a doit redonner la formule de Q7.b pour $n=3$.

## Troisième partie

Pour lire le graphe des coefficients, relier les indices distincts $i,j$ uniquement lorsque $b_{ij}\ne0$. Les arêtes du cycle sont les seules à intervenir dans les coefficients hors diagonale. Une matrice entière a une trace entière et le produit de matrices entières est entier. L’invariance de la trace par changement de base en fait une obstruction que l’on peut calculer dans une base quelconque.

### Q8

> [!INDICATION]
> Écrire les deux coefficients hors diagonale portés par une même arête en fonction du rapport de deux facteurs d’échelle. Chercher des choix réciproques qui rendent ces deux coefficients entiers.

> [!INDICATION]
> Orienter toutes les arêtes dans le sens du cycle. Un ensemble de rapports ne définit des facteurs d’échelle cohérents que si la dernière arête ramène à la valeur de départ.

#### Solution

Indexons les arêtes du cycle $1,2,\ldots,n,1$ par leur sommet de départ $i$. Le sommet suivant est noté $i^+$, avec $n^+=1$. Posons $a_i=-2b_{i,i^+}$. Les valeurs possibles de $a_i$ sont $1,\sqrt2,\sqrt3$. Il y a $p$ arêtes de poids $\sqrt2$ et $q$ arêtes de poids $\sqrt3$.

Dans la base $f_i=\mu_i e_i$, on a

$$\sigma_i(f_j)=f_j-2b_{ij}\frac{\mu_j}{\mu_i}f_i$$

Pour l’arête $i\to i^+$, les deux coefficients hors diagonale à rendre entiers sont $a_i r_i$ et $a_i/r_i$, où $r_i=\mu_{i^+}/\mu_i$. Les autres coefficients hors diagonale sont nuls. Les coefficients diagonaux sont $1$ ou $-1$.

Pour $a_i=1$, choisissons $r_i=1$. Pour chacun des deux poids $\sqrt2$ et $\sqrt3$, prenons $r_i=a_i$ sur la moitié des arêtes de ce poids et $r_i=a_i^{-1}$ sur l’autre moitié. Ces choix sont possibles puisque $p$ et $q$ sont pairs. Ils donnent

$$\prod_{i=1}^n r_i=1$$

Fixons $\mu_1=1$ et posons $\mu_{i+1}=r_i\mu_i$ pour $i<n$. La relation de produit donne aussi $r_n=\mu_1/\mu_n$. Les deux coefficients associés à chaque arête valent $1$ et $a_i^2$ dans un certain ordre et sont entiers. **Ces $\mu_i$ sont positifs et donnent une base commune convenable.**

> [!METHODE]
> Sur le chemin de $1$ à $n$, les rapports définissent les facteurs $\mu_i$ les uns après les autres. La dernière arête ne donne plus un facteur libre. Elle teste la relation de fermeture. Traiter séparément les arêtes de chaque poids irrationnel permet de faire disparaître chaque radical du produit des rapports.

> [!PIEGE]
> Choisir sur chaque arête un rapport qui convient localement est insuffisant. Si le produit des rapports ne vaut pas $1$, ils ne proviennent d’aucune famille d’échelles sur le cycle entier.

### Q9

> [!INDICATION]
> Mettre en correspondance les entrées du déterminant de Q6.d et de celui de Q7. Sélectionner le coefficient qui donne la trace.

> [!INDICATION]
> Séparer dans la trace les contributions des carrés et du produit des poids. Si l’intégralité rend le produit entier, examiner le carré de celui-ci dans sa décomposition en facteurs premiers.

#### Solution

Dans Q6.d, le déterminant est celui de Q7 avec $\beta_i=-a_i$ pour chaque arête, y compris $\beta_n=2b_{1n}$. Dans le polynôme $\det(\lambda I_n-T)$, le coefficient de $\lambda^{n-1}$ est $-\operatorname{tr}T$. Q7.b donne donc

$$\operatorname{tr}T=\sum_{i=1}^{n} a_i^2-n+\prod_{i=1}^{n}a_i$$

En comptant les poids du cycle, on obtient

$$\boxed{\operatorname{tr}T=p+2q+2^{p/2}3^{q/2}}$$

Si une base commune donne des matrices entières pour les $\sigma_i$, la matrice de leur produit $\tau$ est entière dans cette base. Sa trace est donc entière. Il s’ensuit que $m=2^{p/2}3^{q/2}$ est un entier positif. Comme $m^2=2^p3^q$, l’unicité de la décomposition en facteurs premiers impose que $p$ et $q$ soient pairs.

La suffisance est établie en Q8. **La condition « $p$ et $q$ pairs » est nécessaire et suffisante, même pour une base commune de forme quelconque.**

> [!METHODE]
> Le signe du coefficient caractéristique se retrouve en développant $\det(\lambda I_n-T)$ par multilinéarité dans les colonnes. Les termes de degré $n-1$ prennent une seule colonne de $-T$ et toutes les autres dans $\lambda I_n$. Pour la colonne $j$, seul le coefficient diagonal $-T_{jj}$ survit. Leur somme est l’opposé de la trace.

> [!PIEGE]
> Dans le déterminant de Q7, les $\beta_i$ de Q9 sont négatifs car ils valent $2b_{i,i^+}$. Le produit a donc le signe $(-1)^n$. Il faut en tenir compte avant de passer du coefficient de degré $n-1$ à la trace.

## Bilan

- **Symétries et rotations.** Revoir la décomposition associée à un projecteur, le critère de positivité donné par le carré complété et l’angle signé d’une composée de réflexions. Pour déterminer un ordre, étudier l’action sur chacun des termes de la somme directe.
- **Produits ordonnés et déterminants.** Introduire des produits préfixes pour les télescoper, puis préciser les bases utilisées pour les colonnes. Dans un polynôme caractéristique, extraire le coefficient de degré $n-1$ suffit pour déterminer la trace. Dans un déterminant presque tridiagonal, isoler les coins puis suivre seulement les degrés dont on a besoin.
- **Intégralité sur un cycle.** Un changement d’échelle se lit d’abord sur les rapports locaux. Leur produit décide si la construction se ferme. Pour exclure toutes les bases lorsque la parité manque, calculer un invariant, ici la trace $p+2q+2^{p/2}3^{q/2}$.
