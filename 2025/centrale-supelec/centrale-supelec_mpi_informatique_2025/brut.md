# Centrale-Supélec MPI — Informatique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/bb780345ef89ac04abb3a3e791b2988705e4bcf9#diff-afee327149536a20f99be652a9667c7baf51b75ed1a4404d7a8644ed389384ac) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/971d778cae8eb30bc8f799bf53c2563e009c1e21#diff-afee327149536a20f99be652a9667c7baf51b75ed1a4404d7a8644ed389384ac) |

## Présentation du sujet

L'épreuve dure 4 heures, calculatrice autorisée. La partie A (Q1 à Q18, C) construit un solveur de Rush Hour par parcours en largeur. La partie B (Q19 à Q38, OCaml et algorithmique) oppose le placement de voitures, qui relève du couplage biparti, au placement de camions, dont la version décisionnelle est NP-complète.

On reprend les types et les fonctions fournis par l'énoncé. En C, les capacités, les tailles d'allocation et les distances sont supposées représentables dans leurs types.

## Partie A – Rush Hour

## I – Introduction

### Q1
#### Solution

On utilise pour les allocations de taille strictement positive l'auxiliaire `alloue`. Le tableau des véhicules est inclus dans la structure. Le type `size_t` représente les tailles en octets renvoyées par `sizeof`.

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

### Q2
#### Solution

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

Ni la distance ni les cases inutilisées de `v` n'interviennent.

### Q3
#### Solution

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

### Q4
#### Solution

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

### Q5
#### Solution

```c
deplacement *d_cons(int k, int pas, deplacement *lst) {
    deplacement *d = alloue(sizeof *d);
    d->k = k;
    d->pas = pas;
    d->suivant = lst;
    return d;
}
```

### Q6
#### Solution

```c
void d_libere(deplacement *lst) {
    while (lst != NULL) {
        deplacement *suite = lst->suivant;
        free(lst);
        lst = suite;
    }
}
```

## II – Implémentation d'une file

### Q7
#### Solution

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

La file n'est pas propriétaire des états.

### Q8
#### Solution

L'élément de rang logique `k`, compté depuis la sortie, est recopié à l'indice `k` du nouveau tableau.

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

Si l'ancienne capacité est nulle, la boucle est vide.

### Q9
#### Solution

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

### Q10
#### Solution

Sans redimensionnement, $C_k=1$. À capacité fixée, modifier la taille d'une unité fait varier $\Phi$ d'au plus 4, par l'inégalité triangulaire. Le coût amorti est donc au plus 5.

Pour un enfilement à partir d'une file pleine de capacité $c>0$, la recopie coûte $2c$ accès et l'insertion un accès. Le potentiel passe de $2c$ à $|4(c+1)-4c|=4$. Le coût amorti vaut donc $2c+1+4-2c=5$.

Enfin, le passage de la capacité 0 à 1, insertion comprise, coûte un accès et porte le potentiel de 0 à 2. **On peut prendre $K=5$.**

### Q11
#### Solution

Par télescopage,

$$
\sum_{k=1}^n C_k \le 5n+\Phi(f_0)-\Phi(f_n).
$$

Le potentiel initial est nul et le potentiel final positif ou nul. **Le coût cumulé est au plus $5n$ accès ; le coût amorti par opération est en $O(1)$.** Les opérations de gestion des indices ajoutent seulement un coût constant par opération ou par case recopiée.

## III – Table de hachage

### Q12
#### Solution

On applique la règle de Horner du chiffre ternaire de poids le plus fort au plus faible.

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

Pour $M=6$, le résultat est au plus $3^{36}-1<2^{63}$.

### Q13
#### Solution

L'unicité de l'écriture en base 3 sur $M^2$ chiffres, zéros initiaux autorisés, donne les mêmes $d_{i,j}$ dans les deux états.

Sur une ligne, les véhicules horizontaux restent ceux de l'état initial, avec les mêmes longueurs et **dans le même ordre**, puisqu'ils ne peuvent se dépasser. La première case marquée 1 appartient au premier de ces véhicules et donne son origine. On consomme sa longueur de cases, puis on cherche la première case marquée 1 restante, et ainsi de suite. La même reconstruction s'applique, de haut en bas, aux véhicules verticaux de chaque colonne à partir des chiffres 2. Tous les véhicules indexés ont donc les mêmes coordonnées : **$e_1=e_2$ au sens de Q2**.

### Q14
#### Solution

Le sondage s'arrête au premier état égal ou à la première case vide. Il y a une case vide par la condition de charge et il n'y a pas de suppression.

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

### Q15
#### Solution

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

On teste la **taille après insertion**. Un doublement suffit : pour $c=1$ on passe de 0 à 1 élément pour 2 cases ; pour $c\ge2$, $m+1\le 2c/3+1\le 4c/3$. En cas de doublon, un pointeur distinct non inséré reste à la charge de l'appelant.

### Q16
#### Solution

Modulo $2^p$, le poids $4^s=2^{2s}$ est nul dès que $2s\ge p$. Ainsi, **l'indice de départ ignorerait toutes les cases sauf les $\lceil p/2\rceil$ premières** si le plateau en contient davantage. D'où des collisions systématiques et de longues séquences de sondage. Pour $p\ge 1$, les puissances de 3, impaires, ne disparaissent pas de cette manière. En outre, le code complet en base 4 sur 36 cases ne tient plus en général dans un `int64_t`.

## IV – Recherche d'une solution optimale

### Q17
#### Solution

```c
int resout(etat *e) {
    file *f = f_nouveau();
    tableh *t = t_nouveau();
    int reponse = -1;
    e->distance = 0;
    t_ajoute(t, e);
    f_enfile(f, e);

    while (f->taille > 0) {
        etat *x = f_defile(f);
        if (e_gagne(x)) {
            reponse = x->distance;
            break;
        }
        deplacement *liste = e_deplacements(x);
        for (deplacement *d = liste; d != NULL; d = d->suivant) {
            etat *y = e_copie(x);
            vehicule *v = &y->v[d->k];
            if (v->direction == 'H') v->j = v->j + d->pas;
            else v->i = v->i + d->pas;
            if (t_contient(t, y)) {
                e_libere(y);
            } else {
                y->distance = x->distance + 1;
                t_ajoute(t, y);
                f_enfile(f, y);
            }
        }
        d_libere(liste);
    }
    f_libere(f);
    t_libere(t);
    return reponse;
}
```

Un déplacement valide, quelle que soit son amplitude, compte pour un arc de coût 1. Le parcours en largeur marque à l'enfilement et défile par distance croissante au sens large. **La première victoire défilée est donc optimale** ; si la file s'épuise, aucun état accessible n'est gagnant. Le nombre d'états est fini.

### Q18
#### Solution

La table devient propriétaire de l'état initial et de chaque copie nouvellement découverte. Une copie rejetée est libérée immédiatement. La file ne contient que des emprunts ; ses changements de capacité libèrent ses anciens tableaux sans détruire les états. Chaque liste de déplacements est libérée après parcours ; le test de victoire précède sa création. Les plateaux auxiliaires du hachage sont libérés en Q12. Dans les deux issues, la file est détruite, puis la table et tous ses états, **une seule fois, y compris `e`**. Le résultat retourné est un entier sauvegardé avant ces destructions.

## Partie B – La casse automobile

## I – Remplir une casse avec le maximum de voitures

### Q19
#### Solution

Une couverture par $k$ voitures occupe exactement $2k$ cases. Or le terrain est un carré de $6\times6$ cases privé du coin supérieur gauche. Ses $36-1=35$ cases ne peuvent donc pas être toutes couvertes. **La taille du terrain doit être paire.**

### Q20
#### Solution

Une voiture occupe deux cases voisines, donc **une noire et une blanche**. Une couverture complète impose autant de noires que de blanches. À gauche, le carré de $6\times6$ cases comporte initialement 18 cases de chaque couleur. Les deux coins opposés retirés sont noirs. Il reste **16 noires et 18 blanches**, donc aucune couverture complète n'est possible.

À droite, colorions en noir la case de gauche de la première ligne et alternons les couleurs en damier. De haut en bas, les effectifs de cases noires sont $1,3,4,4,3,3,2$ et ceux des blanches $1,3,3,4,4,2,1$. Avec **20 noires et 18 blanches**, ce terrain est lui aussi impossible à couvrir entièrement.

### Q21
#### Solution

L'équilibre global ne garantit pas que chaque groupe de cases noires ait assez de voisins blancs distincts. Colorions le terrain de l'énoncé en damier. `N` désigne une case noire, `B` une blanche et `.` une position hors terrain.

```text
.N..
NBNB
..B.
```

Il y a trois cases de chaque couleur. La noire du haut et la noire la plus à gauche ont pour **unique voisine la même blanche**. On ne peut les couvrir toutes deux. Ainsi la condition de Q20 n'est pas suffisante.

### Q22
#### Solution

On considère, comme pour le lemme de Berge, des chemins augmentants de longueur strictement positive. Si l'on admet aussi un chemin réduit à un sommet libre, il ne contient aucune arête et la différence symétrique laisse $C$ inchangé.

Hors du chemin, rien ne change. Chaque sommet intérieur de $w$ perd son unique arête de $C$ et reçoit l'autre arête incidente du chemin. Chaque extrémité, initialement libre, reçoit une arête. Le chemin étant élémentaire, ces modifications laissent au plus une arête par sommet : **$C\mathbin{\Delta}w$ est un couplage**. Pour un chemin augmentant de longueur positive, il y a une arête ajoutée de plus que d'arêtes retirées.

### Q23
#### Solution

```ocaml
let rec delta (conjoint : int option array) (w : int list) : unit =
  match w with
  | x :: y :: suite ->
      conjoint.(x) <- Some y;
      conjoint.(y) <- Some x;
      delta conjoint suite
  | _ -> ()
```

Les nouvelles paires sont celles de rangs $(0,1),(2,3),\ldots$ ; les anciennes liaisons du chemin sont ainsi écrasées des deux côtés.

### Q24
#### Solution

**Pour un chemin élémentaire**, la première arête part d'un noir libre et est hors de $C$. L'alternance impose ensuite les passages blanc vers noir dans $C$ et noir vers blanc hors de $C$ : ce sont exactement les orientations de $G_C$. Réciproquement, suivre ces orientations impose l'alternance ; avec les extrémités libres et l'élémentarité, le chemin est augmentant.

Si « chemin de $G_C$ » autorise les répétitions, la réciproque littérale est fausse. Par exemple, dans la grille

```text
s a b
t d c
```

avec $s$ noir et $C=\{a-b,c-d\}$, la suite $s,a,b,c,d,a,b,c,d,t$ est orientée et non élémentaire. Pour l'algorithme il n'y a pas d'ambiguïté : **un plus court chemin orienté est élémentaire**.

### Q25
#### Solution

`Array.init r f` construit le tableau des `f x` pour les indices de 0 à `r - 1`. `List.filter p l` conserve, dans leur ordre, les éléments de `l` satisfaisant `p`.

```ocaml
let oriente (c : couplage) : int list array =
  Array.init (Array.length c.graphe) (fun x ->
    if x < c.p then
      (match c.conjoint.(x) with
       | None -> c.graphe.(x)
       | Some z -> List.filter (fun y -> y <> z) c.graphe.(x))
    else
      match c.conjoint.(x) with None -> [] | Some n -> [n])
```

### Q26
#### Solution

L'argument de Q24 sur l'orientation vaut pour tout chemin alternant issu d'un noir libre, même si son dernier sommet est apparié. Réciproquement, un plus court chemin orienté depuis les noirs libres est élémentaire et alterne donc au sens du sujet.

`List.iter f l` applique successivement `f` à chaque élément de `l`.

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

Le parcours en largeur multisource calcule les distances depuis l'ensemble des noirs libres. Le minimum sur les blancs libres est la longueur cherchée. Temps : $O(r+|A|)$.

### Q27
#### Solution

Dans le premier emplacement de la fonction `ensemble_hc`, `w` est le préfixe renversé **avant** l'ajout de `x`.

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

La croissance stricte de la distance impose l'élémentarité ; les marques des sommets d'un chemin réussi sont conservées.

### Q28
#### Solution

Dans le second emplacement de la fonction `ensemble_hc`, on parcourt les noirs libres.

```ocaml
for x = 0 to c.p - 1 do
  if dist.dmin <> max_int && est_libre c x && not visite.(x) then
    try chemin x [] with Chemin w -> ensemble := w :: !ensemble
done;
```

Si `dmin` est finie, tout préfixe d'un plus court chemin augmentant réalise la distance de son dernier sommet. Sinon on pourrait raccourcir le trajet orienté jusqu'au blanc libre. Un tel chemin figure donc en entier dans $G_{\mathrm{HK}}$ et la recherche en trouve au moins un.

Une recherche infructueuse a épuisé les prolongements utilisables ; retirer ensuite des sommets ne peut en créer. On obtient donc une famille **maximale pour l'inclusion**, ce qui suffit pour la suite. Le « plus grand ensemble » au sens du cardinal n'est pas garanti par la procédure prescrite. Sur la chaîne $b_1-n_1-b_2-n_2$ avec couplage vide, choisir $n_1-b_2$ interdit tout second chemin. Les chemins $n_1-b_1$ et $n_2-b_2$ étaient pourtant disjoints.

### Q29
#### Solution

```ocaml
let couplage_maximum (g : int list array) (p : int) : int option array =
  let c = { graphe = g; p = p;
            conjoint = Array.make (Array.length g) None } in
  let rec phase () =
    let dist = distance c in
    if dist.dmin = max_int then c.conjoint
    else begin
      List.iter (delta c.conjoint) (ensemble_hc c dist);
      phase ()
    end
  in
  phase ()
```

Les chemins d'une phase sont disjoints, donc les augmentations ne se gênent pas. Toute phase non terminale augmente le cardinal d'au moins un, et celui-ci est majoré par $\lfloor r/2\rfloor$.

Le lemme de Berge caractérise le **maximum de cardinalité**. La seule maximalité pour l'inclusion ne suffit pas, comme le montre la chaîne de Q28. Pour deux couplages $C$ et $D$, chaque sommet de $D\mathbin{\Delta}C$ est incident à au plus une arête de chaque couplage. Les composantes non triviales sont donc des chemins ou des cycles alternés.

Si $D$ était plus grand que $C$, un chemin aurait plus d'arêtes de $D$ que de l'autre couplage, car chaque cycle en contient autant de chaque sorte. Ses deux extrémités seraient libres pour $C$, ce qui donnerait un chemin augmentant. À l'arrêt le couplage est donc maximum.

Chaque phase prend un temps $O(r+|A|)$, car le parcours en profondeur ne développe chaque sommet qu'une fois et les chemins sont disjoints. Une borne polynomiale suffisante en temps est donc $O(r(r+|A|))$.

## II – Remplir une casse avec le maximum de camions

### Q30
#### Solution

Un problème de décision est dans **NP** s'il existe un vérificateur déterministe polynomial et une borne polynomiale sur la longueur des certificats tels qu'une instance est positive si et seulement si au moins un certificat de longueur ainsi bornée est accepté.

Un problème est **NP-difficile** si tout problème de NP s'y réduit par une transformation calculable en temps polynomial préservant la réponse oui/non. Il est **NP-complet** s'il est à la fois NP-difficile et dans NP.

### Q31
#### Solution

`Array.map Array.copy t` construit un nouveau tableau en copiant chaque ligne de `t`. `List.for_all place lst` vérifie les placements dans l'ordre et s'arrête au premier échec.

```ocaml
let est_valide (t : terrain) (n : int) (lst : camion list) : bool =
  if List.length lst <> n then false
  else
    let libre = Array.map Array.copy t in
    let place v =
      let di, dj = match v.d with Horizontal -> 0, 1 | Vertical -> 1, 0 in
      let rec marque k =
        if k = 3 then true
        else
          let i = v.i + k * di in
          let j = v.j + k * dj in
          if i < 0 || i >= Array.length libre ||
             j < 0 || j >= Array.length libre.(i) || not libre.(i).(j)
          then false
          else begin libre.(i).(j) <- false; marque (k + 1) end
      in
      marque 0
    in
    List.for_all place lst
```

La copie du terrain distingue les cases encore utilisables de toutes les autres sans modifier l'entrée.

### Q32
#### Solution

Si $n<0$, la disposition vide satisfait déjà le seuil et le certificat vide suffit.

Pour $n\ge0$, pouvoir placer au moins $n$ camions équivaut à pouvoir en placer exactement $n$, par retrait. Si $3n$ dépasse le nombre de cases, la réponse est non. Sinon, les $n$ positions et directions forment un certificat de taille polynomiale dans le codage explicite du terrain. Q31 le vérifie en temps linéaire en la taille du tableau et de la liste. **Ainsi $3\mathrm{CASSE}\in\mathrm{NP}$.**

### Q33
#### Solution

Tout camion horizontal passe par le milieu de la barre de cinq cases ; le seul camion vertical possible passe aussi par ce milieu. **Il y a donc au plus un camion.** Si $a$, $b$ ou $c$ est disponible, on prend respectivement le triple de gauche, celui de droite ou la colonne. Si les trois cases sont bloquées, aucun triple n'est disponible. La capacité 1 est atteignable exactement lorsque $a\lor b\lor c$ est vrai.

### Q34
#### Solution

Numérotons de 0 ($a$) à 6 ($b$). Si $a$ est bloquée, placer deux camions force les triples $[1,3]$ et $[4,6]$. **La case $b$ est alors bloquée pour le récepteur.**

Si $a$ est libre, on place les triples $[0,2]$ et $[3,5]$. **La case $b$ reste libre pour le récepteur.**

### Q35
#### Solution

Si $a$ est bloquée, le triple horizontal du bas est interdit. Pour deux camions il faut alors le vertical de trois cases et, en haut, les trois cases restantes, dont $b$. Si $a$ est libre, on prend tout le triple du bas et les trois cases les plus à gauche de la rangée du haut. **Le premier cas force la sortie fausse, le second permet la sortie vraie.**

### Q36
#### Solution

Numérotons les lignes de 0 à 4, la colonne de $a$ étant 0. Les bras supérieurs sont aux colonnes $-4$ à $-1$ et 1 à 4. Il y a 17 cases, donc au plus cinq camions.

Si $a$ est bloquée et si l'on laisse aussi $b$ inutilisée, cinq camions doivent couvrir **toutes les 15 cases restantes**. Les cases centrales des lignes 2 et 3 ne peuvent alors être couvertes qu'horizontalement ; ces deux triples empêchent de couvrir les cases de la ligne 1. Contradiction, et de même pour $c$ par symétrie. La configuration à cinq existe avec les deux sorties occupées : prendre les trois cases extérieures de chaque bras, les colonnes $-1$ et 1 des lignes 0 à 2 et le triple de la ligne 3.

Si $a$ est libre, prendre les trois cases intérieures de chaque bras, les colonnes $-1$ et 1 des lignes 1 à 3 et la colonne 0 des lignes 2 à 4. **Les deux sorties sont laissées libres.**

### Q37
#### Solution

On décompose le dessin en gadgets, en suivant les branches de la clause de gauche à celle de droite.

| Élément | Décomposition | Capacité totale |
|---|---|---:|
| Branche extérieure, depuis $x$ | droite de 7, décalage Q35, droite de 4, droite de 7, droite de 4, décalage Q35, droite de 7 | 12 |
| Branche intérieure, depuis $z$ | droites de 4, 7 et 4 | 4 |
| Diviseur de $y$ | Q36 | 5 |
| Deux clauses | deux fois Q33 | 2 |

Chaque camion appartient à un seul gadget : la somme donne une borne supérieure de **23 camions**. Voici un placement l'atteignant. Chaque lettre majuscule représente un camion, `.` une case laissée vide, `-` une case hors terrain.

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

Les ports $x,z$ sont libres du côté de la clause gauche, leurs négations sont bloquées à droite. Les deux sorties du diviseur sont disponibles pour les clauses : `V` et `W` les utilisent. La valuation associée est **$x=y=z=\mathrm{vrai}$**, et le maximum est bien **23**.

### Q38
#### Solution

On réduit **Planar 3SAT à 3CASSE**. On appelle port disponible en sortie un port que le gadget émetteur n'occupe pas avec l'un de ses propres camions.

**Variables et clauses.** On peut limiter les variables à trois occurrences avec un ordre des ports compatible avec le dessin. Pour une variable à $k\ge2$ occurrences, placer dans son voisinage, dans l'ordre cyclique des occurrences, des copies $u_1,\ldots,u_k$, chacune liée à une occurrence. Ajouter sur le cercle les clauses $\neg u_i\lor u_{i+1}$, indices cycliques. Elles imposent l'égalité des copies. Chacune figure une fois avec chaque signe sur le cercle et une troisième fois dans la formule. Une clause binaire se réalise par la seule rangée de cinq cases de Q33, avec les ports $a,b$.

Une ligne de quatre cases avec un camion laisse disponible au choix l'une ou l'autre extrémité, mais jamais les deux : c'est un sélecteur de polarité. Pour une variable à trois occurrences, il faut deux sorties de même signe et une de signe opposé. Voici une réalisation avec des ports bien séparés. Prolonger de trois cases la tige de Q36 au-delà de $a$, d'extrémité nouvelle $a'$. La capacité est au plus 6 (20 cases). Les deux configurations de Q36 donnent six camions :

- sorties $b,c$ disponibles : utiliser le placement qui couvre $a$ et ajouter un camion sur les trois cases neuves ;
- sortie $a'$ disponible : utiliser le placement qui évite $a$ et occupe $b,c$. Ajouter un camion sur $a$ et les deux premières cases neuves.

À six camions, $a'$ et $b$ ne peuvent être disponibles ensemble : les 18 autres cases devraient être couvertes ; le camion au bout de la tige serait forcé sur $a$ et les deux premières cases neuves. Il resterait le problème impossible de Q36 avec $a$ et $b$ interdits. Même preuve avec $c$.

On attribue $b,c$ au signe répété. Ainsi **toutes les sorties disponibles d'un sélecteur sont compatibles avec une même valuation**, et chaque valuation peut être transmise sans perte.

**Fils et dessin.** Dans un couloir droit de $3h+1$ cases, $h$ camions transmettent la disponibilité comme en Q34. Deux tronçons perpendiculaires peuvent partager leur extrémité. Q35, tourné ou réfléchi, corrige les décalages : deux décalages latéraux opposés ramènent sur le même axe en avançant de 4 cases, en plus des tronçons multiples de 3. Zéro, une ou deux telles paires permettent d'ajuster tout résidu modulo 3. On espace les couloirs et les coudes, on aborde les ports transversalement et on ne partage que les cases prévues. Une dilatation par une constante suffisante d'un tracé sur grille permet ces ajustements. Les clauses ternaires sont celles de Q33.

**Coût du tracé.** Si un tracé planaire sur grille de taille polynomiale est disponible, on l'utilise directement. Si l'entrée ne donne **que la formule**, on peut aussi fabriquer un tracé logique polynomial sans supposer un dessin fourni. Réserver une ligne et une colonne par occurrence, groupées respectivement par variable et par clause. Chaque liaison va vers la droite puis vers le bas.

Aux croisements, remplacer localement les deux fils par un carré logique planaire. Avec $u$ entrant à l'ouest et $v$ au nord, calculer au centre le ou exclusif $s=u\oplus v$. Les copies des entrées longent respectivement les bords sud-ouest et nord-est.

La sortie à l'est vaut $s\oplus v=u$ et celle du sud vaut $s\oplus u=v$, par addition modulo 2.

Ce carré s'exprime par des clauses planaires de taille constante. Pour réaliser un ou exclusif, disposer en losange quatre portes NAND (négation du « et »). Calculer $g=u\mathbin{\mathrm{NAND}}v$ au milieu, puis $u\mathbin{\mathrm{NAND}}g$ et $v\mathbin{\mathrm{NAND}}g$ à gauche et à droite. Leur NAND vaut $(u\lor v)\land g$, le ou exclusif voulu. Une porte $z=u\mathbin{\mathrm{NAND}}v$ s'écrit

$$
(\neg u\lor\neg v\lor\neg z)\land(u\lor z)\land(v\lor z).
$$

Placer la clause ternaire au centre du triangle $u,v,z$ et les deux binaires sur ses côtés. Une égalité le long d'un fil s'écrit par deux implications dans son couloir. On obtient ainsi une formule équivalente en satisfiabilité avec un tracé explicite, en un nombre quadratique de blocs au plus en le nombre d'occurrences. La séparation en copies sur un cercle décrite plus haut préserve ce tracé et a un coût polynomial. Les blocs fixes, leurs connexions et le terrain booléen se produisent donc en temps polynomial.

**Seuil et équivalence.** Prendre $n$ égal à la somme des capacités locales, en comptant un camion pour chaque clause. C'est une borne supérieure, car tout camion se trouve sur un unique gadget. Une valuation satisfaisante permet de saturer chaque sélecteur, de transmettre chaque littéral par les fils et de placer dans chaque clause un camion utilisant un port vrai. Réciproquement, atteindre $n$ sature tous les gadgets. Une sortie fausse ne peut devenir vraie le long d'un fil saturé. Chaque camion de clause atteste donc un port dont le littéral est vrai pour la valuation compatible avec les sélecteurs. Toutes les clauses sont satisfaites, y compris les implications entre copies.

La réduction polynomiale prouve la NP-difficulté. Avec Q32, **3CASSE est NP-complet**.

## Bilan

Dans Rush Hour, la file impose l'ordre des distances et la table élimine les revisites sans confondre la configuration et son coût d'accès. Dans la casse, une voiture est exactement une arête d'un couplage ; un camion est au contraire un triple dont les conflits permettent de coder des contraintes booléennes. L'objectif de décision pour les camions est NP-complet, même si vérifier une disposition proposée est facile.
