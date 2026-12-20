# Centrale-Supélec MPI — Informatique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bb780345ef89ac04abb3a3e791b2988705e4bcf9#diff-b756f684808017b69e550ff4c28d39fc527e5eac6757b2445fb9278a377e31f9) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/971d778cae8eb30bc8f799bf53c2563e009c1e21#diff-b756f684808017b69e550ff4c28d39fc527e5eac6757b2445fb9278a377e31f9) |

## Présentation du sujet

**4 heures, 38 questions, deux problèmes indépendants.** Le premier demande en C une réponse numérique à une question de plus court chemin : combien de mouvements, et non combien de cases parcourues, faut-il à la voiture grise ? Le graphe est trop peu commode pour être donné par une matrice : on construit les voisins au moment de les explorer. Le second problème, en OCaml, change de graphe : un sommet est désormais une case et non plus une configuration entière.

| Questions | Travail principal | Point à surveiller |
|---|---|---|
| Q1–Q9 | Représentation en mémoire et file circulaire | Distinguer objet, adresse et propriétaire |
| Q10–Q18 | Potentiel, hachage, recherche optimale | Une collision modulo la capacité n'est pas une égalité |
| Q19–Q29 | Obstructions de coloriage puis couplage biparti | Distinguer maximalité et maximum de cardinalité |
| Q30–Q38 | Certificat, transmission de signaux, réduction | Prouver les deux sens de l'équivalence au seuil choisi |

Une répartition possible est de consacrer environ 1 h 35 à la partie A, 1 h 10 aux voitures, 1 h 05 aux camions et 10 minutes à la relecture. Q1–Q6, Q23 et Q30–Q32 se traitent sans avoir résolu les questions les plus techniques. Pour Q33–Q37, annoter les cases réellement occupées est plus rapide que raisonner de mémoire sur les signaux.

## Partie A – Rush Hour

## I – Introduction

Dans un `etat`, les véhicules sont stockés **par valeur** ; dans la file et la table, ce seront des **pointeurs** sur les états qui circuleront. Cette distinction fixe une bonne partie des règles d'allocation.

### Q1
> [!INDICATION]
> Compter les blocs de mémoire nécessaires pour une structure qui contient directement un tableau de taille fixée.

#### Solution

Il suffit d'un bloc pour `etat`, car `v` n'est pas un pointeur vers un tableau alloué séparément. On initialise `n` et `distance` à zéro. Les éléments de `v` ne seront lus qu'après l'ajout des véhicules. Pour la suite, on regroupe le contrôle de `malloc` dans `alloue`, appelé seulement avec un nombre d'octets strictement positif. Le type `size_t` est celui du nombre d'octets renvoyé par `sizeof`.

```c
void *alloue(size_t n) {
    void *p = malloc(n);
    assert(p != NULL);
    return p;
}

etat *e_nouveau(void) {
    etat *e = alloue(sizeof *e);
    e->n = 0;
    e->distance = 0;
    return e;
}

void e_libere(etat *e) {
    free(e);
}
```

> [!PIEGE]
> `sizeof e` est la taille du pointeur. `sizeof *e` est celle de la structure demandée, tableau compris.

### Q2
> [!INDICATION]
> Quels champs décrivent le plateau, et quel champ décrit seulement l'histoire de la recherche ?

#### Solution

Après comparaison des effectifs, on compare **les mêmes indices**. Échanger deux véhicules dans les tableaux ne constitue pas en général une égalité au sens demandé. Inversement, découvrir deux fois le même plateau à des profondeurs différentes ne crée pas deux configurations distinctes.

```c
bool e_egal(etat *e1, etat *e2) {
    if (e1->n != e2->n) return false;
    for (int k = 0; k < e1->n; k = k + 1) {
        vehicule a = e1->v[k], b = e2->v[k];
        if (a.i != b.i || a.j != b.j ||
            a.longueur != b.longueur || a.direction != b.direction)
            return false;
    }
    return true;
}
```

Un test entre les deux adresses ne teste que l'identité des blocs. Une comparaison octet par octet de toute la structure comparerait notamment `distance` et des emplacements inutilisés.

### Q3
> [!INDICATION]
> Avant l'insertion, quel est le premier indice inutilisé ? À quelle condition cet indice est-il licite ?

#### Solution

Les indices occupés vont de 0 à `e->n - 1`. On doit donc tester la place **avant** l'écriture à l'indice `e->n`. À la dernière insertion autorisée, `n` passe de `MAX_V - 1` à `MAX_V`.

```c
void e_ajoute_vehicule(int i, int j, int longueur, char direction,
                       etat *e) {
    assert(e->n < MAX_V);
    vehicule *v = &e->v[e->n];
    v->i = i;
    v->j = j;
    v->longueur = longueur;
    v->direction = direction;
    e->n = e->n + 1;
}
```

La validité géométrique de l'entrée n'est pas à tester ici.

### Q4
> [!INDICATION]
> Construire d'abord le plateau sans obstacle, puis décrire par un seul vecteur le pas d'une case le long d'un véhicule.

#### Solution

La cellule d'origine compte dans la longueur : le paramètre de parcours commence à 0 et s'arrête **avant** `longueur`. Un véhicule vertical fait varier la ligne ; un véhicule horizontal fait varier la colonne. La composante du pas correspondant à la coordonnée modifiée vaut 1, l'autre vaut 0.

```c
plateau *p_etat(etat *e) {
    plateau *p = alloue(sizeof *p);
    for (int i = 0; i < M; i = i + 1)
        for (int j = 0; j < M; j = j + 1)
            p->tab[i][j] = vide;

    for (int k = 0; k < e->n; k = k + 1) {
        vehicule a = e->v[k];
        int di = 0, dj = 0;
        if (a.direction == 'V') di = 1;
        else dj = 1;
        for (int s = 0; s < a.longueur; s = s + 1)
            p->tab[a.i + s * di][a.j + s * dj] = k;
    }
    return p;
}
```

> [!PIEGE]
> Ici, l'étiquette est **l'indice du véhicule**, pas le code de sa direction. Le plateau des directions sera un autre auxiliaire en Q12.

### Q5
> [!INDICATION]
> Peut-on conserver l'ancienne liste sans copier aucun de ses maillons ?

#### Solution

Oui : le nouveau maillon a `lst` pour successeur. Cela convient aussi si `lst` est `NULL`. Le résultat est la **nouvelle tête**, à récupérer par l'appelant.

```c
deplacement *d_cons(int k, int pas, deplacement *lst) {
    deplacement *d = alloue(sizeof *d);
    d->k = k;
    d->pas = pas;
    d->suivant = lst;
    return d;
}
```

Le temps et l'espace supplémentaire de l'opération sont constants.

### Q6
> [!INDICATION]
> Quel renseignement faut-il impérativement lire avant de détruire le maillon courant ?

#### Solution

Après `free(lst)`, il n'est plus permis de lire `lst->suivant`. On sauvegarde cette adresse pendant que le maillon est encore vivant.

```c
void d_libere(deplacement *lst) {
    while (lst != NULL) {
        deplacement *suite = lst->suivant;
        free(lst);
        lst = suite;
    }
}
```

La boucle traite la liste vide sans cas particulier et n'utilise pas de pile de récursion.

## II – Implémentation d'une file

La file est un tableau avec un **ordre logique** qui peut franchir la fin du tableau physique. La taille stockée permet de distinguer « vide » de « plein » sans sacrifier une case.

### Q7
> [!INDICATION]
> Distinguer la structure de file, le tableau de pointeurs et les objets pointés. Lesquels appartiennent à la file ?

#### Solution

La capacité initiale est nulle : aucune case de tableau n'est nécessaire et `NULL` convient. Par convention on pose `prochain = 0`. La file possède la structure et son tableau, mais pas les états.

```c
file *f_nouveau(void) {
    file *f = alloue(sizeof *f);
    f->tab = NULL;
    f->prochain = 0;
    f->taille = 0;
    f->capacite = 0;
    return f;
}

void f_libere(file *f) {
    free(f->tab);
    free(f);
}
```

`free(NULL)` est autorisé : le destructeur convient donc aussi à la file qui vient d'être créée.

### Q8
> [!INDICATION]
> Faire l'essai sur la file d'exemple : quel ancien indice doit fournir la case 0 du nouveau tableau ?

> [!INDICATION]
> Parcourir les *rangs dans la file*, sans parcourir les cases inoccupées.

#### Solution

À rang logique `k` correspond l'indice physique `(prochain + k) % capacite`. Par exemple, pour les quatre éléments de l'énoncé, les indices à lire sont 5, 6, 7 et 0, dans cet ordre. Dans le nouveau tableau, ils deviendront 0, 1, 2 et 3. On généralise en recalant toujours la sortie à l'indice 0.

```c
int f_indice(file *f, int k) {
    int64_t debut = f->prochain;
    return (debut + k) % f->capacite;
}

void f_change_capacite(file *f, int c) {
    assert(c >= f->taille);
    etat **a = NULL;
    if (c > 0) a = alloue(c * sizeof *a);
    for (int k = 0; k < f->taille; k = k + 1)
        a[k] = f->tab[f_indice(f, k)];
    free(f->tab);
    f->tab = a;
    f->prochain = 0;
    f->capacite = c;
}
```

Le modulo utilise l'**ancienne** capacité. Si elle vaut 0, la taille vaut nécessairement 0 et `f_indice` n'est pas appelée. Comme dans la suite du code, on suppose représentables les capacités et tailles d'allocation nécessaires.

> [!PIEGE]
> Un simple agrandissement du tableau en place ne rétablit pas l'ordre logique : changer le module change l'endroit où le parcours revient à l'indice 0.

### Q9
> [!INDICATION]
> Exprimer le rang logique de la prochaine entrée ; pour la sortie, se demander s'il est nécessaire de déplacer le moindre élément.

#### Solution

On insère au rang `taille`, après s'être assuré qu'une case existe. Retirer la tête revient à avancer `prochain` et à diminuer la taille. L'ancienne valeur dans le tableau n'est plus un élément de la file ; il est inutile de l'effacer.

```c
void f_enfile(file *f, etat *e) {
    if (f->taille == f->capacite) {
        if (f->capacite == 0) f_change_capacite(f, 1);
        else f_change_capacite(f, 2 * f->capacite);
    }
    f->tab[f_indice(f, f->taille)] = e;
    f->taille = f->taille + 1;
}

etat *f_defile(file *f) {
    assert(f->taille > 0);
    etat *e = f->tab[f->prochain];
    f->prochain = (f->prochain + 1) % f->capacite;
    f->taille = f->taille - 1;
    return e;
}
```

Une file vide peut avoir une capacité non nulle après des défilements. Il n'y a pas lieu de la réallouer à l'insertion suivante si elle a de la place.

### Q10
> [!INDICATION]
> Séparer les opérations ordinaires de celles qui changent la capacité. Dans le second cas, calculer les potentiels avant et après l'opération entière.

> [!INDICATION]
> Une case recopiée entraîne deux accès. Les calculs d'indices ne comptent pas dans le modèle de cette question.

#### Solution

Écrivons $m$ pour la taille et $c$ pour la capacité avant l'appel. Pour une opération ordinaire, Q9 ne fait qu'un accès au tableau : une écriture pour enfiler ou une lecture pour défiler. À capacité fixée, l'expression $4m-2c$ varie de $4$ ou de $-4$. Prendre sa valeur absolue ne peut augmenter l'amplitude de cette variation. Ainsi $C_k+\Delta\Phi\le 1+4$.

Pour une file pleine non vide, la croissance est le cas coûteux :

| | Avant | Après doublement et insertion |
|---|---:|---:|
| taille | $c$ | $c+1$ |
| capacité | $c$ | $2c$ |
| potentiel | $2c$ | $4$ |

Il y a $c$ lectures, $c$ écritures de recopie et l'écriture de l'élément nouveau. Le coût amorti est

$$
(2c+1)+(4-2c)=5.
$$

Reste la file initiale : pas de recopie, une écriture, potentiel final $|4-2|=2$. Son coût amorti est 3. Dans tous les cas, **$K=5$ convient**.

> [!METHODE]
> Le potentiel juste avant la recopie est proportionnel au nombre d'éléments à copier. C'est sa baisse lors du doublement qui compense les accès, pas une hypothèse sur la rareté moyenne des appels.

### Q11
> [!INDICATION]
> Additionner les inégalités de Q10 en conservant bien les deux termes de bord.

#### Solution

Tous les potentiels intermédiaires se simplifient :

$$
\sum_{k=1}^n C_k+\Phi(f_n)-\Phi(f_0)\le 5n.
$$

Au départ $\Phi(f_0)=0$ ; à la fin $\Phi(f_n)\ge0$. On peut donc majorer la somme des coûts réels par $5n$. Les autres instructions du code demandent un travail constant par appel et par case effectivement recopiée. **Le coût en temps est en $O(n)$ pour la séquence, donc en $O(1)$ amorti par appel.**

> [!PIEGE]
> « Amorti » ne signifie ni « en moyenne sous une loi de probabilité » ni « dans le pire cas pour un appel isolé ». Un enfilement particulier peut effectivement être linéaire.

## III – Table de hachage

Il y a deux opérations mathématiques différentes : coder tout le plateau par un entier, puis réduire cet entier modulo la capacité. L'injectivité du codage sur les états accessibles depuis un même départ ne garantit pas celle de l'indice obtenu après réduction.

### Q12
> [!INDICATION]
> Relire la somme comme l'écriture d'un entier en base 3. Dans quel sens faut-il parcourir les cases pour utiliser Horner ?

#### Solution

Le coefficient de la case $(0,0)$ porte le poids 1. C'est donc le **dernier** chiffre à introduire dans la récurrence `h = 3*h + chiffre`. On commence dans le coin inférieur droit.

```c
int64_t e_hash(etat *e) {
    plateau *p = p_hash(e);
    int64_t h = 0;
    for (int i = M - 1; i >= 0; i = i - 1)
        for (int j = M - 1; j >= 0; j = j - 1)
            h = 3 * h + p->tab[i][j];
    free(p);
    return h;
}
```

Vérification du type : le plus grand nombre sur 36 chiffres ternaires est $3^{36}-1$, inférieur à $2^{63}$. Les valeurs intermédiaires sont elles aussi représentables. Il n'est pas nécessaire d'utiliser des puissances en virgule flottante.

### Q13
> [!INDICATION]
> Une écriture en base 3 permet de retrouver les orientations, mais pas directement les numéros. Chercher ce qu'un déplacement ne peut pas changer sur une ligne.

> [!INDICATION]
> Considérer notamment deux véhicules horizontaux qui se touchent : connaît-on déjà les longueurs à lire, et dans quel ordre ?

#### Solution

Deux entiers égaux ont les mêmes chiffres en base 3 lorsqu'on les complète à la même longueur. On connaît donc exactement les cases horizontales et les cases verticales, mais une suite de cinq cases horizontales pourrait, *sans information supplémentaire*, représenter une voiture suivie d'un camion ou l'inverse.

L'état initial commun fournit cette information :

1. un véhicule horizontal ne quitte jamais sa ligne ; sa longueur et son indice ne changent pas ;
2. deux véhicules horizontaux d'une même ligne ne peuvent échanger leur ordre : il faudrait que l'un traverse l'autre ;
3. la case horizontale la plus à gauche est par conséquent l'origine du premier véhicule de la liste initiale de cette ligne. On lui attribue sa longueur, puis on recommence avec les cases restantes.

On applique exactement ce raisonnement aux colonnes pour les chiffres 2. Il ne reste aucune liberté sur les coordonnées de chaque indice. **Les deux états sont égaux, indépendamment de leur champ `distance`.**

> [!METHODE]
> Pour prouver l'injectivité d'un codage qui semble oublier des étiquettes, donner un algorithme qui les reconstruit à partir du code et des invariants connus.

### Q14
> [!INDICATION]
> Refaire le trajet qu'aurait suivi une insertion. Quels sont les deux motifs d'arrêt du sondage ?

#### Solution

Une case occupée par un état différent ne permet pas de conclure. En revanche, une case vide prouve l'absence : l'insertion ne l'aurait pas sautée, et aucune suppression n'a pu créer un trou depuis. On factorise le sondage pour le réutiliser en Q15.

```c
int t_case(tableh *t, etat *e) {
    int h = e_hash(e) % t->capacite;
    while (t->tab[h] != NULL && !e_egal(t->tab[h], e)) {
        h = h + 1;
        if (h == t->capacite) h = 0;
    }
    return h;
}

bool t_contient(tableh *t, etat *e) {
    return t->tab[t_case(t, e)] != NULL;
}
```

La capacité est au moins 1 et la condition de charge laisse une case vide ; le sondage termine. `e_egal` compare le contenu même si les deux pointeurs sont distincts.

### Q15
> [!INDICATION]
> Tester la charge qui résulterait de l'ajout, non la charge actuelle. Que devient un indice calculé avant une réallocation ?

#### Solution

Si l'état est déjà présent, l'ensemble ne change pas. Sinon, il faut vérifier $3(m+1)\le2c$. On multiplie dans un type large, sans quotient entier arrondi. Un doublement est suffisant : pour $c\ge2$, on a $m+1\le 2c/3+1\le 4c/3$ ; pour $c=1$, la première insertion porte la taille à 1 pour une capacité de 2.

```c
void t_ajoute(tableh *t, etat *e) {
    int h = t_case(t, e);
    if (t->tab[h] != NULL) return;
    int64_t m = t->taille, c = t->capacite;
    if (3 * (m + 1) > 2 * c) {
        t_augmente_capacite(t);
        h = t_case(t, e);
    }
    t->tab[h] = e;
    t->taille = t->taille + 1;
}
```

Le nouveau sondage est indispensable : le module et la disposition des autres pointeurs ont changé. Dans cette interface, si un nouvel objet est égal à un objet déjà présent, l'appelant reste propriétaire de cet objet non inséré. En Q17, on testera explicitement ce cas.

### Q16
> [!INDICATION]
> Écrire les poids proposés comme des puissances de 2, puis considérer ce qu'il en reste après le modulo.

#### Solution

Le poids de la case d'indice linéaire $s$ serait $2^{2s}$. Dès que $2s\ge p$, sa contribution modulo $2^p$ est **toujours nulle**. Par exemple, pour une table à 16 cases, seuls les deux premiers chiffres du plateau compteraient ; déplacer un véhicule dans le reste de la grille ne changerait pas le point de départ du sondage.

Le défaut est donc une concentration prévisible des insertions et des recherches. Avec la base 3, les poids sont impairs, donc aucun ne s'annule modulo $2^p$ pour $p\ge1$. Cela ne promet pas l'absence de collisions, mais évite cette perte systématique. Même avant le modulo, une base 4 poserait un autre problème : le poids $4^{35}$ ne tient pas sur 64 bits signés.

## IV – Recherche d'une solution optimale

Le graphe des configurations n'est pas construit. `e_deplacements` en donne localement les arcs sortants. La file gère la frontière du parcours et la table sert de mémoire de toutes les découvertes, pas seulement des états encore en attente.

### Q17
> [!INDICATION]
> Quel parcours donne un plus court chemin quand toutes les arêtes coûtent un mouvement, même si un déplacement porte sur trois cases ?

> [!INDICATION]
> Décider à quel instant une configuration devient « vue ». Deux configurations distinctes peuvent conduire à un même voisin.

#### Solution

On marque un état dès son entrée dans la file. À partir d'un état de distance $d$, chaque successeur inédit reçoit $d+1$. La file traite tous les états à distance $d$ avant de traiter ceux à distance $d+1$ : s'il existait un chemin plus court vers une configuration nouvelle, l'avant-dernier état de ce chemin l'aurait déjà fait découvrir.

```c
int resout(etat *e) {
    tableh *vus = t_nouveau();
    file *f = f_nouveau();
    int resultat = -1;

    e->distance = 0;
    t_ajoute(vus, e);
    f_enfile(f, e);
    while (f->taille != 0) {
        etat *x = f_defile(f);
        if (e_gagne(x)) {
            resultat = x->distance;
            break;
        }

        deplacement *liste = e_deplacements(x);
        for (deplacement *d = liste; d != NULL; d = d->suivant) {
            etat *y = e_copie(x);
            vehicule *v = &y->v[d->k];
            if (v->direction == 'V') v->i = v->i + d->pas;
            else v->j = v->j + d->pas;

            if (t_contient(vus, y)) {
                e_libere(y);
            } else {
                y->distance = x->distance + 1;
                t_ajoute(vus, y);
                f_enfile(f, y);
            }
        }
        d_libere(liste);
    }

    f_libere(f);
    t_libere(vus);
    return resultat;
}
```

Le premier test traite aussi un plateau déjà gagnant, avec la réponse 0. Le graphe accessible est fini, et aucun état n'est enfilé deux fois : si aucune victoire n'est accessible, le parcours se termine avec **$-1$**.

> [!PIEGE]
> Modifier `x` lui-même pour produire le voisin changerait une clé déjà rangée dans la table de hachage. Il faut déplacer le véhicule **de la copie**.

### Q18
> [!INDICATION]
> Pour chaque allocation, chercher un propriétaire puis l'événement qui déclenche la libération. Distinguer le doublon, l'échec de recherche et l'arrêt sur victoire.

#### Solution

| Objet | Propriétaire pendant le parcours | Fin de vie |
|---|---|---|
| État initial | table `vus` dès son insertion | `t_libere` |
| Copie inédite | d'abord la boucle, puis `vus` | `t_libere` |
| Copie déjà vue | boucle locale, jamais la file | `e_libere(y)` immédiat |
| Liste de mouvements | traitement de `x` | `d_libere(liste)` après le dernier voisin |
| Plateau temporaire du hachage | `e_hash` | `free(p)` avant son retour |
| Tableau de file | file | au redimensionnement ou dans `f_libere` |

Les fonctions fournies sont utilisées suivant leur contrat, en particulier le redimensionnement du hachage réinsère les pointeurs sans détruire leurs états. Un défilement ne détruit pas `x` : il reste accessible dans `vus` et a le droit d'être lu. À l'arrêt sur victoire, aucune liste locale n'attend d'être détruite, puisque le test précède l'appel à `e_deplacements`.

Les deux issues passent par les mêmes destructions. La file oublie les pointeurs sans libérer leurs cibles ; la table détruit alors chacun de ses états exactement une fois. Le résultat sauvegardé est un entier et n'est pas une référence à une zone libérée. **L'appel consomme donc bien l'état donné en argument.**

## Partie B – La casse automobile

## I – Remplir une casse avec le maximum de voitures

Une voiture peut être identifiée à la paire non ordonnée des cases qu'elle occupe. Deux voitures sont compatibles si et seulement si les deux arêtes correspondantes n'ont pas d'extrémité commune : c'est la définition d'un couplage.

### Q19
> [!INDICATION]
> Écrire le nombre de cases occupées par une couverture complète en fonction de son nombre de véhicules.

#### Solution

Les voitures ne se chevauchent pas et chacune couvre deux cases. Si le terrain est entièrement couvert, sa taille est donc le double du nombre de voitures. **La taille du terrain doit être paire.** Ici, la première ligne compte cinq cases et chacune des cinq suivantes en compte six. On obtient $5+5\times6=35$ cases. Ce nombre impair exclut toute couverture complète.

### Q20
> [!INDICATION]
> Même si le total est pair, examiner séparément les effectifs des deux couleurs après avoir posé une voiture.

> [!INDICATION]
> Ne pas confondre l'absence d'une obstruction avec la construction d'une couverture.

#### Solution

Deux cases adjacentes ont des couleurs opposées. Chaque voiture retire donc exactement une case de chaque couleur des cases restant à couvrir. La différence « nombre de noires moins nombre de blanches » est invariante et doit finir à zéro. **L'égalité des effectifs des deux couleurs est nécessaire.**

Pour le terrain de gauche, le test de parité ne suffit pas puisque 34 est pair. Replaçons les deux coins manquants pour former un carré de $6\times6$ cases. Chacune de ses six lignes compte trois noires et trois blanches. Les coins supérieur gauche et inférieur droit sont tous deux noirs. Une fois ces coins retirés, on compte **16 noires et 18 blanches**. Il est donc impossible de couvrir le terrain.

Pour le terrain de droite, colorions en noir la case de gauche de la première ligne. On prolonge le damier sur le rectangle entier avant de retirer les cases extérieures. Sur le dessin, `N` désigne une noire, `B` une blanche et `.` une position hors terrain.

```text
          N  B
..NB....  1  1
.NBNB.BN  3  3
NBNBN.NB  4  3
BNBNBNBN  4  4
.BNBNBNB  3  4
...NBNBN  3  2
....NBN.  2  1
```

Les 38 cases se répartissent en **20 noires et 18 blanches**. Les 18 blanches permettent de placer au plus 18 voitures, alors qu'il en faudrait 19. **La couverture complète est donc impossible à droite aussi.**

### Q21
> [!INDICATION]
> Remplacer un comptage global par un comptage local : combien de partenaires distincts un petit groupe de cases d'une couleur peut-il atteindre ?

#### Solution

Si $X$ est un ensemble de cases noires, une couverture doit leur associer $|X|$ cases blanches **distinctes** parmi leurs voisines. Un déficit de voisinage sur une partie du terrain suffit donc, même quand les totaux coïncident.

Colorions le terrain de la question comme en Q20, avec `N` pour les cases noires, `B` pour les blanches et un point pour l'extérieur.

```text
.N..
NBNB
..B.
```

On compte trois noires et trois blanches. La noire de la première ligne et celle à l'extrémité gauche de la deuxième ligne ne peuvent utiliser que la deuxième case de la deuxième ligne. Il faudrait recouvrir cette blanche deux fois. Le terrain est connexe et néanmoins non pavable : **l'égalité des deux effectifs n'est pas suffisante**.

> [!METHODE]
> Pour prouver une impossibilité de couplage, il suffit d'exhiber un groupe avec trop peu de partenaires possibles. Il n'est pas nécessaire d'énumérer tous les essais de pavage.

### Q22
> [!INDICATION]
> Examiner le nombre d'arêtes sélectionnées incidentes à un sommet selon qu'il est hors du chemin, intérieur ou à une extrémité.

#### Solution

On considère, comme pour le lemme de Berge, des chemins augmentants de longueur strictement positive. Si l'on admet aussi un chemin réduit à un sommet libre, il ne contient aucune arête et la différence symétrique laisse $C$ inchangé.

La différence symétrique inverse la présence de chacune des arêtes du chemin.

- **Hors du chemin**, aucune incidence n'est modifiée.
- **À l'intérieur**, sur les deux arêtes du chemin touchant le sommet, exactement une était sélectionnée. Elle disparaît au profit de l'autre. Il n'y avait pas de troisième arête sélectionnée puisque $C$ était un couplage.
- **Aux extrémités**, les sommets étaient libres. Chacun acquiert une arête sans conflit.

L'élémentarité empêche qu'une autre étape de la description affecte le même sommet. **Le résultat est un couplage.** Sur un chemin augmentant de longueur positive, la première et la dernière arête étaient hors de $C$ : le nombre de paires augmente exactement de 1.

### Q23
> [!INDICATION]
> Au lieu d'effacer les anciennes liaisons une par une, écrire directement les conjoints de l'état final.

#### Solution

Sur le chemin $x_0,x_1,x_2,x_3,\ldots$, les paires finales sont $(x_0,x_1),(x_2,x_3),\ldots$. Les anciennes paires, par exemple $(x_1,x_2)$, n'ont pas besoin d'une opération d'effacement : les deux emplacements seront réécrits. Aucun conjoint extérieur au chemin ne pointait sur un sommet intérieur, déjà apparié dans le chemin.

```ocaml
let rec delta (conjoint : int option array) (w : int list) : unit =
  match w with
  | x :: y :: suite ->
      conjoint.(x) <- Some y;
      conjoint.(y) <- Some x;
      delta conjoint suite
  | _ -> ()
```

Le parcours prend un temps linéaire en la longueur du chemin. Le tableau peut être provisoirement dissymétrique pendant la mise à jour ; seule sa valeur finale est utilisée.

### Q24
> [!INDICATION]
> Partir du noir libre : quel est le statut de la première arête ? Ensuite la couleur de départ de chaque pas fixe son sens.

> [!INDICATION]
> Vérifier séparément la condition d'alternance et la condition « sans sommet répété ».

#### Solution

En partant d'un noir libre, la première arête d'un chemin augmentant est hors couplage et va du noir vers le blanc. La deuxième, si elle existe, appartient au couplage et va du blanc vers le noir. Ces statuts se répètent : toutes les arêtes ont exactement le sens défini dans $G_C$.

Inversement, un pas orienté depuis un noir utilise nécessairement une arête hors couplage, un pas depuis un blanc son arête de couplage. **Si le chemin est élémentaire**, on a donc un chemin alternant ; les deux extrémités étant libres, il est augmentant.

La réserve est utile avec le vocabulaire du texte, qui distingue chemin et chemin élémentaire. Dans le rectangle

```text
s a b
t d c
```

prendre $s$ noir et $C=\{a-b,c-d\}$. On peut aller de $s$ à $a$ et parcourir le cycle orienté $a,b,c,d,a$. On suit ensuite $a,b,c,d,t$. Cette suite orientée n'est pas un chemin augmentant au sens de l'énoncé, car elle répète des sommets. Pour la **recherche d'existence** cela ne change rien : un plus court trajet orienté entre les deux ensembles de sommets libres ne comporte pas de boucle.

### Q25
> [!INDICATION]
> Construire les listes de *successeurs*. Commencer par le cas blanc, où il y a très peu de possibilités.

#### Solution

D'un blanc libre il ne part aucun arc. D'un blanc apparié il part un arc vers son conjoint. D'un noir il part des arcs vers tous ses voisins, à la seule exception de son conjoint éventuel.

`Array.init r f` construit le tableau des `f x` pour les indices de 0 à `r - 1`. `List.filter p l` conserve, dans leur ordre, les éléments de `l` satisfaisant `p`.

```ocaml
let oriente (c : couplage) : int list array =
  Array.init (Array.length c.graphe) (fun x ->
    if x < c.p then
      (match c.conjoint.(x) with
       | None -> c.graphe.(x)
       | Some z -> List.filter (fun y -> y <> z) c.graphe.(x))
    else
      match c.conjoint.(x) with
      | None -> []
      | Some n -> [n])
```

La construction parcourt les sommets et au plus toutes les listes de voisinage : $O(r+|A|)$ opérations.

### Q26
> [!INDICATION]
> Un parcours en largeur n'a pas besoin d'une source unique. Comment représenter la couche de distance nulle ?

> [!INDICATION]
> L'enregistrement demande toutes les distances, pas seulement celle du premier blanc libre rencontré.

#### Solution

L'argument de Q24 sur l'orientation vaut pour tout chemin alternant issu d'un noir libre, même si son dernier sommet est apparié. Réciproquement, un plus court chemin orienté depuis les noirs libres est élémentaire et alterne donc au sens du sujet.

On insère **tous les noirs libres** dans la file avec distance 0. Si l'on atteint pour la première fois `y` depuis `x`, son étiquette est celle de `x` plus 1. En effet, le premier accès à un sommet a lieu depuis la couche la plus proche qui puisse le précéder. Les sommets non atteints gardent `max_int`. `List.iter f l` applique successivement `f` à chaque élément de `l`.

```ocaml
let est_libre (c : couplage) (x : int) : bool =
  match c.conjoint.(x) with None -> true | Some _ -> false

let distance (c : couplage) : distance =
  let r = Array.length c.graphe in
  let go = oriente c in
  let d = Array.make r max_int in
  let f = Queue.create () in
  for x = 0 to c.p - 1 do
    if est_libre c x then begin
      d.(x) <- 0;
      Queue.push x f
    end
  done;
  while not (Queue.is_empty f) do
    let x = Queue.pop f in
    List.iter (fun y ->
      if d.(y) = max_int then begin
        d.(y) <- d.(x) + 1;
        Queue.push y f
      end) go.(x)
  done;
  let m = ref max_int in
  for y = c.p to r - 1 do
    if est_libre c y && d.(y) < !m then m := d.(y)
  done;
  { d = d; dmin = !m }
```

D'après Q24, la distance d'un blanc libre atteint mesure la longueur d'un chemin augmentant. Le minimum donne `dmin`. S'il n'y a pas de noir libre ou pas de blanc libre accessible, `dmin` reste égal à `max_int`. Le parcours entier est en $O(r+|A|)$.

> [!PIEGE]
> Ne pas additionner 1 à la sentinelle `max_int`. Ici seuls les sommets déjà découverts sont extraits de la file.

### Q27
> [!INDICATION]
> Conserver le graphe orienté tel quel et filtrer ses arcs au moment de les emprunter. Que doit valoir la distance du successeur ?

> [!INDICATION]
> Fixer si `w` contient déjà `x` ou non, puis respecter cette convention au premier appel et dans l'exception.

#### Solution

Au premier emplacement de la fonction `ensemble_hc`, on convient que `w` contient en ordre inverse les sommets **précédant** `x`. On peut donc étendre le préfixe en temps constant avec `x :: w`. Si le dernier sommet est un blanc libre à la bonne distance, `renverse` rétablit l'ordre du chemin en déplaçant chaque tête de liste en tête de l'accumulateur.

```ocaml
if not visite.(x) then begin
  visite.(x) <- true;
  let wx = x :: w in
  if x >= c.p && est_libre c x && dist.d.(x) = dist.dmin then begin
    let rec renverse l acc =
      match l with
      | [] -> acc
      | y :: suite -> renverse suite (y :: acc)
    in
    raise (Chemin (renverse wx []))
  end;
  if dist.d.(x) < dist.dmin then
    List.iter (fun y ->
      if dist.d.(y) = dist.d.(x) + 1 then chemin y wx) go.(x)
end
```

Chaque pas parcourt une couche supplémentaire : il n'y a pas de cycle dans la partie explorée. Si l'exception remonte, tous les sommets du chemin sont déjà marqués, donc indisponibles pour les chemins suivants. Si un appel revient normalement après exploration, il n'existe plus de prolongement admissible depuis ce sommet.

### Q28
> [!INDICATION]
> Où intercepter l'exception pour abandonner les autres branches issues de la même source, mais continuer avec les sources suivantes ?

#### Solution

L'interception se fait dans la boucle sur les noirs libres. On démarre avec un préfixe vide ; `chemin` ajoutera lui-même la source. La dernière instruction du squelette, `!ensemble`, renvoie la liste après cette boucle.

```ocaml
for x = 0 to c.p - 1 do
  if dist.dmin <> max_int && est_libre c x && not visite.(x) then
    try chemin x [] with Chemin w -> ensemble := w :: !ensemble
done;
```

Si `dmin` est finie, tout préfixe d'un plus court chemin augmentant réalise la distance de son dernier sommet. Sinon on pourrait raccourcir le trajet orienté jusqu'au blanc libre. Un tel chemin figure donc en entier dans $G_{\mathrm{HK}}$ et la recherche en trouve au moins un.

Il est inutile de reprendre au même sommet après un succès : ce sommet appartient au chemin que l'on vient de réserver. Il est aussi inutile d'effacer les marques des recherches infructueuses. Lorsqu'elles ont épuisé tous les successeurs utilisables d'un sommet, aucune suppression ultérieure de sommets ne peut y faire apparaître un nouveau chemin. Chaque liste de successeurs est ainsi explorée au plus une fois par phase.

> [!PIEGE]
> Cette recherche gloutonne donne une famille **maximale** : on ne peut plus lui ajouter un chemin disjoint. Elle n'est pas nécessairement de **cardinal maximum**, malgré les mots « le plus grand ensemble ». Sur la ligne $b_1-n_1-b_2-n_2$ avec couplage vide, le choix de $n_1-b_2$ empêche de prendre deux arêtes disjointes. La maximalité est la propriété utilisée dans la phase de Hopcroft-Karp.

### Q29
> [!INDICATION]
> Quel est le couplage initial le plus facile à construire ? Quelle valeur de `dmin` constitue le certificat d'arrêt ?

> [!INDICATION]
> Pour justifier « maximum », imaginer un autre couplage strictement plus grand et superposer les deux.

#### Solution

On part du tableau rempli de `None`. Tant qu'il existe des chemins augmentants, la recherche précédente en trouve au moins un ; dans une même phase ils n'ont aucun sommet en commun. Inverser le premier ne modifie donc pas le statut des arêtes du second. On recalcule les distances **après la phase** car le sens des arcs a alors changé.

```ocaml
let couplage_maximum (g : int list array) (p : int) : int option array =
  let c = { graphe = g; p = p;
            conjoint = Array.make (Array.length g) None } in
  let rec phase () =
    let dist = distance c in
    if dist.dmin = max_int then c.conjoint
    else begin
      let chemins = ensemble_hc c dist in
      List.iter (delta c.conjoint) chemins;
      phase ()
    end
  in
  phase ()
```

**Terminaison et coût.** Chaque chemin augmente le cardinal de 1. Il ne peut donc y avoir plus de $\lfloor r/2\rfloor$ phases d'augmentation. Une phase prend $O(r+|A|)$ : orientation, parcours en largeur, puis parcours en profondeur avec marques conservées ; les chemins restitués ont en tout au plus $r$ sommets. On obtient déjà la borne polynomiale $O(r(r+|A|))$, donc $O(r^2)$ sur un terrain de degré au plus quatre, sans avoir besoin d'une estimation plus fine du nombre de phases.

**Optimalité.** Le bon énoncé de Berge est « maximum **en cardinalité** si et seulement s'il n'y a pas de chemin augmentant ». En effet, si $D$ est un couplage plus grand, les arêtes de $D\mathbin{\Delta}C$ forment des chemins et des cycles alternés : chaque sommet a au plus une incidence de chaque couplage. Les cycles sont équilibrés ; au moins un chemin a donc une arête de plus de $D$ que de $C$. Il débute et finit par une arête de $D$ et ses extrémités sont libres pour $C$. C'est précisément ce que l'arrêt exclut. Le tableau renvoyé donne une disposition optimale des voitures ; son nombre de valeurs `Some`, divisé par deux, donne le nombre de voitures.

## II – Remplir une casse avec le maximum de camions

On passe de la recherche d'un optimum à une question oui/non : « peut-on atteindre ce seuil ? » Pour prouver la difficulté, on choisira le seuil **avant** de chercher une disposition, de façon que l'atteindre force chaque partie du terrain à être utilisée au maximum.

### Q30
> [!INDICATION]
> Séparer trois notions : vérifier une réponse positive, transformer une instance d'un autre problème, réunir les deux propriétés.

#### Solution

Un problème de décision appartient à **NP** s'il existe un algorithme déterministe de vérification en temps polynomial et une borne polynomiale sur la longueur des certificats, avec la propriété suivante : pour une instance positive, il existe au moins un certificat accepté dans cette borne ; pour une instance négative, aucun certificat ainsi borné n'est accepté. La taille de référence est la longueur de l'instance encodée.

Une réduction polynomiale d'un problème $P$ vers un problème $Q$ calcule, en temps polynomial, une instance du second à partir de toute instance du premier, en conservant la réponse. **NP-difficile** veut dire que tout problème de NP se réduit au problème considéré. Par composition, il suffit de réduire vers lui un problème déjà NP-difficile. **NP-complet** ajoute l'appartenance à NP.

> [!PIEGE]
> Donner un vérificateur ne prouve pas la difficulté. Réduire le *nouveau* problème à SAT ne prouverait pas non plus sa NP-difficulté : le sens de la flèche compte.

### Q31
> [!INDICATION]
> Une liste de bons points de départ ne suffit pas. Quelles conditions faut-il tester sur chacune des trois cases ?

> [!INDICATION]
> Utiliser un même tableau pour représenter les obstacles fixes et les cases déjà réservées, sans altérer l'entrée.

#### Solution

Le vérificateur doit refuser une mauvaise longueur de liste. Pour chaque camion, il examine les trois positions dans la direction annoncée : indices licites, présence sur le terrain, absence de recouvrement. Sur une **copie des lignes** du terrain, mettre une case à `false` la rend indisponible pour la suite.

`Array.map Array.copy t` construit un nouveau tableau en copiant chaque ligne de `t`. `List.for_all place lst` vérifie les placements dans l'ordre et s'arrête au premier échec.

```ocaml
let est_valide (t : terrain) (n : int) (lst : camion list) : bool =
  if List.length lst <> n then false
  else
    let libre = Array.map Array.copy t in
    let place v =
      let di, dj =
        match v.d with Horizontal -> 0, 1 | Vertical -> 1, 0
      in
      let rec marque k =
        if k = 3 then true
        else
          let i = v.i + k * di in
          let j = v.j + k * dj in
          if i < 0 || i >= Array.length libre ||
             j < 0 || j >= Array.length libre.(i) || not libre.(i).(j)
          then false
          else begin
            libre.(i).(j) <- false;
            marque (k + 1)
          end
      in
      marque 0
    in
    List.for_all place lst
```

Le court-circuit de `||` garantit que les indices sont vérifiés avant l'accès correspondant. Si une pose échoue après avoir marqué une ou deux cases, il est inutile de les restaurer : le verdict est déjà négatif et le tableau est local.

> [!PIEGE]
> `Array.copy t` seul ne copierait que le tableau de lignes. Une affectation dans l'une de ces lignes modifierait encore le terrain de l'appelant.

### Q32
> [!INDICATION]
> Le vérificateur demande exactement `n` camions, tandis que le problème dit « au moins ». Justifier l'équivalence et contrôler la longueur du certificat si `n` est écrit en binaire.

#### Solution

Si $n<0$, la disposition vide satisfait déjà le seuil et le certificat vide suffit.

Supposons désormais $n\ge 0$. Si une disposition contient plus de $n$ camions, on peut en retirer pour en conserver exactement $n$. Une liste acceptée en Q31 certifie donc bien une instance positive et toute instance positive possède une telle liste.

Si $n$ dépasse le tiers du nombre de cases du terrain, aucune instance positive n'est possible. Dans le cas utile, la liste a donc une longueur bornée par la taille de l'entrée ; chaque enregistrement contient deux coordonnées de taille logarithmique dans les dimensions de la grille et une direction. Le certificat est bien de taille **polynomiale**, même quand on ne mesure pas la taille de l'entier par sa valeur. La vérification demande la copie de la grille et trois contrôles par camion. **3CASSE appartient à NP.**

### Q33
> [!INDICATION]
> Lister les triples de cases consécutives en ligne et en colonne. Chercher une case commune à tous ces triples.

#### Solution

Le gadget a une barre de cinq cases et, sous sa case du milieu, une branche verticale de deux cases : sept cases en tout. Tous les triples horizontaux utilisent le milieu, et l'unique triple vertical également. Il est donc impossible de poser deux camions appartenant à ce gadget, quelles que soient les protrusions.

Il reste à caractériser la possibilité d'en poser un :

- si $a$ est libre, le triple horizontal le plus à gauche convient sans utiliser $b$ ni $c$ ;
- si $b$ est libre, le triple horizontal le plus à droite convient sans utiliser $a$ ni $c$ ;
- si $c$ est libre, le vertical convient sans utiliser $a$ ni $b$.

Si aucun port n'est libre, les trois triples horizontaux sont bloqués par $a$ ou $b$, et le vertical par $c$. On a exactement la condition **$a\lor b\lor c$**. La possibilité de ne poser aucun camion existe toujours.

### Q34
> [!INDICATION]
> Lorsque l'entrée est indisponible, combien reste-t-il de cases pour les deux camions ? Lorsque l'entrée est libre, choisir à quelle extrémité laisser le trou.

#### Solution

Appelons 0 la case $a$ et 6 la case $b$. Si un camion extérieur occupe 0, les deux camions du gadget doivent paver entièrement les six autres cases. La seule possibilité est de couvrir 1–3 puis 4–6. Le dernier camion occupe $b$ : le gadget suivant reçoit une protrusion, donc **faux**.

Si 0 est disponible, on peut couvrir 0–2 et 3–5. La case $b$ n'est pas occupée par l'émetteur, donc le gadget suivant reçoit **vrai**.

> [!METHODE]
> La propriété est dissymétrique : « faux impose faux ; vrai permet vrai ». On ne prétend pas que toute disposition à entrée vraie laisse la sortie vraie. Pour décoder une solution, on utilisera « sortie vraie implique entrée vraie ».

### Q35
> [!INDICATION]
> Quand le camion du bas est interdit, combien de camions horizontaux peuvent encore tenir ? Examiner ensuite les cases laissées en haut par un placement vertical.

#### Solution

Notons les trois rangées, de haut en bas, comme sur cette transcription :

```text
  o o o b
  o
o o a
```

Si $a$ est interdite, il n'y a plus de triple horizontal en bas. La barre du haut, de longueur 4, ne pourrait pas fournir à elle seule les deux camions. Il faut donc utiliser le vertical qui passe par sa première case. En haut, il ne reste qu'un triple, finissant en $b$. Les deux placements sont compatibles et **la sortie est nécessairement fausse**.

Si $a$ est libre, utiliser les trois cases du bas et les trois premières cases de la barre du haut. Il y a bien deux camions et aucun n'empiète sur $b$ : **la sortie peut être vraie**. La présence de huit cases borne par ailleurs la capacité du gadget à deux.

### Q36
> [!INDICATION]
> Pour la nécessité, supposer une entrée bloquée et *une seule* sortie épargnée. Reste-t-il une marge de cases non couvertes ?

> [!INDICATION]
> Regarder alors les deux cases situées immédiatement au-dessus de $a$, dans sa colonne. Pour la construction inverse, exploiter les longues colonnes latérales.

#### Solution

Utilisons la colonne de $a$ comme colonne 0. En haut (ligne 0), le bras gauche va de $-4$ à $-1$, le droit de 1 à 4. La ligne 1 n'a que les colonnes latérales $-1,1$ ; les lignes 2 et 3 ont les trois colonnes $-1,0,1$ ; la ligne 4 porte $a$.

Il y a 17 cases. Avec $a$ inaccessible et $b$ non utilisée par le gadget, cinq camions devraient couvrir les **15 autres cases sans trou**. En particulier, les cases $(2,0)$ et $(3,0)$ devraient être couvertes. Aucun triple vertical ne peut les couvrir sans $a$ : la ligne 1 n'a pas de centre. On force donc les deux triples horizontaux des lignes 2 et 3. Mais alors, sur la ligne 1, aucune des deux cases latérales n'appartient encore à un triple utilisable. C'est impossible. Le même argument, réfléchi, s'applique à $c$. **À entrée fausse, les deux sorties doivent être occupées par le diviseur.**

Voici deux placements qui vérifient également l'atteignabilité du quota :

| Entrée | Deux camions en haut | Trois autres camions | Ports de sortie |
|---|---|---|---|
| Fausse | trois cases extérieures de chaque bras | colonnes $-1$ et 1 des lignes 0 à 2, puis triple horizontal ligne 3 | $b,c$ occupés |
| Vraie | trois cases intérieures de chaque bras | colonnes $-1$ et 1 des lignes 1 à 3, puis colonne 0 des lignes 2 à 4 | $b,c$ libres |

Le second placement autorise deux gadgets différents à utiliser chacun un port libre, tout en garantissant que les cinq camions du diviseur sont déjà placés.

### Q37
> [!INDICATION]
> Chercher séparément un majorant et un témoin. Pour le majorant, suivre le contour extérieur entre les clauses, puis la liaison intérieure et le branchement inférieur.

> [!INDICATION]
> Pour construire le témoin, choisir une valuation qui permette aux deux clauses d'utiliser leur branche verticale ; remonter ensuite les fils en fixant la phase des triples.

#### Solution

Une borne par l'aire globale ne tient pas compte des cases que certains gadgets doivent perdre. La bonne borne additionne leurs **capacités**. Depuis la clause gauche, la branche extérieure part de $x$ par une verticale de 7 cases, traverse un décalage de Q35, monte sur une droite de 4 cases, traverse la barre supérieure de 7 cases, redescend sur 4 cases, traverse le second décalage et finit sur une verticale de 7 cases. Son quota est

$$
2+2+1+2+1+2+2=12.
$$

La branche intérieure part de $z$ et décrit un U renversé, avec des segments de 4, 7 et 4 cases : quatre camions. En bas, le diviseur en admet cinq. Il reste les deux clauses, un camion chacune. **Borne supérieure : $12+4+5+2=23$.** Les cases de jonction sont partagées, mais chaque camion entier relève d'un seul gadget ; on n'a donc oublié aucun camion dans la majoration.

Prenons **$x=y=z=\mathrm{vrai}$**. Les sorties du diviseur de $y$ sont laissées disponibles pour les deux clauses. Pour $x$ et $z$, on laisse les ports libres à gauche et l'on occupe les ports opposés à droite. Voici une réalisation complète, où une même majuscule désigne les trois cases d'un camion. `.` signifie « dans le terrain, non occupée » ; `-` signifie « hors terrain ».

```text
----EFFFGGG---
----E-----H---
----E-----H---
-CDDD---.IH---
-C-------I----
.CA------IJJJ-
--A---------K-
--A---------K-
--B-MNNNOOO-K-
--B-M-----P-L-
--B-M-----P-L-
-..V..---.PWL.
---V-------W--
---VQQQ-RRRW--
------S-T-----
------SUT-----
------SUT-----
-------U------
```

Pour lire le certificat : `A` à `L` forment la liaison extérieure, `M` à `P` la liaison intérieure, `Q` à `U` le diviseur, `V` et `W` les clauses. En particulier, `V` et `W` sont verticaux ; à droite la clause est satisfaite par $y$ malgré les deux ports des littéraux négatifs bloqués. Les 23 triples sont disjoints, donc **le majorant est atteint**.

### Q38
> [!INDICATION]
> Quel seuil interdit de perdre un camion dans un gadget pour en gagner ailleurs ? Pour la réciproque, suivre en arrière un port de clause effectivement utilisable.

> [!INDICATION]
> Une variable doit offrir des signaux compatibles pour ses deux signes. Essayer une barre qui laisse un trou à une extrémité ; en cas d'occurrences nombreuses, penser à des copies contraintes de prendre la même valeur.

#### Solution

Il faut produire, à partir d'une formule $\varphi$ de Planar 3SAT, **un terrain et un entier**, sans connaître de solution de $\varphi$. On décrit d'abord l'encodage logique, puis le contrôle de la taille de la construction.

**1. Préparer les occurrences.** Dans un dessin planaire d'incidence, une variable peut avoir beaucoup de voisins, et ses occurrences positives et négatives ne sont pas nécessairement groupées. On remplace une variable ayant $k\ge2$ occurrences par des copies $u_1,\ldots,u_k$ rangées sur un petit cercle dans l'ordre des fils qui arrivaient à la variable. Chacune conserve un seul fil original et le signe de son occurrence. Entre voisines du cercle on insère les implications

$$
u_i\Rightarrow u_{i+1}
$$

avec retour de la dernière à la première. Si l'une des copies est vraie, tout le cercle est vrai ; sinon elles sont toutes fausses. Cela préserve donc exactement la satisfiabilité. Chaque copie a désormais trois occurrences : une positive et une négative pour les implications, plus l'originale. Le cercle ne croise aucun fil d'une autre variable. Une variable à une seule occurrence n'a besoin d'aucun cercle.

**2. Organiser les sélecteurs de valeurs.** Sur une barre de quatre cases avec un camion, l'émetteur peut laisser libre l'extrémité gauche ou l'extrémité droite, mais pas les deux. C'est le choix élémentaire entre un littéral et son opposé. On peut ne pas connecter un port inutilisé.

Pour les trois occurrences d'une copie, il faut offrir **deux ports du signe répété et un port de l'autre signe**. On peut combiner l'idée du sélecteur avec le diviseur de Q36. Voici un module explicite qui facilite aussi le raccordement : prolonger vers le bas la tige issue de $a$ par trois cases, jusqu'au nouveau port $a'$. Les ports $b,c$ restent en haut et portent le signe répété ; $a'$ porte le signe opposé. La tige allongée permet de raccorder $a'$ par le côté, à distance des bras du diviseur.

Ce module de 20 cases a un quota de six camions. Pour le vérifier, on part du tableau de Q36 :

- pour rendre $b,c$ disponibles, utiliser les cinq camions de la seconde ligne du tableau, qui couvrent $a$, et ajouter le camion des trois cases neuves ;
- pour rendre $a'$ disponible, utiliser les cinq camions de la première ligne, qui évitent $a$, et ajouter le camion couvrant $a$ et les deux premières cases neuves.

Il faut surtout exclure un placement qui rendrait disponibles des signes opposés. Si $a'$ et $b$ sont tous deux évités par les six camions du module, les 18 cases restantes sont **toutes** occupées. À l'extrémité de la tige, comme $a'$ est interdite, la dernière case à couvrir force le camion sur $a$ et les deux premières cases neuves.

Une fois ce camion retiré, il faudrait placer cinq camions dans le diviseur original en évitant $a$ et $b$ : contradiction par Q36. De même avec $c$. Ainsi, même si un placement gaspille un signal vrai, **tous les ports qu'il laisse disponibles correspondent à des littéraux simultanément vrais pour un choix de la variable**.

**3. Raccorder les clauses.** Une clause ternaire est le gadget de Q33. Pour une clause binaire d'implication, supprimer la branche verticale et conserver la barre de cinq cases : elle admet un camion exactement si au moins l'un des deux ports intérieurs est libre. Une éventuelle clause unitaire demanderait simplement un triple avec un port obligatoire.

Les fils droits à $3h+1$ cases ont quota $h$ : en bloquant la première case, on force l'occupation de toute la suite ; en la laissant libre, on peut épargner la dernière. Deux directions successives peuvent se rejoindre à angle droit. Q35 traite le défaut d'alignement : un de ces gadgets fait progresser de deux cases dans la direction du fil et de deux transversalement. Avec deux gadgets réfléchis l'un par rapport à l'autre, séparés par un tronçon droit, les translations latérales se compensent. La progression longitudinale vaut alors 4 de plus qu'un multiple de 3. Avec zéro, une ou deux paires, on obtient tous les résidus nécessaires. Il suffit donc de dilater un tracé rectiligne sur grille pour disposer de tronçons assez longs et de couloirs séparés. On raccorde transversalement les extrémités, sans juxtaposer de cases de couloirs étrangers : les triples de cases alignées appartiennent chacun à un seul gadget.

**4. Contrôler le coût du dessin.** Dans l'utilisation ordinaire de la réduction, on suit un tracé planaire sur grille de taille polynomiale. Il importe que la réduction ne demande pas un terrain de taille exponentielle et qu'elle fonctionne aussi quand le dessin n'est pas joint à la formule. Voici, pour ce dernier point, une construction élémentaire de présentation logique planaire de taille polynomiale. Elle évite de faire appel à un théorème de dessin de graphes.

- Réserver une rangée horizontale et une colonne verticale par occurrence. À gauche, regrouper les rangées par variable ; en bas, regrouper les colonnes par clause. Acheminer chaque occurrence vers la droite sur sa rangée puis vers le bas sur sa colonne. Pour $m$ occurrences il y a $O(m^2)$ emplacements et au plus autant de croisements.
- On n'autorise **aucun croisement physique de deux fils de camions**. Au niveau de la formule, remplacer chaque croisement du dessin auxiliaire par un petit réseau planaire. Une valeur $u$ entre par l'ouest, $v$ par le nord. Au centre on calcule le ou exclusif $s=u\oplus v$.

  Les copies des entrées longent les bords nord-est pour $v$ et sud-ouest pour $u$. Comme le ou exclusif est l'addition modulo 2, on retrouve $s\oplus v=u$ à l'est et $s\oplus u=v$ au sud, sans croisement.

- Pour réaliser un ou exclusif avec des clauses planaires, on utilise quatre portes NAND, chacune donnant la négation du « et » de ses entrées. Avec $u,v$ en haut, calculer $g=u\mathbin{\mathrm{NAND}}v$ au milieu. Placer $e=u\mathbin{\mathrm{NAND}}g$ à gauche et $f=v\mathbin{\mathrm{NAND}}g$ à droite. En bas, la sortie $e\mathbin{\mathrm{NAND}}f$ vaut $(u\lor v)\land g$.

  Elle est donc vraie quand au moins une des entrées est vraie et qu'elles ne le sont pas toutes les deux. Le dessin en losange laisse les trois terminaux accessibles de l'extérieur.

  Une NAND de résultat $z$ et d'entrées $u,v$ est définie par les trois clauses suivantes.

  $$
  (\neg u\lor\neg v\lor\neg z)\land(u\lor z)\land(v\lor z).
  $$

  Dans le triangle des trois variables, la première clause se place au centre et les deux autres sur les côtés aboutissant à $z$. Si deux extrémités de fil portent des noms distincts, on exprime leur égalité par les deux implications opposées, de part et d'autre du fil.

On a ainsi un tracé **explicitement construit** d'une formule équivalente en satisfiabilité, avec des blocs fixes et un nombre polynomial de liaisons de longueur polynomiale. On applique la séparation en copies du point 1, puis les remplacements des points 2 et 3 dans des voisinages et couloirs réservés. Une zone à $k$ ports demande de la place polynomiale en $k$ ; toutes les autres formes locales sont de taille bornée, hors longueurs des fils. La grille explicite et le seuil sont donc calculables en temps polynomial. Cette construction auxiliaire n'est pas nécessaire si l'on part déjà d'une présentation planaire convenablement tracée.

**5. Fixer le seuil et prouver l'équivalence.** Soit $T$ la somme des quotas des sélecteurs, fils, décalages et clauses, avec un camion par clause. Chaque quota est une borne supérieure locale et chaque camion appartient à un seul gadget : **on ne peut dépasser $T$**.

- Si la formule est satisfiable, choisir le mode de chaque sélecteur selon la valuation. Dans chaque fil, réaliser la transmission fidèle : entrée bloquée, on évite cette entrée et l'on occupe la sortie ; entrée disponible, on peut épargner la sortie. Les choix sont compatibles aux jonctions. Chaque clause a au moins un port utilisable ; elle place son camion sans bloquer un camion déjà posé. On atteint $T$.
- Si l'on place au moins $T$ camions, chaque gadget est à son quota. Toute clause contient un camion et a donc reçu au moins un signal vrai. En remontant le fil de ce port, on ne peut rencontrer de signal faux, puisqu'à quota atteint un fil ne peut transformer faux en vrai. Le port source était disponible. Pour chaque sélecteur, choisir une valeur compatible avec tous ses ports disponibles ; le point 2 garantit son existence. Chaque clause a ainsi un littéral vrai. Les clauses d'implication imposent la cohérence des copies, d'où une valuation de la formule initiale.

La sortie de la réduction est le couple **(terrain construit, $T$)**. On a réduit un problème NP-complet à 3CASSE, qui appartient lui-même à NP par Q32. **3CASSE est donc NP-complet.**

> [!METHODE]
> Dans une réduction par remplissage, distinguer trois affirmations : la somme des quotas est un majorant, une solution logique permet de l'atteindre, et tout placement qui l'atteint permet de lire une solution logique. Cette dernière affirmation explique pourquoi il fallait des transmissions *forcées* pour les entrées fausses.

## Bilan

- **Structures en C :** écrire l'invariant de représentation *et* la règle de propriété. Une file peut oublier un pointeur sans détruire l'objet ; une table propriétaire ne le peut pas.
- **Parcours en largeur :** dans A, les sources et les arcs sont des configurations et des coups ; dans B, la couche initiale contient tous les noirs libres et les arcs codent l'alternance. Dans les deux cas, la première découverte détermine une distance minimale.
- **Couplage :** un chemin augmentant ne se contente pas d'ajouter une paire locale ; il autorise la réaffectation de conjoints. C'est ce qui sépare le maximum d'un choix glouton bloqué trop tôt.
- **Complexité :** savoir vérifier une proposition, la trouver et prouver qu'il est difficile de la trouver sont trois tâches différentes. La liste des camions sert à la première ; le sens de la réduction et la saturation des gadgets établissent la troisième pour le problème de décision.
