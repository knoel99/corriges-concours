# Centrale-Supélec MPI — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/86a681c2d62ccc9fb0f8c2cb2ef172841c228383#diff-a55aa9a58d0b72e197ead8ecf49207d494e045ce0df99d6ba469e7cb2a4de2e1) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures, comporte 46 questions. Elle part des règles du go pour construire un moteur de jeu en C, exploite une base de parties par sélection et hachage, puis programme une recherche de Monte-Carlo concurrente en OCaml. La dernière partie est une réduction polynomiale à un problème de stratégie gagnante.

## Partie I — Introduction au jeu de go

### I.A — Présentation du sujet

On utilise les règles simplifiées de l'énoncé, notamment sa définition du contrôle d'une intersection.

### I.B — Présentation et règles du jeu de go

Un groupe est une composante pour le voisinage orthogonal entre pierres de même couleur. Ses libertés sont des **intersections distinctes**, libres et voisines du groupe.

### I.C — Généralités sur le jeu de go

### Q1
#### Solution

Soit $G$ la composante de D. En notant $V(u)$ l'ensemble des voisins de $u$, la réponse au premier comptage est le cardinal de
$$\left(\bigcup_{u\in G} V(u)\right)\cap\{\text{intersections libres}\}.$$
En numérotant les lignes et colonnes à partir de 0, ce groupe noir a **deux libertés**, en $(1,0)$ et $(3,0)$. Ce sont aussi les deux intersections libres contrôlées par Noir. Les quatre autres intersections libres, $(0,4)$, $(1,3)$, $(2,4)$ et $(4,3)$, sont contrôlées par Blanc. Noir a 8 pierres et marque **10 points**. Blanc a 11 pierres et marque **15 points**. **Blanc gagne.**

### Q2
#### Solution

Toute intersection occupée a un unique propriétaire. Une intersection vide a au moins un voisin sur le goban standard ; elle ne peut donc être entourée exclusivement de Noir et exclusivement de Blanc. En configuration finale, elle est contrôlée par l'un ou l'autre. Ainsi $S_N+S_B=19^2=361$. **Une somme impaire ne peut être la somme de deux scores entiers égaux : il y a un gagnant.**

## Partie II — Implémentation du jeu de go

Dans le code C, on reprend les types et fonctions fournis. On suppose les dimensions et les tailles représentables, notamment pour l'indexation de `lire` et `ecrire`.

### Q3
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

La boucle initialise les $d^2$ entiers à zéro. Le tableau appartient à l'appelant.

### Q4
#### Solution

Ligne 5 : `int k = 0;`. Les quatre conditions, dans l'ordre des lignes 6 à 9, sont `i > 0`, `i < g.d - 1`, `j > 0`, `j < g.d - 1`. Ainsi `k` compte exactement les voisins inscrits.

### Q5
#### Solution

On parcourt en profondeur la composante de `p` en utilisant le goban résultat comme tableau de marquage. L'auxiliaire ci-dessous, appelé en `u`, ignore une pierre déjà copiée ou une case de couleur différente de `c` ; sinon il copie la pierre et poursuit la visite par tous ses voisins.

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

Toute pierre copiée est reliée à `p` par un chemin de couleur `c`. Réciproquement, tous ces chemins sont explorés puisque les voisins de chaque pierre marquée sont examinés. Pour un groupe de taille $s$, la visite coûte $\Theta(s)$ ; avec l'initialisation du résultat, **le temps total est $\Theta(d^2)$**. La pile occupe $O(s)$ cases.

### Q6
#### Solution

Les lignes du tableau sont séparées par `/` ; `X` désigne Noir, `O` Blanc, `.` une intersection libre.

| Goban | `p` | Libertés attendues | Valeur du code | Intérêt |
|---|---|---:|---:|---|
| `.../.X./...` | `(1,1)` | 4 | 4 | Pierre intérieure isolée |
| `XXO/.../...` | `(0,0)` | 2 | 2 | Groupe au bord ; le voisin blanc n'est pas une liberté |
| `XX./X../...` | `(0,0)` | 3 | 4 | La case `(1,1)` est vue deux fois |
| `XXX/X.X/XXX` | `(0,0)` | 1 | 4 | L'unique liberté est vue depuis quatre pierres |

Le code compte des **contacts** avec des cases vides, non des cases vides distinctes.

### Q7
#### Solution

On parcourt les intersections libres du goban réel ; on compte chacune une seule fois dès que l'on trouve un de ses voisins dans le groupe.

```c
int liberte(goban g, position p) {
    goban r = groupe(g, p);
    int n = 0;
    for (int i = 0; i < g.d; i = i + 1)
        for (int j = 0; j < g.d; j = j + 1) {
            position u = pos(i, j);
            if (lire(g, u) == 0) {
                voisins v = pos_voisins(g, u);
                for (int k = 0; k < v.nb; k = k + 1)
                    if (lire(r, v.t[k]) != 0) {
                        n = n + 1;
                        break;
                    }
            }
        }
    free(r.m);
    return n;
}
```

Le seul tableau alloué pendant l'appel est libéré. Le temps est $\Theta(d^2)$.

### Q8
#### Solution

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

L'effacement tient lieu de marquage ; il précède la récursion. Chaque pierre du groupe est effacée une fois et provoque au plus quatre appels : **temps $\Theta(s)$**.

### Q9
#### Solution

On suppose la partie en cours et `couleur` au trait.

```c
void joue(goban g, position p, int couleur) {
    assert(couleur == 1 || couleur == 2);
    assert(0 <= p.i && p.i < g.d && 0 <= p.j && p.j < g.d);
    assert(lire(g, p) == 0);
    ecrire(g, p, couleur);
    int adv = 3 - couleur;
    voisins v = pos_voisins(g, p);
    for (int k = 0; k < v.nb; k = k + 1) {
        position u = v.t[k];
        if (lire(g, u) == adv && liberte(g, u) == 0)
            retire_groupe(g, u);
    }
    assert(liberte(g, p) > 0);
}
```

Seuls les groupes adverses voisins ont pu perdre une liberté. Deux groupes adverses distincts sont disjoints et non adjacents, car des pierres adverses adjacentes appartiennent au même groupe. Retirer l'un ne donne donc aucune liberté à l'autre. Si un groupe capturé touchait `p` en plusieurs points, les tests suivants y trouvent des cases vides. On vérifie le non-suicide **après** les captures. Avec les assertions actives, il y a au plus cinq calculs de libertés et au plus $d^2$ pierres retirées : **temps $\Theta(d^2)$**. L'historique n'est pas examiné.

## Partie III — Prédiction et évaluation d'un prochain coup

### Q10
#### Solution

La profondeur moyenne estimée est
$$\frac{29{,}4\times10^6}{160\,000}=183{,}75\ \text{coups par partie}.$$
Pour une partie type de 184 coups, en négligeant captures et interdictions, le nombre de choix passe de 361 avant le premier coup à $361-183$ avant le dernier. La demi-somme donne **environ 270 coups possibles**. C'est un ordre de grandeur, pas une largeur mesurée. Un arbre uniforme de cette largeur et de cette profondeur aurait de l'ordre de $270^{184}$ feuilles : **une recherche min-max exhaustive n'est pas envisageable**.

### III.A — K plus proches voisins

### Q11
#### Solution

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

Invariant à l'entrée de l'itération `i` : le tableau d'entrée est une permutation de l'original ; son préfixe de longueur `i` et celui de `r` contiennent dans l'ordre croissant les `i` plus petites valeurs, avec leurs multiplicités. C'est vrai pour le préfixe vide. Dans la boucle interne, `b` est l'indice d'un minimum parmi les cases d'indices `i` à `j - 1` déjà examinées. On l'initialise à `i` et on le remplace si la nouvelle valeur est plus petite. L'échange place donc le minimum du suffixe à sa première case et l'ajoute au résultat, d'où l'hérédité. À la sortie `i == k`, l'invariant donne la postcondition. Le nombre de comparaisons est $\sum_{i=0}^{k-1}(n-i-1)$, d'où **$O(nk)$** pour $k\geq1$.

### Q12
#### Solution

On maintient une **file de priorité à maximum** contenant les $k$ plus petites valeurs déjà rencontrées. À partir des $k$ premières, chaque valeur suivante remplace le maximum seulement si elle lui est inférieure.

Un tas binaire en tableau de taille $k$ donne le maximum en $O(1)$ et rétablit l'ordre du tas en $O(\log k)$ après remplacement. D'où **$O(n\log(k+1))$** en temps et **$O(k)$** en espace pour $k\geq1$. Les valeurs n'ont pas à être rendues triées.

### Q13
#### Solution

Supposons que sur une entrée à valeurs distinctes le minimum et le deuxième minimum ne soient pas comparés. Échangeons leurs positions. Toute comparaison effectuée conserve son résultat : face à un tiers, les deux valeurs sont toutes deux plus petites. Par récurrence, l'algorithme effectue les mêmes opérations et renvoie le même indice, alors que l'indice correct a changé. **La comparaison est nécessaire.**

### Q14
#### Solution

Organiser un tournoi équilibré d'indices, où la plus petite distance gagne chaque match. Comparer d'abord les paires $(2i,2i+1)$, puis apparier de même les vainqueurs de chaque tour. Pour chaque vainqueur on conserve les indices des adversaires qu'il a battus **directement**. Après $n-1$ matchs, chacun éliminant un indice, le champion est l'indice du minimum. Le deuxième minimum n'a pu perdre que contre lui. Comme le nombre de concurrents est divisé par deux à chaque tour, le champion a $\log_2 n$ adversaires directs. Il faut $\log_2 n-1$ comparaisons pour trouver celui de plus petite distance. Le total vaut
$$n-1+(\log_2 n-1)=\boxed{n+\log_2 n-2}.$$

### III.B — Hachage de Zobrist

### Q15
#### Solution

À distance de Manhattan $r>0$ du centre il y a $4r$ positions. Le motif a donc $2i(i+1)$ positions, centre exclu, avec au plus quatre états par position. Le nombre de motifs est majoré par
$$\boxed{4^{2i(i+1)}}.$$
Pour $i=1$, cette borne vaut **256**, et certaines dispositions de bords sont impossibles. Devant des millions d'observations de coups et de nombreuses positions observées à chaque tour, la couverture des motifs **réalisables** de zoom 1 est une hypothèse plausible, non une certitude combinatoire.

### Q16
#### Solution

Autour de `(7,6)`, l'est `(7,7)` est libre, le sud `(8,6)` est blanc, l'ouest `(7,5)` est noir et le nord `(6,6)` est libre. Les colonnes de la figure 4 donnent

$$
\begin{aligned}
h &= \mathtt{00001111}\oplus\mathtt{10001101}\oplus\mathtt{01101001}\oplus\mathtt{01111011} \\
  &= \mathtt{10010000}.
\end{aligned}
$$

La pose blanche en `(6,6)` ne capture aucune pierre. On annule le terme nord vide par $x\oplus x=0$, puis on ajoute le terme nord blanc.

$$
\begin{aligned}
h' &= h\oplus\mathtt{01111011}\oplus\mathtt{00110100} \\
   &= h\oplus\mathtt{01001111} \\
   &= \mathtt{11011111}.
\end{aligned}
$$

### Q17
#### Solution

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

Le motif d'un goban vide peut contenir des positions hors bord ; il faut tenir compte du centre choisi.

### Q18
#### Solution

```c
void maj_n(t_hachage table, uint64_t* tableau_hache,
           goban gN, position p) {
    if (lire(gN, p) == 0) {
        uint64_t h = tableau_hache[indice(gN, p)];
        size_t k = h % table.nt;
        table.t[k].n = table.t[k].n + 1;
    }
}

void maj_v(t_hachage table, uint64_t* tableau_hache,
           goban gN, goban gB, position p) {
    if (lire(gN, p) == 0 && lire(gB, p) == 1) {
        uint64_t h = tableau_hache[indice(gN, p)];
        size_t k = h % table.nt;
        table.t[k].v = table.t[k].v + 1;
    }
}

void maj_h(uint64_t* tableau_hache, goban gN, goban gNs,
           int zoom, position p) {
    size_t i = indice(gN, p);
    tableau_hache[i] = maj_hachage(p, gN, gNs, zoom, tableau_hache[i]);
}
```

Le coup choisi est l'unique passage de libre à noir. Les captures ne créent pas d'autre passage de ce type. On entretient le hachage **à tous les centres**, même occupés.

### Q19
#### Solution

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

En tête d'itération, `n` est au trait noir et `h` correspond à son goban. Il suffit d'un successeur pour compter le coup ; un deuxième successeur n'est requis que pour préparer l'itération suivante.

### Q20
#### Solution

Pour **un centre et un zoom fixés**, une pose ou un retrait dans le motif coûte deux XOR : retrait de l'ancien terme et ajout du nouveau. Il y a $c$ poses. Sur une partie issue du goban vide, chaque pierre retirée a été posée, donc le nombre cumulé de retraits $R$ est au plus $c$. Après l'initialisation, le nombre de XOR est ainsi **au plus $2(c+R)\leq4c$**, même en présence de captures groupées.

### Q21
#### Solution

```c
bool appartient(position p, goban g, t_hachage table, int zoom) {
    uint64_t h = hachage(p, g, zoom);
    return table.t[h % table.nt].n > 0;
}
```

Sous l'hypothèse d'absence de collisions, c'est exactement le test d'observation du motif.

### Q22
#### Solution

```c
float evalue_zoom(position p, goban g, t_hachage table, int zoom) {
    observation o = table.t[hachage(p, g, zoom) % table.nt];
    assert(o.n > 0);
    double choix = o.v;
    return choix / o.n;
}
```

On évalue un motif observé. Le libellé de Q22 inverse les deux termes de la définition donnée avant Q21. On suit cette définition et on calcule la fréquence de choix, **$v/n$**, qui reste définie lorsque $v=0$.

### Q23
#### Solution

```c
float evaluation(position p, goban g, tt_hachage tt) {
    assert(tt.nz >= 2);
    int a = 1, b = tt.nz;
    while (b - a > 1) {
        int m = a + (b - a) / 2;
        if (appartient(p, g, tt.t[m], m)) a = m;
        else b = m;
    }
    return evalue_zoom(p, g, tt.t[a], a);
}
```

La présence au zoom $m$ entraîne la présence à tout zoom inférieur : il suffit de restreindre le motif à la même position de la même observation. Les zooms présents forment un préfixe, non vide par Q15. Invariant : `a` est présent et `b` absent ou égal à la sentinelle `tt.nz`. Le test au milieu conserve l'invariant. L'entier positif `b-a` décroît strictement et est au plus divisé par deux à l'arrondi supérieur près. À la sortie `b=a+1`, `a` est le dernier zoom présent. **$O(\log n_z)$ consultations** et $O(1)$ espace auxiliaire. C'est un temps logarithmique si le hachage consulté est disponible en temps constant ; le coût d'un recalcul des clés doit sinon être ajouté.

## Partie IV — Recherche arborescente de Monte-Carlo

### Q24
#### Solution

```ocaml
let js j =
  match j with
  | Noir -> Blanc
  | Blanc -> Noir
```

### IV.A — Simulation de partie pour évaluer une configuration

### Q25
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

L'exception signale que le **goban courant** est final.

### IV.B — Valeur d'action

### Q26
#### Solution

```ocaml
let etiq (N (e, _)) = e
```

### Q27
#### Solution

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

Les deux compteurs sont lus dans **la même section critique** ; `prior` est immuable.

### Q28
#### Solution

Il n'y a pas d'égalités. Les victoires blanches sont au nombre de $n_a-v_a$ et la probabilité blanche a priori vaut $1-\mathrm{prior}_a$. La valeur à maximiser est donc

$$
V_a^B=\begin{cases}
(n_a-v_a)/n_a+(1-\mathrm{prior}_a)/(1+n_a) & \text{si }n_a>0,\\
1-\mathrm{prior}_a & \text{si }n_a=0.
\end{cases}
$$

### Q29
#### Solution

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

Sur une liste non vide, l'auxiliaire rend le premier maximiseur, sa valeur et les autres éléments dans l'ordre. L'égalité est tranchée en faveur de la tête. Il y a un seul appel à `f` par élément.

### IV.C — Descente et remontée dans l'arbre

### Q30
#### Solution

```ocaml
let descente_remontee_arbre g j a =
  let rec visite g j (N (e, fils)) dn dv =
    let w =
      match fils with
      | [] -> sim_defaut g j
      | _ ->
          let score = if j = Noir then valeurActionNoir
                      else valeurActionBlanc in
          let vvirt = if j = Blanc then 5 else 0 in
          let b = sous_verrou e.t (fun () ->
            let b, _ = popargmax fils score in
            let eb = etiq b in
            sous_verrou eb.t (fun () ->
              eb.n <- eb.n + 5;
              eb.v <- eb.v + vvirt);
            b)
          in
          visite (joue g (etiq b).pos j) (js j) b 5 vvirt
    in
    sous_verrou e.t (fun () ->
      e.n <- e.n - dn + 1;
      e.v <- e.v - dv + (if w = Noir then 1 else 0));
    w
  in
  visite g j a 0 0
```

`dn,dv` est la contribution virtuelle de **cet appel**, installée dans le nœud par son parent ; elle est nulle à la racine. Une défaite virtuelle de Blanc est une victoire virtuelle de Noir. Le verrou du parent couvre le choix et l'installation des défaites dans le fils. Il est relâché avant la descente. À la remontée, on remplace atomiquement la contribution virtuelle par le résultat réel, y compris à la feuille.

### IV.D — Expansion de l'arbre

### Q31
#### Solution

```ocaml
let expansion_feuille g j =
  List.map (fun (p, q) ->
    N ({n = 0; v = 0; prior = q; pos = p; t = Mutex.create ()}, []))
    (liste_coup_prior g j)
```

Chaque enfant possède son propre mutex.

### Q32
#### Solution

```ocaml
let rec expansion g j (N (e, fils)) =
  match fils with
  | [] -> N (e, expansion_feuille g j)
  | _ ->
      let b, _ = popargmax fils (fun x -> (etiq x).n) in
      let p = (etiq b).pos in
      let nouveau = expansion (joue g p j) (js j) b in
      N (e, List.map
          (fun x -> if (etiq x).pos = p then nouveau else x) fils)
```

À un même parent, les positions des coups distinguent les enfants. Seule la branche choisie est reconstruite. L'expansion se fait hors des phases concurrentes ; une feuille terminale reste sans enfant.

### IV.E — Algorithme complet

### Q33
#### Solution

```ocaml
let attendre ts = List.iter Thread.join ts
```

### Q34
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
  attendre (lancer nt []);
  expansion g j a
```

Tous les fils sont lancés avant le premier `join`.

### Q35
#### Solution

Chaque descente récursive s'effectue dans un sous-arbre strict d'un arbre fini. La simulation termine par l'hypothèse sur les parties. Dans Q30, le seul verrou que puisse demander un fil **alors qu'il en détient déjà un** est celui d'un fils du nœud verrouillé. Les profondeurs croîtraient strictement le long d'un cycle d'attente, ce qui est impossible. Aucune simulation, récursion de descente ou attente de fin de fil ne conserve un verrou. Sous l'hypothèse usuelle de progression des fils, leurs opérations, en nombre fini, terminent. Les `join` reviennent, puis l'expansion, récursive sur la hauteur, termine. **Pas d'interblocage.**

### Q36
#### Solution

```ocaml
let recherche_arborescente ns nt g j a =
  if ns < 0 then failwith "ns" else ();
  let rec boucle k a =
    if k = 0 then a
    else boucle (k - 1) (etape_complete nt g j a)
  in
  let N (_, fils) = boucle ns a in
  match fils with
  | [] -> raise Pas_de_coup_valide
  | _ ->
      let b, _ = popargmax fils (fun x -> (etiq x).n) in
      (b, (etiq b).pos)
```

Pour sélectionner un coup on suppose la racine jouable et, si `ns = 0`, déjà étendue. Le résultat est bien **(sous-arbre du coup choisi, position)**.

## Partie V — Complexité du problème de la stratégie gagnante au go

### Q37
#### Solution

Un problème de décision appartient à **NP** si ses instances positives, et elles seules, admettent un certificat de taille polynomiale vérifiable en temps polynomial par un algorithme déterministe. Il est **NP-dur** si tout problème de NP se réduit à lui par une réduction polynomiale : une transformation calculable en temps polynomial qui préserve la réponse oui/non. Il est **NP-complet** s'il est NP-dur et appartient à NP. Exemple : **CLIQUE** (un graphe donné contient-il une clique d'au moins $k$ sommets ?).

### Q38
#### Solution

Le gadget des **deux yeux** fournit deux libertés distinctes, chacune entourée par le groupe blanc vivant. Tant que Blanc conserve ses yeux, un premier coup noir dans l'un d'eux ne capture pas ce groupe, qui possède encore l'autre liberté. La pierre noire n'aurait elle-même aucune liberté : ce coup serait un suicide interdit. Noir ne pouvant fermer les deux yeux en un seul coup, **le groupe, réserve comprise après connexion, est insaisissable**.

### Q39
#### Solution

Notons $G$ et $D$ les libertés en aval des tuyaux gauche et droit. Les deux branches normales sont **Blanc 2, Noir 1, Blanc 3, Noir 4** à gauche et **Blanc 1, Noir 2, Blanc 5, Noir 6** à droite. Voici l'arbre des réponses, avec la symétrie $1\leftrightarrow2$, $5\leftrightarrow3$, $6\leftrightarrow4$ pour traiter le côté gauche.

```text
Blanc 1 → libertés {2, 5}
  Noir 2 → liberté {5}
    Blanc 5 → libertés {6, D}
      Noir 6 → sortie droite, liberté {D}
      Noir ailleurs → Blanc 6 relie la réserve aux yeux de droite
    Blanc ailleurs → Noir 5 capture la réserve
  Noir ailleurs → Blanc 2 capture les trois pierres noires centrales
                  puis Blanc rejoint les yeux du bas au coup suivant
Blanc 2 → branche symétrique
Blanc ailleurs → Noir bloque le côté que ce coup a pu favoriser
                  puis capture à l'entrée de l'autre tuyau
```

Les trois pierres noires centrales, juste sous la bifurcation, ont pour seules libertés 1 et 2 au départ. Les prendre ouvre trois jonctions entre la réserve et les yeux du bas. Noir ne peut en fermer qu'une par coup. Si le premier coup blanc est hors de 1 et 2, il peut préparer au plus un des bras isolés. Par exemple, s'il prépare le bras gauche, Noir ferme 2. Blanc doit jouer 1 pour échapper à une capture immédiate et Noir capture alors en 5. L'autre cas est symétrique. Chaque sanction prend au plus deux coups du joueur qui l'applique.

### Q40
#### Solution

Retirer la pierre blanche **entre 1 et 2** et poser d'avance des pierres blanches en **3 et 5**. La case retirée est la seule liberté de la réserve. Blanc doit la remplir, ce qui ouvre les libertés 1 et 2 au tour de Noir. Si Noir ferme 1, Blanc joue 2 et rejoint aussitôt le tuyau gauche, dont les deux libertés sont 4 et $G$. Noir doit fermer 4 pour empêcher Blanc de rejoindre les yeux. Symétriquement, Noir ferme 2 pour imposer **Blanc 1, Noir 6**, puis la sortie droite. Si Noir ne joue ni 1 ni 2 au moment du choix, Blanc choisit un bras dont l'accès aux yeux latéraux (4 ou 6) est libre. Noir doit alors parer à la fois cet accès et l'ouverture des yeux du bas par l'autre case centrale. Blanc utilise l'accès qui subsiste.

### Q41
#### Solution

Le gadget est une **confluence vers le bas**. En arrivant par la gauche, la réserve a pour seule liberté 1. Blanc joue 1 et rejoint le tuyau inférieur. Il reste alors deux libertés, 2 et la liberté en aval. Noir doit fermer 2 : sinon Blanc 2 capture les trois pierres noires juste au-dessus de la jonction et peut relier la réserve aux yeux par l'une des trois cases libérées, même après une réponse noire. En arrivant par la droite, les rôles de 1 et 2 s'échangent. La réponse noire isole l'autre entrée, ce qui permet de retrouver une sortie commune en gardant séparé le tuyau qui n'a pas servi.

### Q42
#### Solution

Lors d'un passage transversal, **Blanc 4** relie les deux tronçons horizontaux. La case 1 devient une liberté de la réserve, en plus de la sortie transversale. **Noir 1** est nécessaire pour empêcher Blanc de rejoindre les yeux de gauche en jouant lui-même en 1.

Au test, la réserve arrive du bas avec pour seule liberté 3, que Blanc joue. Deux cas se présentent :

- **Tuyau transversal déjà parcouru.** Noir a fermé 1. Après Blanc 3, la seule liberté restante est 2. Noir 2 capture la réserve et gagne.
- **Tuyau transversal jamais parcouru.** Après Blanc 3, les libertés sont 1 et 2. Si Noir joue 1, Blanc 2 prend la pierre noire située juste au-dessus de 2 et relie la réserve aux yeux de gauche. Si Noir joue ailleurs, Blanc 1 rejoint directement ces mêmes yeux. Blanc sauve la réserve et gagne.

### Q43
#### Solution

Dans le montage de la figure 8, Noir répond à la bifurcation blanche par la poursuite prescrite dans le bras choisi. Il ferme l'autre bras à l'entrée du branchement et à la confluence. Si Blanc joue ailleurs que sur les continuations de Q39 et Q41, Noir capture la réserve. En répétant cette défense à chaque étage, **au plus un des deux témoins $v_i,\neg v_i$ est relié** pour chaque variable, et exactement un lorsque Blanc poursuit jusqu'à la sortie.

### Q44
#### Solution

Fixons une valuation. À l'étage $i$, Blanc choisit le bras du haut si $v_i$ est vrai et celui du bas sinon. Les deux continuations normales rejoignent l'entrée de l'étage suivant. Par récurrence, à l'issue de la traversée, **le témoin de chaque littéral prescrit est relié**. Si Noir abandonne la poursuite au prix de la sauvegarde de la réserve, Blanc a déjà atteint son objectif de jeu.

### Q45
#### Solution

Ajouter **avant le choix blanc du littéral** un sélecteur noir : vérifier la clause courante, ou visiter l'une des régions intérieures. Des choix binaires `N` suffisent pour plusieurs régions. Le trajet « vérifier » conserve les deux choix binaires `B` donnant accès aux trois tests. Il ne suffirait pas de tracer les nouveaux tuyaux à travers les anciens.

Voici une réalisation au niveau des gadgets qui permet de traverser la barrière. À chaque croisement nécessaire entre **deux trajets alternatifs** (vérification courante et dérivation intérieure), employer un raccord et deux tests :

- Marquer par le passage la section d'entrée de chacun des deux trajets, notés 1 et 2, et faire converger les entrées. Seule l'entrée empruntée est reliée en amont du raccord.
- À la sortie du raccord, `B` choisit la sortie 1 ou 2. Sur la sortie $i$, `N` peut continuer ou **tester l'entrée opposée**. Si Blanc a changé de trajet, ce témoin est relié et Noir gagne par Q42. Si Blanc a conservé le trajet, le témoin est vierge et le test ferait gagner Blanc.
- Ce remplacement est plan : dans l'ordre circulaire entrée 1, sortie 2, sortie 1, entrée 2, les entrées sont voisines entre elles, les sorties aussi, et chaque fil de contestation rejoint l'entrée voisine de sa sortie.

Un même croisement n'est pas réutilisé : les deux routes correspondent à des décisions exclusives au sélecteur. **Noir peut atteindre une entrée intérieure sans que Blanc puisse lui substituer le test de la clause extérieure ; s'il choisit la clause extérieure, Blanc garde ses trois littéraux.**

### Q46
#### Solution

À partir du dessin rectiligne fourni :

1. Placer la réserve à l'entrée d'une chaîne de sélecteurs blancs de variables (figure 8). Chaque variable offre un tronçon supérieur pour les occurrences positives et un tronçon inférieur pour les occurrences négatives. Par Q42, Blanc gagne en testant un tronçon vierge. Pour coder une variable vraie, Blanc emprunte donc le tronçon inférieur, et pour une variable fausse le tronçon supérieur. Poser un test sur le tronçon de chaque occurrence, aux emplacements du dessin fourni.
2. Après les variables, contourner l'extrémité de la chaîne et donner la main de décision à Noir par des embranchements `N` desservant les clauses de chaque côté. Pour les clauses enjambées, descendre dans les régions emboîtées par Q45. Les dérivations franchissent les branches de vérification qui resteraient inutilisées sur ce trajet. Dans la clause retenue, Blanc choisit l'un des trois tests. Le trait initial est à Blanc sur l'entrée du montage.
3. Utiliser la réserve décisive du sujet : sa sauvegarde donne la victoire blanche, sa capture la victoire noire. Les gadgets sont de taille constante. Les coordonnées du dessin peuvent être remplacées par leurs rangs, puis espacées pour les ports, les tuyaux et les tests. Il y a un nombre polynomial de segments et au plus un nombre polynomial de croisements de dérivations à remplacer par Q45. Le circuit occupe donc une grille d'aire polynomiale ; une réserve dominant les points disputés dans ce circuit ne demande elle aussi qu'une aire polynomiale. Le plateau se construit en temps polynomial.

**Si la formule est satisfiable**, Blanc code un modèle par les choix de Q44 appliqués à la valuation complémentaire. Quelle que soit la clause désignée par Noir, elle possède un littéral vrai, dont le tuyau est vierge. Blanc gagne en testant ce tuyau par Q42. Si la formule ne contient aucune clause, on peut directement renvoyer un goban final gagné par Blanc.

**Si la formule est insatisfiable**, Noir applique la défense de Q43. Si Blanc poursuit jusqu'au choix des clauses, exactement un tuyau par variable est relié et ces choix définissent une valuation selon le codage ci-dessus. Noir choisit une clause fausse pour cette valuation. Les trois tuyaux de ses littéraux sont reliés, donc tout test fait gagner Noir. Les déviations blanches hors des continuations forcées entraînent aussi la capture de la réserve.

Ainsi **Rectilinear Planar 3SAT se réduit polynomialement au go généralisé**, qui est **NP-dur**. Rien ici n'établit son appartenance à NP.

## Bilan

Les coûts déterminants sont ceux du parcours de composante, de la sélection partielle et du nombre de sondes de hachage. Dans l'arbre concurrent, la correction tient à deux invariants : sérialiser la sélection locale et remplacer exactement les pertes virtuelles par une visite réelle. Dans la réduction, le choix blanc code l'existence d'une valuation et d'un littéral, le choix noir la possibilité de contester n'importe quelle clause.
