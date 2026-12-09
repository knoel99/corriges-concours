# Centrale-Supélec MPI — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve, d'une durée de 4 heures, comporte 46 questions. Elle part des règles du go pour construire un moteur de jeu en C, exploite une base de parties par sélection et hachage, puis programme une recherche de Monte-Carlo concurrente en OCaml. La dernière partie est une réduction polynomiale à un problème de stratégie gagnante. Certaines figures ne conservent que leurs légendes et leurs repères dans l'extrait fourni.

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
Pour chaque couleur, on additionne ses pierres et les intersections vides dont **tous** les voisins sont de cette couleur. La position est finale : les deux scores totalisent **25** et le gagnant a **au moins 13 points**. Les pierres du goban de droite de la figure 2 ne sont pas reproduites dans l'extrait ; ni le nombre de libertés de D, ni les scores individuels, ni la couleur gagnante ne s'en déduisent.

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
    goban g = {.d = d, .m = calloc((size_t)d * d, sizeof(int))};
    if (g.m == NULL) abort();
    return g;
}
```

`calloc` initialise les $d^2$ entiers à zéro. Le tableau appartient à l'appelant.

### Q4
#### Solution

Ligne 5 : `int k = 0;`. Les quatre conditions, dans l'ordre des lignes 6 à 9, sont `i > 0`, `i < g.d - 1`, `j > 0`, `j < g.d - 1`. Ainsi `k` compte exactement les voisins inscrits.

### Q5
#### Solution

On parcourt en profondeur la composante de `p` en utilisant le goban résultat comme tableau de marquage. L'auxiliaire ci-dessous, appelé en `u`, ignore une pierre déjà copiée ou une case de couleur différente de `c` ; sinon il copie la pierre et poursuit la visite par tous ses voisins.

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
    for (int i = 0; i < g.d; ++i)
        for (int j = 0; j < g.d; ++j) {
            position u = pos(i, j);
            if (lire(g, u) != 0) continue;
            voisins v = pos_voisins(g, u);
            for (int k = 0; k < v.nb; ++k)
                if (lire(r, v.t[k]) != 0) {
                    ++n;
                    break;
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
    for (int k = 0; k < v.nb; ++k) {
        position u = v.t[k];
        if (lire(g, u) == adv && liberte(g, u) == 0)
            retire_groupe(g, u);
    }
    assert(liberte(g, p) > 0);
}
```

Seuls les groupes adverses voisins ont pu perdre une liberté. Si un groupe capturé touchait `p` en plusieurs points, les tests suivants y trouvent des cases vides. On vérifie le non-suicide **après** les captures. Avec les assertions actives, il y a au plus cinq calculs de libertés et au plus $d^2$ pierres retirées : **temps $\Theta(d^2)$**. L'historique n'est pas examiné.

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

Invariant à l'entrée de l'itération `i` : le tableau d'entrée est une permutation de l'original ; son préfixe de longueur `i` et celui de `r` contiennent dans l'ordre croissant les `i` plus petites valeurs, avec leurs multiplicités. C'est vrai pour le préfixe vide. L'échange place le minimum du suffixe à sa première case et l'ajoute au résultat, d'où l'hérédité. À la sortie `i == k`, l'invariant donne la postcondition. Le nombre de comparaisons est $\sum_{i=0}^{k-1}(n-i-1)$, d'où **$O(nk)$** pour $k\geq1$.

### Q12
#### Solution

On maintient une **file de priorité à maximum** contenant les $k$ plus petites valeurs déjà rencontrées. À partir des $k$ premières, chaque valeur suivante remplace le maximum seulement si elle lui est inférieure. Un tas binaire en tableau de taille $k$ donne le maximum en $O(1)$ et rétablit l'ordre du tas en $O(\log k)$ après remplacement. D'où **$O(n\log(k+1))$** en temps et **$O(k)$** en espace pour $k\geq1$. Les valeurs n'ont pas à être rendues triées.

### Q13
#### Solution

Supposons que sur une entrée à valeurs distinctes le minimum et le deuxième minimum ne soient pas comparés. Échangeons leurs positions. Toute comparaison effectuée conserve son résultat : face à un tiers, les deux valeurs sont toutes deux plus petites. Par récurrence, l'algorithme effectue les mêmes opérations et renvoie le même indice, alors que l'indice correct a changé. **La comparaison est nécessaire.**

### Q14
#### Solution

Organiser un tournoi équilibré d'indices ; le plus petit gagne chaque match. Comparer d'abord les paires $(2i,2i+1)$, puis apparier de même les vainqueurs de chaque tour. Pour chaque vainqueur on conserve les indices des adversaires qu'il a battus **directement**. Après $n-1$ matchs, le champion est l'indice du minimum. Le deuxième minimum n'a pu perdre que contre lui : on cherche le minimum parmi ses $\log_2 n$ adversaires directs. Le nombre total de comparaisons est
$$\boxed{n+\log_2 n-2}.$$

### III.B — Hachage de Zobrist

### Q15
#### Solution

À distance de Manhattan $r>0$ du centre il y a $4r$ positions. Le motif a donc $2i(i+1)$ positions, centre exclu, avec au plus quatre états par position. Le nombre de motifs est majoré par
$$\boxed{4^{2i(i+1)}}.$$
Pour $i=1$, cette borne vaut **256**, et certaines dispositions de bords sont impossibles. Devant des millions d'observations de coups et de nombreuses positions observées à chaque tour, la couverture des motifs **réalisables** de zoom 1 est une hypothèse plausible, non une certitude combinatoire.

### Q16
#### Solution

Notons $A_E,A_S,A_O,A_N$ les colonnes de la figure 4, dans l'ordre. Au centre `(7,6)`, les couleurs est, sud et ouest sont à lire en `(7,7)`, `(8,6)` et `(7,5)`. Le nord `(6,6)` est initialement libre puisque Blanc y joue. Ainsi
$$h=A_E(c_E)\oplus A_S(c_S)\oplus A_O(c_O)\oplus \mathtt{01111011}.$$
Les trois premières couleurs ne sont pas lisibles dans la figure 3 droite extraite. Pour le changement indiqué, en l'absence d'autre changement dans le motif, on retire le terme nord vide et on introduit le terme nord blanc :
$$h'=h\oplus\mathtt{01111011}\oplus\mathtt{00110100}.$$
En effet $x\oplus x=0$. **Le masque de mise à jour vaut `01001111`** ; la valeur numérique initiale reste indéterminée.

### Q17
#### Solution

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

Le motif d'un goban vide peut contenir des positions hors bord ; il faut tenir compte du centre choisi.

### Q18
#### Solution

```c
void maj_n(t_hachage table, uint64_t* tableau_hache,
           goban gN, position p) {
    if (lire(gN, p) == 0) {
        uint64_t h = tableau_hache[indice(gN, p)];
        ++table.t[h % table.nt].n;
    }
}

void maj_v(t_hachage table, uint64_t* tableau_hache,
           goban gN, goban gB, position p) {
    if (lire(gN, p) == 0 && lire(gB, p) == 1) {
        uint64_t h = tableau_hache[indice(gN, p)];
        ++table.t[h % table.nt].v;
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
    return (float)o.v / o.n;
}
```

On évalue un motif observé. La qualité définie avant Q21 est **choix / observations**, et non son inverse.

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
let js = function Noir -> Blanc | Blanc -> Noir
```

### IV.A — Simulation de partie pour évaluer une configuration

### Q25
#### Solution

```ocaml
let rec sim_defaut g j =
  match strategie_defaut g j with
  | exception Pas_de_coup_valide -> gagnant g
  | p -> sim_defaut (joue g p j) (js j)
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

Les deux compteurs sont lus dans **la même section critique** ; `prior` est immuable.

### Q28
#### Solution

Il n'y a pas d'égalités. Les victoires blanches sont au nombre de $n_a-v_a$ et la probabilité blanche a priori vaut $1-\mathrm{prior}_a$. La valeur à maximiser est donc
$$V_a^B=\begin{cases}
(n_a-v_a)/n_a+(1-\mathrm{prior}_a)/(1+n_a) & \text{si }n_a>0,\\
1-\mathrm{prior}_a & \text{si }n_a=0.
\end{cases}$$

### Q29
#### Solution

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
  if nt < 0 then invalid_arg "nt";
  let rec lancer k acc =
    if k = 0 then acc
    else
      let t = Thread.create
        (fun () -> ignore (descente_remontee_arbre g j a)) () in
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
  if ns < 0 then invalid_arg "ns";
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

Au niveau des ports, l'arbre a deux continuations normales :

```text
Choix de Blanc à la bifurcation
  gauche : jeu forcé de poursuite ; la réserve continue à gauche
  droite : jeu forcé de poursuite ; la réserve continue à droite
```

Pour développer chaque branche en coups, il faut marquer après chaque pose les libertés de la **réserve entière**. Quand Blanc néglige une unique liberté, la sanction de Noir est de la prendre. Aux nœuds de Noir il faut tester, pour toute réponse autre que la poursuite prescrite, la réplique qui sécurise la réserve, éventuellement suivie d'un second coup. Les numéros 1 à 6 subsistent mais pas les pierres de la figure 7(a) : les deux suites numérotées et l'arbre prouvant la borne de deux coups ne sont pas déterminables à partir de ces seuls repères.

### Q40
#### Solution

La modification de principe est de **décaler le choix d'un demi-tour**. Au lieu que la jonction soit d'emblée accessible à Blanc avec deux directions, ménager dans l'arrivée une lacune obligatoire : seule liberté de la réserve, elle doit être comblée par Blanc et doit ouvrir alors deux libertés, une à l'entrée de chaque bras. Noir condamne l'un des bras ; Blanc doit emprunter l'autre sous peine de capture. Les continuations forcées et les menaces qui interdisent de jouer ailleurs doivent être conservées. C'est toujours Blanc qui entre dans le gadget, mais **Noir peut imposer l'une ou l'autre sortie**. La validation pierre par pierre de cette modification demande la figure 7(a).

### Q41
#### Solution

Le circuit de valuation qui suit requiert un **raccord orienté** : reprendre le trajet commun après l'un ou l'autre parcours sans pouvoir, par ce raccord, valider le parcours opposé. Pour identifier le fonctionnement de 7(b), il faut partir de chaque port, examiner les coups en 1 et 2 en comptant les libertés de la réserve, puis tester un passage en sens inverse. Les ports, leurs liaisons et les couleurs ne sont pas visibles ; l'identification locale exacte et sa preuve ne se déduisent pas du « 1 2 » extrait.

### Q42
#### Solution

Le test requis, abordé par le bas, a pour table :

| Section transversale | Issue du test |
|---|---|
| Déjà reliée à la réserve | Blanc gagne |
| Non reliée à la réserve | Noir gagne |

C'est **l'appartenance à la même composante**, non la seule présence de pierres blanches en haut, qui doit distinguer les deux cas. Pour le prouver sur 7(c), on suit les mêmes coups d'entrée avec et sans connexion préalable : il faut exhiber, dans le premier cas, la sauvegarde définitive du groupe et, dans le second, sa capture forcée avant toute sortie du gadget. Cette vérification des coups n'est pas lisible dans l'extrait. La suite utilise le contrat du test indiqué par l'énoncé.

### Q43
#### Solution

Dans le montage de la figure 8, Noir répond à la bifurcation blanche par la poursuite prescrite dans le bras choisi. Il ne laisse pas Blanc ouvrir le second bras ; le raccord au tronçon suivant ne rouvre pas la branche abandonnée. S'écarter de la poursuite quand la réserve est menacée en permet la capture. En répétant cette défense à chaque étage, **au plus un des deux témoins $v_i,\neg v_i$ est relié** pour chaque variable.

### Q44
#### Solution

Fixons une valuation. À l'étage $i$, Blanc choisit le bras du haut si $v_i$ est vrai et celui du bas sinon. Les deux continuations normales rejoignent l'entrée de l'étage suivant. Par récurrence, à l'issue de la traversée, **le témoin de chaque littéral prescrit est relié**. Si Noir abandonne la poursuite au prix de la sauvegarde de la réserve, Blanc a déjà atteint son objectif de jeu.

### Q45
#### Solution

Ajouter **avant le choix blanc du littéral** un sélecteur noir : vérifier la clause courante, ou visiter l'une des régions intérieures. Des choix binaires `N` suffisent pour plusieurs régions. Le trajet « vérifier » conserve les deux choix binaires `B` donnant accès aux trois tests. Il ne suffirait pas de tracer les nouveaux tuyaux à travers les anciens.

Voici une réalisation au niveau des gadgets qui permet de traverser la barrière. À chaque croisement nécessaire entre **deux trajets alternatifs** (vérification courante et dérivation intérieure), employer un raccord et deux tests :

- Marquer par le passage la section d'entrée de chacun des deux trajets, notés 1 et 2, et faire converger les entrées. Seule l'entrée empruntée est reliée en amont du raccord.
- À la sortie du raccord, `N` annonce la sortie 1 ou 2. Sur la sortie $i$, `B` peut continuer ou **tester l'entrée opposée**. Si Noir a changé de trajet, ce témoin est relié et Blanc gagne. Si Noir a conservé le trajet, une contestation fait perdre Blanc.
- Ce remplacement est plan : dans l'ordre circulaire entrée 1, sortie 2, sortie 1, entrée 2, les entrées sont voisines entre elles, les sorties aussi, et chaque fil de contestation rejoint l'entrée voisine de sa sortie.

Un même croisement n'est pas réutilisé : les deux routes correspondent à des décisions exclusives au sélecteur. **Noir peut atteindre une entrée intérieure sans que Blanc puisse lui substituer le test de la clause extérieure ; s'il choisit la clause extérieure, Blanc garde ses trois littéraux.**

### Q46
#### Solution

À partir du dessin rectiligne fourni :

1. Placer la réserve à l'entrée d'une chaîne de sélecteurs blancs de variables (figure 8). Chacun offre un tronçon témoin positif et un négatif, puis rejoint le sélecteur suivant. Placer les prises de test des occurrences sur le tronçon de leur littéral.
2. Après les variables, donner la main de décision à Noir par des embranchements `N` desservant les clauses, au-dessus et au-dessous de la chaîne. Pour les clauses enjambées, descendre dans les régions emboîtées par Q45. Dans la clause retenue, Blanc choisit l'un des trois tests. Le trait initial est à Blanc sur l'entrée du montage.
3. Utiliser la réserve décisive du sujet : sa sauvegarde donne la victoire blanche, sa capture la victoire noire. Les gadgets sont de taille constante. Les coordonnées du dessin peuvent être remplacées par leurs rangs, puis espacées pour les ports, les tuyaux et les tests. Il y a un nombre polynomial de segments et au plus un nombre polynomial de croisements de dérivations à remplacer par Q45. Le circuit occupe donc une grille d'aire polynomiale ; une réserve dominant les points disputés dans ce circuit ne demande elle aussi qu'une aire polynomiale. Le plateau se construit en temps polynomial.

**Si la formule est satisfiable**, Blanc choisit un modèle par Q44. Quelle que soit la clause désignée par Noir, elle possède un littéral vrai. Son test trouve le témoin relié : Blanc gagne.

**Si la formule est insatisfiable**, Noir impose l'exclusivité de Q43. Les témoins reliés sont compatibles avec une valuation, que l'on complète arbitrairement si nécessaire. Une clause est fausse pour cette valuation ; aucun de ses trois témoins n'est relié. Noir choisit cette clause : tout choix blanc échoue. Les déviations hors des continuations forcées ne sauvent pas la réserve.

Ainsi **Rectilinear Planar 3SAT se réduit polynomialement au go généralisé**, qui est **NP-dur**. Rien ici n'établit son appartenance à NP.

## Bilan

Les coûts déterminants sont ceux du parcours de composante, de la sélection partielle et du nombre de sondes de hachage. Dans l'arbre concurrent, la correction tient à deux invariants : sérialiser la sélection locale et remplacer exactement les pertes virtuelles par une visite réelle. Dans la réduction, le choix blanc code l'existence d'une valuation et d'un littéral, le choix noir la possibilité de contester n'importe quelle clause.
