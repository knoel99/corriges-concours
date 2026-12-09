# Centrale-Supélec MPI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Deux graphes très différents occupent ces 4 heures. Dans la partie I (Q1–Q30), **un sommet est une ville** : on veut visiter toutes les villes, une fois chacune, à moindre coût. Les réductions comparent des problèmes de décision ; l'algorithme de Christofides construit au contraire une solution et en majore le coût. Il faut passer facilement du raisonnement sur les arêtes aux matrices du code C.

Dans la partie II (Q31–Q52), **un sommet est un arbre entier** et une arête représente une modification locale. On compte les arbres, puis leurs voisins, avant d'explorer leur graphe en OCaml. La dernière récurrence construit un circuit dans cet espace : elle ne construit pas un circuit dans un arbre.

**Organisation possible.** Réserver environ deux heures à la première partie, puis aborder la seconde sans attendre d'avoir résolu toutes les réductions. Les certificats de Q3–Q6, les degrés de Q18–Q21 et les petites fonctions de Q41–Q44 sont accessibles indépendamment des preuves les plus longues. Garder un temps de relecture pour trois vérifications : fermeture des circuits, correspondance des indices après restriction à un sous-graphe, et statut réel ou fictif d'une branche dans le code OCaml. La calculatrice est autorisée mais n'est pas nécessaire.

Les figures sont exploitées dans la mesure permise par l'extraction. Les flèches de la figure 2, en particulier, ne sont pas présentes : on distinguera ce qu'il faut y vérifier et ce que l'on peut prouver sans elle.

## Partie I — Problème du voyageur de commerce

Un circuit est représenté en C avec répétition du départ à la fin. Sauf cas dégénérés, on raisonne sur $n\geq 3$ villes. Pour le code, on suppose les structures et primitives du sujet disponibles, `<stdlib.h>` inclus, les tailles et sommes représentables et les allocations réussies.

## I.A — Prise en main du problème et appartenance à NP

### Q1
> [!INDICATION]
> Fixer le départ en $A$. Classer les tours suivant qu'ils utilisent le pourtour du carré ou ses diagonales.

#### Solution

Sur quatre sommets, un tour non orienté qui n'est pas le pourtour utilise les deux diagonales. On peut donc comparer les coûts **sans distinguer quelle diagonale porte le 1**.

| Arêtes utilisées | Coût |
|---|---:|
| Les quatre côtés | $2+1+3+1=7$ |
| Les diagonales et les côtés horizontaux | $(1+2)+(2+3)=8$ |
| Les diagonales et les côtés verticaux | $(1+2)+(1+1)=5$ |

Un ordre de visite pour le dernier tour est **$A,C,B,D,A$**. La comparaison est exhaustive, ce qui prouve l'optimalité, et pas seulement la faisabilité.

### Q2
> [!INDICATION]
> Une liste de villes distingue un premier terme et un sens de lecture. Lesquelles de ces informations appartiennent vraiment au circuit ?

#### Solution

Choisissons une ville repère, par exemple 0, pour ne compter qu'une fois les rotations d'une même liste. Après cette ville, on peut placer les $n-1$ autres dans n'importe quel ordre puisque le graphe est complet. On revient ensuite à 0 sans choix supplémentaire. Il reste une redondance : pour $n\geq 3$, les deux sens donnent deux listes distinctes pour les mêmes arêtes. Ainsi,

$$\boxed{N_n=\frac{(n-1)!}{2}.}$$

Si l'on demandait les suites de sommets à départ fixé **et à sens distingué**, la réponse serait $(n-1)!$. Pour rendre tous les circuits minimaux, il suffit que **toutes les arêtes pèsent 1** : tout tour a alors exactement le même poids $n$.

### Q3
> [!INDICATION]
> L'attribut `longueur` compte des sommets. Quels indices faut-il coupler pour lire des poids dans la matrice ?

#### Solution

Entre les cases de rang $k-1$ et $k$ du chemin on parcourt une arête. La ligne de matrice à lire est le **numéro du sommet** stocké dans la première case, non le rang de cette case. Introduisons aussi trois abréviations de types pour les questions de C.

```c
typedef struct Graphe Graphe;
typedef struct Chemin Chemin;
typedef struct Arete Arete;

int poids_chemin(Graphe g, Chemin c) {
    int total = 0;
    for (int k = 1; k < c.longueur; ++k) {
        int u = c.l_sommets[k-1];
        int v = c.l_sommets[k];
        total += g.adj[u*g.V + v];
    }
    return total;
}
```

Pour $L\geq 1$ sommets, il y a exactement $L-1$ lectures de poids, à coût constant chacune : **temps $\Theta(L)$, mémoire auxiliaire $O(1)$**. Un chemin réduit à un sommet coûte zéro. La fonction ne ferme pas d'office le chemin ; pour un circuit, la fermeture est déjà dans le tableau.

### Q4
> [!INDICATION]
> Quelqu'un qui connaît la solution doit pouvoir convaincre un vérificateur qui ne sait pas calculer l'optimum.

#### Solution

On ajoute à l'entrée une borne entière $K$ et on demande : **« existe-t-il une tournée hamiltonienne dont le poids est au plus $K$ ? »** Avec « au plus », toutes les instances dont l'optimum est inférieur au seuil répondent bien oui.

Pour certificat, fournir une liste de $n$ indices. Vérifier que chacun est dans l'intervalle autorisé et n'a pas encore été vu : une fois ces tests réussis, la liste de longueur $n$ est une permutation. Additionner les poids des transitions et celui du retour du dernier au premier, puis comparer la somme à $K$. Un certificat accepté fournit un vrai tour admissible ; inversement, toute instance oui possède un tel certificat. La liste prend $O(n\log n)$ bits et les sommes de $n$ poids binaires se calculent en temps polynomial dans la taille de l'entrée. C'est l'appartenance à **NP**.

> [!PIEGE]
> Vérifier la minimalité du circuit fourni n'est pas demandé. Il suffit de vérifier le seuil, ce qui change entièrement la difficulté du contrôle.

## I.B — Étude de la complexité

### I.B.1 — NP-complétude

### Q5
> [!INDICATION]
> Pour fermer le chemin, ajouter un sommet dont la visite oblige à passer par les deux extrémités prescrites.

#### Solution

À l'instance $(G,a,b)$, avec $a\ne b$, associons $G'$ obtenu par ajout d'un sommet $z$ voisin seulement de $a$ et $b$.

- Si le chemin existe, on le suit de $a$ à $b$ puis on ferme par $b,z,a$.
- Si un circuit hamiltonien existe dans $G'$, il passe par $z$. Comme $z$ a degré 2, ses deux voisins sur le circuit sont exactement $a,b$. En supprimant $z$ et ses deux arêtes, il reste un chemin hamiltonien entre $a$ et $b$ dans $G$.

C'est une **réduction polynomiale** : une seule ligne et une seule colonne de plus suffisent en représentation matricielle. Si les extrémités coïncident, la possibilité d'un chemin sans sommet répété se décide directement, et l'on peut renvoyer une instance constante de même réponse.

> [!METHODE]
> Pour une réduction, annoncer la transformation, prouver séparément les deux implications sur les réponses, puis vérifier le coût de la transformation. La ressemblance entre deux problèmes ne suffit pas.

### Q6
> [!INDICATION]
> Le graphe d'arrivée doit être complet. Utiliser le poids pour distinguer les arêtes réellement présentes des liaisons ajoutées.

#### Solution

Conservons les $n$ sommets. Une arête de $G$ reçoit le poids 1, une paire absente reçoit le poids 2. Posons **$K=n$**. Tout circuit hamiltonien de $G$ est un tour de coût $n$ dans le graphe complet. Inversement, un tour comporte exactement $n$ transitions. Avec des poids au moins égaux à 1, une seule transition de poids 2 suffit à dépasser le seuil. Un tour accepté ne prend donc que des arêtes de $G$.

La transformation s'effectue en $O(n^2)$ et donne des poids entiers positifs conformes au problème de destination.

### Q7
> [!INDICATION]
> Séparer, dans le graphe non orienté, le rôle « entrée dans un sommet » du rôle « sortie du sommet ».

> [!INDICATION]
> Insérer entre entrée et sortie un sommet dont les deux arêtes seront forcées dans tout chemin solution.

#### Solution

Pour chaque $v$, créer trois sommets $v^-,v^0,v^+$ en chaîne. Pour un arc $u\to v$, tracer une arête non orientée **de $u^+$ à $v^-$**. Chercher un chemin de $a^-$ à $b^+$.

Dans le sens direct, remplacer chaque sommet d'une solution orientée par son triplet pris dans l'ordre. Pour la réciproque, regarder $v^0$ : il n'est pas l'une des extrémités fixées, et il n'a que deux voisins. Il apparaît donc nécessairement entre $v^-$ et $v^+$. Le triplet de départ est parcouru dans le bon sens car le chemin commence en $a^-$. À partir de toute sortie $u^+$, l'arête de transition suivante aboutit à une entrée $v^-$ ; tout le triplet suivant est donc également parcouru dans le bon sens. La contraction restitue une suite d'arcs autorisés jusqu'à $b$. Il y a trois sommets par sommet initial et une liaison par arc, en plus des deux arêtes par triplet.

### Q8
> [!INDICATION]
> Le mot important est « chaque sommet » : même près d'un port non activé, les sommets intérieurs doivent être couverts.

> [!INDICATION]
> Marquer les arcs choisis plutôt que les sommets ; un contrôle local des degrés, puis un suivi depuis les entrées, permet de valider un dessin.

#### Solution

Pour un ensemble $P$ de positions actives, le dessin à fournir est une partition des sommets du gadget en chemins $e_p\leadsto s_p$, pour $p\in P$. Pour la première demande il faut un seul chemin couvrant ; pour la deuxième, deux chemins disjoints dont **l'union** couvre le gadget ; pour la troisième, trois tels chemins.

Une recherche exhaustive locale permet de construire les témoins, sans intuition sur leur forme. Fixer les arcs de frontière actifs, puis essayer les sous-ensembles d'arcs internes. Pour chaque essai :

1. compter, pour chaque sommet intérieur, arcs entrants et sortants choisis, frontière comprise ; exiger exactement un de chaque ;
2. partir de chaque entrée active et suivre le successeur imposé jusqu'à la frontière ; vérifier que c'est la sortie de même indice ;
3. vérifier que ces parcours épuisent tous les sommets. Un reste serait un cycle interne, non rattaché aux chemins.

Faire le test pour $P=\{1\}$, puis $\{1,2\}$, puis $\{1,2,3\}$. La taille de $A$ est constante, indépendante du nombre de clauses. **Limite de lecture :** la figure 2 transmise nomme les ports sans restituer les arcs. Il n'est pas possible d'en tirer les trois tracés effectifs, ni de contrôler les symétries en permutant les indices.

### Q9
> [!INDICATION]
> À un choix de valeur pour une variable correspond un choix de voie entre deux sommets $v_k$. Que faut-il pour qu'une copie de clause soit atteinte ?

#### Solution

Le qualificatif **satisfaisante** est indispensable pour la valuation utilisée dans la construction. Choisir, à partir de $v_k$, la chaîne des occurrences positives si $y_k$ est vraie, celle des négatives si elle est fausse. Pour un signe sans occurrence, la chaîne vide relie directement $v_k$ à $v_{k+1}$. S'il y a plusieurs occurrences dans une même clause on raisonne sur leurs positions, qui ont des ports distincts.

Considérons une clause à part. Les ports actifs correspondent exactement à ses littéraux vrais. Ils sont donc au nombre de un, deux ou trois, **jamais zéro**. Appliquons la propriété de couverture visée par Q8 aux positions actives, en les permutant au besoin. Les parcours locaux sont disjoints et chacun va à la sortie qui poursuit la bonne chaîne de variable.

Il reste à concaténer : une fois lancé de $v_k$, on suit les occurrences de son signe et on aboutit à $v_{k+1}$. Ainsi les morceaux forment un seul chemin de $v_1$ à $v_{m+1}$. Les sommets de variable sont vus dans cet ordre et les sommets de chaque clause sont couverts une fois par la couverture locale choisie. Si la valuation laisse une clause fausse, rien dans ce raisonnement ne visite la copie correspondante.

### Q10
> [!INDICATION]
> Lire les choix aux sommets de variable. Pour les propager, distinguer l'existence de bons parcours locaux d'une contrainte sur *tout* parcours hamiltonien.

#### Solution

La vérification locale requise est la conservation des ports : dans la restriction du chemin à $A_i$, les indices d'entrée utilisés sont aussi les indices de sortie utilisés, et réciproquement. Alors le choix d'une chaîne à la sortie de $v_k$ se propage d'occurrence en occurrence ; l'autre chaîne n'est pas activée. Attribuons à $y_k$ le signe choisi (valeur libre si les deux voies sont vides). Chaque $A_i$ doit recevoir une entrée car le chemin le couvre, avec ses deux extrémités hors de $A_i$. Cette entrée correspond à un littéral rendu vrai : toute clause est satisfaite. La conservation des ports doit se contrôler sur les arcs de la figure 2, non lisibles ici ; Q8 seule ne démontre pas cette nécessité.

> [!PIEGE]
> Pour le sens direct, il suffit qu'un bon aiguillage *existe*. Pour la réciproque, il faut exclure les aiguillages qui permettraient d'activer des fragments de chaînes incohérents. On peut tester la condition locale en reprenant Q8 avec des ensembles d'entrée et de sortie différents et en cherchant à exclure toute couverture.

### Q11
> [!INDICATION]
> Écrire les problèmes en ligne et mettre chaque flèche dans le sens « si je savais résoudre celui de droite, je saurais résoudre celui de gauche ».

#### Solution

La chaîne recherchée est

$$3\text{-SAT}\ \longrightarrow\ \text{chemin orienté}\ \longrightarrow\ \text{chemin non orienté}\ \longrightarrow\ \text{circuit non orienté}\ \longrightarrow\ \text{voyageur (décision)}.$$

Dans la construction du sujet, le premier maillon utilise un gadget fixe par clause et un nombre d'arcs de raccordement linéaire en variables et occurrences. Les maillons suivants sont Q7, Q5 et Q6. Par composition, on obtient la **NP-difficulté**. Pour la **NP-complétude**, il reste l'appartenance à NP : l'ordre des sommets permet de vérifier un circuit hamiltonien par tests d'adjacence, et Q4 vérifie en plus son poids dans le problème du voyageur.

**Complément : preuve du premier maillon sans aucune donnée graphique.** Pour ne pas faire dépendre le résultat final d'une vérification manquante sur $A$, voici une réduction de remplacement. Elle ne prétend pas décrire la figure 2. Pour chaque variable $y_k$, former une ligne de sommets, avec des arcs dans les deux sens entre sommets consécutifs :

```text
L -- g0 -- a1 -- b1 -- g1 -- ... -- ad -- bd -- gd -- R
```

Il y a une paire $a_h,b_h$ par occurrence de la variable et une garde entre deux paires. Avec zéro occurrence la ligne est $L,g_0,R$. Depuis $v_k$ on peut entrer en $L$ ou $R$ ; de l'un ou l'autre bout on peut sortir vers $v_{k+1}$. Pour chaque clause, ajouter un unique sommet $c$. Si la paire $a_h,b_h$ code une occurrence de cette clause, créer le détour $a_h\to c\to b_h$ pour le signe positif, ou $b_h\to c\to a_h$ pour le signe négatif.

Une valuation satisfaisante fait parcourir la ligne vers la droite pour vrai, vers la gauche pour faux. Choisir **une seule occurrence vraie par clause** et prendre à sa paire le détour par $c$. On visite ainsi toute ligne en entier et chaque clause exactement une fois.

Pour la réciproque, le risque serait d'entrer en $c$ par une occurrence et d'en sortir vers une autre. Chaque garde a seulement deux voisins et n'est pas une extrémité du chemin : elle doit être adjacente à ses deux voisins dans le parcours. Supposons que l'on entre en $c$ depuis $p$, d'une paire $\{p,q\}$. Les deux voisins de $p$ sur le parcours sont désormais sa garde et $c$. En particulier $q$ ne peut plus utiliser $p$. Or les seuls voisins possibles de $q$ sont sa garde, $p$ et $c$. Il faut donc que $c$ soit suivi de **ce** $q$. En remplaçant chaque détour forcé par la liaison directe de sa paire, on retrouve des lignes traversées d'un seul tenant et dans un seul sens. Lire les valeurs dans ces sens satisfait chaque clause visitée. La construction est polynomiale, ce qui achève aussi par cette voie la preuve que **les deux problèmes demandés sont NP-complets**.

### I.B.2 — Approximation

### Q12
> [!INDICATION]
> Reprendre le circuit qui existe par hypothèse, sans changer son ordre de visite.

#### Solution

Un circuit hamiltonien de $G$ utilise $n$ arêtes initiales. Dans $G'$, chacune coûte 1. Le même ordre de visite donne donc **un tour de poids $n$**. Comme tout tour a $n$ transitions de coût au moins 1, aucun ne peut être plus léger : on connaît même la valeur de l'optimum dans le cas oui.

### Q13
> [!INDICATION]
> Combien d'arêtes chères une tournée est-elle obligée d'emprunter, au minimum, et que coûtent au moins toutes les autres ?

#### Solution

Si aucune liaison ajoutée n'était utilisée, la tournée serait déjà hamiltonienne dans $G$, contrairement à l'hypothèse. On doit donc payer au moins une fois le grand poids. Même en comptant toutes les autres transitions au tarif le plus bas, on obtient

$$p\geq \bigl(n(1+\varepsilon)+1\bigr)+(n-1)=n(2+\varepsilon).$$

C'est une borne sur **toute tournée réalisable** du nouveau graphe, pas seulement sur celle que produirait un algorithme particulier.

### Q14
> [!INDICATION]
> Un algorithme d'approximation renvoie un tour réalisable. Comparer ce qu'il peut rendre dans chacun des deux cas précédents.

#### Solution

Fixons $\varepsilon>0$ et supposons un algorithme polynomial de facteur $1+\varepsilon$. Si $G$ est hamiltonien, Q12 borne le coût rendu par $(1+\varepsilon)n$ (strictement au-dessous selon la définition du sujet). Sinon, Q13 oblige le coût rendu à atteindre au moins $(2+\varepsilon)n$. Les deux zones ne se recouvrent pas : la valeur du tour décide en temps polynomial le circuit hamiltonien. Cela entraînerait P $=$ NP.

Il y a une précaution de codage : le poids écrit avec $\varepsilon$ dans le sujet n'est pas forcément entier. Choisissons une fois pour toutes un entier $k>1+\varepsilon$ et prenons pour grand poids $kn+1$. Même une seule arête de ce poids est incompatible avec la garantie dans le cas oui ; dans le cas non, au moins une est inévitable. Ce choix entier a une écriture de taille polynomiale. **Si P $\ne$ NP, aucun facteur constant $1+\varepsilon$ de ce type ne peut être garanti en temps polynomial sur le problème général.**

> [!METHODE]
> Une réduction avec écart sépare les valeurs possibles des sorties, pas seulement les valeurs exactes des optima. Ici on pourrait même se dispenser du calcul de la somme et examiner si la tournée rendue sort du graphe initial.

## I.C — Algorithme de Christofides

### I.C.1 — Arbre couvrant

### Q15
> [!INDICATION]
> Quelle moitié de la matrice contient exactement un exemplaire de chaque arête, sans boucle ?

#### Solution

Une arête non orientée se note de façon unique $(i,j)$ avec $i<j$. Il faut donc parcourir le triangle strictement supérieur et maintenir un indice d'écriture indépendant de $i,j$.

```c
Arete *liste_aretes(Graphe g) {
    int n = g.V;
    int k = n*(n-1)/2;
    Arete *a = malloc((size_t)k * sizeof *a);
    int h = 0;
    for (int i = 0; i < n; ++i)
        for (int j = i+1; j < n; ++j)
            a[h++] = (Arete){i, j, g.adj[i*n+j]};
    return a;
}
```

La complétude garantit que chaque case lue est bien une arête. Le tableau renvoyé appartient à l'appelant, qui devra le libérer.

### Q16
> [!INDICATION]
> Deux composantes peuvent avoir chacune une couleur. Quand faut-il seulement comparer deux couleurs et quand faut-il recolorier ?

> [!INDICATION]
> Pour la complexité, compter les recoloriages réellement effectués plutôt que de facturer une fusion à chaque arête examinée.

#### Solution

Initialement, chaque sommet est une composante. Une arête de poids minimal parmi celles restant à examiner crée un cycle exactement si ses deux extrémités ont déjà la même couleur. Sinon, on la matérialise dans l'arbre et on fusionne les deux classes.

```c
static Graphe graphe_nul(int n) {
    Graphe t = alloue_graphe(n);
    for (int i = 0; i < n*n; ++i) t.adj[i] = 0;
    return t;
}

Graphe kruskal(Graphe g) {
    int n = g.V;
    int k = n*(n-1)/2;
    Graphe t = graphe_nul(n);
    Arete *a = liste_aretes(g);
    tri_aretes(a, k);
    int *classe = malloc((size_t)n * sizeof *classe);
    for (int i = 0; i < n; ++i) classe[i] = i;
    int nb = 0;
    for (int h = 0; h < k && nb < n-1; ++h) {
        int u = a[h].s1, v = a[h].s2;
        int x = classe[u], y = classe[v];
        if (x == y) continue;
        t.adj[u*n+v] = t.adj[v*n+u] = 1;
        ++nb;
        for (int j = 0; j < n; ++j)
            if (classe[j] == y) classe[j] = x;
    }
    free(classe);
    free(a);
    return t;
}
```

Le tableau des classes permet de tester l'appartenance en temps constant. Une fusion coûte $O(n)$, mais fait décroître de 1 le nombre de composantes : **au plus $n-1$ fusions**. L'initialisation matricielle, les tests et toutes les fusions réunis coûtent $O(n^2)$. Avec $k=n(n-1)/2$ arêtes à trier, la borne totale est **$O(n^2\log n)$**.

> [!PIEGE]
> `alloue_graphe` utilise `malloc`, pas `calloc`. Sans initialisation à zéro, les cases des arêtes rejetées seraient indéterminées. Par ailleurs les 1 de la sortie indiquent une présence, non un poids de l'instance.

### Q17
> [!INDICATION]
> Ne pas essayer de prouver que chaque arête choisie appartient à *tous* les arbres optimaux. Chercher un invariant qui résiste aux égalités de poids.

#### Solution

Soit $F$ l'ensemble des arêtes déjà prises. L'invariant est : **il existe un arbre couvrant de poids minimal qui contient $F$**. Initialement, $F$ est vide et le graphe complet admet un arbre couvrant.

Prenons un tel optimum $T_*$. Si la nouvelle arête $e$ appartient à $T_*$, rien à changer. Sinon, notons $D$ la composante de $F$ d'une extrémité de $e$. L'autre extrémité est hors de $D$. Le chemin unique qui les relie dans $T_*$ doit donc traverser la coupure de $D$ par une arête $f$. Cette arête n'est pas déjà retenue. Si elle était strictement plus légère que $e$, elle aurait été examinée plus tôt, alors que ses sommets étaient déjà dans des composantes différentes : les composantes ne font que fusionner. Elle aurait donc été acceptée, contradiction.

L'ajout de $e$ à $T_*$ crée un cycle comprenant $f$ ; retirer $f$ redonne un arbre couvrant, sans augmenter le coût. C'est un nouvel optimum contenant $F$ et $e$. L'invariant est établi. Enfin la forêt finale est connexe : s'il restait deux composantes séparées, une arête du graphe initial joignant deux composantes finales aurait été acceptée à son examen. L'invariant s'applique donc à un arbre complet à $n-1$ arêtes, qui est lui-même optimal.

### I.C.2 — Couplage

### Q18
> [!INDICATION]
> Le degré compte des voisins, pas des unités de poids.

#### Solution

Une entrée non nulle signale un voisin. Il suffit de parcourir la ligne $i$ de la matrice, y compris si les poids présents ne sont pas tous égaux à 1.

```c
int degre(Graphe g, int i) {
    int d = 0;
    for (int j = 0; j < g.V; ++j)
        if (g.adj[i*g.V+j] != 0) ++d;
    return d;
}
```

Le graphe est sans boucle. Sur une ligne, chaque voisin apparaît une seule fois : il n'y a pas de division par deux.

### Q19
> [!INDICATION]
> Distinguer la capacité à réserver et la longueur utile à transmettre à l'appelant.

#### Solution

Réservons la capacité $n$, majorant certain du nombre d'indices à écrire. L'indice d'écriture avance seulement quand le sommet a été retenu.

```c
int *sommets_impairs(Graphe g, int *nb_sommets) {
    int *s = malloc((size_t)g.V * sizeof *s);
    int k = 0;
    for (int i = 0; i < g.V; ++i)
        if (degre(g, i) % 2 == 1)
            s[k++] = i;
    *nb_sommets = k;
    return s;
}
```

Le tableau sur le tas subsiste au retour. L'affectation à `*nb_sommets`, et non au pointeur local `nb_sommets`, communique la longueur effective. L'appel de `degre` sur chaque ligne donne un temps $O(n^2)$.

### Q20
> [!INDICATION]
> Deux obstacles sont à lever : la parité du nombre de sommets à apparier et l'existence des arêtes entre les paires choisies.

#### Solution

Dans tout graphe non orienté, la somme des degrés est paire : chaque arête y contribue deux fois. Les degrés pairs ne changent pas la parité de la somme, donc le nombre de degrés impairs est pair. Appliquons ce fait **à $T$** : on peut répartir $I$ en paires.

Le couplage, lui, se choisit **dans $G$**. Celui-ci est complet, donc il existe une arête entre les deux sommets de chaque paire. On a exhibé au moins un couplage parfait ; comme le nombre de couplages est fini, l'un d'eux a un poids minimum. Cette preuve inclut le couplage vide si aucune correction de parité n'est nécessaire.

### I.C.3 — Cycle eulérien

### Q21
> [!INDICATION]
> Examiner séparément les deux conditions du critère eulérien. Quel sous-graphe garantit déjà l'une d'elles ?

#### Solution

L'arbre $T$ relie tous les sommets : son inclusion dans $H$ assure la connexité. Un sommet impair dans $T$ est apparié exactement une fois dans $M$, donc son degré augmente de 1. Aucun sommet pair dans $T$ n'est apparié. Ainsi **tous les degrés de $H$ sont pairs**, et le critère du sujet garantit un cycle eulérien.

> [!PIEGE]
> L'union est une union **avec multiplicité**. Si on effaçait le double d'une arête commune à $T$ et $M$, le calcul de parité ne serait plus valable.

### Q22
> [!INDICATION]
> La fonction ne reçoit pas `g.V`. Quelle information sur les indices est néanmoins contenue dans un circuit qui visite tout l'arbre couvrant ?

#### Solution

Les indices sont tous les entiers de 0 à $n-1$. Le plus grand indice du circuit vaut donc $n-1$. On peut dimensionner exactement la sortie, puis conserver la première occurrence de chaque indice.

```c
Chemin euler_to_hamilton(Chemin c) {
    int n = 0;
    for (int k = 0; k < c.longueur; ++k) {
        int v = c.l_sommets[k];
        if (v >= n) n = v+1;
    }
    unsigned char *vu = calloc((size_t)n, sizeof *vu);
    Chemin r = alloue_chemin(n+1);
    int j = 0;
    for (int k = 0; k < c.longueur; ++k) {
        int v = c.l_sommets[k];
        if (!vu[v]) {
            r.l_sommets[j++] = v;
            vu[v] = 1;
        }
    }
    r.l_sommets[j] = r.l_sommets[0];
    free(vu);
    return r;
}
```

Après la boucle, `j` vaut $n$. Le dernier ajout est volontaire : on veut une **tournée fermée**, pas seulement une permutation. Ce code ne modifie pas le circuit reçu ; les deux tableaux de chemin peuvent donc être libérés indépendamment.

### I.C.4 — Implémentation

### Q23
> [!INDICATION]
> Former d'abord le sous-graphe des arêtes les plus légères. Est-il déjà couvrant et sans cycle ?

#### Solution

Les côtés $AD$ et $BC$ ont poids 1, tout comme l'une des diagonales. Ces trois arêtes forment un chemin sur quatre sommets. Kruskal les accepte donc toutes : l'arbre couvrant coûte **3**. Ses deux sommets internes ont degré 2 et ses deux extrémités degré 1.

Si la diagonale légère est $AC$, les extrémités sont $D,B$ ; si c'est $BD$, elles sont $A,C$. Dans les deux lectures, le couplage est imposé et consiste en la diagonale de poids **2**. Les arêtes de l'arbre et du couplage forment alors exactement le tour $A,C,B,D,A$. Tous les degrés valent 2 et le parcours eulérien est déjà hamiltonien. On rend le poids **5**, ici optimal d'après Q1.

### Q24
> [!INDICATION]
> Le couplage renvoyé a une matrice indexée à partir de 0 sur l'ensemble impair. À quel sommet de l'arbre correspond sa ligne $i$ ?

> [!INDICATION]
> Faire la liste des propriétaires des allocations : l'argument `g` n'est pas un temporaire, et le dernier chemin doit survivre à la fonction.

#### Solution

Le sous-graphe induit doit porter les **poids de $G$**, même si sa liste de sommets provient des **degrés de $T$**. Le sommet $i$ de l'induit représente le sommet `s[i]` de $G$. On prépare donc une matrice à $n$ sommets où relever le couplage avant l'appel à `multigraphe`.

```c
Chemin christofides(Graphe g) {
    Graphe t = kruskal(g);
    int k;
    int *s = sommets_impairs(t, &k);
    Graphe gi = graphe_induit(g, k, s);
    Graphe m = couplage(gi);

    Graphe grand = graphe_nul(g.V);
    for (int i = 0; i < k; ++i) {
        for (int j = 0; j < k; ++j)
            grand.adj[s[i]*g.V+s[j]] = m.adj[i*k+j];
    }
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

Les matrices de `grand` et de `t` ont le même ensemble de sommets et sont des matrices de présence. La sortie `r` possède son propre tableau. Ni ce tableau ni la matrice de `g`, fournie par l'appelant, ne doivent être libérés ici.

### Q25
> [!INDICATION]
> Le raccourci peut sortir du multigraphe. Dans quel graphe la tournée finale doit-elle être réalisable ?

#### Solution

Kruskal produit un arbre sur tous les sommets. Q20 permet d'apparier ses sommets impairs, et Q21 assure que le multigraphe construit possède le circuit demandé à `eulerien`. Chaque sommet est incident à l'arbre : il est donc rencontré lors du parcours de toutes les arêtes de $H$.

Le filtrage garde tous les sommets et ne les garde qu'une fois, à l'exception du rappel du départ pour fermer. Les passages entre deux sommets gardés ne sont pas forcément des arêtes de $H$, mais **ils sont des arêtes du graphe complet $G$**. On obtient bien un circuit hamiltonien. Aucune comparaison de poids n'est nécessaire à ce stade.

### Q26
> [!INDICATION]
> Borner aussi la taille des objets transmis aux fonctions polynomiales, notamment la longueur du parcours eulérien.

#### Solution

Pour $n$ sommets, les matrices manipulées ont au plus $n^2$ cases. Q16 coûte $O(n^2\log n)$. Q18–Q19 réunies ne font qu'un examen par case de la matrice de l'arbre ; le relèvement de Q24 utilise $O(n^2)$ opérations. Le couplage ajoute $|I|/2$ arêtes aux $n-1$ de l'arbre, donc le circuit eulérien a $n+|I|/2$ termes, en comptant départ et retour. Son filtrage est linéaire en cette longueur.

Les autres traitements, en particulier **le calcul du couplage minimum**, sont supposés polynomiaux. Ils sont appelés un nombre constant de fois sur des données de taille polynomiale. On peut donc conclure à un **temps polynomial**, mais pas attribuer à la fonction entière la seule complexité de Kruskal.

### I.C.5 — Preuve de l'approximation

### Q27
> [!INDICATION]
> Transformer le tour optimal en une solution admissible du problème d'arbre couvrant, afin de pouvoir utiliser la minimalité de $T$.

#### Solution

Supprimons une arête de $U$. Les autres relient encore tous les sommets en un chemin ; ce chemin ne contient aucun cycle et c'est donc un arbre couvrant. Notons $w$ le poids supprimé. Par minimalité, $c(T)\leq c(U)-w$. Comme $w$ est strictement positif, on obtient même **$c(T)<c(U)$**. Remarquer que cette première comparaison ne fait pas intervenir l'inégalité triangulaire.

### Q28
> [!INDICATION]
> Regarder l'ordre dans lequel la tournée optimale rencontre les sommets à apparier, sans tenir compte des autres villes.

> [!INDICATION]
> Sur une liste cyclique de longueur paire, essayer deux décalages d'une même façon d'associer les termes consécutifs.

#### Solution

Écrivons $u_1,\ldots,u_{2s}$ pour les sommets impairs dans leur ordre d'apparition sur $U$. Le tronçon qui mène de $u_i$ au suivant dans cet ordre coûte au moins l'arête directe, par application répétée de l'inégalité triangulaire. Il faut appliquer aussi cet argument du dernier au premier. Les tronçons se partagent tout $U$ : le coût total des $2s$ liaisons directes ne dépasse donc pas $c(U)$.

Utilisons maintenant deux couplages parfaits :

- le premier apparie $u_1$ avec $u_2$, puis $u_3$ avec $u_4$, etc. ;
- le second apparie $u_2$ avec $u_3$, etc., et $u_{2s}$ avec $u_1$.

Leurs coûts additionnés donnent exactement celui du parcours raccourci. Le moins cher est au plus à la moitié de cette somme, et $M$ est au moins aussi bon que lui. D'où **$c(M)\leq c(U)/2$**. Avec deux sommets les deux listes de paires se confondent, mais leur coût est bien compté deux fois dans le parcours fermé. Avec zéro sommet le coût est nul.

> [!METHODE]
> Pour borner un minimum difficile à calculer, construire des solutions de comparaison. Ici on ne sait pas nécessairement laquelle des deux est bonne, mais leur somme suffit.

### Q29
> [!INDICATION]
> Partager le parcours eulérien en tronçons entre les sommets que la fonction a choisi de conserver.

#### Solution

Le parcours eulérien consomme chaque arête de $H$ exactement une fois. Son coût, évalué avec les poids de $G$, est donc $c(T)+c(M)$, même pour une arête présente dans les deux structures. Entre deux premières occurrences retenues, le circuit hamiltonien prend la liaison directe au lieu du tronçon correspondant ; de même du dernier sommet retenu au retour au départ. Par l'inégalité triangulaire, aucune de ces substitutions n'augmente le coût. Ainsi

$$c(C)\leq c(T)+c(M).$$

En additionnant Q27 et Q28, on trouve **$c(C)<3c(U)/2$** (la borne large usuelle suffit également). La solution est réalisable par Q25 et le temps polynomial par Q26 : ce sont bien les trois ingrédients de la garantie d'approximation.

### Q30
> [!INDICATION]
> Chercher un parcours qui revient au centre d'une étoile avant de repartir vers une autre feuille. Que peut coûter la liaison directe entre ces deux feuilles ?

#### Solution

Prenons une étoile de centre $o$ et de feuilles $a,b,c$. Dans le graphe complet, attribuons le poids 1 aux trois rayons. Choisissons les autres poids comme suit :

| arête | $ab$ | $bc$ | $ac$ |
|---|---:|---:|---:|
| poids | 2 | 3 | 100 |

Les trois rayons sont l'unique arbre minimal, et les degrés y sont $3,1,1,1$. Il faut donc un couplage parfait des quatre sommets. Le moins cher prend $ab$ et $oc$, de poids total 3 ; les autres choix coûteraient 4 ou 101. Dans le multigraphe, $oc$ apparaît deux fois.

Le parcours $o,b,a,o,c,o$ utilise toutes ces arêtes une fois chacune. Après filtrage, le passage $a,o,c$ est remplacé par $a,c$ : on paie 100 au lieu de 2. La tournée rendue a pour poids $1+2+100+1=104$. Or $o,a,b,c,o$ coûte $1+2+3+1=7$, donc l'optimum est **au plus** 7. Cela suffit à réfuter la garantie $3/2$. Il suffit d'une exécution permise par l'algorithme ; nul choix malheureux de l'arbre ou du couplage n'a d'ailleurs été nécessaire.

## Partie II — Espaces d'arbres

Un arbre est considéré à isomorphisme près en respectant les numéros des feuilles. Tourner une bifurcation sur le papier ne change donc pas le sommet du graphe d'édition. Une information utile pour reconnaître un vrai changement est la **bipartition des feuilles** obtenue en coupant une branche.

## II.A — Prise en main

### Q31
> [!INDICATION]
> Pour cinq feuilles, noter les deux paires de feuilles qui ont le même voisin interne. La représentation OCaml de l'arbre 1 permet de les retrouver sans lire les traits de la figure.

> [!INDICATION]
> Comparer le résultat du SPR et celui du NNI par les paires terminales obtenues, et non en cherchant à déplacer physiquement la même branche.

#### Solution

Appelons *cerise* une paire de feuilles ayant le même voisin. Supprimer la racine fictive dans l'expression OCaml du sujet montre les cerises $12$ et $35$. La feuille centrale est 4. Pour dessiner un tel arbre, utilisons $ab|c|de$ comme abréviation du dessin

```text
 a       c       d
  \      |      /
   o-----o-----o
  /             \
 b               e
```

Sur la branche interne de gauche, l'échange peut mettre la feuille 4 en cerise avec 1 ou avec 2. La cerise $35$ n'est pas touchée. Sur celle de droite, c'est $12$ qui n'est pas touchée. Voici les substitutions donnant **tous les dessins des voisins** :

| $a$ | $b$ | $c$ | $d$ | $e$ |
|---:|---:|---:|---:|---:|
| 1 | 4 | 2 | 3 | 5 |
| 2 | 4 | 1 | 3 | 5 |
| 1 | 2 | 5 | 3 | 4 |
| 1 | 2 | 3 | 4 | 5 |

Pour relier les arbres 1 et 2, la légende de l'arbre 5 donne une information supplémentaire : $5$ et le sous-arbre $12$ sont de part et d'autre de la branche interne $e$ et incidents à elle. C'est donc la branche qui isole la cerise $35$. Pour que le SPR sur $e$ change l'arbre, la partie mobile est cette cerise : si on gardait seulement le côté $35$ comme support, il n'y aurait, après suppression du nœud de degré 2, qu'une branche entre 3 et 5 pour recoller. Sur le support à trois feuilles $1,2,4$, l'ancienne attache de $35$ est du côté de 4. La nouvelle est donc du côté d'une feuille $x$ égale à 1 ou 2. **Le NNI échangeant $x$ et 4 sur l'autre branche interne** rend $x$ centrale et groupe 4 avec la feuille restante : c'est l'arbre 2. Si $f$ porte 2, c'est la première ligne du tableau ; si $f$ porte 1, c'est la deuxième. Le trait précis de $f$ n'est pas conservé dans l'extraction.

### Q32
> [!INDICATION]
> Écrire le nombre d'arêtes de deux façons, par la propriété d'arbre et par la somme des degrés.

#### Solution

Il y a $n$ feuilles et, disons, $h$ sommets internes. Un arbre à $n+h$ sommets a $n+h-1$ arêtes. En sommant les degrés, on trouve $n+3h$ puisque tout sommet interne a degré 3, sans exception de racine. Ainsi

$$n+3h=2(n+h-1).$$

On obtient $h=n-2$. **Il y a $2n-2$ nœuds et $2n-3$ branches.** La vérification pour $n=2$ est utile : les deux feuilles sont reliées directement par une seule branche et il n'y a pas de sommet interne.

### Q33
> [!INDICATION]
> Construire deux bijections réversibles : pour l'une choisir l'emplacement d'une racine, pour l'autre se servir de la feuille de plus grand numéro.

#### Solution

Subdiviser une branche d'un arbre non raciné par un sommet de degré 2 produit exactement un arbre raciné au sens du sujet. La réciproque est de supprimer la racine en recollant ses deux voisins ; on retrouve l'arbre et la branche choisie. Deux branches ne sont pas confondues par une symétrie qui fixerait les feuilles : les bipartitions qu'elles induisent distinguent leurs positions. Il y a donc **$2n-3$ choix**, et $|RB(n)|=(2n-3)|B(n)|$.

Pour la seconde bijection, supprimer la feuille $n$ et sa branche. Son ancien voisin, désormais de degré 2, est la racine de l'arbre à $n-1$ feuilles ; pour $n=2$, la feuille isolée est racine par convention. L'inverse rattache la feuille $n$ exactement à la racine. Ainsi $|B(n)|=|RB(n-1)|$.

En combinant, on passe de $|B(n-1)|$ à $|B(n)|$ par multiplication par $2n-5$. Comme $|B(2)|=1$, le résultat est **$(2n-5)!!$**, produit des entiers positifs impairs jusqu'à $2n-5$, avec produit vide égal à 1. On trouve successivement $1,1,3,15$ pour $n=2,3,4,5$.

### Q34
> [!INDICATION]
> Combien de façons y a-t-il de choisir le partenaire de la feuille 1 dans une cerise, et que reste-t-il à choisir ensuite ?

#### Solution

Un arbre à quatre feuilles a deux sommets internes et une unique branche entre eux. Les deux cerises forment une partition en deux paires. Le partenaire de 1 suffit à identifier toute la partition. À partir de l'une de ces partitions, les deux recombinaisons de la branche centrale donnent précisément les deux autres. On doit donc tracer **toutes les arêtes** du triangle :

```text
        12|34
       /     \
   13|24-----14|23
```

### Q35
> [!INDICATION]
> Compter les alternatives autour d'une branche, puis justifier qu'un même voisin ne sera pas recompté autour d'une autre.

#### Solution

Pour $n\geq 3$, les $n$ branches terminales sont distinctes. Il reste $n-3$ branches internes d'après Q32. Sur l'une d'elles, si la partition des quatre sous-arbres est $AB|CD$, elle peut devenir $AC|BD$ ou $AD|BC$. Les quatre échanges proposés en choisissant une branche de chaque côté ne donnent donc que **deux** arbres nouveaux.

Les deux nouvelles bipartitions diffèrent de l'ancienne et entre elles : on peut choisir une feuille témoin dans chacun des quatre sous-arbres pour le voir. Toutes les autres branches gardent leur bipartition des feuilles. En particulier modifier une autre branche laisserait en place la bipartition qu'on vient de supprimer ; cela ne peut donner le même résultat. D'où

$$\boxed{2(n-3)\text{ voisins pour }n\geq 3.}$$

Pour $n=2$, l'unique branche relie deux feuilles et aucun NNI n'est possible.

### Q36
> [!INDICATION]
> Fixer un chemin entre deux feuilles et prendre un nœud interne immédiatement à côté de ce chemin. Peut-on le faire entrer sur le chemin sans en perdre un autre ?

> [!INDICATION]
> Une fois la forme chenille obtenue, il reste à comparer deux étiquetages. Penser à un tri par échanges locaux.

#### Solution

Partons d'un chemin entre deux feuilles. S'il ne contient pas tous les nœuds internes, par connexité il existe une branche $uv$ partant d'un sommet $u$ du chemin vers un sommet interne $v$ hors du chemin. Le sommet $u$ porte deux sous-arbres qui contiennent respectivement les deux extrémités du chemin. Échangeons l'un de ces sous-arbres avec l'un de ceux portés par $v$ du côté extérieur. Après le NNI, pour relier les mêmes extrémités il faut passer par $u$ **et** $v$. Le reste du chemin dans les deux anciens côtés est conservé. Le nombre de nœuds internes sur le chemin a crû de 1. Il est borné par $n-2$, donc le procédé s'arrête sur une chenille.

Cette étape seule ne prouve pas encore la connexité : deux chenilles pourraient appartenir à deux composantes différentes. Numérotons les positions de leurs feuilles le long de l'axe interne, avec deux feuilles à chaque extrémité pour $n\geq 4$. Deux positions consécutives sont soit dans une même cerise terminale, soit attachées à deux nœuds voisins de l'axe. Dans le premier cas, changer leur ordre écrit ne change pas l'arbre. Dans le second cas, un NNI permute les deux feuilles et conserve la forme chenille. On peut donc effectuer un tri par transpositions consécutives et atteindre la chenille rangée de 1 à $n$. Les opérations étant réversibles, **tout arbre est relié à tout autre** via cette chenille de référence. Les rangs 2 et 3 sont immédiats.

### Q37
> [!INDICATION]
> Une fois le sous-arbre à déplacer enlevé, considérer l'arbre restant comme un support fixe. Le déplacement de l'attache peut être découpé en petits pas.

#### Solution

Élaguons $S$ en effaçant le nœud devenu de degré 2 dans l'arbre support. L'arbre initial et l'arbre final s'interprètent comme deux greffes de $S$ sur ce même support, en deux branches éventuellement éloignées. D'une branche à l'autre on peut avancer par branches ayant une extrémité commune.

Pour un pas, l'attache actuelle sépare $S$ et un côté $U$, face à un nœud de bifurcation portant $V$ et $W$. Déplacer la greffe sur la branche de $V$ donne la disposition $(S,V)|(U,W)$ au lieu de $(S,U)|(V,W)$ : c'est un NNI. Si les positions coïncident, aucun pas n'est requis. En répétant ces pas on réalise tout SPR.

Pour l'autre sens, partons de $(A,B)|(C,D)$. Pour grouper $A$ avec $C$, détachons $B$ et greffons-le sur **la branche de $D$**. On obtient bien $(A,C)|(B,D)$. En intervertissant $C,D$ on réalise l'autre NNI. Ainsi les arêtes du graphe NNI sont aussi dans le graphe SPR. Comme ils ont les mêmes sommets, **la connexité de Q36 se transmet au graphe SPR**.

## II.B — Étude de $G_{\mathrm{NNI}}(5)$

### Q38
> [!INDICATION]
> Appliquer séparément le comptage global des arbres et le comptage local des mouvements.

#### Solution

Un sommet est un des $(2\times 5-5)!!=15$ arbres. Chacun a deux branches internes donnant chacune deux alternatives, donc **15 sommets de degré 4**. On peut contrôler le nombre de sommets autrement : on choisit la feuille centrale de cinq façons et la partition des quatre restantes en cerises de trois façons. Il faudra tracer $15\times 4/2=30$ arêtes à Q40.

### Q39
> [!INDICATION]
> Représenter chaque arbre par ses deux cerises. Décrire en ces termes la condition de voisinage.

> [!INDICATION]
> Pour les distances, fixer un arbre et séparer ceux qui ont la même feuille centrale des autres.

#### Solution

Notons $[X,Y]$ la paire non ordonnée de cerises. Les cerises sont deux paires disjointes et elles suffisent à reconstituer l'arbre. Q31 montre que deux arbres distincts sont voisins si et seulement s'ils ont une cerise en commun : avec une cerise fixée, on peut en effet passer d'un choix de l'autre à n'importe lequel des deux autres choix.

**Triangles.** Une cerise déterminée $X$ figure dans trois arbres et engendre donc un triangle. Un triangle qui ne serait pas de cette forme aurait des sommets $[X,Y],[Y,Z],[Z,X]$ ; $X,Y,Z$ seraient trois paires disjointes, impossibles à placer sur cinq feuilles. Les deux cerises d'un arbre donnent donc **exactement deux triangles** le contenant.

**Pentagones.** Écrivons en cercle $12,34,15,23,45$. Si on lit chaque fois deux termes consécutifs, on obtient successivement
$$[12,34],\ [34,15],\ [15,23],\ [23,45],\ [45,12].$$
Chaque arbre est bien défini, les cinq arbres sont distincts et deux arbres consécutifs, y compris le dernier et le premier, partagent une cerise. Permuter 1 et 2 fixe $[12,34]$ mais change le pentagone. Tout arbre se déduit de $[12,34]$ par réétiquetage, donc tout arbre appartient à des cycles de longueur 5.

**Distance.** Partons de $t=[12,34]$. Si la feuille centrale d'un autre arbre n'est pas 5, l'une de ses cerises est $5x$. L'une des cerises de $t$ est disjointe de $5x$. L'arbre formé de cette cerise et de $5x$ fournit donc un intermédiaire, à moins que l'on soit déjà voisin. Toutes ces distances sont au plus 2. Si la feuille centrale reste 5, les deux arbres autres que $t$ sont $[13,24]$ et $[14,23]$. Aucune de leurs cerises n'est égale à une cerise de $t$ ; aucune non plus n'en est disjointe. Il ne peut donc y avoir ni liaison directe ni arbre intermédiaire prenant une cerise de chaque côté. Une chaîne de longueur 3 existe cependant :

$$[12,34]\;-\;[12,35]\;-\;[35,24]\;-\;[24,13].$$

Échanger 3 et 4 traite l'autre cible. On a prouvé **l'exactitude** de la distance et du nombre de cibles, deux, par sommet.

### Q40
> [!INDICATION]
> Tracer les triangles correspondant aux cerises suffit, à condition d'identifier les sommets appartenant à deux triangles.

#### Solution

Pour obtenir un dessin lisible sans trente liaisons croisées, préparons deux listes de cerises :

```text
i     0   1   2   3   4
A    12  34  15  23  45
B    35  25  24  14  13
```

Les $A_i$ consécutifs sont disjoints. Pour chaque $A_i$, $B_i$ est la troisième paire disjointe de lui, en plus de $A_{i-1},A_{i+1}$. Enfin $B_i$ est disjoint de $B_{i-2}$ et $B_{i+2}$. Tous les indices sont cycliques modulo 5.

Appelons $P_i$ l'arbre de cerises $A_i,A_{i+1}$, $S_i$ celui de cerises $A_i,B_i$ et $Q_i$ celui de cerises $B_i,B_{i+2}$. Voici le graphe, **à recoller en identifiant les noms identiques** :

```text
P4------P0------P1------P2------P3------P4
  \    /  \    /  \    /  \    /  \    /
    S0      S1      S2      S3      S4

Q3------Q0------Q2------Q4------Q1------Q3
  \    /  \    /  \    /  \    /  \    /
    S0      S2      S4      S1      S3
```

Par exemple le triangle $P_4,S_0,P_0$ a pour cerise commune $A_0=12$, et le triangle $Q_3,S_0,Q_0$ a pour cerise commune $B_0=35$. Les cinq sommets $S_i$ de la bande du bas sont bien ceux de la bande du haut, dans un autre ordre. On a les dix triangles de cerise fixée, chacun donnant trois arêtes non répétées. On retrouve les 30 arêtes prévues.

## II.C — Construction de $G_{\mathrm{NNI}}(n)$

La représentation a deux conventions distinctes : la racine fictive est sur la branche de $n$, et à chaque nœud le sous-arbre qui contient le maximum se trouve à droite. La première convention fixe l'endroit depuis lequel lire l'arbre ; la seconde fixe l'ordre de lecture des deux fils.

### Q41
> [!INDICATION]
> Une feuille contribue une étiquette ; un nœud demande de parcourir ses deux enfants. On peut construire la liste sans concaténations répétées.

#### Solution

Donnons à l'auxiliaire `ajoute t suite` le sens suivant : étiquettes de `t` dans l'ordre gauche-droite, **suivies de** `suite`. Le cas feuille ajoute donc simplement une tête de liste.

```ocaml
let feuilles t =
  let rec ajoute t suite =
    match t with
    | Feuille i -> i :: suite
    | Noeud (a,b) -> ajoute a (ajoute b suite)
  in
  ajoute t []
```

Pour un nœud, on prépare la liste du côté droit suivie de `suite`, puis on la complète par la gauche. Chaque nœud est traité une fois. Une solution utilisant `feuilles a @ feuilles b` est aussi correcte, mais peut recopier plusieurs fois de longues listes.

### Q42
> [!INDICATION]
> Chaque couple contient déjà toute l'information locale du sommet en son second champ.

#### Solution

Dans le graphe simple représenté, chaque voisin figure une fois dans la liste d'adjacence. Le degré est donc la longueur de cette liste ; on garde l'ordre des sommets du graphe.

```ocaml
let degres (g : graphe) =
  List.map (fun (_,voisins) -> List.length voisins) g
```

Il s'agit des degrés des **sommets du graphe d'arbres**, pas des degrés 1 ou 3 des nœuds à l'intérieur de ces arbres.

### Q43
> [!INDICATION]
> Pourquoi l'énoncé impose-t-il à la fois une racine particulière et un ordre des deux fils ?

#### Solution

Deux arbres non racinés identiques au sens étiqueté ont la feuille $n$ à des emplacements correspondants. Les racines fictives correspondent donc. En dessous, la répartition des feuilles entre les deux côtés est la même, à permutation des côtés près. Mais le maximum appartient à un seul côté et impose que ce soit le fils droit. Le même raisonnement s'applique récursivement à chaque nœud. Les représentations sont donc terme à terme identiques. L'implication inverse est immédiate par suppression de la racine fictive.

```ocaml
let egaux (a : arbre) (b : arbre) = a = b
```

> [!PIEGE]
> `=` est l'égalité structurelle ; `==` teste l'identité physique et n'est pas approprié. Inversement, `=` sans normalisation ne résoudrait pas en général l'égalité de deux arbres non ordonnés.

### Q44
> [!INDICATION]
> La condition est existentielle et on dispose déjà du prédicat sur deux arbres.

#### Solution

Avec l'ordre d'arguments « liste, puis arbre », il suffit de fixer le premier argument de `egaux` et de tester les éléments jusqu'au premier succès :

```ocaml
let appartient liste a = List.exists (egaux a) liste
```

Sur une liste vide `List.exists` renvoie `false`, comme le demande l'appartenance.

### Q45
> [!INDICATION]
> Se placer à un nœud qui a un enfant interne. Parmi les quatre sous-arbres autour de la branche qui les joint, fixer celui qui mène vers la racine.

> [!INDICATION]
> Séparer les mutations touchant une branche immédiatement sous le nœud et celles qui ont lieu entièrement à l'intérieur d'un enfant. Refaire l'ordre canonique après chaque reconstruction.

#### Solution

Dans la partie réellement arborescente située du côté opposé à la feuille $n$, toute branche interne va d'un parent à un enfant interne. Supposons l'enfant composé de $a,b$ et appelons $r$ son frère. Du point de vue du parent, on voit le groupe $(a,b)$ à côté de $r$. Gardons fixe le côté extérieur. Les deux nouvelles configurations ont pour groupe $(a,r)$ à côté de $b$, ou $(b,r)$ à côté de $a$. Il n'est donc pas nécessaire de transporter explicitement le quatrième sous-arbre dans la récursion.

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
      let ici = tourne l r @ tourne r l in
      let gauche = List.map (fun l' -> joint l' r) (changements l) in
      let droite = List.map (fun r' -> joint l r') (changements r) in
      ici @ gauche @ droite

let voisinsNNI = function
  | Feuille _ -> []
  | Noeud (u,f) -> List.map (fun v -> joint v f) (changements u)
```

`maximum` peut toujours suivre le fils droit puisque les arguments sont canoniques ; `joint` préserve cette propriété. Dans `changements`, `ici` traite les branches vers les enfants internes, et les deux autres listes traitent exactement les branches plus profondes. Les cas sont exhaustifs et disjoints par position de la branche, et Q35 garantit que les arbres produits sont distincts.

> [!PIEGE]
> Appeler `changements` sur l'arbre entier traiterait la racine fictive comme un vrai sommet de degré 3. La branche terminale de $n$ ne doit engendrer aucun mouvement.

### Q46
> [!INDICATION]
> Écrire les premières expressions avec un emboîtement toujours du même côté et regarder où doit apparaître le plus grand numéro.

#### Solution

La feuille $n$ doit être le fils droit de la racine fictive. Pour obtenir l'ordre croissant sur l'axe, on peut emboîter successivement une feuille nouvelle et toute l'expression déjà construite.

```ocaml
let rec chenille n =
  if n < 1 then invalid_arg "chenille"
  else if n = 1 then Feuille 1
  else Noeud (chenille (n-1), Feuille n)
```

Tous les nœuds construits sont disposés en chaîne dans l'expression, et le dernier est supprimé comme racine fictive lors du passage à l'arbre non raciné. L'axe porte donc bien les feuilles dans l'ordre annoncé, à l'ordre indifférent dans les cerises près.

### Q47
> [!INDICATION]
> L'insertion ajoute un sommet isolé ; elle ne doit ni dupliquer un sommet ni effacer ses voisins s'il est déjà présent.

#### Solution

Cherchons l'arbre uniquement dans le premier champ des couples. S'il est absent, la liste d'adjacence à créer est vide.

```ocaml
let present a g =
  List.exists (fun (s,_) -> egaux a s) g

let insere a g =
  if present a g then g else (a,[]) :: g
```

Cette convention rend l'insertion idempotente. Comme les listes OCaml sont immuables, l'ancienne valeur de `g` reste utilisable, et c'est la valeur renvoyée qu'il faudra transmettre aux appels suivants.

### Q48
> [!INDICATION]
> Une seule arête non orientée doit apparaître dans deux listes d'adjacence. Éviter les doublons dans chacune.

#### Solution

Avec les deux extrémités déjà insérées, on reconstruit les couples d'adjacence en laissant inchangés ceux des autres sommets.

```ocaml
let relie g a b =
  let ajoute x l =
    if appartient l x then l else x :: l
  in
  if egaux a b then g
  else
    List.map (fun (s,l) ->
      if egaux s a then (s, ajoute b l)
      else if egaux s b then (s, ajoute a l)
      else (s,l)) g
```

En traitant symétriquement $a$ et $b$, on conserve la représentation d'un graphe non orienté. Le test initial évite de créer une boucle ; il n'écarte aucun vrai voisin NNI.

### Q49
> [!INDICATION]
> Un parcours de graphe n'a pas besoin de connaître tous les sommets au départ, à condition de savoir engendrer tous les voisins du sommet courant.

> [!INDICATION]
> Marquer le sommet au moment de l'ajouter au travail en attente. En revanche, l'arête vers lui doit être enregistrée même s'il était déjà connu.

#### Solution

La chenille fournit un sommet de départ. Le graphe en construction joue en même temps le rôle d'ensemble des sommets découverts. La pile contient ceux qui sont découverts mais pas encore développés.

```ocaml
let grapheNNI n =
  let s = chenille n in
  let rec explore g = function
    | [] -> g
    | a :: reste ->
        let traite (h,pile) b =
          if present b h then (relie h a b, pile)
          else
            let h' = insere b h in
            (relie h' a b, b :: pile)
        in
        let g',pile' =
          List.fold_left traite (g,reste) (voisinsNNI a)
        in
        explore g' pile'
  in
  explore (insere s []) [s]
```

**Terminaison.** Un arbre n'est empilé que s'il était absent du graphe, et il y est aussitôt inscrit. Il ne sera jamais empilé une seconde fois. Les arbres possibles sont en nombre fini par Q33 et chaque traitement de voisinage finit.

**Correction.** `voisinsNNI` ne donne que de vrais voisins et les donne tous. Après le traitement de $a$, toutes ses arêtes figurent donc dans le graphe. À la fin, la composante atteinte est fermée par passage aux voisins : un chemin menant à un sommet oublié aurait une première arête sortant de l'ensemble atteint, ce qui est impossible. La connexité de Q36 prouve que la composante est tout $G_{\mathrm{NNI}}(n)$. L'exploration ne prétend pas être polynomiale en $n$ : la sortie elle-même contient $(2n-5)!!$ sommets.

## II.D — $G_{\mathrm{SPR}}(n)$ est hamiltonien

Les ensembles $S_i$ permettent de remplacer chaque sommet du graphe au rang $n$ par tout un groupe de sommets au rang $n+1$. La difficulté n'est pas seulement de relier deux groupes : il faut préparer une entrée **et** une sortie permettant de visiter chaque groupe en entier.

### Q50
> [!INDICATION]
> Deux arbres du même groupe ont exactement le même support après suppression d'une feuille particulière. Quelle découpe permet de passer de l'un à l'autre ?

#### Solution

Fixons $t_i$ et deux branches distinctes de cet arbre. Dans l'extension correspondant à la première branche, détachons la feuille $n+1$. Greffons-la sur la deuxième branche et supprimons le nœud de degré 2 à l'ancienne attache. Le résultat est précisément l'extension voulue. Le déplacement d'une seule feuille est autorisé par la définition du SPR. **Toute paire de sommets distincts de $S_i$ est donc reliée.**

On obtient une clique de taille $2n-3$, une position par branche. L'identité de l'ancien arbre ne dépend pas de la position : c'est ce qui rend possible un trajet libre entre positions d'insertion.

### Q51
> [!INDICATION]
> Choisir des insertions qui puissent être reconnues avant et après le SPR, même si le sous-arbre déplacé est très grand.

> [!INDICATION]
> Une feuille de numéro fixé est une telle référence. Que devient sa branche si on remplace cette feuille par une cerise ?

#### Solution

Pour $1\leq k\leq n$, notons $t_i^{(k)}$ l'arbre où la nouvelle feuille est insérée sur la branche terminale de $k$. Il contient donc la cerise $\{k,n+1\}$. Dans le SPR de $t_i$ à $t_j$, remplaçons uniformément la feuille $k$ par ce petit sous-arbre à deux feuilles.

Si $k$ est dans le sous-arbre déplacé, les deux feuilles voyagent ensemble. Si $k$ est dans le support, la cerise reste dans le support. Plus précisément, lorsqu'une coupe ou une greffe devait agir sur l'ancienne branche de $k$, on la fait sur la branche menant au nœud commun de la cerise, pas sur l'un de ses deux brins terminaux. Le SPR laisse donc intacte la cerise et transforme bien $t_i^{(k)}$ en $t_j^{(k)}$.

On obtient mieux qu'une arête : **une liaison de référence pour chaque étiquette $k$**. Au rang $n\geq 3$, des feuilles différentes ont des branches terminales différentes. On dispose ainsi dans chaque clique de plusieurs points de passage distincts, ce qui sera essentiel pour fermer le cycle.

### Q52
> [!INDICATION]
> Essayer de remplacer chaque sommet du cycle de récurrence par un chemin hamiltonien dans sa clique. Quelle condition faut-il imposer aux deux liaisons incidentes ?

> [!INDICATION]
> Étiqueter les arêtes du cycle de sorte que deux arêtes consécutives portent des étiquettes différentes, y compris au point de fermeture. Ne pas supposer le cycle de longueur paire.

#### Solution

**Initialisation.** À quatre feuilles, le graphe NNI est le triangle de Q34. Les mouvements NNI étant des SPR, ce triangle parcourt aussi tous les sommets du graphe SPR.

**Partition au rang suivant.** Soit $t_0,\ldots,t_{r-1},t_0$ un cycle hamiltonien au rang $n\geq 4$. Tout arbre de $B(n+1)$ a un unique parent : on enlève la feuille $n+1$ puis on efface son ancien voisin de degré 2 en recollant les deux branches. L'arbre obtenu est un unique $t_i$. Les cliques $S_i$ sont donc disjointes et épuisent tous les sommets du nouveau graphe.

**Choix des liaisons.** Colorons les $r-1$ premières arêtes du cycle alternativement par les étiquettes 1 et 2, puis sa dernière arête par 3. En tout sommet les deux arêtes incidentes ont des étiquettes distinctes, même en $t_0$. Pour l'arête allant de $t_i$ à $t_j$ et portant $k$, traversons au rang suivant l'arête de $t_i^{(k)}$ à $t_j^{(k)}$. Elle existe par Q51.

**Parcours à l'intérieur d'une clique.** On sait par quel sommet y entrer et par quel sommet en sortir : ils sont distincts par le choix des couleurs. Entre ces deux sommets, plaçons tous les autres sommets de la clique dans un ordre quelconque. Deux sommets successifs sont reliés par Q50 : c'est un chemin hamiltonien local aux extrémités prescrites. On enchaîne ces chemins le long du cycle puis on emprunte la liaison de retour. Aucune répétition n'est possible hors du retour au départ, car les cliques partitionnent l'espace.

Cela prouve **l'existence d'un circuit hamiltonien pour tout $n\geq 4$**. Pour $n=2,3$, il y a un unique arbre : la conclusion dépend seulement de la convention qui autorise, ou non, le circuit de longueur zéro sur un sommet.

> [!PIEGE]
> Une arête quelconque entre chaque paire de cliques consécutives ne suffit pas à la preuve : elle pourrait imposer de sortir d'une clique par le sommet même où l'on vient d'entrer. Les liaisons indexées par les feuilles lèvent précisément cet obstacle.

## Bilan

- **Décision et approximation.** Un certificat établit qu'une solution atteint un seuil ; une réduction traduit la réponse à une instance ; une réduction avec écart va jusqu'à séparer les coûts de toutes les sorties possibles. Ne pas confondre ces trois tâches.
- **Christofides.** L'arbre garantit la connexité, le couplage garantit la parité, la complétude autorise les raccourcis. L'inégalité triangulaire, elle, intervient dans le prix des raccourcis et dans la comparaison du couplage au tour optimal.
- **Espaces d'arbres.** Une branche interne indique où agir et sa bipartition permet de reconnaître le changement. Une représentation canonique transforme ensuite une égalité à isomorphisme près en égalité structurelle utilisable par un parcours de graphe.
- **Récurrence hamiltonienne.** Pour agrandir un cycle, prouver la connexité entre blocs est trop faible. Il faut pouvoir imposer deux points distincts par bloc puis visiter tout son intérieur. C'est le lien précis entre les trois dernières questions.
