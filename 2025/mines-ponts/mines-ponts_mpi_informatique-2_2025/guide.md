# Mines-Ponts MPI — Informatique 2 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a04d25121cfc0bd27afc9e9580b6ce2753534b34#diff-65cb6f3d54b8ad7f362c0fc59c793335693cf88121026b65b6a73fb39fffc5e9) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/1cee1027011b95ad3d23f3fb45adb0855f4f9f0c#diff-65cb6f3d54b8ad7f362c0fc59c793335693cf88121026b65b6a73fb39fffc5e9) |

## Présentation du sujet

Les deux joueurs marquent des arêtes du même graphe, mais n'ont pas le même objectif. Positus doit construire un chemin de $s$ à $t$ ; pour Minus, il suffit que chaque chemin possible manque d'au moins une arête à la fin de la partie. Cette différence explique aussi bien le choix des structures de données en C que celui des invariants dans les preuves.

| Partie | Travail demandé | Notions à mobiliser |
|---|---|---|
| 1. Le jeu de Shannon, Q1–Q14 | Rendre une partie jouable, puis interroger des résultats de tournois | Pointeurs et listes, union-find, jointures et agrégations SQL |
| 2. Stratégies de jeu, Q15–Q25 | Classer les instances, puis donner à Positus une règle de réponse | Arbre des parties, simulation de stratégie, coupe d'un arbre, invariant |
| 3. Arbres couvrants disjoints, Q26–Q33 | Construire le certificat utilisé par la stratégie | Cycle créé par une insertion, parcours en largeur, échanges, dénombrement des arêtes d'une forêt |

**Gestion possible des quatre heures :** une heure pour la première partie, 1 h 20 pour la deuxième, 1 h 30 pour la troisième et dix minutes de relecture. Les questions Q4–Q9, Q15–Q16 et Q30 sont courtes et ne dépendent pas des preuves difficiles. En fin d'épreuve, on peut utiliser le résultat de Q28 pour chercher Q29 ou Q31, même si l'on n'a pas réussi à justifier tout l'algorithme d'échange.

Pour travailler le sujet, il est utile de dessiner deux arbres de couleurs différentes sur les mêmes sommets. En Q22, on veut **créer** une arête commune : Positus va la prendre. En Q28, on veut au contraire **supprimer** une arête commune pour préparer la position initiale. Confondre ces objectifs conduit à échanger les bonnes arêtes dans le mauvais arbre.

## Partie 1 — Le jeu de Shannon

**1.1 — Implémentation du jeu en langage C**

La liste `gm.adj_arr[u]` ne décrit pas les voisins déjà reliés à `u` par Positus. Elle décrit les voisins vers lesquels un coup est **encore jouable**. Une arête jouée disparaît donc des listes quel que soit le joueur ; seul le coup de Positus modifie éventuellement `gm.cmps`.

### Q1
> [!INDICATION]
> Distinguer l'allocation du tableau des têtes de listes et celle des maillons. Combien de maillons faut-il avant le premier ajout d'arête ?

#### Solution

Les deux tableaux ont une case par sommet, mais pas le même type de case. On initialise chaque liste à vide et chaque sommet comme racine de sa propre composante. Comme pour les autres fonctions d'allocation, on se place dans le cas où la mémoire demandée est disponible.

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

L'expression `sizeof *gm.adj_arr` mesure ici un pointeur vers un maillon, pas un maillon.

### Q2
> [!INDICATION]
> Choisir un emplacement d'insertion dans une liste simplement chaînée qui n'exige pas de la parcourir.

#### Solution

L'ajout en tête est de coût constant. Il faut un maillon pour `v` dans la liste de `u`, et un autre pour `u` dans celle de `v`. On suppose, à la construction du graphe simple, que l'arête à ajouter est nouvelle et que ses extrémités sont distinctes.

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

> [!PIEGE]
> `gm.nm` compte les arêtes, pas les maillons. Deux insertions représentent un seul coup disponible.

### Q3
> [!INDICATION]
> Pour retirer un maillon, identifier le pointeur qu'il faudra réécrire : est-ce toujours le champ `next` d'un autre maillon ?

> [!INDICATION]
> Chercher les deux occurrences avant de modifier les listes. Le chemin d'échec doit laisser le graphe inchangé.

#### Solution

Le pointeur à réécrire est tantôt la tête de liste, tantôt le champ `next` du prédécesseur. Ces deux objets sont de type `link_t *` : on peut prendre leur adresse et traiter les deux cas par la même instruction.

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

Les listes sont distinctes puisque `u != v`. Une suppression réussie coûte au plus un parcours de chacune d'elles, et ne touche pas aux composantes de Positus.

> [!METHODE]
> Pour vérifier une suppression sur liste, essayer mentalement ces trois positions : la tête, le dernier maillon et un élément absent. Ici `arc_slot` donne, dans les trois cas, une adresse utilisable sans déréférencer un pointeur nul.

### Q4
> [!INDICATION]
> Quel test sur un sommet et son parent caractérise la fin d'une remontée dans une forêt union-find ?

#### Solution

Une racine est son propre parent. On change la variable locale `u`, jamais une case du tableau.

```c
int uf_find(int n, int *A, int u) {
    assert(0 <= u && u < n);
    while (A[u] != u)
        u = A[u];
    return u;
}
```

Le paramètre `n` sert uniquement à vérifier l'indice de départ. La durée est proportionnelle au nombre de liens remontés, à une constante près.

> [!PIEGE]
> La compression de chemin est une optimisation classique de `find`, mais elle écrirait dans `A`, ce que la question interdit.

### Q5
> [!INDICATION]
> Si l'on change le parent d'un sommet qui n'est pas racine, que deviennent les sommets de sa classe qui ne sont pas dans son sous-arbre ?

#### Solution

On choisit de relier **les racines**. En faisant de l'une la fille de l'autre, on transporte sa classe entière. Il suffirait aussi de rattacher la racine déplacée à un sommet quelconque de l'autre classe. On ne crée pas de cycle car on ne fait l'affectation que lorsque les deux arbres sont distincts.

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

Grâce au `find` sans écriture, le retour `false` garantit bien que le tableau n'a subi aucune modification.

### Q6
> [!INDICATION]
> Identifier, dans l'état global du jeu, les arguments à passer à la fonction générique de Q4.

#### Solution

C'est le tableau `cmps`, et non le graphe des coups encore possibles, qui représente les classes recherchées.

```c
int gm_find(int u) {
    return uf_find(gm.n, gm.cmps, u);
}
```

### Q7
> [!INDICATION]
> La fonction à écrire a-t-elle besoin de transmettre à son appelant le booléen de Q5 ?

#### Solution

On réunit les deux classes dans le tableau du jeu. Le résultat booléen n'est pas demandé.

```c
void gm_unite(int u, int v) {
    uf_unite(gm.n, gm.cmps, u, v);
}
```

### Q8
> [!INDICATION]
> Traduire l'existence d'un chemin de Positus dans le vocabulaire des classes d'équivalence.

#### Solution

Par définition de `cmps`, deux sommets ont le même représentant exactement lorsqu'ils sont reliés par des arêtes de Positus.

```c
bool has_P_won(void) {
    return gm_find(s) == gm_find(t);
}
```

Comparer directement `gm.cmps[s]` et `gm.cmps[t]` comparerait deux **parents immédiats**. Des sommets d'un même arbre peuvent avoir des parents différents.

### Q9
> [!INDICATION]
> Relire la condition de fin pour Minus. L'absence actuelle de chemin de Positus suffit-elle à terminer la partie ?

#### Solution

Il faut que le plateau soit épuisé **et** que la connexion n'ait pas été établie.

```c
bool has_P_lost(void) {
    return gm.nm == 0 && !has_P_won();
}
```

Ce test reconnaît la défaite au sens des règles. Il ne cherche pas à prédire si un joueur pourrait forcer la victoire depuis une position non terminale.

### Q10
> [!INDICATION]
> Séparer l'opération commune aux deux joueurs de celle qui enregistre les connexions de Positus. Laquelle permet de détecter une arête déjà jouée ?

#### Solution

Si Positus a déjà gagné, on refuse de jouer. Sinon on tente la suppression ; elle échoue notamment si le plateau est épuisé. L'union ne vient qu'après le succès du retrait.

```c
void play_P(int u, int v) {
    if (has_P_won() || !gm_remove(u, v)) {
        assert(false);
        return;
    }
    gm_unite(u, v);
}
```

> [!PIEGE]
> Avec `assert(gm_remove(u, v))`, la suppression elle-même disparaîtrait si les assertions étaient désactivées. Une opération nécessaire au jeu ne doit pas dépendre de l'activation des assertions.

### Q11
> [!INDICATION]
> Se demander ce qui reste vrai des chemins déjà construits par Positus lorsque Minus marque une arête libre.

#### Solution

Tous les chemins acquis restent acquis. Le retrait de la liste des coups possibles est la seule modification à effectuer.

```c
void play_M(int u, int v) {
    if (has_P_won() || !gm_remove(u, v)) {
        assert(false);
        return;
    }
}
```

Comme le tour n'est pas stocké dans `game_t`, l'alternance des appels à `play_P` et `play_M` relève de la boucle qui pilote le jeu.

**1.2 — Étude de tournois en langage SQL**

**Rappel de cours :** une jointure externe gauche conserve une ligne de la table de gauche même en l'absence de correspondance. Dans ce cas, `COUNT(*)` compte cette ligne mais `COUNT(colonne_de_droite)` ne compte pas sa valeur nulle. C'est la différence entre afficher un zéro et fabriquer un match inexistant.

### Q12
> [!INDICATION]
> Partir de la table qui doit déterminer la liste des lignes du résultat, puis choisir une colonne non nulle pour tout véritable match.

#### Solution

On part des tournois, puisqu'il faut une ligne par tournoi. L'identifiant de match est une clé : le compter après jointure donne le nombre de matchs, y compris zéro.

```sql
SELECT tr.TournoiID, COUNT(m.MatchID) AS nb_matchs
FROM Tournois AS tr
LEFT JOIN Matchs AS m ON m.TournoiID = tr.TournoiID
GROUP BY tr.TournoiID;
```

### Q13
> [!INDICATION]
> Il y a deux unités de comptage : un match gagné et un tournoi gagné. Laquelle faut-il traiter en premier ?

> [!INDICATION]
> Construire une table intermédiaire ayant au plus une ligne par tournoi avec vainqueur, avant de revenir à la table des joueurs.

#### Solution

La sous-requête `tot` compte les matchs de chaque tournoi. On regroupe ensuite les matchs par tournoi et par vainqueur pour compter les victoires de chacun. Comme il y a deux joueurs, un joueur gagne le tournoi si le double de son nombre de victoires dépasse le nombre de matchs. Le sujet ne donnant pas de règle de départage, on n'attribue pas de tournoi gagné en cas d'égalité.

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

Ainsi, les deux victoires d'Alice dans le tournoi du 12 décembre donnent **une** ligne dans `g`. Le joueur qui perd tous ses tournois apparaît quand même dans le résultat final.

> [!METHODE]
> Pour contrôler une agrégation en plusieurs étapes, préciser la signification d'une ligne à chacune d'elles : ici « un tournoi et son nombre de matchs », puis « un tournoi et son vainqueur », enfin « un joueur et son total ».

### Q14
> [!INDICATION]
> La colonne du rôle ne concerne que A. Comment retrouver l'identité de Positus dans un match où A était Minus ?

#### Solution

Chaque match a exactement un Positus. On associe à chaque match les identifiants de A et de B. La condition de la jointure gauche retient le joueur A si A était Positus, le joueur B si A était Minus. Elle conserve aussi les joueurs qui n'ont jamais eu ce rôle.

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

Un contrôle possible sur une base complète : la somme des effectifs renvoyés doit être égale au nombre total de matchs, indépendamment de leurs vainqueurs.

## Partie 2 — Stratégies de jeu

**2.1 — Stratégies gagnantes**

On distingue maintenant trois objets : un coup possible, une suite de coups qui a réussi contre un adversaire donné, et une stratégie qui réussit contre **toutes** les réponses possibles.

### Q15
> [!INDICATION]
> Chercher une quantité entière qui évolue de la même manière lorsqu'on joue Positus ou Minus.

#### Solution

Le nombre d'arêtes non marquées est un entier naturel. Chaque coup légal en consomme exactement une, sans jamais en libérer : c'est un variant strictement décroissant. La partie a donc au plus $|E|$ coups.

Une victoire de Positus peut l'arrêter avant cette borne. Si elle n'a pas lieu, toute arête libre permet encore un coup et la partie finit par épuisement ; la règle déclare alors Minus vainqueur. Si Positus connecte les sommets sur la dernière arête, c'est bien lui qui gagne. **Les deux conditions de victoire ne se recouvrent pas et aucun nul n'est possible.**

### Q16
> [!INDICATION]
> Distinguer une règle de décision pour un joueur d'une histoire particulière où ce joueur a gagné.

#### Solution

La position précise les arêtes marquées par chacun et le joueur au trait. Une stratégie **sans mémoire** associe un coup légal à chaque position non terminale où ce joueur doit jouer. Deux historiques qui mènent à la même position donnent donc le même choix. Pour un ordre et un état de départ fixés, elle est gagnante si, en suivant cette règle, le joueur gagne **pour toute suite de choix légaux de l'adversaire**. Présenter une seule partie victorieuse n'établit donc pas l'existence d'une stratégie gagnante.

### Q17
> [!INDICATION]
> Essayer de suivre la stratégie connue dans une partie fictive où Minus commence. Comparer les arêtes de Positus dans les deux parties.

> [!INDICATION]
> Prévoir le cas où la stratégie fictive demande précisément une arête que Positus possède déjà en réalité.

#### Solution

Positus joue une première arête quelconque. Au premier coup réel de Minus commence une partie fictive, initialement vide, où Minus joue premier et où Positus utilise sa stratégie gagnante en second.

On maintient les propriétés suivantes :

- les arêtes de Minus sont identiques dans les deux parties ;
- toutes les arêtes du Positus fictif appartiennent au Positus réel.

Le coup réel de Minus est légal dans la partie fictive, car toute arête marquée fictivement l'est aussi en réalité. Pour la réponse, si l'arête prescrite est libre en réalité, Positus la joue. Sinon elle n'appartient pas à Minus, donc elle appartient déjà au Positus réel. On enregistre la prise prescrite dans la partie fictive et Positus choisit en réalité n'importe quelle autre arête libre. Cela conserve les deux propriétés.

Vérifions le bord de la simulation : si les arêtes réelles s'épuisaient avant la connexion, toutes les arêtes encore libres fictivement seraient déjà des arêtes réelles de Positus. Même en les donnant toutes au Positus fictif, on ne formerait pas de chemin, contrairement à sa stratégie gagnante. Il n'y a donc pas d'échec par manque de coup réel. Au plus tard lorsque la stratégie fictive forme un chemin, l'inclusion assure que ce chemin est réel.

La simulation peut dépendre des coups passés. Pour en tirer une **stratégie sans mémoire**, considérons toutes les positions réelles accessibles par cette règle contre les divers choix de Minus. À chaque position non terminale de Positus ainsi atteinte, gardons le coup prescrit pour un seul des historiques qui y mènent. Ce coup reste dans l'ensemble considéré, tout comme chaque coup légal de Minus. Peu importe le choix fait ailleurs. Par Q15, on aboutit à une position terminale de cet ensemble, donc à une victoire de Positus. **Jouer le premier ne fait pas perdre la garantie de victoire.**

> [!METHODE]
> Dans une simulation de stratégie, il faut deux arguments distincts : les coups de l'adversaire peuvent être recopiés, et le gain obtenu dans la simulation se transfère au jeu réel. Ici les deux résultent de la même inclusion.

### Q18
> [!INDICATION]
> Fixer d'abord l'ordre de jeu et raisonner des feuilles vers la racine de l'arbre des parties. Ensuite seulement, changer l'ordre.

> [!INDICATION]
> Pour un exemple où Positus résiste même au premier coup de Minus, chercher un petit graphe où la perte de l'arête directe laisse plusieurs connexions possibles.

#### Solution

Dans un arbre de jeu fini sans nul, on étiquette chaque feuille par son vainqueur. À un nœud de joueur $J$, s'il existe un fils étiqueté $J$, ce joueur peut le choisir et gagner. Sinon tous les fils sont gagnants pour son adversaire ; celui-ci a donc une réponse gagnante quel que soit le choix de $J$. Cette récurrence étiquette la racine et démontre la détermination du vainqueur à ordre fixé.

Il y a deux ordres, donc quatre combinaisons a priori. Q17 interdit que Positus gagne seulement lorsqu'il joue second. Voici des exemples pour les trois combinaisons restantes ; $xy$ désigne l'arête $\{x,y\}$.

| Graphe | Vainqueur si Positus commence | Vainqueur si Minus commence |
|---|---|---|
| Graphe complet sur $s,t,a,b$ | Positus | Positus |
| Chemin $s-a-t$ | Minus | Minus |
| Graphe réduit à l'arête $st$ | Positus | Minus |

Pour la première ligne, si $st$ est libre, Positus la prend immédiatement. Le seul début délicat est donc Minus sur $st$. Positus répond sur $ab$. Il lui suffit désormais d'une arête de la paire $\{sa,sb\}$ et d'une de la paire $\{ta,tb\}$. Lorsque Minus entame une paire, Positus en prend l'autre arête. Les deux paires seront partagées et $ab$ permet de joindre les deux attaches, même si elles aboutissent à des sommets différents.

Sur le chemin de longueur deux, Positus a besoin des deux arêtes ; Minus s'assure de l'une dès son premier tour. Enfin, sur le graphe à une arête, le premier joueur la marque avant toute réponse possible. **Les trois types existent donc réellement.**

**2.2 — Une stratégie pour Positus**

Un arbre admet deux opérations complémentaires. Si l'on **retire** une arête, on crée deux composantes et on doit traverser leur coupe pour les réunir. Si l'on **ajoute** une arête nouvelle, on crée un cycle et il faut retirer une arête de ce cycle pour retrouver un arbre. Les questions suivantes utilisent successivement ces deux points de vue.

### Q19
> [!INDICATION]
> Retirer d'abord l'arête imposée. Où sont ses deux extrémités dans la forêt obtenue, et par où passe le chemin qui les relie dans l'autre arbre ?

#### Solution

Soit $\alpha=\{x,y\}$. Le retrait de $\alpha$ coupe $T$ en deux composantes, l'une contenant $x$, l'autre $y$ ; un chemin subsistant entre eux donnerait un cycle dans $T$.

Le chemin de $x$ à $y$ dans $T'$ doit passer d'une composante à l'autre. Choisissons une de ses arêtes de traversée $\beta$. Son ajout à la forêt rétablit la connexité sans créer de cycle. On a construit l'arbre
$$(T\setminus\{\alpha\})\cup\{\beta\}.$$

Si $\alpha\notin T'$, l'arête $\beta$ est distincte de $\alpha$ et n'était pas dans $T$. En effet, $\alpha$ était la seule arête de $T$ traversant cette coupe.

Si $\alpha$ est dans les deux arbres, la seule solution peut être de la remettre.

> [!PIEGE]
> L'ordre des opérations ensemblistes est important si $\beta=\alpha$. Avec $T'=T$, la lecture « unir avec $\{\beta\}$, puis enlever $\alpha$ » donne toujours $T\setminus\{\alpha\}$ et la conclusion demandée est fausse. L'échange général s'entend « enlever, puis ajouter ». En Q22, les coups légaux excluront le cas ambigu.

### Q20
> [!INDICATION]
> Dans un arbre enraciné, caractériser par les parents les sommets du côté de la coupe qui ne contient pas la racine.

> [!INDICATION]
> Énumérer les arêtes du second arbre une seule fois, sans confondre la convention `Tprime[0] = 0` avec une arête.

#### Solution

L'arc `alpha` va du fils `a` à son parent `b`. Après coupure, le côté détaché est l'ensemble des descendants de `a`, y compris `a`. Pour tester l'appartenance d'un sommet à ce côté, on remonte ses parents jusqu'à `a` ou jusqu'à 0. Une arête de traversée a deux résultats de test différents.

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

La boucle privilégie un échange non trivial. Si elle n'en trouve pas, Q19 garantit au moins une traversée dans `Tprime`, qui ne peut alors être que l'arête `alpha` écartée par le test `meme_arete`. Le retour est une **arête**, sans orientation exigée dans le second arbre.

Pour un arbre `T` de hauteur $h$, cette version utilise $O(n(h+1))$ opérations et un espace auxiliaire constant. Si l'on dispose de listes d'enfants, on peut aussi marquer une fois tout le sous-arbre détaché, puis tester chaque traversée en temps constant.

### Q21
> [!INDICATION]
> Nommer les deux extrémités de la nouvelle arête selon leur côté de la coupe. Laquelle doit avoir l'autre pour parent ?

> [!INDICATION]
> Dans le sous-arbre détaché, suivre le chemin entre le point de rattachement et l'ancienne racine locale. Penser à sauvegarder chaque ancien parent avant écriture.

#### Solution

Notons `x` l'extrémité intérieure de `beta`, et `pred` l'extrémité extérieure. Le nouveau chemin de `x` vers 0 sort immédiatement par `pred`. Les anciens ancêtres de `x` jusqu'à `a = alpha.first` doivent désormais redescendre ce chemin vers `x`. En revanche, toutes les branches qui y sont attachées gardent leur orientation.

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

L'écriture dans `T[a]` efface l'ancien rattachement `alpha`. Si `x` valait déjà `a` au départ, une seule écriture suffit. Dans tous les cas `T[0]` reste inchangé.

> [!PIEGE]
> Changer seulement le parent de l'extrémité intérieure ne suffit pas en général : on retirerait son ancienne arête de parent, qui n'est pas nécessairement `alpha`.

### Q22
> [!INDICATION]
> Une arête que Minus vient de prendre pouvait-elle être dans l'intersection ? Examiner ensuite la coupe dans l'arbre touché.

#### Solution

Notons $\mathcal I_k$ l'invariant du sujet : les deux arbres sur $U$ ont pour intersection exactement $M_k^+$ et leur union évite $M_k^-$.

Si le coup de Minus est $\alpha\in T_k$, il n'est pas dans $T'_k$, puisque l'intersection était déjà jouée. L'arbre $T'_k$ fournit une arête $\beta$ traversant la coupe de $T_k-\alpha$.

Vérifions **la légalité** de la réponse avant de vérifier l'invariant. L'arête $\beta$ est dans $T'_k$, donc évitée par les anciens coups de Minus. Elle est distincte de $\alpha$, et hors de $T_k$, car aucune autre arête de $T_k$ ne traverse cette coupe. Elle n'est donc pas non plus un ancien coup de Positus.

Positus marque $\beta$, garde $T'_k$ et prend pour autre témoin
$$T_{k+1}=(T_k\setminus\{\alpha\})\cup\{\beta\}.$$
C'est un arbre par Q19. Les anciennes arêtes communes restent communes, et $\beta$ le devient. L'arête $\alpha$ est maintenant hors des deux arbres. Les deux égalités requises sur les marques sont donc satisfaites : **$\mathcal I_{k+1}$ est vraie**, sans changer $U$.

### Q23
> [!INDICATION]
> Si Minus joue en dehors du certificat, ce certificat n'est pas abîmé, mais son intersection doit quand même évoluer. Peut-on préparer une réponse à un autre coup que le coup réel ?

#### Solution

Puisque la partie est en cours, le premier arbre ne peut être tout entier commun aux deux témoins : Positus posséderait alors déjà un chemin entre $s$ et $t$. Les arbres ayant la même taille, on peut choisir $\alpha\in T_k\setminus T'_k$.

Faisons le calcul de Q22 avec $\alpha$ comme **coup supposé** de Minus. Il produit une arête $\beta\in T'_k\setminus T_k$. Le vrai coup de Minus est hors des deux arbres, donc n'a pas pris $\beta$.

Positus peut marquer $\beta$ et remplacer $\alpha$ par $\beta$ dans le premier arbre. Rien n'oblige à marquer $\alpha$ dans le jeu réel : elle cesse seulement d'être utilisée par le certificat. L'intersection contient exactement une nouvelle arête de Positus, et ni l'ancien ni le nouveau marquage de Minus n'atteint l'union. C'est $\mathcal I_{k+1}$.

### Q24
> [!INDICATION]
> Organiser les cas de réponse d'après l'appartenance du coup de Minus aux arbres. Sur le même ensemble de sommets, jusqu'à quelle taille leur intersection peut-elle croître ?

#### Solution

Fixons des témoins de $\mathcal I_{k_0}$. Lorsque $\mathcal I_k$ est vraie, l'intersection compte $k$ arêtes : chaque arbre en contient $|U|-1-k$ hors de l'autre. Elles sont toutes libres. Si Positus n'a pas gagné, les arbres ne sont pas confondus et Minus dispose donc encore d'un coup.

Un coup de Minus dans le premier arbre est traité par Q22 ; un coup dans le second est traité par la même construction en permutant les arbres. Un coup extérieur aux deux relève de Q23. Il n'existe pas de coup légal dans l'intersection, déjà marquée. Tant que la partie n'est pas gagnée par Positus, on dispose ainsi d'une réponse légale et de deux nouveaux témoins sur le même $U$.

L'intersection a initialement $k_0$ arêtes. À chaque réponse, elle en gagne exactement une. Or un arbre sur $U$ n'en contient que $|U|-1$. Quand l'intersection a cette taille, elle est égale aux deux arbres, donc elle relie $s$ à $t$. La connexion a pu se produire avant, mais ne peut se produire plus tard. **Depuis la position donnée, Positus force la victoire en au plus $|U|-1-k_0$ réponses.**

> [!METHODE]
> La préservation d'un invariant ne prouve pas toujours une victoire. Il faut expliquer le progrès mesurable : ici, le nombre d'arêtes que Positus a rendues communes sur un ensemble de sommets qui, lui, ne grandit pas.

### Q25
> [!INDICATION]
> Pour utiliser une stratégie en second sur le graphe augmenté, imaginer un premier coup de Minus qui rende les coups libres identiques à ceux du graphe initial.

#### Solution

Soit $e_*=\{s,t\}$ l'arête qui a été ajoutée. Sur $\widehat G$, Minus commence fictivement en prenant $e_*$. Par hypothèse, $\mathcal I_0$ était vraie au début de cette partie, donc Q24 permet à Positus de répondre puis de gagner.

Sur $G$, Positus joue comme premier coup la réponse à ce coup fictif. On recopie ensuite les coups dans les deux sens : la seule arête qui distingue les plateaux est $e_*$, définitivement indisponible dans la partie simulée. Aucune décision de Minus sur $G$ ne viole donc les règles de la simulation. Le chemin final de Positus ne contient pas $e_*$ et existe bien sur $G$. **Positus y gagne en premier.**

## Partie 3 — Arbres couvrants disjoints

**3.1 — Une condition suffisante pour $\mathcal I_0$**

On raisonne sur les arêtes de $\widehat G$, y compris l'arête ajoutée. Deux arbres sont « éloignés » lorsque la taille $\delta$ de leur intersection est **globalement minimale**, pas seulement lorsqu'un échange isolé paraît incapable de l'améliorer. C'est pourquoi le sujet construit des chaînes d'échanges.

### Q26
> [!INDICATION]
> Ajouter l'arête inutilisée à l'un des arbres. Parmi les arêtes que l'on peut alors retirer, lesquelles ont un effet favorable sur l'intersection ?

#### Solution

Ajouter $\alpha_0$ à $T$ crée l'unique cycle $L_1$. L'arête commune $\alpha_1$ est sur ce cycle. En la retirant, on obtient un nouvel arbre couvrant, donc on peut choisir
$$\widetilde T=(T\setminus\{\alpha_1\})\cup\{\alpha_0\}.$$
On pose $\widetilde T'=T'$. Le bilan des deux arêtes modifiées suffit : $\alpha_1$ passe de deux occurrences à une, et $\alpha_0$ de zéro à une. On a donc **$\delta(\widetilde T,\widetilde T')=\delta(T,T')-1$**.

### Q27
> [!INDICATION]
> Remonter de l'arête commune de $L_2$ à une arête de $L_1$ qui a engendré son cycle. Cette arête est-elle nécessairement différente de la source $\alpha_0$ ?

#### Solution

Choisissons $e\in L_1$ tel que $C(T',e)$ contienne $\alpha_2$. Le cycle est bien défini : les arêtes de $L_1$ sont la source inutilisée et des arêtes de $T$ dont aucune n'est dans $T'$.

- Si $e=\alpha_0$, le deuxième arbre peut directement absorber l'arête inutilisée en abandonnant $\alpha_2$. Le premier arbre ne change pas.
- Si $e\ne\alpha_0$, alors $e$ est utilisée dans $T$ seulement. Puisqu'elle est sur $C(T,\alpha_0)$, on peut la retirer de $T$ en y insérant $\alpha_0$. Elle est maintenant libre.

  On l'insère dans $T'$ à la place de $\alpha_2$, puisque $\alpha_2$ est sur $C(T',e)$.

Chaque remplacement laisse un arbre couvrant. Dans le deuxième cas, l'arête intermédiaire $e$ est toujours utilisée une seule fois, mais par l'autre arbre. Dans les deux cas $\alpha_0$ n'est plus libre et $\alpha_2$ n'est plus commune, sans nouvelle arête commune. **L'amélioration vaut encore une unité.**

### Q28
> [!INDICATION]
> Séparer la question de finitude de la question d'échange. Quelle information conserver, pour chaque arête découverte, sur la façon dont on y est arrivé ?

> [!INDICATION]
> Les cycles sont calculés dans les arbres initiaux, alors que les arbres vont être modifiés. Sur un plus court chemin d'échanges, chercher quel raccourci existerait si un chemin d'arbre utilisé au début contenait une arête à retirer plus tard.

#### Solution

**Lecture de la récurrence.** Notons $D_A(e)$ le chemin dans l'arbre $A$ entre les extrémités de $e$. Lorsque $e\notin A$, le cycle fondamental est $\{e\}\cup D_A(e)$.

Lorsque $e\in A$, le chemin est réduit à $e$ et l'on n'ajoute rien. Ainsi l'opération de développement d'un ensemble $L$ dans $A$ s'écrit sans ambiguïté
$$L\longmapsto L\cup\bigcup_{e\in L\setminus A} C(A,e).$$
On alterne les arbres $T,T'$. Cette écriture garde les arêtes des anciens niveaux, y compris celles qui appartiennent déjà à l'arbre que l'on consulte.

**Si l'on rencontre une arête commune.** Pour préparer les échanges, utilisons un graphe auxiliaire. Ses sommets sont les arêtes de $\widehat G$. Il y a un pas $e\to f$, étiqueté $A$, lorsque $e\notin A$ et $f\in D_A(e)$.

Un tel pas signifie : « dans l'arbre initial $A$, il serait permis d'insérer $e$ en retirant $f$ ». Les nouvelles arêtes de chaque niveau sont obtenues par de tels pas ; une arête commune rencontrée est donc accessible depuis $\alpha_0$.

Choisissons un chemin **le plus court possible** depuis $e_0=\alpha_0$ vers une arête commune, et notons-le $e_0,e_1,\ldots,e_p$. Les $e_i$ sont distinctes.

Pour $0<i<p$, l'arête $e_i$ appartient à un arbre, puisqu'on l'y a découverte, et pas aux deux, sinon on se serait arrêté plus tôt. Notons $A_i$ l'arbre qui étiquette le pas vers $e_i$.

Dans $A_i$ il est prévu de retirer $e_i$ et d'insérer $e_{i-1}$. Exécutons ces opérations **en commençant par la fin du chemin**. Voici pourquoi elles restent valables :

1. Le chemin initial $D_{A_i}(e_{i-1})$ contient $e_i$. Il ne contient aucune $e_j$ pour $j>i$ : le pas direct $e_{i-1}\to e_j$ permettrait de sauter une partie du plus court chemin.
2. Au moment de l'opération $i$, seules des arêtes d'indice $j>i$ ont été retirées. Le chemin initial considéré est donc encore entier dans l'arbre courant. Comme c'est un arbre, il est toujours l'unique chemin entre les deux extrémités.
3. L'arête à insérer était hors de $A_i$ et n'a pas déjà été insérée par une autre opération, les arêtes du chemin choisi étant distinctes. Son insertion recrée donc le cycle voulu et on peut bien le couper par $e_i$.

Au bilan, $e_0$ entre dans un arbre. Chaque arête interne passe de l'arbre où elle a été découverte à l'autre, celui où elle est insérée. La dernière arête était commune et perd une occurrence. Rien d'autre ne change : **$\delta$ diminue de un**.

**Si l'on ne rencontre jamais d'arête commune.** Les niveaux sont tous définis et emboîtés. Une croissance stricte ajoute au moins une arête de $\widehat E$, ensemble fini. Il y a donc un dernier changement, s'il y en a, puis une valeur constante $\Lambda(\alpha_0)$. Cette limite ne contient aucune arête commune. Pour chacune de ses arêtes, elle contient les chemins de **chacun** des deux arbres entre ses extrémités : une fois la suite stationnaire, développer dans l'un ou dans l'autre n'ajoute rien.

> [!PIEGE]
> « Chaque échange est valable dans les arbres initiaux » ne justifie pas une succession d'échanges. Le choix d'un plus court chemin et l'ordre inverse servent précisément à prouver qu'aucune suppression déjà faite n'a détruit le prochain chemin nécessaire.

### Q29
> [!INDICATION]
> Partir du couple éloigné qui omet l'arête distinguée. Lequel des deux cas de Q28 est compatible avec la minimalité ?

> [!INDICATION]
> Sur les sommets touchés par la limite stationnaire, essayer de remplacer chaque arête d'un chemin par le chemin reliant les mêmes extrémités dans le premier arbre, puis dans le second.

#### Solution

Prenons un couple éloigné $T,T'$ qui omet $e_*=\{s,t\}$, comme le permet la définition d'une arête principale. La première branche de Q28 contredirait la minimalité. On dispose donc de $\Lambda(e_*)$, qui évite toutes les arêtes communes.

Soit $U$ l'ensemble des extrémités de ses arêtes. Le graphe $(U,\Lambda(e_*))$ est connexe : on a commencé avec $e_*$, puis chaque développement a ajouté des chemins dont les extrémités étaient déjà dans le graphe. En particulier $s,t\in U$.

Fixons $A=T$. Pour aller d'un sommet de $U$ à un autre, choisissons un chemin dans $\Lambda(e_*)$. Pour chaque arête $e$ de ce chemin, la fermeture de la limite garantit que $D_A(e)$ est encore dans $\Lambda(e_*)$.

En concaténant ces chemins, on obtient une marche n'empruntant que des arêtes de $A\cap\Lambda(e_*)$. Ainsi cette restriction relie tous les sommets de $U$. Comme elle est sans cycle, **c'est un arbre couvrant de $U$**. Le même raisonnement fonctionne pour $A=T'$.

Ces deux arbres n'ont aucune arête commune et, le couple de départ omettant $e_*$, ils n'ont pas besoin de l'arête ajoutée. Le graphe induit par $U$ dans $G$ contient bien toutes leurs arêtes ; il peut naturellement en contenir d'autres. À l'instant initial, il n'y a pas de marques à éviter. **On a démontré $\mathcal I_0$ sur $G$, et a fortiori sur $\widehat G$.**

**3.2 — Recherche des arêtes principales**

On passe d'une seule source inutilisée à l'ensemble de toutes ces sources. Le point important est que les composantes obtenues permettent aussi de **compter** : un arbre ne peut pas y couvrir plus d'arêtes qu'une forêt couvrante.

### Q30
> [!INDICATION]
> Dans un parcours de graphe, quelle arête peut-on mémoriser exactement une fois pour chaque sommet autre que le sommet de départ ?

#### Solution

On peut effectuer un **parcours en largeur**. Initialiser la file avec une racine, la marquer, puis parcourir les listes des sommets défilés. Lorsqu'on rencontre un voisin non marqué, on le marque, on l'enfile et on retient l'arête qui vient de le faire découvrir. La connexité assure que tous les sommets sont visités. Chaque nouveau sommet s'attache par une seule arête aux précédents : on obtient bien un arbre couvrant.

Avec les listes d'adjacence, chaque sommet est enfilé une fois et chaque arc examiné une fois, soit $O(n+|E|)$. Un parcours en profondeur avec la même règle de première découverte convient aussi.

### Q31
> [!INDICATION]
> Sur une composante de $(U,P)$, reprendre l'argument de fermeture de Q29. Combien d'arêtes chaque arbre du couple fixé y utilise-t-il exactement ?

> [!INDICATION]
> Pour un couple concurrent, remplacer « exactement » par une borne issue de l'absence de cycle. Relier enfin les arêtes hors d'un couple à la taille de son intersection.

#### Solution

Le texte du § 3.2 emploie $E$ dans les définitions de $P$, de $c$ et de $\widetilde c_1$, alors que les couples éloignés sont définis sur $\widehat G$. On prend pour les trois définitions le même ensemble d'arêtes que pour les arbres, soit $F=\widehat E$.

L'inclusion de l'arête ajoutée est indispensable. Prenons le graphe complet sur $s,t,a,b,z$ privé de $st$ et de $ab$. Les deux chemins $s-a-z-b-t$ et $b-s-z-t-a$ sont des arbres disjoints qui couvrent ses huit arêtes.

Ils sont donc éloignés aussi dans le graphe augmenté. Si l'on partait des seules arêtes inutilisées de $E$, on trouverait $P$ vide, alors que $st$ est principale puisqu'ils l'omettent.

Ici $U$ désigne les **sommets** incidents aux arêtes de $P$. Comme dans le sujet, $\kappa$ est le nombre de composantes de $(U,P)$ ; posons $r=n_U-\kappa$.

**Comptage pour le couple fixé.** Chaque arête de $P$ appartient à au moins un ensemble stationnaire $\Lambda$. Le chemin de $T$ entre ses extrémités est donc dans $P$, et de même pour $T'$.

Prenons deux sommets d'une même composante de $(U,P)$ : le remplacement de chaque arête d'un chemin joignant ces sommets par son chemin dans $T$ prouve qu'ils sont reliés dans $T\cap P$.

Dans une composante de $v$ sommets, la restriction de $T$ est donc un arbre de $v-1$ arêtes. En sommant sur les composantes, $T\cap P$ compte $r$ arêtes. C'est également le nombre d'arêtes de $T'\cap P$.

Aucun $\Lambda$ ne contient d'arête commune : les $2r$ arêtes ainsi comptées sont distinctes. Par ailleurs toute arête hors des deux arbres est dans $P$, puisqu'elle est la source de sa propre suite. En retranchant des $m_P$ arêtes de $P$ celles couvertes par les arbres, on obtient
$$c=m_P-2r.$$

**Comptage pour un autre couple.** Dans chacune des mêmes composantes, la restriction d'un arbre quelconque reste sans cycle, mais pourrait ne plus être connexe. Elle utilise **au plus** $v-1$ arêtes. Dans tout $P$, les deux arbres concurrents couvrent donc ensemble au plus $2r$ arêtes distinctes. Il en reste au moins $m_P-2r$ hors du couple, rien que dans $P$.

Enfin, dans $F$, chaque arbre couvrant compte $n-1$ arêtes. Par inclusion-exclusion, le nombre total d'arêtes hors d'un couple $(A,B)$ vaut
$$|F|-2(n-1)+|A\cap B|.$$
Tous les couples éloignés ont donc le même nombre total $c$ d'arêtes non couvertes. En particulier, pour le couple éloigné tildé, sa partie non couverte *dans* $P$ vérifie
$$\boxed{c\geq\widetilde c_1\geq m_P-2(n_U-\kappa)}.$$
Les deux extrémités étant égales, les inégalités sont des égalités.

**Pourquoi cela caractérise-t-il les couples éloignés ?** Supposons maintenant, sans hypothèse d'optimalité au départ, qu'à partir de chaque arête non couverte la suite soit stationnaire sans rencontrer d'arête commune. On peut former le même $P$ ; le premier comptage donne la même égalité pour le couple de départ. Le second comptage impose à *tout* couple de laisser au moins $m_P-2r=c$ arêtes non couvertes. Le couple de départ est donc optimal pour le nombre total non couvert, ce qui, par la formule précédente, est équivalent à l'optimalité pour l'intersection. Dans l'autre sens, Q28 excluait déjà le cas d'amélioration pour un couple éloigné.

> [!METHODE]
> Un bon certificat d'optimalité donne à la fois une valeur atteinte par la solution proposée et une borne valable pour toutes les solutions. Ici ce sont l'égalité pour le couple fixé et la borne de forêt pour n'importe quel concurrent.

### Q32
> [!INDICATION]
> Pour une inclusion, exploiter l'égalité entre le nombre total d'arêtes omises et le nombre omis dans $P$. Pour l'autre, chercher à rendre libre une arête accessible.

#### Solution

**Arête principale $\Rightarrow$ appartenance à $P$.** Par définition, il existe un couple éloigné qui omet l'arête principale considérée. Or, pour ce couple, Q31 dit que les $c$ arêtes omises sont déjà toutes comptées dans $P$. L'arête considérée est donc dans $P$.

**Appartenance à $P$ $\Rightarrow$ arête principale.** Soit $f\in P$. Elle a été atteinte depuis une source $\alpha_0$ inutilisée par le couple éloigné de départ. Si elle est elle-même inutilisée, il n'y a rien à faire.

Sinon prenons un plus court chemin du graphe d'échanges allant de $\alpha_0$ à $f$. Tous les pas issus de $\Lambda(\alpha_0)$ y restent, par fermeture sous les chemins des deux arbres. Aucune arête de ce chemin n'est donc commune.

Rejouons la construction à rebours de Q28. La validité des échanges tenait à l'absence de raccourci, pas au caractère commun de l'arête d'arrivée. Seul le **bilan final** change : $f$, utilisée une fois, n'est plus utilisée ; $\alpha_0$, utilisée zéro fois, l'est maintenant une fois. Toutes les arêtes intermédiaires ont seulement changé d'arbre. Ainsi $\delta$ est restée minimale et le nouveau couple omet $f$. C'est exactement ce que signifie « $f$ est principale ».

Le choix du couple éloigné de départ peut modifier les chemins de calcul, mais **il ne modifie pas l'ensemble $P$ obtenu**.

### Q33
> [!INDICATION]
> Pour un couple provisoire, lancer une recherche depuis toutes les arêtes inutilisées. Distinguer ce que certifie la découverte d'une arête commune et ce que certifie l'épuisement de la file.

> [!INDICATION]
> Une fois l'arête spéciale reconnue principale, vérifier si les deux arbres courants l'omettent déjà. Revenir ensuite aux règles de réponse de la partie 2.

#### Solution

Le premier couple n'a pas à être bien choisi : on peut partir de deux copies de l'arbre de Q30, sur le graphe augmenté. Pour ce couple, on construit, explicitement ou à la demande, les pas $e\to f$ de Q28. Il suffit, pour une arête $e$ extérieure à un arbre, de parcourir le chemin entre ses extrémités dans cet arbre. Une recherche en largeur donne les plus courts chemins ; on retient le prédécesseur **et l'étiquette de l'arbre** pour savoir quel échange effectuer.

```text
construire deux arbres couvrants T, T' de G augmenté
répéter :
    mettre en file toutes les arêtes hors des deux arbres
    les marquer visitées, sans prédécesseur
    explorer en largeur le graphe d'échanges pour le couple fixé
    si l'on atteint une arête de T intersection T' :
        remonter les prédécesseurs jusqu'à une source
        appliquer les échanges de la fin du chemin vers la source
        effacer les marques de visite et recommencer
    sinon, quand la file est vide :
        prendre pour P l'ensemble visité, y compris les sources
        terminer la recherche
```

Les marques de visite sont ici celles d'un parcours informatique ; ce ne sont pas des coups de Positus ou de Minus. Tant qu'on atteint une arête commune, on sait diminuer $\delta$ de un. Cet entier est initialement au plus $n-1$, donc le nombre de reprises est fini. Après chaque amélioration il faut bien repartir avec les **nouveaux** arbres, qui peuvent définir d'autres chemins.

À la sortie, aucune source n'atteint l'intersection. Q31 prouve que le couple est éloigné. Pour chaque source, ses niveaux sont accessibles par le parcours, et inversement sa limite est fermée sous tous les pas du parcours. L'ensemble visité depuis toutes les sources est donc exactement la réunion de ces limites. Q32 identifie cette réunion à l'ensemble des arêtes principales.

**Passage à une stratégie effective.** Tester l'appartenance de $e_*=\{s,t\}$ à $P$.

- Si le test réussit et que $e_*$ n'est pas libre dans le couple final, utiliser le chemin d'échanges de Q32 pour la libérer sans perdre l'optimalité.
- Une fois cette arête libre, calculer $\Lambda(e_*)$. Garder, dans chaque arbre, les arêtes de cet ensemble : Q29 donne deux arbres disjoints sur des sommets contenant $s,t$, sans utiliser l'arête artificielle.
- Sur le plateau réel, si Minus prend une arête d'un témoin, trouver la traversée de la coupe dans l'autre arbre, la marquer et mettre le premier arbre à jour. Si Minus joue à l'extérieur, appliquer la réponse à une coupure supposée comme en Q23. Q24 prouve la victoire en second ; Q17 donne aussi une stratégie en premier.

Il faut distinguer ce résultat du cas où l'on aurait seulement trouvé deux arbres disjoints **dans le graphe augmenté**, sans pouvoir se passer de $e_*$. Ce certificat suffit pour jouer Positus **en premier** par Q25.

**Si $e_*\notin P$, comment faire gagner Minus lorsqu'il commence ?** On va remplacer les liaisons à l'intérieur des composantes de $(U,P)$ par des chemins fixes. L'objectif est de conserver une forêt contenant ces chemins, les arêtes de Positus extérieures à $P$ et l'arête ajoutée $e_*$.

Posons $D=T\cap P$. Par Q31, dans chaque composante de $(U,P)$, les arêtes de $D$ relient exactement les mêmes sommets que celles de $T'\cap P$.

On peut donc remplacer dans $T'$ toutes ses arêtes de $P$ par $D$. On conserve la connexité et le nombre d'arêtes, donc un arbre. Les deux arbres ainsi obtenus contiennent tous deux $D$ et couvrent ensemble toutes les arêtes hors de $P$ puisque chaque arête omise est dans $P$.

On garde les liens de $D$ dans les deux arbres, même si Minus les joue sur le plateau. Ces liens fictifs permettent de remplacer toute arête de $P$ par un chemin de mêmes extrémités. Il suffit donc de surveiller les coups de Positus **hors** de $P$.

Faisons comme si Positus venait de prendre $e_*$ dans le graphe augmenté. La réponse de Minus sera son premier coup réel. Après chaque réponse, les deux arbres, devenus éventuellement des forêts, doivent couvrir ensemble toutes les arêtes encore libres hors de $P$ et contenir chacun l'ensemble
$$H=D\cup\{e_*\}\cup(M^+\setminus P),$$
où $M^+$ désigne les coups réels de Positus. Les arêtes de Minus hors de $P$ sont retirées des deux forêts.

1. Si Positus joue hors de $P$, son arête est déjà dans au moins une forêt. C'est vrai dès le coup fictif puisque $e_*\notin P$. Cette forêt contient donc tout le nouvel ensemble $H$, qui reste sans cycle. Un coup dans $P$ laisse $H$ inchangé.
2. Si l'arête jouée hors de $P$ manque à l'autre forêt, on l'y ajoute. Si un cycle apparaît, il contient une arête hors de $H$. Elle est libre, car les seules arêtes de $P$ présentes sont celles de $D$, et aucun ancien coup de Minus hors de $P$ n'est présent. Minus prend cette arête.
3. S'il n'y a aucun cycle à briser, Minus joue une arête libre quelconque, s'il en reste. Dans les deux cas, il retire des deux forêts l'arête qu'il vient de prendre si elle est hors de $P$. Il a ainsi rétabli les propriétés requises.

Même juste après un coup de Positus, $H$ est sans cycle. Supposons qu'il existe un chemin gagnant réel. Remplaçons chaque arête de $P$ de ce chemin par son chemin dans $D$.

On obtient dans $H$ une marche de $s$ à $t$ évitant $e_*$. On pourrait en extraire un chemin simple qui, avec $e_*$, formerait un cycle. La connexion est donc impossible et **Minus gagne par épuisement des arêtes**.

Comme en Q17, on peut fixer une seule réponse par position accessible pour obtenir une stratégie sans mémoire.

**Si Positus commence**, l'échec du test ne suffit pas à désigner le vainqueur. Sur le chemin $s-a-t$ de Q18, Minus gagne même en second. Dans le triangle obtenu par ajout de $st$, deux arbres éloignés couvrent les trois arêtes, donc aucune n'est principale.

Prenons maintenant pour $G$ le graphe complet sur $s,t,a,b$ privé de $st$. Le graphe augmenté a six arêtes, partitionnées en deux arbres, les chemins $s-a-t-b$ et $t-s-b-a$. Tout couple éloigné y est disjoint et utilise les six arêtes : il n'y a aucune arête principale.

Pourtant Positus gagne en premier sur $G$ en prenant $ab$, puis en partageant les deux paires comme en Q18.

Pour obtenir un choix gagnant dans **toute** instance à ordre de jeu imposé, une solution générale, potentiellement coûteuse, reste la remontée de l'arbre des parties de Q18 : dans chaque position gagnante du joueur au trait, on conserve un coup qui lui assure la victoire.

## Bilan

Trois vérifications résument l'épreuve :

1. **Quel objet est représenté ?** Les listes contiennent les arêtes libres, l'union-find représente une relation de connexité et les deux arbres sont des témoins que l'on peut modifier. Retirer une arête d'un témoin n'est pas la jouer sur le plateau.
2. **Pourquoi le coup ou l'échange est-il légal ?** Pendant la partie, on vérifie que l'arête de réponse n'a été marquée par personne. Pendant la recherche des arbres, on vérifie que le chemin utilisé pour un échange existe encore après les échanges précédents.
3. **Qu'est-ce qui prouve la conclusion ?** La croissance de l'intersection force un chemin gagnant dans la partie 2. Dans la partie 3, sa décroissance assure la terminaison des améliorations, mais c'est le comptage par composantes qui prouve l'optimalité du résultat.

Pour reprendre les points difficiles, on peut d'abord refaire Q19 avec un arbre dessiné, implémenter Q21 sur un point de rattachement qui n'est pas la racine détachée, puis reprendre Q28 en distinguant l'ordre de **découverte** des arêtes et l'ordre d'**exécution** des échanges.
