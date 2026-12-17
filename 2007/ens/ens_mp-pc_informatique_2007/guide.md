# ENS MP-PC — Informatique 2007 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures, sans calculatrice, s'intitule **Graphes et jeux à deux joueurs**. Elle est commune aux ENS de Paris, Lyon et Cachan pour la filière MP (groupes MPI et I), et aux ENS de Paris et Lyon pour la filière PC (groupe I). Le pseudo-code est libre. On conserve ici les tableaux indicés à partir de 1 et la notation de l'infini prescrits par le sujet.

- **1 — Chemins optimaux.** On justifie l'existence de chemins de poids minimal, puis on compare deux méthodes de programmation dynamique. Il faut savoir exploiter des cycles de poids nul ou positif et reconnaître ce que change la présence d'un cycle négatif.
- **2 — Jeux sur une arène.** On passe d'une visite à une cible à des visites répétées, puis à une condition portant sur les couleurs récurrentes. Les preuves alternent calculs d'ensembles et construction de stratégies valables pour tous les choix adverses.

Pour une première lecture, les questions sur les figures, Q1.3, Q2.2–2.5 et Q2.16 offrent des points de départ courts. Les deux parties sont largement indépendantes, et la parité peut être abordée avant l'accessibilité répétée. En temps limité, poser d'abord les invariants des algorithmes et revenir ensuite aux preuves de stratégies globales en Q2.13 et Q2.18. Lire une indication si nécessaire, reprendre la recherche, puis ouvrir la solution.

## 1 — Chemins optimaux

On travaille sur des graphes orientés pondérés, avec des coûts éventuellement négatifs. Le poids d'un chemin additionne les poids d'arcs. Parmi des chemins concurrents, on prend leur minimum. Ces deux opérations sont celles du produit matriciel min-plus. Les conditions d'existence d'un optimum viennent de la suppression des cycles, tandis que le calcul des distances s'appuie sur des sous-problèmes imbriqués.

### Q1.1

> [!INDICATION]
> Chercher une opération qui raccourcit un chemin sans en augmenter le poids.

> [!INDICATION]
> Entre deux occurrences d'un même sommet, examiner le signe du poids du segment supprimé. Expliquer ensuite pourquoi il suffit de comparer un nombre fini de candidats.

#### Solution

Si un sommet est répété dans un chemin fini, le segment qui relie deux occurrences est un cycle. En le supprimant, on conserve les extrémités et le poids ne croît pas, puisque le cycle a un poids positif ou nul, éventuellement infini. La suppression répétée mène à un chemin sans répétition, éventuellement trivial si les extrémités coïncident. Il existe un nombre fini de tels chemins et, sous l'hypothèse de la question, au moins un. **Le minimum de leurs poids est donc atteint et vaut le minimum demandé**, y compris si tous ces poids sont infinis.

> [!METHODE]
> Dans un graphe fini, il peut exister une infinité de chemins entre deux sommets. Pour établir l'existence d'un minimum, il suffit de ramener chaque candidat à un membre d'une famille finie de poids inférieur ou égal. Ici, l'effacement des cycles fournit cette réduction sans exiger que tous les poids soient strictement positifs.

### Q1.2

> [!INDICATION]
> Relever d'abord l'orientation et le poids de chaque arc. Balayer ensuite systématiquement les sommets qu'un trajet peut traverser.

> [!INDICATION]
> Pour une entrée difficile, chercher d'abord un trajet témoin, puis utiliser un tableau de distances intermédiaires pour certifier qu'il est optimal.

#### Solution

Les lignes donnent les départs et les colonnes les arrivées, dans l'ordre $1,2,3,4$. Les arcs de la figure donnent la matrice des poids suivante.

$$W=\begin{pmatrix}0&3&\infty&\infty\\0&0&\infty&2\\-1&-2&0&-1\\-3&\infty&1&0\end{pmatrix}$$

En appliquant la récurrence de Q1.7 pour les sommets intermédiaires $1,2,3,4$, on trouve

$$\boxed{D^w=\begin{pmatrix}0&3&6&5\\-1&0&3&2\\-4&-2&0&-1\\-3&-1&1&0\end{pmatrix}}$$

Par exemple, le trajet $1\to2\to4\to3$ donne le poids $6$. Le trajet $3\to4\to1$ donne le poids $-4$.

Voici un détail du calcul avec la récurrence de Q1.7. Autoriser 1 rend possible un trajet de 4 vers 2, en passant par 1. Quand on autorise 2 à son tour, on trouve la matrice $D_2$ ci-dessous.

$$D_2=\begin{pmatrix}0&3&\infty&5\\0&0&\infty&2\\-2&-2&0&-1\\-3&0&1&0\end{pmatrix}$$

L'intermédiaire 3 fait passer l'entrée $(4,2)$ de $0$ à $-1$. Avec l'intermédiaire 4, on complète notamment les entrées $(1,3)$ et $(2,3)$.

> [!PIEGE]
> Les deux arcs entre 3 et 4 ont des signes opposés. Le passage de 3 à 4 coûte $-1$, tandis que le retour coûte $1$. De même, la diagonale du dessin de poids $-1$ entre 1 et 3 pointe vers 1.

### Q1.3

> [!INDICATION]
> Pour une case de sortie fixée, repérer l'indice sur lequel porte le minimum.

#### Solution

```text
fonction produit_min_plus(M, N, n):
    créer une matrice P de taille n × n
    pour s de 1 à n:
        pour t de 1 à n:
            P[s][t] ← ∞
            pour u de 1 à n:
                P[s][t] ← min(P[s][t], M[s][u] + N[u][t])
    retourner P
```

Après l'itération d'indice $u$, le coefficient courant est le minimum des $u$ premiers candidats. Il y a $n^2$ coefficients et $n$ opérations de mise à jour par coefficient, soit un **temps $\Theta(n^3)$**.

> [!METHODE]
> Il est souvent plus simple de définir l'invariant d'abord pour une case. Avant le balayage, aucun candidat n'a été vu, d'où le minimum initial infini. Ensuite, une mise à jour absorbe exactement un nouveau candidat. Les boucles sur les deux coordonnées de sortie ne font que répéter ce calcul indépendant.

### Q1.4

> [!INDICATION]
> Supposer qu'un autre chemin relie les extrémités du segment avec un poids plus petit, puis essayer de l'insérer dans le trajet total.

> [!INDICATION]
> Vérifier dans quelles conditions l'addition du poids des autres segments conserve une inégalité stricte.

#### Solution

Si $\sigma$ a un poids fini, ses trois segments ont des poids finis. Remplacer $\tau$ par un chemin de mêmes extrémités de poids strictement plus petit ferait alors strictement diminuer le poids total, par additivité. **Tout segment d'un chemin optimal de poids fini est donc optimal.**

Avec les seules hypothèses écrites, un arc peut avoir un poids infini. Considérons un graphe acyclique où le seul arc sortant de 1 mène à 2 et coûte $\infty$. Ses trois autres arcs partent de 2 ou de 4. L'arc $2\to3$ coûte 1, tandis que $2\to4$ et $4\to3$ coûtent 0.

Le chemin $(1,2,3)$ est optimal de 1 à 3 car tout chemin entre ces sommets a un poids infini. Son segment $(2,3)$ est battu par $(2,4,3)$. **La finitude du poids de $\sigma$ est nécessaire à l'argument et l'assertion sans cette hypothèse est fausse.**

> [!PIEGE]
> Dans le système de poids du sujet, l'addition avec $\infty$ est absorbante. Une amélioration locale stricte ne se voit donc dans le poids total que si la contribution des autres segments est finie. Cette vérification est distincte de l'absence de cycles négatifs.

### Q1.5

> [!INDICATION]
> Interpréter l'indice sommant dans le produit comme le sommet où deux morceaux de trajet sont raccordés.

> [!INDICATION]
> Se demander comment les coefficients diagonaux permettent de comparer des chemins de longueurs différentes avec une même puissance.

#### Solution

Le produit min-plus est associatif car les deux parenthésages de trois facteurs minimisent la même somme sur les deux indices intermédiaires. Notons $W^{*k}$ la puissance pour ce produit, avec $W^{*0}$ égal à la matrice de diagonale nulle et de coefficients hors diagonale infinis.

Le coefficient $(s,t)$ de $W^{*k}$ compare toutes les suites de $k$ transitions entre ces extrémités. Pour chaque suite, on additionne les termes $W_{s_{i-1},s_i}$ et on prend le plus petit total. Tout chemin de longueur au plus $k$ peut être complété à $k$ transitions par des répétitions sur place, de coût nul.

Réciproquement, si une suite a un coût fini, toute transition hors diagonale est un arc de $G$. En supprimant ses répétitions consécutives, on obtient un chemin du même poids. En l'absence d'un tel candidat fini, le minimum vaut $\infty$. D'après Q1.1, toute distance finie est atteinte par un chemin de longueur au plus $n-1$. Il vient

$$\boxed{D^w=W^{*(n-1)}}$$

> [!METHODE]
> Dans un calcul de distances à partir d'une matrice, distinguer le graphe et les transitions que la matrice permet formellement. Ici une case diagonale fournit une attente gratuite, même quand la boucle correspondante est absente du graphe. On efface les attentes à la fin pour revenir à un chemin réel.

### Q1.6

> [!INDICATION]
> Utiliser les puissances d'exposants pairs et impairs pour réduire la taille de l'exposant à chaque tour.

#### Solution

```text
fonction distances_par_puissances(W, n):
    R ← matrice de diagonale nulle et de hors-diagonale infinie
    B ← W
    e ← n - 1
    tant que e > 0:
        si e est impair:
            R ← produit_min_plus(R, B, n)
        e ← quotient entier de e par 2
        si e > 0:
            B ← produit_min_plus(B, B, n)
    retourner R
```

Au début de chaque itération, $R*B^{*e}$ vaut $W^{*(n-1)}$. L'itération absorbe dans $R$ le facteur correspondant au reste de la division par 2. Le carré de $B$ préserve le produit restant pour le nouveau quotient. Lorsque ce quotient vaut zéro, ce carré ne sert plus. On obtient donc la matrice de Q1.5, même pour $n=1$.

Il y a $O(\log n)$ produits pour $n\ge2$, d'où un **temps $O(n^3\log n)$**.

Si l'exposant courant est pair, la contribution de $B$ est conservée intégralement dans la puissance du carré. S'il est impair, le facteur supplémentaire est d'abord versé dans $R$. Par exemple, pour l'exposant 5, les puissances effectivement multipliées dans $R$ ont pour exposants 1 et 4.

> [!METHODE]
> L'exponentiation binaire utilise l'associativité du produit et son élément neutre. Elle ne dépend pas de la façon dont les scalaires sont combinés dans ce produit. Pour justifier une version itérative, écrire le produit entre l'accumulateur et la puissance encore à calculer, puis vérifier sa conservation.

### Q1.7

> [!INDICATION]
> Choisir un chemin admissible optimal avec le moins de répétitions possible. Examiner le rôle du dernier sommet nouvellement autorisé.

> [!INDICATION]
> Pour justifier l'égalité, établir séparément que la décomposition borne tout trajet optimal fini et que chaque candidat fini se réalise.

#### Solution

Sans sommet intermédiaire, les seuls candidats sont le chemin trivial sur la diagonale et les chemins d'un arc. Ainsi,

$$\boxed{d_0^w(s,t)=w(s,t)}$$

Pour $u\ge1$, un chemin admissible de poids minimal fini peut être choisi sans répétition par suppression des cycles. Il évite alors $u$ comme sommet intermédiaire ou y passe une seule fois. Dans le second cas, ses deux morceaux ont leurs sommets intermédiaires dans $\{1,\ldots,u-1\}$. Cela donne une borne inférieure par le minimum ci-dessous. En sens inverse, chaque candidat fini est réalisé par un chemin admissible. Pour le second candidat, on concatène deux chemins minimaux en $u$. S'il n'y a aucun candidat fini, aucun chemin admissible n'a de poids fini. On a donc

$$\boxed{d_u^w(s,t)=\min\bigl(d_{u-1}^w(s,t),d_{u-1}^w(s,u)+d_{u-1}^w(u,t)\bigr)}$$

> [!METHODE]
> La définition de l'état précise quels sommets peuvent être intermédiaires. Elle n'impose aucune restriction semblable aux deux extrémités. Par exemple, le départ peut être $u$ sans qu'il faille pour autant scinder le chemin à ce départ.

### Q1.8

> [!INDICATION]
> Choisir l'ordre des boucles à partir de l'indice qui distingue deux états successifs de la récurrence.

#### Solution

On initialise la matrice courante à $W$. Pour chaque $u$ de $1$ à $n$, on calcule une nouvelle matrice par la récurrence de Q1.7, en lisant uniquement dans la matrice précédente. Après le tour $u$, elle contient les $d_u^w(s,t)$.

Au dernier tour, tous les sommets intermédiaires sont autorisés, donc la matrice renvoyée est $D^w$. **Le temps est $\Theta(n^3)$ et l'espace auxiliaire est $O(n^2)$.**

Au tour $u$, la comparaison pour $(s,t)$ lit une fois la distance directe déjà obtenue et deux fois la matrice précédente pour le trajet via $u$. Le coût de ce tour est quadratique, indépendamment du nombre de chemins que ses coefficients représentent.

> [!METHODE]
> La programmation dynamique consiste à résoudre des sous-problèmes dans un ordre où les données nécessaires sont déjà disponibles. Avec deux tableaux, l'invariant de boucle reprend ici la définition des distances restreintes. Deux matrices suffisent puisque chaque tour dépend uniquement du précédent.

### Q1.9

> [!INDICATION]
> Une fois les distances obtenues, chercher un critère local pour qu'un arc puisse commencer un chemin optimal vers $t$.

> [!INDICATION]
> Sur les arcs ainsi repérés, choisir un parcours qui sait gérer les cycles. Revenir ensuite au sens que peut prendre une case infinie de $W$.

#### Solution

Si $s=t$, on renvoie $[s]$. Sinon, on calcule $D^w$ par Q1.8. Si la distance est finie, on parcourt en sens inverse depuis $t$ le graphe construit ci-dessous. On impose $u\ne v$ et la finitude de $W_{u,v}$ pour désigner un arc réel.

On retient cet arc si $d^w(u,t)$ et $d^w(v,t)$ sont finies et vérifient

$$d^w(u,t)=W_{u,v}+d^w(v,t)$$

Comme chaque suffixe d'un chemin optimal fini est optimal (Q1.4), il existe un chemin de $s$ à $t$ dans ce graphe. À la première découverte d'un prédécesseur, on mémorise le successeur depuis lequel on vient de le découvrir. Suivre ces pointeurs depuis $s$ ramène à $t$ car l'ordre de découverte décroît. Les égalités ci-dessus se télescopent, ce qui donne un poids total $d^w(s,t)$.

Le parcours sur la matrice prend $O(n^2)$, et le **temps total est $O(n^3)$**.

Si $d^w(s,t)=\infty$ et si les poids des arcs sont supposés finis, on renvoie la liste vide. Dans le cadre littéral du sujet, $W$ seule est insuffisante dans ce cas. Le graphe vide à deux sommets et celui dont l'unique arc est $1\to2$ de poids $\infty$ ont la même matrice. La réponse est vide dans le premier et vaut $[1,2]$ dans le second. **Si l'adjacence est aussi fournie**, on cherche un chemin dans le graphe d'origine. Tout chemin trouvé est alors optimal de poids infini, et on renvoie la liste vide si le parcours échoue.

Pour un départ qui atteint $t$, le tableau des pointeurs donne une suite finie. En additionnant les égalités de distance le long de cette suite, les distances de tous les sommets intérieurs s'annulent deux à deux. La distance résiduelle au sommet $t$ vaut zéro.

> [!PIEGE]
> Choisir à chaque étape le premier arc satisfaisant l'égalité des distances peut faire tourner l'algorithme sur un cycle de poids nul. Les sommets de ce cycle peuvent pourtant avoir un chemin optimal jusqu'à la destination. Le parcours inverse conserve un ordre de découverte qui oblige la reconstruction à avancer.

### Q1.10

> [!INDICATION]
> Chercher quel type de coefficient peut attester l'existence d'un trajet fermé de poids négatif.

> [!INDICATION]
> Reprendre la preuve de Q1.7 et isoler ce qui survit sans borne inférieure sur le poids des chemins.

#### Solution

On exécute les mêmes mises à jour à deux matrices qu'en Q1.8, en partant de $W$. On renvoie **vrai si et seulement si au moins un coefficient diagonal final est négatif**. Chaque coefficient fini est le poids d'un chemin réel, par induction sur les mises à jour, à partir des arcs et des chemins triviaux. Une diagonale négative atteste donc un cycle négatif.

Réciproquement, en découpant un cycle négatif aux sommets répétés, on trouve un cycle négatif simple, dont les sommets intérieurs sont distincts. Au tour $u$, chaque coefficient calculé est inférieur ou égal au poids de tout chemin dont les sommets intérieurs sont distincts et appartiennent à $\{1,\ldots,u\}$. L'induction se fait en coupant le chemin à l'unique occurrence intérieure de $u$ s'il y en a une. Au dernier tour, le coefficient diagonal correspondant au cycle simple négatif est donc négatif. **Le temps est $O(n^3)$.**

> [!PIEGE]
> Si un cycle de poids négatif est accessible d'un sommet à un autre en suivant des arcs de poids fini, les répétitions rendent les poids arbitrairement petits. L'algorithme sert alors de test d'existence. Sa preuve s'appuie sur des chemins témoins et la détection d'un cycle simple négatif.

## 2 — Jeux sur une arène

Une stratégie du sujet fixe un unique successeur à chaque sommet du joueur. Elle doit garantir l'objectif contre toutes les parties compatibles avec ses choix. Le gain d'une partie et la possibilité de le garantir sont donc deux affirmations distinctes. Une stratégie peut aussi être gagnante depuis un sommet appartenant à l'adversaire.

### Q2.1.1

> [!INDICATION]
> Identifier le seul sommet où un joueur a plusieurs choix. Examiner aussi ce qui arrive si le sommet interdit est le sommet initial.

#### Solution

La figure 2 présente les arcs $0\leftrightarrow1$ et $1\leftrightarrow2$. **Le jeu est positionnel**, avec $R_0=\{1,2\}$ et $R_1=\{0\}$. Le joueur 0 choisit $f_0(1)=2$. Le joueur 1 est contraint de jouer de 0 ou de 2 vers 1.

Depuis $R_0$, on reste dans $\{1,2\}$. Depuis $0$, le sommet interdit a déjà été visité à l'instant initial.

> [!METHODE]
> Pour établir une stratégie gagnante, on fixe seulement les décisions de son propriétaire. Aux sommets de l'autre joueur, la preuve doit couvrir tous les successeurs. Ici, les sommets carrés n'offrent chacun qu'un coup, ce qui réduit directement l'inspection des parties.

### Q2.1.2

> [!INDICATION]
> Comparer ce que peut faire un joueur qui choisit toujours la même sortie et ce qu'autorise la définition d'une partie compatible avec la stratégie adverse.

#### Solution

Toute stratégie positionnelle du joueur 0 fixe le même départ de $1$ à chaque visite. L'un des sommets $0$ et $2$ n'est alors visité au plus qu'au départ, donc aucun sommet initial n'est gagnant pour le joueur 0. La seule stratégie du joueur 1 autorise, depuis tout sommet initial, une partie où le joueur 0 alterne les choix de $0$ et $2$ aux passages en $1$. Les deux sommets y sont visités indéfiniment. Le joueur 1 ne peut donc garantir son gain depuis aucun sommet. **Le jeu n'est pas positionnel.**

> [!PIEGE]
> Une partie compatible avec $f_1$ est seulement contrainte aux sommets du joueur 1. Aux autres sommets, la suite peut faire des choix différents lors de visites successives. Pour réfuter une garantie de gain du joueur 1, un tel parcours suffit.

### Q2.2

> [!INDICATION]
> Si les deux joueurs pouvaient garantir leur gain depuis le même sommet, les faire jouer l'un contre l'autre à partir de ce sommet.

#### Solution

Si $s$ appartenait à $R_0\cap R_1$, l'application des deux stratégies gagnantes à chaque sommet de leur domaine respectif produirait une partie depuis $s$. Elle existe indéfiniment car chaque stratégie prescrit un coup légal. Elle serait gagnée par les deux joueurs, ce qui contredit la définition de la condition de gain. Ainsi,

$$\boxed{R_0\cap R_1=\varnothing}$$

> [!METHODE]
> Les domaines des deux stratégies sont disjoints et couvrent $S$. Ensemble, elles déterminent donc un unique successeur de chaque sommet. Cette observation donne l'exclusion des deux garanties pour toute condition de gain complémentaire. La couverture de tous les départs, elle, demande en général une preuve.

### 2.1 — Jeux d’accessibilité

Dans un parcours inverse, les cibles servent de sources. Avec deux joueurs, les prédécesseurs utilisables dépendent du propriétaire du sommet. Un sommet du joueur qui force la cible entre dès qu'un coup convient. Pour un sommet adverse, il faut que toutes les sorties conviennent.

### Q2.3

> [!INDICATION]
> Avec un seul joueur, identifier la propriété de graphe qui rend une visite à $T$ possible.

> [!INDICATION]
> Pour transformer plusieurs chemins témoins en un choix cohérent par sommet, associer un entier à chaque sommet qui peut atteindre $T$.

#### Solution

Puisque $S_1=\varnothing$, un sommet est dans $X_0$ exactement quand il peut atteindre $T$. En effet, une partie gagnante possède un préfixe qui atteint $T$. Réciproquement, pour tout sommet capable de l'atteindre, on définit sa distance à $T$ comme la longueur d'un plus court chemin vers $T$. En tout sommet de distance finie strictement positive, le joueur 0 choisit un successeur qui diminue cette distance d'une unité.

Sur $T$ et hors des sommets qui l'atteignent, on complète par des choix légaux quelconques. **La même stratégie gagne depuis tout $X_0$.**

> [!METHODE]
> Choisir séparément un trajet depuis chaque sommet peut conduire à deux prescriptions différentes en un sommet commun. Une distance vers l'ensemble cible résout ce conflit en donnant un critère commun. On peut prendre n'importe quel successeur qui diminue cette distance d'une unité.

### Q2.4

> [!INDICATION]
> Pour atteindre simultanément plusieurs cibles, partir de celles-ci et inverser le sens du parcours.

> [!INDICATION]
> Dans la matrice d'adjacence, repérer ce qu'il faut balayer pour trouver les prédécesseurs du sommet sorti de la file.

#### Solution

```text
fonction strategie_matrice(V, n, T):
    créer les tableaux F et marque de taille n
    pour s de 1 à n:
        F[s] ← un indice t tel que V[s][t] = 1, trouvé en balayant la ligne s
        marque[s] ← faux
    créer une file vide
    pour t dans T:
        marque[t] ← vrai
        enfiler(t)
    tant que la file n'est pas vide:
        t ← défiler()
        pour s de 1 à n:
            si V[s][t] = 1 et non marque[s]:
                marque[s] ← vrai
                F[s] ← t
                enfiler(s)
    retourner F
```

Le parcours inverse depuis $T$ marque exactement les sommets qui l'atteignent. Pour chaque sommet marqué hors de $T$, le pointeur choisi mène à un sommet marqué plus tôt. L'enchaînement atteint donc $T$. L'initialisation balaie au plus $n^2$ cases et chaque sommet défilé entraîne le balayage d'une seule colonne. Avec une file à opérations de coût constant, **le temps est $O(n^2)$ et l'espace auxiliaire est $O(n)$**.

On peut retrouver l'argument du rang de Q2.3 en observant que la file traite d'abord les cibles, puis leurs prédécesseurs, puis les prédécesseurs à deux arcs d'une cible. La correction du tableau $F$ demande seulement que ses pointeurs remontent vers des sommets découverts plus tôt.

> [!PIEGE]
> Marquer le sommet dès son entrée dans la file. Un marquage à la sortie autoriserait plusieurs insertions du même sommet et plusieurs prescriptions pour sa stratégie. Le tableau doit également contenir des coups légaux aux sommets où le parcours ne prescrit rien.

### Q2.5

> [!INDICATION]
> Chercher une représentation permettant de parcourir les prédécesseurs d'un sommet sans relire la totalité du graphe.

#### Solution

```text
fonction strategie_listes(Succ, n, T):
    créer les tableaux F, marque et Pred de taille n
    pour s de 1 à n:
        Pred[s] ← liste vide
        marque[s] ← faux
    pour s de 1 à n:
        F[s] ← premier élément de Succ[s]
        pour t dans Succ[s]:
            ajouter s en tête de Pred[t]
    créer une file vide
    pour t dans T:
        marque[t] ← vrai
        enfiler(t)
    tant que la file n'est pas vide:
        t ← défiler()
        pour s dans Pred[t]:
            si non marque[s]:
                marque[s] ← vrai
                F[s] ← t
                enfiler(s)
    retourner F
```

On implémente le même parcours inverse qu'en Q2.4. L'inversion des listes et le parcours coûtent chacun $O(n+m)$, car chaque arête est traitée au plus une fois à chaque phase. Tout sommet a un successeur, donc $m\ge n$. **Le temps est $O(m)$.**

> [!METHODE]
> Inverser les listes revient à ajouter l'origine de chaque arc dans la liste de sa destination. Le coût linéaire en le nombre de sommets et d'arcs compte aussi l'initialisation des tableaux. Dans une arène, l'existence d'au moins une sortie par sommet permet d'absorber le terme en $n$ dans celui en $m$.

### Q2.6.1

> [!INDICATION]
> Attribuer à chaque sommet de l'attracteur son premier indice d'entrée dans la construction.

> [!INDICATION]
> Comparer les deux règles d'entrée pour déterminer quels coups doivent faire descendre cet indice.

#### Solution

Dans $R_0=\operatorname{Attr}(T)$, le rang d'un sommet est son premier indice d'apparition dans les ensembles $\operatorname{Attr}_i(T)$. En un sommet de rang $r>0$ du joueur 0, on choisit un successeur de rang au plus $r-1$. En un sommet de rang $r>0$ du joueur 1, tous les successeurs ont un rang au plus $r-1$. Cela suit de la règle d'entrée dans l'attracteur.

Le rang décroît jusqu'à $0$, donc on atteint $T$. Les choix du joueur 0 sont complétés légalement ailleurs. **La stratégie gagne depuis $R_0$.**

> [!METHODE]
> Une stratégie de portée finie peut souvent être certifiée par un rang à valeurs entières positives. Il faut vérifier la décroissance pour le coup choisi par le joueur qui force l'objectif et pour chaque coup légal de l'adversaire. Ici le rang donne aussi une borne sur le nombre de coups nécessaires.

### Q2.6.2

> [!INDICATION]
> Écrire les deux conditions d'insertion au point fixe et prendre leur négation hors de l'attracteur.

#### Solution

La suite croissante des ensembles $\operatorname{Attr}_i(T)$ se stabilise. En dehors de l'attracteur, tout sommet du joueur 0 a tous ses successeurs à l'extérieur, et tout sommet du joueur 1 en a au moins un à l'extérieur. Le joueur 1 choisit un tel successeur en chacun de ses sommets de $R_1=S\setminus\operatorname{Attr}(T)$ et complète sa stratégie par des choix légaux ailleurs. La partie reste dans $R_1$, qui est disjoint de $T$. **Le joueur 1 gagne depuis $R_1$, et les deux régions couvrent l'arène.**

> [!METHODE]
> Nier « il existe un successeur dans l'ensemble » impose que tous les successeurs soient à l'extérieur. Nier « tous les successeurs sont dans l'ensemble » fait apparaître au moins un coup qui reste à l'extérieur. Ce changement de quantificateurs explique les choix de la stratégie défensive.

### Q2.7

> [!INDICATION]
> Utiliser une file de sommets déjà reconnus et examiner quels prédécesseurs leur découverte rend admissibles.

> [!INDICATION]
> Pour la règle qui porte sur tous les successeurs, chercher une information que chaque arc puisse mettre à jour une seule fois.

#### Solution

On construit les listes de prédécesseurs, on marque $T$ et on enfile ses sommets. Pour chaque sommet $s$ du joueur 1, on initialise un compteur au nombre de ses successeurs. À l'extraction d'un sommet marqué $t$, on traite chacun de ses prédécesseurs $s$ encore non marqués.

- Si $s\in S_0$, on marque et enfile $s$, et on fixe $F[s]=t$.
- Si $s\in S_1$, on décrémente son compteur. On marque et enfile $s$ dès qu'il atteint zéro.

On complète $F$ par des choix légaux aux sommets de $S_0$ où aucun choix n'a été fixé. Tout sommet marqué appartient à l'attracteur, d'après la règle qui a déclenché le marquage. À la fin, l'ensemble marqué contient $T$ et est clos par les règles de l'attracteur. C'est donc exactement l'attracteur. Hors de $T$, le successeur prescrit en $S_0$ et tous les successeurs en $S_1$ ont été marqués plus tôt.

Le jeu atteint donc $T$. **Le coût est $O(n+m)=O(m)$.**

L'argument de fermeture donne la réciproque qui manque à la seule vérification des insertions. Si un sommet du joueur 0 restait dehors avec un successeur marqué, le traitement de ce successeur l'aurait enfilé. Si toutes les sorties d'un sommet du joueur 1 menaient à des sommets marqués, les décréments auraient fini par annuler son compteur.

> [!METHODE]
> Un compteur initialisé au degré sortant représente les coups dont la destination n'a pas encore été traitée. Il garantit que le test universel ne relit jamais toute la liste à chaque changement. Au moment où il atteint zéro, toutes les destinations déjà traitées sont des témoins valides.

### Q2.8

> [!INDICATION]
> Vérifier que chaque type d'arc reste dans les bornes et que tout sommet a un coup légal.

> [!INDICATION]
> Chercher une quantité entière qui décroît sous les soustractions et décrire ce qui se passe après leur arrêt.

#### Solution

L'ensemble $S$ est fini et contient $(1,1,0)$ puisque $a,b>0$. Les ensembles $S_0$ et $S_1$ le partitionnent.

Chaque soustraction légale conserve des coordonnées positives, ne dépasse pas leurs bornes initiales et change $z$ en $1-z$. Si $x\ne y$, le plus grand peut être diminué une fois du plus petit.

Si $x=y$, la boucle autorisée donne un successeur. Cela définit une arène finie et une condition de gain sur ses parties infinies. Hors de la diagonale, $x+y$ décroît strictement. Chaque partie atteint donc la diagonale et y boucle pour toujours avec le même $z$. **Le joueur 0 gagne exactement quand le sommet diagonal atteint a $z=1$.**

> [!METHODE]
> Dans un jeu défini par des opérations arithmétiques, on commence par vérifier que les coups sont définis et qu'il y en a toujours un. Un variant entier simplifie ensuite l'analyse du gain en ramenant les parties infinies au comportement après l'arrivée dans un état absorbant.

### Q2.8.1

> [!INDICATION]
> Ordonner les deux coordonnées et exprimer le plancher à partir du rapport du plus grand au plus petit.

> [!INDICATION]
> Comparer ce que donnent les deux plus grandes soustractions légales. En cas de multiple exact, vérifier la stricte positivité de la coordonnée restante.

#### Solution

Posons $r=\max(x,y)/\min(x,y)$ et $\varphi=(1+\sqrt5)/2$. On a $\gamma(x,y)=\lfloor r-1/r\rfloor$. Comme $r\ge1$, l'annulation du plancher équivaut à $r-1/r<1$. La résolution de cette inégalité donne $r<\varphi$.

Supposons $\gamma(x,y)\ne0$, donc $r>\varphi$ puisque $r$ est rationnel. Soit $k$ le plus grand entier strictement inférieur à $r$, et posons $d=r-k$.

On a $0<d\le1$. Si $d>1/\varphi$, soustraire $k$ fois le plus petit au plus grand donne un nouveau rapport $1/d<\varphi$. Sinon $d<1/\varphi$, l'égalité étant impossible.

Alors $k\ge2$, puisque $r>\varphi=1+1/\varphi$. Soustraire $k-1$ fois le plus petit donne le rapport $1+d<\varphi$. Dans les deux cas, la soustraction est légale et **le successeur a $\gamma(x',y')=0$**.

L'équation $r^2-r-1=0$ donne le seuil positif $\varphi$ et implique $\varphi-1=1/\varphi$. Si le reste normalisé $d$ est petit, garder une copie supplémentaire du petit entier donne un rapport $1+d$. S'il est grand, le retrancher jusqu'au reste échange l'ordre des coordonnées, d'où le rapport $1/d$.

> [!PIEGE]
> Le plus grand multiple retranchable est strictement inférieur à la grande coordonnée. Quand le rapport est entier, le quotient euclidien ordinaire annulerait le reste, ce que les règles interdisent.

### Q2.8.2

> [!INDICATION]
> Exploiter la petitesse du rapport quand le plancher est nul. Compter les multiples strictement soustractibles.

#### Solution

Si $r=1$, aucun successeur ne change $z$. Sinon $\gamma(x,y)=0$ implique $1<r<\varphi<2$. La seule soustraction possible retranche une fois le plus petit du plus grand.

Le nouveau rapport vaut $1/(r-1)$ et dépasse $\varphi$, puisque $r-1<1/\varphi$. **Tout successeur qui change $z$ a donc $\gamma(x',y')\ne0$.**

> [!PIEGE]
> Le nouvel état se mesure toujours avec le plus grand entier au numérateur. Après la soustraction, le reste est inférieur à l'ancienne petite coordonnée et passe donc au dénominateur. Sur la diagonale, la boucle ne change pas le joueur qui a la main.

### Q2.8.3

> [!INDICATION]
> Chercher un ensemble stable sous de bons choix du joueur 0 et tous les choix du joueur 1.

> [!INDICATION]
> Faire la même vérification pour le complément et regarder à quelles diagonales chacune des deux parties peut aboutir.

#### Solution

Soit $Y$ l'ensemble formé des sommets du joueur 0 où $\gamma\ne0$ et des sommets du joueur 1 où $\gamma=0$. Dans $Y\cap S_0$, le joueur 0 joue vers un sommet où $\gamma=0$ d'après Q2.8.1.

Dans $Y\cap S_1$, les coups non diagonaux donnent $\gamma\ne0$ d'après Q2.8.2, tandis que les boucles diagonales restent dans $Y$. La partie reste donc dans $Y$ et sa diagonale a $z=1$.

Sur le complément, le joueur 1 choisit un coup vers $\gamma=0$ quand il a la main et $\gamma\ne0$. Les coups du joueur 0 y restent également, par Q2.8.2 ou par la boucle diagonale. La diagonale atteinte a alors $z=0$. **Les sommets gagnants du joueur 0 sont exactement ceux de $Y$.**

> [!METHODE]
> Les deux résultats arithmétiques ont des rôles différents. Avec un plancher non nul, le joueur qui a la main possède un coup favorable. Avec un plancher nul, tous les coups qui changent la main basculent la valeur du test. Une preuve d'invariance exploite à la fois le coup choisi et cette contrainte sur les coups adverses.

### 2.2 — Jeux d’accessibilité répétée

Dans un graphe fini, une suite infinie de visites à un ensemble fini implique qu'au moins un sommet de cet ensemble est visité une infinité de fois. Avec un adversaire, on cherche un ensemble de cibles depuis lesquelles le retour peut être forcé après un délai strictement positif.

### Q2.9

> [!INDICATION]
> Dans une partie gagnante, fixer une cible qui revient indéfiniment. Quelle propriété peut-on lire entre deux visites de cette cible ?

> [!INDICATION]
> Combiner la matrice d'adjacence et la matrice des distances pour tester un retour comportant au moins un arc.

#### Solution

Pour chaque cible $t$, on balaie sa ligne dans $V_G$. On cherche une case indiquant un arc vers un sommet $u$ tel que $D^w_{u,t}<\infty$. Ce test reconnaît les sommets $t$ par lesquels passe un circuit non trivial. Il couvre les boucles réelles grâce au test d'adjacence.

Pour chaque $t$ qui réussit le test, on ajoute au résultat tous les $s$ tels que $D^w_{s,t}<\infty$.

En effet, une partie gagnante doit passer infiniment souvent par un même $t\in T$, donc atteindre un tel circuit. Réciproquement, un circuit non trivial par $t$ de longueur minimale est un cycle sans répétition autre que ses extrémités. Un plus court chemin de $s$ à ce cycle ne rencontre celui-ci qu'à son arrivée. On choisit à chaque sommet du chemin ou du cycle le successeur correspondant, ce qui définit sans conflit une stratégie positionnelle. La compléter ailleurs donne une stratégie gagnante depuis $s$.

**Le temps est $O(n|T|)$ pour $T$ non vide**, avec retour immédiat de l'ensemble vide si $T=\varnothing$.

Le coût vient de deux balayages d'au plus $n$ entrées pour chaque $t$. Le premier inspecte ses successeurs pour reconnaître un circuit. Le second balaie la colonne des distances vers $t$ et ajoute les départs recevables.

> [!PIEGE]
> Un coefficient diagonal nul dans $D^w$ peut venir du chemin trivial. Pour certifier un retour que l'on pourra répéter, il faut d'abord un arc réel. Avec un seul joueur, l'autre point délicat est de pouvoir choisir le même successeur à chaque visite, ce que garantit un trajet d'accès sans intersection préalable avec le cycle.

### Q2.10

> [!INDICATION]
> Remplacer les consultations d'une colonne de la matrice des distances par un parcours dans le graphe renversé.

#### Solution

Si $T$ est vide, on renvoie immédiatement l'ensemble vide. Sinon, on construit les listes de prédécesseurs. Pour chaque $t\in T$, un parcours inverse depuis $t$ donne l'ensemble $P_t$ des sommets qui l'atteignent. On regarde si $t$ a dans sa liste un successeur appartenant à $P_t$.

Si oui, on ajoute tout $P_t$ au résultat. La caractérisation de Q2.9 assure la correction. Il faut $O(n+m)$ pour l'inversion et au plus $O(n+m)$ par cible, y compris pour l'union. Comme $m\ge n$, **le temps est $O(m|T|)$ lorsque $T$ est non vide**.

> [!METHODE]
> Les deux informations à obtenir pour une cible sont l'ensemble de ses prédécesseurs au sens de l'accessibilité et l'existence d'un premier arc dont la destination appartient à cet ensemble. Un seul parcours inverse par cible suffit. Il est inutile de calculer l'accessibilité entre tous les couples de sommets.

### Q2.11.1

> [!INDICATION]
> Comparer les constructions avec et sans la cible au rang zéro.

> [!INDICATION]
> Réécrire les deux mises à jour au moyen d'un même opérateur de prédécesseurs.

#### Solution

Soit $P(Y)$ l'ensemble des sommets du joueur 0 qui ont un successeur dans $Y$, réuni avec les sommets du joueur 1 dont tous les successeurs sont dans $Y$. Les définitions donnent par récurrence

$$\operatorname{Attr}_i(X)=X\cup\operatorname{Attr}_i^+(X)$$

En effet, l'égalité est réalisée pour $i=0$ et les deux suites ajoutent alors le même ensemble $P(\operatorname{Attr}_i(X))$ au tour suivant. Tout nouveau sommet de $\operatorname{Attr}^+(X)$ est ainsi entré par une règle testant les successeurs dans $\operatorname{Attr}_i(X)$ pour un certain $i$. Une fois la suite stabilisée, cette règle donne l'identité

$$\operatorname{Attr}^+(X)=P\bigl(\operatorname{Attr}(X)\bigr)$$

**En particulier, tout sommet de $\operatorname{Attr}^+(X)\cap S_0$ a un successeur dans $\operatorname{Attr}(X)$.**

Pour l'égalité finale, le sens de gauche à droite vient du fait que chaque sommet de l'attracteur positif a été ajouté à un tour précis. Dans l'autre sens, les prédécesseurs calculés avec l'attracteur ordinaire stabilisé sont ajoutés au plus tard lors de la mise à jour correspondante de l'attracteur positif.

> [!METHODE]
> Deux suites définies par des récurrences proches se comparent souvent rang par rang. Il faut vérifier le premier rang puis propager la relation entre les deux états. Le passage au point fixe est alors immédiat sur l'ensemble fini des sommets.

### Q2.11.2

> [!INDICATION]
> Relire l'identité de la question précédente en se plaçant cette fois sur un sommet du joueur 1.

#### Solution

D'après l'identité de Q2.11.1, appartenir à $\operatorname{Attr}^+(X)\cap S_1$ exige que **tous les successeurs soient dans $\operatorname{Attr}(X)$**.

> [!PIEGE]
> La règle de l'attracteur positif porte sur toutes les sorties d'un sommet du joueur 1. Un seul successeur favorable ne permet pas de forcer le retour lorsque le choix appartient à ce joueur.

### Q2.12

> [!INDICATION]
> Vérifier que l'itération finit sur un ensemble stable soumis à une condition de nouveau retour.

> [!INDICATION]
> Distinguer les décisions à prendre avant d'atteindre cet ensemble et celles à prendre dès qu'on s'y trouve.

#### Solution

La suite $W_i(T)$ décroît car $W_1(T)\subseteq T$ et que l'attracteur positif est monotone par sa définition. Sur l'arène finie, elle se stabilise sur $W=W(T)$, avec

$$W=T\cap\operatorname{Attr}^+(W)$$

Dans $\operatorname{Attr}(W)\setminus W$, le joueur 0 choisit la stratégie de rang décroissant de Q2.6.1. Sur $W\cap S_0$, il choisit un successeur dans $\operatorname{Attr}(W)$, et sur $W\cap S_1$ tous les successeurs y restent par Q2.11.1–2.11.2. On complète la stratégie par un choix légal hors de l'attracteur. Depuis l'attracteur, la partie atteint $W$, puis y revient en un nombre fini et strictement positif de coups après chaque visite. **Elle visite donc $T$ infiniment souvent.**

La monotonie se prouve en comparant deux cibles emboîtées à chaque étape de la construction. Augmenter l'ensemble testé ne peut faire échouer ni un test d'existence déjà vrai, ni un test universel déjà vrai. L'itération des $W_i(T)$ démarre avec $T$ et le premier ensemble obtenu est inclus dans $T$.

> [!METHODE]
> La bonne cible doit se prêter à un renouvellement de l'argument d'accessibilité. Forcer une visite peut se faire par un rang décroissant. Pour le faire indéfiniment, il faut qu'après chaque arrivée on puisse jouer au moins un coup puis réutiliser le même rang. C'est le rôle du signe $+$.

### Q2.13

> [!INDICATION]
> Attribuer à chaque sommet extérieur un indice lié à la première itération où il est exclu.

> [!INDICATION]
> Chercher un coup qui conserve la borne sur cet indice en général, puis un coup qui l'améliore à chaque visite de $T$.

#### Solution

Posons $B_i=S\setminus\operatorname{Attr}(W_i(T))$. Les $B_i$ sont croissants et se stabilisent sur $B=S\setminus\operatorname{Attr}(W(T))$. À chaque $s\in B$, on attribue le rang $r(s)=\min\{i:s\in B_i\}$.

Pour $s\notin T$, le complément de l'attracteur permet de rester dans $B_{r(s)}$ comme en Q2.6.2. Au joueur 0, tous les coups le permettent. Au joueur 1, on choisit un tel coup. Pour $s\in T$, notons $r=r(s)$.

On a $r\ge1$, car $T$ est disjoint de $B_0$. Puisque $s$ est dans la cible et hors de $W_r(T)$, la définition de cet ensemble donne $s\notin\operatorname{Attr}^+(W_{r-1}(T))$.

L'identité de Q2.11.1 montre qu'au joueur 0 tous les successeurs sont dans $B_{r-1}$, et qu'au joueur 1 il existe un tel successeur, que l'on choisit.

Les choix du joueur 1, complétés légalement hors de $B$, donnent un rang non croissant le long de toute partie issue de $B$, avec une décroissance stricte après chaque visite à $T$. **Les visites à $T$ sont donc en nombre fini et le joueur 1 gagne.**

Au point clé, l'exclusion de $W_r(T)$ pour un sommet de $T$ implique l'échec de son test de retour dans $W_{r-1}(T)$. L'identité de Q2.11.1 traduit cet échec en une sortie de l'attracteur ordinaire précédent. Elle sert donc à descendre d'un rang dès le coup suivant.

> [!METHODE]
> Un rang non croissant peut suffire à exclure une infinité d'événements particuliers. Il suffit que le rang diminue strictement aux instants correspondant à ces événements. Ici le joueur 1 peut choisir une seule fois le coup de chaque sommet, car le rang utilisé est attaché au sommet et ne dépend d'aucun historique.

### 2.3 — Jeux de parité

La limite supérieure des couleurs parcourues est la plus grande couleur vue indéfiniment. On peut supprimer un préfixe fini d'une partie sans changer cette valeur. Cette propriété permet de raccorder des stratégies et d'appliquer une stratégie de sous-arène à un suffixe d'une partie plus longue.

### Q2.14

> [!INDICATION]
> Donner des noms différents aux sommets de même couleur. Chercher une boucle favorable, puis les départs depuis lesquels un joueur peut l'imposer.

> [!INDICATION]
> Pour chaque région proposée, vérifier les coups restants aux sommets adverses et lire les couleurs qui peuvent ainsi revenir indéfiniment.

#### Solution

Dans la figure, nommons $a,b,c$ les sommets de la rangée du haut, de gauche à droite, de couleurs $8,3,2$. Nommons $d,e,f,g$ ceux du bas, de gauche à droite, de couleurs $5,2,1,3$.

- **Joueur 0, région $\{a,d,e\}$.** Il joue $a\to d$ et $e\to a$. Il complète sa stratégie par $c\to b$.

  Depuis sa région, il impose le cycle $a\to d\to e\to a$ car $d$ n'a que le successeur $e$. La couleur maximale récurrente est 8.

- **Joueur 1, région $\{b,c,f,g\}$.** Il joue $b\to c$, $f\to g$ et $g\to f$. Le coup $d\to e$ complète sa stratégie.

  Depuis sa région, la partie alterne indéfiniment entre $b$ et $c$ ou finit dans le cycle $f\leftrightarrow g$. En effet, depuis le cercle du haut de couleur 2, les choix mènent à l'un des trois carrés $b$, $f$ ou $g$. Dans les deux cas la couleur maximale récurrente est 3.

Les deux régions couvrent tous les sommets. Depuis la région adverse, une stratégie gagnante est impossible par l'argument de Q2.2.

> [!METHODE]
> Dans un jeu de parité sur une arène finie, on lit la plus grande couleur visitée infiniment souvent. Une couleur plus grande peut être traversée dans un préfixe sans modifier le résultat. Pour vérifier une stratégie, on peut chercher les circuits que la partie pourrait répéter ou montrer directement que certaines couleurs reviennent indéfiniment.

### Q2.15

> [!INDICATION]
> En cas de conflit entre plusieurs choix locaux, attribuer un ordre de priorité aux stratégies.

> [!INDICATION]
> Suivre cette priorité aux visites successives de sommets du joueur 0. Que peut-on affirmer d'un suffixe où la priorité reste constante ?

#### Solution

Pour chaque $v$ dans la réunion des $F_i$, on appelle $j(v)$ le premier indice pour lequel le sommet appartient à l'ensemble considéré. On choisit alors $f(v)=f_{j(v)}(v)$. Ailleurs dans $S_0$, on choisit un successeur quelconque.

Partons de $s_i$. Le premier sommet éventuel de $S_0$ appartient à $F_i$, car le chemin qui le précède ne comporte aucun coup du joueur 0. Soit $j$ l'indice du sommet courant $v$.

Il existe un préfixe de $f_j$-partie issue de $s_j$ qui atteint ce sommet. On le prolonge par le coup $f_j(v)$ et les coups adverses qui suivent, jusqu'au prochain sommet du joueur 0. Ce prochain sommet est alors dans $F_j$ et son indice est au plus $j$. Les indices des visites à $S_0$ ne croissent donc pas.

S'il y a une infinité de telles visites, l'indice se stabilise et le suffixe prolonge un préfixe d'une $f_j$-partie gagnante issue de $s_j$. S'il y en a un nombre fini non nul, on utilise le préfixe témoin associé au dernier indice et le suffixe après le dernier choix. Si aucun sommet de $S_0$ n'est visité, la partie est déjà compatible avec $f_i$. La parité ignore tout préfixe fini. **La stratégie $f$ gagne donc depuis tout $X_0$.** Le même argument s'applique au joueur 1.

Le témoin d'appartenance à $F_j$ sert précisément à rattacher le suffixe à une partie issue de $s_j$. Connaître seulement le coup prescrit par $f_j$ en un sommet quelconque ne permettrait pas de conclure que cette stratégie est gagnante depuis ce sommet.

> [!METHODE]
> Le raccordement repose sur deux propriétés. Le sommet du prochain choix reste atteignable sous la stratégie utilisée au choix précédent. Une fois les changements de stratégie terminés, le préfixe qui a précédé ce choix est indifférent à la condition de parité.

### Q2.16

> [!INDICATION]
> Calculer la couleur maximale récurrente lorsque toutes les couleurs sont nulles.

#### Solution

Si $k=0$, toutes les couleurs valent $0$. Toute partie est gagnante pour le joueur 0. **On prend $R_0=S$, $R_1=\varnothing$ et des stratégies légales quelconques.**

> [!METHODE]
> Dans le cas initial de l'induction, la condition de gain est constante. L'existence de coups arbitraires pour compléter les deux stratégies découle de la propriété d'arène, y compris pour le joueur dont la région gagnante est vide.

### Q2.17

> [!INDICATION]
> Se demander qui gagnerait depuis un sommet de $U_0$ si son premier coup, choisi par le joueur 1, pouvait entrer dans $U_1$.

> [!INDICATION]
> Traiter séparément le cas où c'est le joueur 0 qui choisit. Quelle stratégie du joueur 1 faut-il pour couvrir tous les premiers coups possibles ?

#### Solution

Par Q2.15 appliquée au joueur 1, il dispose d'une stratégie $f_1$ valable sur tout $U_1$. Une partie compatible avec elle et issue de $U_1$ reste dans $U_1$. En effet, depuis un sommet atteint, tout prolongement compatible hérite du gain par concaténation avec le préfixe et invariance de la parité.

Un sommet de $S_1\cap U_0$ ne peut avoir un successeur dans $U_1$. Sinon, en y jouant vers ce successeur puis en appliquant $f_1$ sur $U_1$, le joueur 1 gagnerait depuis ce sommet. Un sommet de $S_0\cap U_0$ possède au moins un successeur dans $U_0$.

Sinon tous les premiers coups mèneraient à $U_1$, où $f_1$ gagnerait. Ainsi, **tout sommet de $H$ a un successeur dans $H$**, et la partition des propriétaires induite en fait une arène si $U_0\ne\varnothing$.

> [!METHODE]
> Une région gagnante pour un objectif indépendant du préfixe reste gagnante le long des parties compatibles avec sa stratégie gagnante. Cela permet de prolonger une stratégie sur une sous-arène par une stratégie sur la région gagnante lorsqu'un coup adverse franchit la frontière.

### Q2.18

> [!INDICATION]
> Dans l'arène $H$, isoler la couleur maximale et les sommets d'où le joueur 0 peut l'atteindre à coup sûr.

> [!INDICATION]
> Étudier l'arène restante avec l'hypothèse d'induction. Une éventuelle victoire locale du joueur 1 est-elle compatible avec la définition de $U_0$ ?

#### Solution

Si $U_0$ est vide, le résultat est immédiat. Dans le cas contraire, aucun sommet de $H$ ne peut être gagnant pour le joueur 1 dans $H$. Une stratégie qui y serait gagnante se prolongerait dans $G$ en appliquant $f_1$ de Q2.17 sur $U_1$.

Une partie qui reste dans $H$ serait gagnée avec la stratégie de cette sous-arène. Une partie qui en sort entrerait dans $U_1$ et y serait gagnée avec $f_1$. La parité ignore le préfixe précédant l'entrée. Cela contredirait la définition de $U_0$.

Soit $C$ l'ensemble des sommets de couleur $k$ dans $H$. On note $L=\operatorname{Attr}_H(C)$ l'attracteur pour le joueur 0 calculé dans cette arène. On pose $B=U_0\setminus L$. Si $B$ est non vide, il induit une arène.

Dans $H$, depuis $B\cap S_0$ tous les successeurs restent dans $B$. Depuis $B\cap S_1$, au moins un y reste. Une stratégie gagnante du joueur 1 dans cette sous-arène serait aussi gagnante dans $H$ depuis le même sommet, puisque le joueur 1 peut maintenir la partie dans $B$.

Or aucun sommet de $H$ ne lui est gagnant. Comme toutes les couleurs de $B$ sont strictement inférieures à $k$, l'hypothèse d'induction donne **une stratégie du joueur 0 gagnante sur tout $B$ dans cette sous-arène**. Cela couvre directement le cas $C=\varnothing$, pour lequel $B=U_0$.

On suit cette stratégie sur $B$ et la stratégie de rang décroissant sur $L\setminus C$. En chaque sommet de $C$ du joueur 0, on prend un coup légal dans $H$. Par Q2.17, le joueur 1 ne peut faire sortir la partie de $H$.

Si $C$ est visité infiniment souvent, sa couleur $k$ est maximale et paire.

Si les visites à $C$ sont en nombre fini, on se place après toute visite éventuelle. Dès lors, la partie reste dans $B$, car un passage dans $L\setminus C$ imposerait une nouvelle visite à $C$. Le suffixe dans $B$ est gagnant par induction.

**La stratégie combinée gagne donc depuis $U_0$ dans $G$.**

La construction exploite deux types de suffixes. Si la couleur maximale est vue indéfiniment, aucune couleur plus élevée ne peut intervenir et la parité de $k$ suffit. Si les visites de $C$ cessent, il existe un instant après lequel $L$ ne peut plus être visité, car le rang y force une arrivée en $C$. À partir de cet instant, les décisions coïncident avec celles de la stratégie de la sous-arène.

> [!PIEGE]
> Avant d'appliquer l'induction, vérifier que le complément de l'attracteur est bien une arène. Il faut aussi justifier pourquoi une stratégie gagnante pour le joueur 1 dans cette sous-arène donnerait un gain dans le jeu d'origine. C'est la fermeture sur les coups du joueur 0 dans $H$ qui permet le premier prolongement.

### Q2.19

> [!INDICATION]
> Pour une couleur maximale impaire, reprendre les étapes précédentes avec le joueur auquel cette couleur donne le gain.

#### Solution

On raisonne par induction sur la couleur maximale. Le cas $k=0$ est Q2.16. Si $k$ est pair, sur $U_0$ on utilise Q2.18, et sur $U_1$ la stratégie uniforme du joueur 1 obtenue en Q2.17. Si $k$ est impair, on échange les joueurs dans la construction de Q2.17–2.18 et on prend l'attracteur pour le joueur 1 des sommets de couleur $k$.

Les parties où $k$ revient infiniment souvent sont alors gagnées par ce joueur, et l'induction fournit les stratégies sur la sous-arène de couleurs strictement inférieures à $k$. On obtient dans chaque cas deux régions qui couvrent l'arène et une stratégie positionnelle gagnante sur chacune. **Tout jeu de parité est positionnel.**

> [!METHODE]
> L'hypothèse d'induction parle des jeux de parité dont toutes les couleurs sont strictement plus petites. Dans le cas impair, on conserve les couleurs et la condition de gain et on échange les rôles dans la construction. Le sous-jeu reste donc couvert par la même hypothèse.

### Q2.20

> [!INDICATION]
> Estimer le nombre de stratégies en multipliant le nombre de choix locaux à chaque sommet d'un joueur.

> [!INDICATION]
> Après avoir fixé une stratégie, chercher dans le graphe des coups restants un certificat fini d'une partie perdante.

#### Solution

Pour chaque joueur $\ell$, on énumère ses stratégies positionnelles $f$. Pour chacune, on garde dans le graphe uniquement l'arc choisi par $f$ aux sommets de $S_\ell$ et tous les arcs aux autres sommets.

Pour chaque sommet $v$, on appelle $p$ sa couleur. Si elle est de parité défavorable à $\ell$, on y cherche un retour non trivial dans le sous-graphe qui conserve uniquement les couleurs au plus $p$. On peut parcourir le sous-graphe en sens inverse depuis $v$ et vérifier si un successeur de $v$ y a été atteint. Les boucles réelles sont ainsi prises en compte.

On marque les $v$ pour lesquels le test réussit. Un parcours inverse depuis tous les marqués, cette fois dans le graphe entier des coups compatibles avec $f$, trouve tous les départs qui permettent de les atteindre.

Un tel départ permet une partie perdante compatible avec $f$, en rejoignant un sommet marqué puis en répétant son circuit. Réciproquement, dans une partie perdante, la couleur maximale récurrente $p$ est défavorable. Un sommet $v$ de cette couleur revient infiniment souvent puisque l'arène est finie. Deux visites suffisamment tardives délimitent un retour de $v$ à $v$ sans couleur supérieure à $p$.

Le complément des départs trouvés est donc exactement l'ensemble depuis lequel $f$ garantit le gain.

Pour chaque joueur, on retient une stratégie dont cet ensemble est de cardinal maximal et on renvoie cet ensemble comme $R_\ell$. Q2.19 garantit qu'une stratégie couvre toute la région gagnante de chaque joueur. Les deux régions sont disjointes et couvrent $S$. Aucun départ de la région adverse ne peut appartenir à l'ensemble gagnant d'une stratégie testée, par Q2.2.

Il y a au plus $n^{|S_\ell|}$ stratégies pour le joueur $\ell$. Chaque évaluation effectue au plus $n+1$ parcours de coût $O(n+|A|)$. Avec $|A|\le n^2$, **le coût total est $2^{O(n\log n)}$**.

Le test respecte le « toute $f$-partie » de la définition. On conserve tous les coups adverses, puis on cherche dans ce graphe un préfixe suivi d'un circuit de parité défavorable. Il n'est pas nécessaire d'énumérer les histoires de jeu ni d'imposer à l'adversaire de rejouer toujours le même coup.

> [!METHODE]
> La recherche de retours fonctionne seuil par seuil. Pour une couleur donnée, le circuit doit rester sous ce seuil, tandis que le trajet préliminaire jusqu'au circuit peut passer par n'importe quelle couleur. Deux parcours distincts traduisent ces contraintes.

## Bilan

- **Programmation dynamique et poids.** Savoir définir un état, lui associer un invariant et compter le nombre d'états visités. Refaire Q1.5–1.8 en formulant les deux découpages possibles d'un trajet. Pour Q1.10, distinguer l'attestation d'un cycle négatif et le calcul d'une distance lorsque les poids sont non bornés inférieurement.
- **Parcours et reconstruction.** Revoir la file du parcours en largeur, l'inversion des listes d'adjacence et les pointeurs de parcours. Q1.9 et Q2.4–2.5 montrent comment ces mêmes outils construisent respectivement un trajet et une stratégie.
- **Jeux à information parfaite.** Comparer les deux quantificateurs dans les attracteurs et chercher un rang qui certifie une progression. Refaire Q2.6 et Q2.13 en explicitant le moment où le rang décroît strictement.
- **Objectifs sur les parties infinies.** Pour l'accessibilité répétée et la parité, savoir écarter un préfixe fini et repérer les retours d'une partie. Q2.15 et Q2.18 utilisent cette propriété pour passer d'une stratégie locale à une stratégie valable sur toute une région.
