# ENS PC — Mathématiques-informatique 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, est commune aux ENS de Paris et de Lyon en PC, groupe I. Les sept premières questions comparent deux façons de mesurer le mélange d’une pile. Les six suivantes relient les sous-suites monotones aux tableaux de Young. Les quatre dernières étudient les représentations complexes du groupe symétrique.

On écrit une permutation par la suite de ses valeurs. Le produit $\sigma\tau$ désigne la composée $\sigma\circ\tau$. Ainsi, multiplier la pile à droite par $c_{ij}$ transporte la carte de la position $i$ à la position $j$ en conservant l’ordre relatif des autres cartes. Les algorithmes sont donnés en pseudo-code de haut niveau.

## 1 — Cartes, mélange et réussite

### Q1.1

#### Solution

Soit $\sigma=g_1\cdots g_p$ une décomposition minimale en déplacements, éventuellement vide. Comme $c_{ij}^{-1}=c_{ji}$, le produit $g_p^{-1}\cdots g_1^{-1}$ réalise $\sigma^{-1}$ avec le même nombre de déplacements. Ainsi $U(\sigma^{-1})\le U(\sigma)$. En appliquant cette inégalité à l’inverse, on obtient

$$
\boxed{U(\sigma^{-1})=U(\sigma)}.
$$

La concaténation de décompositions minimales de $\sigma$ et de $\tau$ fournit une décomposition de leur produit. Donc

$$
\boxed{U(\sigma\tau)\le U(\sigma)+U(\tau)}.
$$

### Q1.2

#### Solution

Supposons $i<j$. Si $j=i+1$, la transposition est le déplacement $c_{ij}$ et elle diffère de l’identité.

Sinon, tout déplacement unique qui aurait pour support $\{i,j\}$ devrait avoir ces deux positions pour extrémités. Or son support contient aussi toutes les positions intermédiaires. Un déplacement ne suffit donc pas. Partant de l’identité, on porte la carte $i$ en position $j$. On ramène ensuite la carte $j$ de la position $j-1$ à la position $i$. Les cartes intermédiaires retrouvent leur place. Par symétrie,

$$
\boxed{U((i,j))=\min(2,|i-j|)}.
$$

### Q1.3

#### Solution

Une sous-suite croissante de longueur maximale reste croissante si l’on en retire, au besoin, la seule carte déplacée. En appliquant aussi cet argument au déplacement inverse, on a

$$
|L(\sigma c_{ij})-L(\sigma)|\le 1.
$$

Partant de $L(e)=n$, il faut donc au moins $n-L(\sigma)$ déplacements pour obtenir $\sigma$.

Réciproquement, dans $\sigma$, marquons les cartes d’une sous-suite croissante de longueur $L(\sigma)$. Pour chaque carte non marquée, insérons-la immédiatement avant la première carte marquée de valeur supérieure, ou en fin de pile si une telle carte n’existe pas. Marquons-la à son tour. L’ordre des cartes marquées reste croissant, et chaque nouvelle marque coûte au plus un déplacement. La pile finale est l’identité. En inversant ces opérations, on obtient la majoration voulue. Ainsi

$$
\boxed{U(\sigma)+L(\sigma)=n}.
$$

### Q1.4

#### Solution

Chaque colonne décroît de haut en bas. Les cartes du bas portent donc les minima des colonnes. Leurs valeurs restent strictement croissantes de gauche à droite par récurrence sur le nombre de cartes posées. En effet, une carte $x$ remplace la première valeur du bas supérieure à $x$, ou prolonge la ligne à droite. Les valeurs précédentes sont plus petites et les éventuelles suivantes plus grandes.

Soit $p$ le nombre final de colonnes. Deux cartes d’une même colonne se présentent en ordre décroissant. Une sous-suite croissante en prend donc au plus une par colonne, d’où $L(\sigma)\le p$.

Toute carte posée en colonne $r>1$ peut être précédée par la carte alors au bas de la colonne $r-1$, plus petite et apparue plus tôt. Depuis une carte de la dernière colonne, ces choix successifs donnent, en sens inverse, une sous-suite croissante de longueur $p$. Ainsi

$$
\boxed{p=L(\sigma)}.
$$

### Q1.5

#### Solution

On note $b_r$ l’indice de la carte au bas de la colonne $r$. On note $a_i$ l’indice du prédécesseur choisi pour la carte d’indice $i$. L’indice $0$ marque l’absence de prédécesseur.

```text
p ← 0
Pour i de 1 à n
    Chercher le premier r parmi 1,…,p tel que σ(b_r) > σ(i)
    Si aucun ne convient
        p ← p + 1
        r ← p
    Si r = 1
        a_i ← 0
    Sinon
        a_i ← b_(r−1)
    b_r ← i
t ← b_p
Pour r de p à 1 par pas de −1
    i_r ← t
    t ← a_t
Retourner (i_1,…,i_p)
```

Chaque lien non nul ramène à la colonne précédente et diminue strictement l’indice et la valeur. Le remplissage à rebours donne donc **une suite d’indices croissants, de valeurs croissantes, de longueur maximale** d’après Q1.4. La recherche par dichotomie donne un temps $O(n\log n)$ et la mémoire utilisée est $O(n)$.

### Q1.6

#### Solution

L’échange de deux cartes voisines inverse leur ordre mutuel et préserve leur ordre relativement à toute autre carte. Le nombre d’inversions varie donc de $1$ en valeur absolue. Il est nul en $e$, d’où $K(\sigma)\ge\operatorname{Inv}(\sigma)$.

Tant que la pile n’est pas croissante, elle présente deux cartes voisines dans l’ordre décroissant. Les échanger supprime exactement une inversion. On atteint ainsi l’identité en $\operatorname{Inv}(\sigma)$ échanges, que l’on peut rejouer en sens inverse. Donc

$$
\boxed{K(\sigma)=\operatorname{Inv}(\sigma)}.
$$

### Q1.7

#### Solution

Notons $\sigma_0$ l’entrée et $\pi$ la pile courante. Avant le passage d’indice $i$, les positions strictement supérieures à $i$ sont fixées et

$$
\mathrm{inv}+\operatorname{Inv}(\pi)=\operatorname{Inv}(\sigma_0).
$$

Ces propriétés sont vraies au départ. Le préfixe de longueur $i$ contient les valeurs de $1$ à $i$. La position $k$ de $i$ est donc au plus $i$. Si $k<i$, les échanges successifs déplacent $i$ vers la droite jusqu’à la position $i$, en lui faisant franchir uniquement des cartes plus petites. Chacun supprime une inversion. Les $i-k$ inversions perdues sont ajoutées au compteur. Si $k=i$, il n’y a rien à faire. Dans les deux cas, la position $i$ est fixée et l’invariant est conservé.

À la sortie, la première carte est nécessairement $1$ et $\pi=e$. **L’algorithme renvoie donc $K(\sigma_0)$** par Q1.6, y compris si $n=1$.

**La variante ne calcule pas toujours $U$.** Sur le mot $(2,3,1)$, elle place d’abord la plus grande carte et obtient $(2,1,3)$. Elle place ensuite la carte $2$ et obtient l’identité. Elle renvoie donc $2$. Or le déplacement de la première carte à la dernière position transforme l’identité en $(2,3,1)$, de sorte que $U((2,3,1))=1$.

## 2 — Tableaux de Young

Les lignes des tableaux sont numérotées de bas en haut. La case $(j,i)$ est en colonne $j$ et en ligne $i$.

### Q2.1

#### Solution

Soit $A(s,m)$ le nombre de partitions de $s$ dont toutes les parts sont au plus $m$. Pour $s$ et $m$ strictement positifs, on sépare les partitions sans part $m$ de celles qui en ont au moins une. Dans le second cas, retirer une occurrence de $m$ donne bijectivement une partition de $s-m$ à parts au plus $m$.

```text
Fonction A(s,m)
    Si s = 0
        Retourner 1
    Si s < 0 ou m = 0
        Retourner 0
    Retourner A(s,m−1) + A(s−m,m)

Retourner A(n,n)
```

La partition vide est l’unique partition de zéro. À chaque appel récursif, $s+m$ décroît strictement et les arguments négatifs sont traités immédiatement. **Le résultat est $A(n,n)$**, toute part de $n$ étant au plus $n$.

### Q2.2

#### Solution

Après chaque préfixe du mot, la ligne du bas du tableau d’insertion coïncide avec les valeurs du bas des colonnes de la réussite. Les deux listes sont initialement vides. À l’arrivée de $x$, les deux listes remplacent par $x$ le premier terme qui lui est supérieur. Si ce terme n’existe pas, elles ajoutent $x$ à droite. Les renvois en ligne supérieure ne modifient plus la ligne du bas. Par récurrence et Q1.4,

$$
\boxed{\operatorname{sh}(P(\sigma))_1=L(\sigma)}.
$$

### Q2.3

#### Solution

Étendons $P$ aux mots de lettres positives distinctes, avec $P(\varnothing)=\Theta$. Notons $l_x$ et $c_x$ les insertions en ligne et en colonne. Sur le tableau vide elles donnent le même résultat. Dans le calcul de $P(xw)$, on peut donc insérer $x$ en colonne, puis commuter cette opération avec toutes les insertions en ligne des lettres de $w$, comme l’autorise l’énoncé. On obtient

$$
P(xw)=c_x(P(w)).
$$

Comme la transposition échange les deux insertions, on en déduit

$$
P(xw)^t=l_x(P(w)^t).
$$

Si $P(w)^t=P(\bar w)$, ce dernier tableau est $P(\bar w x)$. Or $\bar w x$ est le miroir de $xw$. La propriété est vraie pour le mot vide, donc par récurrence

$$
\boxed{P(\bar\sigma)=P(\sigma)^t}.
$$

En renversant l’ordre de lecture d’une sous-suite décroissante, on obtient une sous-suite croissante du mot miroir, et réciproquement. La longueur maximale décroissante $D(\sigma)$ est donc $L(\bar\sigma)$. D’après Q2.2, **elle est la hauteur de la colonne de gauche de $P(\sigma)$**.

### Q2.4

#### Solution

Soit $\sigma\in\mathfrak S_{n^2}$. Les $n^2$ cases du tableau tiennent dans un rectangle de largeur $L(\sigma)$ et de hauteur $L(\bar\sigma)$. Si les deux dimensions étaient strictement inférieures à $n$, l’aire serait insuffisante. En appliquant Q1.3 à la taille $n^2$, on trouve

$$
\boxed{\min\{U(\sigma),U(\bar\sigma)\}\le n(n-1)}.
$$

Prenons $n$ blocs successifs de $n$ valeurs consécutives, rangées en ordre décroissant dans chaque bloc, les blocs étant rangés par valeurs croissantes. Pour les indices $b,j\in\{1,\ldots,n\}$, cela donne

$$
\sigma((b-1)n+j)=bn+1-j.
$$

Une sous-suite croissante prend au plus un terme par bloc et peut en prendre un dans chacun. Une sous-suite décroissante reste dans un seul bloc et peut le prendre entier. Les deux longueurs maximales valent $n$. **Chacune des deux piles demande donc exactement $n(n-1)$ déplacements.**

### Q2.5

#### Solution

**Construction.** L’insertion en ligne ajoute une case à un tableau partiel. Le tableau $P$ contient finalement toutes les valeurs de $1$ à $n$. En inscrivant la date $i$ dans la case nouvelle de $Q$, on lui donne la même forme que $P$. Les voisins à gauche et en dessous, s’ils existent, sont déjà présents et portent des dates plus petites. Ainsi $Q$ aussi est un tableau de Young.

**Inversion.** Partons d’un couple quelconque de tableaux de même forme. On fait décroître $i$ de $n$ à $1$. À chaque étape, la case du plus grand numéro $i$ de $Q$ n’a de voisin ni à droite ni au-dessus. Supprimons ce coin dans les deux tableaux et appelons $x$ le numéro retiré de $P$.

Dans chaque ligne située plus bas, en descendant d’une ligne à la fois, remplaçons par $x$ le terme $y$ **le plus à droite parmi les termes strictement inférieurs à $x$**. Poursuivons avec $y$ comme nouvelle valeur à transporter. Après traitement de la ligne du bas, ou immédiatement si le coin y était, le nombre transporté donne $\sigma(i)$.

Justifions l’opération. Si $x$ vient de la colonne $j$, la ligne inférieure a en colonne $j$ une valeur plus petite, par croissance de la colonne avant modification. La colonne $k$ choisie existe donc et vérifie $k\ge j$. La ligne reste croissante par le choix de $y$. Le voisin inférieur éventuel était plus petit que $y$. Quant au voisin supérieur, il est absent lors du premier remplacement car la ligne supérieure se termine désormais avant $j$. Aux remplacements suivants, s’il existe, il est au moins égal à la valeur qui vient de remplacer $x$ en colonne $j$ de la ligne supérieure, donc strictement supérieur à $x$. Le tableau reste ainsi partiel.

Dans la ligne modifiée, réinsérer $y$ chasse précisément $x$, puisque les termes à gauche de l’ancienne place de $y$ étaient plus petits. En remontant, on retrouve donc chaque ligne. La valeur initialement retirée du coin se replace en bout de ligne, car elle dépassait tous les termes restants de cette ligne. Réciproquement, après un renvoi direct de $x$ par $y$, les termes à droite restent supérieurs à $x$. La descente retrouve donc bien $y$. Chaque étape inverse ôte de l’ensemble des numéros de $P$ la seule valeur restituée. On reconstruit ainsi une permutation unique et **la correspondance de Robinson-Schensted est bijective**.

**Dénombrements.** Une forme $\lambda$ fixée offre $d_\lambda$ choix indépendants pour chacun des deux tableaux. Soit $N_{n,k}$ le nombre de permutations de $\mathfrak S_n$ dont la plus longue sous-suite croissante a longueur $k$. La ligne du bas a longueur $\lambda_1$. D’après Q2.2,

$$
\boxed{N_{n,k}=\sum_{\substack{\lambda\vdash n\\ \lambda_1=k}}d_\lambda^2}.
$$

En comptant tous les couples,

$$
\boxed{n!=\sum_{\lambda\vdash n}d_\lambda^2}.
$$

### Q2.6

#### Solution

Le théorème de Schützenberger admis échange les tableaux quand on inverse la permutation. Par injectivité de la correspondance, $\sigma^{-1}=\sigma$ équivaut donc à $P(\sigma)=Q(\sigma)$. Notons $I_n$ le nombre de permutations de carré $e$, identité comprise. On choisit un seul tableau par couple diagonal, d’où

$$
\boxed{I_n=\sum_{\lambda\vdash n}d_\lambda}.
$$

Une permutation dont le carré est l’identité ne comporte que des points fixes et des paires échangées. Pour constituer $k$ paires, choisissons une liste ordonnée de $2k$ éléments distincts et regroupons-les deux par deux. Chaque permutation apparaît $2^k k!$ fois par échange dans chaque paire et permutation des paires. Les autres éléments sont fixes. Ainsi

$$
\boxed{\sum_{\lambda\vdash n}d_\lambda=\sum_{k=0}^{\lfloor n/2\rfloor}\frac{n!}{2^k(n-2k)!\,k!}}.
$$

## 3 — Représentations linéaires du groupe symétrique

### Q3.1

#### Solution

En dimension un, une représentation $\chi$ est à valeurs dans $\mathbb C^*$. Pour toute transposition $t$, on a $\chi(t)^2=1$. Les transpositions sont conjuguées, car conjuguer par une permutation revient à renommer les deux indices. Comme les scalaires commutent, elles ont toutes la même image. Elles engendrent $\mathfrak S_n$, donc deux représentations au plus sont possibles.

Notons $S(\sigma)$ la matrice envoyant chaque vecteur canonique $e_j$ sur $e_{\sigma(j)}$. Ces matrices se multiplient comme les permutations. Leur déterminant vaut $-1$ sur une transposition par échange de deux colonnes. Les deux représentations, distinctes pour $n\ge 2$, sont donc **la représentation triviale et la signature**, données respectivement par

$$
\boxed{\chi_+(\sigma)=1}
$$

et

$$
\boxed{\chi_-(\sigma)=\det S(\sigma)}.
$$

### Q3.2

#### Solution

La forme proposée est une somme finie de formes hermitiennes sesquilinéaires positives. Pour $u\ne 0$, le terme d’indice $e$ vaut $(u\mid u)>0$. La somme est donc **un produit scalaire hermitien**.

Pour $\tau\in\mathfrak S_n$, le changement d’indice $\rho=\sigma\tau$ permute les termes de la somme. Il donne

$$
\langle\Psi(\tau)u\mid\Psi(\tau)v\rangle=\langle u\mid v\rangle.
$$

Soit $F$ stable par toutes les images du groupe. Pour $x\in F^\perp$ relativement à ce produit et $y\in F$, l’invariance donne

$$
\langle\Psi(\tau)x\mid y\rangle=\langle x\mid\Psi(\tau^{-1})y\rangle.
$$

Le second membre est nul par stabilité de $F$. Ainsi $F^\perp$ est stable. Si la représentation est réductible, on choisit $F$ non nul et propre. La décomposition orthogonale $E=F\oplus F^\perp$ donne deux représentations de dimensions strictement plus petites. Une récurrence sur la dimension, les représentations irréductibles constituant les cas d’arrêt, fournit **une somme directe de sous-espaces stables portant des représentations irréductibles**.

### Q3.3

#### Solution

La permutation des coordonnées en préserve la somme. Ainsi $H$ est stable. Comme c’est un hyperplan de dimension $n-1$ et que $n\ge 2$, **$S$ est réductible**.

Soit $x\in H$ et soit $V_x$ le sous-espace engendré par les $S(\sigma)x$. Il est inclus dans $H$ et stable puisque la multiplication à gauche permute les éléments du groupe. Pour $i\ne j$,

$$
x-S((i,j))x=(x_i-x_j)(e_i-e_j).
$$

Lorsque les coordonnées sont deux à deux distinctes, $V_x$ contient donc tous les $e_i-e_j$. Les vecteurs $e_i-e_n$ pour $1\le i<n$ sont libres par lecture des premières coordonnées et forment une base de $H$. On a bien

$$
\boxed{\sum_{\sigma\in\mathfrak S_n}\mathbb C S(\sigma)x=H}.
$$

Plus généralement, soit $F$ un sous-espace stable non nul de $H$. Un vecteur non nul de $F$ ne peut avoir toutes ses coordonnées égales, car leur somme est nulle. La même différence fournit donc au moins un $e_i-e_j$ dans $F$. Par permutation des indices, $F$ les contient tous. Ainsi $F=H$ et **$S_H$ est irréductible**.

### Q3.4

#### Solution

**Cas de $\mathfrak S_3$.** Les formes $(3)$ et $(1,1,1)$ ont un tableau chacune. Pour $(2,1)$, le coin inférieur gauche contient $1$. Les deux autres cases reçoivent $2$ et $3$ dans les deux ordres. La classification admise donne donc trois classes de dimensions $1$, $1$ et $2$. D’après Q3.1 et Q3.3, **ce sont la représentation triviale, la signature et $S_H$**.

Dans la base $(e_1-e_3,e_2-e_3)$, les colonnes sont les coordonnées des $e_{\sigma(j)}-e_{\sigma(3)}$ pour $j\in\{1,2\}$ dans cet ordre. On trouve

$$
\begin{aligned}
S_H(e)&=\begin{pmatrix}1&0\\0&1\end{pmatrix}\\[4pt]
S_H((1\,2))&=\begin{pmatrix}0&1\\1&0\end{pmatrix}\\[4pt]
S_H((1\,3))&=\begin{pmatrix}-1&-1\\0&1\end{pmatrix}\\[4pt]
S_H((2\,3))&=\begin{pmatrix}1&0\\-1&-1\end{pmatrix}\\[4pt]
S_H((1\,2\,3))&=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}\\[4pt]
S_H((1\,3\,2))&=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}
\end{aligned}
$$

**Cas général.** Pour la forme $(n-1,1)$, le $1$ est en bas à gauche. La case au-dessus peut recevoir n’importe lequel des $n-1$ autres entiers. La ligne du bas se complète alors de façon unique en ordre croissant. Cela vaut aussi pour $n=2$, d’où

$$
\boxed{d_{(n-1,1)}=n-1}.
$$

**Cas de $\mathfrak S_4$ et $\mathfrak S_5$.** La transposition conserve le nombre de tableaux. Le plus grand numéro se place dans un coin amovible. L’enlever, ou le remettre, montre que $d_\lambda$ est la somme des nombres associés aux formes obtenues en retirant un tel coin.

La forme $(2,2)$ ne donne que $(2,1)$, donc sa dimension est $2$. Les retraits dans $(3,2)$ donnent $(2,2)$ et $(3,1)$. Leurs dimensions s’ajoutent pour donner $5$. Ceux dans $(3,1,1)$ donnent $(2,1,1)$ et $(3,1)$. Toutes deux ont dimension $3$, ce qui donne $6$ tableaux. En complétant par transposition, on obtient **cinq classes pour $\mathfrak S_4$ et sept pour $\mathfrak S_5$**.

- **Degré 4.** Les formes $(4)$ et $(1,1,1,1)$ donnent la dimension $1$. La forme $(2,2)$ donne la dimension $2$. Les deux autres formes, $(3,1)$ et $(2,1,1)$, donnent la dimension $3$. La liste des dimensions est **1, 1, 2, 3, 3**.
- **Degré 5.** Les formes $(5)$ et $(1,1,1,1,1)$ donnent la dimension $1$. Les formes $(4,1)$ et $(2,1,1,1)$ donnent la dimension $4$. Les formes $(3,2)$ et $(2,2,1)$ donnent la dimension $5$. La forme $(3,1,1)$ donne la dimension $6$. La liste est **1, 1, 4, 4, 5, 5, 6**.

## Bilan

Le coût d’un tri par déplacements est le nombre de cartes hors d’une plus longue sous-suite croissante. Avec des échanges voisins, le coût est le nombre d’inversions. La réussite donne la longueur maximale croissante. Le tableau d’insertion donne aussi, par sa hauteur, la longueur maximale décroissante. Pour une forme donnée, le nombre de tableaux est la dimension d’une irréductible et son carré compte les permutations de cette forme.
