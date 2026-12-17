# ENS MP — Mathématiques-informatique 2003 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de quatre heures, sans calculatrice, étudie les permutations sous trois angles. La première partie compare deux nombres minimaux de mouvements pour ordonner une pile de cartes. La deuxième relie les sous-suites monotones aux tableaux de Young et dénombre des permutations par la correspondance de Robinson–Schensted. La troisième détermine des représentations irréductibles du groupe symétrique et leurs dimensions.

On écrit le mot $\sigma(1)\cdots\sigma(n)$ dans l’ordre de lecture des cartes. Le produit $\sigma\tau$ désigne $\sigma\circ\tau$. Multiplier à droite par $c_{ij}$ transporte la carte de la position $i$ à la position $j$, en conservant l’ordre relatif des autres cartes. On note $e$ la permutation identité.

## Partie 1 — Cartes, mélange et réussite

### Q1.1

#### Solution

Le produit vide représente $e$. Soit $\sigma=g_1\cdots g_r$ une écriture de longueur minimale en déplacements. L’inverse de $c_{ij}$ est $c_{ji}$, donc chaque facteur inverse est encore un déplacement. Le produit $g_r^{-1}\cdots g_1^{-1}$ représente $\sigma^{-1}$ en $r$ déplacements. Ainsi $U(\sigma^{-1})\le U(\sigma)$. L’application de cette inégalité à l’inverse donne

$$
\boxed{U(\sigma^{-1})=U(\sigma)}.
$$

La concaténation de deux écritures minimales fournit une écriture du produit, donc

$$
\boxed{U(\sigma\tau)\le U(\sigma)+U(\tau)}.
$$

### Q1.2

#### Solution

Supposons $i<j$. Si $j=i+1$, la transposition est le déplacement $c_{ij}$ et diffère de $e$. Si $j>i+1$, son support à deux éléments non consécutifs ne peut être celui d’un déplacement, qui est un intervalle d’entiers.

Dans ce dernier cas, amenons la carte de position $i$ en position $j$. La carte initialement en $j$ se trouve alors en $j-1$. La ramener en $i$ rétablit toutes les positions intermédiaires, d’où

$$
(i,j)=c_{ij}c_{j-1,i}.
$$

Ainsi **la longueur vaut un pour deux positions voisines et deux dans tous les autres cas**.

### Q1.3

#### Solution

Dans une sous-suite croissante de longueur maximale, supprimons la carte déplacée si elle y figure. Les autres cartes se retrouvent dans le même ordre après le déplacement. On perd donc au plus une unité de longueur. En appliquant également cet argument au mouvement inverse, on obtient

$$
\bigl|L(\sigma c_{ij})-L(\sigma)\bigr|\le 1.
$$

Comme $L(e)=n$, tout passage de l’identité à $\sigma$ demande au moins $n-L(\sigma)$ déplacements.

Réciproquement, dans la pile $\sigma$, marquons les cartes d’une sous-suite croissante de longueur maximale. Prenons une carte non marquée et insérons-la juste avant la première carte marquée de valeur supérieure, ou en fin de pile s’il n’en existe aucune. Marquons-la. Les cartes marquées restent dans l’ordre croissant et chacune des autres est traitée une seule fois.

On atteint ainsi $e$ en au plus $n-L(\sigma)$ déplacements. En inversant ces mouvements et en utilisant le minorant, on conclut que

$$
\boxed{U(\sigma)+L(\sigma)=n}.
$$

### Q1.4

#### Solution

Notons $m$ le nombre final de colonnes de la réussite. Dans une même colonne, les cartes arrivent par valeurs strictement décroissantes. Une sous-suite croissante en utilise donc au plus une par colonne, d’où $L(\sigma)\le m$.

Le bas de chaque colonne en est le minimum. Les minima sont strictement croissants de gauche à droite par récurrence sur le nombre de poses. En effet, chaque carte remplace dans cette liste le premier minimum qui lui est supérieur, ou prolonge la liste à droite si elle les dépasse tous.

À sa pose dans une colonne de rang $j>1$, une carte a donc à sa gauche, au bas de la colonne précédente, une carte plus petite et arrivée plus tôt. En partant de la dernière colonne et en remontant de proche en proche à ces prédécesseurs, on obtient, à rebours, une sous-suite croissante de longueur $m$. Ainsi

$$
\boxed{m=L(\sigma)}.
$$

### Q1.5

#### Solution

On note $b[j]$ l’indice dans le mot initial de la carte au bas de la colonne $j$. On enregistre pour chaque carte le prédécesseur de Q1.4 au moment de sa pose. L’indice $0$ marque l’absence de prédécesseur.

```text
m ← 0
pour i de 1 à n faire
    chercher le premier j entre 1 et m tel que σ(b[j]) > σ(i)
    si aucun ne convient alors
        m ← m + 1
        j ← m
    si j = 1 alors
        préd[i] ← 0
    sinon
        préd[i] ← b[j − 1]
    b[j] ← i

i ← b[m]
pour j de m à 1 par pas de −1 faire
    a[j] ← i
    i ← préd[i]
retourner (a[1], …, a[m])
```

Chaque lien fait décroître d’une unité le rang de colonne et diminue strictement l’indice et la valeur. Le remplissage de droite à gauche renvoie donc **une suite d’indices strictement croissante, de valeurs strictement croissantes et de longueur maximale** par Q1.4. La recherche peut se faire par dichotomie dans les minima ordonnés, soit $O(n\log n)$ opérations au total et $O(n)$ places.

Ainsi, sur le mot $7236154$ de la figure 1, les prédécesseurs du dernier indice conduisent aux indices $3$ puis $2$. On renvoie $(2,3,7)$, de valeurs $(2,3,4)$. Les minima finaux $(1,3,4)$ ne conviendraient pas puisque le $1$ apparaît après le $3$.

### Q1.6

#### Solution

L’échange de deux cartes voisines renverse leur ordre mutuel et conserve celui de toutes les autres paires de cartes. Le nombre d’inversions varie donc d’une unité en valeur absolue. Comme l’identité n’a aucune inversion, il faut au moins $\operatorname{Inv}(\sigma)$ échanges pour obtenir $\sigma$.

Tant que le mot n’est pas croissant, il présente une descente entre deux positions consécutives. Échanger ces deux cartes supprime exactement une inversion. On obtient ainsi $e$ après $\operatorname{Inv}(\sigma)$ échanges. La suite inverse réalise la borne, donc

$$
\boxed{K(\sigma)=\operatorname{Inv}(\sigma)}.
$$

### Q1.7

#### Solution

**Algorithme initial.** Notons $\rho$ la permutation courante et $\sigma$ l’entrée. Avant l’itération de rang $i$, les positions strictement supérieures à $i$ portent leur numéro et le compteur vérifie

$$
\mathrm{inv}+\operatorname{Inv}(\rho)=\operatorname{Inv}(\sigma).
$$

Ces propriétés sont vraies au départ. La carte de valeur $i$ se trouve en une position $k\le i$. Les $i-k$ cartes qu’elle doit franchir vers la droite sont toutes plus petites. Chacun des échanges de la ligne 5 supprime donc une inversion. La carte $i$ rejoint sa place sans toucher au suffixe déjà fixé et l’ajout de $i-k$ au compteur conserve l’égalité. Si $k=i$, il n’y a rien à faire.

En sortie, les cartes de $2$ à $n$ sont à leur place, donc la première aussi. Le mot courant est $e$, y compris si $n=1$. Le compteur renvoie bien **$K(\sigma)$ par Q1.6**.

**Variante de la ligne 5′.** Le mot $231$ devient $213$ en plaçant le $3$. On obtient ensuite $123$ en plaçant le $2$. Le compteur vaut deux. Or déplacer le $1$ en tête trie le mot en un seul mouvement et le mot initial diffère de $e$. Ainsi $U(231)=1$ et **la variante ne calcule pas toujours $U$**.

## Partie 2 — Tableaux de Young

### Q2.1

#### Solution

Soit $C(r,b)$ le nombre de partitions de $r$ en parts au plus égales à $b$. Le reste nul admet la seule partition vide. Pour $0<b\le r$, les partitions sans part $b$ sont comptées par $C(r,b-1)$. Ôter une part $b$ de celles qui en possèdent au moins une les met en bijection avec les partitions de $r-b$ en parts au plus égales à $b$.

```text
fonction Compter(r, b)
    si r = 0 alors retourner 1
    si b = 0 alors retourner 0
    si b > r alors retourner Compter(r, r)
    retourner Compter(r, b − 1) + Compter(r − b, b)

retourner Compter(n, n)
```

Les appels portent sur des entiers naturels de somme strictement décroissante. La distinction des deux cas est exhaustive et disjointe. Comme aucune part de $n$ ne dépasse $n$, **le résultat est $C(n,n)$**.

### Q2.2

#### Solution

À chaque insertion en ligne d’un entier $x$, la ligne du bas reçoit $x$ à la place du premier terme supérieur à $x$, ou à son extrémité droite si un tel terme n’existe pas. Les évictions ultérieures ne concernent que les lignes supérieures.

C’est exactement la mise à jour de la liste des minima de Q1.4. Les deux listes, vides initialement, coïncident donc après chaque préfixe du mot. Pour $\lambda=\operatorname{sh}(P(\sigma))$, il vient

$$
\boxed{\lambda_1=L(\sigma)}.
$$

### Q2.3

#### Solution

Étendons $P$ aux mots d’entiers strictement positifs et distincts, avec pour valeur le tableau vide $\Theta$ sur le mot vide. Notons $\ell_x$ et $c_x$ les insertions en ligne et en colonne.

Soit $a$ une lettre absente du mot $v$. Dans $P(av)$, l’insertion initiale de $a$ dans le vide peut se faire en colonne. Par la commutation admise, on peut la faire passer après toutes les insertions en ligne de $v$. Sur le tableau vide, on compare directement $\ell_x$ et $c_y$. Dans les deux ordres on obtient une colonne si $x<y$ et une ligne si $x>y$, avec les mêmes entrées ordonnées. Ainsi

$$
P(av)=c_a(P(v)).
$$

La transposition échange les deux règles d’insertion, donc $c_a(T^t)=(\ell_a(T))^t$. Par récurrence sur la longueur du mot, le cas vide étant immédiat, on en déduit

$$
\begin{aligned}
P(\overline{va})&=P(a\bar v)\\
&=c_a(P(\bar v))\\
&=c_a(P(v)^t)\\
&=P(va)^t.
\end{aligned}
$$

En particulier,

$$
\boxed{P(\bar\sigma)=P(\sigma)^t}.
$$

Une sous-suite décroissante du mot initial, lue à rebours, est croissante dans le mot miroir et réciproquement. Sa longueur maximale vaut donc $L(\bar\sigma)$. Par Q2.2 et transposition, c’est **le nombre de cases de la colonne de gauche de $P(\sigma)$**.

### Q2.4

#### Solution

Notons $p$ la largeur et $q$ la hauteur de $P(\sigma)$. Par Q2.2 et Q2.3, ces deux entiers valent respectivement $L(\sigma)$ et $L(\bar\sigma)$. Les $n^2$ cases sont contenues dans un rectangle d’aire $pq$, donc $\max(p,q)\ge n$. La question 1.3 donne

$$
\begin{aligned}
\min\{U(\sigma),U(\bar\sigma)\}&=n^2-\max(p,q)\\
&\le n(n-1).
\end{aligned}
$$

Pour chaque $r$ de $0$ à $n-1$, écrivons le bloc

$$
B_r=\bigl((r+1)n,(r+1)n-1,\ldots,rn+1\bigr).
$$

Prenons le mot $\sigma=B_0B_1\cdots B_{n-1}$. Une sous-suite croissante contient au plus une lettre de chaque bloc, et les premières lettres des blocs conviennent. Une sous-suite décroissante reste dans un seul bloc, qu’elle peut prendre en entier. Les deux maxima valent $n$, donc

$$
\boxed{U(\sigma)=n(n-1)}.
$$

$$
\boxed{U(\bar\sigma)=n(n-1)}.
$$

### Q2.5

#### Solution

**Image de l’algorithme.** L’insertion en ligne ajoute une case en conservant un tableau partiel. Le tableau $P$ contient finalement les nombres de $1$ à $n$. Dans $Q$, on inscrit la date de création de chaque case. Ses voisines de gauche et du dessous, quand elles existent, ont été créées plus tôt. Ainsi $P$ et $Q$ sont deux tableaux de Young de même forme et de taille $n$.

**Construction inverse.** Partons d’un couple quelconque de tels tableaux. Traitons les dates de $n$ à $1$ dans l’ordre décroissant. La case de $Q$ portant la plus grande date restante $i$ n’a de voisine ni à droite ni au-dessus. C’est donc un coin que l’on peut supprimer. On l’efface dans les deux tableaux en retenant son contenu $x$ dans $P$.

On descend ensuite dans $P$, une ligne à la fois, jusqu’à la ligne du bas incluse. Dans chaque ligne rencontrée, on remplace par $x$ **le terme le plus à droite strictement inférieur à $x$**, puis on donne à $x$ la valeur du terme remplacé. Après la dernière ligne, on pose $\sigma(i)=x$. Si le coin était déjà en bas, on garde sa valeur directement.

**Validité.** Supposons que $x$ provienne de la colonne $j$ de la ligne supérieure. Juste avant d’en sortir, il dominait strictement la case située au-dessous. Le terme à remplacer existe donc, dans une colonne $k\ge j$. La ligne reste croissante par le choix de $k$. Le voisin du dessous, s’il existe, était plus petit que l’ancienne valeur et reste plus petit que la nouvelle.

Si l’on vient de supprimer le coin en colonne $j$, la ligne supérieure s’arrête avant $j$, donc aussi avant $k$. Sinon, la case supérieure de colonne $j$ vient de recevoir une valeur plus grande que $x$. Par croissance de cette ligne, toute case supérieure de colonne $k$ est alors plus grande que $x$. Les colonnes restent donc croissantes. À chaque étape, une seule valeur quitte définitivement $P$, si bien que le mot restitué est une permutation.

**Réversibilité.** Supposons que la descente ait remplacé $y$ par $x$. Les termes à gauche sont inférieurs à $y$ et l’on a $x>y$. Réinsérer $y$ en ligne évince donc exactement $x$. De proche en proche, on recrée le coin retiré et son étiquette dans $Q$. Réciproquement, après une éviction de $x$ par $y$, les termes situés à droite sont tous supérieurs à $x$. La descente retrouve donc exactement $y$. Les deux opérations s’annulent dans les deux sens, ce qui établit **la bijection**.

**Dénombrement.** Pour une forme $\lambda$ fixée, les deux tableaux peuvent être choisis indépendamment, d’où $d_\lambda^2$ couples. Notons $A_k$ l’ensemble des permutations de $\mathfrak S_n$ telles que $L(\sigma)=k$. Par Q2.2, les formes correspondantes constituent l’ensemble $\mathcal P_{n,k}$ des partitions de $n$ de première part $k$. Ainsi

$$
\boxed{\# A_k=\sum_{\lambda\in\mathcal P_{n,k}}d_\lambda^2}.
$$

En prenant toutes les formes, on obtient

$$
\boxed{n!=\sum_{\lambda\vdash n}d_\lambda^2}.
$$

### Q2.6

#### Solution

Soit $I_n$ l’ensemble des permutations vérifiant $\sigma^2=e$. D’après le théorème de Schützenberger admis, l’inversion de la permutation échange ses deux tableaux. Par injectivité de la correspondance, les éléments de $I_n$ correspondent exactement aux couples $(T,T)$. Ainsi

$$
\boxed{\# I_n=\sum_{\lambda\vdash n}d_\lambda}.
$$

Une telle permutation échange les éléments de $k$ paires disjointes et fixe tous les autres points. On forme une liste ordonnée de $2k$ éléments distincts, ce qui donne $n!/(n-2k)!$ choix. On groupe ses éléments par paires consécutives. Chaque permutation est comptée $2^k k!$ fois, compte tenu des deux orientations de chaque paire et des permutations des paires. En incluant l’identité pour $k=0$, on obtient

$$
\boxed{\# I_n=\sum_{k=0}^{\lfloor n/2\rfloor}\frac{n!}{2^k\,k!\,(n-2k)!}}.
$$

## Partie 3 — Représentations linéaires du groupe symétrique

### Q3.1

#### Solution

En dimension un, une représentation s’identifie à un morphisme $\chi$ de $\mathfrak S_n$ dans $\mathbb C^*$. Toutes les transpositions sont conjuguées, car

$$
\sigma(i,j)\sigma^{-1}=(\sigma(i),\sigma(j)).
$$

Le groupe d’arrivée étant commutatif, leurs images ont une valeur commune $a$. Une transposition est son propre inverse, donc $a^2=1$. Comme les transpositions engendrent $\mathfrak S_n$, cette valeur détermine $\chi$.

Les deux possibilités sont réalisées par **la représentation triviale et la signature**, données respectivement par

$$
\chi_+(\sigma)=1,
$$

$$
\chi_-(\sigma)=\operatorname{sgn}(\sigma).
$$

La signature est multiplicative comme déterminant de la matrice de permutation. Les deux morphismes diffèrent sur $(1,2)$ puisque $n\ge 2$. Ils ne sont pas isomorphes, car la conjugaison par un scalaire ne modifie pas une représentation de dimension un.

### Q3.2

#### Solution

La somme proposée est sesquilinéaire et à symétrie hermitienne comme chacun de ses termes. Pour $u\ne 0$, les termes de $\langle u\mid u\rangle$ sont positifs ou nuls et celui de l’identité vaut $(u\mid u)>0$. On obtient donc **un produit scalaire hermitien**.

Pour $\tau\in\mathfrak S_n$, le changement d’indice $\sigma\mapsto\sigma\tau$ est bijectif, d’où

$$
\begin{aligned}
\langle\Psi(\tau)u\mid\Psi(\tau)v\rangle&=\sum_{\sigma\in\mathfrak S_n}(\Psi(\sigma\tau)u\mid\Psi(\sigma\tau)v)\\
&=\langle u\mid v\rangle.
\end{aligned}
$$

Si $F$ est stable par la représentation, prenons $u\in F^\perp$ pour ce nouveau produit et $v\in F$. Comme $\Psi(\tau^{-1})v$ appartient à $F$, on a

$$
\begin{aligned}
\langle\Psi(\tau)u\mid v\rangle&=\langle u\mid\Psi(\tau^{-1})v\rangle\\
&=0.
\end{aligned}
$$

Ainsi $F^\perp$ est stable. Si la représentation est réductible, on choisit $F$ propre non nul. Les deux termes de $E=F\oplus F^\perp$ sont de dimensions strictement inférieures à celle de $E$. En appliquant la même décomposition à chaque restriction réductible, on obtient par récurrence, le cas de dimension un étant irréductible,

$$
\boxed{E=\bigoplus_i E_i}
$$

où chaque $E_i$ est stable et chaque restriction $\Psi_{E_i}$ irréductible.

### Q3.3

#### Solution

Dans la base canonique, $S(\sigma)e_j=e_{\sigma(j)}$. Les coordonnées d’un vecteur sont donc permutées et leur somme conservée. L’hyperplan $H$ est stable, de dimension $n-1$, donc propre et non nul pour $n\ge 2$. Ainsi **$S$ est réductible**.

Pour $x\in H$ non nul, posons

$$
V_x=\sum_{\sigma\in\mathfrak S_n}\mathbb C S(\sigma)x.
$$

Cet espace est contenu dans $H$ et stable, car toute permutation permute les vecteurs de l’orbite. Deux coordonnées au moins sont distinctes, sinon leur somme nulle imposerait $x=0$. Choisissons $x_i\ne x_j$. La différence de deux vecteurs de l’orbite appartient à $V_x$ et s’écrit

$$
x-S((i,j))x=(x_i-x_j)(e_i-e_j).
$$

On obtient $e_i-e_j$, puis toutes les différences par permutation. Les différences $e_k-e_n$ pour $1\le k<n$ appartiennent à $H$ et sont libres par lecture des premières coordonnées. Elles forment une base de $H$. Ainsi

$$
\boxed{V_x=H}.
$$

Ceci vaut en particulier lorsque les coordonnées sont deux à deux distinctes. Tout sous-espace stable non nul de $H$ contient $V_x$ pour l’un de ses vecteurs non nuls, donc coïncide avec $H$. Ainsi **$S_H$ est irréductible**.

### Q3.4

#### Solution

**Groupe $\mathfrak S_3$.** Les formes $(3)$ et $(1,1,1)$ admettent chacune un seul tableau. Pour $(2,1)$, la case du bas à gauche porte $1$. Les deux autres peuvent recevoir $2$ et $3$ dans les deux ordres. Le résultat admis donne trois classes, de dimensions $1$, $1$ et $2$. Elles sont représentées par **la représentation triviale, la signature et $S_H$** d’après Q3.1 et Q3.3.

Notons $M_\sigma$ la matrice de $S_H(\sigma)$ dans la base $(e_1-e_3,e_2-e_3)$. Sa colonne de rang $j$ donne les coordonnées de $e_{\sigma(j)}-e_{\sigma(3)}$. On trouve

$$
M_e=\begin{pmatrix}1&0\\0&1\end{pmatrix}
$$

$$
M_{(1,2)}=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

$$
M_{(1,3)}=\begin{pmatrix}-1&-1\\0&1\end{pmatrix}
$$

$$
M_{(2,3)}=\begin{pmatrix}1&0\\-1&-1\end{pmatrix}
$$

$$
M_{c_{13}}=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}
$$

$$
M_{c_{31}}=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}
$$

**Dimension $n-1$.** Pour tout $n\ge 2$, choisissons

$$
\boxed{\lambda=(n-1,1)}.
$$

Le $1$ est en bas à gauche. La seule case supérieure peut porter n’importe quel nombre de $2$ à $n$, puis l’ordre des termes restants sur la ligne du bas est imposé. Ainsi $d_\lambda=n-1$.

**Groupes $\mathfrak S_4$ et $\mathfrak S_5$.** Le plus grand numéro occupe nécessairement un coin amovible. Réciproquement, tout tableau sur la forme obtenue en retirant ce coin se complète de manière unique en y inscrivant le plus grand numéro. On somme donc les nombres de tableaux obtenus pour les différents coins.

| Groupe | Forme $\lambda$ | Somme sur les coins amovibles | $d_\lambda$ |
|---|---|---|---|
| $\mathfrak S_4$ | $(4)$ | $1$ | $1$ |
| | $(3,1)$ | $2+1$ | $3$ |
| | $(2,2)$ | $2$ | $2$ |
| | $(2,1,1)$ | $1+2$ | $3$ |
| | $(1,1,1,1)$ | $1$ | $1$ |
| $\mathfrak S_5$ | $(5)$ | $1$ | $1$ |
| | $(4,1)$ | $3+1$ | $4$ |
| | $(3,2)$ | $2+3$ | $5$ |
| | $(3,1,1)$ | $3+3$ | $6$ |
| | $(2,2,1)$ | $3+2$ | $5$ |
| | $(2,1,1,1)$ | $1+3$ | $4$ |
| | $(1,1,1,1,1)$ | $1$ | $1$ |

À isomorphisme près, **$\mathfrak S_4$ a cinq représentations irréductibles** de dimensions $1,1,2,3,3$. **Le groupe $\mathfrak S_5$ en a sept** de dimensions $1,1,4,4,5,5,6$.

## Bilan

Le nombre minimal de déplacements est le complément à $n$ de la longueur croissante maximale. Le nombre minimal d’échanges voisins est le nombre d’inversions. Les deux longueurs monotones maximales donnent la largeur et la hauteur du tableau d’insertion.

Pour chaque forme $\lambda$, la correspondance de Robinson–Schensted compte $d_\lambda^2$ permutations et $d_\lambda$ permutations égales à leur inverse. Le même entier $d_\lambda$ donne la dimension de la représentation irréductible associée.
