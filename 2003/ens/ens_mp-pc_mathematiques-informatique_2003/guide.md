# ENS MP-PC — Mathématiques-informatique 2003 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve dure quatre heures et la calculatrice est interdite. Elle comporte 17 questions, souvent liées entre elles. L’énoncé demande des algorithmes de haut niveau. Le pseudo-code suffit dès lors que les opérations et le résultat renvoyé sont définis et que la correction de la procédure est justifiée.

- La partie 1 part de deux gestes sur une pile de cartes, le déplacement d’une carte et l’échange de deux voisines. Elle les relie aux sous-suites croissantes et aux inversions. Les premières questions permettent de prendre en main la composition des permutations.
- La partie 2 retrouve les sous-suites croissantes et décroissantes dans les tableaux de Young. Elle demande ensuite d’inverser la construction de Robinson–Schensted, le raisonnement le plus long du sujet, puis d’en déduire des comptages.
- La partie 3 utilise les sous-espaces stables, les produits scalaires hermitiens et les matrices de permutation. On réemploie les nombres de tableaux pour déterminer les dimensions des représentations irréductibles.

En cas de blocage sur la bijection de Q2.5, gardez du temps pour les premières questions de la partie 3. Les questions Q1.1, Q1.2, Q1.6, Q2.1 et Q3.1 donnent chacune l’occasion de rédiger un raisonnement court. Pour travailler le sujet, essayez d’abord chaque question, puis reprenez votre recherche après une indication.

## 1 — Cartes, mélange et réussite

Un mot de permutation donne les valeurs des cartes dans l’ordre de leurs positions. Par composition à droite, $\sigma c_{ij}$ déplace la carte de position $i$ vers la position $j$. Il est utile d’écrire les positions au-dessus d’un exemple de pile pour suivre le déplacement.

**Rappel de cours.** Une famille de générateurs stable par inversion permet de parcourir tout produit dans les deux sens. Pour un mot, une sous-suite conserve l’ordre d’apparition des indices et peut sauter des positions. Une inversion est une paire de positions ordonnées dont les valeurs apparaissent dans l’ordre décroissant. Ces deux notions portent sur la comparaison de valeurs, à des échelles différentes.

### Q1.1

> [!INDICATION]
> Pour l’inverse, suivez une suite de déplacements dans le sens opposé. Quel déplacement annule celui de $i$ vers $j$ ?

> [!INDICATION]
> Pour le produit, partez d’une écriture de longueur minimale de chacun des deux facteurs et comptez les facteurs de l’écriture obtenue.

#### Solution

L’ensemble $\mathcal U$ est stable par inversion, puisque $c_{ij}^{-1}=c_{ji}$. En inversant l’ordre des facteurs et chacun des facteurs d’un produit minimal pour $\sigma$, on obtient $U(\sigma^{-1})\le U(\sigma)$. Appliquer cette inégalité à $\sigma^{-1}$ donne l’inégalité réciproque.

$$
\boxed{U(\sigma^{-1})=U(\sigma)}
$$

La concaténation de deux produits minimaux pour $\sigma$ et $\tau$ fournit un produit pour $\sigma\tau$.

$$
\boxed{U(\sigma\tau)\le U(\sigma)+U(\tau)}
$$

> [!METHODE]
> Pour majorer une longueur minimale, une écriture explicite suffit. Pour obtenir une égalité par symétrie, appliquez la même majoration une seconde fois en échangeant les rôles des deux objets.

### Q1.2

> [!INDICATION]
> Comparez le support d’une transposition au support d’un déplacement élémentaire.

> [!INDICATION]
> Une fois la première carte déplacée, repérez la nouvelle position de la seconde. Décrivez ensuite l’effet du deuxième déplacement sur les cartes intermédiaires.

#### Solution

Supposons $i<j$. Si $j=i+1$, la transposition est $c_{ij}$ et sa longueur vaut $1$. Si $j>i+1$, son support $\{i,j\}$ n’est pas un intervalle, alors que celui de tout générateur l’est. Il faut donc au moins deux déplacements.

Depuis la pile ordonnée, on déplace la carte $i$ jusqu’à la position $j$. La carte $j$ est maintenant en position $j-1$. On la déplace alors à la position $i$. Les autres cartes reprennent leur position initiale. La longueur vaut donc **$1$ si $|i-j|=1$, et $2$ sinon**.

Par exemple, depuis $(1,2,3,4,5)$, déplacer la carte $2$ en dernière position donne $(1,3,4,5,2)$. La carte $5$ est alors en quatrième position. La déplacer en deuxième position donne $(1,5,3,4,2)$.

### Q1.3

> [!INDICATION]
> Effacez la carte déplacée et comparez les mots qui restent avant et après le déplacement.

> [!INDICATION]
> Pour construire un tri court, choisissez une sous-suite croissante maximale. Gardez l’ordre relatif de ses cartes, puis intégrez-y les autres une à une.

#### Solution

Entre les piles $\sigma$ et $\sigma c_{ij}$, l’ordre relatif de toutes les cartes sauf la carte déplacée est préservé. En retirant au besoin cette carte d’une sous-suite croissante maximale dans l’une des piles, on obtient une sous-suite croissante dans l’autre, d’une longueur inférieure d’au plus $1$.

$$
|L(\sigma c_{ij})-L(\sigma)|\le 1
$$

Comme $L(e)=n$, tout trajet de $e$ à $\sigma$ demande au moins $n-L(\sigma)$ déplacements.

Fixons dans la pile $\sigma$ les cartes d’une sous-suite croissante maximale. Tant qu’il reste une carte non fixée, plaçons-en une immédiatement avant la première carte fixée qui lui est supérieure, ou à la fin de la pile si aucune ne lui est supérieure. Déclarons-la ensuite fixée. Si elle est déjà à la place voulue, aucun déplacement n’est nécessaire. Les cartes fixées restent dans l’ordre croissant à chaque étape. Quand toutes sont fixées, la pile est ordonnée. On a utilisé au plus $n-L(\sigma)$ déplacements, et l’on peut les inverser pour aller de $e$ à $\sigma$.

$$
\boxed{U(\sigma)+L(\sigma)=n}
$$

Par exemple, dans le mot $(4,1,5,2,3)$, on peut fixer $1,2,3$. Pour intégrer $4$, on le déplace à la fin, ce qui donne $(1,5,2,3,4)$. On intègre ensuite $5$ en le déplaçant à la fin. Les cartes fixées servent de repères à chaque étape et leurs positions absolues peuvent changer lorsque des cartes glissent entre elles.

### Q1.4

> [!INDICATION]
> Examinez l’ordre d’arrivée des cartes dans une même colonne. Que peut y prendre une sous-suite croissante ?

> [!INDICATION]
> Lorsqu’une carte est posée hors de la première colonne, comparez-la à la carte déjà présente au bas de la colonne immédiatement à gauche. Remontez ainsi de colonne en colonne.

#### Solution

Dans chaque colonne, les cartes arrivent dans l’ordre strictement décroissant. Une sous-suite croissante prend donc au plus une carte par colonne. Si la configuration finale compte $m$ colonnes, cela donne $L(\sigma)\le m$.

Après chaque pose, les cartes du bas sont strictement croissantes de gauche à droite. En effet, quand une carte $x$ remplace un bas de colonne, c’est le premier bas supérieur à $x$. Tous ceux à sa gauche sont inférieurs à $x$ et tous ceux à sa droite restent supérieurs à $x$. Une nouvelle colonne est ouverte seulement si $x$ dépasse tous les bas présents.

À toute carte posée en colonne $j>1$, associons la carte qui se trouvait alors au bas de la colonne $j-1$. Elle a été posée plus tôt et sa valeur est strictement inférieure. En partant d’une carte de la dernière colonne et en suivant ces liens jusqu’à la première colonne, on obtient, en ordre inverse, une sous-suite croissante de longueur $m$. Ainsi **le nombre final de colonnes est $L(\sigma)$**.

Dans la figure 1, les valeurs présentes au bas des colonnes évoluent comme suit.

| Carte lue | Bas des colonnes, de gauche à droite |
| --- | --- |
| $7$ | $7$ |
| $2$ | $2$ |
| $3$ | $2,3$ |
| $6$ | $2,3,6$ |
| $1$ | $1,3,6$ |
| $5$ | $1,3,5$ |
| $4$ | $1,3,4$ |

La carte $4$ renvoie à la carte $3$ qui se trouvait déjà au bas de la colonne de gauche. Lors de la pose de $3$, le bas de la première colonne portait encore $2$. On retrouve donc la sous-suite de valeurs $2,3,4$, aux indices $(2,3,7)$.

> [!PIEGE]
> La ligne du bas de la configuration finale est croissante en valeurs. Pour être une sous-suite, il faut aussi que ses indices soient croissants. Sur la figure 1, la ligne finale contient $1,3,4$, et $1$ apparaît après $3$ dans le mot initial.

### Q1.5

> [!INDICATION]
> Quelle information peut-on retenir lors d’une pose pour retrouver la sous-suite plusieurs étapes plus tard, même si le bas d’une colonne a été remplacé ?

> [!INDICATION]
> Choisissez les indices de lecture comme identifiants. La dernière étape doit rendre les indices dans l’ordre où les cartes ont été lues.

#### Solution

On joue la réussite en mémorisant pour chaque carte le prédécesseur de la Q1.4, sous la forme de son indice de lecture.

```text
SOUS-SUITE-CROISSANTE-MAXIMALE(σ)
    partir d'une configuration vide
    pour chaque indice i, de 1 à n
        chercher la première colonne dont le bas dépasse σ(i)
        si aucune ne convient, ouvrir une colonne à droite
        noter j le numéro de la colonne choisie
        si j = 1, noter que i n'a pas de prédécesseur
        sinon, noter comme prédécesseur de i l'indice du bas de la colonne j − 1
        poser σ(i) au bas de la colonne j
    partir de l'indice au bas de la dernière colonne
    suivre les prédécesseurs jusqu'à un indice sans prédécesseur
    retourner les indices rencontrés, dans l'ordre inverse
```

Chaque lien mène à un indice plus petit et à une carte de valeur plus petite, dans la colonne immédiatement précédente. La suite retournée comporte donc autant de termes que de colonnes. **Elle est croissante et de longueur maximale** d’après la Q1.4.

> [!METHODE]
> Pour reconstruire une solution, associez à chaque choix une référence fixe vers son prédécesseur. Ici, plusieurs cartes peuvent occuper successivement le bas d’une même colonne. Enregistrer un indice de lecture conserve le bon prédécesseur au fil de ces remplacements.

### Q1.6

> [!INDICATION]
> Quand deux voisines sont échangées, identifiez les paires de cartes dont l’ordre relatif change.

> [!INDICATION]
> Si la pile possède une inversion, raisonnez sur ce qui se passerait si toutes les paires de voisines étaient dans l’ordre croissant.

#### Solution

Un échange de deux cartes adjacentes change l’ordre relatif de ces deux cartes seulement. Il change donc le nombre d’inversions de $1$ en valeur absolue. Depuis $e$, il faut au moins $\operatorname{Inv}(\sigma)$ échanges adjacents pour atteindre $\sigma$.

Si la pile n’est pas ordonnée, elle possède deux cartes adjacentes en ordre décroissant. Les échanger supprime exactement une inversion. La répétition de tels échanges trie la pile en $\operatorname{Inv}(\sigma)$ étapes. Le trajet inverse donne la borne opposée.

$$
\boxed{K(\sigma)=\operatorname{Inv}(\sigma)}
$$

> [!METHODE]
> Un entier qui varie d’une unité à chaque déplacement donne une borne sur le nombre d’opérations. Pour atteindre la borne, il faut de plus exhiber un déplacement qui fait décroître cet entier à chaque étape où le tri est inachevé.

### Q1.7

> [!INDICATION]
> Avant de traiter la valeur $i$, quelles positions ont déjà leur valeur définitive ? Combien de cartes la valeur $i$ franchit-elle et que peut-on dire de chacune d’elles ?

> [!INDICATION]
> Pour tester la variante, essayez une pile de trois cartes que l’on peut trier en déplaçant seulement la plus petite. Cherchez ce que fait l’algorithme lorsqu’il traite la plus grande en premier.

#### Solution

Notons $\sigma_0$ la permutation initiale et $\rho$ la permutation courante. Le suffixe fixé est vide à l’initialisation. Au début de l’itération d’indice $i$, les valeurs $i+1,\ldots,n$ sont déjà à leurs positions définitives. La valeur $i$ est donc à une position $k\le i$. Si $k=i$, elle est déjà à sa place. Sinon, l’algorithme lui fait franchir les $i-k$ cartes à sa droite jusqu’à cette position. Chacune est plus petite qu’elle, donc chaque échange fait disparaître une inversion. Le suffixe déjà fixé n’est pas modifié. À chaque étape, le compteur vérifie ainsi l’invariant

$$
\mathrm{inv}+\operatorname{Inv}(\rho)=\operatorname{Inv}(\sigma_0)
$$

À la fin, les positions $2$ à $n$ sont fixées, donc $\rho=e$. **L’algorithme retourne $K(\sigma_0)$** par la Q1.6.

**La variante ne retourne pas toujours $U(\sigma_0)$.** Pour la pile $(2,3,1)$, elle déplace d’abord la carte $3$ à la fin, obtenant $(2,1,3)$, puis la carte $2$ en deuxième position. Elle compte donc deux déplacements. Déplacer directement la carte $1$ en tête suffit à trier cette pile, d’où $U(\sigma_0)=1$.

Au premier tour du contre-exemple, le coût de l’échange adjacent et celui du déplacement élémentaire valent tous deux un. Le problème est le choix de la carte à déplacer. Le compteur de la variante mesure le coût de ce tri particulier. Le gain d’un autre trajet est précisément ce qui permet de réfuter l’optimalité.

## 2 — Tableaux de Young

Le diagramme de Ferrers d’une partition se lit ici du bas vers le haut. La ligne du bas est la plus longue. L’écriture $T(j,i)$ désigne la case de colonne $j$ et de ligne $i$. Dans un tableau de Young, les valeurs croissent vers la droite et vers le haut. On peut s’exercer à lire cette orientation sur la figure 2 de l’énoncé.

**Rappel de cours.** Pour un dénombrement récursif, il faut préciser à la fois la quantité que l’on compte et les cas d’arrêt. Pour établir qu’une application est une bijection par construction d’un inverse, il faut vérifier que cet inverse s’applique à toute sortie attendue et que les deux compositions redonnent leurs données d’entrée.

### Q2.1

> [!INDICATION]
> Ajoutez un paramètre qui borne la taille des parts. Répartissez les partitions selon que cette borne est atteinte ou non.

> [!INDICATION]
> Si vous retirez une occurrence de la plus grande part autorisée, réfléchissez à la borne à utiliser dans le nouvel appel.

#### Solution

Soit $p(s,m)$ le nombre de partitions de $s$ dont les parts sont au plus $m$. La partition vide est l’unique partition de $0$. Considérons le cas $s>0$ avec $1\le m\le s$. Les partitions comptées se répartissent entre celles qui n’ont pas de part $m$ et celles dont on peut retirer une part $m$. Pour ces dernières, le retrait donne une bijection avec les partitions comptées par $p(s-m,m)$.

$$
p(s,m)=p(s,m-1)+p(s-m,m)
$$

Une borne $m>s$ peut être abaissée à $s$ sans effet. On obtient l’algorithme récursif suivant.

```text
PARTITIONS-BORNÉES(s, m)
    si s = 0, retourner 1
    si m = 0, retourner 0
    si m > s, retourner PARTITIONS-BORNÉES(s, s)
    retourner PARTITIONS-BORNÉES(s, m − 1) + PARTITIONS-BORNÉES(s − m, m)

NOMBRE-DE-PARTITIONS(n)
    retourner PARTITIONS-BORNÉES(n, n)
```

La somme $s+m$ décroît strictement dans chaque appel récursif. L’algorithme termine et **retourne le nombre de partitions de $n$**.

Pour $n=4$, une partition utilise la part $4$. Parmi celles qui l’excluent, une utilise la part $3$. Les trois dernières utilisent uniquement des $2$ et des $1$. L’appel initial compte donc cinq partitions. La branche qui utilise la part maximale conserve la même borne dans l’appel suivant, ce qui autorise les parts répétées.

### Q2.2

> [!INDICATION]
> Regardez uniquement les instructions que subit la première ligne et comparez-les au choix de la colonne dans la réussite.

> [!INDICATION]
> Les deux configurations sont vides au départ. Essayez de relier le bas de la réussite à la première ligne de $P$ après la lecture de chaque préfixe.

#### Solution

Après la lecture de chaque préfixe, la ligne du bas de $P$ coïncide, de gauche à droite, avec les valeurs placées au bas des colonnes de la réussite de Q1.4. Les deux listes sont initialement vides. À l’arrivée de $x$, les deux procédures remplacent la première valeur supérieure à $x$, ou ajoutent $x$ en bout de liste si elle n’existe pas. Les opérations dans les lignes supérieures de $P$ laissent la ligne du bas telle quelle.

D’après Q1.4, **la ligne du bas de $P(\sigma)$ compte $L(\sigma)$ cases**.

> [!METHODE]
> On peut aussi interpréter la case $j$ de la ligne du bas comme la plus petite valeur finale possible d’une sous-suite croissante de longueur $j$ du préfixe déjà lu. Si la première valeur supérieure à la nouvelle lettre est en position $j$, celle de rang $j-1$, lorsqu’elle existe, est plus petite que la lettre. On peut donc prolonger une sous-suite et améliorer le minimum de rang $j$. Les minima des rangs plus petits sont déjà inférieurs à la lettre. Pour les rangs plus grands, aucune sous-suite assez longue ne peut être prolongée par cette lettre.

### Q2.3

> [!INDICATION]
> Que devient le geste d’insertion en ligne quand on échange les coordonnées des cases du tableau ?

> [!INDICATION]
> Sur le tableau vide, essayez de remplacer l’insertion de la première lettre par l’autre type d’insertion. La commutation admise permet ensuite de faire passer cette opération de l’autre côté des insertions restantes.

#### Solution

La transposition échange l’insertion en ligne $l_x$ et l’insertion en colonne $c_x$. Pour appliquer cette propriété aux mots, on note $P(w)$ le tableau obtenu par insertions en ligne sur un mot $w$ de lettres distinctes. Soit $x$ une lettre absente de $w$. Son insertion en ligne dans le tableau vide $\Theta$ donne le même singleton que son insertion en colonne. La commutation admise permet de déplacer cette insertion en colonne après toutes les insertions en ligne des lettres de $w$. Ainsi $P(xw)=c_x(P(w))$.

En posant $a_i=\sigma(i)$ et en retirant les lettres de tête successivement, on obtient

$$
P(\sigma)=c_{a_1}\circ\cdots\circ c_{a_n}(\Theta).
$$

La transposition donne

$$
P(\sigma)^t=l_{a_1}\circ\cdots\circ l_{a_n}(\Theta).
$$

Le membre de droite insère les lettres de $a_n$ à $a_1$. On a donc

$$
\boxed{P(\bar{\sigma})=P(\sigma)^t}
$$

Renverser le mot transforme les sous-suites décroissantes en sous-suites croissantes de même longueur. Leur longueur maximale vaut donc $L(\bar{\sigma})$, qui est la largeur de $P(\bar{\sigma})$ d’après Q2.2. **C’est la hauteur de la colonne de gauche de $P(\sigma)$.**

> [!PIEGE]
> Le facteur le plus à droite s’applique en premier dans une composition. Dans le produit d’insertions affiché, lire les lettres de droite à gauche revient à parcourir le mot miroir. Le miroir renverse les positions du mot. L’inverse de la permutation échange plutôt le rôle des positions et celui des valeurs.

### Q2.4

> [!INDICATION]
> Encadrez la forme de $P(\sigma)$ par le plus petit rectangle qui la contient. Reliez ses dimensions aux longueurs étudiées en Q2.2 et Q2.3.

> [!INDICATION]
> Pour construire un exemple extrémal, essayez d’imposer un ordre à l’intérieur de chaque bloc et l’ordre opposé pour les valeurs d’un bloc au suivant.

#### Solution

La forme de $P(\sigma)$ contient $n^2$ cases et s’inscrit dans un rectangle de largeur $L(\sigma)$ et de hauteur $L(\bar{\sigma})$, d’après Q2.2 et Q2.3. Ainsi,

$$
n^2\le L(\sigma)L(\bar{\sigma}).
$$

Au moins une des deux longueurs est supérieure ou égale à $n$. D’après Q1.3,

$$
\min\{U(\sigma),U(\bar{\sigma})\}=n^2-\max\{L(\sigma),L(\bar{\sigma})\}.
$$

On en déduit la borne

$$
\boxed{\min\{U(\sigma),U(\bar{\sigma})\}\le n(n-1)}
$$

Prenons la permutation formée de $n$ blocs décroissants de taille $n$, les valeurs d’un bloc étant toutes inférieures à celles des blocs suivants. Pour $a,b\in\{1,\ldots,n\}$, elle est définie par

$$
\sigma((a-1)n+b)=an+1-b.
$$

Une sous-suite croissante contient au plus une lettre par bloc et peut en prendre une dans chacun. Une sous-suite décroissante est contenue dans un seul bloc et peut prendre ce bloc entier. Les deux longueurs maximales valent donc $n$, d’où **$U(\sigma)$ et $U(\bar{\sigma})$ tous deux égaux à $n(n-1)$**.

Pour $n=3$, la construction donne $(3,2,1,6,5,4,9,8,7)$. L’ordre interne de chaque bloc limite une sous-suite croissante à un terme par bloc, alors qu’un changement de bloc impose une hausse et met fin à toute sous-suite décroissante qui voudrait passer au bloc suivant.

### Q2.5

> [!INDICATION]
> Le tableau $Q$ enregistre la date d’apparition de chaque case. Quelle case faut-il supprimer pour retrouver la forme du pas précédent ?

> [!INDICATION]
> Dans une ligne, examinez les valeurs qui restent de part et d’autre de la case où une lettre a été remplacée. Quelle comparaison avec la lettre évincée permet de retrouver cette case ?

> [!INDICATION]
> Pour que l’inverse fonctionne sur un couple arbitraire, contrôlez son trajet de colonne en colonne. Comparez la ligne à modifier avec la colonne dont provient la valeur transportée.

#### Solution

Pendant l’algorithme, $P$ et $Q$ grandissent de la même case à chaque étape. Les cases voisines à gauche et en dessous d’une nouvelle case, lorsqu’elles existent, étaient déjà présentes. L’inscription de la date d’ajout dans $Q$ le rend donc croissant dans chaque ligne et dans chaque colonne. À la fin, $P$ et $Q$ sont des tableaux de Young de même forme, chacun numéroté de $1$ à $n$.

Construisons l’inverse à partir d’un tel couple. Localisons dans $Q$ la case portant le plus grand numéro. C’est une case d’extrémité, sans voisin à droite ni au-dessus. Supprimons-la dans les deux tableaux et emportons la valeur $y$ qu’elle contenait dans $P$. Descendons ensuite d’une ligne à la fois, jusqu’à la ligne du bas. Dans la ligne visitée, cherchons le plus grand terme $x$ strictement inférieur à la valeur emportée $y$. Plaçons $y$ à la place de $x$ et emportons la valeur $x$. La dernière valeur emportée est la lettre à restituer.

Justifions l’étape dans une ligne. Soit $c$ la colonne de la case de la ligne supérieure d’où provient $y$. La case située juste au-dessous en colonne $c$ existe et sa valeur est inférieure à $y$ par la croissance de la colonne avant le prélèvement. Le choix de $x$ est donc possible et sa colonne $j$ vérifie $j\ge c$.

Le remplacement préserve l’ordre de la ligne, puisque les valeurs à gauche de $x$ sont inférieures à $x$ et celles à droite sont supérieures à $y$. Sous la case $j$, l’éventuelle valeur est inférieure à $x$. Au-dessus, il n’existe aucune case en colonne $j$ si la case en colonne $c$ a été supprimée. Si celle-ci a été modifiée, elle porte désormais une valeur supérieure à $y$, et toute case plus à droite dans la même ligne porte une valeur encore supérieure. Les colonnes restent donc croissantes. La même justification s’applique à l’étape suivante avec la valeur emportée $x$.

Lorsqu’on réinsère $x$ dans la ligne modifiée, la première valeur supérieure à $x$ est justement $y$, qui repart vers la ligne supérieure. À l’extrémité du trajet, la valeur qui avait été extraite de la case supprimée est réinsérée en fin de ligne. Réciproquement, quand une insertion a remplacé $y$ par $x$, toutes les valeurs à droite restent supérieures à $y$. L’étape inverse retrouve donc précisément $x$ dans cette ligne. Les deux opérations sont inverses.

En remontant les dates de $n$ à $1$, on restitue toutes les lettres de la permutation, chacune une seule fois, puisque chaque étape retire du tableau des valeurs la lettre qu’elle restitue. **Cela démontre la bijection.**

Il y a $d_\lambda^2$ couples de tableaux de forme $\lambda$, et Q2.2 donne $L(\sigma)=\lambda_1$ pour leurs antécédents. Notons $N_{n,k}$ le nombre de permutations de $\mathfrak S_n$ dont la plus longue sous-suite croissante est de longueur $k$. Soit $\mathcal P_{n,k}$ l’ensemble des partitions de $n$ dont la première part vaut $k$. On obtient

$$
\boxed{N_{n,k}=\sum_{\lambda\in\mathcal P_{n,k}}d_\lambda^2}
$$

En comptant tous les couples, on obtient

$$
\boxed{n!=\sum_{\lambda\vdash n}d_\lambda^2}
$$

La figure 3 donne un exemple local du trajet inverse. En partant du tableau final, on enlève sa quatrième ligne, réduite à la case portant $7$. Dans la troisième ligne, on remplace alors $6$ par $7$. En transportant $6$, on remplace $5$ dans la deuxième ligne. En transportant $5$, on remplace $4$ dans la ligne du bas. Le nombre restitué est $4$, la lettre que la figure avait fait entrer.

> [!METHODE]
> Le rôle de $Q$ est de localiser la dernière case ajoutée, et le rôle de $P$ est de restituer la lettre à partir de cette case. Dans la preuve de la bijection, l’ordre vertical sert à garantir que l’on peut poursuivre le trajet sur un tableau arbitraire. La comparaison dans chaque ligne permet ensuite de vérifier les deux sens de l’inversion.

### Q2.6

> [!INDICATION]
> Le théorème admis indique comment passer du couple associé à $\sigma$ à celui associé à $\sigma^{-1}$. Que signifie être fixé par cette opération ?

> [!INDICATION]
> Décrivez une involution en suivant l’orbite d’un élément. Pour compter les paires ainsi obtenues, commencez par une liste ordonnée et identifiez les réordonnancements qui donnent le même ensemble de paires.

#### Solution

D’après le théorème admis de Schützenberger, la bijection de Q2.5 associe à $\sigma^{-1}$ le couple obtenu en échangeant les tableaux associés à $\sigma$. Par injectivité, $\sigma$ est donc une involution si et seulement si ses deux tableaux coïncident. En notant $I_n$ le nombre d’involutions de $\mathfrak S_n$, il vient

$$
\boxed{I_n=\sum_{\lambda\vdash n}d_\lambda}
$$

Une involution se compose de points fixes et de $k$ paires disjointes de points échangés, avec $0\le k\le\lfloor n/2\rfloor$. On choisit une liste ordonnée de $2k$ éléments distincts puis on les groupe consécutivement par deux. Une même involution est obtenue $2^k k!$ fois, à cause des orientations des paires et de leur ordre. On obtient donc

$$
\boxed{I_n=\sum_{k=0}^{\lfloor n/2\rfloor}\frac{n!}{2^k(n-2k)!\,k!}}
$$

Pour $n=4$, il y a une identité, six involutions qui échangent une seule paire et trois qui échangent deux paires. Dans ce dernier cas, une fois choisi le partenaire de $1$ parmi les trois autres éléments, les deux éléments restants forment l’autre paire.

## 3 — Représentations linéaires du groupe symétrique

Une représentation linéaire fait agir les permutations sur un espace vectoriel. On commence par les actions sur un espace de dimension un, puis on cherche des sous-espaces stables et on calcule des matrices explicites.

**Rappel de cours.** Un sous-espace stable par une application linéaire contient l’image de chacun de ses vecteurs. Pour une action de groupe, l’espace engendré par l’orbite d’un vecteur est stable, puisque composer deux actions revient à appliquer une autre action du groupe. En dimension finie, l’orthogonal d’un sous-espace fournit un supplémentaire dès qu’un produit scalaire a été choisi. Pour qu’il soit stable lui aussi, on cherchera un produit scalaire préservé par l’action.

### Q3.1

> [!INDICATION]
> Comparez les images de deux transpositions conjuguées dans le groupe multiplicatif des complexes non nuls.

> [!INDICATION]
> Utilisez l’ordre d’une transposition et le fait que les transpositions engendrent le groupe. Pour l’existence, pensez à l’effet d’un échange de deux colonnes sur un déterminant.

#### Solution

En dimension $1$, une représentation prend ses valeurs dans le groupe commutatif $\mathbb C^\times$. Toutes les transpositions sont conjuguées, donc elles ont la même image $\eta$. Comme leur carré vaut $e$, on a $\eta^2=1$. Les transpositions engendrent $\mathfrak S_n$, si bien que la valeur de $\eta$ détermine toute la représentation. La représentation triviale envoie chaque transposition sur $1$, et la signature l’envoie sur $-1$. Cette dernière est un morphisme, car elle est le déterminant de la matrice de permutation. Pour $n\ge 2$, **la représentation triviale et la signature sont les deux représentations de dimension $1$**.

Pour préciser la conjugaison, choisissons une permutation $\pi$ qui envoie la paire $(i,j)$ sur la paire $(p,q)$. Alors $\pi(i,j)\pi^{-1}$ échange $p$ et $q$. On peut choisir une telle $\pi$ pour toute paire de positions distinctes. La multiplicativité et la commutativité en dimension un font disparaître les facteurs correspondant à $\pi$ et à son inverse dans l’image.

### Q3.2

> [!INDICATION]
> Dans la somme qui définit le produit, isolez le terme de la permutation identité pour traiter la positivité stricte.

> [!INDICATION]
> Appliquez la même permutation aux deux vecteurs et essayez un changement d’indice dans la somme. Étudiez ensuite le produit scalaire d’un vecteur orthogonal à un sous-espace stable avec un vecteur de ce sous-espace.

#### Solution

La forme $\langle\cdot\mid\cdot\rangle$ est hermitienne et ses termes diagonaux sont des carrés de normes. Le terme correspondant à $e$ garantit que $\langle u\mid u\rangle\ge (u\mid u)>0$ pour $u\ne 0$. **C’est donc un produit scalaire hermitien.**

Pour tout $\tau\in\mathfrak S_n$, la multiplicativité de $\Psi$ donne

$$
\langle\Psi(\tau)u\mid\Psi(\tau)v\rangle=\sum_{\sigma\in\mathfrak S_n}(\Psi(\sigma\tau)u\mid\Psi(\sigma\tau)v).
$$

Le changement d’indice $\omega=\sigma\tau$ montre que cette somme est $\langle u\mid v\rangle$. Si $F$ est un sous-espace stable et $v\in F^\perp$, alors, pour tout $w\in F$,

$$
\langle\Psi(\tau)v\mid w\rangle=\langle v\mid\Psi(\tau^{-1})w\rangle.
$$

Le membre de droite est nul, car $\Psi(\tau^{-1})w\in F$. L’orthogonal $F^\perp$ est donc stable également. Si la représentation est réductible, on choisit un $F$ stable, propre et non nul. Les restrictions aux deux facteurs de $E=F\oplus F^\perp$ sont de dimension strictement inférieure à celle de $E$. Par récurrence sur la dimension, **$E$ est somme directe de sous-espaces stables portant chacun une représentation irréductible**.

> [!METHODE]
> Moyenner une forme sur un groupe fini donne une forme invariante parce que multiplier par un élément du groupe permute les termes de la somme. Le facteur de normalisation est facultatif. L’invariance garantit ensuite que les actions sont des isométries pour ce produit scalaire.

### Q3.3

> [!INDICATION]
> Écrivez l’action de $S(\sigma)$ sur chaque vecteur de la base canonique pour suivre la somme des coordonnées.

> [!INDICATION]
> Soustrayez de $x$ le résultat de l’échange de deux coordonnées différentes. Puis demandez-vous si un sous-espace stable de $H$ pourrait ne contenir que des vecteurs à coordonnées toutes égales.

#### Solution

Comme $S(\sigma)e_j=e_{\sigma(j)}$ dans la base canonique, $S(\sigma)$ réordonne les coordonnées et en préserve la somme. **L’hyperplan $H$ est stable et $S$ est réductible**, puisque $H$ est propre et non nul pour $n\ge 2$.

Pour $x\in H$, soit $W$ l’espace engendré par les $S(\sigma)x$. Il est stable et inclus dans $H$. Si $x_i\ne x_j$ pour une paire d’indices, le calcul

$$
x-S((i,j))x=(x_i-x_j)(e_i-e_j)
$$

montre que $W$ contient $e_i-e_j$. En permutant les indices, $W$ contient tous les $e_p-e_q$, qui engendrent $H$. Ainsi **l’orbite de $x$ engendre $H$** en particulier lorsque toutes ses coordonnées sont distinctes.

Tout $x\in H$ non nul possède deux coordonnées différentes, car un vecteur constant de somme nulle est nul. Un sous-espace stable non nul de $H$ contient donc un tel $x$, puis toute son orbite et par suite $H$. **La représentation $S_H$ est irréductible.**

La famille $(e_1-e_n,\ldots,e_{n-1}-e_n)$ est libre, car les $n-1$ premières coordonnées d’une combinaison linéaire sont précisément ses coefficients. Tout vecteur de somme nulle est la combinaison dont les coefficients sont ses $n-1$ premières coordonnées. C’est une base de $H$, utilisée dans la question suivante pour $n=3$.

### Q3.4

> [!INDICATION]
> En dimension deux, choisissez une base de différences de vecteurs canoniques. Calculez l’image de chacune de ces différences pour former les colonnes.

> [!INDICATION]
> Pour une forme comportant une seule case au-dessus de la ligne du bas, quel choix de numéro détermine tout le reste ?

> [!INDICATION]
> Pour les petites tailles, retirez la case portant le plus grand numéro et réutilisez les comptages de la taille précédente.

#### Solution

La forme $(3)$ et la forme $(1,1,1)$ ont chacune un seul tableau. La troisième forme de taille trois est $(2,1)$, qui en compte deux. Pour $(2,1)$, la case du dessus porte au choix $2$ ou $3$, ce qui fixe le remplissage. D’après la paramétrisation admise et Q3.1–Q3.3, les trois représentations irréductibles de $\mathfrak S_3$ sont, **à isomorphisme près, la triviale, la signature et $S_H$**.

Dans la base $(e_1-e_3,e_2-e_3)$ de $H$, notons $M_\sigma$ la matrice de $S_H(\sigma)$. Les colonnes se déduisent de $S(\sigma)(e_j-e_3)=e_{\sigma(j)}-e_{\sigma(3)}$.

$$
M_e=\begin{pmatrix}1&0\\0&1\end{pmatrix}
$$

$$
M_{(12)}=\begin{pmatrix}0&1\\1&0\end{pmatrix}
$$

$$
M_{(13)}=\begin{pmatrix}-1&-1\\0&1\end{pmatrix}
$$

$$
M_{(23)}=\begin{pmatrix}1&0\\-1&-1\end{pmatrix}
$$

$$
M_{(123)}=\begin{pmatrix}-1&-1\\1&0\end{pmatrix}
$$

$$
M_{(132)}=\begin{pmatrix}0&1\\-1&-1\end{pmatrix}
$$

Pour tout $n\ge 2$, **la partition $(n-1,1)$ convient**. La première case du bas contient $1$. L’unique case de la deuxième ligne peut recevoir n’importe lequel des nombres de $2$ à $n$. Les autres nombres sont alors disposés dans l’ordre croissant sur la ligne du bas.

Pour dénombrer les tableaux d’une forme donnée, on retire la case du plus grand numéro. Elle doit être un coin supprimable, c’est-à-dire une case sans voisin à droite ni au-dessus. Réciproquement, on peut remettre le plus grand numéro dans tout coin ainsi retiré. Le nombre $d_\lambda$ est donc la somme des nombres de tableaux des formes obtenues par suppression d’un coin. À partir des formes de taille $3$, puis de taille $4$, on obtient les valeurs suivantes.

| Taille | Forme $\lambda$ | $d_\lambda$ par suppression d’un coin |
| --- | --- | --- |
| 4 | $(4)$ | $1$ |
| 4 | $(3,1)$ | $1+2=3$ |
| 4 | $(2,2)$ | $2$ |
| 4 | $(2,1,1)$ | $2+1=3$ |
| 4 | $(1,1,1,1)$ | $1$ |
| 5 | $(5)$ | $1$ |
| 5 | $(4,1)$ | $1+3=4$ |
| 5 | $(3,2)$ | $3+2=5$ |
| 5 | $(3,1,1)$ | $3+3=6$ |
| 5 | $(2,2,1)$ | $2+3=5$ |
| 5 | $(2,1,1,1)$ | $3+1=4$ |
| 5 | $(1,1,1,1,1)$ | $1$ |

**À isomorphisme près, $\mathfrak S_4$ a cinq représentations irréductibles, de dimensions $1,1,2,3,3$, et $\mathfrak S_5$ en a sept, de dimensions $1,1,4,4,5,5,6$.**

Le cycle $(123)$ envoie 1 sur 2, 2 sur 3 et 3 sur 1. Notons $b_1$ et $b_2$ les deux vecteurs de la base choisie. L’image de $b_1$ est $-b_1+b_2$. Celle de $b_2$ est $-b_1$. Cela explique les signes et l’ordre des deux colonnes de $M_{(123)}$. Pour contrôler le tableau de dénombrement, la forme $(3,2)$ donne les formes $(2,2)$ et $(3,1)$ par retrait d’un coin. La forme $(2,2)$ donne seulement $(2,1)$, car la suppression de la case de droite sur la ligne du bas briserait la forme de Ferrers.

> [!METHODE]
> La somme des carrés de Q2.5 offre une vérification d’ensemble du calcul des dimensions. Les listes de tailles $4$ et $5$ doivent donner respectivement $24$ et $120$. Le calcul par retrait des coins justifie les multiplicités.

## Bilan

- **Permutations.** Repérez ce que préserve une opération élémentaire. Un déplacement laisse intact l’ordre des autres cartes, et un échange adjacent ne change que l’ordre relatif de la paire échangée. Ces observations fournissent une borne de coût. Une construction explicite permet ensuite de prouver qu’elle est atteinte.
- **Algorithmes.** Distinguez l’invariant qui prouve une valeur optimale et les informations qui permettent de retrouver un objet optimal. Le nombre de colonnes donne la longueur, tandis que les indices mémorisés reconstruisent une sous-suite.
- **Tableaux de Young.** Entraînez-vous à faire dans les deux sens une insertion qui traverse plusieurs lignes. Relisez le rôle du plus grand numéro aussi bien dans la reconstruction d’une permutation que dans le comptage des tableaux d’une forme fixée.
- **Représentations.** Retenez deux arguments transposables. La somme sur le groupe donne un produit scalaire invariant pour un groupe fini. La différence entre un vecteur et son image par une transposition produit ici une différence de vecteurs de base, ce qui suffit à étudier l’irréductibilité.
