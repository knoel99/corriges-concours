# Centrale-Supélec MPI — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cc98e61a6da75b445a2ddf2fd10006d48f810e0b#diff-5e330975171820412b73992b8bb9549afb9318e48a0d5a532c1188d3d6167b50) |

## Présentation du sujet

Deux graphes très différents occupent ces 4 heures. Dans la partie I (Q1–Q30), **un sommet est une ville** : on veut visiter toutes les villes, une fois chacune, à moindre coût. Les réductions comparent des problèmes de décision ; l'algorithme de Christofides construit au contraire une solution et en majore le coût. Il faut passer facilement du raisonnement sur les arêtes aux matrices du code C.

Dans la partie II (Q31–Q52), **un sommet est un arbre entier** et une arête représente une modification locale. On compte les arbres, puis leurs voisins, avant d'explorer leur graphe en OCaml. La dernière récurrence construit un circuit dans cet espace : elle ne construit pas un circuit dans un arbre.

**Organisation possible.** Réserver environ deux heures à la première partie, puis aborder la seconde sans attendre d'avoir résolu toutes les réductions. Le calcul du poids, le certificat et les premières réductions (Q3–Q6), les degrés (Q18–Q21) et les petites fonctions de Q41–Q44 sont accessibles indépendamment des preuves les plus longues. Garder un temps de relecture pour trois vérifications : fermeture des circuits, correspondance des indices après restriction à un sous-graphe, et statut réel ou fictif d'une branche dans le code OCaml. La calculatrice est autorisée mais n'est pas nécessaire.

## Partie I — Problème du voyageur de commerce

Un circuit est représenté en C avec répétition du départ à la fin. Sauf cas dégénérés, on raisonne sur $n\geq 3$ villes. Pour le code, on suppose les structures et primitives du sujet disponibles, `<stdlib.h>` et `<stdbool.h>` inclus, les tailles et sommes représentables et les allocations réussies.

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

Pour $n=1$, il y a un seul circuit, la suite réduite à l'unique sommet, de poids 0. Pour $n=2$, il y a aussi un seul circuit : l'aller-retour sur l'unique arête, de poids 2 avec la pondération unitaire. Dans ce dernier cas, inverser le sens donne la même suite à départ fixé.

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
    for (int k = 1; k < c.longueur; k = k + 1) {
        int u = c.l_sommets[k-1];
        int v = c.l_sommets[k];
        total = total + g.adj[u*g.V + v];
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
> Il faut visiter les six sommets, y compris ceux dont le port extérieur est inactif.

> [!INDICATION]
> Marquer les arcs choisis plutôt que les sommets ; un contrôle local des degrés, puis un suivi depuis les entrées, permet de valider un dessin.

#### Solution

La figure 2 contient deux triangles de sens opposés et les trois arcs $e_p\to s_p$. Pour couvrir tous les sommets en partant de $e_1$, on suit le triangle des entrées jusqu'à $e_3$, on bascule en $s_3$, puis on suit le triangle des sorties jusqu'à $s_1$. Les trois configurations sont les suivantes.

- **Une entrée active :** $e_1\to e_2\to e_3\to s_3\to s_2\to s_1$.
- **Deux entrées actives :** $e_1\to s_1$ et $e_2\to e_3\to s_3\to s_2$.
- **Trois entrées actives :** $e_1\to s_1$, $e_2\to s_2$ et $e_3\to s_3$.

Chaque famille couvre exactement une fois les six sommets et chaque chemin ressort à l'indice par lequel il est entré. La figure reste identique lorsqu'on fait tourner simultanément les indices des deux triangles. Cette rotation donne les configurations où l'unique entrée active est $e_2$ ou $e_3$, ou bien où la paire active diffère de $\{e_1,e_2\}$.

### Q9
> [!INDICATION]
> À un choix de valeur pour une variable correspond un choix de voie entre deux sommets $v_k$. Que faut-il pour qu'une copie de clause soit atteinte ?

#### Solution

Le qualificatif **satisfaisante** est indispensable pour la valuation utilisée dans la construction. Choisir, à partir de $v_k$, la chaîne des occurrences positives si $y_k$ est vraie, celle des négatives si elle est fausse. Pour un signe sans occurrence, la chaîne vide relie directement $v_k$ à $v_{k+1}$. S'il y a plusieurs occurrences dans une même clause on raisonne sur leurs positions, qui ont des ports distincts.

Considérons une clause à part. Les ports actifs correspondent exactement à ses littéraux vrais. Ils sont donc au nombre de un, deux ou trois, **jamais zéro**. Appliquons la couverture de Q8, en faisant tourner les indices pour obtenir l'ensemble de positions actives voulu. Les parcours locaux sont disjoints et chacun va à la sortie qui poursuit la bonne chaîne de variable.

Il reste à concaténer : une fois lancé de $v_k$, on suit les occurrences de son signe et on aboutit à $v_{k+1}$. Ainsi les morceaux forment un seul chemin de $v_1$ à $v_{m+1}$. Les sommets de variable sont vus dans cet ordre et les sommets de chaque clause sont couverts une fois par la couverture locale choisie. Si la valuation laisse une clause fausse, rien dans ce raisonnement ne visite la copie correspondante.

### Q10
> [!INDICATION]
> Lire les choix aux sommets de variable. Pour les propager, distinguer l'existence de bons parcours locaux d'une contrainte sur *tout* parcours hamiltonien.

#### Solution

Dans chaque copie, lisons les indices modulo 3. Quand $e_p\to s_p$ est pris, ni $e_p\to e_{p+1}$ ni $s_{p+1}\to s_p$ ne l'est. Quand il ne l'est pas, ces deux arcs sont les seules possibilités pour sortir de $e_p$ et arriver en $s_p$.

L'entrée extérieure de $e_p$ est prise exactement quand $e_{p-1}\to e_p$ est inutilisé. Il en va de même pour la sortie extérieure de $s_p$ et l'arc $s_p\to s_{p-1}$. Or ces deux arcs intérieurs sont utilisés ensemble. Les mêmes positions sont donc actives en entrée et en sortie.

L'activation se propage ainsi le long de chaque chaîne. À la sortie de $v_k$, le chemin choisit un signe, ce qui fixe $y_k$ (valeur libre si les deux chaînes sont vides). Chaque copie doit recevoir une entrée puisque le chemin la couvre et que ses extrémités sont extérieures à la copie. Cette entrée correspond à un littéral vrai, donc toutes les clauses sont satisfaites.

> [!PIEGE]
> Q8 exhibe des couvertures particulières. Pour la réciproque, la propagation demande une propriété valable pour tout parcours hamiltonien. Ici, elle découle des seuls choix de prédécesseur et de successeur dans la figure.

### Q11
> [!INDICATION]
> Écrire les problèmes en ligne et mettre chaque flèche dans le sens « si je savais résoudre celui de droite, je saurais résoudre celui de gauche ».

#### Solution

La chaîne recherchée est

$$3\text{-SAT}\ \longrightarrow\ \text{chemin orienté}\ \longrightarrow\ \text{chemin non orienté}\ \longrightarrow\ \text{circuit non orienté}\ \longrightarrow\ \text{voyageur (décision)}.$$

Q9 et Q10 donnent le premier maillon. Il utilise un gadget fixe par clause et un nombre d'arcs de raccordement linéaire en variables et occurrences. Les maillons suivants sont Q7, Q5 et Q6. Par composition, on obtient la **NP-difficulté** du circuit hamiltonien et du problème de décision du voyageur de commerce. Tous deux sont dans NP : l'ordre cyclique des sommets est un certificat que l'on vérifie par tests d'adjacence pour le circuit, et par comparaison du poids au seuil pour le voyageur (Q4). **Les deux problèmes sont NP-complets.**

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
    Arete *a = malloc(k * sizeof(Arete));
    int h = 0;
    for (int i = 0; i < n; i = i + 1) {
        for (int j = i+1; j < n; j = j + 1) {
            a[h].s1 = i;
            a[h].s2 = j;
            a[h].p = g.adj[i*n+j];
            h = h + 1;
        }
    }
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

Supposons le graphe connexe. Initialement, chaque sommet est une composante. Une arête de poids minimal parmi celles restant à examiner crée un cycle exactement si ses deux extrémités ont déjà la même couleur. Sinon, on l'ajoute à l'arbre et on fusionne les deux classes. Si le graphe est incomplet, le tableau de Q15 contient aussi les paires de poids 0, que la boucle ignore puisqu'elles représentent des arêtes absentes.

```c
Graphe graphe_nul(int n) {
    Graphe t = alloue_graphe(n);
    for (int i = 0; i < n*n; i = i + 1) t.adj[i] = 0;
    return t;
}

Graphe kruskal(Graphe g) {
    int n = g.V;
    int k = n*(n-1)/2;
    Graphe t = graphe_nul(n);
    Arete *a = liste_aretes(g);
    tri_aretes(a, k);
    int *classe = malloc(n * sizeof(int));
    for (int i = 0; i < n; i = i + 1) classe[i] = i;
    int nb = 0;
    for (int h = 0; h < k && nb < n-1; h = h + 1) {
        int u = a[h].s1, v = a[h].s2;
        int x = classe[u], y = classe[v];
        if (a[h].p != 0 && x != y) {
            t.adj[u*n+v] = t.adj[v*n+u] = 1;
            nb = nb + 1;
            for (int j = 0; j < n; j = j + 1)
                if (classe[j] == y) classe[j] = x;
        }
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

Soit $F$ l'ensemble des arêtes déjà prises. L'invariant est : **il existe un arbre couvrant de poids minimal qui contient $F$**. Initialement, $F$ est vide et le graphe connexe admet un arbre couvrant.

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
    for (int j = 0; j < g.V; j = j + 1)
        if (g.adj[i*g.V+j] != 0) d = d + 1;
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
    int *s = malloc(g.V * sizeof(int));
    int k = 0;
    for (int i = 0; i < g.V; i = i + 1)
        if (degre(g, i) % 2 == 1) {
            s[k] = i;
            k = k + 1;
        }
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
    for (int k = 0; k < c.longueur; k = k + 1) {
        int v = c.l_sommets[k];
        if (v >= n) n = v+1;
    }
    bool *vu = malloc(n * sizeof(bool));
    for (int v = 0; v < n; v = v + 1) vu[v] = false;
    Chemin r = alloue_chemin(n+1);
    int j = 0;
    for (int k = 0; k < c.longueur; k = k + 1) {
        int v = c.l_sommets[k];
        if (!vu[v]) {
            r.l_sommets[j] = v;
            j = j + 1;
            vu[v] = true;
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

Les côtés $AD$ et $BC$ ainsi que la diagonale $AC$ ont poids 1. Ils forment le chemin $D,A,C,B$. Kruskal les accepte donc tous : l'arbre couvrant coûte **3**. Ses deux sommets internes, $A$ et $C$, ont degré 2, tandis que $D$ et $B$ ont degré 1.

Le couplage des deux sommets impairs est imposé : c'est l'arête $BD$, de poids **2**. Les arêtes de l'arbre et du couplage forment alors exactement le tour $A,C,B,D,A$. Tous les degrés valent 2 et le parcours eulérien est déjà hamiltonien. On rend le poids **5**, ici optimal d'après Q1.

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
    for (int i = 0; i < k; i = i + 1) {
        for (int j = 0; j < k; j = j + 1)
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
> Pour cinq feuilles, noter les deux paires de feuilles qui ont le même voisin interne. Repérer aussi la feuille attachée au nœud du milieu.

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

Le SPR de la figure coupe $e$ pour déplacer la cerise $35$ et la greffe sur la branche $f$ qui porte la feuille 2. La feuille 2 devient centrale et les feuilles 1 et 4 forment une cerise. On retrouve ainsi la première ligne du tableau, $14|2|35$. Pour obtenir ce même arbre par NNI, partir de la branche interne qui sépare la cerise $12$ du reste et **échanger les feuilles 2 et 4**. L'échange conserve la cerise $35$ et donne les deux autres positions voulues.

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
let rec applique f liste =
  match liste with
  | [] -> []
  | x :: reste -> f x :: applique f reste

let degres (g : graphe) =
  applique (fun (_,voisins) -> List.length voisins) g
```

Il s'agit des degrés des **sommets du graphe d'arbres**, pas des degrés 1 ou 3 des nœuds à l'intérieur de ces arbres.

### Q43
> [!INDICATION]
> Pourquoi l'énoncé impose-t-il à la fois une racine particulière et un ordre des deux fils ?

#### Solution

Deux arbres non racinés identiques au sens étiqueté ont la feuille $n$ à des emplacements correspondants. Les racines fictives correspondent donc. En dessous, la répartition des feuilles entre les deux côtés est la même, à permutation des côtés près. Mais le maximum appartient à un seul côté et impose que ce soit le fils droit. Le même raisonnement s'applique récursivement à chaque nœud. Les représentations sont donc terme à terme identiques. L'implication inverse est immédiate par suppression de la racine fictive.

```ocaml
let rec egaux a b =
  match a, b with
  | Feuille i, Feuille j -> i = j
  | Noeud (g1,d1), Noeud (g2,d2) -> egaux g1 g2 && egaux d1 d2
  | _ -> false
```

> [!PIEGE]
> Cette comparaison récursive dépend de l'ordre canonique des fils. Elle compare les entiers aux feuilles et les sous-arbres correspondants aux nœuds.

### Q44
> [!INDICATION]
> La condition est existentielle et on dispose déjà du prédicat sur deux arbres.

#### Solution

Avec l'ordre d'arguments « liste, puis arbre », on compare l'arbre à la tête de liste et on poursuit sur la queue si nécessaire.

```ocaml
let rec appartient liste a =
  match liste with
  | [] -> false
  | b :: reste -> egaux a b || appartient reste a
```

La liste vide donne `false` et le premier succès arrête la recherche.

### Q45
> [!INDICATION]
> Se placer à un nœud qui a un enfant interne. Parmi les quatre sous-arbres autour de la branche qui les joint, fixer celui qui mène vers la racine.

> [!INDICATION]
> Séparer les mutations touchant une branche immédiatement sous le nœud et celles qui ont lieu entièrement à l'intérieur d'un enfant. Refaire l'ordre canonique après chaque reconstruction.

#### Solution

Dans la partie réellement arborescente située du côté opposé à la feuille $n$, toute branche interne va d'un parent à un enfant interne. Supposons l'enfant composé de $a,b$ et appelons $r$ son frère. Du point de vue du parent, on voit le groupe $(a,b)$ à côté de $r$. Gardons fixe le côté extérieur. Les deux nouvelles configurations ont pour groupe $(a,r)$ à côté de $b$, ou $(b,r)$ à côté de $a$. Il n'est donc pas nécessaire de transporter explicitement le quatrième sous-arbre dans la récursion.

```ocaml
let rec maximum t =
  match t with
  | Feuille i -> i
  | Noeud (_,d) -> maximum d

let joint a b =
  if maximum a < maximum b then Noeud (a,b) else Noeud (b,a)

let rec changements t =
  match t with
  | Feuille _ -> []
  | Noeud (l,r) ->
      let tourne enfant frere =
        match enfant with
        | Feuille _ -> []
        | Noeud (a,b) ->
            [joint a (joint b frere); joint b (joint a frere)]
      in
      let ici = tourne l r @ tourne r l in
      let gauche = applique (fun l' -> joint l' r) (changements l) in
      let droite = applique (fun r' -> joint l r') (changements r) in
      ici @ gauche @ droite

let voisinsNNI t =
  match t with
  | Feuille _ -> []
  | Noeud (u,f) -> applique (fun v -> joint v f) (changements u)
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
let chenille n =
  let rec construit k =
    if k = 1 then Feuille 1
    else Noeud (construit (k-1), Feuille k)
  in
  if n < 2 then failwith "Il faut au moins deux feuilles"
  else construit n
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
    applique (fun (s,l) ->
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
  let rec traite a g pile voisins =
    match voisins with
    | [] -> (g, pile)
    | b :: reste ->
        if present b g then
          traite a (relie g a b) pile reste
        else
          let g' = insere b g in
          traite a (relie g' a b) (b :: pile) reste
  in
  let rec explore g pile =
    match pile with
    | [] -> g
    | a :: reste ->
        let g', pile' = traite a g reste (voisinsNNI a) in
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

Cela prouve l'existence d'un circuit hamiltonien pour tout $n\geq 4$. Pour $n=2,3$, il y a un unique arbre d'après Q33. La suite formée de ce seul sommet est un chemin fermé et le visite une fois. C'est un circuit hamiltonien selon la définition du sujet. **La conclusion vaut donc pour tout $n\geq 2$.**

> [!PIEGE]
> Une arête quelconque entre chaque paire de cliques consécutives ne suffit pas à la preuve : elle pourrait imposer de sortir d'une clique par le sommet même où l'on vient d'entrer. Les liaisons indexées par les feuilles lèvent précisément cet obstacle.

## Bilan

- **Décision et approximation.** Un certificat établit qu'une solution atteint un seuil ; une réduction traduit la réponse à une instance ; une réduction avec écart va jusqu'à séparer les coûts de toutes les sorties possibles. Ne pas confondre ces trois tâches.
- **Christofides.** L'arbre garantit la connexité, le couplage garantit la parité, la complétude autorise les raccourcis. L'inégalité triangulaire, elle, intervient dans le prix des raccourcis et dans la comparaison du couplage au tour optimal.
- **Espaces d'arbres.** Une branche interne indique où agir et sa bipartition permet de reconnaître le changement. Une représentation canonique transforme ensuite une égalité à isomorphisme près en égalité structurelle utilisable par un parcours de graphe.
- **Récurrence hamiltonienne.** Pour agrandir un cycle, prouver la connexité entre blocs est trop faible. Il faut pouvoir imposer deux points distincts par bloc puis visiter tout son intérieur. C'est le lien précis entre les trois dernières questions.
