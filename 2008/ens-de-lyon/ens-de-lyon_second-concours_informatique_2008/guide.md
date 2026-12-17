# ENS de Lyon Second concours — Informatique 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

« Quelques problèmes d’ordonnancement » est une épreuve de trois heures sans calculatrice. Elle comprend seize questions en quatre parties. Les algorithmes peuvent être rédigés en pseudo-code.

1. **Ateliers de fabrication (Q1.1 à Q1.6).** On évalue une suite de choix d’ateliers, puis on optimise cette suite par programmation dynamique et on reconstruit un chemin optimal.
2. **Théorie des matroïdes (Q2.1 à Q2.3).** On utilise l’hérédité et l’échange pour justifier une sélection gloutonne par poids décroissant.
3. **Retards et pénalités (Q3.1 à Q3.5).** On caractérise les ensembles de tâches que l’on peut accomplir à temps. La preuve de la propriété d’échange permet de réutiliser le résultat glouton.
4. **Gestion de projet (Q4.1 et Q4.2).** On construit un ordre qui respecte les dépendances, puis on calcule les dates au plus tôt quand les tâches peuvent se dérouler en parallèle.

Les calculs de Q1.1 à Q1.3 et la trace de Q3.2 permettent d’avancer rapidement. Garder du temps pour Q2.3 et Q3.4, qui demandent de construire un argument d’échange. La partie 4 peut être traitée indépendamment. Pour travailler avec ce guide, essayer chaque question, ouvrir une indication en cas de blocage, puis reprendre le raisonnement avant de lire la solution.

## Partie 1 — Ateliers de fabrication

En programmation dynamique, un état doit conserver les informations dont dépend le coût des décisions futures. Ici, le coût du prochain transfert dépend du dernier atelier utilisé. On pose $c_{i,i}=0$ pour traduire l’absence de transfert lorsqu’on reste dans $A_i$.

### Q1.1

> [!INDICATION]
> Repérer les deux événements qui consomment du temps au fil du chemin. Examiner comment le premier traitement commence.

#### Solution

Pour chaque tâche $T_k$, on ajoute le temps de traitement dans l’atelier indiqué par $f(k)$. À partir de la deuxième tâche, on ajoute aussi le coût du déplacement de l’atelier de $T_{k-1}$ vers celui de $T_k$. Les matériaux sont disponibles dans tous les ateliers et le temps de transfert sur place est nul.

```text
fonction temps_total(f)
    temps ← 0
    pour k de 1 à n faire
        temps ← temps + t[k, f(k)]
        si k > 1 alors
            temps ← temps + c[f(k-1), f(k)]
    retourner temps
```

Après l’itération $k$, l’accumulateur compte exactement les traitements des $k$ premières tâches et les transferts entre ces tâches. Après la boucle, il contient donc **le temps total du chemin prescrit**. La boucle prend $\Theta(n)$ opérations pour $n\ge1$, avec un espace auxiliaire constant.

### Q1.2

> [!INDICATION]
> Énumérer les suites de trois choix, puis compter les changements d’atelier entre deux positions voisines de chaque suite.

#### Solution

Pour $(1,2,2)$, on effectue trois traitements et le seul transfert va de $A_1$ à $A_2$ entre $T_1$ et $T_2$. Le calcul est

$$t_{1,1}+c_{1,2}+t_{2,2}+t_{3,2}=2+2+2+2$$

Les trois positions ont chacune deux choix, ce qui donne le tableau exhaustif suivant.

| Chemin | Temps |
| --- | ---: |
| $(1,1,1)$ | 10 |
| $(1,1,2)$ | 9 |
| $(1,2,1)$ | 13 |
| $(1,2,2)$ | 8 |
| $(2,1,1)$ | 16 |
| $(2,1,2)$ | 15 |
| $(2,2,1)$ | 15 |
| $(2,2,2)$ | 10 |

**L’unique chemin de temps minimal est $(1,2,2)$. Il coûte 8 unités de temps.**

> [!METHODE]
> Une énumération exhaustive accompagnée du calcul des coûts certifie l’optimalité dans un petit exemple. Ici, elle permet aussi de vérifier la récurrence que l’on construira à la Q1.4.

### Q1.3

> [!INDICATION]
> Compter les choix à chaque position de la suite, puis utiliser la règle du produit.

#### Solution

Le chemin est un $n$-uplet d’indices d’ateliers. À chacune de ses positions, on peut choisir n’importe lequel des $p$ indices, quels que soient les choix précédents. Les coûts de transport modifient les temps des chemins. Tous les choix restent possibles. Le nombre de chemins est

$$\boxed{p^n}$$

Pour un nombre fixé d’ateliers supérieur à un, ce total croît exponentiellement avec le nombre de tâches.

### Q1.4

> [!INDICATION]
> Dans une solution qui se termine en $A_i$, fixer l’atelier de l’avant-dernière tâche.

> [!INDICATION]
> Avec ces deux ateliers fixés, demander ce qui changerait si l’on remplaçait le début du chemin par un meilleur début qui s’achève au même endroit.

#### Solution

La première tâche peut démarrer en $A_i$ avec les matériaux sur place. L’initialisation est donc

$$t_{\min}[1,i]=t_{1,i}$$

Pour $k\ge2$, fixons $j$ comme atelier de $T_{k-1}$. Tout chemin de ce type paie au moins $t_{\min}[k-1,j]$ pour le préfixe. Les deux contributions restantes sont le transfert de $A_j$ à $A_i$ et le traitement de $T_k$ en $A_i$. Cette borne est atteinte en prolongeant un préfixe optimal en $A_j$. On peut alors comparer les $p$ valeurs obtenues, une pour chaque $j$. Il vient

$$\boxed{t_{\min}[k,i]=t_{k,i}+\min_j\bigl(t_{\min}[k-1,j]+c_{j,i}\bigr)}$$

> [!PIEGE]
> Le temps minimal du préfixe seul perd l’identité de son dernier atelier. Un préfixe un peu plus coûteux peut laisser la pièce dans un atelier dont le transfert vers $A_i$ est plus rapide.

### Q1.5

> [!INDICATION]
> Remplir les états selon le nombre de tâches traitées. Compter le nombre de candidats examinés pour calculer un état.

#### Solution

On part des coûts de la première tâche dans chacun des ateliers. Pour chaque tâche suivante, `precedent` contient la ligne complète de la tâche précédente, et on écrit tous les nouveaux coûts dans `courant`. Ces deux tableaux ont chacun $p$ cases.

```text
fonction temps_minimal()
    si n = 0 alors retourner 0
    pour i de 1 à p faire
        precedent[i] ← t[1, i]
    pour k de 2 à n faire
        pour i de 1 à p faire
            meilleur ← +∞
            pour j de 1 à p faire
                meilleur ← min(meilleur, precedent[j] + c[j, i])
            courant[i] ← t[k, i] + meilleur
        échanger les tableaux precedent et courant
    retourner le minimum de precedent
```

Avant la passe de rang $k$, la valeur de `precedent[j]` est $t_{\min}[k-1,j]$. La récurrence de Q1.4 rend cet invariant vrai pour la passe suivante, une fois les tableaux échangés. Le résultat est le minimum sur les ateliers possibles pour la dernière tâche.

L’initialisation et le minimum final coûtent chacun $\Theta(p)$. Chacune des $n-1$ autres lignes demande $p$ calculs de minimum sur $p$ candidats. Pour $n\ge1$, le temps est donc **$\Theta(p+(n-1)p^2)$** et l’espace auxiliaire est **$\Theta(p)$**. En particulier, le temps est en $O(np^2)$.

> [!METHODE]
> Quand chaque ligne d’un tableau de programmation dynamique dépend seulement de la précédente, utiliser deux tableaux et les échanger après la passe. Écrire dans un seul tableau pendant le calcul ferait intervenir des valeurs déjà actualisées.

### Q1.6

> [!INDICATION]
> Pour chaque minimum calculé, conserver la décision qui l’a produit. Repérer à quelle étape l’atelier final devient connu.

#### Solution

À chaque mise à jour stricte de `meilleur` dans la boucle sur $j$, on range $j$ dans `pred[k, i]`. Cet indice est celui d’un atelier de $T_{k-1}$ qui permet d’atteindre $t_{\min}[k,i]$. Le premier candidat de coût minimal peut être conservé en cas d’égalité.

Pour $n\ge1$, on remplace le retour final de Q1.5 par la remontée suivante. Le cas $n=0$ renvoie le temps nul et la liste vide.

```text
i ← un indice réalisant le minimum de la dernière ligne
temps ← precedent[i]
pour k de n à 1 par pas de -1 faire
    chemin[k] ← i
    si k > 1 alors
        i ← pred[k, i]
retourner temps et chemin
```

La case `chemin[k]` reçoit l’atelier choisi pour la tâche $T_k$. Le pointeur lu à cette étape indique quel état précédent permet d’atteindre le coût optimal avec ce dernier atelier. Ainsi, en remontant jusqu’à $k=1$, on obtient **un chemin dont le temps est le minimum final**. Le parcours prend $O(n)$ opérations. L’espace auxiliaire, qui comprend les lignes de coûts et le tableau des prédécesseurs, est en $\Theta(np)$ pour $n\ge1$.

Sur les données de Q1.2, on peut vérifier la remontée avec les valeurs suivantes.

| Dernière tâche du préfixe | Fin en $A_1$ | Fin en $A_2$ |
| --- | ---: | ---: |
| $T_1$ | 2 | 6 |
| $T_2$ | 5 | 6 |
| $T_3$ | 10 | 8 |

Le minimum final est en $A_2$. Pour atteindre cette case, le prédécesseur de la tâche 3 est $A_2$, puis celui de la tâche 2 est $A_1$. En remplissant le tableau de chemin de droite à gauche, on retrouve $(1,2,2)$.

## Partie 2 — Théorie des matroïdes

L’hérédité permet de retirer des éléments d’un indépendant. L’échange permet d’agrandir le plus petit de deux indépendants en empruntant un élément au plus grand. On prend la convention usuelle $\varnothing\in\mathcal{I}$, qui découle de l’hérédité dès que la famille contient un indépendant.

### Q2.1

> [!INDICATION]
> Supposer que deux indépendants maximaux ont des cardinaux différents. Appliquer l’axiome qui compare deux ensembles de tailles différentes.

#### Solution

Soient $A$ et $B$ deux indépendants maximaux. Si $|A|<|B|$, l’axiome d’échange garantit que l’on peut ajouter à $A$ un élément de $B\setminus A$ en conservant l’indépendance. La maximalité de $A$ exclut cette possibilité. Le même raisonnement, en échangeant les rôles des deux ensembles, exclut $|B|<|A|$. **Ils ont donc le même cardinal.**

> [!METHODE]
> « Maximal » qualifie ici l’impossibilité d’agrandir un ensemble. Le « poids maximal » se définit en comparant son poids à celui de tous les indépendants.

### Q2.2

> [!INDICATION]
> Prendre un indépendant optimal $F$ et examiner le cas où il ne contient pas $s_k$.

> [!INDICATION]
> Démarrer de $\{s_k\}$ et essayer de l’agrandir avec des éléments de $F$ jusqu’à la taille de $F$. Comparer les poids des deux éléments qui distinguent les ensembles obtenus.

#### Solution

Prenons $F$ de poids maximal et, en cas d’égalité, de plus grand cardinal possible. Il est non vide. En effet, le singleton $\{s_k\}$ est indépendant et pèse au moins autant que l’ensemble vide. Si $s_k\in F$, la conclusion est immédiate.

Supposons maintenant $s_k\notin F$. On part de l’indépendant $\{s_k\}$. Tant que notre ensemble a moins de $|F|$ éléments, l’échange avec $F$ donne un nouvel élément de $F$ qui préserve l’indépendance. Après $|F|-1$ ajouts, on a un indépendant $F'$ contenant $s_k$ et tous les éléments de $F$ sauf un élément $x$.

Le singleton $\{x\}$ est indépendant puisqu’il est une partie de $F$. Comme les poids sont triés et que $s_k$ est le premier singleton admissible, on a

$$w(s_k)\ge w(x)$$

Le poids de l’ensemble obtenu vaut

$$w(F')=w(F)-w(x)+w(s_k)$$

Il est donc au moins égal au poids maximal de $F$ et vaut nécessairement ce maximum. **L’ensemble $F'$ est un indépendant optimal qui contient $s_k$.**

> [!METHODE]
> L’axiome fournit un ajout quand les cardinaux sont différents. En partant du singleton imposé, on peut s’en servir plusieurs fois pour construire l’échange voulu avec un ensemble de même taille.

### Q2.3

> [!INDICATION]
> Identifier le premier élément accepté, puis reprendre la conclusion de Q2.2 pour ramener l’optimisation aux ensembles qui le contiennent.

> [!INDICATION]
> Sur les éléments encore à parcourir, considérer comme admissibles les ensembles que l’on peut compléter avec ce premier élément. Vérifier les deux axiomes pour cette famille.

#### Solution

On raisonne par récurrence sur le nombre d’éléments. Si aucun singleton n’est indépendant, seul l’ensemble vide est indépendant. En effet, tout indépendant non vide contiendrait un singleton indépendant par hérédité. Le glouton renvoie alors l’optimum vide, y compris lorsque $S$ est vide.

Sinon, notons $s_k$ le premier singleton indépendant dans l’ordre du parcours. L’algorithme rejette tous les éléments précédents et accepte $s_k$. Aucun indépendant ne contient l’un des éléments précédents. Posons $S'=\{s_{k+1},\ldots,s_n\}$ et considérons la famille suivante sur $S'$.

$$\mathcal{I}'=\{X\subseteq S'\mid X\cup\{s_k\}\in\mathcal{I}\}$$

- L’ensemble vide appartient à $\mathcal{I}'$ puisque $\{s_k\}$ est indépendant.
- Si $Y\subseteq X$ et $X\in\mathcal{I}'$, alors $Y\cup\{s_k\}$ est une partie indépendante de $X\cup\{s_k\}$. On a donc $Y\in\mathcal{I}'$.
- Si $X$ et $Y$ appartiennent à $\mathcal{I}'$ avec $|X|<|Y|$, les ensembles augmentés par $\{s_k\}$ gardent cette inégalité de cardinaux. L’échange fournit un élément de $Y\setminus X$ qui peut être ajouté au premier ensemble augmenté. Ceci donne le même échange dans $\mathcal{I}'$.

La famille restante définit donc un matroïde. Après avoir accepté $s_k$, le glouton effectue exactement le test d’indépendance de $\mathcal{I}'$ sur la suite du parcours. Comme $S'$ est strictement plus petit que $S$, l’hypothèse de récurrence donne un ensemble optimal dans $\mathcal{I}'$. Ajouter $s_k$ augmente toutes les solutions de cette famille du même poids $w(s_k)$. On obtient donc un optimum parmi les indépendants qui le contiennent. Q2.2 garantit que ce maximum est aussi le maximum sur tous les indépendants. **Le glouton est optimal.**

## Partie 3 — Retards et pénalités

La durée unitaire fait coïncider la date de fin d’une tâche avec sa position quand le planning débute à $0$ et s’exécute sans temps mort. Deux tris interviennent ici. Les dates limites servent à vérifier qu’un ensemble peut être exécuté à l’heure. Les pénalités déterminent la priorité de sélection des tâches.

### Q3.1

> [!INDICATION]
> Conserver l’ordre relatif à l’intérieur de chaque groupe quand on place d’abord les anciennes tâches à l’heure puis les anciennes tâches en retard.

> [!INDICATION]
> Dans le premier groupe, examiner l’effet d’un échange de deux tâches consécutives dont les dates limites sont en inversion.

#### Solution

Séparons les tâches initialement à l’heure des tâches initialement en retard, en conservant l’ordre relatif dans chaque groupe. En plaçant le premier groupe avant le second, une tâche à l’heure ne peut qu’avancer ou garder sa place. Une tâche en retard ne peut que reculer ou garder sa place. Le premier groupe reste donc entièrement à l’heure et le second entièrement en retard.

Il reste à classer le premier groupe par dates limites croissantes. Prenons deux tâches voisines $T_i,T_j$ de ce groupe avec $d_i>d_j$, terminées respectivement aux dates $r$ et $r+1$. Après échange, $T_j$ finit un créneau plus tôt. Sa date de fin initiale $r+1$ respectait déjà la contrainte la plus serrée, celle de $T_j$. La tâche $T_i$, qui occupe maintenant ce créneau, respecte donc sa propre date limite. Les autres dates de fin sont inchangées.

On répète cet échange jusqu’à avoir supprimé toutes les inversions. **L’ordre obtenu est canonique et sa pénalité vaut $P$.**

### Q3.2

> [!INDICATION]
> Lire le sens du tri indiqué dans l’algorithme imprimé. Dans chaque liste d’essai, numéroter les positions à partir de 1 et confronter chacune à la date limite de la tâche qui l’occupe.

#### Solution

Les pénalités croissantes font parcourir les tâches dans l’ordre $(7,6,5,4,3,2,1)$. Dans la liste d’essai $A'$, les tâches sont ordonnées par date limite croissante. En cas d’égalité de dates, on insère la nouvelle tâche après celles qui sont déjà présentes. Les listes contiennent des indices de tâches.

| Tâche examinée | $A$ après l’itération | $B$ après l’itération |
| ---: | --- | --- |
| 7 | `[7]` | `[]` |
| 6 | `[6, 7]` | `[]` |
| 5 | `[5, 6, 7]` | `[]` |
| 4 | `[5, 4, 6, 7]` | `[]` |
| 3 | `[5, 4, 6, 3, 7]` | `[]` |
| 2 | `[5, 4, 6, 3, 7]` | `[2]` |
| 1 | `[5, 4, 6, 3, 7]` | `[2, 1]` |

Après l’ajout de $T_3$, les tâches $T_5,T_4,T_6,T_3$ occupent déjà les quatre places disponibles jusqu’à la date $4$. La tâche $T_7$ peut être placée en cinquième position car sa date limite est $6$. Chacune des deux insertions suivantes demanderait une place supplémentaire avant ou à la date $4$, d’où les deux refus. Dans l’ordre obtenu en exécutant $A$ puis $B$, les deux dernières tâches manquent leur date limite.

**L’algorithme imprimé donne $(5,4,6,3,7,2,1)$ et une pénalité totale de 13.** Elle correspond aux pénalités de $T_2$ et $T_1$.

### Q3.3

> [!INDICATION]
> Pour la nécessité de (b), compter les créneaux disponibles jusqu’à une date $t$.

> [!INDICATION]
> Pour la suffisance, trier par date limite. Si une tâche est en retard, regarder la date limite de cette tâche et compter les tâches qui la précèdent.

#### Solution

On considère d’abord des dates limites entières strictement positives, le domaine usuel du critère (b).

**De (a) à (b).** Les $N_t(A)$ tâches de date limite au plus $t$ doivent toutes tenir dans les $t$ premiers créneaux. L’atelier peut y finir au plus $t$ tâches d’une unité de temps. On obtient, pour chaque $t$ considéré,

$$N_t(A)\le t$$

**De (b) à (c).** Écrivons les tâches par dates limites croissantes. Au rang $r$, la tâche $T_i$ se termine à la date $r$. Si elle est en retard, les $r$ premières tâches ont toutes une date limite au plus $d_i$, avec $d_i<r$. On peut appliquer le test (b) en $t=d_i$, car $d_i$ est un entier entre $1$ et $n$. Ce test contredit

$$N_{d_i}(A)\ge r$$

**De (c) à (a).** L’ordre des dates limites est un témoin qui prouve que toutes les tâches de $A$ peuvent être exécutées à l’heure. **Les trois propriétés sont donc équivalentes dans le domaine indiqué.**

Le test imprimé commence à $t=1$. Par exemple, si l’unique tâche a une date limite $0$, on obtient $N_1(A)=1$ et la tâche ne peut pourtant finir à temps. Les dates non entières posent aussi problème. Avec deux tâches de date limite $1{,}5$, le test aux instants $1$ et $2$ est satisfait, mais la deuxième tâche finit au plus tôt à $2$.

Pour des dates quelconques, on peut utiliser les dates limites effectives

$$e_i=\max\bigl(0,\min(n,\lfloor d_i\rfloor)\bigr)$$

La date de fin est un entier de $1$ à $n$. Pour chaque date de fin possible, la contrainte avec $e_i$ équivaut à celle avec $d_i$. On reprend donc le même critère sur ces dates effectives en incluant $t=0$. Cette vérification élimine toute tâche qui aurait dû finir avant la fin du premier créneau.

### Q3.4

> [!INDICATION]
> L’ajout d’une tâche augmente d’une unité certains compteurs de Q3.3. Chercher à quelles dates un compteur est déjà à la capacité maximale.

> [!INDICATION]
> À la dernière date saturée pour $A$, comparer les nombres de tâches de $A$ et de $B$ dont la date limite est plus éloignée.

#### Solution

L’ajout d’une tâche de date limite $d_i$ laisse inchangés les compteurs aux dates strictement inférieures à $d_i$. À partir de $d_i$, il les augmente d’une unité. Appelons $t_*$ la dernière date entière de $0$ à $n$ où le compteur de $A$ atteint sa capacité. Elle existe puisque $N_0(A)=0$. On a

$$N_{t_*}(A)=t_*$$

L’indépendance de $B$ donne $N_{t_*}(B)\le t_*$. De plus, $B$ possède strictement plus de tâches que $A$. En retranchant les tâches dues au plus tard à $t_*$ dans chaque ensemble, on trouve

$$|B|-N_{t_*}(B)>|A|-N_{t_*}(A)$$

Par conséquent, on peut choisir dans $B\setminus A$ une tâche $T_i$ de date limite strictement supérieure à $t_*$. Elle ne modifie aucun compteur jusqu’à $t_*$. Aux dates ultérieures, il reste au moins une unité de marge pour chaque compteur de $A$, puisque $t_*$ est la dernière date saturée. L’augmentation maximale d’une unité est donc admissible. **Le nouvel ensemble $A\cup\{T_i\}$ est indépendant.**

Le même argument s’applique si l’on travaille avec les dates effectives de Q3.3. Dans ce cas, le critère pour $t=0$ impose $N_0(A)=0$ sur ces dates.

### Q3.5

> [!INDICATION]
> Sur les données de Q3.2, comparer la pénalité produite à celle d’un ordre qui garde à l’heure davantage de tâches coûteuses.

> [!INDICATION]
> Réécrire la pénalité à payer en fonction des pénalités évitées. Identifier les deux axiomes qui permettraient d’appliquer Q2.3 et vérifier l’ordre des poids.

#### Solution

L’ordre issu du tri croissant a une pénalité de $13$. Exécutons les tâches dans l’ordre $(2,4,1,3,7,5,6)$. Les cinq premières arrivent à l’heure et les deux dernières coûtent $p_5+p_6$, soit $5$. Cet ordre est optimal sur l’exemple. En effet, six tâches ont une date limite au plus égale à $4$, donc au moins deux d’entre elles seront en retard. Leurs deux plus faibles pénalités sont $2$ et $3$, d’où une borne inférieure de $5$. **Le résultat demandé est faux avec le tri croissant imprimé.**

Pour la version optimale, **trier $L$ par pénalités décroissantes** et conserver l’insertion dans $A$ par dates limites croissantes. Notons $S$ l’ensemble de toutes les tâches et $\mathcal{I}$ la famille des ensembles que l’on peut exécuter entièrement à l’heure. L’ensemble vide est dans cette famille. L’hérédité vient du fait qu’en supprimant certaines tâches d’un planning, les tâches conservées peuvent terminer au moins aussi tôt. L’échange est précisément Q3.4. Ainsi, $(S,\mathcal{I})$ est un matroïde.

Dans chaque itération, le test sur la liste $A'$ décide l’indépendance de l’ensemble agrandi, d’après Q3.3. En prenant $p_i$ comme poids de $T_i$, l’algorithme corrigé est le glouton de Q2.3. Il produit un indépendant $A$ de poids maximal. La preuve de Q2.3 convient aussi à des poids réels non négatifs.

On exécute ensuite les tâches de $A$ dans l’ordre de la liste, puis celles de $B$. Tout élément rejeté l’a été parce que son union avec l’ensemble accepté à ce moment-là n’était pas indépendante. Comme $A$ a seulement grandi, l’hérédité exclut encore son ajout. Si une tâche de $B$ arrivait à l’heure après $A$, elle formerait avec $A$ un indépendant, ce qui contredirait ce rejet. L’ensemble $A$ est donc exactement l’ensemble des tâches à l’heure. La pénalité à payer est

$$P_{\mathrm{ord}}=\sum_{T_i\in S}p_i-\sum_{T_i\in A}p_i$$

Dans tout autre ordonnancement, l’ensemble des tâches à l’heure est un indépendant et sa somme de poids est au plus celle de $A$. **Le glouton par pénalités décroissantes minimise donc la pénalité.** Sur l’exemple, le tri corrigé construit la liste `[2, 4, 1, 3, 7]` et rejette `[5, 6]` avec la convention d’insertion de Q3.2.

## Partie 4 — Gestion de projet

Un tri topologique place chaque sommet après tous ses prédécesseurs. Le même ordre permet de calculer les dates de début dans un projet parallèle, puisque les dates de fin nécessaires pour traiter une tâche sont déjà connues.

### Q4.1

> [!INDICATION]
> Identifier les tâches que l’on peut exécuter en premier. Après en avoir choisi une, mettre à jour le nombre de prérequis qui restent pour ses successeurs.

> [!INDICATION]
> Si le procédé se bloque, partir d’une tâche non traitée et remonter de prérequis en prérequis.

#### Solution

On représente la dépendance indiquée par $D[i,k]=1$ par l’arc $i\to k$. Le compteur `reste[k]` est initialement la somme de la colonne $k$ de $D$. Il représente le nombre de prédécesseurs encore à traiter. La file contient les indices de tâches prêtes à être exécutées.

```text
file ← file vide
L ← tableau de taille n
r ← 0
pour k de 1 à n faire
    reste[k] ← 0
    pour i de 1 à n faire
        reste[k] ← reste[k] + D[i, k]
    si reste[k] = 0 alors enfiler k
tant que la file est non vide faire
    i ← défiler
    r ← r + 1
    L[r] ← i
    pour k de 1 à n faire
        si D[i, k] = 1 alors
            reste[k] ← reste[k] - 1
            si reste[k] = 0 alors enfiler k
si r < n alors retourner « impossible »
retourner L
```

En inscrivant $i$ dans $L$, on satisfait une dépendance de chacun de ses successeurs. Le décrément rétablit donc le compteur des dépendances restantes et rend éventuellement de nouvelles tâches disponibles. Toute tâche retirée de la file a déjà tous ses prédécesseurs dans le préfixe rempli de $L$. Si le tableau est complet, $L[i]$ donne bien la $i$-ème tâche à traiter.

Si la file se vide trop tôt, chaque tâche restante possède un prédécesseur restant. En remontant ainsi dans le graphe fini, on revisite nécessairement une tâche, ce qui met en évidence un cycle. Un tel cycle impose qu’une tâche précède une suite de tâches qui, à son tour, doit précéder cette tâche. **On peut donc construire un ordre valide exactement quand le graphe est sans cycle.**

L’initialisation lit toute la matrice, puis chaque tâche retirée de la file exige le parcours d’une ligne de $D$. Le temps est en $\Theta(n^2)$ et l’espace supplémentaire en $\Theta(n)$.

### Q4.2

> [!INDICATION]
> Exprimer le début possible d’une tâche en fonction des dates de fin de ses prédécesseurs. Utiliser l’ordre de Q4.1 pour calculer ces dates.

> [!INDICATION]
> Pour prouver l’optimalité, établir une borne inférieure valable pour chaque tâche, puis montrer que toutes ces bornes peuvent être atteintes simultanément.

#### Solution

Si le graphe a un cycle, on signale l’impossibilité comme dans Q4.1. Sinon, on calcule l’ordre topologique $L$. Notons $\operatorname{Pred}(k)$ l’ensemble des prédécesseurs de $k$ indiqués dans la matrice. Une tâche sans prédécesseur peut démarrer à $0$. Une autre tâche attend la fin de son dernier prédécesseur à terminer. On obtient ainsi, dans l’ordre $L$,

$$\boxed{D_{\min}[k]=\max\bigl(\{0\}\cup\{D_{\min}[i]+t_i\mid i\in\operatorname{Pred}(k)\}\bigr)}$$

```text
L ← ordre calculé en Q4.1
si L est impossible alors retourner « impossible »
duree ← 0
pour chaque k de L dans l’ordre de la liste faire
    D_min[k] ← 0
    pour i de 1 à n faire
        si D[i, k] = 1 alors
            D_min[k] ← max(D_min[k], D_min[i] + t[i])
    duree ← max(duree, D_min[k] + t[k])
retourner D_min et duree
```

Dans tout ordonnancement, une tâche débute après la fin de chacun de ses prédécesseurs. Par récurrence dans $L$, si les dates calculées minorent les débuts des prédécesseurs, le maximum de leurs fins calculées minore le début de $T_k$. Pour une tâche sans prédécesseur, la borne est $0$.

Pour atteindre toutes ces bornes, on affecte une personne distincte à chaque tâche et on la fait démarrer à la date calculée. Cette affectation respecte toutes les contraintes dans la matrice et autorise les exécutions simultanées. **Le temps minimal de traitement de toutes les tâches est le maximum de leurs dates de fin**,

$$\boxed{C_{\min}=\max\bigl(\{0\}\cup\{D_{\min}[k]+t_k\mid k\in\{1,\ldots,n\}\}\bigr)}$$

La seconde passe et le tri topologique prennent ensemble $\Theta(n^2)$ opérations pour la représentation matricielle. Les tableaux des dates, des compteurs et de l’ordre ont chacun une taille linéaire.

> [!METHODE]
> Le chemin critique est un chemin de dépendances de durée totale maximale. À chaque tâche, on prolonge la chaîne qui termine le plus tard parmi ses prédécesseurs. Deux prédécesseurs dont les fins sont aux dates $3$ et $5$ permettent de commencer à $5$. Leur travail peut se chevaucher.

## Bilan

- **Programmer par préfixes.** Définir un état avec la dernière décision dont dépendent les coûts futurs, écrire l’initialisation, puis justifier qu’un préfixe optimal se prolonge. Pour reconstruire une solution, mémoriser les indices réalisant les minima.
- **Justifier un glouton.** Prouver qu’un premier choix peut appartenir à un optimum et que, ce choix fixé, le problème restant conserve les axiomes. Dans l’application aux retards, partir de la dernière date saturée pour établir l’échange.
- **Calculer des dates sous contraintes.** Orienter les arcs du prérequis vers la tâche. Détecter les cycles avant de propager les dates et prendre le maximum des fins des prédécesseurs.

Pour s’entraîner sur un autre énoncé, les exercices les plus directement transposables sont la reconstruction de Q1.6, la preuve par échanges de Q3.1 et les deux parcours de graphes de Q4.1 et Q4.2. Revoir le dénombrement par produit, les invariants de boucle et le rôle de l’hérédité si ces preuves restent difficiles à reconstruire.
