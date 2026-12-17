# Mines-Ponts MPI — Informatique 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3cde7dbfdb217b7f72de922211f1b95ce529c873#diff-8d1913d83c2ab7eee22d3466fd72aa8e3c769e89a370572b02d3fdbed09b2043) |

## Présentation du sujet

Comment obtenir à la fois l'insertion en tête d'une liste chaînée et un accès rapide par indice ? Le sujet propose de découper la suite en blocs. Chaque bloc est un arbre dont on connaît la taille sans avoir à le parcourir. La difficulté est de choisir les tailles des blocs pour qu'ajouter une valeur en tête ne provoque pas une cascade de réorganisations.

- **Q1 à Q10 — Numération.** Les poids ne sont pas les puissances de 2. Un chiffre 2 est permis, mais sa position est contrainte. Les preuves sur les écritures débouchent sur des opérations locales en C.
- **Q11 à Q19 — Arbres.** La perfection donne la taille exacte des deux sous-arbres. On l'utilise pour remplacer un parcours préfixe complet par une descente vers le seul nœud recherché.
- **Q20 à Q32 — Listes et concurrence.** Il faut maintenir simultanément le cardinal, l'ordre des valeurs et la cohérence des pointeurs. Enfin, plusieurs agents partagent une même liste de capacité bornée.

**Organisation possible des 3 heures :** 50 minutes pour les écritures, 45 minutes pour les arbres, 75 minutes pour les listes et 10 minutes pour relire. Les fonctions de Q6, Q11, Q12, Q19, Q20 et Q24 sont courtes : une preuve d'unicité inachevée ne doit pas empêcher de les traiter. Pour Q25 et Q27, un dessin des deux premiers blocs au brouillon aide davantage qu'une tentative de code complet.

## Partie I — Représentation binaire gauche des entiers naturels

### 1.1. Mise en place

Notons $w_i=2^{i+1}-1$. Les premiers poids sont 1, 3, 7 et 15. Dans un mot écrit sur la copie, le rang 0 est **à droite** ; dans le tableau C, il est **à l'indice 0**.

### Q1
> [!INDICATION]
> Traduire le rang de l'unique chiffre non nul en une valeur. En binaire standard, quel est l'effet d'une multiplication par 2 sur un mot ?

#### Solution

Avec $c$ zéros à droite du 1, celui-ci occupe le rang $c$, même si le mot a $c+1$ caractères. Sa valeur est donc $w_c$. Pour passer à l'écriture standard, on développe :
$$2^{c+1}-1=\sum_{j=0}^{c}2^j.$$
Chaque puissance apparaît une fois : **on écrit $c+1$ fois le chiffre 1**.

En remplaçant le chiffre gauche 1 par 2 au même rang, on double la valeur. Le bit de poids 1 devient nul et tous les autres bits se décalent d'un rang : **on écrit $c+1$ chiffres 1, puis un 0**. Par exemple, le mot gauche `200` donne le mot standard `1110` ; dans les deux systèmes, la valeur est 14.

### Q2
> [!INDICATION]
> Peut-on maximiser chaque chiffre indépendamment ? Séparer les écritures selon le chiffre de rang $N-1$.

> [!INDICATION]
> Pour majorer ce que peuvent ajouter les rangs inférieurs, introduire la capacité sur $N-1$ chiffres. Le cas du mot vide permet de commencer la récurrence.

#### Solution

Posons $M_0=0$ pour le suffixe vide. Montrons par récurrence la formule $M_N=2^{N+1}-2$, déjà vraie pour $N=0$. Supposons-la établie à la longueur $N-1$. Les rangs strictement inférieurs au rang $N-1$ peuvent donc apporter au plus
$$M_{N-1}=w_{N-1}-1.$$

Si le plus haut chiffre est nul, on ne dispose que de ce suffixe. Si le plus haut chiffre est 1, on peut lui ajouter un suffixe, mais la somme ne dépasse pas $2w_{N-1}-1$. Enfin, si le plus haut chiffre est 2, il interdit tout suffixe non nul. Il donne à lui seul $2w_{N-1}$ : c'est plus que dans les deux premiers cas, et le mot obtenu satisfait aux contraintes.

$$\boxed{M_N=2^{N+1}-2}$$

**Le maximum est représenté par 2 suivi de $N-1$ zéros.**

> [!METHODE]
> Une majoration ne suffit pas pour trouver un maximum. Le mot explicite du dernier cas prouve que la borne est atteinte, sans supposer au préalable que toutes les valeurs intermédiaires sont représentables.

### Q3
> [!INDICATION]
> Pour une écriture non nulle, fixer le rang $i$ du premier chiffre en partant de la gauche. Encadrer la valeur du mot si ce chiffre est 1, puis s'il est 2.

> [!INDICATION]
> Comparer la plus grande valeur obtenue à ce rang avec le poids du rang suivant.

#### Solution

Lorsque le premier chiffre non nul est un 1 de rang $i$, les rangs inférieurs apportent au plus $M_i=w_i-1$. Par conséquent,
$$w_i\le m\le 2w_i-1.$$
Lorsque c'est un 2, les rangs inférieurs n'apportent rien : $m=2w_i$. Or le poids suivant dépasse ce dernier entier d'une unité :
$$w_{i+1}=2w_i+1.$$

Ainsi toute écriture ayant son plus fort poids au rang $i$ vérifie $w_i\le m<w_{i+1}$. Comme les poids croissent strictement, deux rangs distincts ne peuvent convenir au même entier. Dans l'intervalle du rang trouvé, seule la dernière valeur, $2w_i$, peut commencer par 2 ; toutes les autres écritures possibles commencent par 1. **La position et la valeur du chiffre coïncident donc dans les deux mots.**

Il reste le mot nul : les poids étant strictement positifs, zéro n'a que des chiffres nuls. Le plus petit indice répondant à la définition particulière du sujet est alors 0, et son chiffre vaut 0.

### Q4
> [!INDICATION]
> Après Q3, quelle partie des deux mots reste à comparer ? Vérifier que cette partie est encore un mot gauche valide.

#### Solution

On fait une récurrence forte sur le nombre de chiffres. Il n'y a qu'un suffixe vide et, à toute longueur, il n'y a qu'un mot entièrement nul.

Soient deux représentations d'une même valeur strictement positive sur $N$ chiffres. On retire leurs zéros de tête et leur premier chiffre non nul. D'après Q3, on a retiré le même chiffre $d$ au même rang $i$. Il reste donc de part et d'autre un mot de longueur $i$ représentant $m-dw_i$. Ces mots satisfont toujours aux contraintes : couper les hauts rangs ne crée pas de 2 supplémentaire et ne modifie aucun chiffre à droite d'un éventuel 2.

L'hypothèse de récurrence s'applique car $i<N$. Les suffixes sont égaux et les préfixes retirés l'étaient aussi. **Il y a au plus une représentation sur $N$ chiffres.**

> [!PIEGE]
> « Au plus une » est une assertion d'unicité, pas d'existence. Pour l'instant, la preuve compare deux écritures supposées exister. L'incrémentation de Q7 permettra aussi de construire les écritures successives.

### Q5
> [!INDICATION]
> Le type `bool` garantit déjà certaines contraintes. Quelles relations entre le marqueur `position` et le tableau ne sont pas garanties par leurs types ?

#### Solution

`chiffres[i]` ne code pas directement le chiffre : il code la réponse à « ce chiffre est-il non nul ? ». C'est `position` qui départage 1 et 2. En posant `p = g.position`, les conditions exactes sont :

1. `p` vaut `-1` ou est un indice valide du tableau.
2. Si `p != -1`, la case `chiffres[p]` est vraie.
3. Si `p != -1`, toutes les cases d'indice strictement inférieur à `p` sont fausses.

Ces conditions sont nécessaires par définition. Elles suffisent : chaque case vraie donne un 1, sauf celle marquée par `p` qui donne un 2. Il ne peut y avoir deux marques, et les zéros obligatoires sont exactement ceux du troisième point. **Aucune restriction n'est à imposer aux cases au-dessus de `p`, ni au tableau lorsque `p == -1`.**

Pour transcrire le type en C standard, `enum { N = 8 };` fournit la constante entière exigée pour la taille d'un tableau membre de structure ; le simple objet global `const int N` de l'énoncé n'a pas cette propriété en C classique.

### Q6
> [!INDICATION]
> Partir de la somme définissant la valeur. Lire le chiffre et calculer son poids sont deux opérations distinctes.

#### Solution

On utilisera aussi la fonction `poids` dans la partie III, avec un poids nul pour la hauteur $-1$. Pour une hauteur $h\ge 0$, on décompose le poids en $2^h+(2^h-1)$. Il suffit ainsi de calculer $2^h$ par un décalage, et chaque résultat intermédiaire tient dans un `int` dès lors que le poids y tient.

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
            int d = (g.position == i) ? 2 : 1;
            m = m + d * poids(i);
        }
    }
    return m;
}
```

Par exemple, dans `entier_21`, les cases vraies sont aux rangs 1 et 3. La position marquée est 1 : la contribution de poids 3 doit être doublée, celle de poids 15 ne le doit pas. On retrouve $2\times 3+15=21$.

### 1.2. Incrémentation et décrémentation

### Q7
> [!INDICATION]
> Contrôler séparément la validité du nouveau mot et sa valeur. Dans la branche avec un 2, commencer par vérifier que le rang à sa gauche existe.

#### Solution

Sans 2, l'algorithme augmente le chiffre des unités. Il passe de 0 à 1 ou de 1 à 2. Dans le second cas, le 2 est au rang 0 : il n'a aucun rang inférieur à contraindre. Le mot reste valide et sa valeur augmente d'une unité.

Soit maintenant $p$ le rang du 2, avec $p<N-1$. Le chiffre de rang $p+1$ n'est pas un 2 puisque le rang $p$ en porte déjà un. Après l'opération, tous les rangs jusqu'à $p$ inclus sont nuls. On peut donc, sans enfreindre les règles, faire passer le chiffre de rang $p+1$ de 0 à 1 ou de 1 à 2. La différence de valeur est le poids ajouté moins les deux poids supprimés :
$$w_{p+1}-2w_p=1.$$

**C'est une incrémentation, pourvu que $m<M_N$.** Si le 2 occupe le rang $N-1$, on est exactement au maximum de Q2. La figure 2 demanderait d'écrire hors du mot ; il n'y a pas de représentation du résultat sur la même largeur.

> [!METHODE]
> En partant du mot nul, cette opération construit chaque valeur jusqu'à $M_N$ inclus. Combinée à Q4, elle établit que l'intervalle entier est représenté, une fois et une seule à largeur fixée.

### Q8
> [!INDICATION]
> Chercher une expression du rang à augmenter qui fonctionne aussi pour la sentinelle `-1`. Pour y écrire le nouveau chiffre, a-t-on besoin de savoir si la case était déjà vraie ?

#### Solution

On refuse d'abord le seul cas de saturation. Pour tout autre mot, le rang destination est `p + 1` : il vaut bien 0 lorsqu'il n'y avait pas de 2. Si la destination était déjà occupée, l'augmentation y crée un 2 ; sinon elle y crée un 1.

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

> [!PIEGE]
> Il faut lire l'ancien booléen de destination avant de l'affecter à `true`. En inversant ces deux instructions, on déclarerait que toute arrivée crée un 2, y compris dans une case initialement vide.

### Q9
> [!INDICATION]
> Compter les cases réellement consultées. Pour la comparaison, prendre une écriture standard dont beaucoup de bits de poids faible valent 1.

#### Solution

En écriture gauche, `position` donne d'emblée le seul rang susceptible d'engendrer une retenue. Il y a au plus deux cases à modifier, quelle que soit la longueur du mot. **Coût dans le pire cas : $\Theta(1)$.**

Dans un tableau de bits standard, incrémenter `011...11` impose d'effacer tous les 1 de droite et de changer le 0 initial en 1. Le nombre de cases traitées peut donc être $N$, et un parcours de ces cases suffit. **Coût dans le pire cas : $\Theta(N)$.** La comparaison porte sur deux représentations en chiffres, et non sur l'instruction d'addition intégrée d'un processeur.

### Q10
> [!INDICATION]
> Repérer le premier chiffre non nul en partant des unités. Si un 2 existe, que sait-on déjà de cette position ?

> [!INDICATION]
> Retirer un poids entier à ce rang retire en général trop de valeur. Quelle quantité doit-on rendre aux rangs inférieurs pour n'enlever finalement qu'une unité ?

#### Solution

Soit $j$ le plus petit rang occupé. Si la marque d'un 2 existe, elle donne directement $j$, car tout ce qui la précède dans le tableau est nul. Sans marque, on cherche la première case vraie ; s'il n'y en a pas, l'entier est nul.

Au rang $j$, on abaisse le chiffre d'une unité. La case y reste donc vraie si et seulement si le chiffre était 2. Lorsque $j=0$, on a terminé : on a retiré le poids 1 et il n'y a plus de 2. Lorsque $j>0$, on a retiré $w_j$ au lieu de 1. On rend la différence grâce à
$$w_j-1=2w_{j-1}.$$
Le rang immédiatement inférieur reçoit un 2. Tous les rangs en dessous sont nuls, et aucun autre 2 ne subsiste.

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

Deux transitions permettent de contrôler les branches : `1000` devient `0200` car le 1 disparaît ; `0200` devient `0120` car l'ancien 2 laisse un 1 à son rang. **L'emprunt est local, mais découvrir son rang peut coûter $\Theta(N)$.**

## Partie II — Arbres binaires parfaits

### 2.1. Opérations sur les arbres binaires

La hauteur est mesurée en arêtes : une feuille a hauteur 0. Les fonctions de cette première sous-partie doivent fonctionner même sur un arbre qui n'est pas parfait.

### Q11
> [!INDICATION]
> Une branche la plus longue passe par l'un des deux fils. Quel cas de base permet d'appliquer aussi cette règle à une feuille ?

#### Solution

Sur l'arbre vide, on rend la valeur conventionnelle $-1$. Sur un arbre non vide, on compte l'arête qui s'ajoute à la plus grande hauteur de fils.

```c
int hauteur(arb a) {
    if (a == NULL) return -1;
    int hg = hauteur(a->fils_g);
    int hd = hauteur(a->fils_d);
    return 1 + (hg > hd ? hg : hd);
}
```

Pour une feuille, les deux appels rendent $-1$ : le résultat est bien 0. Les variables `hg` et `hd` évitent de rappeler récursivement `hauteur` pour renvoyer le maximum après l'avoir comparé.

### Q12
> [!INDICATION]
> L'objet désigné par le résultat doit survivre à l'appel. Distinguer la taille de cet objet de la taille du pointeur qui le désigne.

#### Solution

On alloue une structure `Noeud`, on vérifie l'adresse obtenue **avant** de l'utiliser, puis on remplit les trois champs. Les sous-arbres fournis existent déjà ; on ne les recopie pas.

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

> [!PIEGE]
> `arb` est un type pointeur. `sizeof(arb)` conviendrait pour une case d'un tableau de racines, mais pas pour allouer le nœud lui-même. Ici `sizeof *a` désigne la taille de la structure.

### 2.2. Arbres parfaits

### Q13
> [!INDICATION]
> Compter les nœuds profondeur par profondeur. Jusqu'à quel niveau peut-on affirmer que chaque nœud a deux fils ?

#### Solution

Il y a un nœud au niveau 0. Avant le niveau $n$, aucun nœud ne peut être une feuille puisque toutes les feuilles sont au niveau $n$. Chaque nœud engendre donc deux nœuds distincts au niveau suivant. Par récurrence, le niveau $d$ contient $2^d$ nœuds. En sommant la progression géométrique :
$$\boxed{\sum_{d=0}^{n}2^d=2^{n+1}-1}$$

La taille de l'arbre est **exactement le poids $w_n$**. L'intérêt n'est pas seulement la croissance exponentielle : deux arbres de hauteur $n$ ont à eux deux exactement un nœud de moins qu'un arbre de hauteur $n+1$. La future opération d'empilement fournira ce nœud. Pour l'arbre vide, la hauteur $-1$ donne bien un poids nul.

### Q14
> [!INDICATION]
> `n` est une hauteur à vérifier, pas une hauteur à calculer. Quelle hauteur précise chaque fils devrait-il avoir ? Quand peut-on refuser sans descendre plus bas ?

#### Solution

Le seul arbre accepté pour une hauteur demandée de $-1$ est l'arbre vide. Pour une demande de hauteur non négative, il faut une racine et deux sous-arbres parfaits de la hauteur immédiatement inférieure. Cela comprend le cas de la feuille : si on demande la hauteur 0, les deux fils doivent être vides.

```c
bool est_parfait(arb a, int n) {
    if (a == NULL) return n == -1;
    if (n < 0) return false;
    return est_parfait(a->fils_g, n - 1)
        && est_parfait(a->fils_d, n - 1);
}
```

Le second test a son importance : il refuse immédiatement une branche non vide qui se prolonge au-delà de la hauteur demandée. Il refuse également toute hauteur inférieure à $-1$ sur un arbre non vide.

### Q15
> [!INDICATION]
> Borner la profondeur des appels même pour un arbre incorrect. Trouver ensuite une entrée pour laquelle le `&&` ne permet de sauter aucun test.

#### Solution

Pour $n\ge 0$, un appel à la profondeur $n+1$ reçoit la hauteur demandée $-1$ et ne rappelle pas la fonction. L'arbre des appels a donc au plus les niveaux 0 à $n+1$, avec au plus deux appels fils par appel. Cela donne la borne
$$\sum_{d=0}^{n+1}2^d=2^{n+2}-1.$$

Cette borne est atteinte sur un arbre parfait de hauteur $n$. Tous les tests sont vrais et la récursion visite même les pointeurs nuls sous les feuilles. Le travail hors appels étant constant, **le pire cas est en $\Theta(2^n)$**. Pour une hauteur négative, on répond en temps constant.

> [!METHODE]
> La complexité est demandée en fonction du paramètre `n`, non de la hauteur réelle d'une entrée éventuellement incorrecte. Un appel préalable à `hauteur(a)` risquerait de parcourir un arbre immense même pour une très petite hauteur demandée.

### 2.3. Opérations sur les arbres parfaits

### Q16
> [!INDICATION]
> En ordre préfixe, les deux sous-arbres occupent deux intervalles de numéros. Calculer le début de chacun, puis renuméroter localement dans celui qui contient la cible.

#### Solution

À hauteur $n$, le numéro 0 est celui de la racine. Si elle n'est pas la cible, l'arbre a deux fils et chacun contient $2^n-1$ nœuds. Le fils gauche occupe les numéros 1 à $2^n-1$ ; le fils droit commence au numéro $2^n$.

Pour descendre, on soustrait à `k` le premier numéro de l'intervalle choisi. Ainsi, au début de chaque itération, **`k` est le numéro de la même cible dans le sous-arbre pointé par `a`**.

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

Contrôle de frontière : pour un arbre de hauteur 2, le fils gauche contient trois nœuds. Le numéro 3 est encore à gauche, tandis que le numéro 4 doit devenir le numéro local 0 à droite. C'est pourquoi la comparaison avec `debut_droit` est **stricte**.

### Q17
> [!INDICATION]
> L'uniformité porte sur les nœuds, pas sur les profondeurs. Combien d'issues de l'expérience donnent la profondeur $d$ ?

#### Solution

Le niveau $d$ contient $2^d$ nœuds. Pour $0\le d\le n$, la probabilité correspondante est donc
$$\mathbb P(P=d)=\frac{2^d}{2^{n+1}-1}.$$
L'espérance est la somme des profondeurs pondérées par ces probabilités. La somme du numérateur, par la formule de l'énoncé appliquée à 2, vaut
$$\sum_{d=0}^{n}d\,2^d=(n-1)2^{n+1}+2.$$
On obtient
$$\boxed{\mathbb E(P)=\frac{(n-1)2^{n+1}+2}{2^{n+1}-1}}$$

On peut aussi écrire $\mathbb E(P)=n-1+(n+1)/(2^{n+1}-1)$. La profondeur moyenne est donc proche de $n-1$ pour un grand arbre. C'est cohérent : les feuilles à elles seules représentent plus de la moitié des nœuds. Pour $n=0$, la formule rend bien zéro.

### Q18
> [!INDICATION]
> Pour une cible de profondeur donnée, compter les passages dans la boucle de Q16. Quel travail reste-t-il si la cible est la racine ?

#### Solution

Pour atteindre une cible de profondeur $d$, on descend exactement $d$ fois. Chaque descente coûte un temps constant : un décalage, un test, une modification d'indice et un déplacement de pointeur. En comptant aussi la racine, on consulte $d+1$ nœuds. Le nombre moyen de nœuds consultés est donc
$$1+\mathbb E(P)=n+\frac{n+1}{2^{n+1}-1}.$$

Le **temps moyen est en $\Theta(n+1)$**, et donc logarithmique en la taille de l'arbre. Il ne s'agit pas d'une moyenne divisant le coût maximal par deux : la répartition uniforme des indices favorise les niveaux profonds, beaucoup plus peuplés.

### Q19
> [!INDICATION]
> Quelle opération reste-t-il à faire une fois l'adresse trouvée ? Pour conclure sur l'accès direct, vérifier le pire cas, pas seulement la moyenne.

#### Solution

Le pointeur permet aussi bien une lecture qu'une écriture du champ `valeur` :

```c
int arb_acces(arb a, int n, int k) {
    return arb_trouve(a, n, k)->valeur;
}

void arb_modif(arb a, int n, int k, int v) {
    arb_trouve(a, n, k)->valeur = v;
}
```

La numérotation préfixe couvre tous les nœuds une seule fois. Pour un arbre de cardinal $t$, le nombre maximal de nœuds à visiter est
$$n+1=\log_2(t+1).$$
La lecture et la modification ajoutent seulement un accès mémoire. **Les deux conditions de la définition d'une structure à accès direct sont donc remplies.** « Direct » ne signifie pas ici « en temps constant » comme pour une case de tableau.

## Partie III — Listes gauches

### 3.1. Opérations simples sur les listes gauches

Le tableau contient un emplacement ordinaire par hauteur. Un chiffre 2 ne double pas la taille de l'arbre ordinaire : il correspond à **deux arbres distincts de même hauteur**, dont le premier dans l'ordre de la liste est l'exceptionnel.

### Q20
> [!INDICATION]
> Distinguer le nombre de places dans le tableau du nombre d'arbres non vides. Quels objets faut-il réellement allouer pour une liste vide ?

#### Solution

On doit disposer dès maintenant des $N$ cases de pointeurs, mais d'aucun nœud. Chaque case doit désigner l'arbre vide. L'exceptionnel est également vide et a donc pour hauteur $-1$.

```c
lg lg_init(int N) {
    lg l = { .hauteur_e = -1, .extra = NULL, .nb_arbres = N };
    l.arbres = malloc((size_t)N * sizeof *l.arbres);
    assert(l.arbres != NULL);
    for (int i = 0; i < N; i = i + 1) l.arbres[i] = NULL;
    return l;
}
```

Ici `sizeof *l.arbres` est la taille d'une case, donc d'un pointeur `arb`. La boucle initialise les cases : la seule réussite de `malloc` ne les aurait pas mises à `NULL`. Le retour par valeur du descripteur est correct, car le tableau a été alloué dynamiquement et survit à l'appel.

### Q21
> [!INDICATION]
> L'indice d'un arbre ordinaire non vide indique déjà sa taille. Quelle information fournit le même service pour l'exceptionnel ?

#### Solution

On additionne un poids par arbre non vide, et non un poids par valeur distincte des étiquettes. L'exceptionnel compte séparément. La fonction `poids` de Q6 donne 0 pour la hauteur $-1$, ce qui évite un cas particulier.

```c
int lg_card(lg l) {
    int m = poids(l.hauteur_e);
    for (int i = 0; i < l.nb_arbres; i = i + 1)
        if (l.arbres[i] != NULL) m = m + poids(i);
    return m;
}
```

Par exemple, un exceptionnel de hauteur 1 et des arbres ordinaires de hauteurs 1 et 3 donnent trois blocs de tailles 3, 3 et 15. Le résultat est 21, comme pour le calcul numérique de Q6. Le calcul parcourt le tableau des **hauteurs**, pas les 21 nœuds.

### Q22
> [!INDICATION]
> Imaginer que l'on saute des blocs entiers avant la cible. Que représente alors l'indice restant ? Ne pas oublier le bloc qui précède le tableau.

#### Solution

La liste des blocs à examiner est l'exceptionnel, puis les arbres ordinaires dans l'ordre croissant des indices. Pour un bloc de taille `t`, les numéros locaux sont de 0 à `t - 1`. Si `k < t`, on a trouvé l'arbre et l'indice local correct ; sinon on saute ce bloc en retirant sa taille.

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

L'invariant du parcours est que **`k` désigne la cible parmi les éléments qui n'ont pas été sautés**. Si un bloc a exactement `k` éléments, la cible n'y est pas : c'est le premier élément du prochain bloc non vide. La précondition garantit qu'on revient d'un des appels à `arb_trouve`.

### Q23
> [!INDICATION]
> Combien de fois appelle-t-on réellement `arb_trouve` ? Pour montrer que la borne est atteinte, penser à un tableau presque vide plutôt qu'à un tableau plein.

#### Solution

La recherche comporte deux phases successives : inspecter au plus $N$ cases, puis descendre dans **un seul** arbre de hauteur au plus $N-1$. Les coûts s'additionnent, ils ne se multiplient pas. Si le seul bloc est l'arbre ordinaire de hauteur $N-1$, même la recherche de sa racine exige d'inspecter les $N$ cases. Le pire cas est donc exactement d'ordre $N$.

La relation entre nombre de rangs et capacité est
$$N=\log_2(M_N+2)-1.$$
D'où **un temps dans le pire cas en $\Theta(\log(M_N+2))$**.

> [!METHODE]
> On peut aussi raisonner sur le cardinal présent $m$ pour un indice valide. Si la cible se trouve dans un arbre de hauteur $h$, celui-ci contient déjà $w_h$ éléments. On inspecte au plus $h+1$ cases avant de l'atteindre, puis au plus $h+1$ nœuds. Ainsi l'accès est également en $O(\log(m+1))$, même si beaucoup de cases de hauts rangs sont réservées mais vides.

### Q24
> [!INDICATION]
> Déterminer ce que l'on veut changer : un champ du descripteur de liste ou un champ du nœud atteint ?

#### Solution

On réutilise l'unique fonction de localisation, ce qui garantit notamment que la lecture et l'écriture utilisent la même numérotation.

```c
int lg_acces(lg l, int k) {
    return lg_trouve(l, k)->valeur;
}

void lg_modif(lg l, int k, int v) {
    lg_trouve(l, k)->valeur = v;
}
```

Bien que `l` soit passé par valeur, **le nœud atteint n'est pas une copie**. La nouvelle étiquette reste donc visible après le retour. Il en irait autrement d'une affectation à `l.extra` : cette distinction devient essentielle à la question suivante.

### 3.2. Ajout et suppression en tête de liste gauche

### Q25
> [!INDICATION]
> Reprendre les deux branches de l'incrémentation de Q7. Que pourrait représenter l'unité ajoutée lorsqu'on dispose de deux arbres de même taille ?

> [!INDICATION]
> Écrire l'ordre préfixe voulu juste après l'insertion. Il détermine le choix des fils et la place du bloc fusionné si son rang de destination est déjà occupé.

#### Solution

**Point de C.** Tel qu'imprimé, `bool lg_empile(int v, lg l)` ne peut pas remplir le contrat avec le `typedef` fourni. Par exemple, partons d'une unique feuille ordinaire : l'insertion doit faire passer le champ `extra` de l'appelant de `NULL` à l'adresse d'une feuille. Affecter ce champ dans la copie locale ne fait pas cela. On donne donc le principe demandé pour `bool lg_empile(int v, lg *l)`, c'est-à-dire pour le descripteur modifié par adresse.

**Premier cas : il n'y a pas d'exceptionnel.** On crée une feuille d'étiquette $v$, puisque le poids à ajouter est 1. Si la case 0 est vide, elle reçoit la feuille. Sinon, l'ancienne feuille ordinaire doit être parcourue *après* la nouvelle : on la laisse en place et la nouvelle devient l'exceptionnel de hauteur 0. Dans les deux branches, la première valeur rencontrée est bien $v$.

**Second cas : l'exceptionnel est de hauteur $p$.** La liste commence par $e$ puis $a_p$ : ces deux arbres existent et tous les rangs ordinaires inférieurs à $p$ sont vides. Si $p=N-1$, on est au maximum ; on renvoie `false`, sans rien modifier. Sinon, on construit
$$r=\operatorname{noeud}(v,e,a_p).$$
Cet arbre est parfait de hauteur $p+1$. Son parcours préfixe restitue la nouvelle valeur puis, dans l'ordre voulu, les deux anciens blocs. On vide la case $p$ et on retire l'ancien exceptionnel, ses nœuds étant désormais accessibles depuis $r$. Reste à installer $r$ :

- si $a_{p+1}$ est vide, cette case reçoit $r$ et l'exceptionnel reste vide, de hauteur $-1$ ;
- si $a_{p+1}$ n'est pas vide, il ne faut pas l'écraser. On installe $r$ comme exceptionnel de hauteur $p+1$, avant ce bloc ordinaire.

Les cases non mentionnées restent inchangées. **La suite obtenue est exactement $v,v_1,\ldots,v_m$ et on renvoie `true`.**

> [!PIEGE]
> Échanger les deux fils donnerait un arbre parfait du bon cardinal : un test ne regardant que les tailles réussirait. Mais la liste ne contiendrait plus les anciennes valeurs dans le bon ordre. Il faut vérifier les trois propriétés : forme, cardinal et ordre.

### Q26
> [!INDICATION]
> A-t-on besoin de calculer le cardinal pour reconnaître une liste pleine ? Compter les nœuds alloués, non les nœuds accessibles sous la nouvelle racine.

#### Solution

La hauteur exceptionnelle suffit à détecter le débordement. Toutes les cases utilisées sont alors connues directement : rang 0, ou rangs $p$ et $p+1$. L'opération réussie construit un seul nœud ; rattacher des arbres de grande taille consiste simplement à copier leurs pointeurs dans les deux champs de ce nœud.

**L'empilement est en $\Theta(1)$ dans le pire cas**, en comptant à coût constant l'allocation d'un nœud de taille fixe. Appeler `lg_card` pour tester la saturation détruirait inutilement ce résultat.

### Q27
> [!INDICATION]
> Identifier la racine qui est la tête logique, puis écrire ce qui la suit en préfixe. Si cette racine était celle de l'exceptionnel, faut-il toucher à l'arbre ordinaire de même hauteur ?

#### Solution

Comme en Q25, on doit pouvoir modifier le vrai descripteur : on utilise `bool lg_depile(int *w, lg *l)`. L'opération se décompose en une localisation puis une suppression locale.

**Localisation.** Si `extra` est non nul, il contient la première racine $r$. On retient sa hauteur $j$, on vide `extra` et on remet `hauteur_e` à $-1$. L'arbre ordinaire $a_j$ appartient à la suite : on le garde. Sans exceptionnel, on parcourt le tableau depuis 0 jusqu'au premier rang occupé $j$. Si aucun rang n'est occupé, on renvoie `false` sans écrire à l'adresse `w`. Sinon, on retient $r=a_j$ et on met cette case à `NULL`.

**Suppression locale.** On écrit `r->valeur` à l'adresse `w`.

- Si $j=0$, la tête était une feuille. Il n'y a pas de nouveau bloc.
- Si $j>0$, les valeurs immédiatement après la tête sont celles du fils gauche, puis celles du fils droit. On dispose donc des deux blocs de même hauteur $j-1$ nécessaires pour le chiffre 2. On met **le fils gauche dans `extra`**, avec `hauteur_e = j - 1`, et **le fils droit dans la case ordinaire $j-1$**. Cette case était libre, puisque l'arbre retenu appartenait au plus petit rang occupé.

Après ces affectations, on libère `r` avec `free(r)` et on renvoie `true`. Par exemple, dépiler l'unique arbre du mot `100` donne les deux blocs du mot `020` : ils contiennent les six éléments restant après la racine.

> [!PIEGE]
> La suppression est celle d'une racine, pas la destruction d'un arbre. Il faut conserver les fils avant `free(r)` et ne pas les libérer récursivement : les six éléments de l'exemple doivent rester accessibles.

### Q28
> [!INDICATION]
> Distinguer le travail de localisation du travail de séparation de l'arbre. Quelle entrée oblige à vérifier l'ensemble du tableau ?

#### Solution

Avec un exceptionnel, sa racine et sa hauteur sont connues immédiatement. Sans exceptionnel, l'algorithme n'a pas en mémoire le plus petit rang ordinaire occupé. Il peut devoir examiner les $N$ cases : c'est le cas de la liste vide, mais aussi d'une liste non vide dont seul le dernier arbre est présent.

La séparation d'une racine et la libération d'un nœud coûtent ensuite un temps constant. **Le pire cas est donc en $\Theta(N)$, soit $\Theta(\log(M_N+2))$.** La dissymétrie avec l'empilement vient de la localisation de l'arbre, non du coût de sa transformation.

### Q29
> [!INDICATION]
> Connaître le premier rang occupé aiderait pour l'appel courant. De quelle information aura-t-on besoin pour rester aussi rapide après sa disparition ?

#### Solution

On peut conserver le tableau des arbres et lui adjoindre une **chaîne triée des rangs ordinaires occupés**. Un entier `premier` désigne la tête et un tableau `suiv` relie chaque rang présent au suivant. La sentinelle `-1` marque l'absence de rang. L'exceptionnel reste géré à part.

La recherche initiale du dépilement disparaît : sans exceptionnel, on lit `premier`. Reste à s'assurer que le travail n'est pas simplement reporté sur la mise à jour de la chaîne :

- si l'on retire un arbre ordinaire, c'est celui de tête, que l'on peut décrocher immédiatement ;
- si l'on sépare une racine de hauteur $j>0$, le nouveau rang ordinaire $j-1$ s'insère avant tous les rangs conservés ;
- pour l'empilement, une nouvelle feuille ordinaire s'insère en tête. Lors d'une fusion, on décroche le rang $p$, nécessairement en tête. Le rang $p+1$ est soit déjà la nouvelle tête, soit à insérer en tête.

Un nombre constant d'indices change à chaque opération. **On obtient $\Theta(1)$ dans le pire cas aussi bien pour dépiler que pour empiler**, avec $O(N)$ indices auxiliaires.

> [!PIEGE]
> Mémoriser seulement le minimum ne suffit pas à justifier le pire cas constant. Quand on retire la dernière feuille de rang 0, le prochain rang présent peut être très éloigné. Le lien vers le successeur évite précisément cette nouvelle recherche.

### Q30
> [!INDICATION]
> Que devient le mot représentant le cardinal si on l'écrit sur un chiffre de plus sans changer sa valeur ? Distinguer ensuite le descripteur, le tableau et les nœuds.

#### Solution

Sur le plan mathématique, on ajoute un zéro **à gauche** du mot. Dans le tableau C, cela signifie ajouter `NULL` **à la fin**, à l'indice `N`. Le rang des arbres existants ne change pas, l'exceptionnel ne change pas, et le nouveau bloc vide ne change pas la numérotation.

Pour le type initial du sujet, une réalisation possible est :

```c
bool lg_agrandit(lg *l) {
    int n = l->nb_arbres;
    arb *a = malloc((size_t)(n + 1) * sizeof *a);
    if (a == NULL) return false;
    for (int i = 0; i < n; i = i + 1) a[i] = l->arbres[i];
    a[n] = NULL;
    free(l->arbres);
    l->arbres = a;
    l->nb_arbres = n + 1;
    return true;
}
```

Avec une allocation initiale de $N$ cases, la case d'indice $N$ est hors du tableau. En cas d'échec de la nouvelle allocation, l'ancien tableau reste utilisable. En cas de succès, on conserve le **même descripteur** et les **mêmes nœuds**. On déplace le tableau en recopiant ses $N$ pointeurs. L'opération coûte donc $\Theta(N)$, soit un temps logarithmique en la capacité maximale de la liste initiale.

**Pour des agrandissements répétés**, on peut distinguer le nombre de rangs utilisables de la taille physique réservée. Ajouter un rang coûte un temps constant tant qu'il reste une case de réserve. En doublant la taille physique lorsqu'elle est épuisée, les nombres de pointeurs recopiés forment une progression géométrique : le coût devient constant **amorti**, pas nécessairement constant pour chaque appel. Si l'on abandonne le tableau au profit d'une chaîne des seuls rangs occupés, le nouveau rang vide peut même rester implicite : il suffit alors de modifier la borne $N$.

### 3.3. Utilisation concurrente des listes gauches

On raisonne ici sur une liste dont le descripteur est réellement partagé. Deux notions doivent rester distinctes : un **invariant de représentation**, qui doit être vrai entre deux opérations, et une **section critique**, qui peut masquer aux autres fils les états intermédiaires d'une opération.

### Q31
> [!INDICATION]
> Chercher une exécution où un fil voit la liste après le retrait des anciens blocs, mais avant l'installation de leur fusion. Choisir un rang de destination déjà occupé.

#### Solution

Prenons $N=3$ et le cardinal 5, représenté par `012`. Au départ, $a_0$ et l'exceptionnel sont deux feuilles ; $a_1$ est un arbre de hauteur 1. Il y a assez de capacité pour les deux insertions.

| Étape | Fil qui s'exécute | État ou action déterminante |
|---|---|---|
| 1 | Premier producteur | Il construit la racine $r$ avec l'ancien exceptionnel et $a_0$ comme fils. Il vide la case 0, vide `extra`, remet `hauteur_e` à $-1$, puis est suspendu. |
| 2 | Second producteur | Il observe une liste sans exceptionnel et trouve la case 0 libre. Il y place sa nouvelle feuille et termine son empilement. |
| 3 | Premier producteur | Il reprend la fusion. La case 1 est occupée : il laisse $a_1$ en place et publie $r$ comme exceptionnel de hauteur 1. |

Le rang 1 est maintenant doublé **alors que le rang 0 est occupé**. Les chiffres seraient `021`, mot interdit : ce n'est même pas une liste gauche bien formée. L'exemple montre plus que la simple perte éventuelle d'une valeur.

> [!METHODE]
> Pour démontrer une course dans le modèle d'entrelacement demandé, préciser une entrée, le point exact où un fil est suspendu, ce que lit l'autre fil, puis un invariant faux à la fin. En C réel, les accès conflictuels non synchronisés constituent en outre une course de données ; il ne faut pas compter sur un entrelacement particulier pour rendre le programme correct.

### Q32
> [!INDICATION]
> Identifier d'une part les ressources dont on peut compter des unités, d'autre part l'objet dont l'accès doit être exclusif.

> [!INDICATION]
> Imaginons le tampon vide et un consommateur en attente. Dans quel ordre faut-il faire les attentes pour qu'un producteur puisse encore entrer ?

#### Solution

Il faut **un mutex commun** pour le descripteur, le tableau et les arbres du tampon. Il faut aussi deux sémaphores : `libres` fournit des jetons de place disponible et `occupes` des jetons d'élément disponible. Avec une liste initialement vide, l'initialisation, faite une seule fois avant les fils, est :

```text
tampon = lg_init(N)
initialiser le mutex verrou, déverrouillé
sem_init(&libres, 0, M_N)
sem_init(&occupes, 0, 0)
```

Avec un cardinal initial $m$ différent de zéro, on initialiserait `libres` à $M_N-m$ et `occupes` à $m$. Le rappel de l'annexe doit être précisé au passage par zéro. `sem_wait` prélève un jeton s'il y en a un, y compris le dernier. S'il n'y en a aucun, le fil attend qu'un `sem_post` en fournisse un.

```text
Producteur :
    pour chaque entier v à transmettre :
        sem_wait(&libres)
        pthread_mutex_lock(&verrou)
        ok = lg_empile(v, &tampon)
        vérifier ok
        pthread_mutex_unlock(&verrou)
        sem_post(&occupes)

Consommateur :
    pour chaque entier à recevoir :
        sem_wait(&occupes)
        pthread_mutex_lock(&verrou)
        ok = lg_depile(&v, &tampon)       // v est local à ce fil
        vérifier ok
        pthread_mutex_unlock(&verrou)
        sem_post(&libres)
        utiliser v hors de la section critique
```

Chaque jeton initial correspond à une place ou à un élément effectivement disponible. Une opération rend le jeton opposé après avoir créé la ressource correspondante. De plus, chaque fil doit obtenir son propre jeton avant d'utiliser une ressource. Il reste donc assez de places ou d'éléments pour les opérations en attente d'exécution dont le jeton a déjà été réservé, ce qui garantit le succès de l'empilement ou du dépilement. Le mutex rend les manipulations de la liste exclusives. Les jetons servent à compter les éléments disponibles, et le dépilement impose leur ordre de retrait.

> [!PIEGE]
> Prendre le mutex puis attendre un jeton peut bloquer tout le système : le fil qui pourrait fournir ce jeton aurait besoin du même mutex. Autre distinction utile : pendant une opération, un jeton peut déjà avoir été réservé sans que la liste ait encore été modifiée. Les compteurs décrivent des disponibilités, pas une lecture instantanée du cardinal à chaque instruction.

## Bilan

| Opération | Ce qui détermine son coût | Pire cas |
|---|---|---|
| Incrémenter le mot gauche | Position du 2 déjà mémorisée | $\Theta(1)$ |
| Vérifier la perfection à hauteur $n\ge 0$ | Vérifier tous les nœuds d'un arbre correct | $\Theta(2^n)$ |
| Trouver un nœud dans un arbre parfait de hauteur $n$ | Descendre une seule branche | $\Theta(n+1)$ |
| Trouver un nœud dans la liste | Sauter des blocs, puis descendre dans un seul arbre | $\Theta(\log(M_N+2))$ |
| Empiler | Ajouter une racine, déplacer quelques pointeurs | $\Theta(1)$ |
| Dépiler | Localiser le premier bloc, puis détacher sa racine | $\Theta(N)$, ou $\Theta(1)$ avec la chaîne des rangs |

Trois réflexes sont transposables. **Pour une numération**, comparer le poids d'un rang à la capacité totale des rangs inférieurs. **Pour une structure indexée**, écrire explicitement le premier numéro de chaque bloc avant de programmer les inégalités. **Pour une structure mutable**, identifier où vit chaque champ : copier un pointeur n'est pas copier le nœud, et modifier un descripteur local n'est pas modifier celui de l'appelant. En concurrence s'ajoute une dernière vérification : aucune décision ne doit être prise sur l'état intermédiaire d'une transformation qui devrait apparaître indivisible.
