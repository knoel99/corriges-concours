# ENS PC — Mathématiques-informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Combien de cartes faut-il déplacer pour remettre une pile en ordre ? La réponse change si l’on exige que deux cartes échangées soient voisines. Le problème part de cette différence pour aboutir, par un dénombrement de tableaux, aux dimensions des représentations irréductibles du groupe symétrique.

L’épreuve de PC, groupe I, commune aux ENS de Paris et de Lyon, dure **quatre heures sans calculatrice**. Les 17 questions se répartissent en trois parties.

- **Cartes, mélange et réussite (Q1.1 à Q1.7).** On cherche des minima, on prouve la validité d’un algorithme et on reconstruit une sous-suite par ses indices.
- **Tableaux de Young (Q2.1 à Q2.6).** La réussite se prolonge en un algorithme d’insertion. L’étape la plus délicate est d’en construire l’inverse en Q2.5.
- **Représentations linéaires (Q3.1 à Q3.4).** Le sujet fournit les définitions utiles. On mobilise les matrices de permutations, les produits scalaires et les sous-espaces stables.

On peut réserver environ 70 minutes à la première partie, 95 à la deuxième, 65 à la troisième et 10 à la relecture. La Q2.1 se traite indépendamment de la réussite. En cas de blocage sur la bijection, sa conclusion suffit pour aborder Q2.6. Les trois premières questions d’algèbre sont indépendantes des tableaux.

## 1 — Cartes, mélange et réussite

**Rappel de cours.** Dans le mot $\sigma(1),\ldots,\sigma(n)$, l’indice est une position et la valeur est le numéro d’une carte. Le produit s’écrit $(\sigma\tau)(k)=\sigma(\tau(k))$. La multiplication à droite par $c_{ij}$ déplace donc la carte de la position $i$ à la position $j$. Pour $i<j$, les cartes intermédiaires glissent d’une place vers la gauche, y compris celle qui occupait la position $j$.

### Q1.1

> [!INDICATION]
> Comment défaire une suite de déplacements ? Examiner d’abord l’inverse d’un seul déplacement.

> [!INDICATION]
> Pour un produit, partir de deux listes de déplacements de longueur minimale et chercher ce que garantit leur concaténation.

#### Solution

Notons $p=U(\sigma)$ et choisissons une écriture $\sigma=g_1\cdots g_p$ de cette longueur. L’identité correspond à une liste vide. En inversant le produit, on obtient

$$
\sigma^{-1}=g_p^{-1}\cdots g_1^{-1}.
$$

Chacun des facteurs reste autorisé puisque $c_{ij}^{-1}=c_{ji}$. Cette écriture de longueur $p$ prouve $U(\sigma^{-1})\le U(\sigma)$. L’inverse de $\sigma^{-1}$ étant $\sigma$, le même raisonnement fournit l’autre sens. Ainsi

$$
\boxed{U(\sigma^{-1})=U(\sigma)}.
$$

Prenons maintenant une écriture minimale de $\tau$ et plaçons ses facteurs à la suite de ceux de $\sigma$. En partant de l’identité et en appliquant les déplacements à droite, on obtient $\sigma\tau$ en $U(\sigma)+U(\tau)$ opérations. Par définition du minimum,

$$
\boxed{U(\sigma\tau)\le U(\sigma)+U(\tau)}.
$$

> [!METHODE]
> Pour majorer un coût minimal, tout procédé qui atteint le but convient. La concaténation peut coûter trop cher. Par exemple, deux déplacements inverses se compensent.

### Q1.2

> [!INDICATION]
> Comparer le support d’une transposition à celui d’un déplacement élémentaire. Que deviennent les cartes situées entre les deux positions ?

#### Solution

On peut supposer $i<j$ en échangeant les noms des indices. Le support d’un déplacement est tout l’intervalle entre sa position de départ et sa position d’arrivée. Une transposition ne modifie que deux positions.

Si $j=i+1$, on a précisément la transposition voulue en effectuant $c_{ij}$. Son coût vaut un car elle n’est pas l’identité.

Si $j>i+1$, aucun intervalle d’entiers n’est réduit aux deux points $i$ et $j$. Un déplacement ne peut suffire. Pour en trouver deux, écrivons $B$ pour le bloc des cartes intermédiaires dans l’identité. L’évolution du segment concerné est

$$
\begin{aligned}
(i,B,j)&\longrightarrow(B,j,i)\\
(B,j,i)&\longrightarrow(j,B,i).
\end{aligned}
$$

Le premier déplacement amène la carte $i$ en position $j$. Le second prend la carte $j$ en position $j-1$ et la ramène en position $i$. Le bloc $B$ est intact à la fin. Les deux cas donnent

$$
\boxed{U((i,j))=\min(2,|i-j|)}.
$$

### Q1.3

> [!INDICATION]
> Choisir une sous-suite croissante de longueur maximale avant un déplacement. Combien de ses cartes faut-il éventuellement écarter pour retrouver leur ordre après le déplacement ?

> [!INDICATION]
> Pour construire un tri, marquer les cartes d’une telle sous-suite. Chercher comment ajouter une marque sans déranger l’ordre relatif des cartes déjà marquées.

#### Solution

Une sous-suite est obtenue en lisant certaines positions, de gauche à droite, sans obligation de contiguïté. Notons $\pi=\sigma c_{ij}$. En omettant la carte déplacée si elle faisait partie d’une plus longue sous-suite croissante de $\sigma$, les autres cartes de cette sous-suite gardent leur ordre. Ainsi

$$
L(\pi)\ge L(\sigma)-1.
$$

Le déplacement inverse donne la même inégalité en échangeant les deux piles. Il en résulte

$$
|L(\pi)-L(\sigma)|\le 1.
$$

**Borne inférieure.** Dans l’identité, toute la pile est croissante. Après $p$ déplacements, la longueur maximale reste donc au moins égale à $n-p$. Appliqué à un chemin de longueur minimale vers $\sigma$, cet argument donne

$$
U(\sigma)\ge n-L(\sigma).
$$

**Réalisation de la borne.** Partons maintenant de $\sigma$. Marquons une sous-suite croissante de longueur $L(\sigma)$. Il suffit que la lecture des seules cartes marquées reste croissante. Pour une carte non marquée de valeur $x$, deux situations se présentent.

- S’il existe une carte marquée de valeur supérieure à $x$, on place $x$ immédiatement avant la première d’entre elles.
- Sinon, on place $x$ en fin de pile.

On marque alors $x$. Les cartes marquées qui la précèdent sont plus petites et celles qui la suivent sont plus grandes. L’opération préserve donc la propriété recherchée, même si d’autres cartes restent intercalées. Elle demande au plus un déplacement par carte nouvellement marquée.

Après $n-L(\sigma)$ ajouts de marques, toute la pile est croissante. On a trié $\sigma$ et, en inversant les opérations, on peut fabriquer $\sigma$ depuis l’identité pour le même coût. Les deux bornes coïncident et l’on obtient

$$
\boxed{U(\sigma)+L(\sigma)=n}.
$$

> [!PIEGE]
> Une carte marquée peut changer de position quand une autre carte passe devant elle. Seul l’ordre relatif des cartes marquées doit rester inchangé.

### Q1.4

> [!INDICATION]
> Examiner les cartes d’une même colonne dans leur ordre d’arrivée. En déduire une première comparaison entre le nombre de colonnes et la longueur cherchée.

> [!INDICATION]
> Au moment précis où une carte est posée, regarder la carte visible une colonne plus à gauche. Recommencer en se ramenant à la date où cette dernière a été posée.

#### Solution

**Ordre des cartes visibles.** Dans une colonne, chaque nouvelle carte a un numéro inférieur à tous ceux qui s’y trouvent. La carte du bas porte donc le plus petit numéro de sa colonne. Il suffit de regarder ces minima pour décider où poser la carte suivante.

Les valeurs du bas sont strictement croissantes de gauche à droite. C’est vrai pour une seule carte. Supposons-le vrai avant l’arrivée de $x$. Si $x$ est plus grande que toutes les valeurs visibles, elle ouvre une colonne à droite. Sinon, elle prend la place visible de la première valeur supérieure à $x$. Tous les termes précédents sont plus petits que $x$ et les suivants dépassent même l’ancienne valeur. La croissance est donc préservée.

**Majoration.** Soit $p$ le nombre final de colonnes. Dans une colonne, la chronologie de pose est celle des valeurs décroissantes. Une sous-suite croissante prend au plus une carte dans chacune. Donc

$$
L(\sigma)\le p.
$$

**Minoration.** Montrons que toute carte posée en colonne $r$ termine une sous-suite croissante de longueur $r$. Pour $r=1$, elle suffit à elle seule. Pour $r>1$, la carte visible en colonne $r-1$ à l’instant de la pose est plus petite et plus ancienne. Par récurrence, elle termine une sous-suite de longueur $r-1$ que la nouvelle carte prolonge. Une carte de la dernière colonne fournit ainsi la longueur $p$, d’où

$$
\boxed{L(\sigma)=p}.
$$

Sur la pile $(7,2,3,6,1,5,4)$ de la figure 1, on peut suivre les valeurs du bas sans dessiner le reste des colonnes.

```text
Rang    Carte    Colonne    Valeurs du bas
  1       7         1       7
  2       2         1       2
  3       3         2       2 3
  4       6         3       2 3 6
  5       1         1       1 3 6
  6       5         3       1 3 5
  7       4         3       1 3 4
```

> [!PIEGE]
> Les cartes finales $1,3,4$ sont apparues aux rangs $5,3,7$. La ligne du bas est triée, mais ces rangs ne sont pas croissants. Pour retrouver la bonne sous-suite, il faut conserver une information sur le passé.

### Q1.5

> [!INDICATION]
> Reprendre la construction de Q1.4 et déterminer ce qu’il faut mémoriser à l’arrivée d’une carte pour pouvoir retrouver plus tard celle qui la précède.

> [!INDICATION]
> Le sujet définit une sous-suite par des indices. Chercher le point de départ de la reconstruction dans la dernière colonne.

#### Solution

On lit les cartes une à une. L’indice $b_r$ indique quelle carte occupe actuellement le bas de la colonne $r$. Pour chaque indice $i$, on enregistre une fois pour toutes dans $a_i$ le rang de la carte qui, à l’arrivée de $\sigma(i)$, se trouve au bas de la colonne précédente. En première colonne, on adopte la valeur conventionnelle $0$, extérieure à l’ensemble des indices.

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

**Correction.** Si $a_i$ est non nul, il est strictement inférieur à $i$. La valeur $\sigma(a_i)$ est plus petite que $\sigma(i)$ et on a reculé d’une colonne. Les liens enregistrés ne sont jamais modifiés, même si les cartes visibles changent. Partant de $b_p$, on parcourt donc exactement $p$ cartes avant d’atteindre $0$. Le remplissage de la dernière case vers la première rend les indices et les valeurs croissants. La Q1.4 prouve la maximalité.

Dans la figure 1, la dernière carte, de valeur $4$, a pour prédécesseur la carte $3$ de rang $3$. Celle-ci a gardé comme prédécesseur la carte $2$ de rang $2$. L’algorithme renvoie donc **les indices $(2,3,7)$**, qui donnent les valeurs $(2,3,4)$.

**Coût.** Les valeurs $\sigma(b_r)$ étant triées, on peut localiser la colonne par dichotomie en $O(\log(p+1))$ comparaisons. La reconstruction est linéaire en $p$. Le coût total est $O(n\log n)$ en temps et $O(n)$ en mémoire.

> [!METHODE]
> Pour retrouver un objet optimal, associer à chaque choix le prédécesseur qui en justifiait la validité à sa date de création. La liste des meilleurs choix actuels peut alors évoluer sans détruire les solutions antérieures.

### Q1.6

> [!INDICATION]
> Classer les paires de cartes selon qu’elles contiennent zéro, une ou deux des cartes voisines échangées.

> [!INDICATION]
> Si aucune paire de voisins n’est mal ordonnée, quel est le mot lu sur la pile ?

#### Solution

Une inversion est une paire de positions $i<j$ telle que $\sigma(i)>\sigma(j)$. On peut aussi la reconnaître comme une paire de cartes dont la plus grande apparaît avant la plus petite.

Lorsque deux cartes voisines sont échangées, toute troisième carte reste du même côté des deux. Seul l’ordre mutuel des cartes échangées est inversé. L’échange crée donc une inversion si les deux cartes étaient en ordre croissant, et en supprime une dans le cas contraire. Le nombre d’inversions partant de zéro dans l’identité, on en déduit

$$
K(\sigma)\ge\operatorname{Inv}(\sigma).
$$

Pour atteindre cette borne, cherchons dans $\sigma$ deux cartes voisines en ordre décroissant. Il en existe tant que la pile n’est pas l’identité, car des inégalités croissantes entre tous les voisins imposeraient l’ordre croissant sur toute la pile. En échangeant ces deux cartes, on fait décroître d’une unité un entier naturel. Le procédé s’arrête donc et ne peut s’arrêter qu’à l’identité. Il a fallu exactement autant d’échanges qu’il y avait d’inversions. Ces échanges sont leurs propres inverses, donc on peut aussi reconstruire la pile initiale. Finalement,

$$
\boxed{K(\sigma)=\operatorname{Inv}(\sigma)}.
$$

### Q1.7

> [!INDICATION]
> Distinguer l’entrée de la permutation modifiée par la boucle. Au début du tour d’indice $i$, quelles positions ne seront plus touchées ?

> [!INDICATION]
> Mettre en rapport le compteur et les inversions qui restent. Pour éprouver la variante, partir d’une pile obtenue en déplaçant la plus petite carte de l’identité.

#### Solution

Notons $\sigma_0$ la pile donnée et $\pi$ son état courant. Le compteur est celui de l’énoncé, noté $\mathrm{inv}$.

**Initialisation.** Avant le tour d’indice $i$, on veut que chaque position $j>i$ porte déjà la carte $j$ et que

$$
\mathrm{inv}+\operatorname{Inv}(\pi)=\operatorname{Inv}(\sigma_0).
$$

Pour $i=n$, il n’y a aucune position à vérifier et le compteur vaut zéro. Les deux propriétés sont satisfaites.

**Conservation.** Les $i$ premières cartes portent exactement les numéros de $1$ à $i$. On a donc $k=\pi^{-1}(i)$ avec $k\le i$.

- Si $k=i$, la carte est à sa place et le compteur reste exact.
- Si $k<i$, la carte $i$ franchit successivement vers la droite les $i-k$ cartes situées entre sa position et la fin du préfixe. Elles sont toutes plus petites. Chaque échange supprime une inversion d’après Q1.6. L’augmentation du compteur de $i-k$ compense exactement cette diminution.

Dans les deux cas, la position $i$ est désormais fixée, les suivantes le restent et l’égalité est conservée.

**Sortie.** La boucle s’arrête après le tour $i=2$. Les cartes $2$ à $n$ sont en place, donc la première aussi. Pour $n=1$, la pile est déjà l’identité. Le nombre d’inversions restantes est nul. **Le compteur renvoyé vaut $\operatorname{Inv}(\sigma_0)$, donc $K(\sigma_0)$.**

**Variante.** Considérons la pile $(2,3,1)$. On l’obtient depuis l’identité en envoyant la carte $1$ tout au bout. Comme la pile diffère de l’identité, son coût $U$ est exactement $1$. Or la variante suit le parcours suivant.

- Pour placer le $3$, elle le prend en deuxième position et obtient $(2,1,3)$. Le compteur passe à $1$.
- Pour placer le $2$, elle le prend en première position et obtient $(1,2,3)$. Le compteur passe à $2$.

**La variante renvoie $2$ au lieu de $1$.** Elle décide de déplacer les grandes cartes, alors qu’il suffisait de remettre la plus petite en tête.

> [!METHODE]
> Une preuve de tri établit que la pile finale est ordonnée. Pour prouver l’optimalité, il faut en plus comparer le coût de ce tri à une borne valable pour tous les tris autorisés.

## 2 — Tableaux de Young

**Rappel de cours.** Une partition de $n$ est une liste décroissante au sens large d’entiers positifs de somme $n$. Son diagramme de Ferrers est aligné à gauche, avec la ligne la plus longue en bas. Dans la convention du sujet, la case $(j,i)$ est en colonne $j$ et en ligne $i$ en comptant depuis le bas.

Un tableau partiel contient des entiers positifs distincts qui croissent vers la droite et vers le haut. Un tableau de Young de taille $n$ utilise exactement les nombres de $1$ à $n$. Dans la figure 2, les deux premières lignes en partant du bas sont $(1,3,4)$ et $(2,5)$. Les deux suivantes contiennent seulement le $6$ puis le $7$. La forme du tableau est $(3,2,1,1)$.

### Q2.1

> [!INDICATION]
> Pour empêcher qu’une même partition soit comptée dans plusieurs ordres, ajouter un paramètre qui borne les parts autorisées.

> [!INDICATION]
> Distinguer les partitions qui utilisent la plus grande part autorisée de celles qui ne l’utilisent pas. Que reste-t-il après le retrait d’une occurrence de cette part ?

#### Solution

Notons $A(s,m)$ le nombre de partitions de $s$ dont les parts ne dépassent pas $m$. Pour $s$ et $m$ positifs, répartissons les partitions en deux classes disjointes.

- Celles sans part $m$ sont comptées par $A(s,m-1)$.
- Dans celles qui contiennent $m$, on retire la première part. Le reste est une partition de $s-m$ dont les parts peuvent encore atteindre $m$. Réciproquement, il suffit de remettre $m$ en tête de cette partition.

Cela justifie la récurrence

$$
A(s,m)=A(s,m-1)+A(s-m,m).
$$

Il existe une partition vide de zéro, même quand aucune part positive n’est autorisée. Un entier négatif ne se partitionne pas. Enfin, si $s>0$, la borne $m=0$ interdit toute partition. D’où l’algorithme récursif suivant.

```text
Fonction A(s,m)
    Si s = 0
        Retourner 1
    Si s < 0 ou m = 0
        Retourner 0
    Retourner A(s,m−1) + A(s−m,m)

Retourner A(n,n)
```

Chaque appel non terminal diminue $s+m$ d’au moins un et les cas négatifs sont immédiatement arrêtés. Comme une part de $n$ ne peut excéder $n$, **le nombre cherché est $A(n,n)$**.

Pour $n=4$, on retrouve les cinq partitions en les groupant selon leur plus grande part. Les deux plus grandes parts possibles donnent chacune une seule partition, $(4)$ ou $(3,1)$. La part maximale $2$ donne $(2,2)$ et $(2,1,1)$. Il reste $(1,1,1,1)$.

> [!PIEGE]
> Dans le second appel, diminuer aussi la borne des parts éliminerait les répétitions. On perdrait par exemple la partition $(2,2)$. Tester le cas $s=0$ en premier permet de compter une décomposition qui vient de se terminer.

### Q2.2

> [!INDICATION]
> Isoler ce que fait la procédure avant le premier changement de ligne. Comparer cette opération à la mise à jour des cartes visibles en Q1.4.

#### Solution

L’insertion en ligne commence au bas du tableau. Si la nouvelle valeur $x$ dépasse toutes celles de la ligne, on l’ajoute à droite, ce qui vaut aussi pour une ligne vide. Sinon, la plus petite valeur supérieure à $x$ est la première qui le dépasse en lisant de gauche à droite. Elle cède sa place à $x$ puis passe à la ligne suivante.

Les deux opérations possibles sur la ligne du bas sont exactement celles décrites en Q1.4 pour les cartes visibles. Après le premier renvoi, la procédure ne travaille que dans des lignes supérieures. Il suffit donc d’une récurrence sur la longueur du préfixe lu. Les deux listes sont vides au départ et subissent la même transformation à chaque arrivée.

La longueur finale de la ligne du bas est le nombre de colonnes de la réussite. En notant $\lambda$ la forme de $P(\sigma)$, on obtient

$$
\boxed{\lambda_1=L(\sigma)}.
$$

La figure 3 montre ce qui se passe pour les autres lignes. Quand le $4$ arrive dans $(1,3,5)$, il chasse le $5$. Celui-ci entre dans $(2,6)$ et renvoie le $6$, lequel remplace à son tour le $7$. Le $7$ crée une ligne. Durant ces trois dernières opérations, la ligne du bas reste $(1,3,4)$.

### Q2.3

> [!INDICATION]
> La transposition échange lignes et colonnes. Sur le tableau vide, comparer les deux manières d’insérer une seule lettre.

> [!INDICATION]
> Écrire le mot sous la forme $xw$, où $x$ est la première lettre. Utiliser la commutation admise pour reporter l’insertion de cette lettre à la fin du calcul.

> [!INDICATION]
> Pour la seconde assertion, suivre les indices d’une sous-suite lorsqu’on renverse l’ordre du mot entier.

#### Solution

**Miroir et transposition.** Pour mener la récurrence, on étend l’insertion à tout mot de lettres positives distinctes. Le résultat pour le mot vide est le tableau vide $\Theta$. L’insertion d’une lettre $x$ est notée $l_x$ en ligne et $c_x$ en colonne.

En insérant $x$ dans $\Theta$, les deux procédures donnent la même case contenant $x$. Pour construire $P(xw)$, on peut donc commencer par une insertion en colonne de $x$, puis insérer toutes les lettres de $w$ en ligne. Comme ces lettres sont distinctes de $x$ et entre elles, on peut commuter l’insertion en colonne avec chacune des insertions en ligne, en conservant l’ordre des lettres de $w$. Il vient

$$
P(xw)=c_x(P(w)).
$$

Échanger les axes du tableau transforme l’insertion en colonne en insertion en ligne. En transposant l’égalité précédente,

$$
P(xw)^t=l_x(P(w)^t).
$$

Supposons le résultat établi pour le mot $w$. On peut alors remplacer $P(w)^t$ par $P(\bar w)$. L’insertion en ligne de $x$ à ce stade donne $P(\bar w x)$. Le mot $\bar w x$ est exactement le miroir de $xw$. Le tableau vide étant son propre transposé, la récurrence est initialisée et prouve

$$
\boxed{P(\bar\sigma)=P(\sigma)^t}.
$$

**Longueur décroissante.** Si les indices $i_1<\cdots<i_r$ portent des valeurs décroissantes dans $\sigma$, on leur associe pour $1\le j\le r$ les positions

$$
h_j=n+1-i_{r+1-j}.
$$

Les positions $h_j$ sont croissantes et portent ces mêmes valeurs dans l’ordre croissant dans $\bar\sigma$. L’opération est réversible. La longueur maximale décroissante $D(\sigma)$ est donc la longueur maximale croissante du miroir. Par Q2.2, cette dernière est la largeur du tableau transposé, donc

$$
\boxed{D(\sigma)=\text{hauteur de la colonne de gauche de }P(\sigma)}.
$$

Dans l’exemple à sept cartes, la colonne de gauche a quatre cases. Les cartes $7,6,5,4$ apparaissent bien dans cet ordre aux rangs $1,4,6,7$.

> [!PIEGE]
> Le miroir lit les valeurs de droite à gauche. L’inverse donne la position de chaque valeur. Ces deux opérations interviennent à des endroits différents du sujet. La commutation admise porte sur une insertion en ligne et une insertion en colonne.

### Q2.4

> [!INDICATION]
> Quelle aire possède le plus petit rectangle à côtés parallèles aux axes contenant le diagramme de Ferrers ? Comparer cette aire au nombre de cases.

> [!INDICATION]
> Pour atteindre la borne, organiser les valeurs en blocs. Essayer de limiter les sous-suites croissantes à une carte par bloc et les décroissantes à un bloc.

#### Solution

La pile a ici $n^2$ cartes. D’après Q2.2 et Q2.3, la largeur et la hauteur du tableau sont $L(\sigma)$ et $L(\bar\sigma)$. L’aire du rectangle qui le contient donne

$$
L(\sigma)L(\bar\sigma)\ge n^2.
$$

Au moins une des deux longueurs est donc supérieure ou égale à $n$. Pour minimiser le coût, la Q1.3 invite à choisir le sens de lecture qui maximise la longueur croissante. On a exactement

$$
\min\{U(\sigma),U(\bar\sigma)\}=n^2-\max\{L(\sigma),L(\bar\sigma)\}.
$$

Ainsi

$$
\boxed{\min\{U(\sigma),U(\bar\sigma)\}\le n(n-1)}.
$$

Pour obtenir l’égalité simultanément dans les deux sens, cherchons une largeur et une hauteur toutes deux égales à $n$. Plaçons d’abord les valeurs de $1$ à $n$ dans l’ordre décroissant. Poursuivons avec celles de $n+1$ à $2n$ dans le même ordre, et ainsi de suite. Avec $b$ le numéro du bloc et $j$ la place dans le bloc, tous deux compris entre un et $n$, on définit

$$
\boxed{\sigma((b-1)n+j)=bn+1-j}.
$$

Par exemple, pour $n=3$, le mot est $(3,2,1,6,5,4,9,8,7)$.

- Dans un bloc, les valeurs décroissent. Une sous-suite croissante ne peut y prendre qu’un terme au plus. Prendre le dernier de chaque bloc donne bien $n$ termes croissants.
- Tout terme d’un bloc ultérieur dépasse tous ceux du bloc courant. Une sous-suite décroissante ne peut donc quitter le bloc où elle commence. Un bloc entier donne bien $n$ termes décroissants.

Les deux longueurs valent $n$ et **les deux coûts valent chacun $n(n-1)$**. Ce raisonnement couvre aussi $n=1$.

### Q2.5

> [!INDICATION]
> Dans le tableau des dates $Q$, localiser la case créée à la dernière étape. Quels voisins peut-elle avoir ?

> [!INDICATION]
> Revenir à une seule ligne. Si une insertion a chassé une valeur $x$, que peut-on dire des valeurs situées à droite de la case qui contenait $x$ ?

> [!INDICATION]
> Pour prouver que la procédure inverse fonctionne à partir d’un couple arbitraire, comparer les colonnes de deux remplacements successifs. Vérifier l’ordre vertical autant que l’ordre horizontal.

#### Solution

**1. Vérifier la nature de la sortie.** Chaque insertion ajoute au tableau partiel $P$ une case et une valeur nouvelle. À la fin, il contient exactement les valeurs de la permutation. Dans $Q$, on ajoute la même case à la même étape, en y inscrivant le rang de l’insertion. Les deux formes restent donc égales. Le voisin de gauche et le voisin du dessous d’une case nouvelle, s’ils existent, sont nécessairement plus anciens et portent des numéros plus petits. Il en résulte que $P$ et $Q$ sont bien des tableaux de Young de taille $n$ et de même forme.

**2. Trouver la règle de retour.** Dans une insertion directe, supposons que $y$ prenne la place de $x$. Alors $y<x$. Tous les termes situés à droite de cette place dépassaient $x$ avant le remplacement et n’ont pas changé. Une fois $x$ connu, on peut ainsi retrouver la position de $y$ dans la ligne modifiée. C’est **la dernière case dont la valeur est strictement inférieure à $x$**.

Le plus grand numéro présent dans $Q$ ne peut avoir de voisin à droite ni au-dessus puisque les numéros y seraient encore plus grands. Sa case est donc un *coin amovible*, dont la suppression laisse un diagramme de Ferrers. On connaît ainsi la case où commencer le retour.

```text
Pour i de n à 1 par pas de −1
    Repérer dans Q la case de i, en ligne h
    Lire dans x la valeur de P dans la même case
    Supprimer cette case dans P et dans Q
    Pour r de h−1 à 1 par pas de −1
        Dans la ligne r de P, chercher le dernier terme y inférieur à x
        Remplacer ce terme par x
        x ← y
    σ(i) ← x
Retourner σ
```

Si $h=1$, la boucle intérieure est vide. La carte restituée est simplement le numéro retiré de la ligne du bas.

**3. Justifier le retour pour toute paire.** Après la première suppression, les valeurs restantes de $P$ peuvent avoir des lacunes. Il suffit donc de travailler avec un tableau partiel. Supposons que la valeur $x$ à replacer provienne de la colonne $j$ de la ligne immédiatement supérieure.

- **Existence.** Avant le retrait ou le remplacement de $x$, la case juste en dessous existait et contenait un nombre plus petit que $x$. Cette ligne inférieure n’a pas encore été modifiée. La recherche réussit donc, en une colonne $k\ge j$.
- **Ordre horizontal.** À gauche de la case choisie, les valeurs sont inférieures à l’ancienne valeur $y$, elle-même inférieure à $x$. À droite, toutes dépassent $x$ par le choix de la dernière case possible et la distinction des valeurs.
- **Ordre vertical.** L’éventuel voisin du dessous était inférieur à $y$, donc reste inférieur à $x$. Au premier remplacement, la ligne supérieure vient de perdre son dernier terme en colonne $j$. Il n’y a donc rien au-dessus en colonne $k$. Aux étapes suivantes, la case supérieure en colonne $j$ a reçu une valeur strictement supérieure à $x$. Par croissance de cette ligne, l’éventuel voisin supérieur en colonne $k$ est lui aussi plus grand que $x$.

Ce contrôle permet de poursuivre avec $y$ en descendant d’une ligne. Chaque descente se termine et le tableau obtenu est encore partiel. Seule la valeur finalement sortie a disparu de l’ensemble des numéros. Les $n$ sorties redonnent donc toutes les valeurs de $1$ à $n$, une fois chacune.

**4. Vérifier les deux sens.** Pendant la descente, on a remplacé $y$ par $x$. À la remontée, une insertion en ligne de $y$ retrouverait $x$ comme premier terme plus grand, puisque tous les termes à sa gauche sont inférieurs à $y$. On reconstitue ainsi chaque ligne. Dans la ligne du coin supprimé, le numéro que l’on avait retiré dépassait tous les autres. Il s’ajoute donc à droite et recrée le coin, où l’on rétablit aussi la date dans $Q$. Toute paire a donc un antécédent.

Réciproquement, le raisonnement de l’étape 2 montre qu’un renvoi direct est nécessairement défait à la bonne place. La date dans $Q$ impose le point de départ. La permutation d’entrée est donc récupérée sans choix possible. **Robinson-Schensted est une bijection.**

**Exemple de la figure 4.** On peut lire les deux tableaux finaux par lignes, en commençant par le bas.

```text
Ligne    Valeurs de P    Dates de Q
  4           7              7
  3           6              5
  2           2 5            2 6
  1           1 3 4          1 3 4
```

La date $7$ désigne la case de la quatrième ligne. On retire le $7$ de $P$, qui reprend la place du $6$ dans la troisième ligne. Le $6$ reprend la place du $5$ dans la deuxième. Enfin, le $5$ reprend la place du $4$ dans la première. On récupère donc $\sigma(7)=4$. Il reste, de bas en haut, les lignes $(1,3,5)$, $(2,6)$ et $(7)$ dans le tableau des valeurs. C’est exactement le tableau avant l’insertion de la figure 3.

**5. Compter les couples.** Fixons une forme $\lambda$ de taille $n$. Les choix de $P$ et de $Q$ sont indépendants dès que la forme est imposée. Il existe donc $d_\lambda^2$ couples de cette forme. D’après Q2.2, la condition sur la longueur croissante revient à imposer $\lambda_1=k$. Si $N_{n,k}$ désigne le nombre de permutations de longueur croissante maximale $k$, on obtient

$$
\boxed{N_{n,k}=\sum_{\substack{\lambda\vdash n\\ \lambda_1=k}}d_\lambda^2}.
$$

En levant la restriction sur la première ligne, on compte les $n!$ permutations, d’où

$$
\boxed{n!=\sum_{\lambda\vdash n}d_\lambda^2}.
$$

> [!METHODE]
> Lorsqu’on construit l’inverse d’un algorithme, repartir d’une sortie effectivement observée aide à deviner la règle. La surjectivité exige ensuite de faire fonctionner cette règle sur tout objet de l’ensemble d’arrivée. C’est le rôle du contrôle des voisins à l’étape 3.

### Q2.6

> [!INDICATION]
> Traduire la condition sur le carré de la permutation en une condition sur son inverse. Appliquer le résultat admis de Schützenberger au couple de tableaux.

> [!INDICATION]
> Pour le calcul direct, partir d’une lettre qui n’est pas fixe et examiner ses deux premières images. Lorsqu’on décrit des paires par une liste, quels changements d’ordre décrivent la même permutation ?

#### Solution

**Par les tableaux.** La relation $\sigma^2=e$ signifie que $\sigma$ est son propre inverse. D’après le théorème admis, le passage à l’inverse échange $P$ et $Q$. Une permutation de carré $e$ donne donc un couple de tableaux identiques. Réciproquement, si les tableaux sont identiques, les couples associés à $\sigma$ et à $\sigma^{-1}$ coïncident. L’injectivité de Q2.5 permet de conclure que les deux permutations sont égales.

Pour chaque forme $\lambda$, on choisit ainsi un tableau et on l’utilise deux fois. En notant $I_n$ le nombre de permutations dont le carré vaut $e$, on trouve

$$
\boxed{I_n=\sum_{\lambda\vdash n}d_\lambda}.
$$

**Par les paires.** Soit $a$ un élément non fixe et $b$ son image. Comme le carré de la permutation fixe $a$, l’image de $b$ est nécessairement $a$. Toute permutation cherchée échange donc des paires disjointes et fixe les éléments restants. Réciproquement, une telle permutation a pour carré l’identité.

Fixons le nombre $k$ de paires. Pour remplir $2k$ places ordonnées avec des éléments distincts, on a $n!/(n-2k)!$ possibilités. On lit ensuite les éléments deux par deux. Échanger les deux éléments à l’intérieur de chacune des $k$ paires donne $2^k$ descriptions et permuter les paires en donne encore $k!$ fois autant. Toutes ces descriptions donnent la même permutation et ce sont les seules répétitions. Le cas $k=0$ compte l’identité. On en déduit

$$
\boxed{I_n=\sum_{k=0}^{\lfloor n/2\rfloor}\frac{n!}{2^k(n-2k)!\,k!}}.
$$

Avec quatre lettres, on obtient une identité, six transpositions et trois façons d’échanger deux paires disjointes, soit dix permutations. Cette somme permettra de contrôler les dimensions trouvées en Q3.4.

## 3 — Représentations linéaires du groupe symétrique

**Rappel de cours.** Une représentation associe à chaque permutation $\sigma$ un automorphisme $\Psi(\sigma)$ d’un même espace vectoriel complexe, en respectant le produit. Un sous-espace est stable s’il est envoyé dans lui-même par chacun de ces automorphismes. Il y a réductibilité si un même sous-espace non nul et distinct de l’espace entier convient pour tout le groupe.

### Q3.1

> [!INDICATION]
> En dimension un, de quelle nature sont les matrices inversibles ? Qu’impose le carré d’une transposition sur son image ?

> [!INDICATION]
> Observer l’effet d’un changement de noms des indices sur une transposition. Pour construire une représentation non constante, penser à l’effet d’un échange de colonnes sur un déterminant.

#### Solution

Une fois une base choisie, une représentation de dimension un est une application multiplicative $\chi$ à valeurs dans $\mathbb C^*$. Une transposition $t$ a pour carré l’identité. Son image vérifie donc

$$
\chi(t)^2=1.
$$

Chaque transposition a ainsi pour image $1$ ou $-1$. Pour voir qu’on ne choisit pas ces signes indépendamment, remarquons que

$$
\rho(i,j)\rho^{-1}=(\rho(i),\rho(j)).
$$

En choisissant les images de $i$ et $j$, on peut passer à toute autre transposition. Or, comme la multiplication des scalaires est commutative,

$$
\chi(\rho t\rho^{-1})=\chi(t).
$$

Toutes les transpositions ont donc la même image. Elles engendrent le groupe, ne serait-ce que parce que le tri de Q1.6 utilise seulement des échanges voisins. Il y a **au plus deux possibilités**.

La première est constante et respecte bien le produit,

$$
\boxed{\chi_+(\sigma)=1}.
$$

Pour réaliser le second choix, introduisons la matrice de permutation $S(\sigma)$ dont la colonne $j$ est le vecteur canonique $e_{\sigma(j)}$. Les actions successives de $S(\tau)$ puis de $S(\sigma)$ sur le vecteur canonique d’indice $j$ permutent deux fois son indice. On obtient $e_{\sigma(\tau(j))}$. Les matrices respectent donc le produit. Par multiplicativité du déterminant, on obtient la signature

$$
\boxed{\chi_-(\sigma)=\det S(\sigma)}.
$$

Une transposition échange deux colonnes de la matrice identité, donc son déterminant vaut $-1$. Puisque $n\ge 2$, une telle transposition existe et distingue les deux représentations.

> [!METHODE]
> Déterminer une application multiplicative sur des générateurs prouve l’unicité pour chaque choix possible. Il reste à prouver l’existence. Le déterminant évite ici d’avoir à comparer les parités de toutes les décompositions d’une même permutation.

### Q3.2

> [!INDICATION]
> Pour la positivité stricte de la somme, isoler le terme de l’identité. Puis appliquer le même élément du groupe aux deux vecteurs et réindexer la somme.

> [!INDICATION]
> Si un sous-espace est stable, chercher un supplémentaire stable à l’aide du produit scalaire que l’on vient de construire.

#### Solution

**Produit scalaire.** Sur un espace complexe, le produit scalaire est hermitien. On conserve la convention de linéarité du produit initial. La forme définie par

$$
\langle u\mid v\rangle=\sum_{\sigma\in\mathfrak S_n}(\Psi(\sigma)u\mid\Psi(\sigma)v)
$$

est sesquilinéaire et à symétrie hermitienne car chacun de ses termes l’est. Pour $v=u$, tous les termes sont réels positifs ou nuls et le terme de l’identité est $(u\mid u)$. Dès que $u$ est non nul, ce dernier est strictement positif. **La forme est donc un produit scalaire.**

**Invariance.** Fixons une permutation $\tau$. En appliquant $\Psi(\tau)$ aux deux vecteurs, la propriété de représentation donne

$$
\langle\Psi(\tau)u\mid\Psi(\tau)v\rangle=\sum_{\sigma\in\mathfrak S_n}(\Psi(\sigma\tau)u\mid\Psi(\sigma\tau)v).
$$

Quand $\sigma$ parcourt le groupe, $\sigma\tau$ le parcourt une fois exactement, l’opération inverse étant la multiplication à droite par $\tau^{-1}$. La somme est inchangée, d’où

$$
\boxed{\langle\Psi(\tau)u\mid\Psi(\tau)v\rangle=\langle u\mid v\rangle}.
$$

**Supplémentaire stable.** Supposons la représentation réductible et choisissons un sous-espace stable $F$ non nul et propre. Prenons son orthogonal pour le produit que nous venons de construire. Prenons $x\in F^\perp$ et $y\in F$. Écrivons $y$ comme l’image de $\Psi(\tau^{-1})y$ par $\Psi(\tau)$. L’invariance donne

$$
\langle\Psi(\tau)x\mid y\rangle=\langle x\mid\Psi(\tau^{-1})y\rangle.
$$

Comme la stabilité vaut aussi pour $\tau^{-1}$, le vecteur à droite dans ce dernier produit appartient à $F$. Le produit est donc nul. Pour tout $\tau$, le vecteur $\Psi(\tau)x$ appartient à $F^\perp$.

**Récurrence sur la dimension.** En dimension finie, une base orthonormée de $F$ se complète en une base orthonormée de $E$, donc

$$
E=F\oplus F^\perp.
$$

Les deux facteurs sont non nuls, stables et de dimensions strictement inférieures à celle de $E$. Une représentation irréductible, notamment en dimension un, constitue déjà un seul facteur. Sinon, on applique l’hypothèse de récurrence à chacune des deux restrictions. En réunissant les décompositions, on obtient **une somme directe de sous-espaces stables sur lesquels les représentations sont irréductibles**.

> [!PIEGE]
> Un supplémentaire quelconque de $F$ peut être envoyé sur un autre supplémentaire. C’est l’invariance du produit utilisé pour prendre l’orthogonal qui permet de garder le même sous-espace pour tous les éléments du groupe.

### Q3.3

> [!INDICATION]
> Que devient la somme des coordonnées sous une matrice de permutation ? Chercher ensuite une base de l’hyperplan constituée de différences de vecteurs canoniques.

> [!INDICATION]
> Soustraire au vecteur $x$ son image par une transposition. Pour la dernière assertion, examiner combien de coordonnées différentes sont réellement nécessaires.

#### Solution

**Stabilité.** La colonne $j$ de $S(\sigma)$ est $e_{\sigma(j)}$. Le coefficient $x_j$ passe donc en position $\sigma(j)$. La somme des coordonnées est conservée. Le noyau $H$ de la forme linéaire non nulle qui effectue cette somme est stable et de dimension $n-1$. Pour $n\ge 2$, c’est un sous-espace propre non nul. **La représentation $S$ est réductible.**

**Espace engendré par les images de $x$.** Fixons $x\in H$ et posons

$$
V_x=\sum_{\sigma\in\mathfrak S_n}\mathbb C S(\sigma)x.
$$

Cet espace est inclus dans $H$. Il contient $x$ en prenant l’identité. Il est stable car appliquer $S(\tau)$ à ses générateurs change simplement $\sigma$ en $\tau\sigma$. Pour deux indices distincts $i$ et $j$, seuls les coefficients de ces deux indices changent sous l’effet de la transposition. Par soustraction,

$$
x-S((i,j))x=(x_i-x_j)(e_i-e_j).
$$

Sous l’hypothèse que les coordonnées sont deux à deux distinctes, on peut diviser par $x_i-x_j$ pour chaque paire. Ainsi tous les vecteurs $e_i-e_j$ sont dans $V_x$. En particulier, les $n-1$ vecteurs $e_i-e_n$ pour $i<n$ y appartiennent. Ils sont indépendants par lecture des $n-1$ premières coordonnées. Ils engendrent $H$, car pour $z\in H$ la dernière coordonnée est imposée par les autres et l’on a

$$
z=\sum_{i=1}^{n-1}z_i(e_i-e_n).
$$

On conclut que

$$
\boxed{V_x=H}.
$$

**Irréductibilité de la restriction.** Partons d’un sous-espace non nul $F$ de $H$ stable par toutes les permutations. Prenons $x$ non nul dans $F$. Si toutes ses coordonnées valaient un même complexe $a$, la condition de somme nulle donnerait $na=0$, donc $x$ serait nul. On dispose donc d’au moins une paire d’indices avec $x_i\ne x_j$.

La soustraction précédente place $e_i-e_j$ dans $F$. Or on peut envoyer ce couple ordonné d’indices sur tout autre couple d’indices distincts en complétant la correspondance en une permutation. Par stabilité, toutes les différences appartiennent à $F$. On a donc $F=H$. **La représentation $S_H$ est irréductible.**

> [!PIEGE]
> Un vecteur non nul de $H$ peut avoir des coordonnées répétées, comme $(1,1,-2)$ en dimension trois. La première démonstration s’appuie sur des différences toutes non nulles. La dernière utilise une seule différence non nulle, puis la stabilité.

### Q3.4

> [!INDICATION]
> Énumérer les partitions de $3$ et compter leurs tableaux. Rapprocher les dimensions obtenues des représentations déjà construites.

> [!INDICATION]
> Pour calculer les matrices, reprendre la base de différences de Q3.3. Où l’image d’un vecteur de base doit-elle être placée dans la matrice ?

> [!INDICATION]
> Pour les dénombrements, repérer les cases possibles pour le plus grand entier. Comparer aussi une forme à sa transposée.

#### Solution

**Les classes pour $\mathfrak S_3$.** La classification admise associe une classe d’isomorphisme d’irréductibles à chaque partition de $n$. Sa dimension est le nombre de tableaux de la forme correspondante.

Les formes $(3)$ et $(1,1,1)$ n’acceptent chacune qu’un seul remplissage. Pour $(2,1)$, le coin inférieur gauche doit porter $1$. Les cases au-dessus et à droite peuvent recevoir $2$ et $3$ dans l’un ou l’autre ordre, ce qui donne deux tableaux. Il y a donc deux classes de dimension un et une de dimension deux.

Les deux représentations de Q3.1 sont irréductibles en dimension un et non isomorphes, car la conjugaison ne change pas un scalaire. La restriction $S_H$ de Q3.3 est irréductible de dimension deux pour $n=3$. On a ainsi **la liste complète, à isomorphisme près, formée de la représentation triviale, de la signature et de $S_H$**.

**Matrices de l’irréductible de dimension deux.** Prenons pour base de $H$ les vecteurs $u=e_1-e_3$ et $v=e_2-e_3$. On applique la permutation aux deux indices de chaque différence. Par exemple, les images successives des indices $1,2,3$ par le cycle $(1\,2\,3)$ sont $2,3,1$. Il envoie donc $u$ sur $e_2-e_1$, soit $v-u$. L’image de $v$ est $e_3-e_1$, soit $-u$. Les coordonnées de ces images constituent, dans cet ordre, les deux colonnes de la matrice.

Plus généralement, la colonne $j$ se déduit de

$$
S(\sigma)(e_j-e_3)=e_{\sigma(j)}-e_{\sigma(3)}.
$$

On obtient dans la base $(u,v)$ les six matrices suivantes.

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

Pour contrôler le sens des cycles, on peut multiplier la matrice de $(1\,2)$ à gauche de celle de $(2\,3)$. On retrouve la matrice de $(1\,2\,3)$ conformément à la convention de composition du sujet.

**Une forme de dimension $n-1$.** Dans le diagramme $(n-1,1)$, une seule case se trouve au-dessus de la ligne du bas. La case en bas à gauche contient $1$ car toutes les autres se déduisent de celle-ci en allant vers la droite ou vers le haut. On peut placer en haut n’importe lequel des nombres de $2$ à $n$, puis ranger les nombres restants en ordre croissant en bas. La colonne de gauche est alors croissante et toutes les autres n’ont qu’une case. Ce choix décrit chaque tableau exactement une fois, même pour $n=2$. Ainsi

$$
\boxed{d_{(n-1,1)}=n-1}.
$$

**Calcul des autres dimensions.** On s’appuie sur deux observations.

- Transposer un tableau échange les conditions de croissance des lignes et des colonnes. Cette opération est réversible, donc deux formes transposées ont le même nombre de tableaux.
- Le plus grand entier est dans un coin amovible, sans case à droite ni au-dessus. Une fois le coin choisi, le supprimer laisse un tableau de taille inférieure d’une unité. Réciproquement, ajouter dans ce coin le plus grand entier prolonge tout tableau de la forme réduite.

Si $\mathcal R(\lambda)$ désigne l’ensemble des formes obtenues par un tel retrait, cette seconde observation donne

$$
d_\lambda=\sum_{\mu\in\mathcal R(\lambda)}d_\mu.
$$

Pour la taille $4$, les lignes, les colonnes, la forme $(3,1)$ et sa transposée sont connues. Le carré $(2,2)$ n’a qu’un coin amovible. On retrouve $(2,1)$ en l’enlevant, ce qui donne **deux** tableaux.

Pour la taille $5$, il reste à calculer deux dimensions avant d’utiliser la symétrie.

- Pour $(3,2)$, enlever l’extrémité de la ligne du bas laisse $(2,2)$. Enlever celle du haut laisse $(3,1)$. Les deux nombres de tableaux sont $2$ et $3$, soit **cinq** au total.
- Pour $(3,1,1)$, les retraits donnent $(2,1,1)$ et $(3,1)$. Chacune de ces formes a trois tableaux, soit **six** au total.

En regroupant les formes transposées, on obtient **cinq classes pour $\mathfrak S_4$ et sept classes pour $\mathfrak S_5$**.

Pour $\mathfrak S_4$, les dimensions sont **1, 1, 2, 3, 3**.

- Les formes $(4)$ et $(1,1,1,1)$ donnent chacune une classe de dimension $1$.
- La forme $(2,2)$ donne la classe de dimension $2$.
- Les formes $(3,1)$ et $(2,1,1)$ donnent chacune une classe de dimension $3$.

Pour $\mathfrak S_5$, les dimensions sont **1, 1, 4, 4, 5, 5, 6**.

- Les formes $(5)$ et $(1,1,1,1,1)$ donnent chacune une classe de dimension $1$.
- Les formes $(4,1)$ et $(2,1,1,1)$ donnent chacune une classe de dimension $4$.
- Les formes $(3,2)$ et $(2,2,1)$ donnent chacune une classe de dimension $5$.
- La forme $(3,1,1)$ donne la classe de dimension $6$.

> [!METHODE]
> Deux contrôles numériques sont disponibles. Les sommes des dimensions valent $10$ et $26$. Ce sont les nombres de permutations de carré égal à l’identité pour les tailles $4$ et $5$ d’après Q2.6. Les sommes des carrés valent respectivement $24$ et $120$, comme l’impose Q2.5.

## Bilan

Trois raisonnements peuvent être réutilisés au-delà de ce problème.

- **Prouver qu’un coût est minimal.** En Q1.3 et Q1.6, on borne l’effet d’une opération sur une quantité entière, puis on construit un tri qui atteint la borne. La variante de Q1.7 montre l’intérêt de distinguer le nombre d’échanges du nombre de déplacements.
- **Retrouver les choix d’un algorithme.** En Q1.5, le prédécesseur d’une carte est celui qui était disponible lors de la pose. En Q2.5, la date portée par $Q$ localise la dernière case créée. Pour s’entraîner, on peut refaire la descente sur la figure 4 jusqu’au tableau vide.
- **Exploiter la stabilité.** En Q3.2, la somme sur le groupe permet de choisir un orthogonal stable. En Q3.3, les images par permutation d’une seule différence de vecteurs canoniques engendrent tout l’hyperplan.

Le lien entre les parties apparaît dans les dénombrements. Pour une forme donnée, la longueur de la ligne du bas mesure la plus longue sous-suite croissante. Le nombre de remplissages donne une dimension d’irréductible. En choisissant deux remplissages indépendants, on compte les permutations de cette forme.
