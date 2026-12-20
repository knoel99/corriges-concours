# Mines-Ponts MPI — Informatique 2 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a04d25121cfc0bd27afc9e9580b6ce2753534b34#diff-7f57a6d2a978b9abb68e6efec28b3041b8f9e7a6a623021e3d52630cad49b06f) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1cee1027011b95ad3d23f3fb45adb0855f4f9f0c#diff-7f57a6d2a978b9abb68e6efec28b3041b8f9e7a6a623021e3d52630cad49b06f) |

## Présentation du sujet

Le problème étudie le jeu de Shannon sur un graphe non orienté : Positus cherche à relier $s$ à $t$ avec ses arêtes, Minus cherche à l'en empêcher. Les 33 questions passent de la représentation du jeu en C et des statistiques de tournois en SQL à une stratégie fondée sur deux arbres couvrants, puis à un algorithme de recherche de ces arbres. L'épreuve dure quatre heures, sans calculatrice.

## Partie 1 — Le jeu de Shannon

**1.1 — Implémentation du jeu en langage C**

On reprend les déclarations du sujet. Les allocations sont supposées réussir ; les ajouts d'arêtes servent à construire le graphe simple, avec des arêtes nouvelles à extrémités distinctes.

### Q1
#### Solution

```c
void gm_init(int n) {
    gm.n = n;
    gm.nm = 0;
    gm.adj_arr = malloc(n * sizeof *gm.adj_arr);
    gm.cmps = malloc(n * sizeof *gm.cmps);
    for (int u = 0; u < n; u = u + 1) {
        gm.adj_arr[u] = NULL;
        gm.cmps[u] = u;
    }
}
```

### Q2
#### Solution

`add_arc(u, v)` insère en tête de la liste de `u` un maillon désignant `v`.

```c
void add_arc(int u, int v) {
    link_t *p = malloc(sizeof *p);
    p->node = v;
    p->next = gm.adj_arr[u];
    gm.adj_arr[u] = p;
}

void gm_addedge(int u, int v) {
    add_arc(u, v);
    add_arc(v, u);
    gm.nm = gm.nm + 1;
}
```

### Q3
#### Solution

`arc_slot` renvoie l'adresse du pointeur qui désigne le maillon cherché, ou celle du pointeur nul de fin de liste.

```c
link_t **arc_slot(int u, int v) {
    link_t **p = &gm.adj_arr[u];
    while (*p != NULL && (*p)->node != v)
        p = &(*p)->next;
    return p;
}

bool gm_remove(int u, int v) {
    if (u < 0 || u >= gm.n || v < 0 || v >= gm.n || u == v)
        return false;
    link_t **a = arc_slot(u, v);
    link_t **b = arc_slot(v, u);
    if (*a == NULL || *b == NULL)
        return false;
    link_t *x = *a, *y = *b;
    *a = x->next;
    *b = y->next;
    free(x);
    free(y);
    gm.nm = gm.nm - 1;
    return true;
}
```

### Q4
#### Solution

```c
int uf_find(int n, int *A, int u) {
    assert(0 <= u && u < n);
    while (A[u] != u)
        u = A[u];
    return u;
}
```

### Q5
#### Solution

```c
bool uf_unite(int n, int *A, int u, int v) {
    int ru = uf_find(n, A, u);
    int rv = uf_find(n, A, v);
    if (ru == rv)
        return false;
    A[rv] = ru;
    return true;
}
```

### Q6
#### Solution

```c
int gm_find(int u) {
    return uf_find(gm.n, gm.cmps, u);
}
```

### Q7
#### Solution

```c
void gm_unite(int u, int v) {
    uf_unite(gm.n, gm.cmps, u, v);
}
```

### Q8
#### Solution

```c
bool has_P_won(void) {
    return gm_find(s) == gm_find(t);
}
```

### Q9
#### Solution

```c
bool has_P_lost(void) {
    return gm.nm == 0 && !has_P_won();
}
```

### Q10
#### Solution

```c
void play_P(int u, int v) {
    if (has_P_won() || !gm_remove(u, v)) {
        assert(false);
        return;
    }
    gm_unite(u, v);
}
```

### Q11
#### Solution

```c
void play_M(int u, int v) {
    if (has_P_won() || !gm_remove(u, v)) {
        assert(false);
        return;
    }
}
```

Les fonctions sont appelées au tour du joueur désigné ; `gm` ne contient pas de champ de tour. Dans les deux cas, la suppression est exécutée indépendamment de l'activation des assertions.

**1.2 — Étude de tournois en langage SQL**

### Q12
#### Solution

```sql
SELECT tr.TournoiID, COUNT(m.MatchID) AS nb_matchs
FROM Tournois AS tr
LEFT JOIN Matchs AS m ON m.TournoiID = tr.TournoiID
GROUP BY tr.TournoiID;
```

### Q13
#### Solution

On compte une victoire de tournoi en cas de majorité stricte des matchs gagnés ; une égalité n'attribue pas de victoire.

```sql
SELECT j.JoueurID, j.NomJ, COUNT(g.TournoiID) AS nb_tournois_gagnes
FROM Joueurs AS j
LEFT JOIN (
    SELECT m.TournoiID, m.VainqueurID
    FROM Matchs AS m
    JOIN (
        SELECT TournoiID, COUNT(*) AS nb
        FROM Matchs
        GROUP BY TournoiID
    ) AS tot ON tot.TournoiID = m.TournoiID
    GROUP BY m.TournoiID, m.VainqueurID, tot.nb
    HAVING 2 * COUNT(*) > tot.nb
) AS g ON g.VainqueurID = j.JoueurID
GROUP BY j.JoueurID, j.NomJ;
```

### Q14
#### Solution

```sql
SELECT j.JoueurID, j.NomJ, COUNT(p.MatchID) AS nb_positus
FROM Joueurs AS j
LEFT JOIN (
    SELECT m.MatchID, m.RoleJoueurA, tr.JoueurAID, tr.JoueurBID
    FROM Matchs AS m
    JOIN Tournois AS tr ON tr.TournoiID = m.TournoiID
) AS p ON (p.RoleJoueurA = 'Positus' AND p.JoueurAID = j.JoueurID)
       OR (p.RoleJoueurA = 'Minus' AND p.JoueurBID = j.JoueurID)
GROUP BY j.JoueurID, j.NomJ;
```

## Partie 2 — Stratégies de jeu

**2.1 — Stratégies gagnantes**

### Q15
#### Solution

Le nombre d'arêtes non marquées est un **variant entier naturel**, strictement décrémenté à chaque coup. Il y a donc au plus $|E|$ coups. Si Positus relie $s$ à $t$, il gagne ; sinon les coups se poursuivent jusqu'à épuisement des arêtes et Minus gagne. Ces issues sont exclusives : **il n'y a pas de match nul**.

### Q16
#### Solution

Une stratégie **sans mémoire** associe à chaque position non terminale où le joueur a le trait un coup légal. La position est donnée par les deux ensembles d'arêtes marquées et le joueur au trait. La stratégie est **gagnante** depuis une position donnée si elle assure la victoire quels que soient les coups légaux de l'adversaire.

### Q17
#### Solution

Positus marque d'abord une arête quelconque. Il simule ensuite une partie où Minus a commencé et où lui-même applique sa stratégie gagnante en second. Les arêtes de Minus sont les mêmes dans les deux parties ; les arêtes fictives de Positus sont incluses dans ses arêtes réelles. Tout coup réel de Minus est donc légal dans la simulation.

Si la réponse prescrite est libre, Positus la joue. Si elle lui appartient déjà, il l'enregistre comme réponse fictive et joue en réalité une autre arête libre. L'inclusion est ainsi maintenue. Si le plateau réel s'épuisait sans victoire, toutes les arêtes encore disponibles dans la simulation appartiendraient en réalité à Positus : même en les obtenant toutes, il ne pourrait former de chemin fictif. Cela contredirait sa garantie de victoire. Tout chemin fictif de Positus est aussi réel.

Pour obtenir une stratégie sans mémoire, fixons dans chaque position non terminale accessible au tour de Positus un coup prescrit par la simulation pour l'un des historiques qui y mènent. Ce coup et toute réponse de Minus restent dans l'ensemble des positions accessibles par simulation. Ses seules positions terminales sont gagnantes pour Positus et la partie est finie par Q15. **Positus peut donc gagner en premier.**

### Q18
#### Solution

Pour chaque ordre de jeu, l'arbre des parties est fini et ses feuilles ont un vainqueur. En remontant l'arbre, un nœud est gagnant pour le joueur au trait s'il a un fils gagnant pour lui ; sinon il est gagnant pour l'autre. Il y a donc exactement un joueur muni d'une stratégie gagnante pour chaque ordre. Des quatre combinaisons a priori possibles, Q17 exclut celle où le second joueur gagne pour les deux ordres.

Les trois autres sont réalisées :

- **Toujours Positus :** prendre le graphe complet sur $s,t,a,b$. Positus prend $st$ si cette arête est libre à son premier tour. Si Minus a commencé par $st$, Positus prend $ab$.

  Les quatre arêtes restantes sont groupées par paires $\{sa,sb\}$ et $\{ta,tb\}$. À chaque coup de Minus, Positus prend l'autre arête de la paire entamée. Il relie ainsi $s$ et $t$ à son arête $ab$.
- **Toujours Minus :** sur le chemin $s-a-t$, Minus peut prendre une des deux arêtes dès son premier tour, condamnant l'unique chemin.
- **Toujours le premier :** avec la seule arête $st$, le premier la prend, réalisant son objectif quel que soit son rôle.

**2.2 — Une stratégie pour Positus**

### Q19
#### Solution

Enlever $\alpha$ de $T$ laisse deux composantes. Dans $T'$, le chemin entre les extrémités de $\alpha$ traverse la coupe correspondante. Soit $\beta$ une arête de traversée. Son ajout à la forêt joint les deux composantes sans créer de cycle : **$(T\setminus\{\alpha\})\cup\{\beta\}$ est un arbre couvrant.**

Si $\alpha\notin T'$, l'échange est nécessairement non trivial. Si $\alpha\in T'$, on peut avoir $\beta=\alpha$ : il faut alors comprendre l'échange comme « enlever puis ajouter ». La lecture littérale $(T\cup\{\beta\})\setminus\{\alpha\}$ ne donne pas un énoncé vrai en général : prendre $T'=T$.

### Q20
#### Solution

Pour $\alpha=(a,T[a])$, une composante de la coupe est le sous-arbre de racine $a$. On cherche une arête de $T'$ dont une seule extrémité y appartient. `below(T, u, a)` teste cette appartenance en remontant les parents de `u` jusqu'à `a` ou jusqu'à la racine.

```c
bool below(int *T, int u, int a) {
    while (u != 0 && u != a)
        u = T[u];
    return u == a;
}

pair_t edge_find(int n, int *T, int *Tprime, pair_t alpha) {
    int a = alpha.first, b = alpha.second;
    for (int v = 1; v < n; v = v + 1) {
        int p = Tprime[v];
        bool meme_arete = (v == a && p == b) || (v == b && p == a);
        if (!meme_arete && below(T, v, a) != below(T, p, a)) {
            pair_t beta;
            beta.first = v;
            beta.second = p;
            return beta;
        }
    }
    return alpha;
}
```

Le dernier retour n'est atteint que si $\alpha$ est elle-même l'unique arête de $T'$ traversant la coupe, avec la convention d'échange précisée en Q19.

### Q21
#### Solution

On oriente $\beta$ de son extrémité intérieure au sous-arbre détaché vers son extrémité extérieure. On renverse ensuite les parents du chemin allant de l'extrémité intérieure à `alpha.first`.

```c
void edge_swap(int n, int *T, pair_t alpha, pair_t beta) {
    int a = alpha.first;
    assert(0 < a && a < n);
    int x = beta.first, pred = beta.second;
    if (!below(T, x, a)) {
        x = beta.second;
        pred = beta.first;
    }
    while (true) {
        int old = T[x];
        T[x] = pred;
        if (x == a)
            break;
        pred = x;
        x = old;
    }
}
```

### Q22
#### Solution

Notons $\mathcal I_k$ l'assertion du sujet. Si Minus joue $\alpha\in T_k$, alors $\alpha\notin T'_k$ : l'intersection est déjà marquée par Positus.

Par Q19, une arête $\beta$ de $T'_k$ traverse la coupe de $T_k-\alpha$.

Comme $\alpha\notin T'_k$, elle diffère de $\alpha$, seule arête de $T_k$ à traverser cette coupe : elle est hors de $T_k$, donc non marquée par Positus. Étant dans $T'_k$, elle n'est pas non plus un ancien coup de Minus.

Positus joue $\beta$, conserve $T'_k$ et remplace $T_k$ par $(T_k\setminus\{\alpha\})\cup\{\beta\}$.

L'intersection gagne exactement $\beta$ ; l'union ne contient plus $\alpha$ et évite toujours les anciens coups de Minus. **$\mathcal I_{k+1}$ est vérifiée sur le même $U$.**

### Q23
#### Solution

La partie étant en cours, les deux arbres ne sont pas égaux : sinon leur intersection contiendrait un chemin de $s$ à $t$ déjà marqué par Positus. Ils ont même taille, donc il existe $\alpha\in T_k\setminus T'_k$.

Positus calcule la réponse $\beta$ de Q22 **comme si** Minus avait pris $\alpha$. Le coup réel de Minus étant extérieur aux deux arbres, $\beta$ est libre. Positus marque $\beta$ et effectue le même échange de témoins qu'en Q22. Le coup réel de Minus reste extérieur à leur union et l'intersection est bien $M_{k+1}^+$. **$\mathcal I_{k+1}$ est conservée.**

### Q24
#### Solution

Partant de $\mathcal I_{k_0}$, Positus répond par Q22 si Minus touche l'un des deux arbres, en échangeant leurs rôles si nécessaire, et par Q23 sinon. Tant que Positus n'a pas gagné, $k<|U|-1$. Chacun des deux arbres a alors $|U|-1-k$ arêtes libres hors de l'autre. Minus peut donc encore jouer et les constructions précédentes fournissent une réponse libre.

L'ensemble $U$ reste fixe et l'intersection augmente d'une arête par réponse. Au plus tard lorsqu'elle atteint $|U|-1$ arêtes, elle est tout un arbre couvrant de $U$ et relie $s$ à $t$. **Positus gagne en au plus $|U|-1-k_0$ coups supplémentaires de sa part.**

### Q25
#### Solution

Dans $\widehat G$, on simule comme premier coup de Minus la prise de l'arête ajoutée $e_*=\{s,t\}$. La stratégie de Q24, applicable depuis $\mathcal I_0$, prescrit une réponse de Positus. Celui-ci la joue comme premier coup réel sur $G$. Les arêtes disponibles coïncident désormais dans les deux parties, et le chemin gagnant simulé ne peut utiliser $e_*$, marquée par Minus. **La stratégie simulée fait gagner Positus en premier sur $G$.**

## Partie 3 — Arbres couvrants disjoints

**3.1 — Une condition suffisante pour $\mathcal I_0$**

On travaille sur $\widehat E=E\cup\{\{s,t\}\}$. On note $\delta(T,T')=|T\cap T'|$.

### Q26
#### Solution

Poser $\widetilde T=(T\setminus\{\alpha_1\})\cup\{\alpha_0\}$ et conserver $T'$. On a brisé le cycle de $T+\alpha_0$, donc obtenu un arbre couvrant. L'arête retirée était commune, l'arête ajoutée était hors des deux arbres. Ainsi **$\delta$ diminue de un**.

### Q27
#### Solution

Il existe $e\in L_1$ tel que $\alpha_2\in C(T',e)$. Si $e=\alpha_0$, il suffit de remplacer $\alpha_2$ par $\alpha_0$ dans $T'$.

Sinon $e\in T\setminus T'$ puisque $L_1$ ne contient pas d'arête commune.

Dans $T$, échanger $e$ contre $\alpha_0$ ; dans $T'$, échanger $\alpha_2$ contre $e$.

Chaque arête retirée est sur le cycle créé dans l'arbre concerné. À la fin, $e$ a seulement changé d'arbre et $\alpha_2$ n'est plus commune. **Dans les deux cas, $\delta$ diminue de un.**

### Q28
#### Solution

Pour un arbre $A$, notons $D_A(e)$ le chemin de $A$ entre les extrémités de $e$, identifié à son ensemble d'arêtes.

Le passage au niveau suivant conserve le niveau courant et ajoute ces chemins, alternativement pour $A=T$ et $A=T'$. Si $e\in A$, son chemin se réduit à $e$ : il n'y a pas de cycle à ajouter. C'est le sens croissant de la récurrence.

Construisons un graphe orienté sur les **arêtes** de $\widehat G$. Il a un arc $e\to f$ d'étiquette $A$ si $e\notin A$ et $f\in D_A(e)$. Toute arête apparue dans les niveaux est accessible depuis $\alpha_0$, par construction.

**Cas d'arrêt.** Une arête commune a été atteinte. Dans le graphe orienté, prenons un plus court chemin $e_0=\alpha_0,e_1,\ldots,e_p$ vers une arête commune. Les arêtes intermédiaires appartiennent chacune à un seul arbre. Soit $A_i$ l'étiquette du pas $e_{i-1}\to e_i$. Dans les arbres correspondants, faisons les remplacements $e_i$ par $e_{i-1}$ **dans l'ordre $i=p,p-1,\ldots,1$**.

Ces échanges sont licites : le chemin initial $D_{A_i}(e_{i-1})$ contient $e_i$ et ne contient aucun $e_j$ pour $j>i$, sinon l'arc $e_{i-1}\to e_j$ raccourcirait le chemin choisi.

Lorsqu'on traite $i$, aucune de ses arêtes n'a donc été retirée. Ce chemin est encore le chemin de l'arbre courant et $e_{i-1}$ n'y a pas déjà été insérée, les $e_j$ étant distinctes. On casse bien le cycle par $e_i$.

Finalement, $e_0$ entre dans un seul arbre, chaque arête intermédiaire change d'arbre et $e_p$ perd une de ses deux occurrences. **L'intersection diminue de un.**

**Cas sans arrêt.** Les $L_k$ forment une suite croissante de parties de l'ensemble fini $\widehat E$. Il n'y a qu'un nombre fini de croissances strictes : **la suite est stationnaire**, de valeur notée $\Lambda(\alpha_0)$. Cet ensemble évite $T\cap T'$ et est fermé sous les chemins $D_T$ et $D_{T'}$.

### Q29
#### Solution

Prenons un couple éloigné omettant $e_*=\{s,t\}$. La suite issue de $e_*$ ne peut s'arrêter sur une arête commune, par minimalité et Q28. Soit $U$ l'ensemble des extrémités des arêtes de $\Lambda(e_*)$. Il contient $s,t$. Le graphe de ces arêtes est connexe : on est parti d'une arête et chaque chemin ajouté rattache ses sommets à des sommets déjà présents.

Pour $A=T$ ou $T'$, tout chemin dans $\Lambda(e_*)$ peut être remplacé par une marche de $A\cap\Lambda(e_*)$, en substituant $D_A(e)$ à chaque arête $e$.

Cette restriction est donc connexe sur $U$ et sans cycle. Les deux arbres couvrants ainsi obtenus sont disjoints puisque $\Lambda(e_*)$ évite l'intersection. Aucun n'utilise $e_*$. **Ce sont des témoins de $\mathcal I_0$ même sur le graphe initial $G$.**

**3.2 — Recherche des arêtes principales**

### Q30
#### Solution

Un **parcours en largeur** depuis un sommet, retenant l'arête de première découverte de chaque autre sommet, fournit un arbre couvrant puisque $G$ est connexe. Avec des listes d'adjacence, le coût est $O(n+|E|)$. Un parcours en profondeur convient également.

### Q31
#### Solution

En Q31–Q32, les arbres sont ceux de $\widehat G$. On lit donc $F=\widehat E$ à la place de $E$ dans les définitions de $P$, de $c$ et de $\widetilde c_1$ pour inclure toutes les arêtes susceptibles d'être omises.

Notons $U$ l'ensemble des **sommets** incidents à $P$ et $\kappa$ le nombre de composantes de $(U,P)$. Posons $r=n_U-\kappa$.

Dans chaque composante de $(U,P)$, les arêtes de $T\cap P$ relient tous les sommets : chaque arête de $P$ appartient à un ensemble $\Lambda$ fermé sous les chemins de $T$, et on remplace les arêtes d'un chemin comme en Q29. Il en va de même pour $T'$.

Chacune de ces deux forêts a donc $r$ arêtes. Elles sont disjointes ; toutes les arêtes hors du couple appartiennent à $P$ puisque chacune est une arête initiale $\alpha_0$. Il vient
$$c=m_P-2r.$$

Pour n'importe quel autre couple, chaque arbre utilise dans $P$ au plus $r$ arêtes, par acyclicité sur chaque composante. Il laisse donc avec l'autre arbre au moins $m_P-2r$ arêtes de $P$ hors de leur union. D'autre part, le nombre total d'arêtes hors d'un couple vaut
$$|F|-2(n-1)+\delta(T,T').$$
Ce total est donc le même $c$ pour tout couple éloigné. Pour le couple éloigné tildé, on obtient
$$\boxed{c\geq\widetilde c_1\geq m_P-2(n_U-\kappa)}$$
avec en fait égalité partout.

**Réciproque :** si un couple quelconque donne le cas stationnaire pour toute arête hors de son union, le raisonnement sur ses ensembles $\Lambda$ donne encore $c=m_P-2r$. Tout autre couple laisse au moins ce nombre d'arêtes non couvertes, déjà dans $P$. Le premier minimise donc le nombre total non couvert, donc $\delta$ : **il est éloigné**.

### Q32
#### Solution

Par l'égalité de Q31, les $c$ arêtes omises par un couple éloigné quelconque sont toutes dans $P$. Par définition, **toute arête principale appartient à $P$**.

Inversement, soit $f\in\Lambda(\alpha_0)\subseteq P$ pour un couple éloigné fixé. Si $f=\alpha_0$, elle est déjà omise par ce couple. Sinon, prenons dans le graphe d'échanges de Q28 un plus court chemin de $\alpha_0$ à $f$. Il reste dans $\Lambda(\alpha_0)$ par fermeture ; aucune de ses arêtes n'est commune.

Effectuons les mêmes échanges à rebours qu'en Q28. La preuve par absence de raccourci reste valable. Cette fois, la dernière arête $f$ n'avait qu'une occurrence : elle est libérée, les intermédiaires changent d'arbre et $\alpha_0$ prend une occurrence. L'intersection est inchangée. Un couple encore éloigné omet donc $f$. **$P$ est exactement l'ensemble des arêtes principales.**

### Q33
#### Solution

Appliquer l'algorithme suivant à $\widehat G$. Le parcours du graphe d'échanges s'effectue en largeur depuis toutes les arêtes hors des deux arbres ; on conserve pour chaque découverte son prédécesseur et l'arbre étiquetant le pas.

```text
T, T' <- deux arbres couvrants (ils peuvent être égaux)
répéter :
    sources <- toutes les arêtes hors de T union T'
    explorer depuis sources le graphe d'échanges de Q28
    si une arête commune est atteinte :
        reconstruire un plus court chemin vers une telle arête
        effectuer ses échanges en ordre inverse
        recommencer avec les nouveaux arbres
    sinon :
        P <- ensemble des arêtes visitées, sources comprises
        sortir de la boucle
```

Chaque reprise diminue $\delta$ de un. Dans la branche finale, aucune arête commune n'est accessible ; chaque source donne le cas stationnaire. L'ensemble accessible est la réunion des $\Lambda$ : chaque niveau est accessible et chaque limite est fermée sous tous les pas d'échange. Par Q31 et Q32, **l'ensemble renvoyé est celui des arêtes principales**.

Si $e_*=\{s,t\}\in P$, libérer $e_*$ par Q32 si nécessaire, puis construire les deux arbres de Q29 depuis cette source. Sur $G$, Positus répond à Minus par les échanges de Q22–Q23 jusqu'à la connexion : **il gagne en second et, par Q17, aussi en premier**. Si l'on dispose seulement d'un témoin de $\mathcal I_0$ dans $\widehat G$ utilisant l'arête ajoutée, Q25 donne la stratégie en premier sur $G$.

**Si $e_*\notin P$, Minus gagne en commençant.** Posons $D=T\cap P$. Dans $T'$, remplaçons $T'\cap P$ par $D$. On conserve un arbre car ces deux forêts relient les mêmes composantes et ont même taille par Q31.

Les deux arbres contiennent maintenant $D$ et couvrent ensemble toute arête hors de $P$.

Simulons un premier coup de Positus sur $e_*$. Après chaque réponse de Minus, on veut deux forêts contenant chacune
$$H=D\cup\{e_*\}\cup(M^+\setminus P)$$
et couvrant ensemble toutes les arêtes libres hors de $P$. On garde $D$ à titre fictif, indépendamment des coups réels dans $P$.

Chaque coup de Positus hors de $P$, y compris le coup fictif, appartient déjà à l'une des forêts. Le nouvel ensemble $H$ reste donc sans cycle. On insère cette arête dans l'autre forêt si elle y manque. Si un cycle apparaît, Minus prend une arête du cycle hors de $H$. Elle existe par acyclicité de $H$ et elle est libre puisque les arêtes de Minus hors de $P$ sont retirées des deux forêts à chaque coup.

Sans cycle à briser, notamment après un coup dans $P$, Minus joue une arête libre quelconque s'il en reste. Dans tous les cas il retire des deux forêts l'arête prise si elle est hors de $P$. L'invariant est rétabli.

Tout chemin gagnant de Positus donnerait, en remplaçant ses arêtes de $P$ par des chemins dans $D$, une marche de $s$ à $t$ dans $H$ sans $e_*$. Avec l'arête ajoutée, cela contredirait l'acyclicité de cet ensemble. Par Q15, Minus gagne. Comme en Q17, on peut fixer une seule réponse par position accessible.

Si Positus commence, ce seul test négatif ne tranche pas et on peut toujours appliquer Q18.

## Bilan

Les listes d'adjacence enregistrent les coups encore disponibles, tandis que l'union-find conserve les connexions acquises par Positus. La stratégie fait croître la partie commune de deux arbres témoins ; leur recherche initiale répond à l'objectif opposé, **minimiser** leur intersection. Les chemins d'échanges fournissent soit une amélioration du couple, soit, par stationnarité et comptage, un certificat de minimalité.
