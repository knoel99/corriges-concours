# Mines-Ponts MPI — Informatique 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/29acd3950a3ae270a344b259bfe471bd5ba13da1#diff-b480b7615da5f25b4f30fd8071ff5c3ddc3c3eb67535f5f903d3edb2c80d1d8e) |

## Présentation du sujet

L’épreuve dure 3 heures et comporte 33 questions. On construit d’abord un algorithme de coupe minimale dans un réseau, puis on l’utilise pour extraire un sous-graphe induit de densité maximale. La dernière partie donne un algorithme approché en temps linéaire.

On note $c_J(u,v)$ la multiplicité dans un réseau $J$, prolongée par zéro aux arcs absents, et $C_J(S)$ la somme des multiplicités de $S$ vers son complémentaire. Les codes utilisent les types du sujet, avec les corrections de dimension précisées en Q2–Q3. Pour les calculs de densité, le graphe est non vide. On suppose que les indices et les résultats, y compris les multiplicités résiduelles, sont représentables, avec des `int` d’au moins 32 bits.

## Partie I — Entourage de plus petite bordure

### 1.1 Réseaux

### Q1
#### Solution

`#ifndef NETWORK_H` ouvre un bloc traité seulement si la macro `NETWORK_H` n’est pas définie. `#define NETWORK_H` la définit dès le premier passage et `#endif` ferme le bloc. **L’en-tête n’est ainsi traité qu’une fois par unité de traduction**, même s’il est inclus plusieurs fois.

### Q2
#### Solution

Placer `#include "network.h"` en tête de `network.c`. L’en-tête fournit les types et prototypes ; le fichier `.c` définit `H`, `A` et les fonctions. Les clients incluent l’en-tête et sont liés avec le fichier objet `network.o`, sans inclure `network.c`.

En C, l’objet constant de la ligne 6 ne peut pas servir de dimension à un membre de structure. De plus, la ligne le définit dans chaque unité de traduction. Pour conserver la capacité du sujet, on écrit dans l’en-tête les dimensions littérales et la déclaration partagée de `NMAX`.

```c
extern const unsigned int NMAX;

struct network_s {
    unsigned int n;
    unsigned mu[102][102];
};
```

Dans `network.c`, on place l’unique définition `const unsigned int NMAX = 102;` et on déclare le tableau global par `int A[102];`. L’en-tête doit disposer de la définition de `bool`, par exemple en incluant `<stdbool.h>` en C17.

### Q3
#### Solution

L’indice du puits est `n+1`. Avec les tableaux fournis, la précondition nécessaire est donc **`n <= NMAX - 2`**. La seule condition `n < NMAX` autoriserait `n = 101`, donc l’indice 102 dans un tableau dont le dernier indice est 101.

```c
void nw_init(unsigned int n) {
    assert(n <= NMAX - 2);
    H.n = n;
    for (unsigned int u = 0; u < n + 2; u = u + 1)
        for (unsigned int v = 0; v < n + 2; v = v + 1)
            H.mu[u][v] = 0;
}
```

### Q4
#### Solution

`UINT_MAX`, fourni par `<limits.h>`, est la plus grande valeur du type `unsigned`.

```c
void nw_add(int u, int v) {
    assert(H.mu[u][v] < UINT_MAX);
    H.mu[u][v] = H.mu[u][v] + 1;
}
```

### Q5
#### Solution

```c
void nw_remove(int u, int v) {
    assert(H.mu[u][v] > 0);
    H.mu[u][v] = H.mu[u][v] - 1;
}
```

### Q6
#### Solution

```c
void _arr_init(int *T) {
    for (unsigned int v = 0; v < H.n + 2; v = v + 1)
        T[v] = -1;
}
```

### Q7
#### Solution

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
            if (H.mu[u][v] > 0 && A[v] == -1) {
                A[v] = u;
                file[fin] = v;
                fin = fin + 1;
            }
        }
    }
    return A[N - 1] >= 0;
}
```

La première découverte fixe le père sur un plus court chemin. Le parcours est mené jusqu’à épuisement de la file pour marquer **tous** les sommets accessibles.

### 1.2 Déconnexion de la source et du puits

### Q8
#### Solution

Pour décrire les arcs de l’arbre, il faut lire **`v != 0` et `A[v] >= 0`**, car le père d’un enfant de la source vaut zéro.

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

### Q9
#### Solution

**L’égalité de réseaux demandée est fausse en général**, même avec des multiplicités unitaires et des augmentations selon de plus courts chemins.

Considérons le chemin $s\to a\to b\to x\to c\to d\to t$ et l’arc $c\to b$.

Ajoutons un chemin $L$ de $s$ à $d$ et un chemin $D$ de $a$ à $t$, tous deux de longueur 6. Leurs sommets intérieurs sont nouveaux et disjoints. Il n’y a pas d’autres arcs.

1. Le premier plus court chemin est celui affiché, de longueur 6 ; passer par $L$ ou $D$ demande au moins 7 arcs.
2. Dans le résiduel, le plus court chemin emprunte $L$, puis $d\to c\to b\to a$, puis $D$. Entre $c$ et $b$, l’arc direct est plus court que le retour par $x$.

Après ces deux augmentations, la multiplicité de $a\to b$ est revenue à 1, mais celle de $b\to x$ vaut 0.

Une famille de chemins dans le réseau **initial** donnant ce résiduel ne pourrait pas utiliser $a\to b$, puisque $b\to a$ n’existait pas initialement. Elle devrait pourtant utiliser $b\to x$, alors que la seule entrée dans $\{b,x,c\}$ était $a\to b$. C’est impossible.

L’utilisation nette comporte ici le cycle $b\to x\to c\to b$, en plus de deux chemins de $s$ à $t$. Supprimer le cycle conserve le nombre de chemins mais **change le résiduel**.

### Q10
#### Solution

```c
void nw_disconnect(void) {
    while (_bfs_tree())
        _residue();
}
```

Le dernier appel à `_bfs_tree` renvoie `false` et laisse dans `A` l’arborescence résiduelle des sommets accessibles. Comme en Q8, ses arcs sont lus pour `v != 0` et `A[v] >= 0`.

### Q11
#### Solution

Un variant est la somme des multiplicités sortant de la source vers les autres sommets dans le réseau courant, soit $C_H(\{s\})$ avec la valeur courante de `H`. Le chemin de l’arborescence quitte $s$ une fois et n’y revient pas. Son inversion diminue donc cette somme d’exactement 1. **Le variant est entier et reste positif ou nul : la boucle termine.**

### 1.3 Optimalité

### Q12
#### Solution

À chacun des $k$ chemins, associons son premier arc sortant de $S$, qui existe puisque $s\in S$ et $t\notin S$. Un arc $e$ est choisi au plus $\mu(e)$ fois par réalisabilité. En sommant :

$$\boxed{k\leq \mu(\partial S)}$$

### Q13
#### Solution

Notons $h(u,v)$ le nombre d’utilisations de $(u,v)$ par $\Pi_0$.

Fixons $u\in S_0$ et $v\notin S_0$. Il n’existe pas d’arc résiduel $u\to v$, sans quoi $v$ serait accessible. Ainsi,

$$0=c_H(u,v)-h(u,v)+h(v,u).$$

Les deux termes $c_H(u,v)-h(u,v)$ et $h(v,u)$ sont positifs ou nuls. Le premier est donc nul : **toutes les occurrences sortantes sont utilisées**.

### Q14
#### Solution

Le second terme de l’égalité de Q13 est lui aussi nul : **$h(v,u)=0$**. En effet, une utilisation entrante créerait une occurrence résiduelle sortante.

### Q15
#### Solution

Chaque chemin de $\Pi_0$ quitte $S_0$ et, par Q14, n’y revient pas. Il compte donc pour une seule sortie. Par Q13, ces sorties utilisent toute la bordure, d’où

$$\boxed{k_0=\mu(\partial S_0)}.$$

### Q16
#### Solution

Q12 minore toute bordure par $k_0$, et Q15 donne une bordure de cette valeur. Ainsi **$k_0=\sigma(H)$**.

Pour justifier la conclusion algorithmique sans l’assertion erronée de Q9, fixons un entourage quelconque $S$. Sur un chemin de $s$ à $t$, le nombre de sorties de $S$ excède de 1 le nombre d’entrées. Inverser ce chemin diminue donc de 1 la bordure courante de $S$.

Après $k$ augmentations, le réseau final $R$ vérifie

$$C_R(S)=C_H(S)-k,$$

où $H$ désigne ici le réseau **initial**. Ainsi $C_H(S)\geq k$ pour tout entourage. Pour $S_A=\{v\in W:A[v]\geq 0\}$, la bordure résiduelle est nulle par accessibilité, et $t\notin S_A$. Donc $C_H(S_A)=k$ : **$S_A$ est un entourage de plus petite bordure du réseau initial.**

## Partie II — Algorithme de Goldberg

### 2.1 Densité d’un graphe

### Q17
#### Solution

`SIZE_MAX`, fourni par `<stdint.h>`, borne le nombre d’octets que l’on peut passer à `malloc` en un appel. L’assertion contrôle la taille de l’allocation avant de calculer le produit.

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

### Q18
#### Solution

```c
static void add_half(graph *G, int u, int v) {
    link *p = malloc(sizeof *p);
    assert(p != NULL);
    p->node = v;
    p->prev = NULL;
    p->next = G->neighbours[u];
    if (p->next != NULL) p->next->prev = p;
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

Le test de présence peut être omis si l’arête est supposée absente avant l’appel.

### Q19
#### Solution

```c
int degree(graph *G, int v) {
    int d = 0;
    for (link *p = G->neighbours[v]; p != NULL; p = p->next)
        d = d + 1;
    return d;
}
```

### Q20
#### Solution

```c
int edges(graph *G) {
    uint64_t somme = 0;
    for (unsigned int v = 1; v <= G->n; v = v + 1)
        somme = somme + degree(G, (int)v);
    return (int)(somme / 2);
}
```

Chaque arête contribue à deux degrés.

### Q21
#### Solution

```c
double density(graph *G) {
    assert(G->n > 0);
    return (double)edges(G) / G->n;
}
```

### 2.2 Oracle pour le problème de décision

### Q22
#### Solution

`H` est une **variable** globale. On remplit directement sa matrice ; une multiplicité nulle code une absence d’arc. Les assertions de capacité vérifient que le réseau demandé tient dans les champs `unsigned`.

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

### Q23
#### Solution

Notons $b(X)$ le nombre d’arêtes ayant exactement une extrémité dans $X$. La somme des degrés dans $G$ des sommets de $X$ compte chaque arête interne deux fois et chaque arête traversante une fois :

$$\sum_{v\in X}\deg_G(v)=2|E_X|+b(X).$$

Ainsi, pour $X\ne\varnothing$,

$$\boxed{\delta(G_X)=\frac{\sum_{v\in X}\deg_G(v)-b(X)}{2|X|}}.$$

### Q24
#### Solution

Depuis $s$, les arcs de la bordure vont vers $V\setminus X$. Depuis $X$, ils vont soit vers $V\setminus X$, soit vers $t$.

D’où, par Q23,

$$
\begin{aligned}
C_H(S)
 &= (n-|X|)mn^2+n^2b(X)+\sum_{u\in X}\bigl((m-\deg_G(u))n^2+2r\bigr)\\
 &= mn^3+2r|X|-2n^2|E_X|.
\end{aligned}
$$

Pour $X$ non vide,

$$\boxed{\mu(\partial S)=mn^3+2|X|\bigl(r-n^2\delta(G_X)\bigr)}.$$

Pour $X=\varnothing$, seuls les $n$ arcs potentiels de la source interviennent : **$\mu(\partial\{s\})=mn^3$**.

### Q25
#### Solution

L’entourage $\{s\}$ donne $\sigma(H)\leq mn^3$. Avoir strictement moins équivaut à l’existence d’un entourage $\{s\}\cup X$, avec $X$ non vide, dont le terme correctif de Q24 est négatif. Ainsi,

$$\boxed{\sigma(H)<mn^3\ \Longleftrightarrow\ \rho(G)>r/n^2}.$$

Par complémentarité,

$$\boxed{\sigma(H)=mn^3\ \Longleftrightarrow\ \rho(G)\leq r/n^2}.$$

### Q26
#### Solution

```c
bool oracle(graph *G, int r) {
    assert(G->n > 0 && G->n <= NMAX - 2 && r >= 0);
    int n = (int)G->n;
    if (r >= (int64_t)n * n * (n - 1) / 2) return false;
    reduce(G, r);
    nw_disconnect();
    for (int v = 1; v <= n; v = v + 1)
        if (A[v] >= 0) return true;
    return false;
}
```

Le test préalable est licite : tout sous-graphe induit a une densité au plus $(n-1)/2$. Il évite de construire des multiplicités inutiles pour de très grands seuils.

Après déconnexion, le nombre d’augmentations vaut $\sigma(H)$ par Q16. La bordure résiduelle de $\{s\}$ vaut donc $mn^3-\sigma(H)$. Si elle est nulle, seule la source est accessible. Si elle est positive, un autre sommet est accessible et ce n’est pas $t$. **Le test sur `A` décide donc l’inégalité stricte de Q25.** En cas de réponse vraie, les sommets de $V$ ainsi marqués forment, par Q24, un témoin de densité strictement supérieure au seuil.

### 2.3 Recherche dichotomique

### Q27
#### Solution

Pour deux fractions distinctes, le numérateur de la différence réduite au même dénominateur est un entier non nul. Ainsi,

$$
\begin{aligned}
\left|\frac{m_1}{n_1}-\frac{m_2}{n_2}\right|
 &=\frac{|m_1n_2-m_2n_1|}{n_1n_2}\\
 &\geq\frac{1}{n^2}.
\end{aligned}
$$

### Q28
#### Solution

Si $G_X$ n’était pas optimal, un optimum aurait une densité strictement plus grande. Les deux densités étant des fractions de $\Delta$, Q27 donnerait $\rho(G)\geq\delta(G_X)+1/n^2$, ce qui contredit l’hypothèse. Donc **$\delta(G_X)=\rho(G)$**.

### Q29
#### Solution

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
        if (oracle(G, mid)) lo = mid;
        else hi = mid;
    }
    (void)oracle(G, lo);
}
```

Sans arête, $V$ convient. Sinon le seuil `lo` est vrai et `hi` faux, initialement et après chaque itération. À la fin, `hi = lo + 1`.

Le dernier appel sur la borne **vraie** restaure un témoin $X$ tel que $\delta(G_X)>\mathrm{lo}/n^2$, alors que $\rho(G)\leq(\mathrm{lo}+1)/n^2$. L’écart est strictement inférieur à $1/n^2$, donc Q28 donne l’optimalité. Il y a **$O(\log n)$ appels à l’oracle** pour $n\geq 2$.

### Q30
#### Solution

`densest_subgraph.c` inclut `network.h`. Comme il accède à `H` et `A`, ajouter dans cet en-tête, après la définition de `network` et avant `#endif` :

```c
extern network H;
extern int A[102];
```

Conserver les deux définitions, sans `extern`, dans `network.c` uniquement. Compiler séparément les deux `.c` et lier leurs fichiers objets avec celui du programme principal.

## Partie III — Algorithme de Charikar

### 3.1 Analyse d’un facteur d’approximation

### Q31
#### Solution

Chaque arête orientée contribue une unité au degré entrant de son extrémité d’arrivée. La densité est donc la moyenne des degrés entrants, inférieure ou égale à leur maximum :

$$\boxed{\delta(G)\leq \max_{v\in V}\deg^-_{\widehat G}(v)}.$$

### Q32
#### Solution

Les voisins qui envoient un arc vers $v_i$ sont ceux d’indice inférieur à $i$, exactement les voisins encore présents dans $G_i$. Le sommet supprimé est de degré minimum, donc de degré au plus égal à la moyenne :

$$
\begin{aligned}
\deg^-_{\widehat G_0}(v_i)
 &=\deg_{G_i}(v_i)\\
 &\leq 2\delta(G_i).
\end{aligned}
$$

Pour $i=1$, les deux membres sont nuls. Restreignons l’orientation au sous-graphe optimal $G_X$. Ses degrés entrants ne dépassent pas ceux de $\widehat G_0$. Par Q31, sa densité est donc au plus $2\max_i\delta(G_i)$. L’algorithme retient ce maximum, puisque $G_1$, non testé dans la boucle, a densité nulle. Ainsi,

$$\boxed{\tfrac12\rho(G)\leq\delta(\Gamma)\leq\rho(G)}.$$

C’est une **approximation de facteur 2**.

### 3.2 Implémentation optimale

### Q33
#### Solution

Conserver les listes d’adjacence d’origine. Pour chaque sommet, stocker un booléen `actif`, son degré courant et ses deux liens dans une liste de sommets de même degré. Un tableau `B[0..n]` contient les têtes de ces listes. L’initialisation des degrés, des listes et du nombre courant $M$ d’arêtes coûte $O(n+m)$.

- Maintenir un indice `p`, initialement nul, minorant les degrés actifs. Pour extraire un minimum, avancer `p` tant que `B[p]` est vide, puis en retirer un sommet $v_i$ en temps constant.
- Avant la suppression, comparer $M/i$ à la meilleure densité par produits croisés. Ne mémoriser que le meilleur indice $i_*$ et le nombre d’arêtes correspondant, initialement ceux du graphe entier.
- Enregistrer $v_i$, le rendre inactif et retrancher son degré courant de $M$. Parcourir ses voisins d’origine. Pour chaque voisin encore actif de degré $d$, le déplacer de `B[d]` à `B[d-1]` en temps constant, diminuer son degré et poser `p = min(p, d-1)`.
- Numéroter $v_1$ le dernier survivant. Le résultat est induit par **$\{v_1,\ldots,v_{i_*}\}$**. On peut construire ses listes par un seul filtrage final.

Il y a au plus $2m$ maillons d’adjacence examinés et $m$ décrémentations. Comme `p` minore les degrés avant chaque décrémentation, il ne descend alors que d’une case au plus. Il reste entre 0 et $n$ : le total de ses montées est au plus $n$ plus le total de ses descentes. **Le temps total est $O(n+m)$**, et les tables auxiliaires occupent $O(n)$ cases hors graphe et résultat.

## Bilan

La quantité qui certifie la coupe minimale est la perte d’une unité de bordure de **chaque** entourage par augmentation. Elle reste valable malgré le contre-exemple à Q9. La réduction de Goldberg convertit ensuite une comparaison de densité en comparaison de bordure ; la séparation des fractions rend la dichotomie exacte. L’algorithme de Charikar échange l’exactitude contre un temps linéaire, avec une densité garantie au moins égale à la moitié de l’optimum.
