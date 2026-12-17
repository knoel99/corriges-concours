# ENS MP — Mathématiques-informatique 2005 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve ULC 523 comporte 26 questions en quatre heures. Elle étudie la **majoration** des vecteurs. Les préliminaires et les matrices doublement stochastiques en donnent trois lectures, par sommes partielles, par transferts et par combinaisons convexes de permutations. Les applications portent sur les colorations, les tournois et les polygones.

On travaille avec des vecteurs lignes de taille $n\ge 2$. On note $e_i$ le vecteur de base de rang $i$ et $e$ le vecteur dont toutes les coordonnées valent 1.

Le tri décroissant de $z$ est noté $z^\downarrow$. Les vecteurs déjà triés dans ce sens forment $\mathbb D^n$.

On note $S_k(z)$ la somme des $k$ premières coordonnées de $z$ dans leur ordre actuel. Par convention $S_0(z)=0$. On pose

$$L_k(z)=S_k(z^\downarrow).$$

Cette somme des $k$ plus grandes coordonnées est le maximum des sommes sur les parties à $k$ indices. En effet, remplacer un terme retenu par un terme plus grand ne diminue pas la somme. Ainsi $y\preccurlyeq x$ signifie que $L_k(y)\le L_k(x)$ à chaque rang, avec égalité au dernier.

## 1 — Préliminaires

### Q1.1

#### Solution

La réflexivité et la transitivité résultent des comparaisons des $L_k$. Deux vecteurs qui se majorent mutuellement ont les mêmes $L_k$. Par différences successives,

$$z_k^\downarrow=L_k(z)-L_{k-1}(z).$$

Les deux vecteurs triés sont donc égaux. Dans $\mathbb D^n$, ils coïncident avec les vecteurs initiaux, d’où l’antisymétrie. Dans $\mathbb R^n$, les vecteurs distincts $e_1$ et $e_2$ ont le même tri et se majorent mutuellement. **La relation est un ordre sur $\mathbb D^n$. Sur $\mathbb R^n$, l’antisymétrie échoue.**

### Q1.2

#### Solution

Notons $B_m(z)$ la somme des $m$ plus petites coordonnées. Pour tout $m$ de 1 à $n$,

$$B_m(z)=S_n(z)-L_{n-m}(z).$$

À totaux égaux, soustraire les sommes de tête aux totaux renverse les inégalités, et l’opération est réversible. Ainsi $y\preccurlyeq x$ équivaut à **l’égalité des totaux** assortie, pour chaque $k$ de 0 à $n-2$, de l’inégalité

$$\boxed{B_{k+1}(y)\ge B_{k+1}(x)}.$$

C’est la condition de l’énoncé puisque

$$B_{k+1}(z)=\sum_{i=0}^{k} z^\downarrow_{n-i}.$$

### Q1.3

#### Solution

Pour $1\le k<n$, la moyenne des $k$ plus grandes coordonnées domine celle des autres, donc la moyenne générale, qui vaut 1. Ainsi $L_k(x)\ge k$. Or $L_k(e)=k$ et les deux totaux valent $n$. Il vient

$$\boxed{e\preccurlyeq x}.$$

Le même argument donne, pour tout vecteur $z$ de moyenne $\bar z$, la relation $\bar z e\preccurlyeq z$.

## 2 — Matrices doublement stochastiques

### Q2.1

#### Solution

Les conditions sur les sommes des lignes et des colonnes s’écrivent respectivement

$$P e^{\mathsf T}=e^{\mathsf T},$$

$$eP=e.$$

La première égalité fournit un vecteur propre non nul pour **la valeur propre 1**. Les deux égalités se conservent par produit, par associativité. Les coefficients de $P_1P_2$ sont des sommes de produits de réels positifs ou nuls. **Le produit est donc doublement stochastique.**

### Q2.2

#### Solution

Par hypothèse, $eP\preccurlyeq e$. Sa plus grande coordonnée vaut au plus 1 et sa somme vaut $n$. Il faut donc que $eP=e$, ce qui règle les colonnes.

Pour chaque $i$, la ligne $e_iP$ est majorée par $e_i$. Sa somme vaut donc 1 et sa plus petite composante est positive ou nulle par Q1.2, car le minimum de $e_i$ est nul. **Les trois conditions sont vérifiées.**

### Q2.3

#### Solution

Choisissons des matrices de permutation $U,V$ telles que $xU=x^\downarrow$ et $yV=y^\downarrow$. Alors

$$y^\downarrow=x^\downarrow U^{-1}PV.$$

La matrice $P'=U^{-1}PV$ est doublement stochastique par Q2.1. Fixons $k<n$ et posons $a_i=\sum_{j=1}^k P'_{ij}$. Chaque $a_i$ est compris entre 0 et 1 par la condition sur les lignes. Les colonnes donnent $\sum_i a_i=k$.

Notons $I$ l’ensemble des $k$ premiers indices et $J$ son complémentaire. Les poids vérifient donc

$$\sum_{i\in I}(1-a_i)=\sum_{i\in J} a_i.$$

Or $L_k(y)=\sum_i a_i x_i^\downarrow$. En utilisant la dernière identité pour retrancher le seuil $x_k^\downarrow$, on obtient

$$
L_k(x)-L_k(y)=
\sum_{i\in I}(1-a_i)(x_i^\downarrow-x_k^\downarrow)
+\sum_{i\in J} a_i(x_k^\downarrow-x_i^\downarrow).
$$

Les deux sommes sont positives ou nulles. Le total est conservé puisque $Pe^{\mathsf T}=e^{\mathsf T}$. Ainsi **$y\preccurlyeq x$**.

### Q2.4

#### Solution

Soit $Q$ la matrice qui échange les indices $i$ et $j$. La combinaison $xT=\lambda x+(1-\lambda)xQ$ laisse les autres coordonnées fixes et donne

$$\boxed{(xT)_i=\lambda x_i+(1-\lambda)x_j},$$

$$\boxed{(xT)_j=(1-\lambda)x_i+\lambda x_j}.$$

La somme des deux coordonnées est conservée.

### Q2.5

#### Solution

Nous utiliserons seulement le fait que $y$ est décroissant et que, **dans l’ordre courant de $x$**, les écarts

$$D_k=S_k(x)-S_k(y)$$

sont positifs ou nuls, avec $D_n=0$. Ces conditions sont vérifiées au départ.

Soit $i$ le premier indice où les vecteurs diffèrent. Comme $D_{i-1}=0$, on a $x_i>y_i$. L’égalité des totaux assure l’existence d’un premier indice $j$ après $i$ tel que $x_j<y_j$. Posons

$$\delta=\min(x_i-y_i,y_j-x_j).$$

Comme $y_i\ge y_j$, la différence $x_i-x_j$ majore la somme des deux écarts positifs intervenant dans ce minimum. Prenons pour $Q$ la matrice de la transposition des indices $i,j$ et pour paramètre

$$\boxed{\lambda=1-\frac{\delta}{x_i-x_j}}.$$

Posons $T_1=\lambda I+(1-\lambda)Q$ et $x'=xT_1$. D’après Q2.4, on retranche $\delta$ à $x_i$ et on l’ajoute à $x_j$. Au moins une de ces deux coordonnées atteint sa cible. Aucune coordonnée déjà exacte n’a été modifiée.

Pour $i\le k<j$, on a $D_k\ge x_i-y_i$ par définition de $j$. Ces écarts diminuent de $\delta$ et restent positifs ou nuls. Les autres sont inchangés. Le tri décroissant de $x'$ ne diminue aucune de ses sommes de tête. Ainsi **$y\preccurlyeq x'$ et le nombre de coordonnées exactes augmente strictement**.

### Q2.6

#### Solution

Si $y\preccurlyeq x$, partons de $x^\downarrow$ et visons $y^\downarrow$. La preuve de Q2.5 conserve les inégalités de sommes dans l’ordre courant. On peut donc la répéter **sans trier de nouveau**. À chaque opération une coordonnée au moins est fixée définitivement. Dès que $n-1$ coordonnées conviennent, la dernière est imposée par la somme.

Avec les permutations de Q2.3, on obtient, en autorisant le produit vide,

$$y=xUT_1\cdots T_m V^{-1}.$$

Chaque $T_\ell$ est doublement stochastique comme combinaison convexe de deux matrices de permutation. Q2.1 donne la même propriété pour le produit total $P$. La réciproque est Q2.3. Ainsi **$y\preccurlyeq x$ équivaut à l’existence d’une matrice doublement stochastique $P$ telle que $y=xP$**.

### Q2.7

#### Solution

Les données vérifient les hypothèses de Q2.5. Les indices Python commencent à zéro. On raisonne en arithmétique exacte, obtenue par exemple avec des entrées de type `Fraction` pour des rationnels.

```python
def Transf(x, y):
    n = len(x)
    i = next(k for k in range(n) if x[k] != y[k])
    j = next(k for k in range(i + 1, n) if x[k] < y[k])
    delta = min(x[i] - y[i], y[j] - x[j])
    part = delta / (x[i] - x[j])
    T = [[int(a == b) for b in range(n)] for a in range(n)]
    T[i][i] = T[j][j] = 1 - part
    T[i][j] = T[j][i] = part
    return T
```

Les deux recherches aboutissent et le dénominateur est strictement positif par Q2.5. La variable `part` vaut $1-\lambda$. La matrice renvoyée réalise donc **un transfert de Q2.5**. Dans le modèle des opérations arithmétiques à coût constant, l’écriture de la matrice dense prend $\Theta(n^2)$ en temps et en espace.

### Q2.8

#### Solution

Une permutation de produit non nul choisit dans chaque colonne un coefficient non nul, tous les indices de ligne choisis étant distincts. Supposons qu’il existe un rectangle nul de taille $s\times t$ avec $s+t=n+1$. Ses $t$ colonnes ne disposent que de $t-1$ lignes hors du rectangle. **Tout produit est alors nul.**

Réciproquement, supposons qu’aucun tel rectangle n’existe. Pour un ensemble $J$ de colonnes, notons $N(J)$ l’ensemble des lignes contenant un coefficient non nul dans au moins une de ces colonnes. On a nécessairement

$$|N(J)|\ge |J|,$$

car sinon on pourrait prendre $n+1-|J|$ lignes nulles sur $J$.

Montrons par récurrence que cette condition permet la sélection cherchée. C’est immédiat pour une seule colonne. Supposons le résultat établi aux tailles inférieures à $n$.

**Cas d’égalité.** Supposons qu’une partie propre non vide $J$ vérifie $|N(J)|=|J|$. Dans le carré formé par ces colonnes et les lignes de $N(J)$, toute sous-famille de colonnes conserve toutes ses lignes disponibles. La condition y est donc satisfaite.

Pour toute partie $K$ des autres colonnes, la condition appliquée à $J\cup K$ donne

$$|N(K)\setminus N(J)|\ge |K|.$$

Le carré complémentaire vérifie donc lui aussi la condition. On réunit les deux sélections fournies par récurrence.

**Cas strict.** Sinon, pour chaque partie propre non vide, le nombre de lignes disponibles dépasse strictement celui des colonnes choisies. Choisissons un coefficient non nul dans la première colonne et supprimons sa ligne et sa colonne. Chaque ensemble non vide de colonnes restantes perd au plus une ligne disponible, donc la condition subsiste. La récurrence complète la sélection.

On a construit une permutation de produit non nul en l’absence de rectangle interdit. **L’équivalence en résulte par contraposition.**

### Q2.9

#### Solution

Supposons que $P$ contienne le rectangle nul de Q2.8. Ses $t$ colonnes auraient une masse totale $t$. Celle-ci serait portée par $t-1$ lignes, chacune de masse 1, ce qui est impossible par positivité. Q2.8 donne donc une permutation $\sigma$ pour laquelle

$$\boxed{\prod_{i=1}^n P_{\sigma(i),i}>0}.$$

Le minimum $c$ des termes choisis est strictement positif et vaut au plus 1. La matrice $P-cQ(\sigma)$ est à coefficients positifs ou nuls et toutes ses sommes de lignes et de colonnes valent $1-c$. Pour $c\ne 1$, on peut prendre

$$\boxed{\mu=1-c},$$

$$\boxed{R=\frac{P-cQ(\sigma)}{1-c}}.$$

Alors $R$ est doublement stochastique. Si $c=1$, les sommes de lignes imposent $P=Q(\sigma)$.

### Q2.10

#### Solution

Soit $p$ le nombre de coefficients strictement positifs de $P$. Il y en a au moins un par ligne. Si $p=n$, chaque ligne et chaque colonne en contient exactement un, égal à 1. Une seule permutation suffit.

Si $p>n$, Q2.9 donne

$$P=cQ(\sigma)+(1-c)R$$

avec $0<c<1$. Les zéros de $P$ subsistent dans $R$ et au moins un coefficient qui valait $c$ devient nul. Par récurrence sur $p$, il suffit donc d’au plus $p-n+1$ permutations, en comptant celle de la dernière étape.

Les poids sont positifs et de somme 1, puisque chaque étape est une combinaison convexe. Comme $p\le n^2$, il vient

$$\boxed{P=\sum_{\ell=1}^{k}\alpha_\ell Q_\ell},$$

$$\boxed{k\le n^2-n+1}.$$

### Q2.11

#### Solution

Q2.6 et Q2.10 donnent **l’enveloppe convexe des permutations de $x$**. Réciproquement, toute combinaison convexe de ces vecteurs s’écrit $xP$ avec $P$ combinaison convexe des matrices de permutation correspondantes, donc doublement stochastique.

Pour $x=(1,0,3)$, les deux inégalités portent sur le maximum et la somme des deux plus grandes coordonnées. À somme 4, elles imposent exactement que le maximum soit au plus égal à 3 et le minimum au moins 0. C’est la section du cube $[0,3]^3$ par le plan de somme 4.

Dans le plan de projection de la figure 1, prenons les vecteurs unitaires $(-1,1,0)/\sqrt2$ vers la droite et $(-1,-1,2)/\sqrt6$ vers le haut. Ils sont orthogonaux entre eux et à $(1,1,1)$. Pour $y=(a,b,c)$ dans la section, ses coordonnées projetées vérifient

$$\sqrt2 X=b-a,$$

$$\sqrt6 Y=3c-4.$$

| Sommet | Vecteur | $\sqrt2 X$ | $\sqrt6 Y$ |
| --- | --- | ---: | ---: |
| A | $(1,0,3)$ | $-1$ | $5$ |
| B | $(0,1,3)$ | $1$ | $5$ |
| C | $(0,3,1)$ | $3$ | $-1$ |
| D | $(1,3,0)$ | $2$ | $-4$ |
| E | $(3,1,0)$ | $-2$ | $-4$ |
| F | $(3,0,1)$ | $-3$ | $-1$ |

```text
          A─────────B
        ╱             ╲
      ╱                 ╲
    ╱          O          ╲
  F                         C
    ╲                     ╱
      E─────────────────D
```

Relier les sommets dans l’ordre du tableau et refermer en A, le point $x$ du sujet. Deux sommets consécutifs saturent une même contrainte du cube. **L’ensemble est l’hexagone plein, bord compris.**

## 3 — Applications aux graphes · Colorations des arêtes d’un graphe

### Q3.1

#### Solution

Chaque sommet a au plus deux arêtes incidentes, de couleurs distinctes s’il y en a deux. Les composantes non réduites à un sommet sont donc des chemins ou des cycles alternés. Un cycle contient autant d’arêtes de chaque couleur. Sur un chemin, l’écart des effectifs vaut 0 ou $\pm1$.

Comme $p_1>p_2$, il existe un chemin ayant une arête de plus de couleur 1. Échanger les deux couleurs sur cette composante préserve la coloration et donne **les effectifs $(p_1-1,p_2+1)$**.

### Q3.2

#### Solution

Posons $d=q_j-q_i$. Par intégralité, $d\ge1$. Dans Q2.4, prenons la transposition des indices $i,j$ et le paramètre $\lambda=1-1/d$.

La quantité transférée de $j$ vers $i$ vaut $(1-\lambda)d$, soit exactement une unité. La matrice de cette transformation étant doublement stochastique, Q2.3 donne

$$\boxed{q-e_j+e_i\preccurlyeq q}.$$

Si $d=1$, on a simplement échangé les deux valeurs.

### Q3.3

#### Solution

En renommant les couleurs, partons des effectifs $p^\downarrow$ et visons $q^\downarrow$, que l’on note désormais $q$. Soit $u$ le vecteur courant. Comme en Q2.5, maintenons $S_k(u)\ge S_k(q)$ à tout rang et l’égalité des totaux.

Tant que la cible n’est pas atteinte, soit $i$ le premier indice d’écart et $j$ le premier indice de déficit qui le suit. Comme en Q2.5, on a $u_i>q_i$ et $u_j<q_j$. Par intégralité et décroissance de la cible,

$$u_i-u_j\ge 2.$$

Dans le sous-graphe des seules couleurs $i,j$, appliquons Q3.1. Les autres couleurs sont intactes, donc la coloration complète reste valable.

On réalise ainsi le même transfert unitaire qu’en Q3.2, qui demande seulement $u_i>u_j$. Il diminue d’une unité les seuls écarts de sommes de rang $i$ à $j-1$, tous au moins égaux à 1.

L’entier $\sum_\ell |u_\ell-q_\ell|$ diminue de 2 à chaque étape. On atteint donc la cible triée. Une dernière permutation des noms des couleurs rétablit l’ordre initialement demandé. **Le graphe est $(q_1,\ldots,q_n)$-colorable.**

## 3 — Applications aux graphes · Tournois

### Q3.4

#### Solution

Orientons l’arête de $x_i$ vers $x_j$ si et seulement si $i<j$. Chaque paire reçoit une orientation unique et $x_i$ gagne contre les $n-i$ sommets suivants. Le score est donc

$$\boxed{s=(n-1,n-2,\ldots,1,0)}.$$

### Q3.5

#### Solution

Notons $C_k=\binom{k}{2}$ et $v_n=(n-1,\ldots,0)$. Tout groupe de $k$ sommets remporte exactement $C_k$ victoires internes, auxquelles peuvent s’ajouter des victoires extérieures. En prenant les $k$ scores les plus faibles,

$$B_k(s)\ge C_k.$$

Or $B_k(v_n)=C_k$ et les deux totaux valent $C_n$, chaque paire fournissant une victoire. Par Q1.2,

$$\boxed{s\preccurlyeq v_n}.$$

### Q3.6

#### Solution

**Avant le tri.** Posons $d=s_n$. Par l’hypothèse et Q1.2, $S_k(s)\ge C_k$ pour tout $k$, avec égalité au dernier rang. De plus $0\le d\le n-1$.

Le sommet $n$ bat les $d$ premiers adversaires et perd contre les autres. Notons $H$ l’ensemble des adversaires qui le battent, d’indices $d+1$ à $n-1$. Pour chacun des sommets restants, le score à réaliser dans le tournoi réduit est

$$t_j=s_j-\mathbf 1_H(j).$$

Pour $1\le k<n$, on a

$$S_k(t)=S_k(s)-\max(0,k-d).$$

Si $k\le d$, cette somme est donc au moins $C_k$. Si $k>d$, on utilise $s_{k+1}\le d$ et l’on obtient

$$S_k(t)\ge C_{k+1}-d-(k-d).$$

Le membre de droite vaut $C_k$ puisque $C_{k+1}-C_k=k$. Enfin, le total des restes est $C_n-d-(n-1-d)$, soit $C_{n-1}$.

**Après le tri.** Soit $u=(s'_1,\ldots,s'_{n-1})$ le tri croissant de $t$. Posons

$$F_k=S_k(u)-C_k.$$

Les valeurs aux deux extrémités $F_0$ et $F_{n-1}$ sont nulles. Supposons le minimum négatif et notons $k$ le premier rang où il est atteint. Les inégalités $F_k<F_{k-1}$ et $F_k\le F_{k+1}$ donnent

$$u_k<k-1,$$

$$u_{k+1}\ge k.$$

Il y aurait donc un saut strictement supérieur à 1. Or pour $p<q$, la croissance de $s$ impose $t_p\le t_q+1$. Aucun des $k$ plus petits restes ne pourrait alors avoir été précédé dans $t$ par l’un des autres.

Les $k$ premiers termes de $t$ seraient donc déjà les $k$ plus petits. Leur somme vaudrait $C_k+F_k$, strictement inférieure à $C_k$, en contradiction avec la minoration avant tri. Ainsi tous les $F_k$ sont positifs ou nuls, d’où, par Q1.2,

$$\boxed{(s'_{n-1},\ldots,s'_1)\preccurlyeq v_{n-1}}.$$

**Itération.** Au départ, $M$ est nulle et les demandes de victoires sont les scores donnés. Conservons la propriété suivante au début de chaque tour d’indice $i$.

Les paires encore à orienter sont exactement celles qui relient deux des $i$ sommets actifs. Le vecteur des demandes résiduelles de ces sommets est trié par ordre croissant et majoré par $v_i$. Pour chacun d’eux, la somme de la demande résiduelle et des victoires déjà inscrites vaut son score initial transporté par les tris.

Les lignes 2 et 3 orientent exactement une fois chaque paire encore libre contenant $i$. Le sommet $i$ obtient toutes ses victoires manquantes. Les adversaires vainqueurs voient chacun leur demande diminuée de 1. Le calcul précédent s’applique avec $i$ à la place de $n$.

Le remplacement de $M$ par $Q^{-1}MQ$ permute simultanément ses deux indices suivant le même changement de noms que $sQ$.

En effet, si $Q=Q(\sigma)$, la nouvelle case d’indices $a,b$ est l’ancienne case d’indices $\sigma(a),\sigma(b)$. Les sommets déjà traités sont fixés.

L’invariant est donc conservé. Pour un seul sommet actif, la demande restante est nulle. La diagonale est restée nulle et chaque paire a reçu un seul arc. **Les sommes des lignes de la matrice finale donnent les scores initiaux à permutation près.**

## 4 — Schur-croissance et polygones

### Q4.1

#### Solution

Les vecteurs $x$ et $xQ$ ont le même tri pour toute matrice de permutation $Q$. Chacun majore donc l’autre. Une fonction Schur-croissante prend la même valeur sur eux, donc **elle est symétrique**.

Si un couple est majoré par un autre, Q2.6 fournit une matrice doublement stochastique d’ordre 2 qui transforme le second en le premier. En complétant par l’identité sur les autres coordonnées, on obtient une matrice doublement stochastique d’ordre $n$. Par Q2.3, la majoration est conservée en adjoignant les mêmes coordonnées aux deux couples. Toute restriction $f_x$ est donc Schur-croissante.

Réciproquement, supposons $f$ symétrique et Schur-croissante en ses deux premiers arguments. Par symétrie, cette propriété vaut pour tout couple de positions. Un mélange de Q2.4 remplace un couple par un couple qu’il majore, donc ne fait pas croître $f$. D’après la construction de Q2.6, on passe d’un vecteur à tout vecteur qu’il majore par des permutations et de tels mélanges. **Cela prouve la Schur-croissance de $f$.** Pour $n=2$, la restriction est la fonction elle-même.

### Q4.2

#### Solution

Notons $G(z)=(g(z_1),\ldots,g(z_n))$. Si $x\preccurlyeq y$, écrivons $x=yP$ par Q2.6. Chaque colonne de $P$ fournit des poids positifs ou nuls de somme 1. La convexité donne

$$g(x_j)\le \sum_{i=1}^n P_{ij}g(y_i).$$

La croissance usuelle de $\phi$ entraîne $\psi(x)\le\phi(G(y)P)$. Or $G(y)P\preccurlyeq G(y)$ par Q2.3. La Schur-croissance de $\phi$ donne ensuite $\phi(G(y)P)\le\psi(y)$. Ainsi **$\psi$ est Schur-croissante**.

### Q4.3

#### Solution

Les $\theta_i$ sont les écarts angulaires successifs dans le sens trigonométrique, de somme $2\pi$. Un écart d’au moins $\pi$ placerait tous les sommets dans un même demi-plan fermé bordé par la droite d’un diamètre. Comme $O$ est intérieur, chaque écart est donc strictement inférieur à $\pi$. Les triangles joignant $O$ aux côtés du polygone le recouvrent sans chevauchement de leurs intérieurs. Son aire vaut

$$\boxed{A(\theta)=\frac12\sum_{i=1}^n\sin\theta_i}.$$

La fonction $-\sin$ est convexe sur $[0,\pi]$. La somme des coordonnées est croissante et constante à total fixé, donc Schur-croissante. La preuve de Q4.2 s’applique sur cet intervalle, stable par moyenne pondérée. Ainsi $-A$ est Schur-croissante, donc **$A$ est Schur-décroissante** sur les angles considérés.

### Q4.4

#### Solution

**Aire orientée.** Justifions la formule d’aire même lorsque $O$ n’est pas intérieur. En posant $v_i=\overrightarrow{OA_i}$ et $v_{n+1}=v_1$, on triangule depuis $A_1$. En développant les déterminants des couples $(v_i-v_1,v_{i+1}-v_1)$, les termes contenant $v_1$ se regroupent en les deux côtés extrêmes. On trouve

$$2A=\sum_{i=1}^n\det(v_i,v_{i+1}).$$

Chaque déterminant vaut $\sin\theta_i$, avec son signe.

**Centre intérieur ou sur le bord.** Si tous les écarts sont inférieurs ou égaux à $\pi$, la stricte concavité du sinus sur $[0,\pi]$ donne, en prenant la moyenne des angles,

$$A(\theta)\le\frac n2\sin\frac{2\pi}{n}.$$

L’égalité exige que tous les écarts soient égaux.

**Centre extérieur.** Si un écart $a$ dépasse $\pi$, choisissons un autre écart $b$. Il reste au moins un angle positif, donc $a+b<2\pi$. Remplaçons $a,b$ par leur moyenne commune. L’augmentation d’aire vaut

$$\Delta A=\sin\frac{a+b}{2}\left(1-\cos\frac{a-b}{2}\right).$$

Elle est strictement positive et tous les nouveaux écarts sont inférieurs à $\pi$. La borne précédente est donc stricte dans ce cas. **Seul le polygone régulier, à rotation près, atteint le maximum**

$$\boxed{A_{\max}=\frac n2\sin\frac{2\pi}{n}}.$$

### Q4.5

#### Solution

Les côtés du polygone circonscrit sont tangents au cercle unité aux points $A_i$ de la figure 5. Le polygone est donc l’intersection des demi-plans $\overrightarrow{OA_i}\cdot\overrightarrow{OM}\le 1$. Les normales unitaires successives ont des écarts strictement inférieurs à $\pi$. En effet, si un écart atteignait ou dépassait $\pi$, sa direction médiane ferait un angle au moins droit avec chaque normale. La demi-droite issue de $O$ dans cette direction vérifierait toutes les inégalités, en contradiction avec le caractère borné du polygone.

Pour $0\le r\le1$, le cercle entier est admis et $h_r=2\pi r$. Pour $r>1$, posons

$$\beta=\arccos(1/r).$$

À distance angulaire $u$ de la normale, le produit scalaire vaut $r\cos u$. Il est au plus égal à 1 si et seulement si $u\ge\beta$, en mesurant cette distance dans $[0,\pi]$.

Entre deux normales successives, la plus proche est l’une des deux, puisque tout trajet angulaire vers une autre normale passe par une extrémité de l’intervalle. On retranche donc $\beta$ à chaque extrémité et on conserve une longueur nulle si les exclusions se recouvrent. Avec $t_+=\max(t,0)$,

$$\boxed{h_r(\theta)=r\sum_{i=1}^n(\theta_i-2\beta)_+}.$$

La fonction $t\mapsto r(t-2\beta)_+$ est convexe comme maximum de deux fonctions affines. Q4.2 appliquée à la somme montre que **$h_r$ est Schur-croissante**. Cette formule pour $r>1$ et la constante pour $r\le1$ définissent les prolongements à $\mathbb R^n$ demandés.

### Q4.6

#### Solution

Notons $J$ le moment demandé. En coordonnées polaires, $h_r$ intègre déjà le facteur $r$ de l’élément d’aire sur les directions admissibles. Le bord ne contribue pas aux intégrales. On obtient

$$J=\int_0^\infty r^2 h_r(\theta)\,dr,$$

$$A=\int_0^\infty h_r(\theta)\,dr.$$

Les intégrandes s’annulent au-delà du sommet le plus éloigné de $O$. D’après Q1.3, le vecteur constant $\theta^*=(2\pi/n)e$ est majoré par tout vecteur d’angles admissible. Q4.5 donne donc $h_r(\theta^*)\le h_r(\theta)$ pour tout rayon. L’intégration donne les deux minima pour le polygone régulier.

Si les angles diffèrent, l’un dépasse $2\pi/n$. Pour $r_*=1/\cos(\pi/n)$, le seuil $2\beta$ vaut précisément $2\pi/n$. La longueur conservée est nulle pour le polygone régulier et strictement positive pour l’autre. La différence reste strictement positive sur un intervalle autour de ce rayon par continuité. Les deux intégrales sont donc strictement plus grandes. **À nombre de côtés fixé, le polygone régulier est l’unique minimiseur des deux quantités, à rotation près.**

Pour calculer les valeurs, posons $\alpha=\pi/n$ et $t=\tan\alpha$.

Dans l’un des $n$ secteurs centrés sur une normale, prenons pour origine des angles cette normale. Le rayon maximal à l’angle $u$ est $1/\cos u$ pour $|u|\le\alpha$. L’intégration radiale puis le changement de variable $v=\tan u$ donnent

$$A_{\min}=\frac n2\int_{-\alpha}^{\alpha}\frac{du}{\cos^2 u},$$

$$\boxed{A_{\min}=nt},$$

$$J_{\min}=\frac n4\int_{-t}^{t}(1+v^2)\,dv,$$

$$\boxed{J_{\min}=\frac n2\left(t+\frac{t^3}{3}\right)}.$$

## Bilan

La majoration caractérise les vecteurs obtenus par mélanges de deux coordonnées, ou encore par combinaisons convexes de permutations. Les transferts entiers permettent de réaliser les effectifs de couleurs prescrits. Les scores d’un tournoi sont exactement les vecteurs d’entiers naturels majorés par $(n-1,\ldots,0)$. Enfin, à nombre de côtés fixé, le polygone régulier maximise l’aire inscrite et minimise l’aire et le moment de rotation circonscrits.
