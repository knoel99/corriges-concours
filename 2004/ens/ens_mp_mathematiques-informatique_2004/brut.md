# ENS MP — Mathématiques-informatique 2004 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures comporte 23 questions. Elle part du calcul de la dimension d'un noyau pour déterminer les nombres de Betti d'un complexe simplicial. L'étude des contractions et des champs de vecteurs discrets conduit ensuite à une borne sur le nombre d'entrées qui imposent d'interroger tous les sommets.

Dans les exemples, on désigne un simplexe par la juxtaposition de ses sommets. Ainsi $xy$ représente l'arête $\{x,y\}$. Un chapeau désigne le vecteur correspondant de la base canonique.

## Partie 1 — Quelques calculs matriciels

### Q1.1

#### Solution

Posons $F=\operatorname{Vect}(v_1,\ldots,v_{k-1})$. Pour $1\le i<k$, l'orthogonalité annule tous les termes de la somme dans le produit scalaire avec $v_i$, sauf celui d'indice $i$. Il vient

$$
v_i\cdot v'=v_i\cdot v-\frac{v_i\cdot v}{\lVert v_i\rVert^2}\lVert v_i\rVert^2.
$$

Ainsi **$v'$ est orthogonal à $F$**. Comme $v-v'$ appartient à $F$, chacun des deux vecteurs s'écrit comme la somme de l'autre et d'un élément de $F$. D'où

$$
\boxed{F+\mathbb R v'=F+\mathbb R v.}
$$

### Q1.2

#### Solution

Soit $v$ la valeur initiale de la colonne $k$ dans `GS1`. Notons $w$ sa valeur au début du tour $j$. La première boucle sur $i$ calcule $s=v_j\cdot w$ et $x=\lVert v_j\rVert^2$. Les corrections déjà effectuées appartiennent à l'espace engendré par les colonnes d'indices strictement inférieurs à $j$. Elles sont donc orthogonales à $v_j$ et $s=v_j\cdot v$.

Si $v_j$ est nul, la colonne $k$ reste inchangée à ce tour. Sinon, la seconde boucle lui retranche $(s/x)v_j$. Soit $J$ l'ensemble des indices des colonnes non nulles qui précèdent la colonne $k$. **Seule la colonne $k$ peut être modifiée**, et sa valeur finale est

$$
\boxed{v-\sum_{j\in J}\frac{v_j\cdot v}{\lVert v_j\rVert^2}v_j.}
$$

C'est la projection orthogonale de $v$ sur l'orthogonal des colonnes précédentes.

### Q1.3

#### Solution

Après le tour $k$, les $k$ premières colonnes sont deux à deux orthogonales et engendrent le même espace que les $k$ premières colonnes initiales. Les colonnes suivantes sont inchangées. Cet invariant est vrai pour le préfixe vide. S'il vaut au rang $k-1$, la colonne $k$ est encore celle d'entrée. Les questions 1.1 et 1.2, appliquées aux colonnes précédentes non nulles, donnent les propriétés requises au rang $k$.

Au rang $n$, **la famille orthogonale obtenue engendre donc l'image de la matrice initiale**.

Pour chaque couple $j<k$, le programme parcourt au plus deux fois les $m$ lignes, avec un nombre borné d'opérations par ligne. Le nombre de couples est

$$
\sum_{k=1}^n(k-1)=\frac{n(n-1)}{2}.
$$

Pour des dimensions positives, le coût, boucles comprises, est

$$
\boxed{O(n^2m).}
$$

### Q1.4

#### Solution

Les $r$ colonnes non nulles après `GS` sont orthogonales, donc libres, et engendrent $\operatorname{Im}A$. En effet, dans toute relation de dépendance, le produit scalaire avec une colonne non nulle isole son coefficient multiplié par le carré de sa norme. Appliqué à la matrice initiale, de domaine de dimension $n$, le théorème du rang donne

$$
\boxed{\dim\ker A=n-r.}
$$

Il suffit ainsi de **compter les colonnes nulles** après `GS`. Le parcours supplémentaire coûte $O(mn)$, donc le coût total reste $O(n^2m)$.

### Q1.5

#### Solution

La matrice $A^{\mathsf T}$ a $n$ lignes et $m$ colonnes. Si $z$ désigne le nombre de colonnes nulles après `GS` sur cette transposée, son rang vaut $m-z$. Le noyau de $A$ est l'orthogonal de l'espace engendré par ses lignes, donc de $\operatorname{Im}A^{\mathsf T}$. En prenant les dimensions dans $\mathbb R^n$, on obtient

$$
\boxed{\dim\ker A=n-m+z.}
$$

Le coût de transposition $O(mn)$ est absorbé, pour des dimensions positives, par celui de l'orthogonalisation de $m$ colonnes de hauteur $n$. Le coût total est **$O(m^2n)$**.

### Q1.6

#### Solution

On choisit la matrice qui a le moins de colonnes.

```text
DimensionNoyau(A, m, n)
    si m = 0 ou n = 0 alors retourner n
    si n ≤ m alors
        T ← A
        h ← m
        l ← n
    sinon
        T ← transposée(A)
        h ← n
        l ← m
    GS(T, h, l)
    r ← 0
    pour j de 1 à l faire
        s ← 0
        pour i de 1 à h faire
            s ← s + T[i,j] × T[i,j]
        si s ≠ 0 alors r ← r + 1
    retourner n − r
```

Dans les deux branches, $r$ est le rang de $A$. Le tableau de travail a $\min(m,n)$ colonnes de hauteur $\max(m,n)$. Le coût pour des dimensions positives est donc

$$
\boxed{O\bigl(\min(m,n)^2\max(m,n)\bigr).}
$$

Si une dimension est nulle, le rang est nul et la réponse est immédiate.

## Partie 2 — Complexes simpliciaux et homologie

### Q2.1

#### Solution

Fixons $i<j$. Supprimer $x_j$ laisse $x_i$ à l'indice $i$. Supprimer d'abord $x_i$ déplace $x_j$ à l'indice $j-1$. Les deux opérations donnent $\alpha\setminus\{x_i,x_j\}$, d'où

$$
\boxed{\partial_{p-1}^{i}\partial_p^{j}\alpha=\partial_{p-1}^{j-1}\partial_p^{i}\alpha.}
$$

Pour $p=1$, les deux ensembles obtenus sont vides.

### Q2.2

#### Solution

Pour $p=1$, la composée est nulle car $d_0$ est nul. Pour $p\ge2$, le développement sur un vecteur de base donne

$$
d_{p-1}d_p(\widehat\alpha)=\sum_{j=0}^p\sum_{i=0}^{p-1}(-1)^{j+i}\widehat{\partial_{p-1}^i\partial_p^j\alpha}.
$$

Chaque paire de sommets d'indices $i<j$ peut être retirée dans exactement deux ordres. D'après Q2.1, le vecteur de base obtenu est le même. Son coefficient total vaut

$$
(-1)^{j+i}+(-1)^{i+j-1}=0.
$$

On a donc, sur une base puis par linéarité sur $C_p$,

$$
\boxed{d_{p-1}\circ d_p=0.}
$$

Tout vecteur de la forme $d_p x$ est annulé par $d_{p-1}$, ce qui donne

$$
\boxed{\operatorname{Im}d_p\subseteq\ker d_{p-1}.}
$$

### Q2.3

#### Solution

Notons $f_p=|K_p|$ et $r_p=\operatorname{rg}d_p$. Le théorème du rang donne $\dim Z_p=f_p-r_p$. Par définition de l'espace des bords, $\dim B_p=r_{p+1}$. Par Q2.2, les bords sont des cycles. La décomposition orthogonale de $Z_p$ en $B_p$ et $H_p$ donne

$$
\boxed{\beta_p=f_p-r_p-r_{p+1}.}
$$

Les sommes sont finies puisque $V$ est fini. En remplaçant les effectifs dans la définition de la caractéristique d'Euler, on obtient

$$
\chi(K)=\sum_{p\ge0}(-1)^p\bigl(\beta_p+r_p+r_{p+1}\bigr).
$$

Dans la somme alternée, chaque rang $r_q$ d'indice strictement positif apparaît aux degrés $q$ et $q-1$ avec des signes opposés. De plus $r_0=0$. Il reste l'égalité d'Euler-Poincaré

$$
\boxed{\chi(K)=\sum_{p\ge0}(-1)^p\beta_p.}
$$

### Q2.4

#### Solution

Le complexe de gauche contient les trois sommets et les trois arêtes du triangle, sans face de dimension $2$. Dans l'ordre $u,v,w$ pour les lignes et $uv,uw,vw$ pour les colonnes, on obtient

$$
d_1=\begin{pmatrix}
-1&-1&0\\
1&0&-1\\
0&1&1
\end{pmatrix}.
$$

Les deux premières colonnes sont indépendantes. La troisième est la deuxième moins la première. Ainsi $r_1=2$ et les autres rangs sont nuls. Le noyau de $d_1$ est la droite engendrée par $\widehat{uv}-\widehat{uw}+\widehat{vw}$. Comme $C_2$ est nul, ce cycle non nul n'est pas un bord. La formule de Q2.3 donne

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots).}
$$

Les trois arêtes compensent les trois sommets, d'où **$\chi(K)=0$**.

## Partie 3 — Calcul des nombres de Betti

### Q3.1

#### Solution

Pour $x\in C_p$, être orthogonal à $B_p$ revient à annuler le produit scalaire avec tout $d_{p+1}y$. Dans les bases orthonormées choisies,

$$
x\cdot d_{p+1}y=(d_{p+1}^{\mathsf T}x)\cdot y.
$$

L'annulation pour tout $y$ équivaut à $d_{p+1}^{\mathsf T}x=0$. Il faut encore que $x$ soit un cycle, donc que $d_px=0$. Les deux conditions se regroupent en

$$
\boxed{H_p=\ker\begin{pmatrix}d_{p+1}^{\mathsf T}\\ d_p\end{pmatrix}.}
$$

### Q3.2

#### Solution

Prolongeons les effectifs par zéro hors de $[0,n]$. Notons $b=c[p]$, $a=c[p-1]$ et $h=c[p+1]$. La matrice de Q3.1 a $m=a+h$ lignes et $b$ colonnes. Les $h$ premières lignes portent les bords des simplexes de dimension $p+1$ transposés. Les $a$ dernières portent les coefficients de $d_p$.

```text
Betti(n, c, face, p)
    si p > n alors retourner 0
    b ← c[p]
    si b = 0 alors retourner 0
    a ← 0
    h ← 0
    si p > 0 alors a ← c[p−1]
    si p < n alors h ← c[p+1]
    m ← a + h
    si m = 0 alors retourner b
    allouer A de m lignes et b colonnes
    pour i de 1 à m faire
        pour j de 1 à b faire
            A[i,j] ← 0
    pour j de 1 à h faire
        s ← 1
        pour i de 0 à p+1 faire
            A[j,face[p+1,j,i]] ← s
            s ← −s
    si p > 0 alors
        pour j de 1 à b faire
            s ← 1
            pour i de 0 à p faire
                A[h+face[p,j,i],j] ← s
                s ← −s
    retourner DimensionNoyau(A, m, b)
```

Le signe écrit au rang $i$ est $(-1)^i$. Les numéros des faces d'un même simplexe sont distincts, donc aucune écriture de signe n'en écrase une autre. Pour $p=0$, le bloc de $d_0$ est vide. Pour $p=n$, c'est celui de $d_{n+1}^{\mathsf T}$ qui est vide. Si $m=0$, le noyau est tout $C_p$. Si $p>n$ ou si $b=0$, cet espace est nul. Dans chaque cas on renvoie donc **$\dim H_p$, soit $\beta_p$**.

Après les $mb$ mises à zéro, on écrit $(p+2)h$ signes en haut. Si $p>0$, on écrit aussi $(p+1)b$ signes en bas. Les écritures de signes occupent au plus $mb$ cases. La construction coûte donc $O(mb)$. Par Q1.6, pour $mb>0$, le coût total est

$$
\boxed{O\bigl(\min(m,b)^2\max(m,b)\bigr).}
$$

Cet ordre de grandeur est atteint. Pour au moins deux colonnes de travail, `GS` parcourt toutes les lignes pour chaque paire de colonnes. Pour une seule colonne, l'initialisation suffit à atteindre la borne. Les retours anticipés coûtent un nombre constant d'opérations.

### Q3.3

#### Solution

Posons $p=\dim\gamma$. L'hypothèse porte sur les faces strictes non vides. Aucun simplexe de $K$ ne contient $\gamma$, par fermeture du complexe sous le passage aux faces. L'effectif $f_p$ augmente d'une unité. La matrice $d_p$ reçoit la colonne $u=d'_p(\widehat\gamma)$ et la matrice $d_{p+1}$ reçoit une ligne nulle. Les autres matrices restent inchangées.

Si $\gamma$ crée un cycle, $u$ appartient à l'image de $d_p$. Aucun rang ne change. Par Q2.3,

$$
\boxed{\beta'_p=\beta_p+1.}
$$

Tous les autres nombres de Betti sont inchangés. Plus précisément, si $d_px=u$, la chaîne $\widehat\gamma-x$ est un cycle de degré $p$. Ce cycle n'est pas un bord car tous les bords ont une coordonnée nulle sur $\widehat\gamma$.

Dans le cas contraire, $p\ge1$ puisque $d'_0$ est nul. Seul $r_p$ augmente d'une unité. Cette hausse compense celle de $f_p$ au degré $p$ et donne au degré précédent

$$
\boxed{\beta'_{p-1}=\beta_{p-1}-1.}
$$

Tous les autres nombres de Betti sont inchangés.

### Q3.4

#### Solution

Posons $r=\dim\alpha$ et $L=K\cup\{\alpha\}$. Toute face stricte non vide d'$\alpha$ appartient à $K'$. Elle est distincte des deux simplexes retirés, donc appartient à $K$. Ainsi **$L$ est un complexe**. En revanche, $K\cup\{\beta\}$ contient $\beta$ sans sa face $\alpha$ et n'est donc pas un complexe.

Dans $K'$, le bord de $\beta$ se décompose sous la forme

$$
d^{K'}_{r+1}\widehat\beta=\varepsilon\widehat\alpha+z,
$$

avec $\varepsilon\in\{-1,1\}$ et $z\in C_r(K)$. En prenant le bord et en utilisant Q2.2, on obtient

$$
d^L_r\widehat\alpha=-\varepsilon d^K_r z.
$$

Ainsi $\alpha$ crée un cycle dans $K$. D'autre part, les simplexes de dimension $r+1$ de $L$ sont ceux de $K$. Leurs bords ont tous une coordonnée nulle sur $\widehat\alpha$. Le bord de $\beta$, de coordonnée $\varepsilon$, n'est donc pas dans l'image de $d^L_{r+1}$.

L'ajout d'$\alpha$ augmente d'une unité le nombre de Betti de degré $r$, puis celui de $\beta$ le diminue d'une unité, sans autre changement. **Une contraction conserve tous les nombres de Betti.**

### Q3.5

#### Solution

L'invariance de Q3.4 vaut dans les deux sens et se transmet le long d'une suite finie. **Deux complexes simplement homotopes ont les mêmes nombres de Betti.**

Pour le complexe de droite de la figure 1, supprimons successivement les paires suivantes.

| Étape | Face directe retirée | Simplexe retiré avec elle |
|---|---|---|
| 1 | $ef$ | $def$ |
| 2 | $f$ | $df$ |
| 3 | $g$ | $eg$ |
| 4 | $a$ | $ab$ |
| 5 | $bd$ | $bcd$ |
| 6 | $b$ | $bc$ |

Chacune des deux arêtes retirées avec un triangle n'appartient qu'à ce triangle. À son tour de retrait, chaque sommet du tableau n'appartient plus qu'à l'arête indiquée parmi les simplexes de dimension positive. Il reste les sommets $c,d,e$ et les arêtes $cd,ce,de$. C'est le contour de Q2.4 à renommage près. Ainsi

$$
\boxed{(\beta_0,\beta_1,\beta_2,\ldots)=(1,1,0,\ldots).}
$$

La caractéristique d'Euler est **$\chi(K)=0$**, en accord avec les sept sommets, neuf arêtes et deux triangles.

## Partie 4 — Champs de vecteurs discrets

### Q4.1

#### Solution

Par normalité, le partenaire $\beta$ d'$\alpha$ appartient à $K'$. Comme $\alpha=\alpha_{\max}(K')$ est de dimension maximale, il ne peut être la face directe de $\beta$. Ainsi **$\beta\triangleright\alpha$**.

Tout simplexe de $K'$ contenant strictement $\beta$ est de dimension maximale. S'il en existait un $\gamma$ distinct d'$\alpha$, son incidence avec $\beta$ serait non appariée par unicité du partenaire. On aurait donc un chemin de $\gamma$ à $\alpha$ passant par $\beta$.

Cela contredit le choix d'$\alpha$ parmi les simplexes de dimension maximale. Aucun simplexe conservé n'a donc pour face $\alpha$ ou $\beta$. La suppression d'une paire entière ne sépare aucun autre couple. **$K'\setminus\{\alpha,\beta\}$ est un sous-complexe normal.**

### Q4.2

#### Solution

La dimension maximale d'$\alpha$ assure qu'il n'est face d'aucun simplexe conservé. Comme $\alpha$ est critique, sa suppression ne prive aucun simplexe de son partenaire. Ainsi **$K'\setminus\{\alpha\}$ est un sous-complexe normal.**

### Q4.3

#### Solution

On compte dans $c_p(L)$ les simplexes critiques de dimension $p$ du sous-complexe normal $L$. Posons

$$
D_m(L)=\sum_{p=0}^m(-1)^{m-p}\bigl(c_p(L)-\beta_p(L)\bigr).
$$

En appliquant Q4.1 ou Q4.2 au simplexe choisi dans chaque sous-complexe non vide, on atteint le vide en un nombre fini de retraits. Parcourons cette suite en sens inverse. Au départ, tous les $D_m$ sont nuls. La normalité assure que les simplexes conservés gardent leur statut. Lorsqu'on réinsère un simplexe critique seul, toutes ses faces strictes non vides sont déjà présentes puisque l'étape de retrait ne supprimait que lui.

- La réinsertion d'une paire est l'inverse d'une contraction. Elle conserve les nombres de Betti et les effectifs de simplexes critiques.
- La réinsertion d'un critique de dimension $q$ qui crée un cycle augmente $c_q$ et $\beta_q$ d'une unité. Les écarts ne changent pas.
- Si le critique ne crée pas de cycle, Q3.3 impose $q\ge1$. Alors $c_q$ augmente d'une unité et $\beta_{q-1}$ diminue d'une unité. Pour $m<q-1$, aucun de ces termes n'intervient. Pour $m=q-1$, l'écart augmente d'une unité. Pour $m\ge q$, les deux contributions sont de signes opposés et se compensent.

Ainsi $D_m(K')$ est positif ou nul pour tout $m$, soit

$$
\boxed{\sum_{p=0}^m(-1)^{m-p}c_p(K')\ge \sum_{p=0}^m(-1)^{m-p}\beta_p(K').}
$$

Dans le calcul de $\chi(K')$, les deux simplexes de chaque paire ont des dimensions consécutives et leurs contributions s'annulent. Il reste l'égalité de Morse

$$
\boxed{\chi(K')=\sum_{p\ge0}(-1)^pc_p(K').}
$$

### Q4.4

#### Solution

Le complexe $K$ est normal dans lui-même. Avec $D_{-1}(K)=0$, l'addition des deux sommes alternées consécutives donne

$$
D_p(K)+D_{p-1}(K)=c_p(K)-\beta_p(K).
$$

Le membre de gauche est positif ou nul par Q4.3, donc pour tout $p\ge0$,

$$
\boxed{c_p(K)\ge\beta_p(K).}
$$

## Partie 5 — Évasivité

### Q5.1

#### Solution

On travaille sur toutes les parties de $V$ avec la famille de permutations de l'énoncé. En cas d'arrêt anticipé, on peut compléter l'ordre des questions par les indices inutilisés en ordre croissant. Deux entrées ayant le même historique jusqu'à l'arrêt reçoivent alors le même complément.

Considérons deux parties qui diffèrent par un seul sommet $x$. Soit $k$ le rang de la question sur $x$ dans la permutation de la plus grande. La propriété $(\ddagger)$ assure que les deux permutations coïncident jusqu'au rang $k$ inclus. Le sommet $x$ a donc le même rang dans les deux permutations.

Notons $t_\alpha=v_{\sigma_\alpha(n)}$ et posons

$$
\boxed{\check\alpha=\alpha\mathbin{\Delta}\{t_\alpha\}.}
$$

D'après l'observation précédente, $t_\alpha$ est dernier également pour $\check\alpha$, qu'il ait été ajouté ou retiré. Les deux permutations sont identiques. La plus petite des deux parties est donc appariée à la plus grande. Réciproquement, toute paire doit différer par le dernier sommet dans la permutation de la plus grande partie, qui est aussi le dernier dans celle de la plus petite. Ainsi **$\check\alpha$ est l'unique partenaire d'$\alpha$** et l'application ainsi définie est une involution sans point fixe.

### Q5.2

#### Solution

Prolongeons toute suite finie par une infinité de symboles $+\infty$, supérieurs à tout entier. La relation du sujet compare les deux prolongements au premier indice où ils diffèrent. En particulier, si une suite prolonge strictement l'autre, elle la précède.

Une suite ne diffère jamais d'elle-même, donc la relation est irréflexive. Supposons $A\prec B$ et $B\prec C$. Notons $i$ et $j$ les rangs respectifs des premiers désaccords. Avant $\min(i,j)$, les trois prolongements coïncident. Si $i<j$, la première inégalité subsiste car $B$ et $C$ coïncident encore à ce rang. Si $j<i$, c'est la seconde qui subsiste. Si $i=j$, la transitivité de l'ordre sur les symboles donne l'inégalité stricte entre les termes de $A$ et $C$ en cet indice.

Dans tous les cas, $A\prec C$. **La relation est un ordre strict.**

### Q5.3

#### Solution

Notons $L(\alpha)$ la liste croissante des rangs des réponses positives, notée $[\![\alpha]\!]$ dans l'énoncé. D'après Q5.1, passer à $\check\alpha$ modifie uniquement la présence du rang $n$ dans cette liste.

**Flèche montante.** Si $\beta\triangleright\alpha$, on a $\check\beta=\alpha$ et $\check\alpha=\beta$. La liste $L(\check\beta)$ prolonge strictement $L(\check\alpha)$ par le terme $n$. Elle la précède donc pour l'ordre de Q5.2.

**Flèche descendante.** On retire de $\beta$ un sommet pour obtenir $\alpha$. Soit $k$ le rang de ce sommet dans la permutation de $\beta$. On a $k<n$, sinon l'incidence serait appariée et la flèche monterait. Par $(\ddagger)$, les deux entrées donnent les mêmes réponses avant $k$. À ce rang, seule $\beta$ répond positivement. Ces faits restent vrais après basculement du dernier sommet de chaque entrée. Après le préfixe commun, $L(\check\beta)$ contient donc $k$ tandis que $L(\check\alpha)$ s'arrête ou passe à un rang supérieur.

Pour toute flèche $\beta\to\alpha$, on a ainsi

$$
\boxed{L(\check\beta)\prec L(\check\alpha).}
$$

Un circuit contredirait l'irréflexivité par transitivité. En se restreignant à $K$, les paires conservées relient une face directe à son simplexe et restent disjointes. Les flèches entre simplexes de $K$ gardent leur sens. **Le champ obtenu sur $K$ est acyclique.**

### Q5.4

#### Solution

Un simplexe est critique dans $K$ exactement lorsque son partenaire dans l'ensemble des parties de $V$ est hors de $K$. Soit $\varepsilon$ égal à un si le partenaire de $\varnothing$ appartient à $K$, et à zéro sinon. Le nombre de simplexes critiques appariés au vide vaut donc $\varepsilon$. En effet, le vide a pour unique partenaire le singleton formé du dernier sommet de sa permutation, et ce singleton n'appartient pas nécessairement à $K$ d'après la définition du complexe.

Chacun des autres critiques fournit une paire de parties non vides dont exactement une appartient à $K$. Ses deux éléments sont évasifs. Réciproquement, toute partie évasive appartient à une telle paire. Ces paires sont disjointes par Q5.1. Le nombre $N$ de parties évasives vérifie donc

$$
N=2\left(\sum_{p\in\mathbb N}c_p(K)-\varepsilon\right).
$$

Par Q5.3, on peut appliquer Q4.4 à ce champ. Puisque $\varepsilon\le1$, on obtient le théorème de Kahn-Saks-Sturtevant

$$
\boxed{N\ge2\left(\sum_{p\in\mathbb N}\beta_p(K)-1\right).}
$$

Si la somme des nombres de Betti vaut au moins deux, il existe une telle paire. Les deux entrées ont les mêmes questions et les mêmes réponses jusqu'à l'avant-dernière question et exigent des décisions différentes. **Aucun reconnaisseur ne peut donc toujours conclure en moins de $n$ questions.**

Pour chacun des complexes de la figure 1, cette somme vaut deux d'après Q2.4 et Q3.5. **Aucun des deux n'admet de reconnaisseur efficace.** Le pire cas impose respectivement trois et sept questions distinctes. Ces nombres suffisent aussi puisqu'en interrogeant tous les sommets une fois, on connaît entièrement la partie d'entrée.

## Bilan

Les deux complexes ont les mêmes nombres de Betti et une caractéristique d'Euler nulle. La somme de leurs nombres de Betti vaut deux. Les inégalités de Morse imposent alors au moins deux simplexes critiques pour tout champ issu d'un reconnaisseur. Au plus un d'entre eux est apparié au vide, ce qui laisse au moins une paire d'entrées non vides que seule la dernière réponse distingue.
