# ENS de Lyon Second concours — Informatique 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve « Quelques problèmes d’ordonnancement » dure trois heures, sans calculatrice. Ses seize questions portent sur la répartition des tâches entre ateliers, les matroïdes, la minimisation des pénalités de retard et la gestion des dépendances d’un projet. Le pseudo-code est autorisé par l’énoncé.

## Partie 1 — Ateliers de fabrication

On pose $c_{i,i}=0$ pour tout atelier $A_i$.

### Q1.1

#### Solution

On cumule **le temps de chaque traitement et celui de chaque transfert entre deux tâches consécutives**. Les matériaux se trouvent déjà à l’atelier de départ.

```text
fonction temps_total(f)
    temps ← 0
    pour k de 1 à n faire
        temps ← temps + t[k, f(k)]
        si k > 1 alors
            temps ← temps + c[f(k-1), f(k)]
    retourner temps
```

Avec un accès direct aux données, le calcul prend $\Theta(n)$ opérations pour $n\ge 1$.

### Q1.2

#### Solution

Le chemin $(1,2,2)$ coûte $t_{1,1}+c_{1,2}+t_{2,2}+t_{3,2}$. En appliquant le même calcul à chaque chemin, on obtient les temps suivants.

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

**Le chemin optimal est $(1,2,2)$ et prend 8 unités de temps.**

### Q1.3

#### Solution

Pour chacune des $n$ tâches, le chemin indique l’un des $p$ ateliers. Ces choix se combinent librement. Le nombre de chemins vaut donc

$$\boxed{p^n}$$

### Q1.4

#### Solution

Il n’y a aucun transfert avant la première tâche. Pour tout $i$,

$$t_{\min}[1,i]=t_{1,i}$$

Pour $k\ge 2$, si $T_{k-1}$ est exécutée en $A_j$, le meilleur temps de traitement des $k-1$ premières tâches sous cette condition est $t_{\min}[k-1,j]$. Il faut ensuite payer le transfert vers $A_i$ et y effectuer $T_k$. Pour chaque $j$, ce temps est réalisable en prolongeant un chemin optimal du préfixe par le choix de $A_i$. D’où, en prenant le minimum sur les $p$ ateliers,

$$\boxed{t_{\min}[k,i]=t_{k,i}+\min_j\bigl(t_{\min}[k-1,j]+c_{j,i}\bigr)}$$

### Q1.5

#### Solution

On calcule les lignes de $t_{\min}$ par ordre croissant de $k$. Deux tableaux distincts de longueur $p$ suffisent, puisque chaque ligne dépend seulement de la précédente.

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

La récurrence garantit qu’après chaque échange, `precedent` contient la ligne qui vient d’être calculée. Le **minimum de la dernière ligne** donne le temps optimal puisque l’atelier final est libre. Pour $n\ge 1$, le temps est en $\Theta\bigl(p+(n-1)p^2\bigr)$ et l’espace auxiliaire en $\Theta(p)$.

### Q1.6

#### Solution

Pour $k\ge 2$, on mémorise dans `pred[k, i]` un indice $j$ réalisant le minimum utilisé pour calculer $t_{\min}[k,i]$. Dans la boucle sur $j$ de Q1.5, on affecte cet indice à `pred[k, i]` chaque fois que `meilleur` diminue strictement.

Le cas $n=0$ renvoie le temps nul et la liste vide. Pour $n\ge 1$, on remplace le retour final par les instructions suivantes.

```text
i ← un indice réalisant le minimum de la dernière ligne
temps ← precedent[i]
pour k de n à 1 par pas de -1 faire
    chemin[k] ← i
    si k > 1 alors
        i ← pred[k, i]
retourner temps et chemin
```

Chaque prédécesseur mémorisé permet de réaliser le temps optimal du préfixe correspondant. En les suivant jusqu’à la première tâche, on reconstruit donc **un chemin optimal dans l’ordre chronologique**. Le parcours ajoute $O(n)$ opérations et la mémorisation porte l’espace auxiliaire à $\Theta(np)$ pour $n\ge 1$.

## Partie 2 — Théorie des matroïdes

On utilise la convention usuelle $\varnothing\in\mathcal{I}$. Elle découle de l’hérédité dès que $\mathcal{I}$ est non vide.

### Q2.1

#### Solution

Si deux indépendants maximaux $A$ et $B$ vérifiaient $|A|<|B|$, l’axiome d’échange fournirait un élément $x\in B\setminus A$ tel que $A\cup\{x\}$ soit indépendant. Cela contredirait la maximalité de $A$. En échangeant les rôles de $A$ et $B$, on exclut l’inégalité inverse. **Tous les indépendants maximaux ont le même cardinal.**

### Q2.2

#### Solution

Soit $F$ un indépendant de poids maximal, choisi de cardinal maximal parmi ceux de ce poids. Comme $\{s_k\}$ est indépendant et de poids non négatif, $F$ est non vide. Si $s_k\in F$, il convient.

Sinon, on part de $\{s_k\}$ et, tant que l’indépendant courant a moins d’éléments que $F$, on lui ajoute un élément de $F$ donné par l’axiome d’échange. On obtient un indépendant $F'$ de même cardinal que $F$, formé de $s_k$ et de tous les éléments de $F$ sauf un, noté $x$. Le singleton $\{x\}$ est indépendant par hérédité. Ainsi, le choix de $k$ et l’ordre des poids donnent $w(s_k)\ge w(x)$. Or

$$w(F')=w(F)-w(x)+w(s_k)$$

Le poids de $F'$ est donc au moins celui de $F$. Par optimalité de $F$, **$F'$ est de poids maximal et contient $s_k$.**

### Q2.3

#### Solution

Raisonnons par récurrence sur $|S|$. En l’absence de singleton indépendant, l’hérédité implique que seul l’ensemble vide est indépendant. L’algorithme le renvoie, ce qui couvre en particulier le cas $S=\varnothing$.

Sinon, le premier élément accepté est $s_k$, d’indice minimal parmi les singletons indépendants. Aucun indépendant ne contient un élément d’indice inférieur à $k$, par hérédité. Posons $S'=\{s_{k+1},\ldots,s_n\}$ et définissons la famille

$$\mathcal{I}'=\{X\subseteq S'\mid X\cup\{s_k\}\in\mathcal{I}\}$$

Elle contient l’ensemble vide. Si $Y\subseteq X$ pour un $X$ de cette famille, alors $Y\cup\{s_k\}$ est une partie de l’indépendant $X\cup\{s_k\}$. Ainsi $Y$ appartient aussi à $\mathcal{I}'$.

Pour $X,Y\in\mathcal{I}'$ avec $|X|<|Y|$, l’échange entre $X\cup\{s_k\}$ et $Y\cup\{s_k\}$ donne un élément de $Y\setminus X$ que l’on peut ajouter à $X$ en restant dans $\mathcal{I}'$. Ainsi $(S',\mathcal{I}')$ est un matroïde.

Après l’ajout de $s_k$, le glouton effectue exactement le parcours glouton de ce matroïde sur $S'$. Par récurrence, il renvoie sur $S'$ un indépendant de poids maximal dans $\mathcal{I}'$. Le poids $w(s_k)$ étant fixé, son union avec $\{s_k\}$ maximise le poids parmi les indépendants qui contiennent $s_k$. D’après Q2.2, il existe un optimum global de cette forme. **Le glouton renvoie donc un indépendant de poids maximal.**

## Partie 3 — Retards et pénalités

On exécute les tâches consécutivement à partir de la date $0$. Une tâche placée en position $r$ se termine à la date $r$.

### Q3.1

#### Solution

On place d’abord les tâches initialement à l’heure, dans leur ordre relatif, puis les tâches initialement en retard, dans leur ordre relatif. Les premières ne sont pas retardées et les secondes ne sont pas avancées. Le statut et la pénalité de chaque tâche sont donc conservés.

On trie ensuite les tâches à l’heure par dates limites croissantes, par échanges de voisins en inversion. Si deux tâches $T_i$ et $T_j$ terminent aux dates $r$ et $r+1$ et que $d_i>d_j$, l’échange avance $T_j$. La nouvelle date de fin de $T_i$ vaut $r+1$ et vérifie $r+1\le d_j<d_i$. Les deux tâches restent à l’heure. Le bloc des tâches en retard est inchangé. **On obtient un ordre canonique de pénalité $P$.**

### Q3.2

#### Solution

Le tri par pénalités croissantes de l’algorithme imprimé donne l’ordre de parcours $(7,6,5,4,3,2,1)$. Lors d’une insertion dans $A$, on place la nouvelle tâche après les tâches de même date limite. Les listes ci-dessous contiennent les indices des tâches.

| Tâche examinée | $A$ après l’itération | $B$ après l’itération |
| ---: | --- | --- |
| 7 | `[7]` | `[]` |
| 6 | `[6, 7]` | `[]` |
| 5 | `[5, 6, 7]` | `[]` |
| 4 | `[5, 4, 6, 7]` | `[]` |
| 3 | `[5, 4, 6, 3, 7]` | `[]` |
| 2 | `[5, 4, 6, 3, 7]` | `[2]` |
| 1 | `[5, 4, 6, 3, 7]` | `[2, 1]` |

En essayant d’insérer $T_2$ puis, séparément, $T_1$, on obtiendrait à chaque fois cinq tâches de date limite au plus $4$. Il n’y a que quatre places disponibles jusqu’à cette date. L’ordre final **$(5,4,6,3,7,2,1)$ a une pénalité de 13**, égale à $p_2+p_1$.

### Q3.3

#### Solution

Le critère imprimé en (b) s’entend pour des dates limites entières strictement positives.

- **(a) implique (b).** Dans un ordre réalisant (a), les $N_t(A)$ tâches de date limite au plus $t$ doivent toutes être terminées au plus tard à cette date. Elles occupent $N_t(A)$ unités de temps, d’où $N_t(A)\le t$.
- **(b) implique (c).** On exécute les tâches de $A$ dans l’ordre croissant de leurs dates limites. Si la tâche $T_i$ en position $r$ finissait en retard, on aurait $d_i<r$. Les $r$ premières tâches ont toutes une date limite au plus $d_i$. Donc $N_{d_i}(A)\ge r>d_i$, en contradiction avec (b) pour $t=d_i$, qui est compris entre $1$ et $n$.
- **(c) implique (a).** L’exécution dans l’ordre croissant des dates limites fournit l’ordre où toutes les tâches de $A$ sont à l’heure.

**Les trois propriétés sont équivalentes sous cette convention.** Pour des dates réelles quelconques, une tâche de date limite $0$ suffit à faire échouer le critère imprimé pour $n=1$. Le critère général s’obtient en utilisant les dates effectives $e_i=\max(0,\min(n,\lfloor d_i\rfloor))$ et en incluant le test à $t=0$. Pour toute position possible, $r\le e_i$ équivaut à $r\le d_i$.

### Q3.4

#### Solution

On prolonge le comptage à la date $0$. Soit $t_*$ le plus grand entier de $0$ à $n$ tel que $N_{t_*}(A)=t_*$. Il existe car $N_0(A)=0$. Par indépendance de $B$, on a $N_{t_*}(B)\le t_*$. Comme $B$ contient strictement plus de tâches que $A$, on en déduit

$$|B|-N_{t_*}(B)>|A|-N_{t_*}(A)$$

Il existe donc une tâche $T_i\in B\setminus A$ dont la date limite est strictement supérieure à $t_*$. En l’ajoutant à $A$, les compteurs jusqu’à $t_*$ restent inchangés. Pour tout $t>t_*$ jusqu’à $n$, on avait $N_t(A)\le t-1$ par choix de $t_*$. L’ajout d’une tâche augmente chaque compteur d’au plus une unité. Le critère de Q3.3 reste donc satisfait. **$A\cup\{T_i\}$ est indépendant.**

La preuve s’applique aussi aux dates effectives de Q3.3. Le compteur à $0$ est nul sur les ensembles indépendants.

### Q3.5

#### Solution

Avec le tri croissant, la Q3.2 donne une pénalité de $13$. L’ordre $(2,4,1,3,7,5,6)$ ne laisse en retard que $T_5$ et $T_6$, pour une pénalité de $5$. Celle-ci est minimale sur l’exemple car, parmi les six tâches de date limite au plus $4$, au moins deux seront en retard. Les deux plus faibles pénalités de ces six tâches sont $2$ et $3$. **L’algorithme imprimé peut donc être sous-optimal.**

Pour obtenir l’optimalité, **on trie les tâches par pénalités décroissantes**. Les ensembles de tâches indépendants forment un matroïde. L’ensemble vide est indépendant, tout sous-ensemble d’un indépendant est indépendant, et Q3.4 établit l’échange. D’après Q3.3, le test sur $A'$ est un test d’indépendance. Avec le tri décroissant, Q2.3 garantit donc que $A$ maximise la somme des pénalités des tâches qu’il contient. La preuve vaut pour tous les poids non négatifs.

On exécute $A$ dans l’ordre croissant des dates limites, puis les tâches de $B$. Tout élément rejeté demeure impossible à ajouter à l’ensemble final $A$, par hérédité. Une tâche de $B$ qui finirait à l’heure donnerait, avec toutes les tâches de $A$, un indépendant, ce qui contredirait son rejet. En notant $S$ l’ensemble de toutes les tâches, la pénalité de l’ordre construit est donc

$$P_{\mathrm{ord}}=\sum_{T_i\in S}p_i-\sum_{T_i\in A}p_i$$

Les tâches à l’heure de tout autre ordre forment un indépendant. Leur somme de pénalités évitées ne peut dépasser celle de $A$. **L’ordre construit par l’algorithme corrigé minimise la pénalité totale.**

## Partie 4 — Gestion de projet

### Q4.1

#### Solution

On considère l’arc $i\to k$ lorsque $D[i,k]=1$. On initialise chaque compteur `reste[k]` au nombre de prédécesseurs de $k$ et on place dans une file les tâches dont le compteur est nul.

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

Au début de chaque itération, `reste[k]` compte les prédécesseurs de $k$ encore absents du préfixe rempli de $L$. Toute tâche ajoutée respecte donc ses dépendances, et $L[i]$ est l’indice de la $i$-ème tâche traitée. Si l’algorithme se bloque avant d’avoir inscrit toutes les tâches, chacune des tâches restantes a un prédécesseur restant. En remontant ces prédécesseurs, on rencontre un cycle. Réciproquement, un cycle ne peut être respecté par aucun ordre linéaire. **Un ordre existe exactement lorsque le graphe des dépendances est sans cycle.** Avec la matrice $D$, le temps de calcul est en $\Theta(n^2)$ et l’espace auxiliaire en $\Theta(n)$.

### Q4.2

#### Solution

On calcule d’abord l’ordre $L$ de Q4.1 ou on signale l’impossibilité en cas de cycle. Notons $\operatorname{Pred}(k)$ l’ensemble des prédécesseurs de $k$ indiqués par $D$. Une tâche attend que tous ses prédécesseurs soient terminés. Dans l’ordre $L$, la date au plus tôt est donnée par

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

Par récurrence dans l’ordre $L$, ces dates minorent les dates de début de tout ordonnancement. On peut les réaliser simultanément en affectant une personne distincte à chaque tâche et en la faisant commencer à la date calculée. Toutes les dépendances sont alors respectées. **Le temps minimal du projet est la dernière date de fin**,

$$\boxed{C_{\min}=\max\bigl(\{0\}\cup\{D_{\min}[k]+t_k\mid k\in\{1,\ldots,n\}\}\bigr)}$$

L’ensemble du calcul avec la matrice $D$ est en $\Theta(n^2)$ pour $n\ge 1$.

## Bilan

La programmation dynamique calcule le coût minimal d’un passage entre ateliers et reconstitue un chemin qui le réalise. Pour les retards, le critère de capacité fournit la propriété d’échange qui justifie le glouton par pénalités décroissantes. Dans un projet sans cycle, un tri topologique permet de calculer les dates au plus tôt et la durée minimale.
