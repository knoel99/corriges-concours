# Mines-Ponts MPI — Informatique 1 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/29acd3950a3ae270a344b259bfe471bd5ba13da1#diff-afebdc18aed13ab7e6105e2bcf1b8afaf4f951c6a47b0429c7b7fc5375614e84) |

## Présentation du sujet

Le problème demande de choisir, dans un graphe non orienté, des sommets dont le sous-graphe induit maximise le **nombre d’arêtes par sommet**. Ajouter des sommets isolés à un sous-graphe qui contient au moins une arête conserve le nombre d’arêtes et diminue sa densité.

- **Partie I, Q1–Q16.** On programme un parcours en largeur dans un multigraphe orienté. On inverse ensuite une unité le long de chaque chemin trouvé. La difficulté est d’expliquer pourquoi, à l’arrêt, les sommets encore accessibles décrivent une coupe optimale du réseau de départ.
- **Partie II, Q17–Q30.** On passe des listes d’adjacence à un réseau construit pour un seuil de densité. Le calcul de la bordure relie les deux problèmes ; une dichotomie sur des entiers évite tout test approché sur les flottants.
- **Partie III, Q31–Q33.** On renonce à l’exactitude et on retire successivement un sommet de degré minimum. Une orientation des arêtes donne la garantie d’approximation. Des listes de sommets par degré permettent une implantation linéaire.

**Organisation possible des 3 heures :** 70 minutes sur le réseau et sa preuve, 65 minutes sur la réduction et la dichotomie, 35 minutes sur le glouton, 10 minutes de relecture. Les fonctions courtes de Q3–Q8 et Q17–Q21, le double comptage de Q23 et la moyenne de Q31 sont abordables indépendamment des preuves les plus délicates. En particulier, il ne faut pas rester bloqué en Q9 : la propriété demandée y est trop forte, mais on peut établir directement le certificat nécessaire en Q16.

Les programmes sont en C. `H.n` compte les sommets **autres** que la source et le puits, tandis que `G->n` compte tous les sommets du graphe non orienté. On suppose que les indices et les résultats, y compris les multiplicités résiduelles, sont représentables, avec des `int` d’au moins 32 bits. Une densité ou un sous-graphe optimal n’est demandé que pour un graphe ayant au moins un sommet.

## Partie I — Entourage de plus petite bordure

Le réseau est une matrice d’entiers : une case positive fait à la fois office d’arc et de réserve d’occurrences utilisables. Le parcours, lui, ne considère que la distinction entre zéro et strictement positif.

### 1.1 Réseaux

### Q1
> [!INDICATION]
> Imaginer qu’un même `.c` inclut deux en-têtes qui incluent tous deux `network.h`. Suivre la valeur de la macro au fil du prétraitement.

#### Solution

Au premier passage, `NETWORK_H` n’est pas définie : le bloc commençant par `#ifndef NETWORK_H` est donc conservé. La ligne `#define NETWORK_H` définit aussitôt la macro. À une inclusion ultérieure dans la même unité de traduction, le préprocesseur saute le bloc jusqu’au `#endif` de la ligne 23.

C’est une **garde d’inclusion**. Elle empêche notamment de rencontrer deux fois la définition de `struct network_s` au cours de la compilation d’un même `.c`.

> [!PIEGE]
> La garde ne fait pas communiquer deux compilations. Si deux `.c` incluent l’en-tête, chacun en voit le contenu une fois.

### Q2
> [!INDICATION]
> Distinguer trois opérations : rendre un type visible, vérifier un appel de fonction, puis retrouver le code de la fonction appelée.

#### Solution

`network.c` commence par `#include "network.h"`. Le compilateur dispose alors de la définition du type `network` pour définir `H`, et des prototypes pour vérifier que les définitions de fonctions ont les bons types. L’en-tête doit être utilisable seul : en C17, on y inclut `<stdbool.h>` avant les prototypes mentionnant `bool`.

Un autre `.c` qui utilise le réseau inclut **le même en-tête**, mais pas `network.c`. Lors de l’édition de liens, on fournit `network.o` : c’est lui qui contient les définitions.

Un objet `const unsigned int` ne peut pas servir de dimension à un membre de structure en C. De plus, la ligne 6 définit cet objet dans chaque unité de traduction. On écrit les dimensions littéralement et on déclare la constante partagée dans l’en-tête.

```c
extern const unsigned int NMAX;

struct network_s {
    unsigned int n;
    unsigned mu[102][102];
};
```

Le fichier `network.c` contient l’unique définition `const unsigned int NMAX = 102;`, ainsi que `int A[102];` pour le tableau global. La déclaration `extern` permet aux autres fichiers d’utiliser la même constante.

### Q3
> [!INDICATION]
> Ne pas comparer seulement `n` à la longueur d’une ligne de la matrice. Écrire d’abord le numéro du dernier sommet qui doit y tenir.

> [!INDICATION]
> La fonction peut être appelée sur un réseau déjà utilisé : l’initialisation statique au lancement du programme ne suffit pas.

#### Solution

Le réseau occupe les indices de 0 à `n+1` inclus. Le plus grand indice physique est `NMAX-1`. Il faut donc `n+1 <= NMAX-1`, soit **`n <= NMAX-2`**. Pour `NMAX = 102`, il reste de la place pour 100 sommets ordinaires, auxquels s’ajoutent les deux sommets distingués.

On renforce explicitement la précondition du sujet. Sans cela, pour `n = NMAX-1`, il n’existe pas de solution respectant à la fois la représentation et la postcondition.

```c
void nw_init(unsigned int n) {
    assert(n <= NMAX - 2);
    H.n = n;
    for (unsigned int u = 0; u < n + 2; u = u + 1)
        for (unsigned int v = 0; v < n + 2; v = v + 1)
            H.mu[u][v] = 0;
}
```

Une autre réparation serait d’agrandir d’une place chacune des dimensions indexées par les sommets, y compris celle de `A`. La suite conserve les tableaux du sujet et la précondition renforcée.

### Q4
> [!INDICATION]
> Que doit-il se passer si l’arc est déjà présent avec une multiplicité de trois ?

#### Solution

Il ne s’agit pas de positionner un booléen de présence, mais d’incrémenter un compteur. La même opération crée la première occurrence à partir de zéro.

```c
void nw_add(int u, int v) {
    assert(H.mu[u][v] < UINT_MAX);
    H.mu[u][v] = H.mu[u][v] + 1;
}
```

L’assertion, avec `UINT_MAX` de `<limits.h>`, protège la représentation si une occurrence supplémentaire n’est pas codable.

### Q5
> [!INDICATION]
> Examiner la valeur de la case juste **avant** la décrémentation, en tenant compte de son type non signé.

#### Solution

```c
void nw_remove(int u, int v) {
    assert(H.mu[u][v] > 0);
    H.mu[u][v] = H.mu[u][v] - 1;
}
```

Une multiplicité de 1 devient 0 : l’arc disparaît sans autre mise à jour. Avec une multiplicité déjà nulle, soustraire 1 en arithmétique non signée produirait une grande valeur au lieu de signaler l’erreur.

### Q6
> [!INDICATION]
> La taille du tableau n’est pas transportée par le paramètre `int *T`. Quelle donnée globale donne la longueur à initialiser ?

#### Solution

```c
void _arr_init(int *T) {
    for (unsigned int v = 0; v < H.n + 2; v = v + 1)
        T[v] = -1;
}
```

Le contrat ne garantit que `H.n+2` cases pour un tableau quelconque passé à cette fonction. Il ne faut donc ni écrire systématiquement `NMAX` cases, ni utiliser `sizeof T`, qui donnerait la taille d’un pointeur.

### Q7
> [!INDICATION]
> Un tableau de pères peut également servir de tableau de visite. Choisir le moment du marquage pour qu’un sommet ne soit jamais mis deux fois en file.

> [!INDICATION]
> Relire l’effet demandé : le booléen concerne le puits, mais le tableau demandé concerne-t-il seulement le chemin vers le puits ?

#### Solution

La file contient les sommets découverts dont la ligne de matrice n’a pas encore été entièrement examinée. On marque un sommet **dès l’enfilage**. La file est lue entre les indices `debut` inclus et `fin` exclu ; on n’a pas besoin de la rendre circulaire, car chaque sommet y entre au plus une fois.

```c
bool _bfs_tree(void) {
    int N = (int)H.n + 2;
    int file[102], debut = 0, fin = 0;
    _arr_init(A);
    for (int v = N; v < (int)NMAX; v = v + 1) A[v] = -1;

    A[0] = 0;
    file[fin] = 0;
    fin = fin + 1;
    while (debut < fin) {
        int u = file[debut];
        debut = debut + 1;
        for (int v = 0; v < N; v = v + 1) {
            if (A[v] == -1 && H.mu[u][v] > 0) {
                A[v] = u;
                file[fin] = v;
                fin = fin + 1;
            }
        }
    }
    return A[N - 1] >= 0;
}
```

**Rappel de cours.** Une file FIFO fait traiter les sommets par distance croissante en nombre d’arcs. À sa première découverte depuis `u`, le sommet `v` reçoit donc un père sur un plus court chemin. La multiplicité ne constitue pas ici une longueur : dix occurrences parallèles donnent toujours un trajet d’un arc. Le parcours examine au plus $(n+2)^2$ cases de matrice.

> [!PIEGE]
> Sortir dès que `t` est découvert suffirait pour un simple test d’existence. Cela pourrait laisser à `-1` le père d’autres sommets pourtant accessibles, contrairement au contrat de `_bfs_tree`.

### 1.2 Déconnexion de la source et du puits

### Q8
> [!INDICATION]
> L’arborescence fournit une information locale sur chaque sommet : comment retrouver le chemin sans chercher les enfants d’un sommet donné ?

#### Solution

Partir du puits et suivre les pères évite toute recherche. Au sommet `v`, l’arc utilisé **dans le sens du chemin** est `A[v] -> v`. On retire une occurrence dans ce sens et on en ajoute une dans l’autre.

```c
void _residue(void) {
    int v = (int)H.n + 1;
    while (v != 0) {
        int u = A[v];
        nw_remove(u, v);
        nw_add(v, u);
        v = u;
    }
}
```

La condition `A[v] > 0` de l’énoncé ne peut pas décrire l’arborescence annoncée : elle supprimerait tous les arcs issus de la racine. La convention cohérente est `v != 0 && A[v] >= 0`. La case `A[0] = 0` marque la racine, pas une boucle du réseau.

### Q9
> [!INDICATION]
> Lorsqu’on emprunte un arc dans un résiduel, on peut consommer une occurrence initiale ou annuler une utilisation précédente. La matrice garde-t-elle la liste des chemins, ou seulement un bilan par couple de sommets ?

> [!INDICATION]
> Tester l’égalité exacte proposée : faire annuler par le second chemin les deux extrémités d’un tronçon du premier chemin, en prenant un raccourci entre elles.

#### Solution

Il faut distinguer **« obtenir $k$ chemins réalisables »** et **« obtenir avec ces chemins exactement la même matrice résiduelle »**. La seconde propriété est fausse.

Voici un réseau entièrement spécifié. Tous les arcs ont multiplicité 1 :

- un chemin $P:s\to a\to b\to x\to c\to d\to t$ ;
- un arc $c\to b$ ;
- un chemin $L$ de $s$ à $d$ de longueur 6 ;
- un chemin $D$ de $a$ à $t$ de longueur 6.

Les intérieurs des deux chemins ajoutés ne rencontrent ni $P$ ni l’autre chemin ajouté. Aucun autre arc n’est présent. Initialement, $P$ a longueur 6, contre au moins 7 pour un trajet par $L$ ou $D$ ; c’est le premier chemin choisi.

Après l’inversion, on ne peut quitter $s$ que par $L$. Arrivé en $d$, on doit revenir en $c$.

Pour gagner $b$, le trajet direct $c\to b$ prend un arc, contre deux par $c\to x\to b$. On emprunte ensuite $b\to a$, puis le chemin $D$ jusqu’au puits. C’est donc bien le **plus court chemin du résiduel**.

Les multiplicités suivantes sont données dans l’ordre initial, après la première inversion, puis après la seconde.

- Pour $a\to b$ et $c\to d$, elles valent successivement $1,0,1$.
- Pour $b\to x$ et $x\to c$, elles valent successivement $1,0,0$.
- Pour $c\to b$, elles valent successivement $1,1,0$.

Supposons qu’une famille de deux chemins **initiaux** explique les multiplicités finales. Elle n’a pas pu emprunter $a\to b$ car l’arc opposé n’existait pas initialement et aucun de ses chemins ne pourrait compenser cette consommation. Or $a\to b$ est l’unique entrée initiale dans $\{b,x,c\}$. La famille ne peut donc pas avoir consommé $b\to x$, dont la multiplicité est pourtant tombée à zéro.

Notons $c_H$ et $c_R$ les matrices initiale et courante, nulles sur les arcs absents. Le bilan $f(u,v)=c_H(u,v)-c_R(u,v)$ est antisymétrique car une inversion modifie deux cases opposées de quantités opposées. Sa partie positive donne des utilisations entières dans les capacités initiales.

L’excédent des utilisations sortantes sur les entrantes vaut $k$ à la source, $-k$ au puits et zéro ailleurs. Tant que l’excédent en $s$ est positif, on peut extraire un chemin vers $t$. Sinon, l’ensemble accessible depuis $s$ par les utilisations positives aurait un excédent positif en l’absence de toute sortie. En retranchant une unité sur le chemin, on peut recommencer.

On obtient ainsi $k$ chemins, **avec éventuellement des cycles restants**. Ici, abandonner le cycle $b\to x\to c\to b$ préserve le nombre de chemins et modifie le résiduel.

> [!METHODE]
> Quand une égalité d’objets paraît plausible, vérifier ce qu’elle impose case par case. Une égalité des valeurs totales ne suffit pas à démontrer l’égalité de deux matrices.

### Q10
> [!INDICATION]
> Choisir comme test de boucle une opération qui laisse déjà le bon tableau `A` lorsqu’elle échoue.

#### Solution

```c
void nw_disconnect(void) {
    while (_bfs_tree())
        _residue();
}
```

À chaque succès, le chemin vers le puits donné par les pères est un plus court chemin ; `_residue` l’inverse. Au premier échec, il n’existe plus de chemin de la source au puits et le dernier parcours a rempli `A` **sur ce réseau final**. Ses arcs d’arborescence se lisent avec la correction d’indice de Q8.

### Q11
> [!INDICATION]
> Plutôt que de compter les arcs du réseau entier, observer les occurrences disponibles autour de la source. Combien de fois un chemin d’arborescence repasse-t-il par sa racine ?

#### Solution

Notons $R$ le réseau courant. Un variant est

$$V(R)=\sum_{v\ne s}c_R(s,v).$$

La première arête orientée du chemin augmentant consomme une occurrence sortant de $s$. Aucun autre arc de ce chemin n’a $s$ pour extrémité : suivre un chemin de l’arbre ne fait pas revenir à la racine. En particulier, l’ajout des occurrences inverses ne crée aucune sortie de $s$.

Le variant **perd exactement une unité** à chaque tour et reste un entier naturel. Il ne peut donc y avoir plus de tours que sa valeur initiale. Les parcours et les remontées dans l’arbre étant eux-mêmes finis, `nw_disconnect` termine.

> [!PIEGE]
> La somme de **toutes** les multiplicités est conservée : à chaque retrait correspond un ajout. Ce n’est pas un variant strictement décroissant.

### 1.3 Optimalité

### Q12
> [!INDICATION]
> Suivre un chemin en ne regardant que le côté de la coupe sur lequel se trouve le sommet courant. Repérer un passage obligé.

#### Solution

Le chemin commence dans $S$ et se termine hors de $S$. On peut donc lui associer son **premier arc sortant** de $S$. Il y a $k$ choix d’un tel arc, comptés avec répétitions. Un arc $e$ reçoit au plus $\mu(e)$ choix, puisque la famille des chemins respecte sa multiplicité. Donc

$$\boxed{k\leq \sum_{e\in\partial S}\mu(e)}.$$

Il n’est pas nécessaire de supposer qu’un chemin quelconque ne traverse qu’une fois la coupe. Pour cette borne, sa première sortie suffit.

### Q13
> [!INDICATION]
> Un sommet de $S_0$ est accessible. Que pourrait-on conclure sur l’extrémité d’une occurrence résiduelle qui en partirait ?

#### Solution

Prenons $u\in S_0$ et $v\notin S_0$. Si une occurrence de $u\to v$ était encore disponible, on prolongerait jusqu’à $v$ un chemin de la source à $u$.

La multiplicité résiduelle de $u\to v$ est donc nulle.

Notons $h(u,v)$ le nombre de chemins de $\Pi_0$ qui utilisent $u\to v$, avec zéro pour un arc absent. L’égalité de multiplicité résiduelle s’écrit

$$0=\bigl(c_H(u,v)-h(u,v)\bigr)+h(v,u).$$

La parenthèse est positive ou nulle par réalisabilité ; le second terme est un entier naturel. La parenthèse est donc nulle. **Toutes les occurrences initiales de $u\to v$ sont utilisées.**

### Q14
> [!INDICATION]
> Dans la même égalité de multiplicité, interpréter cette fois le terme provenant des utilisations dans le sens opposé.

#### Solution

La somme des deux termes positifs ou nuls de Q13 étant nulle, on a aussi **$h(v,u)=0$**. Autrement dit, aucun chemin de $\Pi_0$ n’utilise un arc entrant dans $S_0$ depuis l’extérieur. Un tel passage rendrait disponible dans le résiduel le passage opposé de $u$ vers $v$.

### Q15
> [!INDICATION]
> Compter les franchissements sortants une fois par chemin, puis une fois par occurrence d’arc.

#### Solution

Un chemin de $\Pi_0$ sort au moins une fois de $S_0$, comme en Q12. En sortir deux fois l’obligerait à y rentrer entre ces deux sorties, ce qu’interdit Q14. Il sort donc **une fois exactement** : le nombre de sorties est $k_0$.

D’autre part, si l’on groupe les mêmes sorties par arc, Q13 dit que leur nombre est toute la multiplicité de la bordure. Les deux comptages donnent

$$\boxed{k_0=\mu(\partial S_0)}.$$

### Q16
> [!INDICATION]
> Pour certifier un minimum, chercher d’abord une borne valable pour tout candidat, puis un candidat qui l’atteint.

> [!INDICATION]
> Pour le programme effectif, comparer la bordure d’un entourage fixé avant et après l’inversion d’un chemin. Compter les sorties avec le signe opposé aux entrées.

#### Solution

Sous l’hypothèse fixée pour Q13–Q16, Q12 donne une borne inférieure $k_0$ pour toutes les bordures, et Q15 montre que $S_0$ l’atteint. Donc **$\sigma(H)=k_0$** et $S_0$ est optimal.

Il reste à justifier que **le programme** donne un tel minimum, sans lui attribuer la propriété fausse de Q9. Pour tout réseau $J$, écrivons

$$C_J(S)=\sum_{u\in S}\sum_{v\notin S} c_J(u,v).$$

À l’inversion d’un chemin, une sortie de $S$ fait perdre une unité à cette somme ; une entrée en fait gagner une. Les passages internes à un côté n’ont pas d’effet. Comme le chemin commence dedans et finit dehors, il y a une sortie de plus que d’entrées. Ainsi, si $R$ est le résiduel obtenu au terme de $k$ augmentations à partir du réseau $H$,

$$\boxed{C_R(S)=C_H(S)-k}$$

pour **chaque** entourage $S$. Toute bordure initiale vaut donc au moins $k$, par positivité des multiplicités finales.

D’après Q10–Q11, le dernier parcours se termine sans atteindre $t$. L’ensemble $S_A$ marqué dans `A` contient $s$, exclut $t$, et aucun arc résiduel n’en sort : le parcours aurait marqué son extrémité. Pour $S_A$, le membre de gauche de l’identité vaut donc zéro. Sa bordure **dans le réseau initial** vaut exactement $k$ : c’est la borne inférieure cherchée.

> [!METHODE]
> Distinguer le lieu de lecture et le lieu d’évaluation du certificat. On **lit** les sommets accessibles dans le résiduel, mais c’est leur bordure **initiale** que l’on minimise.

## Partie II — Algorithme de Goldberg

Le code change de représentation : les arêtes de $G$ sont dans des listes ; les arcs du réseau associé seront dans la matrice `H.mu`. La réduction n’a pas besoin d’approcher une densité en `double` : son seuil est représenté par l’entier $r$.

### 2.1 Densité d’un graphe

### Q17
> [!INDICATION]
> Il faut réserver la structure puis les têtes de listes. Combien de têtes faut-il allouer pour que la dernière ait l’indice `n` ?

#### Solution

Un graphe vide **à $n$ sommets** contient les sommets, mais aucune arête. Chaque tête de liste doit donc être un pointeur nul. Comme l’indice zéro est réservé, on alloue `n+1` têtes.

La macro `SIZE_MAX` de `<stdint.h>` donne la plus grande valeur de `size_t`, le type des tailles en octets. On vérifie que la conversion de `n` conserve sa valeur, puis que le nombre de têtes multiplié par la taille d’une tête tient dans ce type.

```c
graph *gr_create(unsigned int n) {
    graph *G = malloc(sizeof *G);
    assert(G != NULL);
    size_t len = n;
    assert(len == n && len < SIZE_MAX / sizeof *G->neighbours);
    len = len + 1;
    G->n = n;
    G->neighbours = malloc(len * sizeof *G->neighbours);
    assert(G->neighbours != NULL);
    for (size_t v = 0; v < len; v = v + 1)
        G->neighbours[v] = NULL;
    return G;
}
```

> [!METHODE]
> Écrire `sizeof *p` pour réserver un élément pointé par `p`. Ici, `*G` est une structure `graph`, tandis que `*G->neighbours` est une tête de liste, donc un `link *`.

### Q18
> [!INDICATION]
> Dessiner seulement le nouveau premier maillon et l’ancien premier. Quels liens doivent changer si la liste était non vide ?

> [!INDICATION]
> Une insertion dans une liste représente une seule incidence. Tenir compte du caractère non orienté du graphe.

#### Solution

La fonction auxiliaire insère `v` en tête des voisins de `u`. La nouvelle tête n’a pas de prédécesseur ; l’ancienne tête, si elle existe, change de prédécesseur. Il faut **deux maillons distincts** pour chaque arête.

```c
static void add_half(graph *G, int u, int v) {
    link *p = malloc(sizeof *p);
    assert(p != NULL);
    p->node = v;
    p->prev = NULL;
    p->next = G->neighbours[u];
    if (p->next != NULL)
        p->next->prev = p;
    G->neighbours[u] = p;
}

void gr_add(graph *G, int u, int v) {
    assert(u != v);
    for (link *p = G->neighbours[u]; p != NULL; p = p->next)
        if (p->node == v) return;
    add_half(G, u, v);
    add_half(G, v, u);
}
```

Le graphe est simple : si l’arête existe déjà, on ne l’insère pas en double. Quand le contrat d’appel garantit qu’elle est nouvelle, les deux appels à `add_half` suffisent et coûtent ensemble $O(1)$.

### Q19
> [!INDICATION]
> Que représente exactement un maillon de la liste d’indice `v` ?

#### Solution

Chaque maillon désigne un voisin distinct de `v`. Le degré est donc la longueur de cette liste, sans consulter les autres listes.

```c
int degree(graph *G, int v) {
    int d = 0;
    for (link *p = G->neighbours[v]; p != NULL; p = p->next)
        d = d + 1;
    return d;
}
```

Pour un sommet isolé, la tête est `NULL` et la fonction renvoie bien zéro.

### Q20
> [!INDICATION]
> Dans quelles listes retrouvera-t-on une arête fixée si l’on parcourt le tableau tout entier ?

#### Solution

Pour une arête $\{u,v\}$, il existe un maillon dans la liste de `u` et un dans celle de `v`. La somme des degrés vaut donc $2m$. On prend un accumulateur assez large avant de diviser.

```c
int edges(graph *G) {
    uint64_t somme = 0;
    for (unsigned int v = 1; v <= G->n; v = v + 1)
        somme = somme + degree(G, (int)v);
    return (int)(somme / 2);
}
```

Le temps est $O(n+m)$ : il y a $n$ têtes à examiner et $2m$ maillons en tout, et non $n$ listes de longueur systématiquement $n$.

### Q21
> [!INDICATION]
> En C, le type de retour de la fonction suffit-il à rendre réelle une division effectuée entre deux entiers ?

#### Solution

```c
double density(graph *G) {
    assert(G->n > 0);
    return (double)edges(G) / G->n;
}
```

La conversion du numérateur impose la division en flottants. Convertir seulement **après** la division laisserait par exemple la densité d’une arête sur deux sommets égale à zéro au lieu de $1/2$.

### 2.2 Oracle pour le problème de décision

### Q22
> [!INDICATION]
> Séparer les trois familles d’arcs. Les listes représentent-elles déjà les deux sens de chaque arête interne ?

> [!INDICATION]
> La matrice stocke une multiplicité entière dans une case : faut-il vraiment appeler `nw_add` autant de fois qu’il y a d’occurrences ?

#### Solution

On met `H` à zéro, on calcule $m$ et le facteur $q=n^2$, puis on traite une ligne par sommet ordinaire `u`. Le parcours de sa liste suffit à la fois pour remplir les arcs `u -> v` et pour compter le degré de `u`. L’arc `v -> u` sera écrit par la liste de `v`.

```c
void reduce(graph *G, int r) {
    assert(r >= 0);
    nw_init(G->n);
    int n = (int)G->n, m = edges(G);
    uint64_t q = (uint64_t)n * n;
    uint64_t a = q * (unsigned)m;
    assert(a <= UINT_MAX);

    for (int u = 1; u <= n; u = u + 1) {
        int d = 0;
        for (link *p = G->neighbours[u]; p != NULL; p = p->next) {
            H.mu[u][p->node] = (unsigned)q;
            d = d + 1;
        }
        uint64_t b = q * (unsigned)(m - d);
        assert((unsigned)r <= (UINT_MAX - b) / 2);
        H.mu[0][u] = (unsigned)a;
        H.mu[u][n + 1] = (unsigned)b + 2u * (unsigned)r;
    }
}
```

Comme $d\leq m$, la quantité $(m-d)n^2$ est bien positive ou nulle et ne dépasse pas $mn^2$. La dernière assertion vérifie que l’ajout de $2r$ reste représentable. Si une multiplicité requise dépasse `UINT_MAX`, **aucune** implantation ne peut la ranger exactement dans la case `unsigned` prescrite. Enfin, une multiplicité requise égale à zéro laisse simplement la case à zéro, donc ne crée pas d’arc.

> [!PIEGE]
> Le mot « constante » en Q22 ne convient pas à `H` : le réseau est précisément l’objet global que `nw_init`, `reduce` et `_residue` modifient.

### Q23
> [!INDICATION]
> Fixer une arête et chercher sa contribution à la somme des degrés selon qu’elle a zéro, une ou deux extrémités dans $X$.

#### Solution

Une arête entièrement hors de $X$ ne contribue pas ; une arête interne contribue deux fois ; une arête traversante, une fois. Si $b(X)$ est le nombre d’arêtes traversantes, cette partition donne

$$\sum_{v\in X}\deg_G(v)=2|E_X|+b(X).$$

Or $b(X)$ est bien la somme des 1 sur les couples adjacents $u\in X$, $v\notin X$ : chaque arête traversante admet une seule telle écriture. On isole $|E_X|$ et on divise par le nombre, non nul, de sommets de $X$ :

$$\boxed{\delta(G_X)=\frac{\sum_{v\in X}\deg_G(v)-b(X)}{2|X|}}.$$

### Q24
> [!INDICATION]
> Placer successivement la queue d’un arc sortant en $s$, puis dans $X$. Quelles positions de sa tête sont admissibles ?

> [!INDICATION]
> Regrouper tous les termes en $mn^2$ avant de remplacer la somme de degrés grâce à Q23.

#### Solution

Pour $S=\{s\}\cup X$, trois familles d’arcs contribuent à la bordure.

- De $s$ vers $V\setminus X$, il y a $n-|X|$ arcs potentiels de multiplicité $mn^2$.
- De $X$ vers $V\setminus X$, il y a $b(X)$ arcs de multiplicité $n^2$. Chaque arête traversante a une seule orientation sortant de $S$.
- De $X$ vers $t$, chaque sommet $u\in X$ fournit un terme $(m-\deg_G(u))n^2+2r$.

On obtient

$$
\begin{aligned}
C_H(S)
 &= (n-|X|)mn^2+b(X)n^2+\sum_{u\in X}\bigl((m-\deg_G(u))n^2+2r\bigr)\\
 &= mn^3+2r|X|+n^2\left(b(X)-\sum_{u\in X}\deg_G(u)\right)\\
 &= mn^3+2r|X|-2n^2|E_X|.
\end{aligned}
$$

Pour $X$ non vide, on reconnaît $|E_X|=|X|\delta(G_X)$, d’où

$$\boxed{C_H(S)=mn^3+2|X|\bigl(r-n^2\delta(G_X)\bigr)}.$$

Pour $X$ vide, seuls les arcs issus de $s$ contribuent, d’où **$C_H(\{s\})=mn^3$**.

### Q25
> [!INDICATION]
> Tout entourage correspond à un choix de $X$, éventuellement vide. Quel choix fournit une valeur de référence indépendante du seuil ?

#### Solution

La coupe réduite à la source fournit toujours la valeur $mn^3$. Il vient donc $\sigma(H)\leq mn^3$. Cherchons quand cette borne peut être améliorée.

Une amélioration nécessite un $X$ non vide. D’après Q24, le signe de l’écart à $mn^3$ est alors celui de $r-n^2\delta(G_X)$, car $2|X|$ est strictement positif. Il existe donc un entourage de bordure **strictement inférieure** à $mn^3$ exactement quand une densité induite est **strictement supérieure** à $r/n^2$. Cela donne

$$\boxed{\sigma(H)<mn^3\ \Longleftrightarrow\ \rho(G)>r/n^2}.$$

Les seuls autres cas possibles donnent

$$\boxed{\sigma(H)=mn^3\ \Longleftrightarrow\ \rho(G)\leq r/n^2}.$$

> [!PIEGE]
> Si un sous-graphe non vide a exactement la densité seuil, sa coupe peut être à égalité avec celle de $\{s\}$. Cela ne suffit pas à faire répondre « vrai » à l’oracle.

### Q26
> [!INDICATION]
> Reprendre l’identité de Q16 pour l’entourage particulier $\{s\}$. Que mesure sa bordure dans le **dernier** résiduel ?

> [!INDICATION]
> En cas d’égalité avec la bordure de $\{s\}$, il pourrait y avoir plusieurs coupes minimales. Il faut expliquer laquelle est lue par le parcours, pas seulement invoquer l’existence d’une coupe minimale.

#### Solution

Dans le réseau initial, la bordure de $\{s\}$ vaut $mn^3$. Le nombre d’augmentations vaut $\sigma(H)$, par le certificat de Q16. Dans le résiduel final $R$,

$$C_R(\{s\})=mn^3-\sigma(H).$$

- Si la différence est nulle, il n’existe **aucun arc sortant de la source vers un autre sommet**. Même si plusieurs coupes initiales étaient optimales, l’ensemble accessible est exactement $\{s\}$.
- Si la différence est positive, un arc résiduel donne accès à un autre sommet. Ce n’est pas $t$, puisque `nw_disconnect` a terminé. Au moins un sommet de $V$ est donc marqué.

Par Q25, le second cas est exactement celui d’une réponse vraie. En outre, pour la coupe donnée par `A`, la formule de Q24 prouve que sa partie $X$ dans $V$ a bien une densité strictement supérieure au seuil.

```c
bool oracle(graph *G, int r) {
    assert(G->n > 0 && G->n <= NMAX - 2 && r >= 0);
    int n = (int)G->n;
    if (r >= (int64_t)n * n * (n - 1) / 2) return false;

    reduce(G, r);
    nw_disconnect();
    for (int v = 1; v <= n; v = v + 1)
        if (A[v] >= 0)
            return true;
    return false;
}
```

Le premier `if` évite de grands seuils inutiles : sur $j$ sommets, un graphe simple a au plus $j(j-1)/2$ arêtes, donc une densité au plus $(j-1)/2$, elle-même au plus $(n-1)/2$. Ce retour anticipé n’a pas à produire de témoin. **Toute réponse vraie**, en revanche, laisse le témoin dans `A`. On ne calcule à aucun moment $mn^3$ en `int`.

### 2.3 Recherche dichotomique

### Q27
> [!INDICATION]
> Mettre les deux fractions au même dénominateur. Exploiter séparément la nature du numérateur et la taille du dénominateur.

#### Solution

L’énoncé demande de minorer la **distance** entre les deux fractions.

Si les deux fractions sont distinctes, $m_1n_2-m_2n_1$ est un entier non nul, donc de valeur absolue au moins 1. Les deux dénominateurs sont entre 1 et $n$. Ainsi,

$$
\begin{aligned}
\left|\frac{m_1}{n_1}-\frac{m_2}{n_2}\right|
 &=\frac{|m_1n_2-m_2n_1|}{n_1n_2}\\
 &\geq\frac{1}{n_1n_2}\\
 &\geq\frac{1}{n^2}.
\end{aligned}
$$

La preuve ne suppose pas les fractions irréductibles.

### Q28
> [!INDICATION]
> Raisonner par l’absurde en comparant $G_X$ à un sous-graphe optimum. Vérifier que leurs deux couples « nombre d’arêtes, nombre de sommets » sont bien dans $\Delta$.

#### Solution

Le sous-graphe optimum existe car il n’y a qu’un nombre fini d’ensembles non vides de sommets. S’il était strictement plus dense que $G_X$, Q27 s’appliquerait : les deux dénominateurs sont des tailles de parties non vides de $V$ et les numérateurs des nombres d’arêtes compris entre 0 et $m$. On aurait

$$\rho(G)\geq\delta(G_X)+\frac{1}{n^2}.$$

L’optimum lui-même serait donc un sous-graphe interdit par l’hypothèse. **$G_X$ est optimal.**

> [!METHODE]
> Pour transformer une recherche approchée en recherche exacte, il suffit parfois d’une séparation entre les **valeurs admissibles**. Il n’est pas nécessaire que toutes ces valeurs soient des multiples de $1/n^2$.

### Q29
> [!INDICATION]
> Pour un graphe ayant au moins une arête, chercher un seuil entier sûrement vrai et un seuil entier sûrement faux. Que devient la distance entre les seuils lorsqu’ils sont deux entiers consécutifs ?

> [!INDICATION]
> Le dernier test de la boucle pourrait être faux et avoir écrasé le témoin. Prévoir comment rendre le bon tableau en sortie. Traiter aussi le cas où aucun seuil naturel n’est vrai.

#### Solution

Le prédicat testé est $\rho(G)>r/n^2$ : il passe du vrai au faux lorsque $r$ croît. Si le graphe contient une arête, $r=0$ est vrai. La borne sur la densité de Q26 donne un entier faux, $n^2(n-1)/2$.

On maintient deux entiers `lo` et `hi`, **vrai à gauche, faux à droite**. Cela évite de devoir reconnaître une égalité entre flottants. On termine quand il ne reste aucun entier entre les deux bornes.

```c
void binary_search(graph *G) {
    assert(G->n > 0 && G->n <= NMAX - 2);
    int n = (int)G->n;
    if (edges(G) == 0) {
        for (int v = 0; v <= n; v = v + 1) A[v] = 0;
        A[n + 1] = -1;
        return;
    }

    int lo = 0;
    int hi = (int)((int64_t)n * n * (n - 1) / 2);
    while (hi - lo > 1) {
        int mid = lo + (hi - lo) / 2;
        if (oracle(G, mid))
            lo = mid;
        else
            hi = mid;
    }
    (void)oracle(G, lo);
}
```

Quand il n’y a pas d’arête, la valeur optimale est zéro ; marquer **tous les sommets de $V$** donne un optimum non vide. Le contrat de Q29 demande alors un marquage, pas une arborescence.

Dans l’autre cas, le dernier appel est vrai et reconstruit un témoin $X$. On a d’une part $\delta(G_X)>\mathrm{lo}/n^2$ ; d’autre part, la borne fausse donne $\rho(G)\leq(\mathrm{lo}+1)/n^2$. Par conséquent,

$$0\leq\rho(G)-\delta(G_X)<1/n^2.$$

L’écart ne peut pas être strictement positif d’après Q27. L’intervalle entier initial est de longueur $O(n^3)$ et est divisé par deux à l’arrondi près à chaque étape : pour $n\geq2$, **$O(\log n)$ appels à l’oracle** suffisent. On pourrait aussi sauvegarder le tableau de la dernière réponse vraie au lieu de refaire l’appel final.

### Q30
> [!INDICATION]
> Les prototypes d’un côté et les variables globales de l’autre ne se partagent pas de la même manière. Où doit se trouver l’unique réservation de mémoire pour `A` ?

#### Solution

Les deux `.c` incluent `network.h`. Outre les types et prototypes de fonctions, l’en-tête doit permettre au compilateur de typer les expressions `H.mu[u][v]` et `A[v]` de `densest_subgraph.c`. On ajoute, après le type `network` :

```c
extern network H;
extern int A[102];
```

Ces **déclarations** n’allouent pas une seconde matrice ni un second tableau. Les **définitions** restent dans `network.c` :

```c
network H;
int A[102];
```

On utilise la correction de `NMAX` de Q2. Par exemple, `cc -c network.c densest_subgraph.c` produit les deux objets ; on les donne ensuite à l’éditeur de liens avec l’objet du programme principal. Inclure textuellement `network.c` dans le second `.c` irait à l’encontre de cette compilation séparée.

## Partie III — Algorithme de Charikar

On conserve le meilleur des graphes rencontrés au cours des suppressions, pas nécessairement le dernier. Pour analyser cet algorithme, il est utile de voir l’orientation comme une affectation de chaque arête à l’un de ses deux sommets.

### 3.1 Analyse d’un facteur d’approximation

### Q31
> [!INDICATION]
> Si chaque arête orientée dépose un jeton à son sommet d’arrivée, combien de jetons le graphe contient-il au total ?

#### Solution

Il y a exactement un sommet d’arrivée par arête, quelle que soit l’orientation. Donc

$$\sum_{v\in V}\deg^-_{\widehat G}(v)=|E|.$$

Après division par $|V|$, le membre de droite est la densité. Or la moyenne d’une famille non vide ne dépasse pas son maximum. Ainsi,

$$\boxed{\delta(G)\leq\max_{v\in V}\deg^-_{\widehat G}(v)}.$$

> [!PIEGE]
> La somme des degrés **non orientés** vaut $2|E|$. Celle des seuls degrés **entrants** vaut $|E|$. C’est cette différence qui va faire apparaître le facteur d’approximation.

### Q32
> [!INDICATION]
> Les suppressions ont lieu par indices décroissants. Lors de celle de $v_i$, lesquels de ses voisins dans le graphe initial sont encore présents ?

> [!INDICATION]
> Pour comparer le résultat à l’optimum, appliquer Q31 non seulement à $G$, mais au bon sous-graphe avec l’orientation restreinte.

#### Solution

Le graphe $G_i$ est induit par $v_1,\ldots,v_i$. Les arcs dirigés vers $v_i$ viennent des voisins d’indice **plus petit** que $i$ : ce sont précisément ses voisins dans $G_i$. Son degré entrant dans l’orientation globale est donc son degré non orienté au moment où on l’enlève.

Pour $i\geq2$, c’est le minimum des degrés de $G_i$, donc au plus leur moyenne. Pour $i=1$, le degré et la densité valent zéro. Dans tous les cas,

$$
\begin{aligned}
\deg^-_{\widehat G_0}(v_i)
 &=\deg_{G_i}(v_i)\\
 &\leq \frac{2|E(G_i)|}{i}\\
 &=2\delta(G_i).
\end{aligned}
$$

Soit à présent $X$ optimal. Conservons l’orientation des arêtes internes à $X$. Supprimer les arêtes extérieures ne peut qu’abaisser les degrés entrants. Par Q31 appliquée à cette restriction,

$$
\begin{aligned}
\rho(G)
 &\leq\max_{v\in X}\deg^-_{\widehat G_0}(v)\\
 &\leq 2\max_{1\leq i\leq n}\delta(G_i).
\end{aligned}
$$

On a $\delta(\Gamma)=\max_{1\leq i\leq n}\delta(G_i)$. En effet, la boucle teste tous les $G_i$ pour $i\geq2$, tandis que $G_1$, de densité nulle, ne peut améliorer le résultat. Si $n=1$, l’initialisation suffit. Enfin, le résultat est lui-même un sous-graphe induit. Donc

$$\boxed{\rho(G)/2\leq\delta(\Gamma)\leq\rho(G)}.$$

On parle de **facteur d’approximation 2**, ou de garantie de récupérer au moins la moitié de la valeur optimale.

### 3.2 Implémentation optimale

### Q33
> [!INDICATION]
> Une suppression ne change que les degrés des voisins encore présents, et ne les change que d’une unité. Organiser les sommets pour rendre ce déplacement peu coûteux.

> [!INDICATION]
> Comment repérer le premier degré non vide et compter le coût total de ces recherches ? Comment conserver le meilleur graphe rencontré sans le copier à chaque nouveau record ?

#### Solution

**État conservé.** On ne modifie pas les listes d’adjacence initiales. Pour chaque sommet `v`, on conserve `actif[v]`, le degré courant `deg[v]`, et deux liens permettant de retirer `v` en temps constant de la liste de son degré. Les têtes de ces listes sont dans `B[0..n]`. Ces liens de classement sont distincts des liens des listes d’adjacence. En comptant les maillons au départ, on initialise les degrés, les listes `B` et le nombre courant d’arêtes $M$ en $O(n+m)$.

**Une itération à $i$ sommets.**

1. Comparer $M/i$ à la meilleure densité enregistrée. On garde deux entiers $M_*,i_*$, initialement $m,n$. Il suffit du test $M i_*>M_* i$, fait sur des entiers assez larges. Si le test réussit, enregistrer $M,i$ sans copier le graphe.
2. Un indice `p`, initialisé à zéro, est maintenu **inférieur ou égal au plus petit degré actif**. Avancer `p` tant que `B[p]` est vide. En retirer la tête : c’est un sommet de degré minimum. L’enregistrer sous le nom $v_i$.
3. Noter son degré avant suppression. Retrancher ce degré de $M$, car c’est le nombre d’arêtes encore présentes que l’on détruit. Marquer $v_i$ inactif.
4. Parcourir la liste d’adjacence **initiale** de $v_i$. Pour chaque voisin `w` encore actif, lire son degré $d$, le déchaîner de `B[d]`, le placer dans `B[d-1]` et décrémenter `deg[w]`. À chaque déplacement, poser `p = min(p, d-1)` pour conserver la propriété de borne inférieure. Un voisin déjà inactif ne demande aucune mise à jour.

**Restitution.** Après la boucle, le survivant est $v_1$. Au stade du meilleur indice, les sommets présents étaient exactement $v_1,\ldots,v_{i_*}$. Ce préfixe de la numérotation, c’est-à-dire un suffixe de l’ordre chronologique de retrait, reconstruit le résultat. Si l’on veut des listes d’adjacence autonomes, on marque ces sommets et on recopie une seule fois leurs incidences internes.

**Justification du coût.** Les listes d’adjacence sont balayées au plus une fois par sommet retiré : au total, au plus $2m$ maillons. Une arête entraîne une seule décrémentation, lorsque sa première extrémité est supprimée alors que l’autre est active. Les déplacements entre listes d’un degré au suivant coûtent donc $O(m)$ en tout.

Il reste à compter les avances de `p`. Avant une décrémentation, le sommet déplacé a un degré $d\geq p$. Son nouveau degré est donc au moins $p-1$. Ainsi, `p` ne peut descendre que d’un cran par décrémentation. Il y a au plus $m$ pas descendants. Puisque `p` reste entre 0 et $n$, il ne peut faire plus de $m+n$ pas montants.

On obtient ainsi **$O(n+m)$ en temps**, y compris la reconstruction, et **$O(n)$ en mémoire auxiliaire** hors stockage du graphe et de la sortie.

> [!METHODE]
> On peut aussi repartir de zéro à chaque recherche du degré minimum. Si le sommet extrait a pour degré $d$, on teste $d+1$ cases. La somme des degrés à la suppression vaut $m$, car chaque arête est comptée lors de la suppression de sa première extrémité. Cette variante prend donc aussi $O(n+m)$ au total.

## Bilan

Trois arguments de l’épreuve sont particulièrement réutilisables :

- **Certifier un optimum par une égalité.** Une borne pour toutes les coupes et une coupe qui atteint cette borne suffisent. Ici, compter sorties moins entrées sur un chemin est plus fiable que tenter de reconstituer tout l’historique des chemins.
- **Conserver un témoin pendant une recherche.** L’oracle donne davantage qu’un booléen : en cas de succès, son tableau identifie les sommets. Une dichotomie exacte doit préserver ou recalculer ce témoin, et traiter séparément le graphe sans arête.
- **Prouver une complexité totale.** Pour Charikar, chaque arête entraîne une seule mise à jour de degré. Enregistrer l’ordre de suppression et borner le coût cumulé des recherches du degré minimum donne une implantation linéaire.

Pour refaire le sujet, on peut d’abord reprogrammer le parcours en largeur et la dichotomie, puis reprendre sans code les deux certificats : la coupe des sommets accessibles pour Goldberg, et l’orientation restreinte à un optimum pour Charikar.
