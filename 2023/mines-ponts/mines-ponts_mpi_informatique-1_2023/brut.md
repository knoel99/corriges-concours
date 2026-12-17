# Mines-Ponts MPI — Informatique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3cde7dbfdb217b7f72de922211f1b95ce529c873#diff-4e0afd5dbd468324908da89875d5c5699394d0f7c01e832d9e7b0098a88d7e57) |

## Partie I — Représentation binaire gauche des entiers naturels

On note $w_i=2^{i+1}-1$ le poids du rang $i$, avec $w_{-1}=0$. Les opérations sur les entiers, notamment les décalages, suivent le modèle de coût unitaire de l'épreuve.

### 1.1. Mise en place

### Q1
#### Solution

Le mot gauche formé d'un 1 suivi de $c$ zéros vaut $w_c$. Or $2^{c+1}-1$ est la somme des puissances de 2 de rangs 0 à $c$. Sa représentation standard est donc **un mot de $c+1$ chiffres 1**.

Le mot gauche formé d'un 2 suivi de $c$ zéros vaut $2w_c$. Multiplier par 2 décale l'écriture standard d'un rang : on obtient **$c+1$ chiffres 1 suivis d'un chiffre 0**. Ces écritures s'entendent à d'éventuels zéros initiaux près.

### Q2
#### Solution

Posons $M_0=0$. Montrons par récurrence que $M_N=2^{N+1}-2$. Sous l'hypothèse de récurrence, la valeur maximale sur les $N-1$ rangs inférieurs est $M_{N-1}=w_{N-1}-1$.

- Si le chiffre de rang $N-1$ est 0, la valeur ne dépasse pas $M_{N-1}$.
- S'il est 1, elle ne dépasse pas $w_{N-1}+M_{N-1}$, strictement inférieur à $2w_{N-1}$.
- S'il est 2, tous les chiffres inférieurs sont nuls et la valeur est exactement $2w_{N-1}$.

Cette dernière écriture est autorisée. Ainsi,
$$\boxed{M_N=2^{N+1}-2}$$
et sa représentation gauche est **2 suivi de $N-1$ zéros**.

### Q3
#### Solution

Pour $m>0$, soit $i$ la position du chiffre de plus fort poids d'une représentation. Si ce chiffre vaut 1, la valeur est comprise entre $w_i$ et $w_i+M_i=2w_i-1$. S'il vaut 2, la valeur est $2w_i$. Dans les deux cas,
$$w_i\le m<w_{i+1},$$
car $w_{i+1}=2w_i+1$. Ces intervalles étant disjoints, **la position $i$ est déterminée par $m$**. À cette position, **le chiffre vaut 2 si et seulement si $m=2w_i$**, et vaut 1 sinon.

Si $m=0$, tous les chiffres sont nuls ; la définition du sujet donne la position 0 et le chiffre 0 dans les deux représentations.

### Q4
#### Solution

Raisonnons par récurrence forte sur la longueur, le mot de longueur nulle étant unique. Pour zéro, seule l'écriture entièrement nulle convient. Pour un entier non nul, deux représentations ont, d'après Q3, les mêmes zéros initiaux puis le même chiffre $d$ à la même position $i$. Leurs suffixes de longueur $i$ sont des représentations gauches de $m-dw_i$. Comme $i<N$, ils sont égaux par hypothèse de récurrence. **Les deux mots sont donc identiques.**

### Q5
#### Solution

Pour `p = g.position`, les invariants nécessaires et suffisants sont :

- `p == -1` ou `0 <= p && p < N` ;
- si `p >= 0`, alors `g.chiffres[p]` vaut `true` et `g.chiffres[i]` vaut `false` pour tout $i<p$ dans le tableau.

Le chiffre de rang $i$ est la valeur 0 ou 1 du booléen, augmentée de 1 si $i=p$. Quand `p == -1`, tous les tableaux de booléens conviennent.

En C standard, on peut déclarer `enum { N = 8 };` à la place de `const int N = 8;` pour que la taille du tableau membre de `rg` soit une expression constante entière.

### Q6
#### Solution

```c
int poids(int h) {
    if (h == -1) return 0;
    int puissance = 1 << h;
    return puissance + (puissance - 1);
}

int rg_to_int(rg g) {
    int m = 0;
    for (int i = 0; i < N; i = i + 1) {
        if (g.chiffres[i]) {
            int d = (i == g.position) ? 2 : 1;
            m = m + d * poids(i);
        }
    }
    return m;
}
```

### 1.2. Incrémentation et décrémentation

### Q7
#### Solution

Sans chiffre 2, le chiffre de rang 0 passe de 0 à 1 ou de 1 à 2. L'éventuel 2 est unique et n'a aucun chiffre à sa droite. La valeur augmente de $w_0=1$.

Avec un 2 au rang $p<N-1$, les chiffres de rang inférieur à $p$ sont déjà nuls. Le rang $p$ est mis à zéro et le rang $p+1$, auparavant à 0 ou 1, est augmenté de 1. Si un nouveau 2 apparaît, tous ses rangs inférieurs sont bien nuls. La variation de valeur est
$$w_{p+1}-2w_p=1.$$

**L'invariant est conservé et $m'=m+1$ pour $m<M_N$.** Si $p=N-1$, on a $m=M_N$ : le rang à augmenter n'existe pas. L'algorithme de la figure 2 n'est pas défini dans ce cas à largeur fixée.

### Q8
#### Solution

```c
bool rg_incr(rg *s) {
    int p = s->position;
    if (p == N - 1) return false;

    int q = p + 1;
    if (p >= 0) s->chiffres[p] = false;
    s->position = s->chiffres[q] ? q : -1;
    s->chiffres[q] = true;
    return true;
}
```

Si `p == -1`, le rang `q` est bien 0. Le test de débordement précède toute modification.

### Q9
#### Solution

La position de l'unique 2 est disponible sans recherche. L'algorithme consulte ou modifie un nombre borné de champs : **$\Theta(1)$ dans le pire cas**. Avec un tableau de $N$ chiffres binaires standard, la retenue peut traverser une suite de $N-1$ chiffres 1 avant d'atteindre un 0 : **$\Theta(N)$ dans le pire cas**.

### Q10
#### Solution

Soit $j$ le premier rang non nul, s'il existe. On diminue son chiffre d'une unité. Si $j>0$, on place un 2 au rang $j-1$ puisque $2w_{j-1}=w_j-1$. Au rang $j$, le chiffre reste non nul exactement s'il valait 2. Aucun autre rang ne pouvait porter un 2.

```c
bool rg_decr(rg *s) {
    int j = s->position;
    if (j == -1) {
        j = 0;
        while (j < N && !s->chiffres[j]) j = j + 1;
        if (j == N) return false;
    }

    s->chiffres[j] = (s->position == j);
    s->position = j - 1;
    if (j > 0) s->chiffres[j - 1] = true;
    return true;
}
```

Pour $j=0$, on retire seulement une unité et `position` devient `-1`.

## Partie II — Arbres binaires parfaits

### 2.1. Opérations sur les arbres binaires

### Q11
#### Solution

```c
int hauteur(arb a) {
    if (a == NULL) return -1;
    int hg = hauteur(a->fils_g);
    int hd = hauteur(a->fils_d);
    return 1 + (hg > hd ? hg : hd);
}
```

### Q12
#### Solution

```c
arb noeud(int v, arb ag, arb ad) {
    arb a = malloc(sizeof *a);
    assert(a != NULL);
    a->valeur = v;
    a->fils_g = ag;
    a->fils_d = ad;
    return a;
}
```

### 2.2. Arbres parfaits

### Q13
#### Solution

Pour un arbre non vide, notons $u_d$ le nombre de nœuds à la profondeur $d$. La racine donne $u_0=1$. À toute profondeur $d<n$, chaque nœud a deux fils distincts et tout nœud de profondeur $d+1$ a un unique parent. Ainsi $u_{d+1}=2u_d$.

Par récurrence, $u_d=2^d$ pour $0\le d\le n$. Le nombre de nœuds est donc
$$\boxed{\sum_{d=0}^{n}2^d=2^{n+1}-1}$$
La formule donne aussi 0 à la hauteur $-1$.

### Q14
#### Solution

```c
bool est_parfait(arb a, int n) {
    if (a == NULL) return n == -1;
    if (n < 0) return false;
    return est_parfait(a->fils_g, n - 1)
        && est_parfait(a->fils_d, n - 1);
}
```

### Q15
#### Solution

Pour $n\ge 0$, la récursion ne descend pas au-delà de la profondeur $n+1$, même si l'arbre fourni est trop haut. Pour un arbre parfait de hauteur $n$, les deux appels sont évalués à chaque nœud et tous les appels sur les pointeurs nuls terminaux sont effectués. Le nombre maximal d'appels est $2^{n+2}-1$, chacun de coût propre constant. **Le pire cas est en $\Theta(2^n)$.** Pour $n<0$, le test est immédiat.

### 2.3. Opérations sur les arbres parfaits

### Q16
#### Solution

Le fils gauche contient $2^n-1$ nœuds. La racine est de numéro 0, et le premier numéro du sous-arbre droit est $2^n$.

```c
arb arb_trouve(arb a, int n, int k) {
    while (k != 0) {
        int debut_droit = 1 << n;
        if (k < debut_droit) {
            a = a->fils_g;
            k = k - 1;
        } else {
            a = a->fils_d;
            k = k - debut_droit;
        }
        n = n - 1;
    }
    return a;
}
```

### Q17
#### Solution

À la profondeur $d$, il y a $2^d$ choix de nœud parmi $2^{n+1}-1$. En pondérant chaque profondeur par sa probabilité, on obtient
$$\mathbb E(P)=\frac{\sum_{d=0}^{n}d\,2^d}{2^{n+1}-1}.$$
La formule de sommation donnée, appliquée avec $a=2$, donne alors
$$\boxed{\mathbb E(P)=\frac{(n-1)2^{n+1}+2}{2^{n+1}-1}}$$

### Q18
#### Solution

Une recherche à la profondeur $d$ visite $d+1$ nœuds et effectue $d$ itérations de coût constant. Le nombre moyen de nœuds visités vaut
$$1+\mathbb E(P)=n+\frac{n+1}{2^{n+1}-1}.$$
La **complexité moyenne est $\Theta(n+1)$**, soit $\Theta(\log(t+1))$ pour un arbre de $t$ nœuds.

### Q19
#### Solution

```c
int arb_acces(arb a, int n, int k) {
    return arb_trouve(a, n, k)->valeur;
}

void arb_modif(arb a, int n, int k, int v) {
    arb_trouve(a, n, k)->valeur = v;
}
```

Même dans le pire cas, on visite au plus $n+1=\log_2(t+1)$ nœuds. **L'arbre parfait est à accès direct** au sens du sujet.

## Partie III — Listes gauches

### 3.1. Opérations simples sur les listes gauches

### Q20
#### Solution

```c
lg lg_init(int N) {
    lg l = { .hauteur_e = -1, .extra = NULL, .nb_arbres = N };
    l.arbres = malloc((size_t)N * sizeof *l.arbres);
    assert(l.arbres != NULL);
    for (int i = 0; i < N; i = i + 1) l.arbres[i] = NULL;
    return l;
}
```

### Q21
#### Solution

Chaque arbre ordinaire non vide apporte le poids de son rang. L'arbre exceptionnel apporte le poids de sa hauteur, nul s'il est vide.

```c
int lg_card(lg l) {
    int m = poids(l.hauteur_e);
    for (int i = 0; i < l.nb_arbres; i = i + 1)
        if (l.arbres[i] != NULL) m = m + poids(i);
    return m;
}
```

### Q22
#### Solution

```c
arb lg_trouve(lg l, int k) {
    int t = poids(l.hauteur_e);
    if (k < t) return arb_trouve(l.extra, l.hauteur_e, k);
    k = k - t;

    for (int i = 0; i < l.nb_arbres; i = i + 1) {
        if (l.arbres[i] != NULL) {
            t = poids(i);
            if (k < t) return arb_trouve(l.arbres[i], i, k);
            k = k - t;
        }
    }
    return NULL;  /* inaccessible pour un indice valide */
}
```

### Q23
#### Solution

On inspecte au plus $N$ cases, puis on descend dans un seul arbre de hauteur au plus $N-1$. Si seul l'arbre ordinaire de hauteur $N-1$ est présent, les $N$ cases sont inspectées. Comme $N=\log_2(M_N+2)-1$, le pire cas est
$$\boxed{\Theta\bigl(\log(M_N+2)\bigr)}$$

### Q24
#### Solution

```c
int lg_acces(lg l, int k) {
    return lg_trouve(l, k)->valeur;
}

void lg_modif(lg l, int k, int v) {
    lg_trouve(l, k)->valeur = v;
}
```

### 3.2. Ajout et suppression en tête de liste gauche

### Q25
#### Solution

**Réserve sur le prototype.** Avec le type `lg` du sujet, `lg_empile(int v, lg l)` reçoit le descripteur par valeur. Elle peut modifier les cases du tableau pointé, mais pas les champs `extra` et `hauteur_e` de l'appelant. Le contrat général est donc impossible avec ce prototype. On décrit l'opération sur le descripteur partagé, réalisable avec `bool lg_empile(int v, lg *l)`.

- **Sans arbre exceptionnel**, créer une feuille d'étiquette $v$. Si $a_0$ est vide, y placer la feuille. Sinon, en faire l'arbre exceptionnel de hauteur 0 en conservant $a_0$.
- **Avec un arbre exceptionnel $e$ de hauteur $p$**, la liste est pleine si $p=N-1$. Dans ce cas, renvoyer `false` sans modification.

  Sinon, créer $r=\operatorname{noeud}(v,e,a_p)$, de hauteur $p+1$. Vider la case $p$ et retirer l'ancien exceptionnel.

  Si $a_{p+1}$ est vide, y installer $r$ et laisser l'exceptionnel vide, de hauteur $-1$. Sinon, conserver l'arbre ordinaire et faire de $r$ le nouvel exceptionnel, de hauteur $p+1$.

Les autres cases sont inchangées. Dans le second cas, le préfixe de $r$ donne successivement $v$, l'ancien $e$, puis l'ancien $a_p$, qui étaient les deux premiers blocs. **Dans chaque cas de succès, la nouvelle suite est $v,v_1,\ldots,v_m$ et on renvoie `true`.**

### Q26
#### Solution

On teste la saturation par la hauteur exceptionnelle et on alloue un seul nœud, sans copier les sous-arbres. Le nombre d'accès aux champs et aux cases est borné : **$\Theta(1)$ dans le pire cas**, au coût usuel d'une allocation de taille fixe.

### Q27
#### Solution

Pour la même raison qu'en Q25, on utilise `bool lg_depile(int *w, lg *l)` pour que les modifications du descripteur persistent.

1. Si $e$ est non vide, prendre sa racine $r$, mémoriser sa hauteur $j$, puis vider l'exceptionnel et mettre sa hauteur à $-1$. **Conserver $a_j$.**
2. Sinon, chercher le plus petit $j$ tel que $a_j$ soit non vide. À défaut, renvoyer `false` sans modifier `*w`. Prendre $r=a_j$ et vider la case $j$.
3. Affecter `r->valeur` à `*w`. Si $j>0$, installer `r->fils_g` comme exceptionnel de hauteur $j-1$ et `r->fils_d` comme arbre ordinaire de rang $j-1$. Les cases sous $j$ étaient vides. Si $j=0$, il n'y a pas de fils à installer.
4. Libérer **seulement** le nœud $r$ et renvoyer `true`.

Le préfixe restant commence bien par le sous-arbre gauche, puis le droit, puis les blocs conservés.

### Q28
#### Solution

L'éclatement de la racine est de coût constant. Sans exceptionnel, la recherche du premier arbre peut parcourir les $N$ cases, notamment pour la liste vide. **Pire cas : $\Theta(N)$, soit $\Theta(\log(M_N+2))$.**

### Q29
#### Solution

Ajouter un indice `premier` et un tableau d'indices `suiv` chaînant les **rangs ordinaires occupés** dans l'ordre croissant. La tête, ou une sentinelle, donne immédiatement le premier rang ou la vacuité en l'absence d'exceptionnel.

Chaque empilement ou dépilement supprime au plus un rang en tête de cette chaîne et insère au plus un nouveau rang en tête. En particulier, après une fusion au rang $p$, si le rang $p+1$ est déjà occupé, il est déjà le suivant. Il n'y a donc pas de recherche pour mettre la chaîne à jour. **Le dépilement devient $\Theta(1)$ dans le pire cas et l'empilement reste $\Theta(1)$.**

### Q30
#### Solution

Il suffit d'ajouter **une case `NULL` au rang $N$**, puis de porter `nb_arbres` à $N+1$. C'est un zéro de poids fort : aucun arbre ni aucun numéro d'élément ne change.

Si le tableau a été alloué avec exactement $N$ cases, on ne peut pas écrire à l'indice $N$. On alloue un tableau de $N+1$ cases avec `malloc`. En cas d'échec, on laisse la liste telle quelle. En cas de succès, on recopie les $N$ pointeurs, on initialise la dernière case et on libère l'ancien tableau avant d'installer le nouveau. **Cette opération coûte $\Theta(N)$** et conserve le descripteur et les nœuds à leur adresse. Elle déplace le tableau des pointeurs.

Avec une capacité physique distincte de `nb_arbres`, une case réservée permet l'opération en temps constant ; le doublement de la réserve à épuisement donne un coût **amorti** constant par ajout de case.

### 3.3. Utilisation concurrente des listes gauches

### Q31
#### Solution

Considérons le descripteur effectivement partagé de Q25, avec $N=3$ et les chiffres `012` : $e$ et $a_0$ sont des feuilles, $a_1$ est occupé. Voici un entrelacement possible pour l'algorithme décrit :

1. Le premier fil construit $r=\operatorname{noeud}(v,e,a_0)$, vide $a_0$ et l'exceptionnel, et remet `hauteur_e` à $-1$. Il n'a pas encore installé $r$.
2. Le second fil voit l'exceptionnel vide et $a_0$ vide. Il installe sa feuille dans $a_0$ et termine.
3. Le premier fil, trouvant $a_1$ occupé, installe $r$ comme exceptionnel de hauteur 1 et termine.

**L'exceptionnel est de hauteur 1 alors que $a_0$ n'est pas vide** : la condition de nullité des rangs inférieurs au 2 est violée. Les lectures et écritures de la transformation doivent être protégées ensemble.

### Q32
#### Solution

On initialise avant le lancement des fils un mutex commun `verrou`, un sémaphore `libres` à $M_N$ et un sémaphore `occupes` à 0 pour la liste initialement vide. Le rappel de l'annexe doit être précisé au passage par zéro. `sem_wait` prélève un jeton disponible, y compris le dernier, ou attend qu'un jeton soit fourni par `sem_post`. Les opérations modifient le descripteur par adresse.

```text
Producteur, pour chaque valeur v produite :
    sem_wait(&libres)
    pthread_mutex_lock(&verrou)
    ok = lg_empile(v, &tampon)
    vérifier ok
    pthread_mutex_unlock(&verrou)
    sem_post(&occupes)

Consommateur, pour chaque valeur demandée :
    sem_wait(&occupes)
    pthread_mutex_lock(&verrou)
    ok = lg_depile(&v, &tampon)       // v est local au consommateur
    vérifier ok
    pthread_mutex_unlock(&verrou)
    sem_post(&libres)
    traiter(v)
```

Chaque fil réserve une place ou un élément **avant** de prendre le mutex. Ainsi, une attente laisse le verrou disponible pour les autres fils. Le mutex rend la manipulation de la liste exclusive. Chaque jeton initial correspond à une place libre. Une opération ne publie le jeton opposé qu'après avoir ajouté un élément ou libéré une place. Il reste donc assez de places ou d'éléments pour les opérations en attente d'exécution dont le jeton a déjà été réservé.
