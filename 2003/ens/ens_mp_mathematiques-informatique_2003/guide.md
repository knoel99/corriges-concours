# ENS MP — Mathématiques-informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment mesurer le désordre d’une pile de cartes si l’on peut déplacer une carte à une position quelconque ou seulement échanger deux voisines ? Cette épreuve de quatre heures sans calculatrice part de deux problèmes de tri. Elle mène à une bijection qui éclaire aussi le calcul des dimensions de représentations du groupe symétrique.

- **Cartes, mélange et réussite (Q1.1 à Q1.7).** On cherche des suites de mouvements les plus courtes possible. La réussite fournit un algorithme pour extraire une sous-suite croissante de longueur maximale.
- **Tableaux de Young (Q2.1 à Q2.6).** Les insertions codent une permutation par deux tableaux. Le passage le plus délicat est de reconstruire une entrée à partir de n’importe quel couple de même forme.
- **Représentations linéaires du groupe symétrique (Q3.1 à Q3.4).** On utilise les morphismes de groupes, les supplémentaires orthogonaux et les matrices de permutation. Le lien entre les deux dernières parties intervient surtout dans la dernière question.

**Organisation des quatre heures.** On peut prévoir 70 minutes pour la première partie, 95 pour la deuxième, 65 pour la troisième et 10 pour la relecture. Q1.1, Q1.2, Q2.1 et Q3.1 offrent des points d’entrée courts. En cas de blocage sur Q2.5, on peut utiliser la bijection annoncée pour traiter Q2.6, puis reprendre l’algèbre linéaire en Q3.2.

Les algorithmes sont donnés en pseudo-code de haut niveau, comme le demande le sujet. Pour les exemples, une écriture telle que $231$ désigne le mot des images d’une permutation. On réserve la notation $(i,j)$ à la transposition de deux positions lorsqu’il est question d’un produit de permutations.

## Partie 1 — Cartes, mélange et réussite

On compare d’abord le coût d’un déplacement arbitraire et celui d’un échange de cartes adjacentes. Le mot $7236154$ de la figure 1 permettra de suivre ce que la réussite conserve à chaque pose.

**Rappel de cours — Composition et positions.** On écrit $\sigma\tau$ pour $\sigma\circ\tau$. Le numéro qui se trouve à la nouvelle position $k$ est donc l’ancien numéro de la position $\tau(k)$. Prenons $i<j$. La multiplication à droite par $c_{ij}$ remplace le segment $a_i a_{i+1}\cdots a_j$ par $a_{i+1}\cdots a_j a_i$. Le mouvement opposé s’obtient avec $c_{ji}$.

### Q1.1

> [!INDICATION]
> Partir d’une écriture de longueur minimale de la permutation. Que devient chaque facteur quand on inverse le produit entier ?

> [!INDICATION]
> Distinguer la construction d’une écriture de l’affirmation qu’elle est minimale. Pour le produit de deux permutations, essayer de mettre deux listes de mouvements bout à bout.

#### Solution

L’ensemble $\mathcal U$ est stable par inversion, puisque $c_{ij}^{-1}=c_{ji}$. Prenons une écriture $\sigma=g_1\cdots g_r$ de longueur minimale. On autorise le produit vide lorsque $\sigma=e$.

$$
\sigma^{-1}=g_r^{-1}\cdots g_1^{-1}.
$$

Tous les facteurs de droite sont des déplacements autorisés. Il existe donc une écriture de l’inverse en $r$ mouvements, ce qui donne $U(\sigma^{-1})\le U(\sigma)$. En appliquant le même raisonnement à $\sigma^{-1}$, on obtient l’inégalité réciproque. Ainsi

$$
\boxed{U(\sigma^{-1})=U(\sigma)}.
$$

Prenons également une écriture minimale de $\tau$. En juxtaposant les deux listes de facteurs, dans cet ordre, on obtient une écriture de $\sigma\tau$. Le minimum sur toutes les écritures du produit vérifie donc

$$
\boxed{U(\sigma\tau)\le U(\sigma)+U(\tau)}.
$$

> [!METHODE]
> Une construction donne une borne supérieure sur un minimum. Pour prouver une égalité, chercher ensuite un obstacle qui s’applique à toutes les constructions. Ici, l’inversion permet d’utiliser deux fois la même borne.

### Q1.2

> [!INDICATION]
> Comparer le support d’un cycle autorisé à celui de la transposition. Séparer les positions voisines des autres.

> [!INDICATION]
> Après avoir envoyé la carte de gauche à l’extrémité droite du segment, repérer la nouvelle position de la carte qui se trouvait à droite.

#### Solution

On peut supposer $i<j$, puisque la transposition ne dépend pas de l’ordre de ses deux indices. Elle est distincte de l’identité et demande donc au moins un mouvement.

Si $j=i+1$, le cycle $c_{ij}$ est déjà la transposition cherchée. Sa longueur est **un**.

Supposons désormais $j>i+1$. Un déplacement élémentaire modifie toutes les positions entre ses deux extrémités, extrémités comprises. Or $(i,j)$ fixe notamment $i+1$. Le support $\{i,j\}$ n’est donc pas celui d’un déplacement.

Écrivons $A$ et $B$ pour les deux cartes à échanger, $w$ pour le mot non vide qui les sépare. Le premier déplacement, $c_{ij}$, transforme $AwB$ en $wBA$. La carte $B$ occupe maintenant la position $j-1$. Le second déplacement, $c_{j-1,i}$, donne $BwA$ et rétablit toutes les cartes intermédiaires à leur place. Ainsi

$$
(i,j)=c_{ij}c_{j-1,i}.
$$

La longueur minimale est donc **deux pour des positions non voisines**.

> [!PIEGE]
> Le second mouvement porte sur une position de la pile après le premier mouvement. Le cycle $c_{ji}$ annulerait exactement le déplacement $c_{ij}$.

### Q1.3

> [!INDICATION]
> Comparer les sous-suites avant et après un seul déplacement. Quelle carte suffit-il d’écarter pour retrouver le même ordre relatif ?

> [!INDICATION]
> Pour construire un tri économique, marquer les cartes d’une sous-suite croissante la plus longue possible. Chercher à étendre cet ensemble en ne déplaçant que la carte à y ajouter.

#### Solution

**Rappel de cours — Sous-suite.** On choisit des indices strictement croissants. Les valeurs aux indices retenus doivent ici être elles aussi strictement croissantes. Les indices peuvent être séparés par des positions ignorées.

**Borne inférieure.** Soit une sous-suite croissante de longueur $L(\sigma)$. Un déplacement peut changer les positions des autres cartes, mais il conserve leur ordre relatif. En écartant éventuellement la carte déplacée, il reste donc dans le nouveau mot une sous-suite croissante de longueur au moins $L(\sigma)-1$.

En appliquant le même argument au retour, on trouve

$$
\bigl|L(\sigma c_{ij})-L(\sigma)\bigr|\le 1.
$$

L’identité a une sous-suite croissante de longueur $n$. Sur un trajet de $r$ déplacements partant de l’identité, la longueur maximale diminue au total d’au plus $r$. Même si certains pas l’augmentent, il faut donc

$$
U(\sigma)\ge n-L(\sigma).
$$

**Construction qui atteint la borne.** Partons maintenant de $\sigma$ et marquons les cartes d’une sous-suite croissante de longueur $L(\sigma)$. On maintient la propriété que, lorsqu’on lit uniquement les cartes marquées, leurs valeurs augmentent.

1. Choisir une carte non marquée de valeur $x$.
2. La placer juste avant la première carte marquée plus grande qu’elle. Si toutes les cartes marquées sont plus petites, la placer en fin de pile. Si elle occupe déjà la position voulue, ne rien déplacer.
3. Marquer cette carte.

Les cartes déjà marquées gardent leur ordre et $x$ est inséré au bon rang parmi elles. Chaque étape ajoute une marque et coûte au plus un déplacement. Après $n-L(\sigma)$ étapes, la pile tout entière est croissante, donc égale à $e$. Le chemin inverse donne la majoration manquante, ce qui prouve

$$
\boxed{U(\sigma)+L(\sigma)=n}.
$$

> [!METHODE]
> Dans un problème de tri, décrire ce qui reste ordonné pendant les opérations. Une carte que l’on ne saisit jamais peut changer de position quand une autre la franchit. L’ordre relatif du groupe marqué suffit pour la preuve.

### Q1.4

> [!INDICATION]
> Suivre deux cartes placées dans une même colonne dans l’ordre de leur arrivée. Combien d’entre elles une sous-suite croissante peut-elle utiliser ?

> [!INDICATION]
> Au moment précis où une carte est posée ailleurs que dans la première colonne, regarder le bas de la colonne immédiatement à sa gauche. Conserver cette information même si une autre carte est posée ensuite.

#### Solution

Soit $m$ le nombre de colonnes à la fin de la réussite.

**Une borne imposée par les colonnes.** Une carte ajoutée au bas d’une colonne est plus petite que toutes les cartes déjà présentes dans cette colonne. Dans l’ordre chronologique, les valeurs reçues par une même colonne décroissent strictement. Une sous-suite croissante ne peut donc prendre deux cartes dans une même colonne. Cela donne $L(\sigma)\le m$.

**Ordre des minima.** Chaque carte du bas est le minimum de sa colonne. Au départ, il n’y en a qu’une. Supposons la liste des minima croissante juste avant la pose de $x$.

- Si $x$ dépasse le dernier minimum, on l’ajoute à droite.
- Sinon, on remplace le premier minimum supérieur à $x$. Tous ceux à sa gauche sont plus petits que $x$. Tous ceux à sa droite dépassent même le minimum remplacé.

L’ordre strict des minima est ainsi conservé. Voici la suite de ces listes pour la figure 1.

| Position lue | Carte | Colonne choisie | Minima après la pose |
|---|---|---|---|
| 1 | 7 | 1 | $7$ |
| 2 | 2 | 1 | $2$ |
| 3 | 3 | 2 | $2,3$ |
| 4 | 6 | 3 | $2,3,6$ |
| 5 | 1 | 1 | $1,3,6$ |
| 6 | 5 | 3 | $1,3,5$ |
| 7 | 4 | 3 | $1,3,4$ |

**Une sous-suite qui atteint la borne.** Toute carte posée en colonne $j>1$ a, à cet instant, un prédécesseur possible au bas de la colonne $j-1$. Ce prédécesseur est plus petit et est arrivé plus tôt. En partant d’une carte de la colonne $m$ et en remontant les prédécesseurs jusqu’à la première colonne, on traverse toutes les colonnes une fois. L’ordre inverse de cette chaîne fournit une sous-suite croissante de longueur $m$, donc $m\le L(\sigma)$. Finalement,

$$
\boxed{m=L(\sigma)}.
$$

> [!PIEGE]
> À la fin, les minima $1,3,4$ forment bien une liste ordonnée. Dans le mot, le $3$ est arrivé en troisième position et le $1$ en cinquième. Il est donc impossible de lire $1$ puis $3$ puis $4$ à des indices croissants.

### Q1.5

> [!INDICATION]
> Transformer la seconde moitié de la preuve de Q1.4 en algorithme. Se demander ce que l’on doit enregistrer pour retrouver une carte qui a depuis été recouverte.

> [!INDICATION]
> Distinguer l’indice de la carte actuellement au bas de chaque colonne et celui de la carte qu’on avait choisie comme prédécesseur à une date antérieure.

#### Solution

Les sous-suites de l’énoncé sont des suites **d’indices du mot initial**. Pour chaque colonne $j$, on retient dans $b[j]$ l’indice de son minimum actuel. Pour chaque position $i$, on fixe une fois pour toutes $\text{préd}[i]$, l’indice du prédécesseur choisi à la pose de la carte. L’indice fictif $0$ signale le début de la chaîne.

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

Pendant le premier parcours, la recherche de $j$ applique la règle de la réussite aux minima. Le lien enregistré en colonne $j>1$ désigne une carte arrivée plus tôt, plus petite et placée dans la colonne précédente. Les changements ultérieurs de $b$ laissent ce lien inchangé.

Pendant le second parcours, on part du bas de la dernière colonne et on suit exactement un lien par colonne. Les indices et les valeurs décroissent strictement à chaque lien. On remplit donc la réponse par la droite pour rétablir l’ordre demandé. Sa longueur $m$ est maximale d’après Q1.4.

Sur la figure 1, la dernière carte, de valeur $4$, renvoie au $3$ d’indice $3$. Lors de la pose de ce dernier, le bas de la première colonne était le $2$ d’indice $2$. On obtient **les indices $(2,3,7)$**, de valeurs $(2,3,4)$. La longueur est trois et Q1.3 donne un minimum de quatre déplacements.

**Coût.** Comme les minima sont triés, on peut chercher la première valeur strictement supérieure par dichotomie. On divise à chaque comparaison la taille de l’intervalle restant approximativement par deux. Le premier parcours coûte alors $O(n\log n)$ opérations, le second $O(n)$ au plus. Les indices mémorisés occupent $O(n)$ places.

> [!METHODE]
> Pour passer du calcul d’une longueur optimale à la production d’un exemple optimal, mémoriser le choix qui justifie chaque prolongement. Une seule chaîne de prédécesseurs sera lue à la fin.

### Q1.6

> [!INDICATION]
> Raisonner sur les paires de cartes identifiées par leurs valeurs. Quelles paires changent d’ordre lors d’un échange de deux voisines ?

> [!INDICATION]
> Chercher ensuite un échange toujours possible dans un mot non trié et qui fasse progresser le tri à chaque pas.

#### Solution

**Rappel de cours — Inversions.** Une inversion est une paire de positions $i<j$ pour laquelle $\sigma(i)>\sigma(j)$. Comme les cartes sont distinctes, on peut aussi compter les paires de valeurs dont la plus grande est avant la plus petite.

Échangeons deux cartes voisines. Toute troisième carte était avant les deux ou après les deux et reste du même côté. Seule la paire échangée change d’ordre. Le nombre d’inversions varie donc de $+1$ ou de $-1$. L’identité n’ayant aucune inversion, il faut au moins $\operatorname{Inv}(\sigma)$ échanges voisins pour construire $\sigma$.

Réciproquement, si toutes les paires voisines étaient en ordre croissant, le mot serait croissant par transitivité. Tant qu’il reste une inversion, on trouve donc deux termes voisins en ordre décroissant. Les échanger supprime exactement une inversion. Le nombre d’inversions est un entier naturel qui décroît strictement jusqu’à zéro, moment où le mot est l’identité.

Il a fallu exactement $\operatorname{Inv}(\sigma)$ échanges pour trier. Ces échanges sont leurs propres inverses, donc on peut parcourir la liste en sens contraire pour construire $\sigma$. Ainsi

$$
\boxed{K(\sigma)=\operatorname{Inv}(\sigma)}.
$$

### Q1.7

> [!INDICATION]
> Au début du tour de rang $i$, localiser les cartes plus grandes que $i$. En déduire quelles cartes le mouvement de la ligne 5 fait franchir à la carte $i$.

> [!INDICATION]
> Pour la variante, essayer une pile presque triée dont la plus petite carte arrive en dernier. Comparer le coût du choix de l’algorithme à celui d’un mouvement de cette seule carte.

#### Solution

**Rappel de cours — Invariant de boucle.** Il faut vérifier une propriété avant le premier tour, prouver qu’un tour la conserve et montrer ce qu’elle implique à la sortie. Un compteur de travail effectué peut être relié à une mesure du travail restant.

**Algorithme initial.** Gardons $\sigma$ pour la permutation d’entrée et notons $\rho$ le mot modifié au fil de la boucle. Avant l’itération de rang $i$, on affirme que les positions $i+1$ à $n$ portent chacune leur numéro et que

$$
\mathrm{inv}+\operatorname{Inv}(\rho)=\operatorname{Inv}(\sigma).
$$

Au début, le suffixe considéré est vide, le compteur est nul et $\rho$ est le mot d’entrée.

Supposons l’invariant vrai. Dans les $i$ premières positions, il reste exactement les valeurs de $1$ à $i$. Ainsi $k=\rho^{-1}(i)$ est au plus égal à $i$.

- Si $k=i$, la carte est déjà en place. Aucune opération n’est effectuée et le suffixe fixé s’allonge d’une position.
- Si $k<i$, la multiplication à droite par les transpositions successives de la ligne 5 déplace $i$ vers la droite jusqu’à sa place. Les $i-k$ cartes qu’elle franchit sont plus petites. Chaque échange supprime donc exactement une inversion. Le compteur augmente de $i-k$, le suffixe précédent ne change pas et la position $i$ est désormais correcte.

L’invariant passe ainsi au tour suivant. La boucle a $n-1$ tours. À la sortie, les positions de $2$ à $n$ sont fixées, ce qui force la première. Si $n=1$, le mot était déjà l’identité. Il ne reste aucune inversion et le compteur rend **$\operatorname{Inv}(\sigma)$, donc $K(\sigma)$**.

**Modification 5′.** La pile est modifiée de la même manière, mais chaque passage effectif à la ligne 5′ ne coûte qu’une unité au compteur. Prenons le mot $231$.

| Tour | Position trouvée | Mot après déplacement | Compteur modifié |
|---|---|---|---|
| $i=3$ | $k=2$ | $213$ | 1 |
| $i=2$ | $k=1$ | $123$ | 2 |

Amener directement le $1$ de la dernière à la première place donne le mot trié en une opération. Comme $231$ n’est pas l’identité, on a $U(231)=1$. **La variante ne renvoie donc pas toujours le minimum demandé.**

> [!PIEGE]
> Regrouper des échanges voisins en un seul déplacement conserve l’effet sur la pile. Cela ne prouve pas que le choix de la carte à déplacer soit optimal. Pour $n\ge 3$, considérons le mot $2,3,\ldots,n,1$. La variante déplace successivement toutes les cartes de $n$ à $2$, alors que le déplacement du $1$ suffit.

## Partie 2 — Tableaux de Young

La réussite conserve les minima des colonnes sur sa ligne inférieure. L’insertion en ligne traite aussi les valeurs évincées. On suivra séparément les valeurs présentes dans le tableau et les dates auxquelles ses cases ont été créées.

**Rappel de cours — Partitions et diagrammes.** Une partition de $n$ est une suite décroissante au sens large d’entiers strictement positifs de somme $n$. Dans le diagramme de Ferrers, la première part donne la longueur de la ligne du bas. Les lignes sont alignées à gauche. Dans $T(j,i)$, le premier indice désigne la colonne depuis la gauche et le second la ligne depuis le bas. Les entrées d’un tableau de Young croissent strictement vers la droite et vers le haut.

### Q2.1

> [!INDICATION]
> Une fois la première part choisie, quelle borne doit respecter la part suivante ? Introduire un second paramètre pour conserver cette information.

> [!INDICATION]
> Répartir les partitions en deux familles selon qu’elles contiennent ou non une part égale au plafond autorisé. Si l’on retire une telle part, peut-il en rester une autre ?

#### Solution

Notons $C(r,b)$ le nombre de partitions de l’entier restant $r$ en parts au plus égales à $b$.

Le reste nul peut être complété d’une unique façon, par la suite vide. Si $r>0$ et que le plafond vaut zéro, il n’y a aucune solution. Enfin, une part d’une partition de $r$ ne peut dépasser $r$, donc un plafond supérieur se ramène à $r$.

Quand le plafond $b$ est compris entre $1$ et $r$, distinguons deux familles.

- Si aucune part ne vaut $b$, on abaisse le plafond d’une unité.
- S’il existe une part $b$, on retire la première, qui vaut nécessairement $b$. Le reste est une partition de $r-b$ dont les parts peuvent encore atteindre $b$. L’opération réciproque consiste à remettre $b$ en tête.

Ces familles sont disjointes et recouvrent toutes les possibilités. Il vient

$$
C(r,b)=C(r,b-1)+C(r-b,b).
$$

L’algorithme récursif s’écrit alors

```text
fonction Compter(r, b)
    si r = 0 alors retourner 1
    si b = 0 alors retourner 0
    si b > r alors retourner Compter(r, r)
    retourner Compter(r, b − 1) + Compter(r − b, b)

retourner Compter(n, n)
```

À chaque appel récursif, l’entier naturel $r+b$ diminue strictement, ce qui prouve la terminaison. Le plafond initial $n$ n’exclut aucune partition. **La réponse est donc $C(n,n)$.**

> [!PIEGE]
> Après avoir retiré la première part de $(2,2)$, il faut pouvoir prendre un second $2$. Abaisser le plafond dans les deux branches ferait perdre cette partition. De même, une fois le reste annulé, il faut compter la solution que l’on vient d’achever.

### Q2.2

> [!INDICATION]
> Suivre le passage d’une seule lettre dans la ligne du bas. Comparer la position qu’elle y occupe à la colonne que lui attribue la réussite.

#### Solution

Les entrées d’un tableau partiel sont des entiers strictement positifs et distincts. Elles peuvent avoir des lacunes. Insérer $x$ en ligne consiste à commencer par la ligne du bas et à y chercher le premier terme strictement supérieur à $x$.

- S’il n’y en a aucun, on ajoute $x$ à droite, ce qui inclut le cas de la ligne vide.
- Sinon, $x$ remplace ce terme. Le terme évincé est inséré dans la ligne suivante et le reste de l’opération se déroule entièrement au-dessus de la ligne du bas.

Les deux cas donnent exactement la mise à jour des minima de Q1.4. La liste des minima et la ligne du bas sont initialement vides. Par récurrence sur la longueur du préfixe déjà lu, elles coïncident à chaque étape. Le nombre de minima est le nombre de colonnes de la réussite. Pour $\lambda=\operatorname{sh}(P(\sigma))$, on a donc

$$
\boxed{\lambda_1=L(\sigma)}.
$$

**Exemple des figures 2 et 3.** Arrêtons-nous avant la dernière insertion du mot $7236154$. Les lignes de bas en haut sont $(1,3,5)$, $(2,6)$ et $(7)$. Le $4$ évince le $5$ de la première ligne. Le $5$ évince à son tour le $6$, qui évince le $7$. Ce dernier crée la quatrième ligne. Le tableau a la forme $(3,2,1,1)$ et sa ligne du bas est $(1,3,4)$. On retrouve bien les trois minima de la figure 1, alors que les cartes situées au-dessus sont réparties différemment.

### Q2.3

> [!INDICATION]
> L’insertion de la toute première lettre dans un tableau vide peut se faire de deux manières. Exploiter la commutation fournie pour changer le moment où cette lettre est insérée.

> [!INDICATION]
> Écrire le mot comme un préfixe suivi d’une dernière lettre. Où se trouve cette lettre dans le mot miroir ? Examiner comment la transposition agit sur une insertion.

#### Solution

**Isoler la première lettre.** On emploie la même définition de $P$ pour tout mot d’entiers strictement positifs et distincts. Ainsi les préfixes et les suffixes sont autorisés, même lorsque leurs lettres ne sont pas les premiers entiers. Le mot vide donne $\Theta$. Notons $\ell_x$ l’insertion en ligne et $c_x$ l’insertion en colonne.

Considérons le mot $av$, où $v$ ne contient pas $a$. Les deux insertions de $a$ dans $\Theta$ donnent la même case unique. On peut donc commencer par $c_a$ et insérer ensuite en ligne les lettres de $v$.

Faisons passer $c_a$ après chacune de ces insertions, dans l’ordre. Au moment de chaque commutation, les deux lettres concernées sont distinctes et absentes du tableau déjà construit. Sur le tableau vide, comparons directement $c_y\circ\ell_x$ et $\ell_x\circ c_y$. Les deux ordres donnent les mêmes nombres rangés en colonne si $x<y$ et en ligne si $x>y$, toujours dans l’ordre croissant. Pour les tableaux non vides, on applique la commutation admise. Il reste

$$
P(av)=c_a(P(v)).
$$

**Renverser le mot.** La transposition échange la lecture d’une ligne de gauche à droite et celle d’une colonne de bas en haut. Elle conserve les comparaisons et échange la ligne suivante avec la colonne suivante. Ainsi

$$
c_a(T^t)=(\ell_a(T))^t.
$$

Montrons la propriété du miroir par récurrence sur la longueur. Le tableau vide est son propre transposé. Supposons la propriété vraie pour $v$ et considérons $va$. La lettre finale $a$ devient initiale dans le miroir. On peut donc appliquer la règle pour la première lettre, puis l’hypothèse de récurrence et enfin la règle de transposition.

$$
\begin{aligned}
P(\overline{va})&=P(a\bar v)\\
&=c_a(P(\bar v))\\
&=c_a(P(v)^t)\\
&=(\ell_a(P(v)))^t\\
&=P(va)^t.
\end{aligned}
$$

Pour une permutation, on a donc

$$
\boxed{P(\bar\sigma)=P(\sigma)^t}.
$$

**Lire une sous-suite décroissante.** Prenons des indices croissants $i_1,\ldots,i_r$ où les valeurs de $\sigma$ décroissent. Dans le miroir, considérons les positions définies par

$$
(j_1,\ldots,j_r)=\bigl(n+1-i_r,\ldots,n+1-i_1\bigr).
$$

Ces indices sont croissants et les valeurs y apparaissent dans l’ordre opposé à celui du mot initial, donc croissant. L’opération est réversible. La longueur décroissante maximale est ainsi $L(\bar\sigma)$. Par Q2.2, c’est la largeur de $P(\bar\sigma)$, donc **la hauteur de la colonne de gauche de $P(\sigma)$**. Sur l’exemple, les valeurs $7,6,5,4$ réalisent effectivement la hauteur quatre.

> [!PIEGE]
> Le miroir inverse l’ordre des positions. L’inverse d’une permutation donne la position de chaque valeur. Ces deux opérations jouent des rôles différents en Q2.3 et en Q2.6.

### Q2.4

> [!INDICATION]
> Inscrire le diagramme obtenu dans le plus petit rectangle qui le contient. Comparer le nombre de cases à l’aire de ce rectangle.

> [!INDICATION]
> Pour le cas d’égalité, organiser les nombres en blocs. Choisir des sens de variation opposés à l’intérieur de chaque bloc et d’un bloc au suivant.

#### Solution

**Borne.** La permutation porte cette fois sur $n^2$ éléments. Notons $p$ la largeur et $q$ la hauteur de son tableau d’insertion. D’après Q2.2 et Q2.3, ces dimensions valent respectivement $L(\sigma)$ et $L(\bar\sigma)$. Le rectangle de largeur $p$ et de hauteur $q$ contient les $n^2$ cases du tableau. Ainsi

$$
pq\ge n^2.
$$

Si les deux dimensions étaient strictement inférieures à $n$, ce serait impossible. L’une au moins atteint $n$. Or Q1.3 s’applique à la taille $n^2$, donc

$$
\begin{aligned}
\min\{U(\sigma),U(\bar\sigma)\}&=n^2-\max(p,q)\\
&\le n^2-n.
\end{aligned}
$$

On a bien la majoration par **$n(n-1)$**.

**Construction.** Pour que les deux nombres de déplacements atteignent la borne, on veut que les deux longueurs monotones maximales valent exactement $n$. Pour $r$ allant de $0$ à $n-1$, prenons les blocs

$$
B_r=\bigl((r+1)n,(r+1)n-1,\ldots,rn+1\bigr)
$$

et concaténons-les dans cet ordre. Pour $n=3$, cela donne le mot $321\,654\,987$.

Chaque bloc est décroissant, donc une sous-suite croissante prend au plus une valeur par bloc. Elle peut en prendre une dans chaque bloc, car toutes les valeurs d’un bloc sont plus petites que celles du suivant. Une sous-suite décroissante est au contraire confinée à un seul bloc, dont elle peut utiliser tous les termes. Les deux maxima valent bien $n$, même pour $n=1$. D’où

$$
\boxed{U(\sigma)=n(n-1)}.
$$

$$
\boxed{U(\bar\sigma)=n(n-1)}.
$$

### Q2.5

> [!INDICATION]
> Pour remonter d’une étape, lequel des deux tableaux permet de reconnaître la case créée en dernier ? Le nombre lu dans l’autre tableau à cet endroit est-il forcément la dernière lettre du mot ?

> [!INDICATION]
> Reconstituer une éviction dans une ligne. Après qu’un terme a été chassé, comparer ce terme aux valeurs qui se trouvent à droite de la case modifiée.

> [!INDICATION]
> Pour justifier la procédure sur un couple arbitraire, suivre la colonne de la valeur transportée et examiner la case qui se trouvait juste au-dessous d’elle.

#### Solution

**1. Vérifier l’ensemble d’arrivée.** À chaque tour, l’insertion en ligne conserve les entrées déjà présentes et ajoute la nouvelle valeur dans le tableau, avec une case supplémentaire. À la fin, $P$ est donc un tableau de Young numéroté de $1$ à $n$.

Le tableau $Q$ enregistre dans chaque case son instant de création. Pour que la forme soit à chaque étape un diagramme de Ferrers, la voisine de gauche et celle du dessous, si elles existent, doivent être présentes avant cette création. Leurs dates sont donc plus petites. Les entrées de $Q$ croissent vers la droite et vers le haut. Chaque date apparaît une fois et les deux formes coïncident.

**2. Retrouver le dernier ajout.** Partons de deux tableaux quelconques de même forme et de taille $n$. On remonte les étapes en ordre décroissant. Juste avant d’annuler l’étape $i$, la plus grande date encore inscrite dans $Q$ est $i$. La case de date $i$ n’a de voisine ni à droite ni au-dessus, car une telle voisine porterait une date supérieure. On peut enlever ce coin sans rompre la forme de Ferrers.

Supposons qu’une insertion ait remplacé $y$ par une valeur plus petite $z$. Avant l’insertion, tout ce qui était à droite dépassait $y$. Après l’insertion, la case de $z$ est donc la dernière de la ligne dont le contenu est inférieur à $y$. Cette observation suggère la procédure suivante.

```text
pour i de n à 1 par pas de −1 faire
    repérer la case de Q portant i et noter r sa ligne
    x ← contenu de cette case dans P
    retirer la case dans P et dans Q
    pour s de r − 1 à 1 par pas de −1 faire
        choisir dans la ligne s de P la dernière valeur inférieure à x
        échanger x avec le contenu de cette case
    σ(i) ← x
retourner σ
```

Lorsque le coin retiré est sur la ligne du bas, la boucle intérieure est vide. À une étape intermédiaire, $P$ peut contenir des nombres supérieurs à sa taille actuelle. C’est bien un tableau partiel qui est nécessaire ici.

**3. Prouver que la descente est toujours possible.** Le nombre $x$ que l’on transporte provient d’une colonne $j$ de la ligne immédiatement supérieure. Avant d’être retiré ou remplacé, il avait au-dessous de lui une valeur strictement plus petite, puisque la ligne inférieure est au moins aussi longue. Cette ligne n’a pas encore été modifiée pendant la descente. Il y a donc au moins un candidat et la colonne $k$ du candidat le plus à droite vérifie

$$
k\ge j.
$$

Notons $y$ la valeur choisie. Elle est remplacée par $x$, qui lui est supérieur. Il reste à vérifier les quatre directions.

- À gauche, toutes les valeurs étaient inférieures à $y$. À droite, elles sont supérieures à $x$ par le choix du dernier candidat et parce que les valeurs sont distinctes.
- En dessous, une éventuelle voisine était inférieure à $y$ et reste donc inférieure à $x$.
- Au-dessus, si l’on vient de supprimer le coin en colonne $j$, la ligne supérieure s’arrête désormais avant $j$. Sinon, la case de colonne $j$ vient de recevoir un nombre supérieur à $x$. À sa droite, les entrées sont encore plus grandes. Dans les deux cas, la contrainte verticale en colonne $k$ est respectée.

Le tableau partiel reste donc valide à chaque échange. Après traversée de la ligne du bas, une seule valeur a quitté le tableau, celle affectée à $\sigma(i)$. En fin de procédure, chaque valeur de départ est sortie une fois. On a construit une permutation.

**4. Vérifier les deux compositions.** Lorsqu’on annule une insertion effective, la dernière valeur inférieure au nombre évincé désigne précisément la case qui l’avait évincé, comme observé au point 2. On retrouve donc l’ancien tableau et la lettre introduite.

Inversement, après un échange de la descente qui a remplacé $y$ par $x$, tout ce qui précède cette case est inférieur à $y$. Le premier terme supérieur à $y$ est désormais $x$. Lorsqu’on réinsère la lettre récupérée en bas, on parcourt donc exactement les mêmes cases en sens contraire. En haut du trajet, on restitue le nombre retiré en bout de ligne et on recrée le coin à la date correspondante. Ceci prouve **la bijection de Robinson–Schensted**.

**Lecture de la figure 4.** La date $7$ de $Q$ est au sommet de la première colonne. Le retrait correspondant dans $P$ fait partir la valeur $7$. Les lignes se lisent ici dans l’ordre de la descente.

| Ligne visitée | Contenu avant l’échange | Valeur à placer | Contenu après l’échange | Valeur emportée |
|---|---|---|---|---|
| 3 | $6$ | $7$ | $7$ | $6$ |
| 2 | $2,5$ | $6$ | $2,6$ | $5$ |
| 1 | $1,3,4$ | $5$ | $1,3,5$ | $4$ |

On retrouve le tableau de gauche de la figure 3 et la dernière lettre $\sigma(7)=4$.

**5. Compter par forme.** Pour une forme $\lambda$ donnée, chacun des deux tableaux peut être choisi parmi $d_\lambda$ possibilités. Les choix étant indépendants, on obtient $d_\lambda^2$ couples. Notons $A_k$ l’ensemble des permutations de $\mathfrak S_n$ telles que $L(\sigma)=k$. Par Q2.2, il faut retenir exactement les partitions de $n$ dont la première part vaut $k$. Notons leur ensemble $\mathcal P_{n,k}$. Alors

$$
\boxed{\# A_k=\sum_{\lambda\in\mathcal P_{n,k}}d_\lambda^2}.
$$

En prenant toutes les formes, on obtient

$$
\boxed{n!=\sum_{\lambda\vdash n}d_\lambda^2}.
$$

> [!METHODE]
> Retrouver l’entrée à partir d’une sortie que l’on sait réalisée prouve l’injectivité. Pour la surjectivité, il faut pouvoir partir d’un couple quelconque de tableaux de même forme, faire tous les retraits et justifier que la reconstruction redonne ce couple.

### Q2.6

> [!INDICATION]
> Reformuler la condition sur le carré de la permutation en faisant intervenir son inverse. Utiliser ensuite l’effet de l’inversion sur le couple de tableaux.

> [!INDICATION]
> Pour compter directement les permutations cherchées, partir d’un point qui n’est pas fixe et regarder son image puis l’image de celle-ci. Repérer les ordres artificiels qu’introduit une liste de points.

#### Solution

Notons $I_n$ l’ensemble des $\sigma\in\mathfrak S_n$ telles que $\sigma^2=e$. Cette condition équivaut à $\sigma^{-1}=\sigma$. Par le théorème de Schützenberger admis, la permutation inverse a pour tableaux ceux de la permutation initiale, échangés.

Si la permutation appartient à $I_n$, ses deux tableaux sont donc égaux. Réciproquement, si les deux tableaux sont égaux, la permutation et son inverse ont la même image et coïncident par injectivité de Robinson–Schensted. Pour chaque forme $\lambda$, il reste à choisir un unique tableau $T$ pour former le couple $(T,T)$. Ainsi

$$
\boxed{\# I_n=\sum_{\lambda\vdash n}d_\lambda}.
$$

**Dénombrement direct.** Si $\sigma(a)=b$ avec $b\ne a$, alors $\sigma(b)=a$. Les points non fixes se répartissent donc en $k$ paires disjointes. Le nombre $k$ va de zéro à $\lfloor n/2\rfloor$.

On énumère d’abord $2k$ points distincts dans un ordre donné, en disposant de $n$ choix pour le premier, puis $n-1$ pour le second, et ainsi de suite. On lit ensuite les points deux par deux. Ce procédé fournit $n!/(n-2k)!$ listes, mais chaque décomposition en paires est obtenue plusieurs fois.

- Les deux points de chacune des $k$ paires peuvent permuter, ce qui donne $2^k$ possibilités.
- Les $k$ paires peuvent être rangées dans $k!$ ordres.

Ces choix sont indépendants et rendent compte de toutes les répétitions. En divisant puis en sommant, on trouve

$$
\boxed{\# I_n=\sum_{k=0}^{\lfloor n/2\rfloor}\frac{n!}{2^k\,k!\,(n-2k)!}}.
$$

Pour $n=4$, on compte l’identité, six transpositions et trois répartitions en deux paires. On retrouve dix tableaux au total, un nombre que l’on pourra contrôler avec la liste de Q3.4.

> [!PIEGE]
> La condition est $\sigma^2=e$. L’identité en fait partie et correspond au terme de rang zéro, même si l’on réserve parfois le mot « involution » aux éléments d’ordre exactement deux.

## Partie 3 — Représentations linéaires du groupe symétrique

On cherche à décomposer l’action d’un groupe sur un espace vectoriel. Les trois premières questions reposent sur des propriétés élémentaires des permutations et des espaces de dimension finie. On retrouvera les tableaux de Young pour compter les classes d’isomorphisme en Q3.4.

**Rappel de cours — Stabilité.** Une représentation $\Psi$ associe à chaque permutation un automorphisme et respecte les produits. Un sous-espace est stable si toutes les images de ses vecteurs y restent, pour toutes les permutations. La stabilité pour la permutation inverse garantit alors que la restriction est surjective. Une représentation irréductible a pour seuls sous-espaces stables le sous-espace nul et l’espace entier.

### Q3.1

> [!INDICATION]
> Identifier le groupe linéaire d’une droite complexe. Quel effet la commutativité du groupe d’arrivée a-t-elle sur les images de deux éléments conjugués ?

> [!INDICATION]
> Étudier l’image d’une transposition et se rappeler qu’une permutation est un produit de transpositions. Vérifier ensuite que chaque possibilité se réalise.

#### Solution

Une fois une base choisie sur une droite complexe, les automorphismes sont les multiplications par des nombres complexes non nuls. On cherche donc les morphismes $\chi$ de $\mathfrak S_n$ dans $\mathbb C^*$.

L’action sur les deux indices échangés et sur tous les autres donne

$$
\sigma(i,j)\sigma^{-1}=(\sigma(i),\sigma(j)).
$$

On peut envoyer tout couple d’indices distincts sur tout autre couple d’indices distincts. Comme le produit des scalaires est commutatif, la conjugaison laisse l’image par $\chi$ inchangée. Toutes les transpositions ont donc une même image $a$.

Le carré d’une transposition est l’identité, donc $a^2=1$. De plus, les transpositions engendrent $\mathfrak S_n$, si bien qu’il y a au plus deux morphismes. Les deux possibilités sont réalisées par

$$
\chi_+(\sigma)=1,
$$

$$
\chi_-(\sigma)=\operatorname{sgn}(\sigma).
$$

La signature est multiplicative, par exemple parce qu’elle est le déterminant de la matrice de permutation. Elle vaut $-1$ sur une transposition, échange de deux colonnes de l’identité. Comme $(1,2)$ existe pour $n\ge 2$, **la représentation triviale et la signature sont distinctes**. Un changement de base sur une droite ne modifie aucun scalaire, donc elles ne sont pas isomorphes.

### Q3.2

> [!INDICATION]
> Pour la positivité stricte, isoler un seul terme de la somme. Pour l’invariance, appliquer un même automorphisme aux deux vecteurs et examiner les indices de sommation.

> [!INDICATION]
> Partir d’un sous-espace stable propre et non nul. Avec quel produit scalaire son orthogonal a-t-il une chance d’être stable lui aussi ?

#### Solution

**Rappel de cours — Produit scalaire complexe.** On prend un produit hermitien, antilinéaire dans le premier argument et linéaire dans le second. Il vérifie la symétrie par conjugaison et donne une norme au carré strictement positive pour tout vecteur non nul.

**Positivité.** Comme chaque $\Psi(\sigma)$ est linéaire, chaque terme de la somme proposée conserve la sesquilinéarité et la symétrie hermitienne. Pour $u\ne 0$, tous les termes de la somme diagonale sont réels positifs ou nuls. Le terme de l’identité, à lui seul, donne

$$
\langle u\mid u\rangle\ge (u\mid u).
$$

Le membre de droite est strictement positif. On a bien **un produit scalaire**.

**Invariance.** Fixons une permutation $\tau$. En utilisant d’abord la propriété de morphisme, puis le fait que $\sigma\mapsto\sigma\tau$ parcourt le groupe entier une seule fois, on obtient

$$
\begin{aligned}
\langle\Psi(\tau)u\mid\Psi(\tau)v\rangle&=\sum_{\sigma\in\mathfrak S_n}(\Psi(\sigma)\Psi(\tau)u\mid\Psi(\sigma)\Psi(\tau)v)\\
&=\sum_{\sigma\in\mathfrak S_n}(\Psi(\sigma\tau)u\mid\Psi(\sigma\tau)v)\\
&=\langle u\mid v\rangle.
\end{aligned}
$$

Tous les automorphismes de la représentation préservent donc ce nouveau produit.

**Supplémentaire stable.** Si la représentation est réductible, choisissons $F$ stable, non nul et distinct de $E$. Considérons son orthogonal pour le produit que l’on vient de construire. Pour $u\in F^\perp$ et $v\in F$, l’invariance permet le calcul suivant.

$$
\begin{aligned}
\langle\Psi(\tau)u\mid v\rangle&=\langle\Psi(\tau)u\mid\Psi(\tau)\Psi(\tau^{-1})v\rangle\\
&=\langle u\mid\Psi(\tau^{-1})v\rangle\\
&=0.
\end{aligned}
$$

La dernière ligne vient de la stabilité de $F$ pour $\tau^{-1}$. Ainsi $\Psi(\tau)u$ appartient à $F^\perp$. En dimension finie, compléter une base orthonormée de $F$ en une base orthonormée de $E$ donne la décomposition $E=F\oplus F^\perp$.

**Récurrence.** Une droite est irréductible. En dimension supérieure, ou bien la représentation est irréductible, ou bien les deux restrictions précédentes portent sur des espaces stables de dimensions strictement plus petites et non nulles. En appliquant la récurrence aux deux restrictions, on aboutit à

$$
\boxed{E=\bigoplus_i E_i},
$$

avec chaque $E_i$ stable et chaque $\Psi_{E_i}$ irréductible.

> [!PIEGE]
> L’orthogonal pour le produit initial est bien un supplémentaire, mais rien ne garantit sa stabilité. C’est l’invariance du produit construit par sommation qui permet de transférer l’action d’un argument à l’autre.

### Q3.3

> [!INDICATION]
> Lire la colonne de rang $j$ de la matrice $S(\sigma)$, puis décrire son effet sur la somme des coordonnées.

> [!INDICATION]
> Soustraire à un vecteur l’image de ce vecteur par une transposition. De combien de coordonnées distinctes a-t-on réellement besoin pour obtenir une différence non nulle ?

#### Solution

**Stabilité de l’hyperplan.** La colonne $j$ de la matrice de permutation est le vecteur $e_{\sigma(j)}$. Ainsi

$$
(S(\sigma)x)_i=x_{\sigma^{-1}(i)}.
$$

La forme linéaire qui somme les coordonnées est donc invariante par permutation. Son noyau, l’hyperplan $H$, est stable. Cette forme linéaire est non nulle, d’où $\dim H=n-1$. Pour $n\ge 2$, cela prouve que **$S$ est réductible**.

**Espace engendré par une orbite.** Pour un vecteur non nul $x$ de $H$, posons

$$
V_x=\sum_{\sigma\in\mathfrak S_n}\mathbb C S(\sigma)x.
$$

Cet espace est contenu dans $H$. Il contient $x$ et il est stable, car appliquer $S(\tau)$ à un générateur donne le générateur d’indice $\tau\sigma$.

Si les coordonnées de $x$ sont deux à deux distinctes, on peut choisir n’importe quels indices distincts $i$ et $j$. En soustrayant le vecteur dont ces coordonnées ont été échangées, on trouve

$$
x-S((i,j))x=(x_i-x_j)(e_i-e_j).
$$

Le membre de gauche appartient à $V_x$. Dès que $x_i\ne x_j$, on obtient donc $e_i-e_j$ dans $V_x$. Par stabilité, toutes les différences $e_p-e_q$ y sont alors. Les différences $e_k-e_n$ pour $1\le k<n$ sont libres, comme on le voit sur leurs $n-1$ premières coordonnées. Elles constituent une base de $H$. On obtient donc

$$
\boxed{V_x=H}.
$$

**Irréductibilité de la restriction.** Soit $F$ un sous-espace stable non nul de $H$. Choisissons $x$ non nul dans $F$. Si toutes ses coordonnées avaient la même valeur $a$, leur somme nulle donnerait $na=0$, donc $x$ serait nul. Il existe donc au moins une paire de coordonnées distinctes. Le calcul précédent s’applique à cette paire, puis la stabilité fournit toutes les différences. Ainsi $F$ contient $V_x$ et coïncide avec $H$. On a prouvé que **$S_H$ est irréductible**.

> [!METHODE]
> Pour tester l’irréductibilité, partir d’un vecteur non nul arbitraire d’un sous-espace stable. Exhiber seulement un vecteur dont les images engendrent l’espace entier ne suffirait pas.

### Q3.4

> [!INDICATION]
> Énumérer les formes de trois cases, puis comparer leurs nombres de remplissages aux dimensions des représentations déjà construites.

> [!INDICATION]
> Dans l’hyperplan de somme nulle, choisir une base de différences de vecteurs canoniques qui permette de lire les deux coordonnées sans résoudre de système.

> [!INDICATION]
> Pour compter les tableaux d’une forme fixée, étudier les emplacements possibles du plus grand numéro. Quel calcul sur des formes de taille inférieure suffit alors ?

#### Solution

**Classes de $\mathfrak S_3$.** Le théorème admis associe une classe d’isomorphisme de représentations irréductibles à chaque partition de $n$. Sa dimension est le nombre de tableaux de cette forme. Pour trois cases, on trouve les possibilités suivantes.

| Forme | Remplissage | Dimension |
|---|---|---|
| $(3)$ | Une ligne, donc un seul ordre possible | 1 |
| $(2,1)$ | Le 1 en bas à gauche, les deux autres numéros dans un ordre quelconque | 2 |
| $(1,1,1)$ | Une colonne, donc un seul ordre possible | 1 |

Les deux représentations de Q3.1 sont irréductibles en dimension un et non isomorphes. La restriction de Q3.3 est irréductible de dimension deux. Les trois classes cherchées sont donc représentées par **la représentation triviale, la signature et $S_H$**.

**Matrices de dimension deux.** Prenons $u=e_1-e_3$ et $v=e_2-e_3$. Un vecteur de $H$ a pour coordonnées dans cette base ses deux premières coordonnées canoniques, puisque la troisième est l’opposé de leur somme.

Notons $M_\sigma$ la matrice dans la base $(u,v)$. Ses colonnes donnent les coordonnées des deux images suivantes.

$$
S(\sigma)u=e_{\sigma(1)}-e_{\sigma(3)},
$$

$$
S(\sigma)v=e_{\sigma(2)}-e_{\sigma(3)}.
$$

Par exemple, le mot des images du cycle $c_{13}$ est $231$. La première image est alors $v-u$ et la seconde $-u$. En procédant de cette manière pour chaque permutation, on obtient les six matrices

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

**Une dimension valable pour tout $n\ge 2$.** Pour laisser un seul choix libre dans le remplissage, plaçons une seule case au-dessus de la ligne du bas. On prend donc

$$
\boxed{\lambda=(n-1,1)}.
$$

Le numéro $1$ est nécessairement en bas à gauche. Le numéro de la case supérieure peut être choisi parmi tous les nombres de $2$ à $n$. Les entrées restantes se placent en ordre croissant en bas. Chaque choix convient, y compris pour $n=2$, et donne un tableau différent. Ainsi $d_\lambda=n-1$.

**Dénombrement pour les tailles quatre et cinq.** Le plus grand numéro doit occuper un coin amovible, c’est-à-dire une case sans voisine à droite ni au-dessus. Une fois ce coin choisi, on peut remplir le reste de toutes les façons permises pour la forme réduite. La réciproque consiste à remettre le coin et à lui donner le numéro maximal.

Si $\mathcal R(\lambda)$ est l’ensemble des formes obtenues par retrait d’un coin de $\lambda$, la règle est donc

$$
d_\lambda=\sum_{\mu\in\mathcal R(\lambda)}d_\mu.
$$

Dans $(2,2)$, seule la case supérieure droite peut être retirée, d’où les deux tableaux de la forme réduite $(2,1)$. Dans $(3,2)$, on peut retirer l’extrémité de chacune des deux lignes. On obtient $(2,2)$ ou $(3,1)$, ce qui fournit cinq tableaux. Le calcul complet se fait en utilisant les résultats de taille trois pour la taille quatre, puis ceux de taille quatre pour la taille cinq.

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

Il y a donc, à isomorphisme près,

- **cinq représentations irréductibles de $\mathfrak S_4$**, de dimensions $1,1,2,3,3$,
- **sept représentations irréductibles de $\mathfrak S_5$**, de dimensions $1,1,4,4,5,5,6$.

La somme des carrés de Q2.5 fournit les deux contrôles attendus.

$$
2\cdot 1^2+2^2+2\cdot 3^2=24,
$$

$$
2\cdot 1^2+2\cdot 4^2+2\cdot 5^2+6^2=120.
$$

> [!PIEGE]
> Deux formes différentes peuvent donner la même dimension. Chacune représente une classe distincte. Dans le décompte final, il faut donc conserver les multiplicités.

## Bilan

Le mot $7236154$ résume les deux premières parties. La réussite donne trois colonnes et permet de retrouver les indices $(2,3,7)$. La forme $(3,2,1,1)$ fournit à la fois la longueur croissante maximale, trois, et la longueur décroissante maximale, quatre. Le second tableau rend possible la reconstruction des sept lettres.

**Méthodes à réutiliser.**

- Pour prouver qu’un tri est optimal, borner le progrès possible en un mouvement et construire un tri qui atteint la borne. Les déplacements quelconques et les échanges voisins font intervenir des quantités différentes.
- Pour inverser un algorithme, identifier la dernière opération à l’aide de l’information conservée, puis vérifier que le retour fonctionne sur tout l’ensemble d’arrivée. C’est le rôle des dates en Q2.5.
- Pour décomposer une représentation, chercher un produit scalaire invariant. Pour prouver qu’une restriction est irréductible, chercher ce que le sous-espace engendré par l’orbite d’un vecteur non nul contient nécessairement.

**À revoir en priorité.** La composition des permutations, les invariants de boucle, les dénombrements par disjonction de cas et les bases d’un hyperplan permettent de refaire les étapes essentielles. Pour s’entraîner, on peut masquer le mot initial de la figure 4 et le reconstituer à partir des deux derniers tableaux, puis retrouver les dimensions de $\mathfrak S_5$ en ne conservant que la liste de taille quatre.
