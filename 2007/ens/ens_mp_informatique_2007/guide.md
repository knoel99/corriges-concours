# ENS MP — Informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Graphes et jeux à deux joueurs** est une épreuve de quatre heures sans calculatrice. Une même question revient dans les deux parties. Après avoir suivi une arête $s\to t$, que peut-on garantir à partir de $t$ ? Dans la première partie, on cherche un coût minimal. Dans la seconde, il faut aussi tenir compte des choix de l’adversaire.

- **Q1.1 à Q1.10.** La suppression des cycles et la programmation dynamique servent à calculer les distances. On reconstruit ensuite un chemin et on teste la présence de cycles négatifs.
- **Q2.1.1 à Q2.8.3.** Les parcours inverses et les attracteurs permettent de forcer une visite. Un jeu de soustractions fait intervenir la partie entière.
- **Q2.9 à Q2.13.** Pour imposer des visites répétées, on cherche des cycles puis on fait décroître une suite d’ensembles de cibles.
- **Q2.14 à Q2.20.** Dans les jeux de parité, on réunit des stratégies et on raisonne par induction sur la couleur maximale. On termine par un algorithme qui énumère les stratégies.

**Gestion des quatre heures.** Une répartition possible réserve 65 minutes aux chemins, 65 aux premiers jeux et aux soustractions, 40 aux visites répétées, 60 à la parité et 10 à la relecture. Les lectures de graphes en Q1.2, Q2.1 et Q2.14 sont de bons points d’entrée. Les preuves de Q2.13 et Q2.18 demandent de suivre plusieurs ensembles à la fois. Si la première résiste, on peut aborder la parité sans avoir terminé l’accessibilité répétée.

L’énoncé accepte le pseudo-code. Nous indexons les tableaux à partir de 1 et notons $n$ le nombre de sommets et $m$ le nombre d’arêtes. Les coûts sont évalués dans le pire cas, avec des opérations arithmétiques, comparaisons, empilements et dépilements de coût constant.

## 1 — Chemins optimaux

**Rappel de cours.** La longueur d’un chemin compte ses arêtes. Son poids en additionne les coûts. Un chemin peut donc être plus long et moins coûteux qu’un autre. Le chemin réduit à un sommet est de longueur et de poids nuls, même si le graphe ne comporte aucune boucle à ce sommet.

On utilise les conventions de l’énoncé sur $\mathbb Z\cup\{\infty\}$. Ajouter un entier à $\infty$ donne encore $\infty$. Jusqu’à Q1.9 incluse, tous les cycles sont de poids positif ou nul, éventuellement infini.

### Q1.1

> [!INDICATION]
> Le graphe est fini. Cela suffit-il à rendre fini l’ensemble des chemins entre deux sommets fixés ?

> [!INDICATION]
> Lorsqu’un sommet revient, regarder ce que l’on peut effacer et comparer séparément la longueur et le poids avant et après l’effacement.

#### Solution

Entre deux occurrences d’un même sommet, un chemin contient un cycle de longueur positive. Le supprimer conserve les extrémités et ne peut augmenter le poids, puisque aucun cycle n’a de poids négatif. La longueur décroît strictement à chaque suppression.

Tout chemin de $s$ à $t$ se réduit donc à un chemin sans répétition, de longueur au plus $n-1$. Si $s=t$, il reste le chemin trivial. L’ensemble de ces chemins réduits est fini et non vide par hypothèse. **Le plus petit de leurs poids est le minimum demandé**, même si tous les poids valent $\infty$.

**Cas limite.** Il peut y avoir une infinité de chemins optimaux. Par exemple, un cycle de poids nul sur le trajet peut être parcouru autant de fois que l’on veut. La preuve sélectionne au moins un représentant de longueur bornée.

> [!METHODE]
> Pour justifier un minimum sur une famille infinie, on peut extraire une sous-famille finie non vide dans laquelle chaque candidat de départ possède un représentant au moins aussi bon.

### Q1.2

> [!INDICATION]
> Commencer par tracer un tableau dont chaque ligne correspond aux flèches issues d’un seul sommet. Bien suivre la pointe des deux diagonales.

> [!INDICATION]
> Utiliser la borne de Q1.1 et autoriser une arête supplémentaire à chaque tour. Il suffit de calculer les cases qui s’améliorent.

#### Solution

Dans l’ordre des sommets de la figure 1, la ligne indique le départ. La matrice des poids est

$$
W=\begin{pmatrix}
0&3&\infty&\infty\\
0&0&\infty&2\\
-1&-2&0&-1\\
-3&\infty&1&0
\end{pmatrix}.
$$

En autorisant un arrêt intermédiaire, on minimise sur ses quatre emplacements possibles. La diagonale nulle permet de conserver les trajets plus courts. On obtient

$$
W\ast W=\begin{pmatrix}
0&3&\infty&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}.
$$

Avec une troisième arête, seule la case $(1,3)$ s’améliore, par le trajet $1\to2\to4\to3$ de poids $3+2+1$. Trois arêtes suffisent d’après Q1.1, d’où

$$
\boxed{D^w=\begin{pmatrix}
0&3&6&5\\
-1&0&3&2\\
-4&-2&0&-1\\
-3&-1&1&0
\end{pmatrix}}.
$$

**Comment retrouver les cases modifiées ?** Le passage de $W$ à $W\ast W$ améliore exactement cinq cases. Voici un témoin pour chacune.

- De 1 à 4, le trajet $1\to2\to4$ coûte $3+2=5$.
- De 2 à 1, le trajet $2\to4\to1$ coûte $2-3=-1$.
- De 2 à 3, le trajet $2\to4\to3$ coûte $2+1=3$.
- De 3 à 1, le trajet $3\to4\to1$ coûte $-1-3=-4$.
- De 4 à 2, le trajet $4\to3\to2$ coûte $1-2=-1$.

Par exemple, pour la destination 1 depuis 3, les coûts via 1, 2, 3 et 4 sont respectivement $(-1,-2,-1,-4)$. Le dernier candidat explique pourquoi l’arête directe n’est pas optimale. Pour la destination 3 depuis 1, il faut déjà deux pas pour arriver en 4, seul prédécesseur réel de 3.

> [!PIEGE]
> Le poids nul de l’arête de 2 vers 1 compte comme un coût normal. Une case hors diagonale sans flèche reçoit l’infini.

### Q1.3

> [!INDICATION]
> Dans un produit matriciel classique, que fait l’indice intérieur ? Reprendre le même ordre de parcours en relisant les deux opérations du produit demandé.

#### Solution

```text
fonction produit(M, N, n)
    créer P de taille n × n
    pour s de 1 à n
        pour t de 1 à n
            meilleur ← ∞
            pour u de 1 à n
                meilleur ← min(meilleur, M[s][u] + N[u][t])
            P[s][t] ← meilleur
    renvoyer P
```

Après le passage en $u$, la variable `meilleur` contient le minimum sur les indices de 1 à $u$, par récurrence à partir du minimum vide. La fonction calcule donc $M\ast N$.

Les $n^2$ coefficients exigent chacun $n$ mises à jour de coût constant. **Le temps est $\Theta(n^3)$ et le résultat occupe $\Theta(n^2)$ cases.**

**Rappel de cours.** Le produit matriciel usuel additionne les produits des composantes d’une ligne et d’une colonne. Le produit min-plus prend le minimum de leurs sommes. Il faut donc réinitialiser l’accumulateur pour chaque couple de sommets. L’infini convient car le minimum d’un entier et de l’infini est cet entier.

> [!PIEGE]
> La matrice résultat doit être distincte des deux matrices lues. C’est particulièrement important en Q1.6, où les deux arguments du produit sont la même matrice.

### Q1.4

> [!INDICATION]
> Raisonner par l’absurde en conservant les deux morceaux extérieurs du chemin.

> [!INDICATION]
> Dans l’ordre sur les poids, examiner ce que devient une inégalité stricte après addition d’un même terme. Relire la condition (2) dans son sens exact.

#### Solution

Si le préfixe $\sigma_1$ et le suffixe $\sigma_2$ ont des poids finis, remplacer $\tau$ par un chemin de mêmes extrémités et de poids strictement inférieur diminuerait strictement le poids du chemin entier. L’optimalité de $\sigma$ exclut ce remplacement. **En particulier, tout sous-chemin d’un chemin optimal de poids fini est optimal.**

La condition (2) n’impose pas qu’une arête présente ait un poids fini. Considérons pour seules arêtes $1\to2$ de poids infini, $2\to3$ de poids 1 et les deux arêtes de $2\to4\to3$ de poids nul. Ce graphe est acyclique. Tout chemin de 1 à 3 coûte l’infini, donc $(1,2,3)$ est optimal. Pourtant $(2,3)$ coûte davantage que $(2,4,3)$. **L’assertion sans restriction est fausse.**

**Où intervient la finitude ?** Appelons $a$ le poids du préfixe et $b$ celui du suffixe. Pour un remplacement strictement meilleur $\tau'$ et des poids extérieurs finis, on obtient

$$
a+w(\tau')+b<a+w(\tau)+b.
$$

Si $a$ vaut l’infini, les deux membres valent l’infini. C’est exactement ce qui arrive dans le contre-exemple. Le raisonnement par remplacement suppose donc une propriété d’ordre que l’addition avec l’infini perd.

> [!METHODE]
> Une preuve d’optimalité locale comporte deux vérifications. Le remplacement doit donner un chemin admissible et l’amélioration locale doit améliorer strictement le critère global.

### Q1.5

> [!INDICATION]
> Chercher une interprétation d’une puissance pour le produit min-plus. Commencer par deux facteurs et tenir compte de la diagonale.

> [!INDICATION]
> Pour composer deux bornes sur les longueurs, choisir un point de coupe valable aussi pour les chemins qui s’arrêtent très tôt.

#### Solution

Pour $h$ entier naturel, soit $L_h(s,t)$ le poids minimal d’un chemin de longueur au plus $h$, avec la convention du minimum vide. La matrice $L_0$ vaut 0 sur la diagonale et $\infty$ ailleurs. C’est l’élément neutre du produit min-plus. De plus $L_1=W$.

Pour deux entiers naturels $p,q$, on a

$$
L_{p+q}=L_p\ast L_q.
$$

En effet, tout chemin admissible se coupe après $p$ arêtes, ou à son extrémité s’il est plus court. Le poids des deux morceaux est minoré en utilisant les deux minima pour le sommet de coupe. Réciproquement, chaque somme finie du produit est réalisée en concaténant deux chemins minimaux. Cela couvre aussi l’absence de candidat fini.

Ainsi $L_h$ est la puissance $W^{\ast h}$ pour ce produit. Par Q1.1, ces puissances se stabilisent à la distance dès l’exposant $n-1$. En particulier,

$$
\boxed{D^w=W^{\ast(n-1)}}.
$$

**Pourquoi la longueur est-elle seulement majorée ?** Le terme $W_{s,s}$ vaut zéro même si $s$ n’a aucune boucle. Dans le calcul, il revient à autoriser une étape d’attente. On efface ces attentes pour lire un chemin du graphe. La preuve par coupe fait intervenir le même phénomène sous la forme d’un second morceau trivial.

La relation sur les $L_h$ montre aussi que le résultat d’un produit de plusieurs copies de $W$ dépend uniquement du nombre de facteurs. Pour $n=1$, le chemin trivial suffit et la puissance d’exposant nul est bien la matrice $(0)$.

### Q1.6

> [!INDICATION]
> Comparer la borne de temps demandée au coût d’un seul appel à Q1.3. Combien d’appels peut-on se permettre ?

> [!INDICATION]
> Se demander si l’exposant final doit être atteint exactement. Examiner la suite des longueurs couvertes en réutilisant deux fois le résultat courant.

#### Solution

```text
fonction distances(W, n)
    B ← W
    h ← 1
    tant que h < n - 1
        B ← produit(B, B, n)
        h ← 2 × h
    renvoyer B
```

L’invariant $B=L_h$ résulte de Q1.5 en prenant les deux longueurs égales à $h$. À la sortie, la borne sur la longueur suffit pour tous les couples. Pour $n=1$ ou $n=2$, la matrice initiale convient déjà.

On effectue $O(\log n)$ produits de Q1.3, soit **un temps $O(n^3\log n)$** et un espace de travail $O(n^2)$ en réutilisant les matrices.

Pour six sommets, un chemin optimal réduit peut comporter cinq arêtes. Les matrices successives couvrent les longueurs bornées par 1, 2, 4 puis 8. Au dernier tour, toute longueur comprise entre 6 et 8 se ramène à une longueur au plus égale à 5, sans hausse du poids. Deux multiplications ne suffiraient pas en général, trois suffisent ici.

> [!METHODE]
> La borne sur l’exposant vient de la suppression des cycles. La vitesse de calcul vient du doublement. Ce sont deux arguments distincts à donner pour prouver la correction puis la complexité.

### Q1.7

> [!INDICATION]
> Identifier la nouvelle permission accordée entre les niveaux d’indices consécutifs. Distinguer les chemins qui en ont besoin des autres.

> [!INDICATION]
> Un chemin admissible peut traverser plusieurs fois le nouveau sommet. Justifier que, pour le minimum, une seule coupure peut suffire.

#### Solution

Sans intermédiaire, on ne dispose que du chemin trivial ou d’une arête. Ainsi

$$
\boxed{d_0^w(s,t)=w(s,t)}.
$$

Pour $u$ compris entre 1 et $n$, la récurrence est

$$
\boxed{d_u^w(s,t)=\min\bigl(d_{u-1}^w(s,t),\,d_{u-1}^w(s,u)+d_{u-1}^w(u,t)\bigr)}.
$$

Chaque terme fini du minimum est réalisable, le second par concaténation en $u$. Inversement, la suppression des cycles de Q1.1 préserve la restriction sur les intermédiaires. S’il existe un optimum fini, on le choisit sans répétition. Ou bien $u$ n’est pas intérieur, ou bien il l’est une seule fois et la coupe en ce point fournit deux chemins dont les intermédiaires sont plus petits que $u$. Le minimum affiché ne dépasse donc pas l’optimum. Si aucun chemin admissible n’a de poids fini, les deux termes sont infinis.

**Lecture de la récurrence.** Pour $u=2$, un trajet peut déjà traverser le sommet 1 des deux côtés de la coupure en 2. C’est pourquoi les deux coûts à additionner sont lus au niveau précédent. Les poids des seules arêtes directes vers 2 puis depuis 2 ne couvriraient pas ces détours.

> [!PIEGE]
> La restriction porte sur les sommets intérieurs. Le départ ou l’arrivée peuvent avoir un numéro supérieur à l’indice courant. En particulier, la ligne et la colonne du futur pivot sont déjà définies.

### Q1.8

> [!INDICATION]
> Décrire le sens d’une case après chaque tour. Quel indice doit parcourir la boucle extérieure ?

> [!INDICATION]
> Avant d’écraser un coefficient, repérer les valeurs que toutes les autres mises à jour doivent encore lire.

#### Solution

On copie $W$ dans $D$. Pour chaque $u$ de 1 à $n$, on parcourt tous les couples $(s,t)$ et on effectue la mise à jour

$$
D[s][t]\gets\min\bigl(D[s][t],\,D[s][u]+D[u][t]\bigr).
$$

Au début du tour $u$, la matrice représente $d_{u-1}^w$. Le chemin trivial est optimal du pivot à lui-même, donc le coefficient diagonal vaut zéro. La ligne et la colonne de $u$ restent donc inchangées pendant le tour. On applique bien Q1.7 avec les anciennes valeurs et on obtient $d_u^w$.

À la fin, tous les intermédiaires sont admis. **L’algorithme de Floyd-Warshall donne $D^w$ en temps $\Theta(n^3)$ avec $\Theta(n^2)$ cases.**

**Vérification sur la figure 1.** Voici les améliorations strictes, avec les sommets traités dans l’ordre numérique.

- **Pivot 1.** La case $(4,2)$ passe à 0.
- **Pivot 2.** La case $(1,4)$ passe à 5 et la case $(3,1)$ à $-2$.
- **Pivot 3.** La case $(4,2)$ passe à $-1$.
- **Pivot 4.** Sur la première ligne, $(1,3)$ passe à 6. Sur la deuxième, $(2,1)$ passe à $-1$ et $(2,3)$ à 3. Sur la troisième, $(3,1)$ passe à $-4$.

Les étapes diffèrent de celles de Q1.2, mais la dernière matrice est la même. Un exemple est le trajet de 3 à 1 par 4. Il a seulement deux arêtes, pourtant il ne devient admissible ici qu’au dernier pivot.

> [!METHODE]
> Pour éviter de justifier l’écrasement sur place, on peut garder deux matrices et échanger leurs rôles après chaque pivot. Le coût asymptotique reste le même.

### Q1.9

> [!INDICATION]
> Fixer la destination. Quelle égalité doit vérifier le premier pas d’un trajet de coût fini optimal ?

> [!INDICATION]
> Plusieurs pas peuvent convenir. Chercher un ordre de construction des pointeurs qui assure l’arrivée même si un cycle coûte zéro. Examiner séparément ce que signifie une distance infinie.

#### Solution

Si $s=t$, on renvoie $[s]$. Sinon, on calcule $D^w$ par Q1.8.

Supposons d’abord $d^w(s,t)$ finie. Pour $u\ne v$, une case $W_{u,v}$ finie garantit l’existence de l’arête par (2). Parmi ces arêtes, on retient celles dont les extrémités sont à distance finie de $t$ et qui vérifient

$$
d^w(u,t)=w(u,v)+d^w(v,t).
$$

Un chemin optimal sans répétition de $s$ à $t$ n’utilise que ces arêtes, par optimalité de ses suffixes en Q1.4.

On effectue un parcours en sens inverse depuis $t$. Quand $u$ est découvert pour la première fois via $v$, on pose `suivant[u] ← v`. On renvoie la liste obtenue en suivant ces pointeurs de $s$ à $t$.

L’ordre de découverte décroît strictement à chaque pas, ce qui interdit les boucles. En additionnant les égalités sur ce chemin, il reste le poids $d^w(s,t)$ puisque $d^w(t,t)=0$. Le parcours lit au plus $n$ colonnes de taille $n$. **Le temps total est $O(n^3)$.**

Si la distance est infinie et que les poids de toutes les arêtes sont finis, on renvoie la liste vide. **Si des arêtes de poids infini sont autorisées, les données fournies ne permettent pas toujours de répondre.** Sur deux sommets, l’absence de toute arête et la présence de la seule arête $1\to2$ de poids infini donnent la même matrice. Il faudrait renvoyer respectivement $[\,]$ et $[1,2]$. Si l’adjacence est fournie en plus, un parcours ordinaire suffit dans ce cas. Tout chemin trouvé est optimal, et on renvoie la liste vide en cas d’échec.

**Exemple de reconstruction.** Fixons la destination 1 dans la figure 1. Les deux égalités suivantes sont vraies.

$$
d^w(3,1)=-1+d^w(4,1).
$$

$$
d^w(4,1)=1+d^w(3,1).
$$

En choisissant arbitrairement une sortie qui vérifie l’égalité, on pourrait donc tourner entre 3 et 4. Le parcours inverse part de 1 et découvre 4 par l’arête de poids $-3$, puis 3 par l’arête de poids $-1$. Lorsque la flèche de 4 vers 3 est examinée, 4 a déjà son pointeur. On reconstruit bien $[3,4,1]$.

> [!PIEGE]
> Avec des poids signés, la distance restante ne décroît pas forcément à chaque pas. L’ordre de découverte, lui, certifie la terminaison même sans décroissance du coût.

### Q1.10

> [!INDICATION]
> Un cycle négatif peut se trouver dans une composante inaccessible depuis le sommet 1. Comment démarrer un calcul qui couvre tout le graphe ?

> [!INDICATION]
> Même si un minimum sans borne de longueur n’existe plus, on peut toujours borner le nombre d’arêtes. Si deux tableaux successifs coïncident, écrire l’inégalité obtenue sur chaque arête d’un cycle et sommer.

#### Solution

Soit $b_h(v)$ le poids minimal d’un chemin d’au plus $h$ arêtes, d’origine quelconque et d’arrivée $v$. Le nombre de chemins considérés est fini.

On initialise $b_0(v)=0$ pour chaque sommet. Pour $h$ de 0 à $n-1$, on applique la récurrence suivante à l’aide de deux tableaux distincts. L’indice $u$ parcourt tous les sommets.

$$
b_{h+1}(v)=\min_u\bigl(b_h(u)+w(u,v)\bigr).
$$

La diagonale nulle permet de conserver le coût précédent. Les autres termes finis correspondent au choix de la dernière arête. **On signale un cycle négatif si et seulement si $b_n$ diffère de $b_{n-1}$.**

Sans cycle négatif, Q1.1 permet de se limiter à $n-1$ arêtes. Inversement, en cas d’égalité, le tableau commun $b$ est fini grâce aux chemins triviaux. Pour chaque arête de poids fini,

$$
b(v)-b(u)\le w(u,v).
$$

La somme sur un cycle de poids fini donne un poids positif ou nul. Un cycle de poids infini ne peut pas non plus être négatif. Les $n$ tours parcourent chacun $n^2$ couples, soit **un temps $O(n^3)$**.

**Rappel de cours.** On peut comparer des chemins de longueur bornée sans hypothèse sur le signe des cycles. Même un cycle de poids négatif ne peut alors être répété qu’un nombre borné de fois. Les tableaux existent donc tous.

Sur deux sommets reliés par une arête de poids $-3$ de 1 vers 2 et une arête de poids 1 en sens inverse, les vecteurs de coûts sont

$$
\begin{aligned}
b_0&=(0,0),\\
b_1&=(0,-3),\\
b_2&=(-2,-3).
\end{aligned}
$$

Le second tour améliore le coût d’arrivée en 1. Sur un graphe sans cycle négatif, un seul pas aurait suffi avec deux sommets.

> [!PIEGE]
> Une valeur négative dans un tableau peut provenir d’une seule arête. Le critère est la persistance d’une amélioration au tour décisif.

## 2 — Jeux sur une arène

**Rappel de cours.** Les ensembles $S_0$ et $S_1$ répartissent les sommets selon le joueur qui choisit le prochain coup. Les ensembles $R_0$ et $R_1$ répartissent les départs selon le joueur qui peut garantir la victoire, quand le jeu est positionnel. Un joueur peut parfaitement gagner depuis un sommet où son adversaire joue en premier.

Une stratégie, au sens du sujet, associe un successeur à chaque sommet de son propriétaire. On complète toujours les choix indifférents par un coup légal. Pour montrer qu’une stratégie gagne, on doit examiner toutes les parties compatibles avec elle. L’autre joueur peut choisir différemment à deux passages au même endroit.

### Q2.1.1

> [!INDICATION]
> Repérer qui peut vraiment choisir une arête. L’instant initial compte-t-il parmi les visites ?

#### Solution

Dans la figure 2, les deux carrés 0 et 2 imposent le retour en 1. Le joueur 0 choisit $f_0(1)=2$. Le joueur 1 joue $f_1(0)=1$ et $f_1(2)=1$.

Depuis 1 ou 2, l’alternance entre ces deux sommets évite 0. Depuis 0, la visite interdite a déjà eu lieu à l’instant initial. **Le jeu est positionnel**, avec

$$
\boxed{R_0=\{1,2\}}.
$$

$$
\boxed{R_1=\{0\}}.
$$

**Vérification.** Une partie qui démarre en 0 peut éviter 0 à tous les instants ultérieurs. Elle a néanmoins déjà perdu pour le joueur 0. À l’inverse, le sommet 2 appartient au joueur 1, mais la seule flèche qui en sort permet au joueur 0 de réaliser son objectif.

> [!PIEGE]
> Dans cette figure, 0 et 1 désignent tantôt des joueurs, tantôt des sommets. C’est la forme du sommet qui indique son propriétaire.

### Q2.1.2

> [!INDICATION]
> Énumérer les applications possibles du joueur 0. Examiner ensuite la définition d’une partie compatible avec une stratégie du joueur 1.

> [!INDICATION]
> Pour réfuter la garantie du joueur 1, il suffit d’exhiber une seule partie compatible qui le fait perdre. Les choix du joueur 0 sur cette partie sont-ils tenus d’être constants ?

#### Solution

Une stratégie du joueur 0 envoie toujours 1 vers le même carré. L’autre carré est donc visité au plus une fois, au départ. Aucune telle stratégie ne gagne.

L’unique stratégie du joueur 1 autorise pourtant, depuis tout départ, une partie où les sorties de 1 alternent entre les deux carrés. Cette partie visite 0 et 2 infiniment souvent et fait perdre le joueur 1. Ainsi, depuis 1, aucun des joueurs ne peut garantir son gain avec une stratégie au sens de l’énoncé. **Le jeu n’est pas positionnel.**

Par exemple, depuis 1, la suite périodique de motif $(1,0,1,2)$ respecte tous les choix du joueur 1. Elle suffit à réfuter sa garantie. Elle utilise deux sorties différentes de 1 et ne peut donc pas être obtenue par une seule application fixant la sortie de ce sommet.

> [!METHODE]
> Pour prouver qu’une stratégie gagne, laisser l’adversaire libre à chaque coup. Pour prouver qu’elle échoue, construire une partie compatible perdante. Cette distinction resservira en Q2.20.

### Q2.2

> [!INDICATION]
> Supposer qu’un départ commun existe et faire jouer les deux stratégies face à face. À quel joueur revient le choix à chaque étape ?

#### Solution

Si un sommet appartenait aux deux régions, on construirait depuis ce sommet une partie en appliquant à chaque pas la stratégie gagnante du propriétaire courant. Cette partie infinie serait compatible avec les deux stratégies. Elle devrait à la fois appartenir à $\mathcal W$ et ne pas lui appartenir. Ainsi

$$
\boxed{R_0\cap R_1=\varnothing}.
$$

**Portée de l’argument.** Même si on ignore encore si les régions couvrent l’arène, on vient de prouver qu’un sommet ne peut offrir une garantie de victoire à chacun des deux joueurs. La couverture, elle, demande une preuve supplémentaire. Q2.1.2 fournit justement un cas où elle échoue.

## 2.1 — Jeux d’accessibilité

Le joueur 0 gagne dès que le jeton visite une cible de $T$, éventuellement au départ. Les trois premières questions de cette section lui donnent tous les sommets. Puis le joueur 1 intervient, et le calcul doit tenir compte de ses choix.

**Rappel de cours.** Inverser les arêtes échange deux questions de parcours. Les sommets qui peuvent atteindre $t$ dans le graphe sont exactement ceux qu’on atteint depuis $t$ dans le graphe inversé. Avec plusieurs cibles, on peut initialiser un seul parcours avec toutes les cibles déjà marquées.

### Q2.3

> [!INDICATION]
> Un choix de chemin pour chaque départ peut prescrire deux coups différents au même sommet. Chercher une grandeur ne dépendant que du sommet courant.

> [!INDICATION]
> Que devient la longueur minimale restante quand on effectue le premier pas d’un chemin qui la réalise ?

#### Solution

Le joueur 0 possède tous les sommets. On note $\delta(s)$ la longueur minimale d’un chemin de $s$ vers $T$. Elle vaut $\infty$ si aucun chemin n’existe. Une partie gagnante contient un préfixe atteignant $T$, donc tout sommet de $X_0$ a une distance finie.

En chaque sommet de distance finie strictement positive, on choisit le premier pas d’un plus court chemin vers $T$. Ce pas diminue la distance d’une unité, car toute amélioration du suffixe raccourcirait le chemin choisi. La même stratégie conduit donc le jeton depuis tout sommet de distance finie jusqu’à $T$, y compris en zéro coup pour les sommets déjà dans $T$. **Elle gagne sur tout $X_0$, qui est exactement l’ensemble des sommets de distance finie à la cible.**

**Exemple de conflit.** Supposons que deux sommets $a,b$ puissent chacun aller soit à l’autre, soit à une cible $t$. Les chemins $a\to b\to t$ et $b\to a\to t$ atteignent chacun la cible. Garder seulement le premier pas de chacun ferait tourner le jeton entre les deux sommets. La distance minimale vaut 1 aux deux sommets et conduit directement à $t$.

> [!METHODE]
> Une stratégie uniforme doit régler les conflits entre départs. Un entier qui décroît strictement jusqu’à la cible certifie tous les choix à la fois.

### Q2.4

> [!INDICATION]
> Partir des sommets où le gain est déjà acquis. Dans quelle direction lire une matrice d’adjacence pour retrouver les prédécesseurs d’un sommet donné ?

> [!INDICATION]
> À la première découverte d’un prédécesseur, enregistrer comment revenir vers le sommet qui l’a fait découvrir. Prévoir aussi les cases où cette découverte n’aura pas lieu.

#### Solution

On remonte les arêtes à partir de toutes les cibles. La pile contient les sommets marqués dont les prédécesseurs restent à examiner.

```text
fonction strategie_matrice(V, n, T)
    créer F et vu de taille n
    P ← pile vide
    pour s de 1 à n
        vu[s] ← faux
        t ← 1
        tant que V[s][t] = 0
            t ← t + 1
        F[s] ← t
    pour t dans T
        vu[t] ← vrai
        empiler(P, t)
    tant que P est non vide
        t ← dépiler(P)
        pour s de 1 à n
            si V[s][t] = 1 et non vu[s]
                vu[s] ← vrai
                F[s] ← t
                empiler(P, s)
    renvoyer F
```

Chaque ligne contient au moins un 1, donc la première boucle définit partout un coup légal. Chaque sommet marqué hors de $T$ pointe vers un sommet marqué plus tôt. En suivant ces choix, on atteint nécessairement $T$. À la fin, tout prédécesseur d’un sommet marqué est marqué. Par récurrence sur la longueur d’un chemin vers $T$, tous les sommets de $X_0$ sont donc couverts.

L’initialisation lit au plus $n^2$ cases. Chaque sommet est empilé au plus une fois, puis sa colonne est lue en temps $O(n)$. **Le temps total est $O(n^2)$.**

**Pourquoi une pile suffit-elle ?** Dans un parcours en largeur, on peut obtenir la longueur minimale jusqu’à $T$. Avec une pile, le premier chemin découvert peut être plus long. La question demande seulement de garantir une visite. Le numéro d’ordre du marquage joue le rôle de l’entier décroissant de Q2.3.

> [!PIEGE]
> Une stratégie est définie sur la totalité de $S_0$. Il faut fournir un coup même pour une cible déjà atteinte et pour un départ perdu. L’initialisation par le premier 1 de chaque ligne couvre ces deux cas.

### Q2.5

> [!INDICATION]
> La donnée de chaque liste permet de descendre les arêtes. Comment ranger les mêmes arêtes pour les remonter sans relire toutes les listes à chaque étape ?

#### Solution

```text
fonction strategie_listes(Succ, n, T)
    créer Pred, F et vu de taille n
    P ← pile vide
    pour s de 1 à n
        Pred[s] ← liste vide
        vu[s] ← faux
        F[s] ← tête(Succ[s])
    pour s de 1 à n
        pour t dans Succ[s]
            ajouter s en tête de Pred[t]
    pour t dans T
        vu[t] ← vrai
        empiler(P, t)
    tant que P est non vide
        t ← dépiler(P)
        pour s dans Pred[t]
            si non vu[s]
                vu[s] ← vrai
                F[s] ← t
                empiler(P, s)
    renvoyer F
```

Chaque liste `Pred[t]` énumère exactement les indices où la colonne de Q2.4 contient un 1. La preuve de correction est donc identique. Chaque arête donne lieu à une insertion puis à au plus une lecture lors du parcours. L’ensemble coûte $O(n+m)$. Chaque sommet ayant un successeur, on a $m\ge n$, soit **un temps $O(m)$**.

**Rappel de cours.** La somme des degrés sortants compte chaque arête une fois. C’est aussi la somme des degrés entrants. On peut donc construire les listes inverses en un seul passage sur les listes fournies.

Dans une arène à une seule sortie par sommet, $m=n$. La matrice a encore $n^2$ cases, mais toutes les listes de successeurs réunies n’ont que $n$ éléments. Ce cas illustre le gain possible en changeant de représentation.

### Q2.6.1

> [!INDICATION]
> Chercher pour chaque sommet un entier qui mesure à quel moment la construction l’a incorporé.

> [!INDICATION]
> Relire les quantificateurs des deux règles d’entrée dans l’attracteur. Le propriétaire change, mais la même grandeur doit progresser quel que soit le coup adverse.

#### Solution

Pour tout sommet de $R_0=\operatorname{Attr}(T)$, on appelle rang le premier indice $i$ auquel le sommet appartient à $\operatorname{Attr}_i(T)$. Pour un rang $i$ strictement positif, la règle d’entrée dans l’attracteur donne deux cas.

- En un sommet du joueur 0, on choisit un successeur de rang strictement plus petit.
- En un sommet du joueur 1, tous les successeurs ont un rang strictement plus petit.

Toute partie compatible atteint le rang nul en au plus autant de coups que le rang initial. **Le joueur 0 force ainsi la visite de $T$ depuis tout $R_0$.**

**Lecture des niveaux.** Le niveau 0 contient les cibles. Un sommet ajouté pour la première fois au niveau 1 permet de forcer la visite en un coup. Au niveau 2, on peut forcer un passage vers un des niveaux précédents puis utiliser la garantie déjà établie. C’est cette récurrence que résume la décroissance du rang.

> [!PIEGE]
> L’attracteur contient aussi des sommets de l’adversaire. À ces sommets, il faut vérifier la progression pour chaque sortie autorisée.

### Q2.6.2

> [!INDICATION]
> Nier séparément les deux règles d’entrée à l’étape où la construction ne change plus.

> [!INDICATION]
> Pour éviter une cible indéfiniment, quel ensemble le joueur 1 peut-il maintenir invariant ?

#### Solution

La suite croissante qui définit l’attracteur se stabilise sur l’ensemble fini $S$. Dans son complément $R_1$, un sommet du joueur 0 n’a aucun successeur dans l’attracteur, et un sommet du joueur 1 a au moins un successeur dans $R_1$. Sinon la règle correspondante aurait ajouté ce sommet.

Le joueur 1 choisit toujours un tel successeur dans $R_1$. La partie y reste, donc évite $T$. **Il gagne depuis tout $R_1$. Avec Q2.6.1, cela prouve que le jeu est positionnel.**

**Rappel de logique.** Nier « il existe une sortie dans la région » revient à dire que toutes les sorties sont extérieures. Nier « toutes les sorties sont dans la région » donne au moins une sortie extérieure. Cette seconde négation fournit un coup concret au joueur 1.

> [!METHODE]
> Une preuve de positionnalité peut combiner deux certificats. Un rang qui décroît prouve que le premier joueur atteint son but en temps fini. Un ensemble où le second joueur peut se maintenir prouve qu’il empêche ce but indéfiniment.

### Q2.7

> [!INDICATION]
> Reprendre le parcours de Q2.5 et examiner ce qui change quand un prédécesseur appartient au joueur 1.

> [!INDICATION]
> Comment savoir que la dernière sortie pertinente d’un sommet vient d’être examinée sans parcourir à nouveau sa liste ?

#### Solution

On construit les listes `Pred` de Q2.5. On marque et empile les cibles. Pour chaque sommet du joueur 1, on initialise un compteur au nombre de ses successeurs. Quand on dépile $t$, on examine chaque prédécesseur $s$ encore non marqué.

- Si $s\in S_0$, on fixe le coup $s\to t$, on marque $s$ et on l’empile.
- Si $s\in S_1$, on décrémente son compteur. Quand celui-ci atteint zéro, on marque $s$ et on l’empile.

Pour un sommet encore non marqué du joueur 1, le compteur dénombre, après chaque traitement, les successeurs qui n’ont pas encore été dépilés. Chaque marquage est donc justifié par les règles de l’attracteur. À l’arrêt, l’ensemble marqué contient $T$ et est stable par ces règles. Il contient ainsi chaque $\operatorname{Attr}_i(T)$ et coïncide avec l’attracteur.

Hors de $T$, tout coup prescrit au joueur 0 et tout coup possible du joueur 1 dans la région marquée ramènent à un sommet marqué plus tôt. **La stratégie gagne depuis l’attracteur en imposant la visite de $T$.** La construction prend **$O(m)$ opérations**, chaque arête étant traitée un nombre borné de fois et chaque sommet au plus une fois dans la pile.

**Exemple de déroulement.** Prenons une cible $t$ avec une boucle et un sommet $a$ du joueur 0 qui peut aller en $t$. Un sommet $b$ du joueur 1 a pour sorties $a$ et $t$.

Le compteur de $b$ vaut initialement 2. Le traitement de $t$ marque $a$ et ramène le compteur à 1. Le traitement de $a$ le fait tomber à 0. On peut alors marquer $b$.

> [!PIEGE]
> Un sommet en attente dans la pile est déjà marqué, mais ses arêtes entrantes n’ont pas encore été traitées. Le compteur indique combien de sorties mènent à des sommets qui n’ont pas encore été dépilés, y compris ceux qui attendent dans la pile.

### Q2.8

> [!INDICATION]
> Pour vérifier que l’arène est bien définie, distinguer la diagonale du reste du rectangle. Examiner ensuite une quantité entière qui décroît lors de chaque soustraction.

#### Solution

Il y a $2ab$ sommets. La dernière coordonnée $z$ désigne le propriétaire, ce qui donne bien une partition. Si $x\ne y$, on peut retrancher une fois la plus petite coordonnée de la plus grande. Toute soustraction autorisée maintient les deux coordonnées dans leurs bornes et échange les joueurs. Sur la diagonale, pour $x$ compris entre 1 et $\min(a,b)$, la seule arête est la boucle sur $(x,x,z)$.

On dispose donc d’une arène et la condition donnée définit un ensemble de parties infinies. Avant la diagonale, la somme $x+y$ décroît strictement. Toute partie atteint donc un sommet diagonal et y reste. **Le joueur 0 gagne exactement si la boucle finale a $z=1$**, car les visites à $S_0$ sont alors en nombre fini.

**Interprétation de la condition de gain.** Il suffit d’identifier la boucle finale. Sur une boucle de propriétaire 0, on passe tous les instants suivants dans $S_0$, ce qui fait perdre ce joueur. Sur une boucle de propriétaire 1, toutes les visites à $S_0$ appartiennent au préfixe fini qui précède la boucle.

> [!PIEGE]
> La troisième famille d’arêtes est particulière. Le coup diagonal garde la même troisième coordonnée. C’est la raison pour laquelle les deux questions suivantes précisent la forme du successeur.

### Q2.8.1

> [!INDICATION]
> La définition de $\gamma$ est symétrique en $x$ et $y$. La réécrire avec un seul rapport au moins égal à 1, puis résoudre l’inégalité qui annule la partie entière.

> [!INDICATION]
> Après la soustraction, le plus grand des deux nombres peut changer de côté. Chercher un intervalle pour le rapport non réordonné qui convienne aussi à son inverse.

> [!INDICATION]
> Observer la longueur de cet intervalle. Une translation par un entier permet-elle d’y faire entrer le rapport initial ?

#### Solution

Notons $r$ le quotient de la plus grande coordonnée par la plus petite et $\varphi=(1+\sqrt5)/2$. On a

$$
\gamma(x,y)=\left\lfloor r-\frac1r\right\rfloor.
$$

Pour $r\ge1$, le plancher s’annule exactement lorsque $r^2-r-1<0$, donc lorsque $r<\varphi$. Ici $r$ est rationnel, donc distinct de $\varphi$.

Si $\gamma$ est non nul, on a $r>\varphi$. On retranche de la grande coordonnée $k$ fois la petite en prenant

$$
\boxed{k=\left\lfloor r-\frac1\varphi\right\rfloor}.
$$

Cet entier est au moins 1 puisque $\varphi=1+1/\varphi$. Le nombre dont on prend le plancher est irrationnel. Ainsi $r-k$ est strictement compris entre $1/\varphi$ et $\varphi$.

La coordonnée obtenue est positive. Rapportée à la petite coordonnée initiale, elle donne $r-k$, dont l’inverse est également inférieur à $\varphi$. **Le coup est légal et le nouveau $\gamma$ est nul.**

**Construction du coup.** Si $M$ et $m$ sont ici la grande et la petite coordonnée, le rapport après soustraction, avant de réordonner, vaut

$$
\frac{M-km}{m}=r-k.
$$

Pour que le rapport et son inverse soient tous deux inférieurs à $\varphi$, ce nombre doit appartenir à l’intervalle ouvert $(1/\varphi,\varphi)$. La longueur de l’intervalle vaut 1. Comme ses bornes sont irrationnelles, le rationnel $r$ peut y être amené par une unique translation entière. Le plancher de la solution donne précisément cette translation.

Sur $(8,3)$, on retranche deux fois 3. Il reste $(2,3)$, de rapport ordonné $3/2$. Sur $(9,3)$, on retranche encore deux fois 3 et on obtient $(3,3)$. Dans ce dernier cas, prendre tout le quotient de la division euclidienne aurait conduit à zéro, valeur interdite.

### Q2.8.2

> [!INDICATION]
> Hors de la diagonale, borner le nombre de multiples que l’on peut retrancher. Lequel des deux nombres est ensuite le plus grand ?

#### Solution

Sur la diagonale, la boucle conserve $z$, donc aucun successeur n’est de la forme demandée. Hors diagonale, si $\gamma=0$, le rapport $r$ est strictement compris entre 1 et $\varphi$, donc inférieur à 2. Seule la soustraction d’une fois la petite coordonnée est possible.

Le reste rapporté à la petite coordonnée vaut $r-1$, strictement inférieur à $1/\varphi$. Le nouveau rapport ordonné est donc $1/(r-1)$, strictement supérieur à $\varphi$. **Tout successeur qui change le joueur a un $\gamma$ non nul.**

Pour prolonger l’exemple précédent, depuis $(2,3)$ on ne peut aller qu’à $(2,1)$ en changeant de joueur. Le rapport ordonné passe de $3/2$ à 2. Le premier est inférieur à $\varphi$, le second supérieur. Depuis $(3,3)$, il n’existe aucun coup qui change le joueur.

### Q2.8.3

> [!INDICATION]
> Combiner la valeur nulle ou non nulle de $\gamma$ avec le joueur qui a la main. Chercher ce qui est préservé après chaque coup.

> [!INDICATION]
> L’énoncé demande aussi l’exclusivité. Construire une stratégie adverse sur les départs restants et utiliser la finitude de la phase de soustractions.

#### Solution

Soit $Y$ l’ensemble des positions où le joueur 0 a la main avec $\gamma$ non nul, ou le joueur 1 a la main avec $\gamma$ nul.

En chaque sommet de $Y$ appartenant au joueur 0, celui-ci applique Q2.8.1 et donne la main au joueur 1 avec $\gamma$ nul. En chaque sommet de $Y$ appartenant au joueur 1, toute soustraction rend la main au joueur 0 avec $\gamma$ non nul par Q2.8.2, et la boucle éventuelle reste dans la région. La partie finit donc sur la diagonale de cette région, où $z=1$.

Hors de $Y$, c’est le joueur 1 qui applique Q2.8.1. Chaque soustraction du joueur 0 lui rend la main avec $\gamma$ non nul. On reste hors de $Y$ jusqu’à une boucle de propriétaire 0, qui fait gagner le joueur 1. **La région gagnante du joueur 0 est donc exactement $Y$.**

**Vérification sur une partie.** Depuis $(8,3,0)$, le joueur 0 peut envoyer le jeton en $(2,3,1)$. Le joueur 1 doit aller en $(2,1,0)$. Le joueur 0 atteint alors $(1,1,1)$ et la boucle qui suit lui assure le gain.

> [!METHODE]
> Le dernier mot « uniquement » oblige à exclure tout autre sommet gagnant. Montrer qu’une règle échoue ailleurs ne suffit pas. La stratégie adverse fournit cette exclusion contre tous les choix possibles du joueur 0.

## 2.2 — Jeux d’accessibilité répétée

Le joueur 0 doit à présent visiter $T$ une infinité de fois. Une cible d’où le jeton ne peut plus revenir dans $T$ ne garantit plus le gain.

**Rappel de cours.** Dans une suite infinie à valeurs dans un ensemble fini, au moins une valeur revient infiniment souvent. Appliqué à la sous-suite des visites à $T$, ce fait explique pourquoi on peut chercher un retour vers un même sommet en Q2.9. Le retour doit utiliser au moins une arête.

### Q2.9

> [!INDICATION]
> Extraire d’une partie gagnante deux visites distinctes à une même cible. Quel renseignement manque à la seule lecture de la diagonale de la matrice des distances ?

> [!INDICATION]
> Pour la réciproque, préparer un chemin d’approche et une partie périodique en veillant à ne jamais prescrire deux sorties au même sommet.

#### Solution

Ici le joueur 0 possède tous les sommets. **Un départ est gagnant exactement lorsqu’il permet d’atteindre une cible située sur un cycle non trivial.**

En effet, une partie gagnante visite infiniment souvent un même sommet $t$ de $T$, par finitude. Deux de ses visites délimitent un cycle de longueur positive. Réciproquement, choisissons un cycle de longueur positive minimale passant par $t$. Il est simple, car on pourrait sinon le raccourcir en conservant un retour à $t$. Depuis le départ considéré, on prend un plus court chemin vers l’ensemble des sommets de ce cycle. Il est sans répétition et ne rencontre le cycle qu’à son extrémité. On peut ainsi fixer sans conflit les coups qui suivent le chemin puis répètent le cycle.

Avec les poids imposés, la finitude de la distance caractérise l’existence d’un chemin. Pour chaque $t\in T$, on balaie la ligne de $t$ dans $V_G$. On cherche un successeur réel $u$ tel que $D^w_{u,t}$ soit fini. Ce test impose un premier pas et accepte aussi une boucle réelle.

S’il réussit, on ajoute au résultat tous les $s$ pour lesquels $D^w_{s,t}$ est fini.

On utilise un tableau de marques pour réaliser l’union, puis on énumère les marqués. **Le coût est $O(n\lvert T\rvert)$ pour une cible non vide.** Si $T$ est vide, on renvoie aussitôt la liste vide.

**Pourquoi utiliser les deux matrices ?** Pour une cible $t$, la distance à elle-même vaut toujours zéro. Si sa seule sortie mène à un sommet absorbant $u$ distinct de $t$, ce zéro ne dit rien sur la possibilité d’un retour. L’adjacence impose un véritable premier pas. Une fois ce pas effectué, la distance suffit à dire si le reste du retour est possible, y compris en zéro pas dans le cas d’une boucle.

> [!PIEGE]
> Pour obtenir une stratégie positionnelle, arrêter le chemin d’approche dès qu’il touche le cycle. Vouloir absolument entrer par la cible choisie peut conduire à traverser auparavant un sommet du cycle et à y prescrire deux coups différents.

### Q2.10

> [!INDICATION]
> Pour une cible fixée, quelle partie de la matrice de distances a réellement servi en Q2.9 ? Chercher comment retrouver cette information par un parcours.

#### Solution

On renvoie immédiatement la liste vide si $T$ est vide. Sinon, on construit une fois les listes de prédécesseurs. Pour chaque cible $t$, un parcours sur ces listes, initialisé en ce sommet, marque l’ensemble $P_t$ des sommets qui peuvent l’atteindre, cible comprise.

Si la liste `Succ[t]` contient un élément de $P_t$, on ajoute $P_t$ au résultat. Ce test reconnaît précisément le premier pas d’un retour non trivial à $t$. La correction suit de Q2.9.

L’inversion coûte $O(n+m)$. Pour chaque cible, la remise à zéro des marques de parcours, le parcours, le test et l’union coûtent ensemble $O(n+m)$. Puisque $m\ge n$, **le temps est $O(m\lvert T\rvert)$ pour $T$ non vide.**

On peut conserver deux tableaux booléens. Le premier décrit les sommets atteints pendant le parcours relatif à la cible courante. Le second enregistre les sommets déjà reconnus gagnants. Après une cible sans retour, on ne modifie pas le second tableau.

> [!METHODE]
> Lorsque seules quelques colonnes d’une matrice de distances servent et que l’on demande seulement la finitude, des parcours inverses ciblés peuvent remplacer le calcul de toutes les distances.

### Q2.11.1

> [!INDICATION]
> Écrire côte à côte les deux constructions au rang zéro puis au rang un. Quelle différence persiste entre leurs initialisations ?

> [!INDICATION]
> Comparer les ensembles testés par les règles de prédécesseurs à chaque rang. Examiner ensuite l’étape où l’attracteur ordinaire est stabilisé.

#### Solution

Notons $P(Y)$ l’ensemble des sommets du joueur 0 ayant au moins un successeur dans $Y$, réuni avec les sommets du joueur 1 dont tous les successeurs sont dans $Y$. On a, pour chaque indice $i$,

$$
X\cup\operatorname{Attr}_i^+(X)=\operatorname{Attr}_i(X).
$$

Les deux membres valent $X$ à l’indice nul. Sous l’hypothèse d’égalité à l’indice $i$, ils s’accroissent par union avec le même ensemble $P(\operatorname{Attr}_i(X))$.

Tout sommet de l’attracteur positif entre donc par un test de prédécesseur dans un niveau de l’attracteur ordinaire. Comme $P$ est croissant pour l’inclusion, il appartient à $P(\operatorname{Attr}(X))$. Inversement, l’attracteur ordinaire se stabilise à un rang fini. Au tour suivant, la construction positive incorpore tout $P(\operatorname{Attr}(X))$. Ainsi

$$
\boxed{\operatorname{Attr}^+(X)=P\bigl(\operatorname{Attr}(X)\bigr)}.
$$

Sur $S_0$, cette égalité garantit **au moins un successeur dans $\operatorname{Attr}(X)$** pour chaque sommet de l’attracteur positif.

**Sens du signe positif.** L’attracteur ordinaire autorise un chemin de longueur nulle vers $X$. Dans l’attracteur positif, il faut d’abord jouer au moins un coup. Après ce coup, le jeton peut très bien être déjà dans $X$. C’est ce qui explique l’apparition de l’attracteur ordinaire à droite de l’identité.

Exemple avec une cible $t$ et un sommet $u$ qui porte une boucle et ne peut quitter celle-ci. Si la seule sortie de la cible va en $u$, alors $t$ appartient à l’attracteur ordinaire de $\{t\}$ et n’appartient pas à son attracteur positif.

### Q2.11.2

> [!INDICATION]
> Reprendre le premier rang d’entrée du sommet dans la construction positive. Quel quantificateur porte sur les sorties d’un sommet du joueur 1 ?

#### Solution

Pour un sommet du joueur 1, le test d’appartenance à $P(Y)$ porte sur toutes les sorties. En appliquant Q2.11.1 avec $Y=\operatorname{Attr}(X)$ dans ce test, on obtient que **tout sommet de $\operatorname{Attr}^+(X)\cap S_1$ a tous ses successeurs dans $\operatorname{Attr}(X)$.**

On peut aussi lire l’argument directement. Au premier rang d’entrée $i+1$, toutes les sorties du sommet mènent à $X\cup\operatorname{Attr}_i^+(X)$. Or cet ensemble est $\operatorname{Attr}_i(X)$ d’après le début de Q2.11.1. Chacune de ces sorties mène donc dans l’attracteur ordinaire.

### Q2.12

> [!INDICATION]
> Comparer d’abord les deux premiers ensembles de la suite des $W_i$. Vérifier que l’opération itérée respecte les inclusions.

> [!INDICATION]
> Distinguer les choix nécessaires pour atteindre l’ensemble limite de ceux qu’il faut faire une fois sur place. Justifier que deux visites successives se produisent à des instants différents.

#### Solution

Dans cette section, on omet l’argument $T$ des ensembles $W_i$ et de leur intersection $W$. La suite part de $W_0=T$ et vérifie

$$
W_{i+1}=T\cap\operatorname{Attr}^+(W_i).
$$

L’application qui à $X$ associe $T\cap\operatorname{Attr}^+(X)$ est croissante pour l’inclusion, par récurrence sur les niveaux de l’attracteur positif.

Comme $W_1\subseteq W_0$, les $W_i$ décroissent. Sur l’ensemble fini $S$, ils se stabilisent, donc

$$
W=T\cap\operatorname{Attr}^+(W).
$$

Sur $\operatorname{Attr}(W)\setminus W$, le joueur 0 applique la stratégie de rang décroissant de Q2.6.1 vers $W$. Sur ses sommets de $W$, il choisit un successeur dans $\operatorname{Attr}(W)$, possible par Q2.11.1. Sur les sommets adverses de $W$, toutes les sorties y conduisent par Q2.11.2.

Toute partie compatible avec cette stratégie et issue de l’attracteur atteint donc $W$. Après chaque visite, elle effectue un coup dans l’attracteur puis rejoint de nouveau $W$ en temps fini. Les instants de visite ainsi obtenus croissent strictement. **Le joueur 0 force une infinité de visites à $T$.**

**Exemple de stabilisation.** Considérons trois sommets $a,b,c$ ayant pour seules sorties respectives $b,c,c$. Prenons $T=\{a,b\}$.

Le seul trajet depuis $a$ passe par $b$ puis boucle en $c$. Aucun retour dans la cible n’est possible depuis le deuxième sommet. On obtient donc

$$
\begin{aligned}
W_0&=\{a,b\},\\
W_1&=\{a\},\\
W_2&=\varnothing.
\end{aligned}
$$

L’ensemble vide reste ensuite inchangé. Si l’on ajoute à l’arène un sommet cible isolé des trois autres et muni d’une boucle, ce sommet subsiste à tous les tours.

> [!PIEGE]
> Un seul retour dans la cible initiale ne suffit pas. La suite élimine aussi les cibles qui ne peuvent revenir que vers des sommets précédemment éliminés.

### Q2.13

> [!INDICATION]
> Examiner les compléments des attracteurs des $W_i$. Dans quel sens ces compléments varient-ils ? Peut-on dater l’entrée d’un sommet dans leur réunion ?

> [!INDICATION]
> Distinguer un sommet extérieur à $T$ d’une cible éliminée. Pour la seconde, utiliser la définition de $W_i$ et la négation du test de Q2.11.

> [!INDICATION]
> Chercher une grandeur entière qui peut rester constante entre deux visites mais qui doit évoluer strictement après chaque visite.

#### Solution

Posons $B_i=S\setminus\operatorname{Attr}(W_i)$. Ces ensembles croissent et se stabilisent sur $B=S\setminus\operatorname{Attr}(W)$. Pour chaque sommet de $B$, on appelle rang son premier indice d’entrée dans cette suite.

Soit $s$ de rang $i=r(s)$.

- Si $s\notin T$, on reste dans $B_i$ selon Q2.6.2. Tous les coups du joueur 0 y conduisent et le joueur 1, s’il a la main, y choisit un successeur.
- Si $s\in T$, alors $i\ge1$ car $W_0=T$. Le sommet est hors de $W_i$ puisqu’il est hors de son attracteur. La définition de $W_i$ entraîne qu’il est hors de $\operatorname{Attr}^+(W_{i-1})$.

  Dans ce second cas, l’égalité de Q2.11.1 le place hors de $P(\operatorname{Attr}(W_{i-1}))$. Tous les coups du joueur 0 conduisent alors dans $B_{i-1}$ et le joueur 1, s’il a la main, y choisit un successeur.

La stratégie ainsi définie sur les sommets du joueur 1 ne dépend que du sommet courant. Le rang reste dans les entiers naturels, ne croît jamais et décroît strictement au départ de chaque cible. **Il y a au plus $r(s_{\mathrm{init}})$ visites à $T$. Le joueur 1 gagne depuis $B$.**

**Pourquoi prendre le premier indice ?** Un sommet extérieur à plusieurs attracteurs permettrait plusieurs consignes. Le premier indice lui associe une consigne fixe. Si un coup conduit dans $B_i$, le premier indice d’entrée de son extrémité est au plus $i$. Cela suffit pour comparer les rangs.

Sur l’exemple à trois sommets de Q2.12, $c$ est déjà dans $B_0$. Au tour suivant, $b$ ne peut atteindre $a$ et entre dans $B_1$.

Enfin $a$ entre dans $B_2$. Les rangs le long du trajet de $a$ vers $c$ sont donc successivement 2, 1 et 0. On compte deux visites à la cible puis plus aucune.

> [!METHODE]
> Pour une condition de visites en nombre fini, la décroissance n’est requise qu’aux instants où se produit l’événement à compter. Entre deux tels instants, il suffit d’empêcher le rang de remonter.

## 2.3 — Jeux de parité

**Rappel de cours.** Les couleurs forment un ensemble fini. Chaque couleur qui n’apparaît qu’un nombre fini de fois disparaît au-delà d’un certain rang. Comme il y a seulement un nombre fini de ces couleurs, on peut dépasser toutes leurs dernières apparitions à la fois. Le maximum des couleurs du suffixe est alors la plus grande couleur qui revient infiniment souvent. C’est la limite supérieure $v(\sigma)$ du sujet.

Le joueur 0 gagne quand cette couleur est paire. **Deux parties de même suffixe infini ont le même gagnant.** Cette propriété permettra de modifier le début d’une partie dans les démonstrations de Q2.15 à Q2.19.

### Q2.14

> [!INDICATION]
> Nommer les sommets par leur position avant de raisonner sur les couleurs. Deux sommets de même couleur peuvent avoir des sorties très différentes.

> [!INDICATION]
> Chercher d’abord un cycle dont le plus grand numéro favorise son propriétaire et que l’adversaire ne peut quitter. Étudier ensuite les sorties qui restent possibles depuis les autres sommets.

#### Solution

On nomme les sommets de gauche à droite, d’abord en haut, puis en bas. Le tableau donne les couleurs et les sorties lues sur le dessin. La dernière colonne fixe le coup du propriétaire dans la stratégie proposée pour ce joueur.

```text
Sommet  Couleur  Joueur  Sorties   Choix
  a        8       0     b, d, f     d
  b        3       1     a, c        c
  c        2       0     b, f, g     b
  d        5       1     e           e
  e        2       0     a, d, f     a
  f        1       1     g           g
  g        3       1     c, f        f
```

**Le joueur 0 gagne exactement depuis $\{a,d,e\}$.** Ses choix imposent le cycle $a\to d\to e\to a$ à une rotation près, car la sortie de $d$ est forcée. Le maximum récurrent est 8.

**Le joueur 1 gagne exactement depuis $\{b,c,f,g\}$.** Avec ses choix du tableau, la partie reste sur $b\leftrightarrow c$ ou finit par alterner sur $f\leftrightarrow g$, quels que soient les coups en $c$. Les deux cycles ont pour maximum 3. Les régions couvrent le graphe et aucun gain adverse n’y est possible par Q2.2.

**Comment contrôler les garanties ?** Pour étudier la stratégie de 0, on cache uniquement les sorties non choisies des cercles. Le carré $d$ est alors le seul sommet adverse rencontré dans la région de 0. Pour étudier la stratégie de 1, on repart du dessin complet et on cache uniquement les sorties non choisies des carrés. Le cercle $c$ garde ainsi ses trois coups possibles.

> [!PIEGE]
> Suivre tous les choix de la dernière colonne à la fois donnerait une unique partie par départ. Même si elle est gagnée par le joueur attendu, il resterait à prouver qu’il gagne contre toute autre réaction adverse.

### Q2.15

> [!INDICATION]
> Un même sommet peut appartenir à plusieurs $F_i$. Fixer une règle de priorité qui donne toujours le même coup en ce sommet.

> [!INDICATION]
> Observer les indices retenus aux visites successives des sommets de 0. Pour comparer deux visites, repartir d’un préfixe attestant l’appartenance au premier ensemble choisi.

> [!INDICATION]
> Séparer les parties qui comportent une infinité de coups de 0 de celles où il cesse de jouer. Quel morceau de partie détermine le gagnant ?

#### Solution

Pour chaque sommet $v$ de la réunion des $F_i$, on note $j(v)$ le plus petit indice d’un ensemble qui le contient. On définit une stratégie du joueur 0 sur cette réunion par

$$
\boxed{f(v)=f_{j(v)}(v)}.
$$

Partons de $s_i$. Le premier sommet du joueur 0, s’il existe, est dans $F_i$ puisque le préfixe avant ce sommet ne contient aucun choix de 0 et peut être prolongé en une $f_i$-partie.

Supposons que le sommet courant ait pour indice $j$. Il existe donc un préfixe témoin depuis $s_j$ jusqu’à ce sommet compatible avec $f_j$. On peut le prolonger par le coup choisi en ce sommet, puis par les coups adverses jusqu’au prochain sommet du joueur 0. Ce sommet, s’il existe, est donc dans $F_j$. Les indices rencontrés ne croissent pas.

Pour une infinité de visites à $S_0$, l’indice finit par être constant. À partir de cette stabilisation, on raccorde le suffixe au préfixe témoin correspondant. On obtient une $f_j$-partie gagnante depuis $s_j$. Pour un nombre fini non nul de visites, on fait le même raccord à la dernière visite. En l’absence de visite, la partie est déjà compatible avec $f_i$.

La parité est insensible au préfixe remplacé. **La stratégie $f$ gagne donc depuis tout $X_0$.** La construction vaut aussi pour le joueur 1.

**Le point délicat du raccord.** Quand l’indice passe de 4 à 2, rien ne dit que les coups déjà joués depuis le départ sont compatibles avec $f_2$. Il suffit que le sommet du changement appartienne à $F_2$. Par définition, il existe alors une autre manière de le rejoindre depuis $s_2$ en suivant $f_2$. Après le dernier changement d’indice, on se sert de ce chemin témoin pour certifier le suffixe effectivement joué.

> [!METHODE]
> L’ordre de priorité interdit les changements indéfinis entre stratégies. L’invariance de la condition de gain par préfixe fini permet de justifier le dernier choix. Ces deux propriétés interviennent à des moments différents de la preuve.

### Q2.16

> [!INDICATION]
> Si toutes les couleurs sont majorées par zéro, quelles valeurs peut prendre le maximum récurrent ?

#### Solution

Si $k=0$, toute couleur est nulle. Le maximum récurrent est pair pour chaque partie. **On prend $R_0=S$ et $R_1=\varnothing$**, avec des stratégies légales quelconques.

Une région vide ne pose aucune difficulté. Dire qu’une stratégie gagne depuis tous les sommets de l’ensemble vide ne lui impose aucune condition de victoire. Elle reste néanmoins une application définie sur tous les sommets de son propriétaire.

### Q2.17

> [!INDICATION]
> On connaît la région gagnante du joueur 1. Examiner ce que l’on peut dire des sommets atteints en suivant sa stratégie uniforme.

> [!INDICATION]
> Dans le complément, distinguer un sommet où 1 peut choisir une sortie vers sa région d’un sommet où 0 serait contraint de l’y envoyer.

#### Solution

Par Q2.15, le joueur 1 possède une stratégie $g$ gagnante depuis tout $U_1$. Toute partie compatible issue de $U_1$ reste dans $U_1$. En effet, tout prolongement compatible depuis un sommet atteint peut être précédé du préfixe qui y mène. L’invariance par préfixe montre donc que $g$ gagne aussi depuis ce sommet.

En un sommet de $S_1\cap U_0$, aucun successeur ne peut appartenir à $U_1$. Sinon, le joueur 1 y jouerait puis suivrait $g$ sur $U_1$, ce qui lui donnerait une stratégie gagnante depuis ce sommet.

En un sommet de $S_0\cap U_0$, au moins un successeur appartient à $U_0$. Dans le cas contraire, $g$ assurerait le gain de 1 quel que soit le premier coup.

Tout sommet de $U_0$ possède donc un successeur dans $U_0$. Les deux classes de propriétaires restreintes le partitionnent. **Si $U_0$ est non vide, $H$ muni de cette partition est une arène.**

**Ce que l’on sait à ce stade.** Les deux propriétés de fermeture n’ont pas la même force.

- Sur les sommets de $U_0$ où 0 joue, au moins un coup lui permet de rester dans la sous-arène. Il peut donc y appliquer une stratégie.
- Sur les sommets de $U_0$ où 1 joue, tous les coups restent dans la sous-arène. L’adversaire ne peut donc pas empêcher l’application de cette stratégie en sortant de la sous-arène.

> [!PIEGE]
> $U_0$ est défini par complémentation. Affirmer dès maintenant que 0 y gagne supposerait déjà le résultat qu’on cherche à démontrer.

### Q2.18

> [!INDICATION]
> Traiter d’abord une sous-arène sans couleur maximale. Une victoire locale du joueur 1 pourrait-elle être prolongée à l’arène entière ?

> [!INDICATION]
> Si la couleur maximale est présente, isoler les sommets depuis lesquels 0 peut imposer une visite à cette couleur. Dans quelle partie restante peut-on appliquer l’hypothèse d’induction ?

> [!INDICATION]
> Pour vérifier une stratégie réunissant plusieurs règles locales, séparer les parties selon le nombre de visites aux sommets de couleur maximale.

#### Solution

Si $U_0$ est vide, toute stratégie convient. Sinon, le joueur 1 ne gagne depuis aucun sommet dans $H$. En effet, une stratégie qui y gagnerait se prolongerait à $G$ en jouant $g$ sur $U_1$.

Une partie restant dans $H$ serait gagnée par hypothèse. Une partie qui en sort serait gagnée à partir de son entrée dans $U_1$, donc gagnée tout entière. Ce serait contraire à la définition de $U_0$.

Soit $C$ l’ensemble des sommets de $H$ de couleur $k$. Si $C$ est vide, l’hypothèse d’induction donne la positionnalité dans $H$. Le joueur 0 y gagne alors partout. Cette stratégie reste valable sur cette région dans l’arène initiale, car le joueur 1 ne peut en sortir par Q2.17.

Sinon, calculons dans $H$ l’attracteur $L$ de $C$ pour le joueur 0. Posons $B=U_0\setminus L$. Si $B$ est non vide, il induit une arène.

En effet, dans $H$, toutes les sorties des sommets de $B$ appartenant à 0 restent dans $B$. Le joueur 1 dispose d’au moins une telle sortie en chacun de ses sommets de $B$, par Q2.6.2.

Lorsque $B$ est non vide, une stratégie gagnante de 1 dans cette sous-arène lui permettrait donc de gagner dans $H$ depuis le même sommet en maintenant la partie dans $B$. C’est impossible. Les couleurs de $B$ étant strictement inférieures à $k$, l’induction fournit une stratégie de 0 gagnante sur tout $B$ dans cette sous-arène.

Le joueur 0 joue sur ses sommets selon les trois règles suivantes.

- Dans $B$, s’il est non vide, il suit la stratégie obtenue par induction.
- Dans $L\setminus C$, il fait décroître le rang d’attraction vers $C$.
- Dans $C$, il choisit un successeur quelconque dans $H$.

On complète les choix hors de $H$ arbitrairement. Depuis $U_0$, la partie reste dans $H$. Si $C$ revient infiniment souvent, le maximum récurrent est $k$, pair.

Sinon, après la dernière visite éventuelle à $C$, on ne peut plus passer dans $L\setminus C$, car cela imposerait un retour à $C$. Le suffixe reste donc dans $B$ et gagne par induction. **Le joueur 0 gagne depuis tout $U_0$ dans $G$.**

**Lecture de la preuve en trois arènes.**

- **Dans $G$**, le joueur 1 sait gagner sur $U_1$. Suivre sa stratégie maintient le jeton dans cette région.
- **Dans $H$**, une victoire de 1 s’étendrait à $G$. Si 0 sortait de $H$, il livrerait une position de $U_1$.
- **Dans la sous-arène sur $B$**, toutes les couleurs sont plus petites que $k$. Si 1 veut y rester, 0 ne peut l’en faire sortir en jouant dans $H$.

Le dernier point n’empêche pas 1 de choisir de quitter $B$ pendant une partie de $H$. Mais le jeton entre alors dans $L$. Le rang d’attraction oblige à rejoindre $C$. Ainsi, dans une partie qui finit par éviter $C$, de telles sorties cessent elles aussi.

> [!PIEGE]
> L’attracteur est calculé à l’intérieur de $H$. Pour tester la règle universelle, seules les arêtes encore présentes dans cette arène doivent être examinées. Toujours préciser dans quel graphe on prend les successeurs.

### Q2.19

> [!INDICATION]
> Repérer l’unique endroit de Q2.18 où la parité de $k$ a servi. Pour le cas impair, quel joueur a intérêt à faire revenir la couleur maximale ?

#### Solution

On conclut l’induction forte sur $k$ commencée en Q2.16. Pour $k$ pair, on réunit la stratégie uniforme de 1 sur $U_1$ et celle de 0 sur son complément donnée par Q2.18.

Pour $k$ impair, on part de la région où 0 a une stratégie gagnante, rendue uniforme par Q2.15. Sur son complément, on reprend la preuve de Q2.17 en échangeant les rôles des deux joueurs. On y calcule ensuite l’attracteur de la couleur $k$ pour le joueur 1. Hors de cet attracteur, l’induction donne le gain de 1, car une victoire de 0 s’étendrait à l’arène initiale. En cas de visites infinies à la couleur maximale, sa parité impaire assure le gain de 1. Les mêmes deux cas qu’en Q2.18 donnent ainsi une stratégie uniforme sur le complément.

Les deux régions couvrent donc toujours $S$. **Tout jeu de parité est positionnel.**

Pour $k$ impair, les couleurs et les propriétaires restent ceux du jeu de départ. Dans le calcul de l’attracteur, le joueur 1 dispose du choix existentiel sur ses sommets. Le joueur 0 y est soumis au test universel sur les siens. Dans le complément de cet attracteur, les couleurs peuvent avoir n’importe quelle parité, d’où l’intérêt d’avoir supposé le résultat pour **tous** les maxima strictement plus petits que $k$.

### Q2.20

> [!INDICATION]
> L’ordre de grandeur demandé laisse le temps d’énumérer des applications sur les sommets. Après avoir fixé les choix d’un joueur, quelles arêtes doivent rester visibles ?

> [!INDICATION]
> Chercher un témoin fini du fait qu’une partie compatible peut être perdante. Suivre une couleur maximale récurrente et observer les couleurs entre deux visites tardives.

> [!INDICATION]
> Distinguer les restrictions imposées sur le retour de celles imposées sur le chemin qui y conduit. Pour choisir une seule stratégie par joueur, exploiter la conclusion de Q2.19.

#### Solution

Pour chaque joueur $\ell$, on énumère ses stratégies $f$. Dans le graphe $G_f$, on garde le seul coup prescrit aux sommets de $\ell$ et toutes les arêtes aux sommets adverses.

Soit $v$ un sommet de couleur $p$ de parité défavorable à $\ell$. On le marque si l’on peut y revenir en au moins un coup dans le sous-graphe de $G_f$ induit par les couleurs au plus $p$. On répète ce test pour chacun de ces sommets.

Comme en Q2.10, on utilise un parcours inverse depuis $v$ et un test sur ses successeurs. On effectue ensuite un parcours inverse depuis tous les sommets marqués dans **tout** $G_f$.

Les départs atteints par ce dernier parcours permettent de rejoindre puis de répéter un cycle dont le maximum est défavorable. Réciproquement, dans une partie perdante compatible, soit $p$ la plus grande couleur récurrente. Après la dernière apparition éventuelle d’une couleur supérieure, un même sommet de couleur $p$ revient infiniment souvent. Deux visites donnent le retour testé. Le complément des départs atteints est donc exactement l’ensemble $Y_f$ depuis lequel $f$ garantit le gain.

Pour chaque joueur, on renvoie **une stratégie maximisant le cardinal de $Y_f$ et la région $R_\ell=Y_f$ correspondante**. Par Q2.19, une des stratégies énumérées couvre toute la région gagnante du joueur. Par Q2.2, aucune ne gagne ailleurs. Le maximum fournit donc la région complète et les deux régions couvrent $S$.

Chaque évaluation demande $O(n(n+m))$ opérations. On énumère les choix au moyen des listes de successeurs, à raison de $O(n)$ opérations au plus par stratégie produite.

Le nombre de stratégies par joueur est majoré par $n^{\lvert S_\ell\rvert}$, et il y a au plus $n^2$ arêtes. Le coût total est majoré par $O(n^{n+3})$, donc satisfait la borne

$$
\boxed{2^{O(n\log n)}}.
$$

**Détail du dénombrement.** Si $d^+(s)$ désigne le nombre de sorties de $s$, le nombre exact d’applications légales du joueur $\ell$ s’obtient en multipliant les degrés sortants de ses sommets.

Il vaut 1 si ce joueur ne possède aucun sommet. Sur la figure de Q2.14, les trois cercles ont trois sorties chacun, soit 27 stratégies. Deux des quatre carrés ont deux sorties et les deux autres une seule, soit 4 stratégies. On peut évaluer ces deux listes séparément.

**Pourquoi lever la borne de couleur pendant le dernier parcours ?** Un préfixe peut comporter une couleur 8, puis laisser définitivement le jeton dans un cycle de maximum 3. Depuis ce départ, la partie est perdante pour 0. Si on limitait aussi le préfixe aux couleurs au plus égales à 3, on risquerait de manquer ce départ.

> [!METHODE]
> Il n’est pas nécessaire de parcourir tous les entiers jusqu’à la couleur maximale. On teste seulement les couleurs portées par les sommets examinés. Le facteur polynomial du coût dépend ainsi de la taille du graphe.

## Bilan

**Trois raisonnements à savoir refaire.**

- **Limiter les chemins sans changer le minimum.** En Q1.1, la suppression d’un cycle fait décroître la longueur sans augmenter le poids. Cette distinction explique les deux algorithmes de distances et la nécessité d’une preuve différente en Q1.10.
- **Produire des choix compatibles entre eux.** En Q1.9 et Q2.4, chaque pointeur mène à un sommet découvert plus tôt. En Q2.6, le rang d’apparition dans l’attracteur garantit la même progression contre tous les coups adverses. En Q2.13, la baisse stricte sert à compter les visites à la cible.
- **Raisonner sur un suffixe infini.** En Q2.15, on remplace un préfixe par un autre pour justifier la stratégie finalement suivie. En Q2.18, on détermine où la partie finit par rester. En Q2.20, on extrait un cycle qui témoigne d’une défaite possible.

**Pour s’entraîner.** Refaire Q2.4 en remplaçant la pile par une file et justifier la propriété supplémentaire de distance. Puis reprendre Q2.14 en laissant successivement toutes les sorties de chaque adversaire. Enfin, expliquer pourquoi le coût nul du chemin trivial, utile en Q1.5, oblige à tester une véritable arête en Q2.9.
