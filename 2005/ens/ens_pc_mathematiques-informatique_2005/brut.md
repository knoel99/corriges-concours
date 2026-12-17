# ENS PC — Mathématiques-informatique 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures des ENS de Paris et Lyon (PC, groupe I) étudie la **majoration** de vecteurs. Ses 26 questions relient sommes partielles, matrices doublement stochastiques, colorations et scores de tournois, puis comparent des polygones à nombre de côtés fixé.

Les vecteurs sont des lignes. On note $e_i$ le $i$-ième vecteur canonique et $e$ le vecteur dont toutes les composantes valent un. Le réarrangement décroissant de $x$ est noté $x^\downarrow$. Les vecteurs déjà rangés dans cet ordre forment $\mathbb D^n$. Posons

$$S_k(x)=\sum_{i=1}^k x_i^\downarrow.$$

On prend $S_0(x)=0$. La relation $y\preceq x$ signifie que les sommes totales coïncident et que $S_k(y)\le S_k(x)$ pour tout rang avant le dernier.

## 1 — Préliminaires

### Q1.1

#### Solution

Les comparaisons des sommes partielles donnent la réflexivité et la transitivité. Les vecteurs distincts $e_1$ et $e_2$ ont le même réarrangement décroissant et se majorent mutuellement. **L’antisymétrie échoue sur $\mathbb R^n$.**

Si deux vecteurs se majorent mutuellement, toutes leurs sommes partielles triées coïncident. Or

$$x_k^\downarrow=S_k(x)-S_{k-1}(x).$$

Les réarrangements sont donc égaux, ce qui impose l’égalité des vecteurs dans $\mathbb D^n$. **La restriction à $\mathbb D^n$ est une relation d’ordre.**

### Q1.2

#### Solution

Pour $0\le k\le n-2$, la somme des $k+1$ plus petites composantes vaut

$$\sum_{i=0}^{k}x_{n-i}^\downarrow=S_n(x)-S_{n-k-1}(x).$$

À sommes totales égales, la comparaison des préfixes est donc équivalente aux inégalités

$$\boxed{\sum_{i=0}^{k}y_{n-i}^\downarrow\ge\sum_{i=0}^{k}x_{n-i}^\downarrow}.$$

Le rang $n-k-1$ parcourt tous les entiers de $n-1$ à $1$, ce qui donne aussi la réciproque. Pour $k=n-1$, on retrouve l’égalité des totaux.

### Q1.3

#### Solution

La moyenne des $k$ plus grandes coordonnées est au moins la moyenne générale, car toutes les coordonnées restantes sont inférieures ou égales à la moyenne de ce premier groupe. La moyenne générale vaut $1$, donc $S_k(x)\ge k$. Comme $S_k(e)=k$ et que les totaux valent $n$, il vient

$$\boxed{e\preceq x}.$$

Plus généralement, le vecteur constant de même moyenne qu’un vecteur donné est majoré par celui-ci.

## 2 — Matrices doublement stochastiques

### Q2.1

#### Solution

Les coefficients de $P$ sont positifs ou nuls. Les sommes unitaires des lignes et des colonnes donnent respectivement

$$Pe^{\mathsf T}=e^{\mathsf T},$$

$$eP=e.$$

La colonne $e^{\mathsf T}$ étant non nulle, **$1$ est valeur propre de $P$**. Les deux identités se conservent par produit. En effet, à droite on applique successivement $P_2$ puis $P_1$ à la colonne constante. À gauche, la ligne constante est multipliée successivement par $P_1$ puis $P_2$. Les coefficients de $P_1P_2$ sont des sommes de produits de réels positifs ou nuls. **Le produit est doublement stochastique.**

### Q2.2

#### Solution

Supposons $xP\preceq x$ pour toute ligne $x$. La relation $eP\preceq e$ impose à chaque composante de $eP$ d’être au plus $1$. Leur somme vaut $n$, donc $eP=e$. Les colonnes ont pour somme $1$.

La ligne $e_iP$ a pour somme celle de $e_i$, soit $1$. Par Q1.2, son minimum est au moins celui de $e_i$, soit $0$ puisque $n\ge2$. Toutes les lignes conviennent, donc **$P$ est doublement stochastique**.

### Q2.3

#### Solution

Soit $y=xP$ avec $P$ doublement stochastique. Choisissons des matrices de permutation $U,V$ telles que $xU=x^\downarrow$ et $yV=y^\downarrow$. Une matrice de permutation et son inverse sont doublement stochastiques. Par Q2.1, $P'=U^{-1}PV$ est doublement stochastique et

$$\boxed{y^\downarrow=x^\downarrow P'}.$$

Pour un rang $k<n$, posons $a_i=\sum_{j=1}^k P'_{ij}$. Les sommes de lignes donnent $a_i\in[0,1]$ et celles des colonnes donnent $\sum_i a_i=k$. Par conséquent,

$$\sum_{i=1}^{k}(1-a_i)=\sum_{i=k+1}^{n}a_i.$$

En sommant les $k$ premières colonnes du produit, on voit que $S_k(y)$ vaut $\sum_i a_i x_i^\downarrow$. On obtient donc

$$S_k(x)-S_k(y)=\sum_{i=1}^{k}(1-a_i)x_i^\downarrow-\sum_{i=k+1}^{n}a_i x_i^\downarrow.$$

Dans la première somme, les composantes de $x^\downarrow$ valent au moins $x_k^\downarrow$. Dans la seconde, qui est retranchée, elles valent au plus ce seuil. Les remplacer par ce seuil donne donc un minorant nul par l’égalité des poids. Les totaux coïncident car $Pe^{\mathsf T}=e^{\mathsf T}$. Ainsi **$y\preceq x$**.

### Q2.4

#### Solution

Prenons pour $Q$ la matrice qui échange $p$ et $q$. Posons $T=\lambda I+(1-\lambda)Q$ avec $\lambda\in[0,1]$. Les composantes de $xT$ hors de ces indices sont inchangées. Les deux autres sont

$$\boxed{(xT)_p=\lambda x_p+(1-\lambda)x_q},$$

$$\boxed{(xT)_q=(1-\lambda)x_p+\lambda x_q}.$$

Leur somme est conservée. La matrice $T$ est doublement stochastique par combinaison convexe de $I$ et de $Q$.

### Q2.5

#### Solution

Soient $x,y$ décroissants et distincts, avec $y\preceq x$. Soit $q$ le premier indice tel que $x_q<y_q$. Il existe puisque les totaux coïncident et que $x\ne y$. L’inégalité au rang $q$ impose un indice antérieur où $x_i>y_i$. Soit $p$ le dernier de ces indices avant $q$. Pour tout indice strictement compris entre $p$ et $q$, on a $x_i=y_i$.

Transférons de $p$ vers $q$ la quantité

$$\delta=\min(x_p-y_p,\,y_q-x_q).$$

Elle est strictement positive. Comme $y_p\ge y_q$, la différence $x_p-x_q$ est au moins la somme des deux quantités dont on prend le minimum. La transposition $(p,q)$ et le paramètre

$$\boxed{\lambda=1-\frac{\delta}{x_p-x_q}}$$

définissent donc une transformation admissible. Par Q2.4, $x'_p=x_p-\delta$ et $x'_q=x_q+\delta$.

On garde $x'_p\ge y_p$ et $x'_q\le y_q$. Les coordonnées intermédiaires coïncident avec celles de $y$, qui est décroissant. Même si les deux indices sont voisins, **$x'$ reste décroissant**. Aux deux extrémités du segment modifié, l’ordre est préservé puisque la première valeur diminue et la seconde augmente.

Seuls les préfixes de rang $p$ à $q-1$ perdent $\delta$. Leur avance sur ceux de $y$ valait au moins $x_p-y_p$, car le préfixe de rang $p-1$ avait une avance non négative. Donc $y\preceq x'$. Les égalités acquises sont conservées et le minimum choisi en crée au moins une nouvelle. **Le nombre de coïncidences augmente strictement.**

### Q2.6

#### Solution

Si $y=xP$ avec $P$ doublement stochastique, Q2.3 donne $y\preceq x$. Inversement, supposons $y\preceq x$ et reprenons $U,V$ de Q2.3. En partant de $x^\downarrow$, appliquons Q2.5 avec pour cible $y^\downarrow$. Les vecteurs restent décroissants et le nombre de coïncidences croît strictement. Dès que $n-1$ coordonnées coïncident, l’égalité des totaux impose la dernière.

Pour un produit $D$ d’au plus $n-1$ transformations, éventuellement vide, on obtient $yV=xUD$. La matrice $P=UDV^{-1}$ est doublement stochastique par Q2.1 et vérifie $y=xP$.

**$y\preceq x$ équivaut à l’existence d’une matrice doublement stochastique $P$ telle que $y=xP$.**

### Q2.7

#### Solution

Les entrées satisfont les hypothèses de Q2.5. Les indices en Python commencent à zéro. Pour des données rationnelles, on peut fournir les composantes sous forme de `fractions.Fraction` pour effectuer la division exactement.

```python
def Transf(x, y):
    n = len(x)
    q = next(i for i in range(n) if x[i] < y[i])
    p = next(i for i in range(q - 1, -1, -1) if x[i] > y[i])
    delta = min(x[p] - y[p], y[q] - x[q])
    t = delta / (x[p] - x[q])
    T = [[int(i == j) for j in range(n)] for i in range(n)]
    T[p][p] = T[q][q] = 1 - t
    T[p][q] = T[q][p] = t
    return T
```

Les deux recherches aboutissent par Q2.5. Le bloc modifié est celui de Q2.4 avec $t=1-\lambda$. **La matrice renvoyée est $T_1$**. Son écriture dense demande un temps et un espace en $\Theta(n^2)$ à coût arithmétique constant.

### Q2.8

#### Solution

Un produit $\prod_i M_{\sigma(i),i}$ est non nul exactement quand les cases choisies par $\sigma$ contiennent toutes un coefficient non nul. Pour un ensemble $J$ de colonnes, notons $N(J)$ les lignes qui ont au moins un coefficient non nul dans ces colonnes. Une sélection de coefficients non nuls, un par colonne et un par ligne, impose

$$|N(J)|\ge |J| \tag{1}$$

pour tout $J$. Montrons que cette condition suffit par récurrence sur $n$. C’est immédiat en taille $1$.

**Premier cas.** Il existe un ensemble non vide et propre $J$ tel que $|N(J)|=|J|$. Le carré sur les lignes $N(J)$ et les colonnes $J$ vérifie (1) pour chacune de ses familles de colonnes. Dans le carré complémentaire, les lignes disponibles pour une famille $K$ de colonnes restantes sont au nombre de

$$|N(K)\setminus N(J)|=|N(K\cup J)|-|N(J)|.$$

Ce nombre est au moins $|K|$ par (1) appliquée à l’union. La récurrence fournit deux sélections qui se réunissent en une sélection complète.

**Second cas.** Tout ensemble non vide et propre de colonnes dispose d’au moins une ligne de plus que son cardinal. Choisissons un coefficient non nul dans la première colonne et supprimons sa ligne et sa colonne. Chaque famille non vide de colonnes restantes a perdu au plus une ligne. La récurrence s’applique au carré restant et on ajoute le coefficient réservé à la sélection obtenue.

Ainsi tous les produits de l’énoncé sont nuls exactement quand (1) échoue. Pour une famille fautive de $t$ colonnes, au moins $n-t+1$ lignes sont nulles sur ces colonnes. Réciproquement, supposons qu’un bloc nul ait $s$ lignes et $t$ colonnes avec $s+t=n+1$. Il laisse à ces colonnes au plus $t-1$ lignes utilisables. **C’est l’équivalence demandée.**

### Q2.9

#### Solution

Supposons que $P$ contienne un bloc nul du type décrit en Q2.8. Les $t$ colonnes concernées, de somme totale $t$, devraient placer toute cette masse dans $t-1$ lignes de somme unitaire. La positivité des coefficients l’interdit. Q2.8 fournit donc une permutation $\sigma$ telle que

$$\boxed{\prod_{i=1}^{n}P_{\sigma(i),i}>0}.$$

Soit $c$ le plus petit coefficient sélectionné. Chaque coefficient vaut au plus $1$. Si $c<1$, la matrice $P-cQ(\sigma)$ est à coefficients positifs ou nuls et toutes ses sommes de lignes et de colonnes valent $1-c$. On peut donc prendre

$$\boxed{\mu=1-c},$$

$$\boxed{R=\frac{P-cQ(\sigma)}{1-c}}.$$

Si $c=1$, les coefficients sélectionnés épuisent chaque ligne et $P=Q(\sigma)$.

### Q2.10

#### Solution

Notons $m$ le nombre de coefficients strictement positifs de $P$. Chaque ligne en possède au moins un. Si $m=n$, chaque ligne et chaque colonne en possède exactement un, de valeur $1$. C’est une matrice de permutation.

Sinon, Q2.9 donne

$$P=cQ(\sigma)+(1-c)R.$$

Comme $0<c<1$, les deux poids sont strictement positifs. Les anciens zéros subsistent dans $R$ et au moins un coefficient égal à $c$ sur la sélection devient nul. Par récurrence sur $m$, on aboutit à une combinaison convexe de matrices de permutation. À chaque étape, les poids de la décomposition de $R$ sont multipliés par $1-c$ et on ajoute le poids $c$. Ils restent positifs et leur somme vaut $1$.

Il y a au plus $m-n$ extractions suivies d’une dernière permutation. Puisque $m\le n^2$, on obtient le théorème de Birkhoff avec

$$\boxed{P=\sum_{\ell=1}^{k}\alpha_\ell Q_\ell},$$

$$\boxed{k\le n^2-n+1}.$$

### Q2.11

#### Solution

Par Q2.6 et Q2.10, les vecteurs cherchés sont exactement les combinaisons convexes des permutations de $x$. En effet, toute combinaison convexe des matrices de permutation est aussi doublement stochastique.

Ici $x^\downarrow=(3,1,0)$. Dans le plan de somme $4$, le premier rang impose un maximum au plus égal à $3$. Par Q1.2, le deuxième rang impose un minimum au moins égal à $0$. Ces conditions suffisent. La région est donc la section du cube $[0,3]^3$ par ce plan.

Sur la figure 1, on place les six points suivants, projetés suivant $(1,1,1)$. Les vecteurs $(-1,1,0)$ et $(-1,-1,2)$, une fois normalisés, donnent des axes dirigés vers la droite et vers le haut dans le plan de projection. Les coordonnées planes s’obtiennent par produit scalaire.

$$\pi(u,v,w)=\left(\frac{v-u}{\sqrt2},\,\frac{2w-u-v}{\sqrt6}\right).$$

| Sommet | Coordonnées avant projection | Sommet | Coordonnées avant projection |
| --- | --- | --- | --- |
| A | $(1,0,3)$ | D | $(1,3,0)$ |
| B | $(0,1,3)$ | E | $(3,1,0)$ |
| C | $(0,3,1)$ | F | $(3,0,1)$ |

```text
          A-------B
         /         \
        /           \
       /             \
      /               \
     /                 \
    /         O         \
   /                     \
  F                       C
   \                     /
    \                   /
     \                 /
      E---------------D
```

Deux sommets consécutifs ont une coordonnée commune égale à $0$ ou $3$, ce qui donne les six côtés de la section. Il faut **remplir l’hexagone ABCDEF, bord compris**. Le barycentre de ses six sommets, $(4/3,4/3,4/3)$, se projette en $O$.

## 3 — Applications aux graphes

### Colorations des arêtes d’un graphe

### Q3.1

#### Solution

Deux arêtes incidentes ont des couleurs distinctes. Le degré est donc au plus deux et chaque composante non réduite à un sommet est un chemin ou un cycle à couleurs alternées. Un cycle est de longueur paire et compte autant d’arêtes de chaque couleur. Sur un chemin, les effectifs diffèrent d’au plus une unité.

Puisque $p_1>p_2$, au moins un chemin a une arête de plus de couleur 1. Échanger les deux couleurs sur ce chemin entier conserve la validité de la coloration et donne **les effectifs $(p_1-1,p_2+1)$**.

### Q3.2

#### Solution

L’entier $d=q_j-q_i$ est au moins $1$. Avec la transposition des indices $j,i$ et $\lambda=1-1/d$, Q2.4 donne le vecteur $q'=q-e_j+e_i$. Par Q2.3,

$$\boxed{q'\preceq q}.$$

Pour $d=1$, les deux valeurs sont simplement échangées.

### Q3.3

#### Solution

Soit $p$ le profil d’une coloration. On vise un profil $q\in\mathbb N^n$ tel que $q\preceq p$. Renommons les couleurs pour ranger $p$ dans l’ordre décroissant et visons d’abord $q^\downarrow$, désormais noté $q$. Tant que $p\ne q$, prenons comme en Q2.5 le premier déficit $i$ et le dernier excédent $j$ avant lui. Par intégralité, $p_j-1\ge q_j$ et $p_i+1\le q_i$. Comme $q_j\ge q_i$, la couleur $j$ est plus fréquente que la couleur $i$.

Appliquons Q3.1 au sous-graphe des deux couleurs, sans modifier les autres. Le nouveau profil est $p'=p-e_j+e_i$. Q3.2 donne $p'\preceq p$. Le raisonnement de Q2.5 vaut pour le transfert d’une unité, qui ne dépasse ni l’excédent ni le déficit. Ainsi $p'$ est décroissant et $q\preceq p'$.

À chaque étape, $\sum_\ell|p_\ell-q_\ell|$ diminue de deux. On atteint donc la cible en un nombre fini d’étapes. On lui rend l’ordre initial par renommage des couleurs. **Le graphe est $(q_1,\ldots,q_n)$-coloriable.**

### Tournois

### Q3.4

#### Solution

Orientons chaque paire de $x_i$ vers $x_j$ lorsque $i<j$. Le sommet $x_i$ bat exactement les $n-i$ sommets suivants. **Le score est $(n-1,n-2,\ldots,1,0)$.**

### Q3.5

#### Solution

Tout ensemble de $k$ sommets totalise au moins $\binom{k}{2}$ victoires, car chaque paire interne apporte une victoire. C’est donc vrai pour les $k$ plus petits scores. Or les $k$ plus petites composantes de $(n-1,\ldots,0)$ ont précisément cette somme. Pour $k=n$, il y a exactement une victoire par paire. Q1.2 conclut que

$$\boxed{s\preceq(n-1,n-2,\ldots,0)}.$$

### Q3.6

#### Solution

Les scores sont maintenant **croissants**. Posons $a=s_n$ et $m=n-1$. La majoration donne $a\le m$. Par Q1.2, si $L_k$ est la somme des $k$ premiers scores, on a

$$L_k\ge\binom{k}{2}$$

avec égalité pour $k=n$. Au premier passage, $x_n$ bat les $a$ premiers sommets. Chacun des $m-a$ autres remporte une victoire contre lui. Notons $u$ le vecteur des scores restant à réaliser avant le tri. Pour $j\le a$, la défaite ne change rien et $u_j=s_j$. Pour $a<j\le m$, la victoire déjà acquise donne $u_j=s_j-1$.

**Avant le tri.** Notons $U_k$ la somme des $k$ premiers termes de $u$. Pour $k\le a$, elle vaut $L_k$. Pour $k>a$, elle vaut $L_k+a-k$. Or $L_k+a$ est la somme des scores des $k$ premiers sommets et du dernier. Elle est au moins égale à la somme des $k+1$ plus petits scores, elle-même au moins égale à $\binom{k+1}{2}$. Ainsi

$$U_k\ge\binom{k}{2}.$$

On a retranché du total $a$ puis $m-a$ unités, d’où $U_m=\binom{m}{2}$.

**Après le tri.** Notons $v=(s'_1,\ldots,s'_m)$ le tri croissant de $u$ et posons

$$D_k=\sum_{j=1}^k v_j-\binom{k}{2}.$$

Aux deux bornes, $D_0$ et $D_m$ sont nuls. Si le minimum est négatif, soit $k$ le premier rang où il est atteint. Alors $D_k<D_{k-1}$ et $D_{k+1}\ge D_k$. Pour tout $j$ entre $1$ et $m$, on a

$$D_j-D_{j-1}=v_j-(j-1).$$

La différence au rang $k$ vaut au plus $-1$ par intégralité et la suivante est positive ou nulle. Il vient

$$v_k\le k-2,$$

$$v_{k+1}\ge k.$$

Or pour $i<j$, on a toujours $u_i\le u_j+1$, puisque les scores étaient croissants et que chacun perd au plus une unité. Une valeur du groupe des $m-k$ plus grandes ne pouvait donc précéder une des $k$ plus petites, séparées des précédentes par un écart d’au moins deux. Les $k$ premiers termes de $v$ ont donc pour somme $U_k$. Cela contredit $D_k<0$.

Tous les $D_k$ sont donc positifs ou nuls. Q1.2 donne

$$\boxed{(s'_{n-1},\ldots,s'_1)\preceq(n-2,n-3,\ldots,0)}.$$

**Récurrence.** Au début du passage d’indice $i$, seules les paires entre les $i$ premiers sommets restent à orienter. Leurs scores actifs sont les nombres de victoires restant à leur attribuer. La propriété démontrée assure qu’ils sont entiers, croissants, non négatifs et au plus égaux à $i-1$. Les lignes 2 et 3 orientent exactement une fois chaque paire active contenant $x_i$ et décomptent les victoires obtenues par ses adversaires.

Le passage de $M$ à $Q^{-1}MQ$ renumérote simultanément les deux extrémités des arcs suivant le tri $sQ$. Si $Q=Q(\sigma)$, le nouveau coefficient d’indices $(j,\ell)$ est $M_{\sigma(j),\sigma(\ell)}$. Les résultats déjà attribués sont donc préservés. La propriété se transmet aux $i-1$ sommets restants, jusqu’au dernier sommet, dont le score résiduel est nécessairement nul par égalité des totaux. **La matrice finale représente un tournoi de score initial à permutation des indices près.**

## 4 — Schur-croissance et polygones

### Q4.1

#### Solution

Un vecteur et chacune de ses permutations se majorent mutuellement. Toute fonction Schur-croissante prend donc la même valeur sur ces vecteurs. **Elle est symétrique.**

Si un couple est majoré par un autre, Q2.6 en dimension deux fournit une matrice doublement stochastique transformant le second en premier. Complétons-la par l’identité sur les autres coordonnées. La matrice obtenue reste doublement stochastique, donc Q2.3 étend la majoration aux vecteurs complétés par les mêmes coordonnées. Toute section $f_x$ est ainsi Schur-croissante.

Réciproquement, la symétrie permet de placer toute paire de coordonnées en tête. Après un mélange de Q2.4, le nouveau couple est majoré par l’ancien d’après Q2.3 en dimension deux. Par hypothèse sur les sections, ce mélange ne peut donc augmenter $f$. D’après la construction de Q2.6, toute majoration s’obtient par de tels mélanges et des permutations. **Les deux conditions suffisent.** Pour $n=2$, la condition sur les deux arguments porte sur $f$ elle-même.

### Q4.2

#### Solution

Écrivons $G(x)=(g(x_1),\ldots,g(x_n))$. Si $y\preceq x$, Q2.6 fournit $y=xP$ avec $P$ doublement stochastique. La convexité de $g$ appliquée aux poids de la colonne $j$ donne

$$g(y_j)\le\sum_{i=1}^n P_{ij}g(x_i).$$

Ainsi $G(y)$ est inférieur ou égal à $G(x)P$ coordonnée par coordonnée. La croissance usuelle de $\phi$ entraîne

$$\phi(G(y))\le\phi(G(x)P).$$

Par Q2.3, $G(x)P\preceq G(x)$. La Schur-croissance de $\phi$ donne alors $\phi(G(x)P)\le\phi(G(x))$. On obtient **$\psi(y)\le\psi(x)$**, comme voulu.

### Q4.3

#### Solution

Les écarts angulaires successifs, pris dans le sens trigonométrique, ont pour somme $2\pi$. Si $O$ est intérieur, chaque écart est inférieur à $\pi$, sinon tous les sommets seraient dans un même demi-plan fermé de frontière passant par $O$. Les triangles $OA_iA_{i+1}$, avec $A_{n+1}=A_1$, donnent l’aire

$$\boxed{\mathcal A(\theta)=\frac12\sum_{i=1}^n\sin\theta_i}.$$

Sur $[0,\pi]$, la fonction $-\sin$ est convexe car sa dérivée seconde est le sinus. La somme des coordonnées est croissante au sens usuel et Schur-croissante, car deux vecteurs comparables ont même somme. Q4.2, dont la preuve vaut sur un intervalle stable par moyennes, montre que $-\mathcal A$ est Schur-croissante. **L’aire est Schur-décroissante.**

### Q4.4

#### Solution

Par le raisonnement de Q1.3, le vecteur constant $\bar\theta=(2\pi/n)e$ est majoré par tout vecteur d’écarts admissible. Si un écart vaut $\pi$, le côté correspondant est un diamètre et le triangle associé est d’aire nulle. La formule de Q4.3 s’étend donc à ce cas. Pour des écarts dans $[0,\pi]$, la Schur-décroissance donne le maximum en $\bar\theta$, avec égalité seulement pour des écarts égaux par stricte concavité du sinus.

La formule d’aire reste valable pour un centre extérieur en utilisant les aires orientées. En effet, l’aire est la demi-somme des déterminants des rayons consécutifs, car le changement d’origine dans cette somme ajoute des termes qui se télescopent.

Si un écart $\alpha$ dépasse $\pi$, choisissons un autre écart $\beta$. La somme des deux est strictement inférieure à $2\pi$ car $n\ge3$. Remplaçons-les par leur moyenne $b=(\alpha+\beta)/2$. Le gain d’aire est

$$\mathcal A_{\mathrm{nouvelle}}-\mathcal A_{\mathrm{ancienne}}=\sin b\left(1-\cos\frac{\alpha-\beta}{2}\right).$$

Comme $0<b<\pi$ et $0<\alpha-\beta<2\pi$, ce gain est strictement positif. Tous les écarts sont désormais inférieurs à $\pi$. Ainsi **seul le polygone régulier, à rotation près, maximise l’aire**, et

$$\boxed{\mathcal A_{\max}=\frac n2\sin\frac{2\pi}{n}}.$$

### Q4.5

#### Solution

Le polygone circonscrit est l’intersection des demi-plans $X\cdot A_i\le1$, en identifiant chaque point à son vecteur depuis $O$. Les écarts entre normales successives sont inférieurs à $\pi$. Sinon, la direction médiane d’un tel écart ferait avec chaque normale un angle d’au moins $\pi/2$. Toute la demi-droite issue de $O$ dans cette direction satisferait les contraintes, ce qui contredirait le caractère borné du polygone.

Pour $0\le r\le1$, tout le cercle est conservé et $h_r=2\pi r$. Pour $r>1$, posons

$$\alpha_r=\arccos(1/r).$$

Considérons le secteur entre $OA_i$ et $OA_{i+1}$. Pour un point à l’angle $u$ depuis $OA_i$, la normale la plus proche est l’une de ces deux directions. Sa distance angulaire est $d=\min(u,\theta_i-u)$. Le plus grand produit scalaire avec une normale vaut $r\cos d$, par décroissance du cosinus sur $[0,\pi]$. Ce point est donc dans le polygone si et seulement si chacune des deux distances est au moins $\alpha_r$.

Notons $z_+=\max(z,0)$. L’arc conservé a pour longueur $r(\theta_i-2\alpha_r)_+$. Ainsi, pour $r>1$,

$$\boxed{h_r(\theta)=r\sum_{i=1}^n(\theta_i-2\alpha_r)_+}.$$

La partie positive d’une fonction affine est convexe. Par Q4.2 appliquée à la somme, cette expression définit un **prolongement Schur-croissant sur $\mathbb R^n$**. Pour les rayons inférieurs ou égaux à un, le prolongement constant convient.

### Q4.6

#### Solution

À $n$ fixé, Q1.3 et Q4.5 donnent $h_r(\bar\theta)\le h_r(\theta)$ pour tout rayon. En coordonnées polaires, la longueur $h_r$ inclut déjà le facteur $r$ de l’élément d’aire. Le bord du polygone, réunion finie de segments, ne modifie pas les intégrales. Ainsi

$$J(\theta)=\int_0^{+\infty}r^2 h_r(\theta)\,\mathrm dr,$$

$$\mathcal A(\theta)=\int_0^{+\infty}h_r(\theta)\,\mathrm dr.$$

Les poids $r^2$ et $1$ étant positifs ou nuls, les deux intégrales respectent la comparaison des longueurs. **Le polygone régulier circonscrit minimise à la fois le moment et l’aire.** Si les écarts ne sont pas tous égaux, le plus grand, noté $\theta_*$, dépasse $2\pi/n$. Pour tout rayon de l’intervalle

$$I=\left]\frac1{\cos(\pi/n)},\,\frac1{\cos(\theta_*/2)}\right[,$$

le régulier ne conserve aucun arc tandis que l’écart maximal en conserve un de longueur strictement positive. Les deux minima sont donc stricts à rotation près.

Pour les calculer, découpons le régulier en $2n$ triangles rectangles de hauteur $1$ et de base $t=\tan(\pi/n)$. Dans chacun, la distance radiale maximale à l’angle $u$ depuis la normale vaut $1/\cos u$. On en déduit

$$\boxed{\mathcal A_{\min}=nt},$$

$$J_{\min}=\frac n2\int_0^{\pi/n}\frac{\mathrm du}{\cos^4 u}.$$

Avec le changement de variable $v=\tan u$, l’intégrande devient $(1+v^2)\,\mathrm dv$, d’où

$$\boxed{J_{\min}=\frac n2\left(t+\frac{t^3}{3}\right)}.$$

## Bilan

La majoration équivaut à l’action d’une matrice doublement stochastique et à l’appartenance à l’enveloppe convexe des permutations du vecteur initial. Les transferts entiers permettent de réaliser tous les profils de coloration majorés par un profil réalisable. Les scores possibles des tournois sont exactement les vecteurs d’entiers naturels majorés par $(n-1,\ldots,0)$.

Pour un nombre fixé de côtés, l’égalité des angles au centre maximise l’aire inscrite et minimise l’aire et le moment de rotation circonscrits.
