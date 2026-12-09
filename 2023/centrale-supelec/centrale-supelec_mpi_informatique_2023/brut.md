# Centrale-Supélec MPI — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. La partie I (Q1–Q30) porte sur la complexité du voyageur de commerce et sur l'algorithme de Christofides, en C. La partie II (Q31–Q52) étudie deux graphes dont les sommets sont eux-mêmes des arbres ; la programmation est en OCaml.

Pour les tournées, on traite le cas usuel $n\geq 3$. Dans un `Chemin` représentant un circuit, le sommet de départ est répété à la fin. Les codes C utilisent `<stdlib.h>`, les structures et les primitives du sujet ; les allocations sont supposées réussir et les calculs entiers tenir dans les types employés.

## Partie I — Problème du voyageur de commerce

## I.A — Prise en main du problème et appartenance à NP

### Q1
#### Solution

Le circuit **$A,C,B,D,A$ a pour poids 5** : il emprunte les deux diagonales, de poids total $1+2$, et les deux côtés verticaux, de poids total $1+1$. À rotation et inversion près, les seuls autres circuits sont le pourtour, de poids $2+1+3+1=7$, et le circuit formé des diagonales et des côtés horizontaux, de poids $1+2+2+3=8$. Le minimum est donc atteint.

### Q2
#### Solution

On fixe le départ et on permute les $n-1$ autres sommets. Les deux sens décrivent le même circuit non orienté, d'où

$$\boxed{\frac{(n-1)!}{2}\text{ circuits distincts}.}$$

Si l'on distingue les sens, il y en a $(n-1)!$ à départ fixé. En donnant **le poids 1 à chaque arête**, on rend tous les circuits optimaux, de poids $n$.

### Q3
#### Solution

On utilisera les synonymes de types suivants dans toute la partie C.

```c
typedef struct Graphe Graphe;
typedef struct Chemin Chemin;
typedef struct Arete Arete;

int poids_chemin(Graphe g, Chemin c) {
    int p = 0;
    for (int k = 1; k < c.longueur; ++k) {
        int u = c.l_sommets[k-1], v = c.l_sommets[k];
        p += g.adj[u*g.V + v];
    }
    return p;
}
```

Pour un chemin de $L$ sommets, on additionne $L-1$ poids si $L\geq 1$. **Temps $\Theta(L)$ pour $L\geq 1$, espace auxiliaire constant.**

### Q4
#### Solution

Instance : un graphe complet pondéré $G$ et un entier $K$. Question : **existe-t-il un circuit hamiltonien de poids au plus $K$ ?**

Un certificat est une permutation des sommets. On vérifie sa longueur, les bornes des indices et l'absence de répétition avec un tableau de marques. On additionne les poids des arêtes successives, **retour au départ compris**, et on compare à $K$. Le certificat a une taille polynomiale et les vérifications sont polynomiales, y compris pour des poids codés en binaire. Le problème est **dans NP**.

## I.B — Étude de la complexité

### I.B.1 — NP-complétude

### Q5
#### Solution

Pour deux extrémités distinctes $a,b$, on ajoute un nouveau sommet $z$ dont les seuls voisins sont $a,b$. Un chemin hamiltonien de $a$ à $b$ se ferme par $b,z,a$. Réciproquement, tout circuit hamiltonien du nouveau graphe utilise les deux arêtes de $z$ ; en retirant $z$, on obtient le chemin voulu, éventuellement à inversion près. La construction est polynomiale. Les instances dégénérées à extrémités confondues se décident directement.

### Q6
#### Solution

Sur les mêmes sommets, on construit le graphe complet en donnant le poids 1 aux arêtes initiales et 2 aux autres. On choisit **$K=n$**. Un tour comporte $n$ arêtes : son poids est au plus $n$ si et seulement si elles sont toutes de poids 1, donc si et seulement si le tour est un circuit hamiltonien du graphe initial. La construction coûte $O(n^2)$ avec une matrice.

### Q7
#### Solution

On remplace chaque sommet $v$ par une chaîne non orientée $v^- - v^0 - v^+$. Pour chaque arc $u\to v$, on ajoute l'arête $\{u^+,v^-\}$. Les nouvelles extrémités sont **$a^-$ et $b^+$**.

Un chemin orienté solution s'étend en parcourant chaque triplet dans l'ordre $-,0,+$. Inversement, chaque $v^0$ a degré 2 et n'est pas une extrémité : ses deux arêtes sont imposées. Le chemin commence donc par le triplet de $a$ dans le bon sens ; à la sortie d'un triplet, toute transition mène à l'entrée $v^-$ d'un autre. En contractant les triplets, on retrouve un chemin hamiltonien orienté de $a$ à $b$. La taille et le temps de construction sont polynomiaux.

### Q8
#### Solution

Il faut exhiber des **couvertures par chemins orientés disjoints**, et non trois chemins hamiltoniens indépendants. Voici le test donnant les témoins à partir de la figure. Pour chacun des ensembles $P=\{1\}$, $\{1,2\}$, $\{1,2,3\}$, activer les entrées $e_p$ et les sorties $s_p$ pour $p\in P$. Énumérer les sous-ensembles d'arcs internes. Conserver ceux qui, en comptant les arcs de frontière activés, donnent à chaque sommet un prédécesseur et un successeur. Éliminer tout choix contenant un cycle interne. Suivre alors chaque entrée et vérifier qu'elle atteint la sortie **de même indice**. Les chemins ainsi lus couvrent exactement une fois tous les sommets.

La figure 2 extraite ne contient pas les flèches du graphe $A$. **Les suites effectives d'arcs ne sont pas déterminables** à partir des six noms de ports.

### Q9
#### Solution

Il faut lire **« pour toute valuation satisfaisante »**. Pour chaque $y_k$, on choisit la chaîne positive si la variable est vraie, négative sinon. Une chaîne sans occurrence est comprise comme l'arc direct $v_k\to v_{k+1}$ ; les chaînages portent sur les occurrences.

Dans chaque $A_i$, les positions choisies forment l'ensemble non vide des littéraux vrais de $C_i$. On utilise la couverture correspondante de Q8, avec permutation des ports suivant les positions concernées, comme le requiert le gadget. Chaque occurrence est ainsi traversée de son entrée à sa sortie homologue. En suivant les chaînages de $v_1$ à $v_{m+1}$, on visite une fois chaque $v_k$ et, par disjonction et couverture dans chaque copie, une fois chaque sommet de clause. **Le chemin est hamiltonien.** Si une clause est fausse, la construction ne visite pas sa copie.

### Q10
#### Solution

Le point local à vérifier sur la figure est que, dans une couverture induite par le chemin, **l'ensemble des indices d'entrée utilisés coïncide avec celui des indices de sortie**. Alors l'utilisation d'un arc se propage sur toute sa chaîne d'occurrences. L'unique départ de $v_k$ sélectionne un signe ; on donne à $y_k$ la valeur rendant ce signe vrai. Si les deux chaînes sont vides, la valeur est libre. Toute copie $A_i$ doit être visitée, donc recevoir une entrée sélectionnée : $C_i$ est vraie. La valuation satisfait la formule. La propriété locale nécessaire à cet argument ne découle pas de la seule existence des couvertures de Q8 ; sa vérification graphique manque dans l'extraction.

### Q11
#### Solution

En composant la réduction de 3-SAT au chemin hamiltonien orienté avec Q7, Q5 et Q6, on obtient la NP-difficulté du circuit hamiltonien et de la décision du voyageur de commerce. Les copies de gadgets sont de taille constante et il y a trois occurrences par clause. Le circuit hamiltonien est dans NP par vérification d'un ordre cyclique ; pour le voyageur de commerce, c'est Q4. **Les deux problèmes sont NP-complets.**

On peut établir le premier maillon **indépendamment de la figure 2**, ce qui donne une preuve complète de la conclusion malgré la limite de Q10. Voici une autre réduction. Pour chaque variable, construire une ligne parcourable dans les deux sens, où $d$ est son nombre d'occurrences :

$$L,\ g_0,\ a_1,b_1,\ g_1,\ \ldots,\ a_d,b_d,\ g_d,\ R.$$

Relier $v_k$ aux deux bouts par des arcs sortants, et les deux bouts à $v_{k+1}$. Pour chaque clause créer un sommet $c$. À chaque occurrence positive de cette clause autoriser le détour $a_h\to c\to b_h$, et à chaque occurrence négative le détour inverse $b_h\to c\to a_h$.

- Une valuation satisfaisante oriente les lignes (de gauche à droite pour vrai). On choisit une occurrence vraie par clause et on y prend le détour. Cela donne le chemin hamiltonien demandé.
- Réciproquement, chaque garde $g_h$ doit utiliser ses deux voisins distincts. Si $p\to c$ est utilisé dans une paire d'occurrence $\{p,q\}$, alors $p$ utilise déjà sa garde et $c$. Ainsi $q$ ne peut pas être relié à $p$ dans le chemin ; outre sa garde, sa seule possibilité est **le même $c$**, qui doit donc ressortir vers $q$. Chaque détour revient dans sa propre paire. Après contraction des détours, chaque ligne est parcourue de bout en bout. Son sens donne la valeur de la variable et la visite de chaque $c$ atteste un littéral vrai.

Cette construction est de taille linéaire en variables et occurrences.

### I.B.2 — Approximation

### Q12
#### Solution

Un circuit hamiltonien de $G$ ne prend que des arêtes de poids 1 dans $G'$. Son poids y est **$n$**, qui est aussi l'optimum puisque tout tour utilise $n$ arêtes de poids au moins 1.

### Q13
#### Solution

En l'absence de circuit hamiltonien dans $G$, tout tour de $G'$ utilise au moins une arête ajoutée. Son poids vérifie

$$\boxed{p\geq n(1+\varepsilon)+1+(n-1)=n(2+\varepsilon).}$$

### Q14
#### Solution

Une approximation **polynomiale** de facteur $1+\varepsilon$ fixé rendrait, dans le cas oui, un tour de poids inférieur à $n(1+\varepsilon)$ selon la convention du sujet. Dans le cas non, Q13 impose un poids strictement supérieur à ce seuil. On déciderait donc en temps polynomial un problème NP-complet. **C'est impossible si P $\ne$ NP.**

Pour respecter les poids entiers, on peut remplacer le grand poids par $kn+1$ avec $k$ entier fixé supérieur à $1+\varepsilon$ : il suffit de tester si le tour rendu utilise une arête ajoutée. L'argument vaut aussi pour une garantie large « $\leq$ ».

## I.C — Algorithme de Christofides

### I.C.1 — Arbre couvrant

### Q15
#### Solution

```c
Arete *liste_aretes(Graphe g) {
    int n = g.V, k = n*(n-1)/2, h = 0;
    Arete *a = malloc((size_t)k * sizeof *a);
    for (int i = 0; i < n; ++i)
        for (int j = i+1; j < n; ++j)
            a[h++] = (Arete){i, j, g.adj[i*n+j]};
    return a;
}
```

Les indices $i<j$ donnent chaque arête non orientée exactement une fois.

### Q16
#### Solution

```c
static Graphe graphe_nul(int n) {
    Graphe t = alloue_graphe(n);
    for (int i = 0; i < n*n; ++i) t.adj[i] = 0;
    return t;
}

Graphe kruskal(Graphe g) {
    int n = g.V, k = n*(n-1)/2;
    Graphe t = graphe_nul(n);
    Arete *a = liste_aretes(g);
    tri_aretes(a, k);
    int *c = malloc((size_t)n * sizeof *c);
    for (int i = 0; i < n; ++i) c[i] = i;
    int nb = 0;
    for (int h = 0; h < k && nb < n-1; ++h) {
        int u = a[h].s1, v = a[h].s2;
        int x = c[u], y = c[v];
        if (x != y) {
            t.adj[u*n+v] = t.adj[v*n+u] = 1;
            ++nb;
            for (int j = 0; j < n; ++j)
                if (c[j] == y) c[j] = x;
        }
    }
    free(c);
    free(a);
    return t;
}
```

`c` identifie les composantes. Il y a $O(n^2)$ tests à coût constant et au plus $n-1$ fusions en $O(n)$ chacune. Le tri donne la borne totale **$O(n^2\log n)$**.

### Q17
#### Solution

Invariant : la forêt retenue $F$ est incluse dans un arbre couvrant minimal $T_*$. C'est vrai initialement. Soit $e$ la prochaine arête ajoutée. Si elle manque à $T_*$, le chemin de $T_*$ entre ses extrémités quitte la composante de $F$ contenant la première extrémité par une arête $f$. Celle-ci n'est pas dans $F$ et ne peut être plus légère que $e$ : elle aurait alors déjà été traitée, à un instant où ses extrémités étaient encore séparées, et aurait été retenue. Remplacer $f$ par $e$ dans $T_*$ conserve un arbre couvrant, sans augmenter le poids, et y inclut $F\cup\{e\}$.

À la fin, le graphe initial étant connexe, il ne reste qu'une composante : sinon une arête entre deux composantes finales aurait dû être acceptée. La forêt couvrante est alors **elle-même un arbre couvrant minimal**.

### I.C.2 — Couplage

### Q18
#### Solution

```c
int degre(Graphe g, int i) {
    int d = 0;
    for (int j = 0; j < g.V; ++j)
        if (g.adj[i*g.V+j] != 0) ++d;
    return d;
}
```

### Q19
#### Solution

```c
int *sommets_impairs(Graphe g, int *nb_sommets) {
    int *s = malloc((size_t)g.V * sizeof *s);
    int k = 0;
    for (int i = 0; i < g.V; ++i)
        if (degre(g, i) % 2 != 0) s[k++] = i;
    *nb_sommets = k;
    return s;
}
```

Les $k$ premières cases du tableau sont significatives.

### Q20
#### Solution

La somme des degrés de $T$ vaut $2|E(T)|$. Par parité, le nombre de degrés impairs est pair. Dans le graphe **complet** induit par $I$, grouper les sommets deux par deux donne un couplage parfait. L'ensemble de ces couplages étant fini et non vide, **un minimum existe**. Si $I$ est vide, le couplage vide convient.

### I.C.3 — Cycle eulérien

### Q21
#### Solution

$H$ contient l'arbre couvrant $T$, donc est connexe. Chaque sommet de degré impair dans $T$ reçoit exactement une incidence supplémentaire de $M$ ; les autres n'en reçoivent aucune. Tous les degrés deviennent pairs, en comptant bien deux exemplaires d'une arête commune. **$H$ est eulérien.**

### Q22
#### Solution

Le circuit eulérien visite tous les sommets de $H$ : leur nombre est un plus le plus grand indice rencontré.

```c
Chemin euler_to_hamilton(Chemin c) {
    int n = 0;
    for (int k = 0; k < c.longueur; ++k)
        if (c.l_sommets[k] >= n) n = c.l_sommets[k]+1;
    unsigned char *vu = calloc((size_t)n, sizeof *vu);
    Chemin r = alloue_chemin(n+1);
    int j = 0;
    for (int k = 0; k < c.longueur; ++k) {
        int v = c.l_sommets[k];
        if (!vu[v]) {
            vu[v] = 1;
            r.l_sommets[j++] = v;
        }
    }
    r.l_sommets[j] = r.l_sommets[0];
    free(vu);
    return r;
}
```

### I.C.4 — Implémentation

### Q23
#### Solution

Les trois arêtes de poids 1, $AD$, $BC$ et la diagonale la plus légère, forment un chemin couvrant : **c'est $T$, de poids 3**. Les deux sommets impairs en sont les extrémités ; leur couplage consiste en l'autre diagonale, de poids 2. Ainsi $H$ est déjà le circuit **$A,C,B,D,A$**. C'est son propre raccourci hamiltonien, de poids **5**. Cette description est indépendante de l'attribution des deux poids aux diagonales.

### Q24
#### Solution

```c
Chemin christofides(Graphe g) {
    Graphe t = kruskal(g);
    int k;
    int *s = sommets_impairs(t, &k);
    Graphe gi = graphe_induit(g, k, s);
    Graphe m = couplage(gi);
    Graphe grand = graphe_nul(g.V);
    for (int i = 0; i < k; ++i)
        for (int j = 0; j < k; ++j)
            grand.adj[s[i]*g.V+s[j]] = m.adj[i*k+j];

    struct Multigraphe h = multigraphe(t, grand);
    Chemin e = eulerien(h);
    Chemin r = euler_to_hamilton(e);

    libere_chemin(e);
    libere_multigraphe(h);
    libere_graphe(grand);
    libere_graphe(m);
    libere_graphe(gi);
    free(s);
    libere_graphe(t);
    return r;
}
```

Le sommet d'indice `i` dans l'induit est `s[i]` dans le graphe initial. L'induit est pris dans le **graphe pondéré `g`**.

### Q25
#### Solution

Q17, Q20 et Q21 garantissent l'existence de l'arbre, du couplage et du circuit eulérien. Celui-ci visite tous les sommets de $G$. Q22 conserve exactement leur première occurrence et referme la liste ; chaque liaison ainsi créée existe par complétude de $G$. **Le résultat est un circuit hamiltonien**, même sans hypothèse triangulaire.

### Q26
#### Solution

Kruskal est en $O(n^2\log n)$ ; extraire les sommets impairs et relever le couplage dans la grande matrice coûte $O(n^2)$. Les primitives fournies sont polynomiales. Le circuit eulérien a $n-1+|I|/2$ arêtes et le raccourci prend un temps linéaire en sa longueur. **La composition est polynomiale.**

### I.C.5 — Preuve de l'approximation

### Q27
#### Solution

En enlevant une arête de $U$, on obtient un chemin couvrant, donc un arbre couvrant. Son coût est strictement inférieur à $c(U)$ par positivité. Par minimalité, **$c(T)<c(U)$**, ce qui implique la borne demandée.

### Q28
#### Solution

On parcourt $U$ en ne gardant que les sommets de $I$, dans leur ordre cyclique. Par application répétée de l'inégalité triangulaire, le parcours fermé obtenu coûte au plus $c(U)$. Comme $|I|$ est pair, ses liaisons de rang pair et de rang impair forment deux couplages parfaits. Le moins coûteux vaut au plus la moitié du total. Ainsi

$$\boxed{c(M)\leq \tfrac12 c(U).}$$

Pour deux sommets, la même arête est parcourue dans les deux sens et fournit les deux couplages de comparaison ; pour zéro sommet le résultat est immédiat.

### Q29
#### Solution

Le circuit eulérien utilise exactement les arêtes de $T$ et de $M$, avec multiplicité. Chaque raccourci, y compris pour refermer le tour, coûte au plus le tronçon qu'il remplace. Pour le circuit rendu $C$,

$$c(C)\leq c(T)+c(M)<\tfrac32 c(U).$$

Avec Q26, on a donc **une approximation polynomiale de facteur $3/2$**.

### Q30
#### Solution

**Non.** Sur quatre sommets $o,a,b,c$, donnons le poids 1 aux trois arêtes issues de $o$ et les poids $2,3,100$ respectivement à $ab,bc,ac$. L'unique arbre minimal est l'étoile ; ses quatre sommets sont impairs. Le couplage minimal est $\{ab,oc\}$, de poids 3. Le circuit eulérien autorisé $o,b,a,o,c,o$ est raccourci en $o,b,a,c,o$, de poids **104**. Or le tour $o,a,b,c,o$ ne coûte que **7**. Le rapport dépasse $3/2$.

## Partie II — Espaces d'arbres

## II.A — Prise en main

### Q31
#### Solution

On note $ab|c|de$ l'arbre suivant, dont les deux paires terminales sont appelées *cerises* :

```text
 a       c       d
  \      |      /
   o-----o-----o
  /             \
 b               e
```

La représentation OCaml du sujet donne pour l'arbre 1 **$12|4|35$**. Voici les quatre dessins, spécifiés par substitution dans le gabarit :

| cerise $ab$ | feuille $c$ | cerise $de$ |
|---|---:|---|
| 14 | 2 | 35 |
| 24 | 1 | 35 |
| 12 | 5 | 34 |
| 12 | 3 | 45 |

En effet un NNI conserve une cerise et change l'autre. La description de l'arbre 5 identifie $e$ comme la branche séparant $35$ de $1,2,4$. Pour le SPR non trivial donnant l'arbre 2, on déplace donc $35$ : déplacer l'autre côté ne ferait que le rattacher entre 3 et 5 comme auparavant. Soit $x$ la feuille de $\{1,2\}$ sur la branche de laquelle $35$ est greffé. **Échanger $4$ et $x$ par NNI**, sur la branche interne incidente à la cerise $12$, donne exactement le même arbre : $x$ devient centrale, $4$ forme une cerise avec l'autre feuille. Cette identification en fonction de $f$ ne nécessite pas de trancher entre ses deux positions sur le dessin extrait.

### Q32
#### Solution

Soit $h$ le nombre de nœuds internes. L'arbre a $n+h-1$ branches et la somme des degrés vaut $n+3h=2(n+h-1)$. Ainsi $h=n-2$ et

$$\boxed{2n-2\text{ nœuds et }2n-3\text{ branches}.}$$

### Q33
#### Solution

Subdiviser une branche choisie par une racine de degré 2 est inversible par suppression de la racine. Les étiquettes distinguent les branches (chacune détermine une bipartition des feuilles). Donc $|RB(n)|=(2n-3)|B(n)|$.

Supprimer la feuille $n$ et prendre son ancien voisin pour racine donne un arbre de $RB(n-1)$. Inversement on rattache la feuille $n$ à la racine. Cela vaut aussi pour $n=2$ avec la racine-feuille. D'où $|B(n)|=|RB(n-1)|$. Partant de $|B(2)|=1$, on multiplie à chaque passage de $n-1$ à $n$ par $2n-5$. Ainsi

$$\boxed{|B(n)|=(2n-5)!!}$$

avec $(-1)!!=1$ et, pour $n\geq 3$, le produit des impairs de 1 à $2n-5$.

### Q34
#### Solution

Les trois partitions en deux cerises donnent **un triangle** : chacune des deux alternatives sur l'unique branche interne est un des autres sommets.

```text
        12|34
       /     \
   13|24-----14|23
```

### Q35
#### Solution

Pour $n\geq 3$, il y a $2n-3-n=n-3$ branches internes. Pour chacune, les quatre sous-arbres incidents admettent deux nouvelles partitions en deux paires. Elles sont distinctes puisque les feuilles sont étiquetées. Seule la bipartition des feuilles portée par la branche centrale change ; deux branches centrales différentes ne donnent donc pas le même voisin.

$$\boxed{\deg_{G_{\mathrm{NNI}}(n)}=2(n-3)\quad(n\geq 3).}$$

Pour $n=2$, le degré vaut 0.

### Q36
#### Solution

Choisissons un chemin entre deux feuilles. S'il manque des nœuds internes, un nœud $u$ du chemin a un voisin interne $v$ hors chemin. Par NNI sur $uv$, échangeons l'un des deux côtés du chemin en $u$ avec un sous-arbre extérieur porté par $v$. Le chemin entre les mêmes feuilles contient maintenant tous ses anciens nœuds internes **et $v$**. En itérant, on obtient une chenille.

Dans une chenille, énumérons les feuilles le long de l'axe, dans un ordre arbitraire pour chaque paire terminale. Une transposition de positions consécutives est soit un changement d'écriture dans une cerise, soit un NNI échangeant deux feuilles portées par deux nœuds internes voisins. Les transpositions consécutives permettent de trier la liste. Toutes les chenilles rejoignent donc la même chenille étiquetée. Les NNI étant réversibles, **$G_{\mathrm{NNI}}(n)$ est connexe**.

### Q37
#### Solution

Après élagage du sous-arbre mobile $S$ et suppression du nœud devenu de degré 2, l'ancienne et la nouvelle position de $S$ sont deux branches de l'arbre restant. On les relie par une suite de branches successivement incidentes. Déplacer $S$ d'une branche à la suivante est un NNI : si la première branche subdivisée sépare le côté $U$ d'un nœud portant $V,W$, l'arrangement $(S,U)|(V,W)$ devient $(S,V)|(U,W)$ pour déplacer l'attache vers $V$. On a ainsi décomposé le SPR.

Inversement, pour passer de $(A,B)|(C,D)$ à $(A,C)|(B,D)$, on élague $B$ et on le greffe sur la branche portant $D$. L'autre alternative est symétrique. **Tout NNI est donc un SPR**, et le graphe SPR contient le graphe NNI connexe sur les mêmes sommets : il est connexe.

## II.B — Étude de $G_{\mathrm{NNI}}(5)$

### Q38
#### Solution

Par Q33 et Q35, **15 sommets**, tous **de degré 4**.

### Q39
#### Solution

Écrivons $[X,Y]$ pour l'arbre de cerises disjointes $X,Y$ ; la feuille restante est imposée. Deux arbres distincts sont voisins exactement quand ils partagent une cerise. À cerise fixée il y a trois arbres, formant un triangle. Un triangle sans cerise commune exigerait trois cerises deux à deux disjointes, donc six feuilles. Il y a ainsi **exactement deux triangles** par arbre.

La suite cyclique de paires $12,34,15,23,45$ a ses termes consécutifs disjoints. Les cinq arbres formés des paires consécutives constituent un pentagone passant par $t=[12,34]$. Échanger les étiquettes 1 et 2 en donne un autre par $t$. Le réétiquetage transporte ces cycles à tout arbre.

Tout arbre dont la feuille centrale n'est pas 5 a une cerise contenant 5, disjointe de l'une des cerises de $t$. Il est voisin de $t$ ou à distance 2 via l'arbre formé des deux cerises disjointes en question. Restent $[13,24]$ et $[14,23]$ : aucune de leurs cerises n'est disjointe d'une cerise de $t$, ni égale à l'une d'elles. Ni voisinage direct ni intermédiaire commun n'est donc possible. La chaîne

$$[12,34]\;-\;[12,35]\;-\;[35,24]\;-\;[24,13]$$

a longueur 3 ; la permutation de 3 et 4 donne l'autre cas. **Exactement deux arbres sont à distance 3 de chaque arbre.**

### Q40
#### Solution

Voici un tracé en deux bandes, **les occurrences d'un même nom étant à identifier**. Pour lire les étiquettes des arbres, utiliser les deux lignes suivantes, indexées de 0 à 4 :

```text
i     0   1   2   3   4
A    12  34  15  23  45
B    35  25  24  14  13
```

Poser $P_i=[A_i,A_{i+1}]$, $S_i=[A_i,B_i]$ et $Q_i=[B_i,B_{i+2}]$, indices modulo 5.

```text
P4------P0------P1------P2------P3------P4
  \    /  \    /  \    /  \    /  \    /
    S0      S1      S2      S3      S4

Q3------Q0------Q2------Q4------Q1------Q3
  \    /  \    /  \    /  \    /  \    /
    S0      S2      S4      S1      S3
```

Les triangles de la première bande sont ceux de cerise commune $A_i$, ceux de la seconde de cerise commune $B_i$. Les dix cerises possibles y figurent, donc toutes les arêtes sont tracées.

## II.C — Construction de $G_{\mathrm{NNI}}(n)$

### Q41
#### Solution

```ocaml
let feuilles t =
  let rec ajoute t suite =
    match t with
    | Feuille i -> i :: suite
    | Noeud (a,b) -> ajoute a (ajoute b suite)
  in
  ajoute t []
```

### Q42
#### Solution

```ocaml
let degres (g : graphe) =
  List.map (fun (_, voisins) -> List.length voisins) g
```

### Q43
#### Solution

```ocaml
let egaux (a : arbre) (b : arbre) = a = b
```

La racine fictive est fixée par la feuille maximale ; à chaque bifurcation, le fils contenant le maximum doit être à droite. Par récurrence, un arbre non raciné étiqueté a donc une unique représentation conforme. **L'égalité structurelle convient.**

### Q44
#### Solution

```ocaml
let appartient liste a = List.exists (egaux a) liste
```

### Q45
#### Solution

```ocaml
let rec maximum = function
  | Feuille i -> i
  | Noeud (_,d) -> maximum d

let joint a b =
  if maximum a < maximum b then Noeud (a,b) else Noeud (b,a)

let rec changements = function
  | Feuille _ -> []
  | Noeud (l,r) ->
      let tourne enfant frere =
        match enfant with
        | Feuille _ -> []
        | Noeud (a,b) ->
            [joint a (joint b frere); joint b (joint a frere)]
      in
      tourne l r @ tourne r l
      @ List.map (fun l' -> joint l' r) (changements l)
      @ List.map (fun r' -> joint l r') (changements r)

let voisinsNNI = function
  | Feuille _ -> []
  | Noeud (u,f) -> List.map (fun v -> joint v f) (changements u)
```

Dans `changements`, le côté extérieur vers le parent reste fixe. Autour d'un enfant interne $(a,b)$ de frère $r$, on remplace le groupe $ab$ par $br$ ou $ar$. La récursion traite les branches plus profondes. On commence **sous la racine fictive** ; chaque vraie branche interne est traitée une seule fois et `joint` restaure l'ordre canonique.

### Q46
#### Solution

```ocaml
let rec chenille n =
  if n < 1 then invalid_arg "chenille"
  else if n = 1 then Feuille 1
  else Noeud (chenille (n-1), Feuille n)
```

L'emboîtement met les feuilles le long d'un axe, dans l'ordre demandé ; pour $n\geq 2$, le dernier nœud construit est la racine fictive.

### Q47
#### Solution

```ocaml
let present a g = List.exists (fun (s,_) -> egaux a s) g

let insere a g =
  if present a g then g else (a,[]) :: g
```

### Q48
#### Solution

Les deux sommets sont supposés présents.

```ocaml
let relie g a b =
  let ajoute x l = if appartient l x then l else x :: l in
  if egaux a b then g
  else List.map (fun (s,l) ->
    if egaux s a then (s, ajoute b l)
    else if egaux s b then (s, ajoute a l)
    else (s,l)) g
```

### Q49
#### Solution

```ocaml
let grapheNNI n =
  let s = chenille n in
  let rec explore g = function
    | [] -> g
    | a :: reste ->
        let traite (h,pile) b =
          if present b h then (relie h a b, pile)
          else (relie (insere b h) a b, b :: pile)
        in
        let g',pile' = List.fold_left traite (g,reste) (voisinsNNI a) in
        explore g' pile'
  in
  explore (insere s []) [s]
```

L'insertion marque un sommet dès sa découverte : il n'est empilé qu'une fois. La finitude de $B(n)$ assure la terminaison. Tous les voisins de chaque sommet dépilé sont reliés à lui par Q45 et Q48. À pile vide l'ensemble atteint contient toute la composante de $s$, donc tout $B(n)$ par Q36. **La liste représente exactement le graphe demandé.**

## II.D — $G_{\mathrm{SPR}}(n)$ est hamiltonien

### Q50
#### Solution

Dans un arbre de $S_i$, on peut élaguer la seule feuille $n+1$ et la greffer sur toute autre branche de $t_i$. On passe ainsi entre deux insertions distinctes par un SPR. **$S_i$ induit une clique** de taille $2n-3$.

### Q51
#### Solution

Notons $t_i^{(k)}$ l'insertion de $n+1$ en cerise avec la feuille $k$. Le SPR de $t_i$ à $t_j$ s'exécute en traitant la cerise $\{k,n+1\}$ comme l'ancienne feuille $k$ : si sa branche terminale était celle de coupe ou de greffe, on utilise la **tige de la cerise**, sans la séparer. Ainsi **$t_i^{(k)}$ et $t_j^{(k)}$ sont voisins pour chaque $k$**. Pour $n\geq 3$, ces liaisons utilisent des sommets distincts pour les différentes valeurs de $k$ dans chaque clique.

### Q52
#### Solution

Pour $n=4$, le triangle de Q34 est aussi dans le graphe SPR et contient tous les sommets. Supposons donné un cycle hamiltonien $t_0,\ldots,t_{r-1},t_0$ au rang $n\geq 4$. Les $S_i$ partitionnent $B(n+1)$, car supprimer $n+1$ et effacer le nœud de degré 2 restitue un unique arbre parent.

Étiquetons les $r-1$ premières arêtes du cycle alternativement par 1 et 2 et la dernière par 3. Deux arêtes consécutives, même à la fermeture, ont des étiquettes distinctes. Pour une arête $t_it_j$ d'étiquette $k$, prenons la liaison $t_i^{(k)}t_j^{(k)}$ de Q51. Chaque clique a alors une entrée et une sortie **distinctes**. Par complétude, on peut les joindre en visitant une fois chacun des autres sommets de la clique, dans n'importe quel ordre. En concaténant ces chemins et les liaisons choisies, on obtient un circuit passant exactement une fois par chaque arbre de $B(n+1)$.

**$G_{\mathrm{SPR}}(n)$ est donc hamiltonien pour $n\geq 4$.** Aux rangs 2 et 3, le graphe est réduit à un sommet ; il admet le circuit trivial si celui-ci est compté, mais pas de cycle simple de longueur au moins 3.

## Bilan

Le voyageur de commerce général n'a pas d'approximation polynomiale à facteur constant si P $\ne$ NP. Dans le cas métrique, l'arbre couvrant, la correction des parités puis les raccourcis donnent la garantie $3/2$. Pour les espaces d'arbres, les NNI assurent la connexité ; les insertions d'une feuille fournissent des cliques dont les liaisons permettent de construire un cycle hamiltonien pour les SPR.
