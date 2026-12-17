# ENS MP-PC — Mathématiques-informatique 2005 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

La majoration compare la répartition des composantes de vecteurs ayant même somme. L’épreuve ULC 523 dure quatre heures. Elle est commune aux ENS de Paris, Lyon et Cachan en MP, et à celles de Paris et Lyon en PC, dans les groupes I indiqués par l’énoncé. Elle comporte 26 questions.

- Les préliminaires donnent deux façons de lire la relation, par les plus grandes composantes ou par les plus petites.
- La partie matricielle établit l’équivalence avec les mélanges doublement stochastiques. Elle aboutit à la décomposition de Birkhoff et au tracé d’un hexagone.
- Les applications aux graphes demandent de transformer une coloration, puis de construire un tournoi à partir de ses scores.
- Les dernières questions utilisent la convexité et les coordonnées polaires pour résoudre des problèmes d’aire et de moment de rotation.

Les préliminaires et les premiers calculs matriciels se traitent directement. Les étapes qui demandent le plus de rédaction sont les récurrences de Q2.8 et Q3.6 et le passage du polygone inscrit au polygone circonscrit. En travaillant cette annale, on peut chercher chaque question avant d’ouvrir sa première indication, puis reprendre le calcul avec l’indication suivante si nécessaire.

On garde les vecteurs lignes de l’énoncé. La notation $x^\downarrow$ désigne le réarrangement décroissant de $x$ et $S_k(x)=\sum_{i=1}^k x_i^\downarrow$ la plus grande somme de $k$ coordonnées. La majoration $y\preccurlyeq x$ exige la même somme totale et les inégalités $S_k(y)\le S_k(x)$ pour les préfixes propres.

## 1 — Préliminaires

**Rappel de cours.** Un ordre est réflexif, antisymétrique et transitif. Les sommes partielles d’une liste en déterminent toutes les coordonnées par différences, ce qui permet de tester l’antisymétrie après avoir choisi un ordre pour la liste.

### Q1.1

> [!INDICATION]
> Chercher deux vecteurs distincts qui donnent la même liste après tri. Quelle propriété d’un ordre cela met-il en cause ?

> [!INDICATION]
> Dans l’ensemble des vecteurs décroissants, examiner ce que détermine la connaissance de toutes les sommes de préfixes.

#### Solution

La réflexivité et la transitivité découlent des comparaisons des sommes partielles, avec égalité pour la somme totale. Sur $\mathbb R^n$, les vecteurs distincts $e_1$ et $e_2$ ont même réarrangement décroissant. Ils se majorent donc mutuellement, ce qui contredit l’antisymétrie. Sur $\mathbb D^n$, deux vecteurs qui se majorent mutuellement ont les mêmes sommes partielles dans leur ordre initial. En prenant les différences successives, on obtient l’égalité de toutes leurs coordonnées. **La majoration est un ordre sur $\mathbb D^n$.**

> [!METHODE]
> Une comparaison définie par un tri ne distingue que les listes de composantes à permutation près. Pour récupérer un ordre sur les vecteurs, on fixe un représentant par classe en exigeant que ses coordonnées soient décroissantes.

### Q1.2

> [!INDICATION]
> Scinder la liste décroissante en un préfixe et le suffixe complémentaire. Où intervient l’égalité des sommes totales ?

#### Solution

Pour $0\le k\le n-2$, notons $L_k(z)=\sum_{i=0}^{k}z^\downarrow_{n-i}$ la somme des $k+1$ dernières coordonnées de $z^\downarrow$.

$$L_k(z)=S_n(z)-S_{n-k-1}(z)$$

À somme totale égale, comparer les sommes des plus grandes coordonnées revient à comparer les sommes des plus petites coordonnées complémentaires dans le sens opposé. Les longueurs $n-k-1$ parcourent exactement $1,\ldots,n-1$. Ainsi $y\preccurlyeq x$ équivaut à $S_n(y)=S_n(x)$ et aux inégalités suivantes, pour chacun des indices $k$ permis.

$$\boxed{L_k(y)\ge L_k(x)}$$

> [!METHODE]
> La somme des $k$ plus petites coordonnées est le minimum des sommes sur les sous-ensembles de $k$ indices. Une borne inférieure sur ces $k$ plus petites coordonnées s’applique donc à tout sous-ensemble de même taille. Ce point servira dans les questions sur les tournois.

### Q1.3

> [!INDICATION]
> Comparer la moyenne des $k$ plus grands termes à celle du reste de la liste, puis à la moyenne globale.

#### Solution

Pour $1\le k<n$, la moyenne des $k$ plus grandes coordonnées de $x$ est au moins celle des $n-k$ autres. Elle est donc au moins égale à la moyenne de toutes les coordonnées, soit $1$.

Ainsi $S_k(x)\ge k$ et $S_k(e)=k$. Les sommes totales valent $n$.

$$\boxed{e\preccurlyeq x}$$

> [!METHODE]
> Le même argument fonctionne pour une somme totale quelconque. Si elle vaut $s$, le vecteur constant de coordonnée $s/n$ est majoré par tous les vecteurs de cette somme, même lorsque $s$ est négatif.

## 2 — Matrices doublement stochastiques

**Rappel de cours.** Une combinaison convexe est une somme pondérée par des coefficients positifs ou nuls de somme $1$. Chaque colonne d’une matrice doublement stochastique fournit de tels poids. Les sommes des lignes contrôlent parallèlement la quantité totale de chaque coordonnée distribuée.

### Q2.1

> [!INDICATION]
> Multiplier $P$ par un vecteur de uns. De quel côté faut-il placer ce vecteur pour obtenir les sommes des lignes ?

#### Solution

Les sommes des lignes donnent $Pe^\mathsf T=e^\mathsf T$. Le vecteur colonne $e^\mathsf T$ est non nul, donc **$1$ est valeur propre de $P$**. Les sommes des colonnes donnent $eP=e$. Les deux identités sont conservées par le produit de deux matrices qui les vérifient. Le produit est aussi à coefficients positifs ou nuls. **Il est donc doublement stochastique.**

> [!PIEGE]
> Les sommes des lignes se lisent dans $Pe^\mathsf T$ et celles des colonnes dans $eP$. Cette distinction permet de conserver le bon ordre des facteurs quand on compose des opérations sur des vecteurs lignes.

### Q2.2

> [!INDICATION]
> Utiliser la plus grande coordonnée et la somme totale de $eP$. Pour les lignes prises une à une, employer la lecture par les plus petites coordonnées de Q1.2.

#### Solution

De $eP\preccurlyeq e$ on tire que $eP$ a pour somme $n$ et que chaque coordonnée de $eP$ est au plus $1$. Elles valent donc toutes $1$, ce qui donne les sommes des colonnes.

La $i$-ième ligne $e_iP$ a pour somme $1$ par hypothèse. D’après Q1.2, sa plus petite coordonnée est au moins celle de $e_i$, qui vaut $0$. On obtient la positivité au sens large des coefficients et les sommes des lignes. **$P$ est doublement stochastique.**

### Q2.3

> [!INDICATION]
> Écrire les opérations de tri comme des produits par des matrices de permutation. Insérer ces matrices dans $y=xP$.

> [!INDICATION]
> Pour les $k$ premières colonnes de la matrice obtenue, regrouper leurs coefficients ligne par ligne et comparer à une sélection des $k$ plus grandes composantes.

#### Solution

Choisissons des matrices de permutation $A$ et $B$ telles que $xA=x^\downarrow$ et $yB=y^\downarrow$. La matrice $P'=A^{-1}PB$ est doublement stochastique par Q2.1 et vérifie

$$y^\downarrow=x^\downarrow P'$$

Pour $1\le k<n$, posons $a_i=\sum_{j=1}^k P'_{ij}$. Chaque $a_i$ est dans $[0,1]$ et leur somme vaut $k$.

Soit $b_i$ égal à $1$ pour $i\le k$ et à $0$ sinon. Les $a_i$ et les $b_i$ ont la même somme.

On peut donc retrancher $x_k^\downarrow$ à chacune des coordonnées dans la différence suivante.

$$S_k(y)-S_k(x)=\sum_{i=1}^n (x_i^\downarrow-x_k^\downarrow)\bigl(a_i-b_i\bigr)$$

Pour $i\le k$, le premier facteur est positif ou nul et le second négatif ou nul. Pour $i>k$, leurs signes sont inversés. Toute la somme est donc négative ou nulle. Enfin $P'e^\mathsf T=e^\mathsf T$ assure l’égalité des sommes totales.

$$\boxed{y\preccurlyeq x}$$

> [!METHODE]
> On peut voir $a_i$ comme la part de la coordonnée $i$ envoyée vers les $k$ premières places. La capacité de chaque ligne est unitaire. Le budget total est $k$.
>
> Prendre entièrement les $k$ plus grandes coordonnées maximise la somme pondérée. Soustraire la valeur au seuil $x_k^\downarrow$ rend cette comparaison valable même pour des coordonnées négatives.

### Q2.4

> [!INDICATION]
> Séparer les contributions de $xI$ et de $xQ$. Repérer les indices pour lesquels les deux vecteurs diffèrent.

#### Solution

Si $Q$ échange les indices $i$ et $j$, le vecteur $x'=xT$ coïncide avec $x$ aux autres indices. Aux deux indices échangés,

$$\boxed{x'_i=\lambda x_i+(1-\lambda)x_j}$$

$$\boxed{x'_j=\lambda x_j+(1-\lambda)x_i}$$

### Q2.5

> [!INDICATION]
> Repérer le premier désaccord avec $y$. À l’aide de la somme totale, chercher une coordonnée qui puisse recevoir un transfert.

> [!INDICATION]
> Écrire quels préfixes sont affectés par un transfert entre ces deux indices. Choisir une quantité qui comble exactement l’un des deux écarts.

#### Solution

On suppose que $y$ est décroissant, que $x$ et $y$ ont même somme et que, dans l’ordre courant, tous les écarts de préfixes définis ci-dessous sont positifs ou nuls.

$$D_k=\sum_{\ell=1}^k(x_\ell-y_\ell)$$

Ces conditions sont satisfaites sous les hypothèses de la question. Soit $i$ le premier indice où $x_i\ne y_i$. Alors $x_i>y_i$. L’égalité des sommes donne un premier indice $j>i$ où $x_j<y_j$.

Comme $y$ est décroissant, $x_i>y_i\ge y_j>x_j$. Posons

$$\delta=\min(x_i-y_i,y_j-x_j)$$

$$\lambda=1-\frac{\delta}{x_i-x_j}$$

On a $0<\delta<x_i-x_j$, donc la transformation de Q2.4 pour la transposition $(i,j)$ retire $\delta$ à $x_i$ et l’ajoute à $x_j$.

Pour $i\le k<j$, on avait $D_k\ge x_i-y_i\ge\delta$, car aucun déficit ne précède $j$ après $i$. Après le transfert, ces écarts diminuent de $\delta$ et les autres restent inchangés. La somme totale est conservée. Les sommes des plus grandes coordonnées de $x'$ dominent ses préfixes dans l’ordre courant.

Comme $y$ est décroissant, **$y\preccurlyeq x'$**.

Les deux coordonnées modifiées étaient en désaccord avec $y$. Le choix de $\delta$ en met au moins une en accord. **Le nombre d’indices en accord augmente strictement.**

> [!METHODE]
> Un transfert d’un indice $i$ vers un indice $j>i$ diminue seulement les sommes des préfixes qui contiennent $i$ sans contenir $j$. Le choix du premier déficit garantit une marge suffisante sur tout cet intervalle. Le minimum des deux écarts empêche de dépasser une coordonnée cible.

> [!PIEGE]
> Le vecteur obtenu peut cesser d’être décroissant. Par exemple, pour $x=(8,7,0,0)$ et $y=(6,5,3,1)$, les indices choisis sont $1$ et $3$. Le transfert de $2$ donne $(6,7,2,0)$. Pour l’itération, la propriété pertinente est l’inégalité sur les préfixes dans leur ordre courant.

### Q2.6

> [!INDICATION]
> Reprendre la preuve de Q2.5 et identifier la propriété conservée par l’opération dans l’ordre courant. Comment garantir la terminaison ?

> [!INDICATION]
> Une fois les deux listes triées reliées, composer avec le tri initial de $x$ et l’inverse du tri de $y$.

#### Solution

Le sens qui part de $y=xP$ est Q2.3. Réciproquement, trions $x$ et $y$. Les préfixes de $x^\downarrow$ dominent ceux de $y^\downarrow$. La construction de Q2.5 préserve précisément ces inégalités dans l’ordre courant. On l’applique donc sans trier de nouveau, jusqu’à obtenir $y^\downarrow$.

À chaque étape, le nombre de coordonnées en accord augmente, ce qui assure l’arrêt en au plus $n$ étapes. Chaque transformation utilisée est doublement stochastique comme combinaison convexe de deux matrices de permutation.

Si $xA=x^\downarrow$ et $yB=y^\downarrow$, notons $P_0$ le produit des transformations, avec $P_0=I$ si les deux vecteurs triés coïncident. On a

$$y=xAP_0B^{-1}$$

La matrice $AP_0B^{-1}$ est doublement stochastique par Q2.1. **L’équivalence demandée est démontrée.**

> [!METHODE]
> La façon de prouver l’existence de $P$ donne une information supplémentaire. On dispose d’une suite où chaque étape agit sur deux coordonnées seulement, avec des permutations aux deux extrémités. C’est cette factorisation qui permet de passer d’une propriété à deux variables à la Schur-croissance en Q4.1.

### Q2.7

> [!INDICATION]
> Séparer la recherche des deux indices de la construction matricielle. Partir d’une identité et examiner le bloc des deux indices sélectionnés.

#### Solution

Les entrées satisfont les hypothèses de Q2.5. Le premier désaccord est un excédent et il existe un déficit après lui. Voici **Transf** en Python, avec des indices commençant à zéro.

```python
def Transf(x, y):
    n = len(x)
    i = next(r for r in range(n) if x[r] != y[r])
    j = next(r for r in range(i + 1, n) if x[r] < y[r])
    delta = min(x[i] - y[i], y[j] - x[j])
    part = delta / (x[i] - x[j])

    matrice = [[int(ligne == colonne) for colonne in range(n)]
               for ligne in range(n)]
    matrice[i][i] = 1 - part
    matrice[j][j] = 1 - part
    matrice[i][j] = part
    matrice[j][i] = part
    return matrice
```

Les quatre coefficients modifiés donnent exactement la transformation de Q2.5. Les recherches sont linéaires en $n$. Avec une sortie matricielle dense, le temps et l’espace sont en $O(n^2)$ dans le modèle à coût arithmétique unitaire.

> [!PIEGE]
> La fonction est appelée pour deux vecteurs distincts vérifiant la majoration. Cela garantit que les deux recherches aboutissent et que le dénominateur est strictement positif. Avec des flottants, les égalités issues du calcul peuvent être affectées par les arrondis. Des entrées rationnelles représentées par des fractions exactes permettent de contrôler les égalités du raisonnement.

### Q2.8

> [!INDICATION]
> Pour un ensemble de colonnes, compter les lignes utilisables pour choisir au moins un coefficient non nul dans chacune.

> [!INDICATION]
> Dans la récurrence, distinguer le cas où certaines colonnes utilisent exactement autant de lignes que leur nombre et le cas où tout ensemble propre dispose d’une marge.

#### Solution

Pour un ensemble $C$ de colonnes, notons $N(C)$ l’ensemble des lignes qui contiennent un coefficient non nul dans au moins une colonne de $C$.

Une sous-matrice nulle ayant $t$ colonnes et $n+1-t$ lignes existe exactement lorsqu’un ensemble $C$ de $t$ colonnes vérifie $|N(C)|<|C|$. En effet, ses lignes sont choisies parmi les $n-|N(C)|$ autres.

Une sélection de coefficients non nuls, un par colonne et sur des lignes distinctes, impose donc $|N(C)|\ge |C|$ pour tout $C$.

Montrons par récurrence sur $n$ que ces dernières inégalités suffisent. Pour $n=1$, le coefficient est non nul. Pour $n>1$, supposons d’abord qu’il existe un ensemble propre non vide $C$ tel que $|N(C)|=|C|$.

Dans le bloc de colonnes $C$ et de lignes $N(C)$, les inégalités se conservent. Dans le bloc complémentaire, pour un ensemble $V$ de colonnes hors de $C$, l’inégalité appliquée à $C\cup V$ donne

$$|N(V)\setminus N(C)|\ge |V|$$

Les deux blocs étant carrés et de tailles inférieures à $n$, la récurrence fournit deux sélections que l’on réunit. Dans l’autre cas, tout ensemble propre non vide de colonnes a au moins un voisin de plus que sa taille. On choisit un coefficient non nul et on retire sa ligne et sa colonne. Tout ensemble non vide de colonnes restantes perd au plus une ligne voisine et vérifie donc encore l’inégalité. La récurrence fournit une sélection que l’on complète par le coefficient choisi.

Une sélection ainsi obtenue correspond à une permutation $\sigma$ et donne un produit $\prod_{i=1}^n M_{\sigma(i),i}$ non nul. **Tous ces produits sont nuls exactement lorsqu’il existe une sous-matrice nulle de taille $s\times t$ avec $s+t=n+1$.**

> [!METHODE]
> Si une famille de colonnes dispose d’exactement autant de lignes qu’elle en a besoin, une sélection dans cette famille les utilise toutes. Il faut donc vérifier que le bloc complémentaire dispose de lignes en dehors de cette famille. C’est le rôle de l’inégalité sur $C\cup V$. Sans famille propre à l’égalité, la marge d’une ligne suffit à fixer un coefficient et à réduire la taille.

> [!PIEGE]
> Le déterminant peut être nul par compensation entre des produits non nuls. La condition porte sur chacun des produits pris individuellement.

### Q2.9

> [!INDICATION]
> Une sous-matrice nulle force certaines lignes à concentrer toute leur masse dans les colonnes restantes. Comparer les deux masses.

> [!INDICATION]
> Le coefficient minimal sur la permutation sélectionnée indique combien on peut retrancher uniformément. Chercher ensuite le facteur de normalisation.

#### Solution

Dans une matrice doublement stochastique, si un bloc nul occupe $s$ lignes et $t$ colonnes, la masse de ces $s$ lignes vaut $s$ et se trouve entièrement dans les $n-t$ autres colonnes. La masse totale de ces colonnes vaut $n-t$.

Ceci exclut $s+t=n+1$. Par Q2.8, il existe une permutation $\sigma$ dont tous les coefficients sélectionnés sont strictement positifs. Leur produit est donc strictement positif.

Le plus petit de ces coefficients, $c$, appartient à $(0,1]$. La matrice $P-cQ(\sigma)$ est à coefficients positifs ou nuls et toutes ses sommes de lignes et de colonnes valent $1-c$. Si $c<1$, on prend

$$\mu=1-c$$

$$\boxed{R=\frac{P-cQ(\sigma)}{1-c}}$$

Alors $R$ est doublement stochastique et $P-cQ(\sigma)=\mu R$. Si $c=1$, tous les coefficients sélectionnés valent $1$ et $P=Q(\sigma)$.

### Q2.10

> [!INDICATION]
> Chercher une quantité entière qui décroît à chaque normalisation de Q2.9. Décrire la matrice lorsqu’elle atteint sa valeur minimale.

#### Solution

Si $c=1$, la matrice est déjà une permutation. Sinon, Q2.9 donne $P=cQ(\sigma)+(1-c)R$. Les zéros de $P$ restent des zéros de $R$ et au moins un coefficient strictement positif de $P$ s’annule dans $R$.

En effet, un coefficient sélectionné atteint le minimum $c$. Chaque matrice doublement stochastique possède au moins $n$ coefficients strictement positifs. Avec exactement $n$ coefficients strictement positifs, il y en a un par ligne et par colonne, valant $1$.

On itère la décomposition sur la matrice résiduelle. Il y a au plus $n^2-n$ étapes non terminales, puis un terme final. En substituant à chaque étape, les coefficients des matrices de permutation sont strictement positifs et leur somme vaut $1$, car on remplace chaque poids résiduel par deux poids dont la somme est égale à ce poids.

$$P=\sum_{\ell=1}^k\alpha_\ell Q_\ell$$

$$\sum_{\ell=1}^k\alpha_\ell=1$$

$$\boxed{k\le n^2-n+1}$$

> [!METHODE]
> Le nombre de coefficients strictement positifs est un entier qui sert à prouver l’arrêt. Après extraction d’une permutation, le minimum sur les cases sélectionnées crée au moins un zéro. La division par le facteur positif $1-c$ laisse tous les zéros en place.

### Q2.11

> [!INDICATION]
> Appliquer la décomposition de Birkhoff à $xP$. Quelles sont les images de $x$ par les matrices de permutation ?

> [!INDICATION]
> Pour ordonner les sommets, repérer la coordonnée qui reste à une borne le long de chaque côté.

#### Solution

Par Q2.6 et Q2.10, les vecteurs cherchés sont exactement les combinaisons convexes des permutations de $x=(1,0,3)$. La réciproque utilise le fait qu’une combinaison convexe de matrices de permutation est doublement stochastique.

Les conditions de majoration donnent aussi une description directe. La somme de $y$ vaut $4$, sa plus grande coordonnée vaut au plus $3$ et sa plus petite est positive ou nulle.

**On obtient l’hexagone plein découpé par le plan de somme $4$ dans le cube $[0,3]^3$.** Pour tracer sa projection orthogonale, prenons pour abscisse $u/\sqrt 2$ et pour ordonnée $v/\sqrt 6$, avec $u=y_2-y_1$ et $v=2y_3-y_1-y_2$.

Les directions sont unitaires et orthogonales à $(1,1,1)$. L’ordonnée croît suivant la projection de $e_3$ et la projection de $e_2$ est à droite.

| Sommet | Vecteur avant projection | $u$ | $v$ |
| --- | --- | ---: | ---: |
| A | $(1,0,3)$ | $-1$ | $5$ |
| B | $(3,0,1)$ | $-3$ | $-1$ |
| C | $(3,1,0)$ | $-2$ | $-4$ |
| D | $(1,3,0)$ | $2$ | $-4$ |
| E | $(0,3,1)$ | $3$ | $-1$ |
| F | $(0,1,3)$ | $1$ | $5$ |

Relier les points dans l’ordre du tableau, fermer par $FA$ et remplir l’intérieur.

```text
        A-----F
       /       \
      B         E
       \       /
        C-----D
```

> [!METHODE]
> Dans le cube, un sommet du contour est obtenu quand deux coordonnées sont fixées à des bornes et la troisième par la somme. Ici, les seules bornes compatibles sont $0$ et $3$, et la troisième coordonnée vaut $1$. Les côtés du contour alternent alors entre une face de coordonnée nulle et une face de coordonnée égale à $3$. La projection conserve les longueurs dans le plan de somme $4$, dont elle transporte le centre $(4/3,4/3,4/3)$ à l’origine.

## 3 — Applications aux graphes

Un chemin alterne les couleurs dès que chaque sommet touche au plus une arête de chaque couleur. Dans un tournoi, on oriente une seule fois chaque paire de sommets. Ces deux propriétés permettent de raisonner sur les effectifs de couleurs et sur les sommes de scores sans avoir à énumérer les graphes possibles.

**Colorations des arêtes d’un graphe**

### Q3.1

> [!INDICATION]
> Étudier le degré des sommets du graphe à deux couleurs. Compter le déséquilibre dans chaque composante et chercher où intervenir.

#### Solution

Dans une coloration propre à deux couleurs, le degré de tout sommet est au plus deux. Les composantes comportant des arêtes sont des chemins ou des cycles, et les couleurs y alternent. Les cycles comportent autant d’arêtes de chaque couleur. Un chemin comporte au plus une arête de plus d’une couleur que de l’autre. Comme $p_1>p_2$, au moins un chemin comporte une arête de plus de couleur 1. Échanger les deux couleurs sur tout ce chemin conserve la validité de la coloration et change les effectifs en **$(p_1-1,p_2+1)$**.

> [!METHODE]
> À chaque sommet interne du chemin, l’échange laisse une arête de chaque couleur. À une extrémité, il n’y a qu’une arête de ces deux couleurs. La même vérification vaut dans un graphe avec davantage de couleurs si l’on se restreint d’abord aux deux couleurs à échanger.

### Q3.2

> [!INDICATION]
> Comparer le transfert entier demandé avec la formule du mélange en Q2.4. Vérifier que le paramètre ainsi obtenu est admissible.

#### Solution

Comme $q_j-q_i$ est un entier strictement positif, le réel $\lambda=1-1/(q_j-q_i)$ appartient à $[0,1]$.

Prenons $Q$ pour la transposition des indices $j$ et $i$. La transformation de Q2.4 retire une unité à $q_j$ et l’ajoute à $q_i$.

Sa matrice est doublement stochastique. **Le vecteur obtenu est donc majoré par $q$**, par Q2.3.

### Q3.3

> [!INDICATION]
> Commencer par renommer les couleurs de façon à comparer deux listes triées. Adapter le choix des deux indices de Q2.5.

> [!INDICATION]
> Restreindre la coloration aux deux couleurs retenues. Chercher une distance entière au profil cible qui décroît après l’opération.

#### Solution

Quitte à renommer les couleurs, partons de $x=p^\downarrow$ et visons $y=q^\downarrow$. On conserve les inégalités entre préfixes dans cet ordre, comme en Q2.5. Si $x\ne y$, prenons le premier excédent au premier désaccord $j$, puis le premier déficit en $i>j$. Alors $x_j>y_j\ge y_i>x_i$.

En ne gardant que les arêtes des couleurs $j$ et $i$, Q3.1 permet de transférer, dans les effectifs, une unité de la couleur $j$ vers la couleur $i$. Les autres couleurs ne changent pas. Ce transfert a la forme de celui de Q3.2.

Pour tout préfixe qui finit entre $j$ et $i-1$, l’écart avant transfert vaut au moins $x_j-y_j\ge1$. Il reste donc positif ou nul après transfert. Les autres écarts sont inchangés. À chaque étape, la quantité $\sum_{\ell=1}^n |x_\ell-y_\ell|$ diminue exactement de deux, puisque les deux indices se rapprochent chacun d’une unité de la cible. On atteint ainsi $y$. Un dernier renommage donne **une coloration de profil $q$**.

> [!PIEGE]
> L’existence d’un transfert équilibrant quelconque ne suffit pas à atteindre une cible donnée. Les deux indices choisis assurent à la fois la validité des préfixes nécessaires à l’étape suivante et la diminution de la distance à la cible. Le transfert est toujours entier même lorsque le mélange matriciel correspondant utiliserait un paramètre fractionnaire.

**Tournois**

### Q3.4

> [!INDICATION]
> Imposer un ordre entre les joueurs et décider de l’issue de chaque match à partir de la position des deux joueurs.

#### Solution

Pour chaque paire $i<j$, orientons l’arc de $x_i$ vers $x_j$. Le sommet $x_i$ bat exactement les $n-i$ sommets qui le suivent. **Le score est $(n-1,n-2,\ldots,0)$.**

### Q3.5

> [!INDICATION]
> Choisir les sommets ayant les scores les plus faibles et compter seulement leurs matchs mutuels. Utiliser ensuite Q1.2.

#### Solution

Pour tout ensemble de $k$ sommets, ses matchs internes donnent exactement $\binom{k}{2}$ victoires à ses membres. Les victoires contre l’extérieur ne peuvent qu’augmenter leur somme de scores. Cela vaut en particulier pour les $k$ plus petits scores, et la somme des $n$ scores vaut $\binom n2$.

Comme $\binom{k}{2}$ est la somme des $k$ plus petits termes du score de Q3.4, Q1.2 donne

$$\boxed{s\preccurlyeq(n-1,n-2,\ldots,0)}$$

> [!METHODE]
> Chaque match contribue exactement une victoire. Sur un sous-ensemble de sommets, les matchs internes fournissent une borne inférieure sur son score cumulé. En comptant les matchs de tous les sommets, on obtient une égalité. C’est la preuve combinatoire du sens nécessaire de la condition, tandis que Q3.6 construit le tournoi dans le sens suffisant.

### Q3.6

> [!INDICATION]
> Avant de trier, écrire le score résiduel suivant que son indice est avant ou après la coupure. Pour borner un préfixe qui traverse la coupure, ajouter provisoirement le sommet éliminé.

> [!INDICATION]
> Quand le retranchement d’une unité peut-il inverser deux scores entiers initialement croissants ? Étudier alors les accroissements successifs de l’écart à $\binom{k}{2}$.

> [!INDICATION]
> Pour passer à l’itération suivante, préciser quels matchs sont fixés et comment les scores résiduels changent de place lors du tri.

#### Solution

Posons $d=s_n$. L’hypothèse de majoration donne $d\le n-1$, et $d$ est positif ou nul. Au premier passage, le sommet $n$ bat les indices $1,\ldots,d$ et perd contre $d+1,\ldots,n-1$.

Avant tri, les scores résiduels des autres sommets sont les suivants pour $1\le j\le n-1$.

$$t_j=s_j-\mathbf 1_{j>d}$$

On retire des scores exactement les $n-1$ victoires attribuées lors de ce passage, en comptant le score $d$ du sommet $n$. On a donc

$$\sum_{j=1}^{n-1}t_j=\binom{n-1}{2}$$

Pour tout sous-ensemble de $k$ indices, la somme des scores initiaux y vaut au moins $\binom{k}{2}$ par Q1.2. Pour $k\le d$, cela donne directement $\sum_{j=1}^k t_j\ge\binom{k}{2}$. Pour $k>d$, appliquons la borne aux indices $1,\ldots,k,n$.

La somme correspondante est $\sum_{j=1}^k s_j+d$ et elle vaut au moins $\binom{k+1}{2}$. En soustrayant $d$ puis le nombre de diminutions $k-d$, on obtient

$$\sum_{j=1}^k t_j\ge\binom{k+1}{2}-k$$

Le membre de droite est $\binom{k}{2}$. Pour justifier la borne après tri, observons que chacun des groupes $j\le d$ et $j>d$ est déjà croissant. Une inversion entre les deux groupes exige que les scores initiaux des deux indices soient égaux, car ils sont entiers.

Il suffit donc de considérer, s’il existe, l’unique plateau $a,\ldots,b$ de valeur initiale $v$ qui traverse la coupure $d$ parmi les indices $1,\ldots,n-1$. Après tri, ce plateau contient d’abord des $v-1$, puis des $v$. Les valeurs extérieures au plateau peuvent rester en place.

Notons $t^\uparrow$ le vecteur trié et posons $D_0=0$. Pour les préfixes non vides, introduisons

$$D_k=\sum_{j=1}^{k}t^\uparrow_j-\binom{k}{2}$$

Les préfixes hors de l’intérieur du plateau gardent leur somme et vérifient $D_k\ge0$, en particulier pour $k=a-1$ et $k=b$. Sur cet intervalle, les accroissements $D_k-D_{k-1}=t^\uparrow_k-(k-1)$ sont non croissants, car les valeurs successives du plateau trié augmentent d’au plus un. La suite se situe donc au-dessus de la corde joignant ses deux extrémités sur cet intervalle. Tous les $D_k$ sont positifs ou nuls. En l’absence de plateau traversant la coupure, le vecteur résiduel est déjà trié. Par Q1.2,

$$\boxed{(s'_{n-1},\ldots,s'_1)\preccurlyeq(n-2,n-3,\ldots,0)}$$

Au début de l’itération d’indice $i$, les matchs encore libres sont exactement ceux entre les sommets $1,\ldots,i$. Le nombre de victoires restant à attribuer à chacun d’eux est donné par son score résiduel. Ces scores résiduels sont croissants et majorés par $(i-1,\ldots,0)$. Le calcul précédent, appliqué à ces $i$ sommets, maintient la propriété pour $i-1$, et la borne sur le plus petit score résiduel garantit sa non-négativité. Le sommet $i$ a obtenu exactement son score résiduel.

Le tri s’accompagne du même renommage des lignes et des colonnes de $M$ par $Q^{-1}MQ$, ce qui conserve les arcs déjà placés à renommage près. À $i=1$, le score résiduel vaut zéro et il n’y a plus de match à orienter. **La matrice finale est celle d’un tournoi des scores demandés, à permutation des indices près.**

> [!PIEGE]
> La borne sur les préfixes avant le tri ne suffit pas à elle seule. Par exemple, à partir de cinq scores égaux à $2$, les quatre scores résiduels sont d’abord $(2,2,1,1)$ puis $(1,1,2,2)$, et certaines sommes de préfixes ont diminué lors du tri.

> [!METHODE]
> Pour détailler l’argument de la corde, entre les bornes $a-1$ et $b$, la moyenne des premiers accroissements de $D$ est au moins la moyenne de tous les accroissements de cet intervalle. Cela donne, pour $a\le k\le b$, la borne
>
> $$D_k\ge D_{a-1}+\frac{k-a+1}{b-a+1}(D_b-D_{a-1})$$
>
> Le membre de droite est une combinaison convexe des deux valeurs déjà bornées. La preuve repose sur l’intégralité des scores à deux endroits, pour localiser les inversions et pour limiter le saut du plateau trié à une unité.

## 4 — Schur-croissance et polygones

**Rappel de cours.** Jensen compare l’image d’une moyenne pondérée à la moyenne pondérée des images. Le sens s’inverse entre convexité et concavité. En géométrie, cette comparaison s’applique à une somme de contributions dès que celles-ci dépendent des angles individuels selon la même fonction.

### Q4.1

> [!INDICATION]
> Comparer un vecteur à une permutation de ses coordonnées. Relier ensuite la condition sur deux arguments aux mélanges utilisés dans Q2.6.

#### Solution

Un vecteur et toute permutation de ses coordonnées se majorent mutuellement. Une fonction Schur-croissante leur attribue donc la même valeur, ce qui donne la symétrie.

Fixons $n-2$ coordonnées. Si une paire est majorée par une autre dans $\mathbb R^2$, Q2.6 relie les deux paires par une matrice doublement stochastique d’ordre deux. En la complétant par l’identité sur les coordonnées fixes, Q2.3 donne la majoration des deux vecteurs complets. La restriction aux deux premières coordonnées est ainsi Schur-croissante. En dimension deux, le résultat est immédiat.

Réciproquement, supposons la symétrie et la Schur-croissance en les deux premières coordonnées. Un mélange de deux coordonnées est donné par une matrice doublement stochastique d’ordre deux sur la paire. Il ne peut faire croître $f$ lorsque la paire est en début de vecteur, et la symétrie permet de mettre n’importe quelle paire en tête. Par la construction de Q2.6, si $x\preccurlyeq y$, on passe de $y$ à $x$ par des permutations et de tels mélanges. Donc $f(x)\le f(y)$. **Les deux propriétés caractérisent la Schur-croissance.**

> [!METHODE]
> Pour ajouter des coordonnées fixes à une comparaison, on peut prolonger une matrice par l’identité. Si $B$ agit sur une paire, la matrice par blocs ci-dessous agit sur tout le vecteur sans modifier sa queue.
>
> $$\widetilde B=\begin{pmatrix}B&0\\0&I\end{pmatrix}$$
>
> La symétrie permet de ramener n’importe quelle paire à ces deux positions avant de lui appliquer le même raisonnement.

### Q4.2

> [!INDICATION]
> Représenter le vecteur majoré comme une suite de moyennes pondérées. Chercher quelle hypothèse sur $\phi$ intervient juste après Jensen, puis quelle hypothèse permet de conclure.

#### Solution

Posons $G(x)=(g(x_1),\ldots,g(x_n))$ et supposons $x\preccurlyeq y$. Par Q2.6, $x=yP$ pour une matrice doublement stochastique $P$. Par convexité de $g$, les poids de la colonne $j$ donnent

$$g(x_j)\le\sum_{i=1}^n P_{ij}g(y_i)$$

La croissance usuelle de $\phi$ donne alors $\phi(G(x))\le \phi(G(y)P)$. Or Q2.3 donne $G(y)P\preccurlyeq G(y)$, donc la Schur-croissance de $\phi$ entraîne

$$\phi(G(y)P)\le\phi(G(y))$$

On obtient **$\psi(x)\le\psi(y)$**, ce qui établit la Schur-croissance de $\psi$.

> [!PIEGE]
> La convexité de $g$ donne une inégalité coordonnée par coordonnée. Après application de $g$, les sommes des nouvelles coordonnées peuvent différer, alors que la majoration exige une égalité des sommes. Il faut donc utiliser d’abord la croissance usuelle de $\phi$, et ensuite sa Schur-croissance sur les deux vecteurs reliés par $P$.

### Q4.3

> [!INDICATION]
> Découper le polygone en triangles de sommet commun $O$. Examiner sur quel intervalle se trouvent les angles et quel est le signe de la dérivée seconde de la fonction obtenue.

#### Solution

Si $O$ est strictement intérieur au polygone inscrit, chaque angle orienté entre deux rayons successifs est dans $(0,\pi)$. En effet, si un écart est au moins $\pi$, tous les sommets appartiennent à un demi-cercle fermé. Le polygone est alors dans le demi-plan correspondant et $O$ ne peut pas être strictement intérieur. La triangulation par $O$ donne

$$A(\theta)=\frac12\sum_{i=1}^n\sin\theta_i$$

La fonction $-\sin/2$ est convexe sur $[0,\pi]$. Elle se prolonge par ses tangentes aux bornes en une fonction convexe sur $\mathbb R$, car les pentes de ce prolongement sont non décroissantes. Appliquons Q4.2 avec ce prolongement et $\phi(z)=\sum_i z_i$, qui est croissante au sens usuel et constante sur chaque classe de somme totale. **$-A$ est Schur-croissante sur les angles admissibles, donc $A$ est Schur-décroissante.**

> [!METHODE]
> Pour une somme de la forme $\sum_i g(\theta_i)$, la somme elle-même ne dépend que du total de ses arguments. Il suffit donc d’étudier la convexité de $g$. Ici le signe de la dérivée seconde s’inverse en sortant de $[0,\pi]$. Le contrôle des angles est une étape de la preuve.

### Q4.4

> [!INDICATION]
> Conserver une formule d’aire valable aussi lorsque $O$ est hors du polygone. Pour cela, partir d’une triangulation depuis un sommet.

> [!INDICATION]
> S’il existe un angle qui sort de l’intervalle de concavité, appliquer Jensen aux autres angles et examiner comment leur somme peut varier.

#### Solution

Pour tout polygone inscrit, même si $O$ est extérieur ou sur le bord, l’aire vaut

$$2A=\sum_{i=1}^n\sin\theta_i$$

En effet, en orientant les sommets dans le sens trigonométrique, la triangulation depuis $A_1$ donne la somme des déterminants $\det(A_i-A_1,A_{i+1}-A_1)$ pour $2\le i<n$, en prenant $O$ pour origine.

Les termes contenant $A_1$ se télescopent et laissent la somme des $\det(A_i,A_{i+1})$, avec $A_{n+1}=A_1$.

Si tous les angles sont dans $[0,\pi]$, la concavité stricte du sinus sur cet intervalle, avec une somme d’angles égale à $2\pi$, donne

$$2A\le n\sin(2\pi/n)$$

L’égalité impose que tous les angles soient égaux. Si un angle est strictement supérieur à $\pi$, posons $S=2\pi-\theta_i$ pour la somme des autres angles et $m=n-1$. Jensen sur ces autres angles donne

$$2A\le m\sin(S/m)-\sin S$$

Sur $[0,\pi]$, la dérivée du membre de droite par rapport à $S$ est $\cos(S/m)-\cos S\ge0$. Ce membre est donc majoré par $m\sin(\pi/m)$.

Appliquée aux $n$ angles $\pi,\pi/m,\ldots,\pi/m$, la concavité stricte donne $m\sin(\pi/m)<n\sin(2\pi/n)$. **Le polygone régulier est l’unique maximiseur à rotation près** et son aire est

$$\boxed{A_{\max}=\frac n2\sin(2\pi/n)}$$

> [!METHODE]
> On peut aussi traiter le grand angle sans dérivée. Si $\alpha>\pi$, prenons un autre angle $\beta$ et remplaçons la paire par deux angles égaux à la moitié de leur somme $c$. Comme les autres angles sont strictement positifs, $0<c<2\pi$. La formule d’addition donne
>
> $$\sin\alpha+\sin\beta=2\sin(c/2)\cos((\alpha-\beta)/2)$$
>
> Le facteur $\cos((\alpha-\beta)/2)$ est strictement inférieur à $1$ et $\sin(c/2)$ est positif. Le lissage augmente donc strictement l’aire, et les deux nouveaux angles sont inférieurs à $\pi$. Les autres angles étaient déjà dans cet intervalle, ce qui permet d’appliquer Jensen.

### Q4.5

> [!INDICATION]
> Sur $C(r)$, traduire le demi-plan d’une tangente en une condition sur la différence d’angle avec son rayon de contact.

> [!INDICATION]
> Se placer entre deux rayons de contact consécutifs. Examiner quelles tangentes délimitent la portion de cercle conservée dans ce secteur.

#### Solution

Pour $0\le r\le1$, on a $h_r=2\pi r$ sur les angles admissibles et on peut prendre le prolongement constant. Pour $r>1$, posons $\alpha=\arccos(1/r)$. Le demi-plan intérieur délimité par la tangente en $A_i$ est donné par $\overrightarrow{OX}\cdot\overrightarrow{OA_i}\le1$.

Si $X$ est sur $C(r)$, cette tangente exclut donc les directions à distance angulaire strictement inférieure à $\alpha$ de celle de $\overrightarrow{OA_i}$.

Entre deux rayons consécutifs, sur un secteur d’ouverture $\theta_i$, la normale la plus proche est celle d’une des deux bornes. Dans chaque sens sur le cercle, une direction doit en effet rencontrer une borne avant de rencontrer toute autre normale. L’arc restant a pour ouverture $(\theta_i-2\alpha)_+$, où $t_+=\max(t,0)$. Ainsi

$$\boxed{h_r(\theta)=r\sum_{i=1}^n(\theta_i-2\alpha)_+}$$

La fonction $t\mapsto(t-2\alpha)_+$ est convexe sur $\mathbb R$ comme maximum de deux fonctions affines. La formule définit un prolongement Schur-croissant sur $\mathbb R^n$ par Q4.2 avec la somme pour $\phi$, puis multiplication par $r$.

> [!METHODE]
> Dans un secteur de longueur angulaire $\theta_i$, un point situé à une distance angulaire $u$ de la première borne dans le sens direct peut sortir par la première extrémité en reculant de $u$, ou par la seconde en avançant de $\theta_i-u$.
>
> Si ces deux distances sont au moins $\alpha$, aucune autre normale ne peut être atteinte en moins de $\alpha$. Les retraits de longueur $\alpha$ à chaque extrémité se rejoignent lorsque le secteur est trop étroit, ce qui explique la partie positive.

### Q4.6

> [!INDICATION]
> Comparer chaque vecteur d’angles à celui du polygone régulier en utilisant l’argument de moyenne de Q1.3.

> [!INDICATION]
> Écrire l’aire et le moment à l’aide des longueurs $h_r$. Pour établir la stricte inégalité, chercher un rayon atteint par un sommet du polygone irrégulier et inaccessible au polygone régulier.

#### Solution

À nombre de côtés $n$ fixé, le vecteur $\theta_*=(2\pi/n,\ldots,2\pi/n)$ des angles de contact du polygone régulier est majoré par tout vecteur d’angles admissibles, par l’argument de moyenne de Q1.3. Q4.5 donne donc $h_r(\theta_*)\le h_r(\theta)$ pour tout $r\ge0$. En coordonnées polaires, $h_r$ contient déjà le facteur $r$ de l’élément d’aire. Il en résulte les identités

$$A(P)=\int_0^\infty h_r(\theta)\,dr$$

$$J(P)=\int_0^\infty r^2 h_r(\theta)\,dr$$

L’aire et le moment sont donc tous deux minimisés par le polygone régulier. Si les angles ne sont pas tous égaux, leur maximum dépasse $2\pi/n$. Pour des rayons $r>1$ dans un intervalle ouvert, on peut choisir $2\arccos(1/r)$ strictement entre $2\pi/n$ et ce maximum, puisque $2\pi/n<\pi$.

Alors $h_r(\theta_*)=0$ et $h_r(\theta)>0$. Les deux inégalités intégrées sont donc strictes.

Le polygone régulier se décompose en $2n$ demi-secteurs angulaires de largeur $\pi/n$. Dans chacun, à un angle $u$ mesuré depuis la normale au côté, le rayon maximal vaut $1/\cos u$. En posant $t=\tan(\pi/n)$, on obtient

$$\boxed{A_{\min}=nt}$$

$$\boxed{J_{\min}=\frac n2\left(t+\frac{t^3}{3}\right)}$$

En effet, l’intégration radiale donne respectivement $\frac{1}{2\cos^2 u}$ et $\frac{1}{4\cos^4 u}$.

Avec le changement de variable $v=\tan u$, les intégrandes deviennent respectivement $1/2$ et $(1+v^2)/4$, que l’on intègre de $0$ à $t$ avant de multiplier par $2n$. **Le polygone régulier est l’unique minimiseur des deux grandeurs à rotation près.**

> [!METHODE]
> Comparer les polygones rayon par rayon donne simultanément deux résultats. Pour l’aire, chaque cercle contribue selon sa longueur conservée. Pour le moment, la contribution est pondérée par le carré du rayon. Toute stricte différence sur un intervalle de rayons positifs donne donc une stricte différence pour les deux intégrales.

## Bilan

- Dans une comparaison par majoration, identifier la somme totale et choisir entre préfixes des plus grandes coordonnées et sommes des plus petites. Ce choix conduit à la preuve du critère nécessaire pour les scores de tournois en Q3.5.
- Pour construire un objet, expliciter l’invariant et la quantité entière qui assure l’arrêt. Les Q2.5–Q2.7 contrôlent les préfixes pendant les transferts. La Q2.10 contrôle la taille du support de la matrice résiduelle. La Q3.6 contrôle les matchs déjà orientés et les scores encore à réaliser.
- Pour une fonction de plusieurs variables, distinguer croissance coordonnée par coordonnée et Schur-croissance. Refaire le passage de Jensen à la comparaison de Q4.2, puis l’appliquer au sinus sur son intervalle de concavité et à la partie positive.
- Pour les polygones, revoir l’aire orientée par déterminants et l’intégration polaire. La Q4.4 montre comment traiter un grand angle hors de l’intervalle concave. La Q4.6 illustre comment une comparaison des longueurs à rayon fixé se transmet à une intégrale pondérée.
