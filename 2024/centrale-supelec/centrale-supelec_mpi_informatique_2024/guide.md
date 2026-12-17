# Centrale-Supélec MPI — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/86a681c2d62ccc9fb0f8c2cb2ef172841c228383#diff-e5aa8ddb71e1070a1b8d8549438c815c4e3670d428867e71756938bbde9eded7) |

## Présentation du sujet

En 4 heures, calculatrice autorisée, on aborde trois questions différentes : *un coup est-il légal ?*, *semble-t-il bon ?*, *peut-on garantir la victoire ?* Un programme répondant à la première ne répond pas aux deux autres. Les 46 questions sont organisées en cinq parties :

- **I, Q1–Q2 :** composantes connexes, libertés et partage du score.
- **II, Q3–Q9 :** moteur en C. La difficulté est moins la syntaxe que le choix de l'état à marquer : une pierre visitée, une liberté déjà comptée ou une pierre retirée.
- **III, Q10–Q23 :** données de parties. On passe de la sélection des plus petites distances au hachage de motifs locaux. Trois unités de coût apparaissent : comparaisons, XOR, consultations d'une table.
- **IV, Q24–Q36 :** recherche arborescente en OCaml. La structure de l'arbre est immuable pendant les simulations, mais ses statistiques sont partagées. Q30 et Q35 se traitent ensemble.
- **V, Q37–Q46 :** complexité d'un problème de décision. Un chemin parcouru dans un circuit de pierres sert de mémoire ; les embranchements distribuent les choix entre les joueurs.

Une répartition possible est 10 minutes pour I, 40 pour II, 60 pour III, 65 pour IV, 50 pour V et 15 de relecture. Les petites fonctions de IV sont accessibles même si l'on n'a pas achevé III. À la relecture, vérifier les bords du goban, le dernier maillon des listes et le dernier zoom : ce sont trois situations où une différence d'une unité change la réponse.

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

On marque D, puis on visite et marque ses voisines noires encore non visitées. Lorsqu'un voisin est libre, on le place dans un **ensemble** $L$. Une même case de $L$ peut être atteinte depuis des pierres différentes. En numérotant les lignes et colonnes à partir de 0, on trouve $L=\{(1,0),(3,0)\}$. Le groupe de D a donc **deux libertés**.

Sur tout le plateau, on attribue une intersection occupée au joueur qui l'occupe. Pour une intersection vide, on regarde les couleurs de **tous ses voisins existants**. Les deux libertés trouvées sont entourées de pierres noires. Les quatre autres intersections libres, $(0,4)$, $(1,3)$, $(2,4)$ et $(4,3)$, sont entourées de pierres blanches. Le décompte des pierres donne 8 pour Noir et 11 pour Blanc. Noir marque **10 points** et Blanc **15 points**, avec un total de $5^2=25$. **Blanc gagne.**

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
> Le tableau doit survivre au retour de la fonction. Allouer ses cases, puis leur donner la valeur qui représente une intersection libre.

#### Solution

```c
goban initialisation(int d) {
    assert(d > 0);
    size_t n = d;
    n = n * d;
    goban g;
    g.d = d;
    g.m = malloc(n * sizeof *g.m);
    assert(g.m != NULL);
    for (size_t i = 0; i < n; i = i + 1)
        g.m[i] = 0;
    return g;
}
```

`sizeof *g.m` donne en octets la taille d'une case et `n` est le nombre de cases. L'assertion vérifie que le tableau a bien été alloué avant la mise à zéro. Le retour copie la dimension et le pointeur. L'espace visé par ce pointeur reste alloué.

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
void copie_cc(goban g, goban r, position u, int c) {
    if (lire(g, u) != c || lire(r, u) != 0) return;
    ecrire(r, u, c);
    voisins v = pos_voisins(g, u);
    for (int k = 0; k < v.nb; k = k + 1)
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

Si le groupe compte $s$ pierres, on développe $s$ sommets, d'où au plus $4s$ appels issus de ces sommets. La visite proprement dite est en $\Theta(s)$.

Il faut en plus produire un goban vide de $d^2$ entiers. Le temps total est donc **$\Theta(d^2)$**, avec une pile pouvant atteindre $O(s)$.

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
    for (int i = 0; i < g.d; i = i + 1)
        for (int j = 0; j < g.d; j = j + 1) {
            position u = pos(i, j);
            if (lire(g, u) == 0) {
                voisins v = pos_voisins(g, u);
                for (int k = 0; k < v.nb; k = k + 1) {
                    if (lire(r, v.t[k]) != 0) {
                        total = total + 1;
                        break;
                    }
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
void efface_cc(goban g, position u, int c) {
    if (lire(g, u) != c) return;
    ecrire(g, u, 0);
    voisins v = pos_voisins(g, u);
    for (int k = 0; k < v.nb; k = k + 1)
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
    for (int k = 0; k < v.nb; k = k + 1) {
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
    size_t longueur = k;
    double* r = malloc(longueur * sizeof *r);
    assert(r != NULL);
    for (int i = 0; i < k; i = i + 1) {
        int b = i;
        for (int j = i + 1; j < n; j = j + 1)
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

**Conservation.** Supposons les `i` plus petites occurrences déjà inscrites dans les deux préfixes, en ordre croissant. À l'entrée de l'itération `j` de la boucle intérieure, `b` désigne un minimum parmi les cases d'indices `i` à `j - 1`. Initialement `b = i`. La comparaison avec la nouvelle case conserve cette propriété. Ainsi, à la fin de la boucle intérieure, le minimum des occurrences restantes est `distances[b]`. L'échange le met au rang `i` sans modifier le multiensemble total. L'affectation dans `r` prolonge le bon préfixe d'une case.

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

On lit les quatre voisins du centre `(7,6)` dans l'ordre des colonnes de la figure 4.

| Position relative | Intersection | État dans la figure 3 | Octet |
|---|---|---|---|
| `(0,+1)` | `(7,7)` | Libre | `00001111` |
| `(+1,0)` | `(8,6)` | Blanche | `10001101` |
| `(0,-1)` | `(7,5)` | Noire | `01101001` |
| `(-1,0)` | `(6,6)` | Libre | `01111011` |

On calcule

$$
\begin{aligned}
h &= \mathtt{00001111}\oplus\mathtt{10001101}\oplus\mathtt{01101001}\oplus\mathtt{01111011} \\
  &= \mathtt{10010000}.
\end{aligned}
$$

La pose blanche en `(6,6)` ne capture aucune pierre. La seule pierre noire adjacente à ce coup, en `(6,7)`, garde notamment la liberté `(7,7)`. Le terme en `(-1,0)` passe donc de `01111011` à `00110100`. Le premier XOR annule l'ancien terme puisque $x\oplus x=0$, le second ajoute le nouveau.

$$
\begin{aligned}
h' &= (\mathtt{10010000}\oplus\mathtt{01111011})\oplus\mathtt{00110100} \\
   &= \mathtt{11101011}\oplus\mathtt{00110100} \\
   &= \mathtt{11011111}.
\end{aligned}
$$

Le masque combiné de mise à jour est `01001111`.

### Q17
> [!INDICATION]
> Même sur un goban vide, deux centres différents n'ont pas nécessairement le même motif. Utiliser la fonction de hachage fournie et séparer les deux allocations.

#### Solution

On crée un goban vide transitoire et un tableau d'entiers sur 64 bits, qui, lui, doit être rendu à l'appelant. On utilise la même linéarisation des coordonnées que dans la partie II.

```c
size_t indice(goban g, position p) {
    return p.i * g.d + p.j;
}

uint64_t* init_t_hash(int d, int zoom) {
    goban g = initialisation(d);
    size_t largeur = d;
    uint64_t* h = malloc(largeur * largeur * sizeof *h);
    assert(h != NULL);
    for (int i = 0; i < d; i = i + 1)
        for (int j = 0; j < d; j = j + 1) {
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
        size_t k = cle % table.nt;
        table.t[k].n = table.t[k].n + 1;
    }
}

void maj_v(t_hachage table, uint64_t* tableau_hache,
           goban gN, goban gB, position p) {
    if (lire(gN, p) == 0 && lire(gB, p) == 1) {
        uint64_t cle = tableau_hache[indice(gN, p)];
        size_t k = cle % table.nt;
        table.t[k].v = table.t[k].v + 1;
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
    double choix = o.v;
    return choix / o.n;
}
```

Le libellé de Q22 inverse les termes de la définition donnée avant Q21. On suit cette définition et on calcule la fréquence **$v/n$**, qui vaut $0{,}25$ si le motif est choisi une fois sur quatre et $0$ s'il est observé sans être choisi. Placer le numérateur dans un `double` permet de faire une division en virgule flottante. La précondition `n > 0` sera assurée par le choix du zoom.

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
let js j =
  match j with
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
  let choix =
    try Some (strategie_defaut g j) with Pas_de_coup_valide -> None
  in
  match choix with
  | None -> gagnant g
  | Some p -> sim_defaut (joue g p j) (js j)
```

Si la stratégie propose `p`, on calcule le nouveau goban sans altérer `g` et on simule au trait adverse. Si elle lève l'exception, **c'est `g` qui est final**, et le joueur au trait n'est pas nécessairement le perdant : le verdict vient de `gagnant`. Le `try ... with` convertit le seul appel à `strategie_defaut g j` en une option, que l'on examine ensuite pour poursuivre la simulation ou renvoyer le gagnant. La terminaison de la partie simulée est une hypothèse de la section.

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
  let x =
    try f () with ex ->
      Mutex.unlock m;
      raise ex
  in
  Mutex.unlock m;
  x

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

$$
V_a^B=\begin{cases}
(n_a-v_a)/n_a+(1-\mathrm{prior}_a)/(1+n_a) & \text{si }n_a>0,\\
1-\mathrm{prior}_a & \text{si }n_a=0.
\end{cases}
$$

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
  let rec aux candidats =
    match candidats with
    | [] -> failwith "popargmax"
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
  if nt < 0 then failwith "nt" else ();
  let rec lancer k acc =
    if k = 0 then acc
    else
      let t = Thread.create
        (fun () -> descente_remontee_arbre g j a) () in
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
  if ns < 0 then failwith "ns" else ();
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

La difficulté est d'encoder dans les **stratégies** des deux joueurs les quantificateurs d'une formule. On analyse d'abord les libertés dans chaque gadget, puis on assemble les gadgets pour construire le circuit de vérification.

### Q37
> [!INDICATION]
> Distinguer une propriété de vérification des instances positives et une comparaison de difficulté entre problèmes. Faire attention au sens de la réduction.

#### Solution

Un langage $L$ est dans **NP** s'il existe un polynôme et un vérificateur déterministe polynomial tels que $x$ appartient à $L$ si et seulement s'il existe pour $x$ un certificat de longueur bornée par ce polynôme que le vérificateur accepte. Il n'est pas demandé de trouver ce certificat en temps polynomial.

Une réduction polynomiale de $A$ à $B$ transforme en temps polynomial toute instance de $A$ en une instance de $B$ de même réponse.

Un problème est **NP-dur** si tous les problèmes de NP se réduisent ainsi à lui. Il est **NP-complet** s'il est en outre dans NP.

Dans le problème **CLIQUE**, on demande si un graphe donné contient $k$ sommets deux à deux adjacents.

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

La réserve a d'abord deux libertés, 1 et 2. Les deux chemins normaux sont **Blanc 1, Noir 2, Blanc 5, Noir 6** à droite, et **Blanc 2, Noir 1, Blanc 3, Noir 4** à gauche. Notons $D$ et $G$ les libertés en aval des tuyaux droit et gauche. Voici l'arbre local, en détaillant le départ vers la droite.

```text
Blanc 1 → libertés {2, 5}
  Noir 2 → liberté {5}
    Blanc 5 → libertés {6, D}
      Noir 6 → sortie droite, liberté {D}
      Noir ailleurs → Blanc 6 relie la réserve aux yeux de droite
    Blanc ailleurs → Noir 5 capture la réserve
  Noir ailleurs → Blanc 2 capture les trois pierres noires centrales
                  puis Blanc rejoint les yeux du bas au coup suivant
Blanc 2 → branche symétrique, en échangeant 1 et 2, 3 et 5, 4 et 6, G et D
Blanc ailleurs → Noir ferme la branche que Blanc a pu renforcer
                  puis capture à l'entrée de l'autre tuyau
```

Les trois pierres noires juste sous la bifurcation ont initialement les mêmes libertés que la réserve, 1 et 2. Si, après Blanc 1, Noir laisse 2 vide, Blanc 2 les capture. Les trois cases libérées jouxtent à la fois la réserve et les pierres aux deux yeux du bas. Noir ne peut en occuper qu'une et Blanc se raccorde à ces yeux au coup suivant. Si Noir a joué 2, Blanc doit rejoindre le tuyau droit en 5 et Noir doit alors interdire l'accès aux yeux de droite en 6.

Si Blanc commence ailleurs, son coup peut préparer le bras gauche ou le bras droit, dont les tronçons sont séparés. S'il prépare le gauche, Noir joue 2, ferme ce bras et ne laisse que 1 à la réserve. Si Blanc joue alors 1, il se retrouve avec la seule liberté 5 et Noir 5 le capture. Si Blanc prépare le bras droit, Noir joue 1 puis peut capturer en 3. En l'absence de préparation d'un bras, Noir peut choisir l'une ou l'autre de ces deux sanctions. Les déviations se sanctionnent ainsi en au plus deux coups du joueur qui répond.

### Q40
> [!INDICATION]
> Il faut changer le joueur qui contrôle la bifurcation sans changer le joueur au trait à l'entrée. Que peut faire un coup d'entrée obligatoire ?

#### Solution

Retirer la pierre blanche **située entre 1 et 2** et placer d'avance des pierres blanches en **3 et 5**. La case libérée est la seule liberté de la réserve, que Blanc doit remplir. Les libertés deviennent 1 et 2 au tour de Noir.

Noir 1 force Blanc 2. Grâce à la pierre déjà posée en 3, la réserve rejoint aussitôt le tuyau gauche. Elle a alors deux libertés, 4 et la sortie $G$. Noir doit fermer 4, faute de quoi Blanc atteint les yeux de gauche. De même, Noir 2 impose Blanc 1 et Noir 6, puis la sortie droite. Préremplir 3 et 5 évite que Noir prenne la dernière liberté de la réserve juste après le raccord au bras imposé.

Si Noir laisse 1 et 2 libres, Blanc prend un bras dont l'accès aux yeux latéraux est encore libre. Au moins une des cases 4 et 6 l'est, puisque Noir n'a joué qu'un coup. Par exemple, Blanc joue 1 si 6 est libre. Si Noir ferme alors 2, Blanc joue 6 et se raccorde aux yeux de droite. Si Noir laisse 2 libre, Blanc 2 libère les trois cases sous la bifurcation et peut atteindre les yeux du bas.

### Q41
> [!INDICATION]
> Pour analyser un gadget non étiqueté, ne pas deviner son opération d'après sa forme extérieure. Refaire l'expérience en changeant de port d'entrée.

#### Solution

Il s'agit d'une **confluence**. Les deux ports horizontaux sont des entrées qui mènent au tuyau du bas. Si la réserve arrive de gauche, sa seule liberté est 1. Blanc joue 1 et rejoint le tuyau inférieur. Les libertés sont alors 2 et la sortie du bas. Si Noir laisse 2 libre, Blanc 2 prend les trois pierres noires au-dessus de la jonction, dont c'est la dernière liberté. Sur les trois cases libérées, Noir n'a pas le temps d'empêcher Blanc de rejoindre les yeux du haut. Noir doit donc jouer 2, ce qui isole l'entrée droite et laisse la réserve poursuivre vers le bas.

L'arrivée droite donne la séquence symétrique, Blanc 2 puis Noir 1. Cette fermeture de l'entrée inutilisée permet de réunir les deux trajets de la figure 8 tout en conservant le choix de la variable.

### Q42
> [!INDICATION]
> Rejouer d'abord le passage horizontal en 4. Quelle case Noir doit-il occuper pour empêcher la connexion aux yeux ?

> [!INDICATION]
> Une lecture de bit n'est utile ici que si elle tranche la partie : déterminer ce qu'il faut prouver dans chacun des deux états.

#### Solution

Lorsque la réserve parcourt le tuyau transversal, Blanc joue 4 pour relier ses deux tronçons. Cela lui donne la liberté 1, en plus de la sortie du tuyau. Noir doit jouer 1, car Blanc pourrait sinon jouer en cette case pour atteindre les yeux de gauche.

Plus tard, en arrivant par le bas, Blanc doit occuper l'unique liberté 3. Le résultat dépend alors de la fermeture passée de 1.

| État antérieur du tuyau transversal | Résultat au port de test |
|---|---|
| Parcouru, 1 a été fermée | Noir 2 prend la dernière liberté de la réserve et gagne |
| Jamais parcouru, 1 est libre | Blanc atteint les yeux et gagne |

Dans le second cas, après Blanc 3, les libertés sont 1 et 2. Si Noir joue 1, Blanc 2 capture la pierre noire juste au-dessus de 2, dont c'est la dernière liberté, et rejoint le groupe aux deux yeux à gauche. Si Noir joue ailleurs, Blanc 1 se raccorde directement à ce groupe. Ces deux yeux garantissent la survie de la réserve. Ainsi, **un test réussi pour Blanc atteste que le tuyau transversal n'a pas été parcouru**.

### Q43
> [!INDICATION]
> Un témoin ne doit pas pouvoir devenir vrai de deux manières : lors du choix à l'entrée et par retour depuis la sortie.

#### Solution

Au branchement marqué `B` de l'étage $i$, c'est Blanc qui choisit le bras. Noir fait respecter l'exclusivité en suivant les réponses de Q39, qui ferment le bras abandonné au départ. À la confluence, Noir ferme ce bras à son autre extrémité par Q41. Si Blanc joue ailleurs que sur les continuations imposées, Noir capture la réserve.

Au premier étage, la défense laisse au plus un témoin actif. Si cette propriété vaut pour les étages traversés, la même défense au suivant conserve les connexions passées et ne laisse activer qu'un témoin du nouvel étage. Lorsque Blanc poursuit jusqu'à la sortie, chaque étage a été traversé et les sections reliées définissent une affectation des variables.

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

1. Donner les numéros 1 et 2 aux routes qui se croiseraient. Mettre une section témoin sur chaque entrée, avant leur confluence. La réserve marque uniquement l'entrée empruntée. Faire converger les deux entrées vers un choix `B` des deux sorties.
2. À chacune des sorties, intercaler un choix `N` entre **continuer** et **contester** en testant la section d'entrée de l'autre route. Par exemple, à la sortie 2, le fil de contestation rejoint le test de l'entrée 1.
3. Si la réserve est entrée par 1 et que Blanc prend la sortie 2, Noir peut tester 1. Cette entrée est marquée, donc Noir gagne par Q42. Si Blanc prend la sortie 1, la contestation testerait 2, qui est vierge. Elle ferait gagner Blanc. Le même raisonnement, en échangeant 1 et 2, traite l'autre trajet. Le jeu se poursuit donc sur la route initiale, sauf si un joueur donne la victoire à l'autre.

Pour vérifier la **planarité** de ce petit montage, disposer ses ports dans l'ordre circulaire entrée 1, sortie 2, sortie 1, entrée 2. Les deux entrées se rejoignent d'un côté du disque et les sorties se séparent de l'autre côté. Le test depuis la sortie 2 vers l'entrée 1 passe au bord du disque ; celui depuis la sortie 1 vers l'entrée 2 passe au bord opposé. Aucun de ces fils ne traverse la jonction centrale. On utilise des copies fraîches du montage, dont les témoins sont initialement non reliés.

Chaque dérivation vers l'intervalle contenant une clause intérieure peut ainsi franchir une branche inutilisée de la vérification extérieure. **Le choix noir de la clause précède le choix blanc du littéral dans la clause retenue.**

### Q46
> [!INDICATION]
> Traduire successivement « il existe une valuation », « pour toute clause » et « il existe un littéral vrai ». Qui doit contrôler chaque choix ?

> [!INDICATION]
> Une réduction complète nécessite une construction de taille polynomiale et deux stratégies, une pour chaque sens de l'équivalence.

#### Solution

**Construction.** L'entrée fournit la formule et sa représentation rectiligne planaire. Installer sur la ligne des variables la chaîne de Q43–Q44, précédée de la réserve au trait blanc. Mettre les tests des occurrences positives sur les tronçons supérieurs et les tests des occurrences négatives sur les tronçons inférieurs. Par Q42, un tuyau vierge donne la victoire à Blanc. Pour coder une valeur vraie, Blanc prend donc le tronçon inférieur, ce qui laisse le tuyau des occurrences positives vierge. Pour coder une valeur fausse, il prend le tronçon supérieur.

Après le dernier choix de variable, le tuyau contourne l'extrémité de la chaîne pour alimenter les branchements noirs des deux côtés. Pour une clause enserrant d'autres clauses, employer les dérivations de Q45. Noir décide de tester la clause courante ou de poursuivre dans un intervalle intérieur. Toute clause est accessible par cette descente. Une dérivation franchit seulement des branches de vérification inutilisées sur ce trajet. Une fois dans la vérification d'une clause, Blanc choisit par des branchements binaires l'une de ses trois occurrences et arrive par le port de lecture de son test, orienté vers la clause. La réserve est dimensionnée comme dans l'hypothèse du sujet pour que sa sauvegarde ou sa perte détermine le score. Si la formule ne contient aucune clause, on peut directement renvoyer un goban final gagné par Blanc.

**Taille.** Le nombre de sélecteurs est linéaire dans le nombre de variables, de clauses et de leurs occurrences, avant les aménagements de routage. Il suffit de garder les ordres des abscisses et des ordonnées du dessin : on peut les comprimer par rang puis ouvrir des couloirs assez larges pour les gadgets. Cette précaution évite de recopier une distance éventuellement très grande codée par seulement quelques chiffres. Un routage par régions, avec des voies supplémentaires en nombre polynomial, donne un nombre polynomial de segments de longueur polynomiale. Même si des dérivations coupent plusieurs branches de vérification, il y a au plus polynomialement de rencontres de segments ; chacune utilise un remplacement de taille constante. Le nombre de points disputés hors réserve est polynomial. Rendre la réserve décisive comme prévu ne demande donc pas un nombre exponentiel de pierres. On peut écrire toutes les cases du goban de sortie en temps polynomial.

**Correction, sens direct.** Si une valuation satisfait la formule, Blanc la code en appliquant Q44 à la valuation complémentaire. Chaque clause contient alors un littéral dont le tuyau est vierge. Quelle que soit la clause désignée par Noir, Blanc peut atteindre ce littéral. Le test lui donne accès aux yeux et sauve la réserve. Les déviations noires qui livreraient déjà la réserve à des yeux donnent aussi la victoire à Blanc.

**Correction, réciproque.** Si la formule est insatisfiable, Noir applique la défense de Q43. Si Blanc se dévie avant le choix de clause, Noir capture sa réserve. Si Blanc poursuit, exactement un tuyau par variable est relié, ce qui définit la valuation selon le codage ci-dessus. Puisqu'il n'existe pas de modèle, Noir choisit une clause fausse dans cette valuation. Les trois tuyaux de ses littéraux ont été parcourus. Quel que soit le littéral que Blanc teste, Noir capture la réserve par Q42. Comme le choix appartient à Noir après la phase des variables, il peut dépendre des coups qu'il vient d'observer.

L'instance construite admet donc une stratégie gagnante blanche **si et seulement si** la formule est satisfiable. La transformation est polynomiale depuis un problème NP-dur : **le go généralisé est NP-dur**.

> [!PIEGE]
> La valuation est un certificat pour l'instance de satisfiabilité. On n'a pas prouvé qu'une stratégie de go pour un plateau arbitraire dispose, elle aussi, d'un certificat polynomial ; conclure « NP-complet » dépasserait la preuve.

## Bilan

Trois réflexes permettent de réutiliser ce sujet :

- **Identifier ce qui est compté.** Q6 compte par erreur des contacts ; Q20 compte des poses et des retraits sur toute une partie ; Q23 compte des sondes et non nécessairement des opérations élémentaires. Un bon choix d'unité évite trois raisonnements faux.
- **Choisir un invariant adapté au code.** Préfixe définitif pour la sélection, borne vraie et borne fausse pour la dichotomie, contribution virtuelle propre à chaque fil pour la remontée. Pour les mutex, compléter l'invariant par un ordre d'acquisition.
- **Distinguer interface et preuve.** Pour les gadgets de go, savoir que la sortie doit avoir telle signification permet de câbler la réduction ; vérifier que des pierres réalisent effectivement cette interface demande une analyse locale des libertés. Pour une réduction de jeux, vérifier enfin qui choisit, à quel moment, et ce qui arrive si l'adversaire refuse la continuation normale.
