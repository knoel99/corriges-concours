# Centrale-Supélec MPI — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

En 4 heures, calculatrice autorisée, on aborde trois questions différentes : *un coup est-il légal ?*, *semble-t-il bon ?*, *peut-on garantir la victoire ?* Un programme répondant à la première ne répond pas aux deux autres. Les 46 questions sont organisées en cinq parties :

- **I, Q1–Q2 :** composantes connexes, libertés et partage du score.
- **II, Q3–Q9 :** moteur en C. La difficulté est moins la syntaxe que le choix de l'état à marquer : une pierre visitée, une liberté déjà comptée ou une pierre retirée.
- **III, Q10–Q23 :** données de parties. On passe de la sélection des plus petites distances au hachage de motifs locaux. Trois unités de coût apparaissent : comparaisons, XOR, consultations d'une table.
- **IV, Q24–Q36 :** recherche arborescente en OCaml. La structure de l'arbre est immuable pendant les simulations, mais ses statistiques sont partagées. Q30 et Q35 se traitent ensemble.
- **V, Q37–Q46 :** complexité d'un problème de décision. Un chemin parcouru dans un circuit de pierres sert de mémoire ; les embranchements distribuent les choix entre les joueurs.

Une répartition possible est 10 minutes pour I, 40 pour II, 60 pour III, 65 pour IV, 50 pour V et 15 de relecture. Les petites fonctions de IV sont accessibles même si l'on n'a pas achevé III. À la relecture, vérifier les bords du goban, le dernier maillon des listes et le dernier zoom : ce sont trois situations où une différence d'une unité change la réponse.

Les dessins de pierres ne sont pas tous présents dans le texte fourni. Une méthode de lecture et les conséquences certaines sont alors données, sans attribuer une couleur ou un coup à un repère invisible.

## Partie I — Introduction au jeu de go

### I.A — Présentation du sujet

Les règles données ici, et non une convention de comptage d'une fédération de go, font foi.

### I.B — Présentation et règles du jeu de go

La grille peut être vue comme un graphe. Les sommets sont les intersections ; les arêtes ne joignent que des positions distantes d'un pas horizontal ou vertical. Il faut distinguer la composante des pierres et sa frontière vide.

### I.C — Généralités sur le jeu de go

### Q1
> [!INDICATION]
> Partir de D et marquer les pierres que l'on peut atteindre sans changer de couleur. Utiliser un autre signe pour les cases libres au contact de ces pierres.

> [!INDICATION]
> Pour les scores, changer d'échelle : examiner tout le plateau, et pas seulement le groupe de D.

#### Solution

On ajoute D à une liste de visite. Pour chaque pierre visitée, on prolonge la visite vers les voisines de même couleur ; si un voisin est libre, on le place dans un **ensemble** $L$. Le nombre demandé est $|L|$. Une même case de $L$ peut être atteinte depuis des pierres différentes.

Sur une seconde copie du dessin, on attribue une intersection occupée au joueur qui l'occupe. Pour une intersection vide, on regarde les couleurs de **tous ses voisins existants**. S'ils sont noirs, le point est noir ; s'ils sont blancs, le point est blanc. La légende assure que le goban est final. La vérification du total est donc $S_N+S_B=5^2$. Le gagnant a au moins 13 points. Le repère D subsiste mais le placement des pierres du dessin de droite a disparu : il manque précisément l'information qui permettrait d'écrire $|L|$, $S_N$, $S_B$ et le nom du gagnant.

> [!PIEGE]
> Une liberté d'un groupe n'est pas nécessairement un point contrôlé par ce groupe : le premier concept demande au moins une voisine du groupe, le second impose une condition à toutes les voisines d'une case vide.

### Q2
> [!INDICATION]
> Si l'on additionne les deux scores finaux, un point peut-il être omis ? Peut-il être compté deux fois ?

#### Solution

Aucun point n'est omis, par définition d'une configuration finale. Deux couleurs ne peuvent revendiquer la même pierre ; elles ne peuvent pas non plus être simultanément l'unique couleur du voisinage d'un point vide, car ce voisinage est non vide. Les deux joueurs se partagent donc les $19^2$ points. Or $361$ est impair. Une égalité donnerait un total égal au double d'un entier. **L'un des scores est strictement supérieur à l'autre.**

Ce raisonnement s'étend aux gobans de dimension impaire supérieure à 1. Sur un goban de dimension paire, l'argument de parité ne suffit plus à exclure une égalité.

## Partie II — Implémentation du jeu de go

Un `goban` passé par valeur contient un **pointeur** vers les cases. Copier la structure permet de lire ou d'écrire le même plateau, mais ne crée pas une position indépendante. On travaille avec des dimensions positives pour lesquelles les tailles allouées et les indices utilisés par les fonctions fournies sont représentables.

### Q3
> [!INDICATION]
> Le tableau doit survivre au retour de la fonction. Choisir une allocation dont l'état initial convient à la représentation de « libre ».

#### Solution

```c
goban initialisation(int d) {
    assert(d > 0);
    goban g;
    g.d = d;
    g.m = calloc((size_t)d * d, sizeof *g.m);
    if (g.m == NULL) abort();
    return g;
}
```

Il y a $d^2$ **entiers**, non $d^2$ octets. `sizeof *g.m` est la taille d'une case. La mise à zéro par `calloc` représente le goban vide. Le retour copie la dimension et le pointeur ; l'espace visé par ce pointeur reste alloué.

> [!PIEGE]
> Un tableau local `int m[d*d]` ne conviendrait pas, même si on l'initialisait correctement : sa durée de vie s'achèverait au retour.

### Q4
> [!INDICATION]
> Pour chaque direction, tester la coordonnée qui change. La dernière valeur autorisée est `g.d - 1`.

#### Solution

Les cinq compléments sont :

| Ligne | Instruction ou condition |
|---|---|
| 5 | `int k = 0;` |
| 6 | `i > 0` |
| 7 | `i < g.d - 1` |
| 8 | `j > 0` |
| 9 | `j < g.d - 1` |

`k` est à la fois le nombre de voisins trouvés et l'indice de la prochaine case à écrire. Par exemple, à partir de `(0,0)` sur un plateau standard, les tests n'acceptent que le bas et la droite. Il n'est pas nécessaire d'initialiser les cases de `v.t` d'indice supérieur ou égal à `v.nb` : elles ne doivent pas être lues.

### Q5
> [!INDICATION]
> Reconnaître un parcours de composante connexe dans un graphe de degré borné.

> [!INDICATION]
> Le résultat initialement vide peut mémoriser les découvertes. À quel moment marquer une pierre pour qu'un aller-retour entre deux voisines ne boucle pas ?

#### Solution

On fait un parcours en profondeur depuis `p`. La spécification de `copie_cc` est de poursuivre la copie depuis `u` si cette position contient une pierre de couleur `c` encore absente de `r`, en traitant ensuite chacun de ses voisins. Avant le premier appel, `r` est vide.

```c
static void copie_cc(goban g, goban r, position u, int c) {
    if (lire(g, u) != c || lire(r, u) != 0) return;
    ecrire(r, u, c);
    voisins v = pos_voisins(g, u);
    for (int k = 0; k < v.nb; ++k)
        copie_cc(g, r, v.t[k], c);
}

goban groupe(goban g, position p) {
    int c = lire(g, p);
    assert(c == 1 || c == 2);
    goban r = initialisation(g.d);
    copie_cc(g, r, p, c);
    return r;
}
```

Le chemin des appels depuis `p` garantit que toute pierre copiée appartient au bon groupe. Pour l'inclusion inverse, supposons qu'une pierre du groupe manque à la fin. Sur un chemin de `p` à cette pierre, il y aurait une première pierre manquante juste après une pierre copiée. Mais tous les voisins de cette dernière ont été examinés : contradiction.

Si le groupe compte $s$ pierres, on développe $s$ sommets, d'où au plus $4s$ appels issus de ces sommets. La visite proprement dite est en $\Theta(s)$. Il faut en plus produire un goban vide de $d^2$ entiers : **$\Theta(d^2)$ au total**, avec une pile pouvant atteindre $O(s)$.

> [!METHODE]
> Pour annoncer la complexité d'une fonction de parcours, distinguer son initialisation, l'exploration et la taille du résultat imposée par la signature.

### Q6
> [!INDICATION]
> Chercher exactement ce que dénombre l'incrément de la ligne 12. Comparer ce nombre au cardinal d'un ensemble de positions.

> [!INDICATION]
> Varier le nombre de pierres du groupe susceptibles de « voir » une même case libre.

#### Solution

Voici quatre appels indépendants. On écrit les trois lignes de chaque goban avec `/` comme séparateur, `X` pour Noir et `O` pour Blanc.

| Plateau | Pierre de départ | Résultat attendu | Résultat de la tentative |
|---|---|---:|---:|
| `.../.X./...` | `(1,1)` | 4 | 4 |
| `XXO/.../...` | `(0,0)` | 2 | 2 |
| `XX./X../...` | `(0,0)` | 3 | 4 |
| `XXX/X.X/XXX` | `(0,0)` | 1 | 4 |

Au premier test, les quatre voisins sont des libertés différentes. Au deuxième, le groupe a deux pierres au bord ; il n'a que les deux libertés juste en dessous de lui, ni le bord ni la pierre blanche ne comptent.

Au troisième test, les libertés sont `(0,2)`, `(2,0)` et `(1,1)`. Cette dernière est comptée depuis `(0,1)` et depuis `(1,0)`. Au quatrième, le groupe est connecté tout autour du centre. Les quatre contacts avec ce centre correspondent à **une seule intersection**. Les deux derniers tests isolent ainsi la faute sans faire intervenir la règle de capture.

### Q7
> [!INDICATION]
> Au lieu de parcourir les pierres en demandant « quelles libertés touchent-elles ? », parcourir les cases libres en posant la question inverse.

#### Solution

Pour chaque case libre dans `g`, on cherche **s'il existe** un voisin occupé dans le goban réduit `r`. Il ne reste dans `r` que le groupe étudié. Le `break` implémente le quantificateur d'existence : après le premier témoin, les suivants ne changent pas le résultat.

```c
int liberte(goban g, position p) {
    goban r = groupe(g, p);
    int total = 0;
    for (int i = 0; i < g.d; ++i)
        for (int j = 0; j < g.d; ++j) {
            position u = pos(i, j);
            if (lire(g, u) != 0) continue;
            voisins v = pos_voisins(g, u);
            for (int k = 0; k < v.nb; ++k) {
                if (lire(r, v.t[k]) != 0) {
                    ++total;
                    break;
                }
            }
        }
    free(r.m);
    return total;
}
```

Le coût reste $\Theta(d^2)$ car il y a au plus quatre voisins par case. `free(r.m)` est indispensable : la variable locale `r` disparaît d'elle-même, mais pas le tableau qu'elle désigne.

> [!PIEGE]
> Tester si une case est libre **dans `r`** serait faux : toutes les pierres adverses et les autres groupes alliés ont disparu de cette copie.

### Q8
> [!INDICATION]
> La taille du plateau ne doit pas intervenir si le groupe à retirer est minuscule. Utiliser la modification exigée en sortie comme marque de visite.

#### Solution

On mémorise la couleur avant tout effacement. L'auxiliaire ne développe un sommet que s'il porte encore cette couleur.

```c
static void efface_cc(goban g, position u, int c) {
    if (lire(g, u) != c) return;
    ecrire(g, u, 0);
    voisins v = pos_voisins(g, u);
    for (int k = 0; k < v.nb; ++k)
        efface_cc(g, v.t[k], c);
}

void retire_groupe(goban g, position p) {
    int c = lire(g, p);
    assert(c == 1 || c == 2);
    efface_cc(g, p, c);
}
```

La première arrivée sur une pierre l'efface, mais on examine bien les quatre directions à partir de sa position. Un appel ultérieur sur la même case revient immédiatement. Il n'y a ni initialisation ni balayage du goban : le nombre d'opérations est encadré, à constantes près, par le nombre $s$ de pierres retirées. **Temps $\Theta(s)$**, pile $O(s)$.

### Q9
> [!INDICATION]
> Quelles composantes adverses peuvent avoir perdu une liberté à la pose ? Distinguer la position juste après la pose de la position après les captures.

#### Solution

`couleur` est le joueur au trait dans une partie en cours. Son adversaire a le code `3 - couleur`. On n'a pas besoin d'une liste de groupes préalablement identifiés.

```c
void joue(goban g, position p, int couleur) {
    assert(couleur == 1 || couleur == 2);
    assert(0 <= p.i && p.i < g.d && 0 <= p.j && p.j < g.d);
    assert(lire(g, p) == 0);
    ecrire(g, p, couleur);
    voisins v = pos_voisins(g, p);
    int autre = 3 - couleur;
    for (int k = 0; k < v.nb; ++k) {
        position u = v.t[k];
        if (lire(g, u) == autre && liberte(g, u) == 0)
            retire_groupe(g, u);
    }
    assert(liberte(g, p) > 0);
}
```

Une composante sans voisin de `p` n'a pas perdu de liberté en `p`. Deux groupes adverses distincts ne sont pas adjacents, sinon ils n'en formeraient qu'un : retirer le premier ne masque donc pas la capture du second. Si, au contraire, deux voisins appartenaient au même groupe capturé, le deuxième sera déjà vide lorsqu'on y reviendra.

Il y a au plus quatre tests adverses, puis un test du groupe allié. Chacun coûte $\Theta(d^2)$ avec Q7. Les effacements cumulés coûtent $O(d^2)$. **Temps total $\Theta(d^2)$ avec les vérifications.** Aucune assertion ne prétend détecter un retour à une configuration passée.

> [!PIEGE]
> Vérifier le suicide avant de retirer l'adversaire refuserait précisément certains coups de capture : une des cases que l'on va vider peut devenir la liberté de la pierre posée.

## Partie III — Prédiction et évaluation d'un prochain coup

On quitte la légalité d'un coup pour sa pertinence statistique. Les deux approches sont distinctes : la première compare des configurations entières ; la seconde compte des occurrences de motifs autour de la position envisagée.

### Q10
> [!INDICATION]
> Une observation de la base correspond à un coup. Pour la largeur, commencer par un modèle sans captures, puis en annoncer les limites.

#### Solution

La profondeur moyenne observée, en coups individuels et non en paires noir-blanc, est
$$\frac{29{,}4\times10^6}{160\,000}=183{,}75.$$
Prenons donc une partie type de 184 coups. Avant le coup numéro $t+1$, notre modèle a $361-t$ cases vides. Pour $t$ allant de 0 à 183, la moyenne de cette progression arithmétique vaut
$$\frac{361+(361-183)}{2}=269{,}5.$$
**La largeur est de l'ordre de quelques centaines, environ 270 dans ce modèle.** Les captures augmentent le nombre de cases vides ; les suicides et les répétitions interdites font que « vide » ne signifie pas toujours « jouable ». On ne peut reconstituer la largeur empirique exacte avec les deux totaux fournis.

Même comme simple illustration, une largeur constante de 270 élevée à la puissance 184 donne de l'ordre de $10^{447}$ feuilles. Min-max définit bien un principe de décision, mais **son exploration exhaustive ne constitue pas une stratégie de calcul réaliste**.

### III.A — K plus proches voisins

### Q11
> [!INDICATION]
> Un tri complet fait trop de travail. Chercher un tri dont on pourrait arrêter l'exécution dès que les premières cases sont définitives.

> [!INDICATION]
> Pour l'invariant, préciser à la fois ce qui est fixé dans le préfixe et ce qu'il reste dans le suffixe.

#### Solution

Le tri par sélection convient : un retournement d'ordre dans le suffixe n'a aucune importance tant que l'on n'en perd aucune occurrence. On sélectionne successivement $k$ minima.

```c
double* k_plus_petits(double* distances, int n, int k) {
    assert(0 <= k && k <= n);
    if (k == 0) return NULL;
    double* r = malloc((size_t)k * sizeof *r);
    if (r == NULL) abort();
    for (int i = 0; i < k; ++i) {
        int b = i;
        for (int j = i + 1; j < n; ++j)
            if (distances[j] < distances[b]) b = j;
        double x = distances[b];
        distances[b] = distances[i];
        distances[i] = x;
        r[i] = x;
    }
    return r;
}
```

**Initialisation.** Avant le passage d'indice 0, les préfixes de `distances` et de `r` de longueur zéro sont bien les préfixes recherchés et le suffixe contient toutes les données.

**Conservation.** Supposons les `i` plus petites occurrences déjà inscrites dans les deux préfixes, en ordre croissant. Le minimum des occurrences restantes est `distances[b]` après la boucle intérieure. L'échange le met au rang `i` sans modifier le multiensemble total. L'affectation dans `r` prolonge le bon préfixe d'une case.

**Sortie.** Les boucles portent sur des intervalles finis. Quand `i` atteint `k`, les `k` occurrences demandées sont dans `r`, même si certaines valeurs sont égales. Il y a $n-i-1$ comparaisons au passage `i`, donc au plus $nk$ comparaisons et un coût total **$O(nk)$** pour $k>0$. Le résultat est un tableau distinct dont l'appelant a la charge.

### Q12
> [!INDICATION]
> Si l'on conserve déjà les meilleurs candidats, lequel faut-il pouvoir éliminer vite à l'arrivée d'une nouvelle valeur ?

#### Solution

On garde les $k$ plus petites valeurs vues dans une **file de priorité à maximum**. La plus grande d'entre elles est le seuil d'admission. Si la valeur lue est au moins égale au seuil, le multiensemble des $k$ plus petites ne change pas. Si elle est plus petite, on remplace le seuil par cette valeur.

Un tas binaire à maximum est un arbre binaire complet rangé dans un tableau, dans lequel chaque parent est supérieur ou égal à ses enfants. Le seuil est à la racine : accès constant. Après remplacement, une descente sur la hauteur du tas coûte $O(\log k)$ pour $k\geq2$. En comptant aussi les lectures et l'initialisation, on obtient **$O(n\log(k+1))$**, avec $O(k)$ stockage. Pour $k=1$ cela redonne le parcours linéaire ordinaire.

> [!PIEGE]
> Un tas **à minimum** de seulement $k$ éléments donnerait accès au meilleur élément gardé, alors que c'est le pire de ceux que l'on garde qu'il faut remplacer.

### Q13
> [!INDICATION]
> Imaginer deux entrées différentes qui feraient suivre exactement la même branche à l'algorithme. Quels rangs échanger pour que toutes les comparaisons avec des tiers restent inchangées ?

#### Solution

Notons $i$ et $j$ les indices des deux plus petits éléments distincts. Si leur comparaison mutuelle n'a pas lieu, échangeons seulement les deux valeurs. Une comparaison ne les concernant pas ne peut changer de résultat. Une comparaison concernant l'une et un tiers ne change pas non plus : le tiers est supérieur aux deux.

Même si le choix de la prochaine comparaison dépend de toutes les réponses précédentes, les réponses identiques entraînent, de proche en proche, les mêmes choix. La sortie serait identique pour les deux tableaux. Or le minimum de l'un se trouve à l'indice du deuxième minimum de l'autre. **Tout algorithme correct doit donc les comparer.**

> [!METHODE]
> Pour une borne de nécessité dans un modèle comparatif, il suffit parfois d'exhiber deux entrées indiscernables par le calcul supposé et dont les sorties requises diffèrent.

### Q14
> [!INDICATION]
> Un tournoi à élimination directe donne un minimum. Quelle information supplémentaire conserver sur le chemin du champion ?

#### Solution

On forme des paires d'indices voisins et, dans chaque paire, on garde l'indice de la plus petite distance. On recommence avec les gagnants, jusqu'au gagnant unique. À chaque match, on ajoute à la liste personnelle du gagnant l'indice du perdant de **ce match**, et non la liste des adversaires du perdant.

Il y a $n-1$ matchs : chaque match élimine un indice, et tous sauf un sont éliminés. Le champion est le minimum. Quant au deuxième plus petit élément, il a été éliminé mais ne pouvait perdre que contre le champion. On cherche donc le plus petit élément parmi les adversaires directs du champion. Comme $n$ est une puissance de deux, le champion a joué exactement $\log_2 n$ tours. Le second balayage utilise $\log_2 n-1$ comparaisons. Bilan :
$$\boxed{n+\log_2 n-2\ \text{comparaisons}}.$$
Pour $n=2$, l'unique comparaison a déjà livré les deux indices, ce que donne bien la formule.

### III.B — Hachage de Zobrist

### Q15
> [!INDICATION]
> Compter les points du losange par couronnes de distance constante. Une majoration autorise à ignorer les incompatibilités entre couleurs de bord.

#### Solution

En faisant le tour de la couronne de rayon $r\geq1$, on visite $4r$ positions différentes. En sommant les couronnes $1$ à $i$, on obtient $2i(i+1)$ positions : le centre ne figure pas dans ce compte. Chaque position reçoit un symbole dans un alphabet de quatre symboles, d'où
$$\#\{\text{motifs de zoom }i\}\leq 4^{2i(i+1)}.$$

À zoom 1, il y a seulement quatre voisins, donc au plus $4^4=256$ motifs. Il y en a même moins de réalisables : par exemple, au coin d'un goban standard, les deux directions hors goban sont consécutives autour du centre, non opposées. La base contient des millions de coups et, pour chaque configuration étudiée, beaucoup de centres libres. Il est raisonnable **d'admettre** que chaque motif réalisable de zoom 1 est observé.

> [!PIEGE]
> Avoir plus d'observations que de motifs possibles garantit des répétitions, pas une couverture complète. La couverture de zoom 1 sert d'hypothèse en Q23.

### Q16
> [!INDICATION]
> Écrire les quatre coordonnées absolues dans l'ordre des colonnes de la table. Pour la mise à jour, une seule position relative est en cause.

> [!INDICATION]
> Que devient un terme d'un XOR si l'on applique à nouveau le XOR avec le même terme ?

#### Solution

Depuis `(7,6)`, la colonne `(0,+1)` correspond à `(7,7)` ; `(+1,0)` à `(8,6)` ; `(0,-1)` à `(7,5)` ; `(-1,0)` à `(6,6)`. Notons $c_E,c_S,c_O$ les trois premières couleurs, et $A_E,A_S,A_O$ les colonnes correspondantes. La quatrième couleur est vide avant la pose. Le hachage initial s'écrit
$$h=A_E(c_E)\oplus A_S(c_S)\oplus A_O(c_O)\oplus \mathtt{01111011}.$$

La figure 4 contient bien les octets, mais l'extraction de la figure 3 droite ne donne pas les trois couleurs nécessaires pour y choisir les lignes. En revanche la différence est calculable : le terme en `(-1,0)` passe de `01111011` à `00110100`. Les deux XOR demandés sont donc :

```text
h provisoire = h XOR 01111011
h nouveau    = h provisoire XOR 00110100
```

XOR est associatif, commutatif et chaque terme est son propre inverse. En combinant les deux octets, **`h nouveau = h XOR 01001111`**. Ce calcul correspond au changement annoncé d'une seule case du motif ; si une capture en modifiait d'autres, elles auraient aussi des termes à mettre à jour.

### Q17
> [!INDICATION]
> Même sur un goban vide, deux centres différents n'ont pas nécessairement le même motif. Utiliser la fonction de hachage fournie et séparer les deux allocations.

#### Solution

On crée un goban vide transitoire et un tableau d'entiers sur 64 bits, qui, lui, doit être rendu à l'appelant. On utilise la même linéarisation des coordonnées que dans la partie II.

```c
static size_t indice(goban g, position p) {
    return (size_t)p.i * g.d + p.j;
}

uint64_t* init_t_hash(int d, int zoom) {
    goban g = initialisation(d);
    uint64_t* h = malloc((size_t)d * d * sizeof *h);
    if (h == NULL) abort();
    for (int i = 0; i < d; ++i)
        for (int j = 0; j < d; ++j) {
            position p = pos(i, j);
            h[indice(g, p)] = hachage(p, g, zoom);
        }
    free(g.m);
    return h;
}
```

Au bord, certains symboles du motif valent 3 au lieu de 0. Même loin du bord, la clé d'un motif entièrement vide n'est pas en général nulle : c'est un XOR de termes associés aux cases vides.

### Q18
> [!INDICATION]
> Distinguer trois événements : « le centre est candidat », « le centre a été choisi » et « sa clé doit rester disponible au prochain tour noir ».

> [!INDICATION]
> Pour identifier la pierre posée, ne pas confondre n'importe quelle différence de couleur avec l'apparition d'une pierre noire.

#### Solution

Les compteurs `n` et `v` se rapportent au motif **avant** le coup noir. L'indice spatial sert à lire la clé ; c'est la clé réduite modulo `nt` qui localise le compteur.

```c
void maj_n(t_hachage table, uint64_t* tableau_hache,
           goban gN, position p) {
    if (lire(gN, p) == 0) {
        uint64_t cle = tableau_hache[indice(gN, p)];
        ++table.t[cle % table.nt].n;
    }
}

void maj_v(t_hachage table, uint64_t* tableau_hache,
           goban gN, goban gB, position p) {
    if (lire(gN, p) == 0 && lire(gB, p) == 1) {
        uint64_t cle = tableau_hache[indice(gN, p)];
        ++table.t[cle % table.nt].v;
    }
}

void maj_h(uint64_t* tableau_hache, goban gN, goban gNs,
           int zoom, position p) {
    size_t i = indice(gN, p);
    tableau_hache[i] = maj_hachage(p, gN, gNs, zoom, tableau_hache[i]);
}
```

Si trois centres libres portent le même motif, le compteur `n` augmente de trois. Le compteur `v` n'augmente que d'une unité si l'un d'eux est joué, et pas du tout sinon. Enfin une clé doit rester correcte même si son centre est occupé : ce centre pourrait être libéré par une capture, et le contenu d'un motif exclut de toute façon son centre.

### Q19
> [!INDICATION]
> Dessiner quatre maillons successifs : Noir, Blanc, Noir, Blanc. À quel moment le premier coup peut-il être compté ? À quel moment prépare-t-on la prochaine clé ?

#### Solution

Au début d'une itération on doit disposer du maillon noir et de ses clés. Le successeur blanc suffit pour compter les observations et le choix. S'il existe ensuite un maillon noir, on fait évoluer les clés jusqu'à lui.

```c
t_hachage lit_partie(partie* lp, int zoom, t_hachage table) {
    if (lp == NULL) return table;
    uint64_t* h = init_t_hash(lp->g.d, zoom);
    partie* n = lp;
    while (n != NULL && n->suivant != NULL) {
        partie* b = n->suivant;
        maj_coup(table, h, n->g, b->g, zoom);
        partie* ns = b->suivant;
        if (ns != NULL)
            maj_t_hache(h, n->g, ns->g, zoom);
        n = ns;
    }
    free(h);
    return table;
}
```

L'invariant est vrai à l'entrée car la première configuration est vide et le premier joueur est Noir. Q18 conserve l'invariant lorsqu'on saute deux maillons. Le dernier maillon sans successeur ne décrit pas de **transition sortante observée**. On ne remet jamais les compteurs de `table` à zéro : ils contiennent aussi les parties déjà lues.

> [!PIEGE]
> Exiger trois maillons disponibles dans la condition du `while` perd le dernier coup noir lorsque la liste finit juste après lui.

### Q20
> [!INDICATION]
> Une capture peut retirer beaucoup de pierres en un coup. Chercher une borne sur le total des retraits dans toute la partie, pas sur le pire coup.

#### Solution

Fixons un centre et un zoom. Une modification d'une case du motif coûte deux XOR, l'un pour annuler l'ancien symbole, l'autre pour introduire le nouveau. Hors du motif, la modification ne coûte aucun XOR pour cette clé.

Pendant $c$ coups, il y a $c$ poses. Pour compter les retraits, associons à chaque pierre retirée la pose qui l'a fait entrer sur le goban : le goban était vide au départ. Deux retraits distincts ne peuvent correspondre à la même pose, même si une même intersection est rejouée plusieurs fois. Il y a donc au plus $c$ retraits. Après calcul de la clé initiale, il suffit **d'au plus $4c$ XOR**. Sauter directement d'un tour noir au suivant n'oblige pas à faire davantage de changements que passer par les deux coups intermédiaires.

> [!METHODE]
> C'est un décompte amorti. La borne n'affirme pas « quatre XOR pour chaque coup », ni « quatre XOR pour tous les centres du plateau réunis ».

### Q21
> [!INDICATION]
> Un motif peut avoir été vu de nombreuses fois sans avoir jamais été choisi. Quel compteur témoigne de sa présence ?

#### Solution

```c
bool appartient(position p, goban g, t_hachage table, int zoom) {
    uint64_t cle = hachage(p, g, zoom);
    return table.t[cle % table.nt].n > 0;
}
```

Toutes les entrées ont commencé avec `n = 0`. Chaque observation a incrémenté `n`, d'où l'équivalence, en l'absence des collisions que l'énoncé demande d'ignorer. Ni `v > 0` ni `cle != 0` ne seraient des critères corrects.

### Q22
> [!INDICATION]
> Interpréter la qualité comme une fréquence conditionnelle : parmi les occasions rencontrées, quelle fraction a été suivie du choix ?

#### Solution

```c
float evalue_zoom(position p, goban g, t_hachage table, int zoom) {
    uint64_t cle = hachage(p, g, zoom);
    observation o = table.t[cle % table.nt];
    assert(o.n > 0);
    return (float)o.v / o.n;
}
```

Le texte qui définit la qualité avant Q21 fixe le sens de la division : **$v/n$**. Ainsi un motif choisi une fois sur quatre doit recevoir $0{,}25$. La conversion avant le `/` est nécessaire ; convertir le résultat d'une division de deux `int` donnerait ici zéro. La précondition `n > 0` sera assurée par le choix du zoom.

### Q23
> [!INDICATION]
> La présence dans les différentes tables n'est pas une collection arbitraire de booléens. Restreindre un grand motif observé à un rayon plus petit.

> [!INDICATION]
> Pour une recherche du dernier vrai, on peut maintenir deux bornes de sens opposés, dont l'une est une sentinelle jamais consultée.

#### Solution

Si une observation de la base coïncide avec le motif de zoom $m$, la **même observation**, au **même centre**, coïncide avec toutes ses restrictions. Cette propriété porte sur les motifs et non sur l'ordre numérique de leurs hachages. Parmi les zooms utilisables `1, ..., tt.nz-1`, les vrais précèdent donc les faux. Le premier zoom est vrai par hypothèse.

```c
float evaluation(position p, goban g, tt_hachage tt) {
    assert(tt.nz >= 2);
    int bon = 1;
    int mauvais = tt.nz;
    while (mauvais - bon > 1) {
        int m = bon + (mauvais - bon) / 2;
        if (appartient(p, g, tt.t[m], m)) bon = m;
        else mauvais = m;
    }
    return evalue_zoom(p, g, tt.t[bon], bon);
}
```

**Correction partielle.** `bon` est un indice présent. `mauvais` est soit un indice absent soit la borne fictive juste après le tableau. Initialement ces trois propriétés (ordre compris) sont acquises. Tant que la boucle s'exécute, `m` est strictement intérieur, donc valide. Le test de présence permet de remplacer la borne de même nature. Quand les bornes sont consécutives, aucun zoom plus grand que `bon` ne peut être présent.

**Terminaison et coût.** La longueur de l'intervalle est un entier strictement décroissant, et devient au plus la moitié de l'ancienne longueur, arrondie par excès. La recherche effectue **$O(\log n_z)$ tests** et une évaluation, sans espace de travail proportionnel à $n_z$. Le temps est logarithmique dans le modèle où la clé d'un zoom se consulte en temps constant. Si `hachage` reparcourt un losange de rayon $m$, une sonde entraîne en plus un coût en $\Theta(m^2)$ : il ne faut pas attribuer ce coût à la dichotomie, ni le passer sous silence dans une mesure en opérations élémentaires.

## Partie IV — Recherche arborescente de Monte-Carlo

Il y a deux arbres à distinguer : l'arbre théorique de toutes les parties et l'arbre **partiel** effectivement en mémoire. Une fois sorti du second à une feuille, on continue à jouer des coups, mais sans créer de nœuds pendant la simulation.

### Q24
> [!INDICATION]
> Le type somme `joueur` n'a que deux constructeurs. Un filtrage exhaustif suffit.

#### Solution

```ocaml
let js = function
  | Noir -> Blanc
  | Blanc -> Noir
```

Ainsi `js (js j)` rend le joueur initial. On utilisera `js j` après un coup et non au moment de le jouer.

### IV.A — Simulation de partie pour évaluer une configuration

### Q25
> [!INDICATION]
> La stratégie fournie indique elle-même quand s'arrêter. Quel plateau transmettre alors à `gagnant` ?

#### Solution

```ocaml
let rec sim_defaut g j =
  match strategie_defaut g j with
  | exception Pas_de_coup_valide -> gagnant g
  | p -> sim_defaut (joue g p j) (js j)
```

Si la stratégie propose `p`, on calcule le nouveau goban sans altérer `g` et on simule au trait adverse. Si elle lève l'exception, **c'est `g` qui est final**, et le joueur au trait n'est pas nécessairement le perdant : le verdict vient de `gagnant`. L'écriture `match ... with | exception ...` limite le traitement de cette exception à l'évaluation de `strategie_defaut g j`. La terminaison de la partie simulée est une hypothèse de la section.

### IV.B — Valeur d'action

### Q26
> [!INDICATION]
> Décomposer le constructeur de l'arbre. L'étiquette existe aussi quand la liste des enfants est vide.

#### Solution

```ocaml
let etiq (N (e, _)) = e
```

On renvoie l'enregistrement lui-même, pas une copie de ses champs. En particulier son verrou sera bien celui sur lequel se synchronisent les utilisateurs de ce nœud.

### Q27
> [!INDICATION]
> Lire les deux compteurs séparément, chacun sous verrou, suffirait-il pour obtenir une paire cohérente ?

> [!INDICATION]
> Une fois les entiers copiés dans des variables locales, le calcul flottant n'a plus besoin du mutex.

#### Solution

On isole la prise et la restitution du mutex dans `sous_verrou`. L'auxiliaire rend le résultat de la fonction exécutée dans la section critique ; s'il y a exceptionnellement une erreur il rend aussi le verrou avant de la propager.

```ocaml
let sous_verrou m f =
  Mutex.lock m;
  match f () with
  | x -> Mutex.unlock m; x
  | exception ex -> Mutex.unlock m; raise ex

let valeurActionNoir a =
  let e = etiq a in
  let n, v = sous_verrou e.t (fun () -> (e.n, e.v)) in
  if n = 0 then e.prior
  else
    let s = float_of_int n in
    float_of_int v /. s +. e.prior /. (1. +. s)
```

Si une remontée publie une nouvelle visite noire gagnante, elle doit modifier à la fois `n` et `v`. Notre lecture est entièrement avant ou entièrement après cette modification. `pos` et `prior` ne sont pas mutables. On applique la formule de l'énoncé : une fréquence de victoires **plus** un terme de priorité dont le poids diminue. Il ne s'agit pas d'une moyenne pondérée contrainte à rester inférieure à 1.

### Q28
> [!INDICATION]
> Remplacer, dans chacun des deux termes de la valeur d'action, la quantité favorable à Noir par son analogue favorable à Blanc.

#### Solution

Comme il n'y a pas de parties nulles, le nombre de victoires blanches est $n_a-v_a$. La prior blanche est le complément à 1 de la prior noire. On obtient
$$V_a^B=\begin{cases}
(n_a-v_a)/n_a+(1-\mathrm{prior}_a)/(1+n_a) & \text{si }n_a>0,\\
1-\mathrm{prior}_a & \text{si }n_a=0.
\end{cases}$$
L'implémentation supposée disponible doit prendre le même instantané protégé de `n` et `v` qu'en Q27.

> [!PIEGE]
> Ce n'est pas simplement $1-V_a^N$. Pour un nœud visité, dans la somme des deux valeurs d'action, les fréquences totalisent 1 mais les deux bonus totalisent encore $1/(1+n_a)$.

### Q29
> [!INDICATION]
> Résoudre la question sur la queue. Que faut-il renvoyer comme liste restante si c'est finalement la tête qui l'emporte ?

> [!INDICATION]
> L'expression « premier élément maximum » décide du sens de l'inégalité dans le cas d'une égalité.

#### Solution

L'auxiliaire garde le meilleur élément **et sa valeur**, pour éviter de réévaluer `f` sur le gagnant courant.

```ocaml
let popargmax l f =
  let rec aux = function
    | [] -> invalid_arg "popargmax"
    | [x] -> (x, f x, [])
    | x :: xs ->
        let y, fy, reste = aux xs in
        let fx = f x in
        if fx >= fy then (x, fx, xs)
        else (y, fy, x :: reste)
  in
  let y, _, reste = aux l in
  (y, reste)
```

Sur une liste d'un élément, il n'y a ni comparaison ni reste. Supposons le résultat correct pour `xs`. Si `fx >= fy`, l'élément `x` est maximal et précède tout autre maximiseur ; la liste à rendre est `xs` **entière**. Sinon le meilleur reste `y`, mais il faut replacer `x` en tête des éléments non choisis.

On évalue chaque élément une fois, sans comparer les éléments eux-mêmes : seule leur image par `f` doit être comparable. Cela évite en particulier de chercher ensuite à supprimer par égalité structurelle un nœud qui contient un mutex.

### IV.C — Descente et remontée dans l'arbre

### Q30
> [!INDICATION]
> Écrire sur le brouillon le couple de compteurs qui représenterait une défaite de Noir, puis une défaite de Blanc. Se rappeler à quelle couleur se rapporte toujours `v`.

> [!INDICATION]
> Séparer trois moments : réserver une branche sous le verrou du parent, jouer et simuler sans garder ce verrou, publier un résultat réel sous le verrou du nœud concerné.

#### Solution

Les cinq défaites sont imputées au joueur qui **choisit** le fils. Dans le fils sélectionné par Noir on ajoute `(5,0)` ; dans le fils sélectionné par Blanc, `(5,5)`. À la remontée il faudra soustraire exactement le couple installé par ce fil, non l'état virtuel de tous les fils.

```ocaml
let descente_remontee_arbre g j a =
  let rec visite g j (N (e, fils)) dn dv =
    let w =
      match fils with
      | [] -> sim_defaut g j
      | _ ->
          let score =
            if j = Noir then valeurActionNoir else valeurActionBlanc in
          let vvirt = if j = Blanc then 5 else 0 in
          let b = sous_verrou e.t (fun () ->
            let b, _ = popargmax fils score in
            let eb = etiq b in
            sous_verrou eb.t (fun () ->
              eb.n <- eb.n + 5;
              eb.v <- eb.v + vvirt);
            b)
          in
          let g' = joue g (etiq b).pos j in
          visite g' (js j) b 5 vvirt
    in
    sous_verrou e.t (fun () ->
      e.n <- e.n - dn + 1;
      e.v <- e.v - dv + (if w = Noir then 1 else 0));
    w
  in
  visite g j a 0 0
```

**Exclusion pendant la sélection.** Le mutex de `e` est détenu pendant `popargmax` et jusqu'après l'installation des défaites dans `b`. Un deuxième fil ne peut donc faire une nouvelle sélection depuis ce parent dans l'intervalle entre la première sélection et sa réservation. Les fonctions de score prennent brièvement le mutex du fils lu ; on ne les appelle pas sur le parent que l'on tient déjà.

**Exactitude de la remontée.** Les paramètres `dn,dv` décrivent ce que notre passage doit annuler au nœud courant. En une section critique on enlève cette contribution, on ajoute une vraie visite, et on ajoute une vraie victoire noire seulement si `w = Noir`. Ce code commun s'exécute aussi à la feuille et à la racine. La racine n'avait pas de réservation virtuelle : ses paramètres initiaux sont nuls. Aucune écriture ne remet un compteur à une ancienne valeur mémorisée avant la descente ; une telle restauration effacerait le travail concurrent.

> [!METHODE]
> Pour vérifier la comptabilité, imaginer que deux fils passent par le même nœud. Tant qu'ils sont actifs, les deux réservations doivent s'additionner. Au terme des deux remontées, il doit rester exactement deux visites réelles supplémentaires.

### IV.D — Expansion de l'arbre

### Q31
> [!INDICATION]
> Transformer chaque couple renvoyé par la fonction fournie en une feuille neuve. Où effectuer l'allocation du verrou ?

#### Solution

```ocaml
let expansion_feuille g j =
  List.map
    (fun (p, q) ->
       N ({n = 0; v = 0; prior = q; pos = p; t = Mutex.create ()}, []))
    (liste_coup_prior g j)
```

Un coup légal donne un enfant ; sa prior est déjà estimée du point de vue de Noir, y compris lorsque Blanc joue. Le fils n'a encore été ni visité ni étendu. `Mutex.create ()` se trouve **dans** la fonction appliquée à chaque coup : deux fils ne partagent donc pas artificiellement le même verrou. Si le plateau est terminal, la liste des coups est vide.

### Q32
> [!INDICATION]
> La règle de descente n'est pas celle de Q30. Distinguer le critère qui sert à étendre l'arbre de celui qui sert à orienter une simulation.

> [!INDICATION]
> Puisque la liste des enfants n'est pas mutable, reconstruire le chemin vers la nouvelle feuille, sans recréer les statistiques.

#### Solution

```ocaml
let rec expansion g j (N (e, fils)) =
  match fils with
  | [] -> N (e, expansion_feuille g j)
  | _ ->
      let b, _ = popargmax fils (fun x -> (etiq x).n) in
      let p = (etiq b).pos in
      let b' = expansion (joue g p j) (js j) b in
      let fils' = List.map
        (fun x -> if (etiq x).pos = p then b' else x) fils in
      N (e, fils')
```

Le critère est le **nombre brut de visites**, et non la valeur d'action. À chaque appel, `g` et `j` doivent correspondre à la racine du sous-arbre examiné, d'où l'appel à `joue` suivi du changement de joueur. Au retour il n'existe qu'un enfant pour la position `p` ; on le remplace, en conservant l'ordre et tous les autres enfants.

La phase n'a lieu qu'après l'attente des simulations : aucune lecture de `n` n'est alors en conflit. On conserve les anciennes étiquettes, leurs compteurs et leurs verrous. Une expansion à partir d'une feuille finale est sans effet sur la forme de l'arbre.

### IV.E — Algorithme complet

### Q33
> [!INDICATION]
> Chaque identifiant de la liste doit faire l'objet d'une action dont on n'utilise pas de valeur de retour.

#### Solution

```ocaml
let attendre ts = List.iter Thread.join ts
```

Attendre les fils un par un est correct : pendant l'attente du premier, les autres fils **déjà créés** peuvent progresser. Un `join` sur un fil déjà terminé ne demande pas de relancer ce fil.

### Q34
> [!INDICATION]
> Une boucle « créer puis attendre immédiatement » ferait le travail en série. Construire d'abord une collection des identifiants.

#### Solution

```ocaml
let etape_complete nt g j a =
  if nt < 0 then invalid_arg "nt";
  let rec lancer k acc =
    if k = 0 then acc
    else
      let t = Thread.create
        (fun () -> ignore (descente_remontee_arbre g j a)) () in
      lancer (k - 1) (t :: acc)
  in
  let fils_execution = lancer nt [] in
  attendre fils_execution;
  expansion g j a
```

Les simulations partent du même arbre pour y accumuler des statistiques communes. L'objet `g` peut aussi être donné à tous puisque `joue` dans la partie OCaml n'altère pas le goban d'entrée. La valeur `joueur` calculée par chaque fil n'a pas à être récupérée par le parent : elle a déjà servi aux mises à jour sur le chemin de remontée.

La dernière ligne rend **l'arbre étendu**, pas l'arbre passé en argument. C'est ce retour qu'il faudra réinjecter dans l'étape suivante.

### Q35
> [!INDICATION]
> Terminaison séquentielle de chaque calcul et absence de cycle d'attente sont deux démonstrations différentes.

> [!INDICATION]
> Dans Q30, à quel niveau de l'arbre peut se trouver un verrou demandé alors qu'un autre est détenu ?

#### Solution

L'arbre partiel initial de l'étape est fini et ne change pas de forme pendant les descentes. Chaque appel récursif descend d'une arête ; sa hauteur disponible diminue donc strictement. À la feuille, la simulation atteint par hypothèse une configuration finale. Les listes parcourues par `popargmax` sont finies. Si l'on met à part les attentes, le travail de chaque fil est ainsi fini.

Pour les attentes, considérons un fil qui détient un verrou et bloque sur un autre. La seule possibilité dans notre code est qu'il détienne un **parent** et demande un **enfant**, soit pour lire ses statistiques, soit pour y installer la réservation virtuelle. Les nœuds ont des mutex distincts. Une chaîne de tels blocages suit donc des profondeurs **strictement croissantes**. Elle ne peut revenir à son point de départ. À la remontée, aucune prise de mutex ne se fait en conservant celui du descendant. Il n'y a pas non plus de `join` sous verrou.

Sous l'hypothèse usuelle qu'un fil exécutable progresse, l'absence de cycle, le nombre fini de fils et le nombre fini d'opérations à effectuer permettent à tous les fils de terminer. L'attente du parent prend alors fin. L'expansion ne suit qu'un chemin de l'arbre fini et le prolonge d'un nombre fini de feuilles. **L'étape complète termine.**

> [!PIEGE]
> « Il y a un mutex par nœud » explique la protection locale, pas l'absence d'interblocage. C'est l'ordre d'acquisition des mutex qui exclut ici le cycle.

### Q36
> [!INDICATION]
> Après chaque étape, récupérer le nouvel arbre. En fin de calcul, lire la signature pour décider de l'ordre des deux composantes du résultat.

#### Solution

```ocaml
let recherche_arborescente ns nt g j a =
  if ns < 0 then invalid_arg "ns";
  let rec repeter k courant =
    if k = 0 then courant
    else
      let suivant = etape_complete nt g j courant in
      repeter (k - 1) suivant
  in
  let N (_, fils) = repeter ns a in
  match fils with
  | [] -> raise Pas_de_coup_valide
  | _ ->
      let b, _ = popargmax fils (fun x -> (etiq x).n) in
      (b, (etiq b).pos)
```

L'étape recommence toujours au **même goban de départ**, mais sur un arbre de plus en plus développé. À l'issue des étapes, toutes les pertes virtuelles ont été défalquées ; on peut comparer les nombres de visites réelles. Le fils choisi est déjà l'arbre convenable pour la position après le coup. Si l'on autorise `ns = 0`, il faut une racine déjà étendue pour pouvoir choisir un fils à un plateau jouable. Sur un plateau terminal, il n'y a pas de tel choix.

## Partie V — Complexité du problème de la stratégie gagnante au go

Il s'agit maintenant de changer de problème, et non de perfectionner la recherche de Monte-Carlo. La difficulté est d'encoder dans les **stratégies** des deux joueurs les quantificateurs d'une formule. Les justifications locales qui dépendent d'une pierre absente du texte sont distinguées des justifications logiques sur les ports des gadgets.

### Q37
> [!INDICATION]
> Distinguer une propriété de vérification des instances positives et une comparaison de difficulté entre problèmes. Faire attention au sens de la réduction.

#### Solution

Un langage $L$ est dans **NP** s'il existe un polynôme et un vérificateur déterministe polynomial tels que $x$ appartient à $L$ si et seulement s'il existe pour $x$ un certificat de longueur bornée par ce polynôme que le vérificateur accepte. Il n'est pas demandé de trouver ce certificat en temps polynomial.

Pour des problèmes de décision $A,B$, une réduction polynomiale de $A$ à $B$ calcule en temps polynomial une instance $f(x)$ telle que $x$ soit positive pour $A$ exactement quand $f(x)$ est positive pour $B$. Un problème est **NP-dur** si tous les problèmes de NP se réduisent ainsi à lui. Il est **NP-complet** s'il est en outre dans NP. Un exemple, autre que les deux problèmes exclus par la question, est **CLIQUE** : étant donnés un graphe et un entier $k$, existe-t-il $k$ sommets deux à deux adjacents ?

> [!METHODE]
> Pour établir la dureté d'un nouveau problème, transformer des instances d'un problème déjà dur **en** instances du nouveau problème. Un algorithme pour ce dernier servirait alors à résoudre le premier.

### Q38
> [!INDICATION]
> Étudier le premier coup que Noir devrait effectuer à l'intérieur de l'un des yeux. Viderait-il des pierres blanches avant le contrôle du suicide ?

#### Solution

Les yeux sont deux cases vides distinctes fermées chacune par le même groupe blanc. Supposons que Noir joue dans la première alors que la seconde subsiste. Il ne supprime pas la dernière liberté du groupe blanc : la seconde case reste libre et adjacente à ce groupe. Aucune des pierres qui entourent la pierre noire ne disparaît donc par capture. La pierre noire est entourée de Blanc et sans liberté ; son coup est interdit. L'argument est symétrique pour l'autre œil.

Si Blanc rattache la réserve à ce groupe et ne comble pas lui-même ses yeux, Noir ne peut commencer à les détruire. C'est pourquoi **la connexion protège toute la réserve**, pas seulement les pierres placées autour des yeux.

> [!PIEGE]
> Deux libertés quelconques ne donnent pas deux yeux. Dans un couloir ouvert, Noir peut souvent occuper une liberté légalement tout en laissant provisoirement l'autre.

### Q39
> [!INDICATION]
> Sur le dessin original, donner à chaque nœud de l'arbre trois étiquettes : joueur au trait, groupe de la réserve, ensemble de ses libertés. Refaire le calcul après les captures éventuelles.

> [!INDICATION]
> Pour prouver qu'une réponse est forcée, traiter aussi les coups ailleurs : laisser une dernière liberté sans défense peut être décisif même si le coup joué ailleurs est légal.

#### Solution

La donnée textuelle est celle d'une bifurcation d'entrée haute à deux sorties, **choisies par Blanc**. L'arbre, réduit aux choix de trajet, est :

```text
Blanc à l'entrée haute
  choisit la continuation gauche
    Noir poursuit ; Blanc prolonge la réserve vers le tuyau gauche
  choisit la continuation droite
    Noir poursuit ; Blanc prolonge la réserve vers le tuyau droit
```

Pour retrouver les séquences chiffrées, on part des libertés initiales et on barre, après chaque coup, la liberté consommée. On **ajoute** les libertés apportées par une jonction à un nouveau tronçon : il ne suffit pas de diminuer le nombre d'une unité à chaque pose. À chaque branche blanche non retenue, on cherche la capture noire sur la dernière liberté. À chaque branche noire non retenue, on cherche la réplique qui assure la survie de la réserve, directement ou au coup blanc suivant quelles que soient les réponses. Un arbre de vérification doit donner ces répliques, et non simplement déclarer les autres branches « mauvaises ».

Les seules inscriptions `1, 2, 3, 4, 5, 6` de l'extrait ne donnent ni les couleurs ni les voisinages occupés. On ne peut donc compléter honnêtement les deux lignes ci-dessus par des suites numérotées, ni certifier la borne locale de deux coups. Le texte fournit le **comportement visé**, différent de sa preuve sur le plateau.

### Q40
> [!INDICATION]
> Il faut changer le joueur qui contrôle la bifurcation sans changer le joueur au trait à l'entrée. Que peut faire un coup d'entrée obligatoire ?

#### Solution

On veut que la position à deux directions se présente **juste après** un coup blanc obligé, et non pas juste avant que Blanc choisisse. Une modification de principe consiste à couper la jonction d'arrivée par une case libre obligatoire. Tant qu'elle n'est pas jouée, elle est la seule liberté de la réserve. Une fois occupée par Blanc, elle met la réserve au contact de deux libertés, l'une au départ du tuyau gauche et l'autre au départ du tuyau droit.

Noir ferme la liberté de droite s'il veut que Blanc continue à gauche, ou inversement. Après cette fermeture, Blanc doit suivre l'unique continuation, sous peine que Noir prenne la dernière liberté. Si Noir laisse les deux options, il ne peut imposer une direction supplémentaire à Blanc. Il faut garder les menaces de poursuite du montage pour qu'un coup à distance ne soit pas plus profitable que le jeu local. Ce dispositif explique **le décalage du choix** ; désigner les pierres précises à enlever ou à ajouter et vérifier toutes les déviations nécessiterait le dessin 7(a).

### Q41
> [!INDICATION]
> Pour analyser un gadget non étiqueté, ne pas deviner son opération d'après sa forme extérieure. Refaire l'expérience en changeant de port d'entrée.

#### Solution

On doit établir une table « entrée empruntée, sortie imposée, autre section éventuellement reliée ». La partie suivante a besoin d'une **reprise dirigée du parcours commun** : quand le trajet de la valeur vraie ou celui de la valeur fausse a été emprunté, la propagation doit pouvoir continuer vers la variable suivante **sans valider après coup la branche opposée**. C'est la fonction d'une confluence avec des entrées isolées en amont.

Sur 7(b), la justification locale consisterait à déterminer si Blanc doit jouer en 1 ou en 2 suivant le sens d'arrivée, à vérifier ce que Noir peut fermer et à exclure un retour qui relierait l'autre section. Dans la source disponible, on ne voit pas les tuyaux du gadget, même si les chiffres 1 et 2 sont imprimés. Le besoin du circuit suivant est identifiable ; la disposition, le sens exact des ports de 7(b) et la preuve par les libertés ne le sont pas.

### Q42
> [!INDICATION]
> Comparer deux positions qui peuvent être localement de même couleur mais dans lesquelles les groupes blancs ne sont pas les mêmes.

> [!INDICATION]
> Une lecture de bit n'est utile ici que si elle tranche la partie : déterminer ce qu'il faut prouver dans chacun des deux états.

#### Solution

La section supérieure sert de mémoire. Elle peut contenir des pierres blanches dans les deux cas ; la question décisive est : *ces pierres font-elles déjà partie du groupe qui contient la réserve ?* En arrivant par le bas, le test utilisé ensuite pour un littéral doit réaliser ceci :

| État antérieur du tuyau transversal | Résultat au port de test |
|---|---|
| Relié à la réserve | Blanc assure la survie de la réserve et gagne |
| Non relié à la réserve | Noir force la perte de la réserve et gagne |

Pour prouver la première ligne, on joue l'entrée en conservant l'identité de la composante déjà reliée, et on cherche le coup de sauvegarde qui ne laisse plus à Noir de capture possible. Pour prouver la seconde, on repart du **même dessin local**, mais avec des composantes jusque-là distinctes. Il faut montrer que les réponses noires enlèvent la dernière liberté avant toute fuite vers une autre clause. Un simple énoncé « Blanc touche des pierres blanches » ne prouve aucune des deux lignes.

Les repères extraits de 7(c) ne montrent pas les groupes qui bordent ces libertés ; la preuve tactique numérotée n'est donc pas accessible. La table est le contrat de lecture du témoin, qui permet en revanche de raisonner sur l'ensemble de la réduction.

### Q43
> [!INDICATION]
> Un témoin ne doit pas pouvoir devenir vrai de deux manières : lors du choix à l'entrée et par retour depuis la sortie.

#### Solution

Au branchement marqué `B` de l'étage $i$, c'est Blanc qui choisit le bras. Le rôle de Noir n'est pas de choisir la valeur à sa place, mais de **faire respecter l'exclusivité**. Il répond par la poursuite imposée dans le bras choisi. Blanc ne dispose pas d'un tour libre pour aller connecter un autre tronçon alors que sa réserve est en danger ; le raccord de retour sur le trajet commun ne donne pas de second accès au bras abandonné.

Au premier étage, la défense laisse donc au plus un témoin actif. Si cette propriété vaut pour les étages traversés, la même défense au suivant ne modifie pas les connexions passées et ne laisse à nouveau activer qu'un témoin. Par récurrence, les sections reliées sont **compatibles avec une affectation des variables**. Cette vérification est au niveau du fonctionnement des branchements et raccords de la figure 8.

### Q44
> [!INDICATION]
> Cette fois, fixer la valuation avant de commencer le parcours, puis se donner une consigne locale pour chaque étage.

#### Solution

Fixons une valuation $\nu$. Lorsque Blanc arrive à la bifurcation $i$, il emprunte la section $v_i$ si $\nu(v_i)$ est vraie ; sinon il emprunte la section $\neg v_i$. La légende de la figure 8 identifie ces sections comme le tuyau supérieur et le tuyau inférieur. Dans les deux cas le chemin se poursuit au niveau suivant.

L'invariant est : à l'entrée de l'étage $i+1$, pour chacune des $i$ premières variables la section prescrite a été reliée. Il est vide au départ ; la consigne de choix le prolonge d'une variable. Il est donc vrai à la fin du parcours si la poursuite continue normalement. Si Noir s'écarte en permettant de sauver immédiatement la réserve, il n'empêche pas la stratégie de victoire de Blanc. **Il n'est pas nécessaire que Noir consente à une valeur particulière.**

> [!METHODE]
> Q43 et Q44 ne sont pas redondantes : « on ne peut pas tricher en activant les deux signes » ne prouve pas « chaque valuation est réalisable », ni réciproquement.

### Q45
> [!INDICATION]
> Distinguer deux décisions : désigner une clause, puis chercher un témoin dans cette clause. Une sortie vers une clause intérieure ne doit pas dépendre du littéral choisi par Blanc.

> [!INDICATION]
> Si un dessin de dérivation traverse un tuyau, ce croisement a besoin d'une réalisation. On peut utiliser un test sur un tronçon d'entrée pour vérifier une annonce sur le trajet emprunté.

#### Solution

Pour une clause extérieure $C$, ajouter un branchement `N` qui offre « rester sur la vérification de $C$ » ou « descendre dans une région intérieure ». Si plusieurs régions sont accessibles, enchaîner des `N` pour en laisser le choix à Noir. Sur la première route, garder l'arbre de deux branchements `B` par lequel Blanc atteint l'un quelconque des trois littéraux de $C$. Sur l'autre route, atteindre le sélecteur de clauses de la région demandée. Ce sélecteur doit être accessible **même si** Blanc aurait choisi un littéral éloigné de cette région dans $C$.

Il reste une difficulté géométrique : l'arbre des littéraux formait justement une barrière dans la figure 9. Voici un remplacement explicite possible, en utilisant les gadgets fonctionnels précédents, qui évite de supposer que deux tuyaux se croisent librement. On le place là où la dérivation intérieure doit traverser la vérification extérieure. Ces deux trajets sont **exclusifs pendant une partie**, puisqu'on choisit soit $C$, soit une clause en son intérieur.

1. Donner les numéros 1 et 2 aux routes qui se croiseraient. Mettre une section témoin sur chaque entrée, avant leur confluence. La réserve marque l'entrée qu'elle emprunte, non l'autre. Faire converger les deux entrées vers un choix `N` des deux sorties.
2. À chacune des sorties, intercaler un choix `B` : **continuer**, ou **contester** en testant la section d'entrée de l'autre route. Par exemple, à la sortie 2, le fil de contestation rejoint le test de l'entrée 1.
3. Si la réserve est entrée par 1 et que Noir prend la sortie 2, Blanc peut tester 1 : cette entrée est marquée, donc il gagne. Si Noir prend la sortie 1, la contestation testerait 2, qui est non marquée : contester ferait perdre Blanc. Le même raisonnement, en échangeant 1 et 2, traite l'autre trajet. Ainsi Noir peut conserver la route et ne peut la changer au détriment de Blanc.

Pour vérifier la **planarité** de ce petit montage, disposer ses ports dans l'ordre circulaire entrée 1, sortie 2, sortie 1, entrée 2. Les deux entrées se rejoignent d'un côté du disque et les sorties se séparent de l'autre côté. Le test depuis la sortie 2 vers l'entrée 1 passe au bord du disque ; celui depuis la sortie 1 vers l'entrée 2 passe au bord opposé. Aucun de ces fils ne traverse la jonction centrale. On utilise des copies fraîches du montage, dont les témoins sont initialement non reliés.

On obtient donc une dérivation effective, pas une superposition de traits. **Le choix noir de la clause précède et ne restreint pas le choix blanc du littéral dans la clause retenue.** Cette construction est une proposition au niveau des ports ; elle ne prétend pas reproduire des pierres invisibles de la figure 9.

### Q46
> [!INDICATION]
> Traduire successivement « il existe une valuation », « pour toute clause » et « il existe un littéral vrai ». Qui doit contrôler chaque choix ?

> [!INDICATION]
> Une réduction complète nécessite une construction de taille polynomiale et deux stratégies, une pour chaque sens de l'équivalence.

#### Solution

**Construction.** L'entrée fournit la formule et sa représentation rectiligne planaire. Installer sur la ligne des variables la chaîne de Q43–Q44, précédée de la réserve au trait blanc. Les deux tronçons pour une variable portent les tests des occurrences positives et négatives respectivement. Les clauses positives et négatives sont câblées du côté de leurs littéraux dans le dessin. Il n'est pas nécessaire de rechercher un plongement planaire.

Après le dernier choix de variable, une distribution de branchements noirs donne accès aux entrées des clauses. Pour une clause enserrant d'autres clauses, utiliser les dérivations de Q45 : Noir décide de tester cette clause ou de poursuivre dans un intervalle intérieur. Par descente dans les intervalles emboîtés, chaque clause peut être désignée. Une fois dans la vérification propre d'une clause, Blanc choisit par des branchements binaires l'une de ses trois occurrences et arrive par le port de lecture de son test. La réserve est dimensionnée comme dans l'hypothèse du sujet pour que sa sauvegarde ou sa perte détermine le score.

**Taille.** Le nombre de sélecteurs est linéaire dans le nombre de variables, de clauses et de leurs occurrences, avant les aménagements de routage. Il suffit de garder les ordres des abscisses et des ordonnées du dessin : on peut les comprimer par rang puis ouvrir des couloirs assez larges pour les gadgets. Cette précaution évite de recopier une distance éventuellement très grande codée par seulement quelques chiffres. Un routage par régions, avec des voies supplémentaires en nombre polynomial, donne un nombre polynomial de segments de longueur polynomiale. Même si des dérivations coupent plusieurs branches de vérification, il y a au plus polynomialement de rencontres de segments ; chacune utilise un remplacement de taille constante. Le nombre de points disputés hors réserve est polynomial. Rendre la réserve décisive comme prévu ne demande donc pas un nombre exponentiel de pierres. On peut écrire toutes les cases du goban de sortie en temps polynomial.

**Correction, sens direct.** Si une valuation satisfait la formule, Blanc la réalise avec les choix de variables. Chaque clause contient à présent un littéral dont le témoin est relié. Noir peut choisir la clause qu'il veut, mais Blanc peut toujours atteindre ce littéral. Le test réussit et la réserve est sauvée. Les déviations noires qui livreraient la réserve à des yeux ou feraient une annonce de trajet réfutable ne donnent pas une défense.

**Correction, réciproque.** Si la formule est insatisfiable, Noir suit la défense qui n'autorise pas simultanément les deux signes d'une variable. Après la phase de choix, il connaît tous les témoins reliés. Ils prescrivent une valuation cohérente, éventuellement partielle, qu'il peut compléter. Puisqu'il n'existe pas de modèle, une clause est fausse dans cette complétion. Aucun des témoins de ses littéraux ne peut avoir été relié, car un littéral ainsi marqué est vrai dans la complétion. Noir désigne cette clause, y compris si elle est intérieure. Quel que soit le littéral que Blanc teste, le test échoue et la réserve est capturée. Le choix de la clause peut dépendre de ce que vient de faire Blanc : c'est ce que permet une **stratégie**, par opposition à une suite de coups fixée avant la partie.

L'instance construite admet donc une stratégie gagnante blanche **si et seulement si** la formule est satisfiable. La transformation est polynomiale depuis un problème NP-dur : **le go généralisé est NP-dur**.

> [!PIEGE]
> La valuation est un certificat pour l'instance de satisfiabilité. On n'a pas prouvé qu'une stratégie de go pour un plateau arbitraire dispose, elle aussi, d'un certificat polynomial ; conclure « NP-complet » dépasserait la preuve.

## Bilan

Trois réflexes permettent de réutiliser ce sujet :

- **Identifier ce qui est compté.** Q6 compte par erreur des contacts ; Q20 compte des poses et des retraits sur toute une partie ; Q23 compte des sondes et non nécessairement des opérations élémentaires. Un bon choix d'unité évite trois raisonnements faux.
- **Choisir un invariant adapté au code.** Préfixe définitif pour la sélection, borne vraie et borne fausse pour la dichotomie, contribution virtuelle propre à chaque fil pour la remontée. Pour les mutex, compléter l'invariant par un ordre d'acquisition.
- **Distinguer interface et preuve.** Pour les gadgets de go, savoir que la sortie doit avoir telle signification permet de câbler la réduction ; vérifier que des pierres réalisent effectivement cette interface demande une analyse locale des libertés. Pour une réduction de jeux, vérifier enfin qui choisit, à quel moment, et ce qui arrive si l'adversaire refuse la continuation normale.
