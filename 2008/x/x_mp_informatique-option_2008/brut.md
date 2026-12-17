# X MP — Informatique (option) 2008 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

**Langage choisi** · OCaml (Caml)

## Présentation du sujet

L’épreuve dure quatre heures et comporte 19 questions. Les deux premières parties construisent les opérations sur les mots et les cordes, arbres binaires qui mémorisent les longueurs. Les deux suivantes étudient le coût d’accès aux feuilles et le rééquilibrage sous contrainte d’ordre, d’abord par classes de Fibonacci, puis par l’algorithme de Garsia–Wachs.

## Partie I — Préliminaires sur les mots

### Q1

#### Solution

L’accumulateur `n` compte les maillons déjà parcourus. Lorsque la liste restante est vide, il contient la longueur du mot.

```ocaml
type mot = int list

let longueurMot (x : mot) =
  let rec compter n = function
    | [] -> n
    | _ :: suite -> compter (n + 1) suite
  in
  compter 0 x
```

### Q2

#### Solution

Le caractère d’indice zéro est la tête. Supprimer la tête diminue de un l’indice du caractère recherché.

```ocaml
let rec iemeCar i (x : mot) =
  match x with
  | [] -> invalid_arg "iemeCar"
  | a :: suite ->
      if i = 0 then a else iemeCar (i - 1) suite
```

### Q3

#### Solution

Pour un préfixe de longueur positive, on conserve la tête devant le préfixe de longueur réduite de la queue.

```ocaml
let rec prefixe k (x : mot) : mot =
  if k = 0 then []
  else
    match x with
    | [] -> invalid_arg "prefixe"
    | a :: suite -> a :: prefixe (k - 1) suite
```

### Q4

#### Solution

Après avoir écarté `k` maillons, on renvoie directement la liste restante.

```ocaml
let rec suffixe k (x : mot) : mot =
  if k = 0 then x
  else
    match x with
    | [] -> invalid_arg "suffixe"
    | _ :: suite -> suffixe (k - 1) suite
```

## Partie II — Opérations sur les cordes

### Q5

#### Solution

**La lecture de la longueur est en temps constant.**

```ocaml
type corde =
  | Vide
  | Feuille of int * mot
  | Noeud of int * corde * corde

let longueur = function
  | Vide -> 0
  | Feuille (n, _) | Noeud (n, _, _) -> n
```

### Q6

#### Solution

On utilise la longueur calculée en Q1. Une feuille non vide garde la liste d’origine.

```ocaml
let nouvelleCorde x =
  let n = longueurMot x in
  if n = 0 then Vide else Feuille (n, x)
```

### Q7

#### Solution

`Vide` est neutre. Dans le cas restant, les deux enfants sont non vides et la longueur mémorisée est leur somme. **La concaténation est en temps constant.**

```ocaml
let concat c1 c2 =
  match c1, c2 with
  | Vide, c | c, Vide -> c
  | _ -> Noeud (longueur c1 + longueur c2, c1, c2)
```

### Q8

#### Solution

Si l’indice atteint la longueur du fils gauche, on passe dans le fils droit et on retranche cette longueur. Dans une feuille, on applique `iemeCar` à l’indice local.

```ocaml
let rec caractere i = function
  | Vide -> invalid_arg "caractere"
  | Feuille (_, x) -> iemeCar i x
  | Noeud (_, g, d) ->
      let ng = longueur g in
      if i < ng then caractere i g
      else caractere (i - ng) d
```

### Q9

#### Solution

L’intervalle demandé est $[i,i+m[$ dans la corde courante. S’il la couvre entièrement, on restitue le sous-arbre d’origine. Dans un nœud, on descend dans un seul enfant si l’intervalle y est inclus. S’il traverse la séparation, la partie de gauche a pour longueur `ng - i` et celle de droite commence à l’indice zéro.

```ocaml
let rec sousCorde i m c =
  if i = 0 && m = longueur c then c
  else
    match c with
    | Vide -> invalid_arg "sousCorde"
    | Feuille (n, x) ->
        let reste = suffixe i x in
        let extrait = if m = n - i then reste else prefixe m reste in
        Feuille (m, extrait)
    | Noeud (_, g, d) ->
        let ng = longueur g in
        if i >= ng then sousCorde (i - ng) m d
        else
          let mg = ng - i in
          if m <= mg then sousCorde i m g
          else concat (sousCorde i mg g) (sousCorde 0 (m - mg) d)
```

La découpe préserve les longueurs et le mot voulu par récurrence sur l’arbre. **Tout sous-arbre entièrement inclus dans l’intervalle est partagé**, directement ou à l’intérieur d’un sous-arbre plus grand partagé. Une feuille tronquée qui conserve la fin de son mot partage également la liste du suffixe.

## Partie III — Équilibrage

### Q10

#### Solution

Le schéma de la page 4 du PDF donne, de gauche à droite, `Ec`, `oleP`, `o`, `lytech`, `ni` et `que`. Les feuilles $A$ à $F$ désignent ces six mots, de longueurs respectives 2, 4, 1, 6, 2 et 3. On note $U\star V$ le nœud obtenu par concaténation.

| Feuille insérée | Cases occupées après l’insertion, dans l’ordre décroissant | Longueurs des blocs |
|---|---|---|
| $A$ | Case 3 · $A$ | 2 |
| $B$ | Case 5 · $A\star B$ | 6 |
| $C$ | Case 5 · $A\star B$, case 2 · $C$ | 6, 1 |
| $D$ | Case 7 · $(A\star B)\star(C\star D)$ | 13 |
| $E$ | Case 7 · $(A\star B)\star(C\star D)$, case 3 · $E$ | 13, 2 |
| $F$ | Case 7 · $(A\star B)\star(C\star D)$, case 5 · $E\star F$ | 13, 5 |

À l’insertion de $D$, le bloc $C\star D$ de longueur 7 remonte jusqu’à la case 5, où il est ajouté à droite de $A\star B$. La longueur obtenue vaut $F_7$, borne exclue de la case 6, d’où la case 7.

La corde renvoyée est

$$\boxed{c_{\text{équilibrée}}=\bigl((A\star B)\star(C\star D)\bigr)\star(E\star F)}$$

Elle représente **`EcolePolytechnique`**. Ses quatre premières feuilles sont à profondeur 3 et les deux dernières à profondeur 2.

$$\boxed{\operatorname{Coût}(c)=3(2+4+1+6)+2(2+3)}$$

Son coût est **49**, contre 58 dans l’arbre initial.

### Q11

#### Solution

La case d’indice 44 contient la borne supérieure de la dernière classe. Elle est calculée par la même récurrence que les autres.

```ocaml
let tailleMax = 44
let fib = Array.make (tailleMax + 1) 0

let initialiserFib () =
  fib.(0) <- 0;
  fib.(1) <- 1;
  for i = 2 to tailleMax do
    fib.(i) <- fib.(i - 1) + fib.(i - 2)
  done

let () = initialiserFib ()
```

### Q12

#### Solution

La longueur de la fusion est au moins $F_i$ par la précondition. Une fusion qui atteindrait $F_{44}$ ne tient dans aucune case et les reports ne peuvent que l’allonger. On détecte ce cas avant l’addition. On efface chaque case traversée au retour de l’appel récursif, ce qui préserve `file` en cas de saturation.

```ocaml
let file = Array.make tailleMax Vide

let rec inserer c i =
  let bloc = file.(i) in
  if longueur c >= fib.(tailleMax) - longueur bloc then
    invalid_arg "inserer : tableau file sature";
  let fusion = concat bloc c in
  if longueur fusion < fib.(i + 1) then
    file.(i) <- fusion
  else begin
    inserer fusion (i + 1);
    file.(i) <- Vide
  end
```

En case 43, une fusion admissible est stockée puisque sa longueur est strictement inférieure à $F_{44}$. Une longueur totale strictement inférieure à $F_{44}$ suffit donc pour que toutes les insertions de Q14 tiennent dans le tableau.

### Q13

#### Solution

À l’étape $i$, la corde à insérer a une longueur au moins $F_i$ et une hauteur au plus $i-2$. Si la case $i$ est vide, la fusion conserve ces propriétés. Si la case est occupée, les deux cordes ont une longueur au moins $F_i$. En notant $s$ la longueur de la fusion, on a

$$s\ge 2F_i$$

$$2F_i\ge F_{i+1}$$

La seconde inégalité découle de $F_{i-1}\le F_i$. La fusion de deux cordes non vides part donc toujours en retenue et sa hauteur est au plus $i-1$. Avec une case vide, une éventuelle retenue a elle aussi une hauteur au plus $i-1$. Dans les deux cas, un report satisfait la précondition de l’appel à l’indice $i+1$.

**Une corde déposée dans la case $i$ satisfait l’invariant**, puisque le dépôt se fait nécessairement dans une case vide et dans la bonne classe de longueur. Un report libère la case après le succès de l’insertion à un indice supérieur. Les cases hors du trajet de l’insertion conservent leur valeur.

### Q14

#### Solution

On parcourt les feuilles de gauche à droite. Lors d’une insertion à la case $i$, les blocs d’indices inférieurs déjà rencontrés sont intégrés à la retenue, derrière le bloc éventuellement présent en $i$. La lecture par indices décroissants représente ainsi, après chaque insertion, le préfixe des feuilles déjà traité.

On assemble ensuite depuis les indices faibles, en plaçant chaque nouveau bloc **à gauche** de l’accumulateur. Cela donne les blocs dans l’ordre décroissant, avec les concaténations parenthésées à droite.

```ocaml
let equilibrer c =
  Array.fill file 0 tailleMax Vide;
  let rec placer = function
    | Vide -> ()
    | Feuille _ as feuille -> inserer feuille 2
    | Noeud (_, g, d) ->
        placer g;
        placer d
  in
  placer c;
  let resultat = ref Vide in
  for i = 2 to tailleMax - 1 do
    resultat := concat file.(i) !resultat
  done;
  !resultat
```

Chaque feuille est admissible au départ en case 2, puisqu’elle a une hauteur nulle et une longueur au moins $F_2$. Une corde vide produit `Vide`.

### Q15

#### Solution

Notons $R_i$ l’accumulateur après la case $i$ et prenons $R_1$ vide. Pour $i\ge2$, montrons que la hauteur de $R_i$ est au plus $i-1$. La hauteur de $R_1$ vaut zéro. À l’étape $i$, $R_{i-1}$ et le bloc de la case $i$ ont tous deux une hauteur au plus $i-2$. Leur concaténation augmente le maximum d’au plus un, d’où la borne par récurrence.

Soit $j$ le plus grand indice d’une case occupée. Le résultat est $R_j$ et sa hauteur $h$ vérifie $h+1\le j$. Sa longueur $n$ contient au moins celle du bloc de la case $j$. On a donc $n\ge F_j$, et la croissance de Fibonacci donne

$$\boxed{n\ge F_{h+1}}$$

L’inégalité admise entraîne $n\ge\varphi^h/\sqrt{5}$. En prenant le logarithme, on obtient

$$h\le\log_\varphi(n)+\log_\varphi(\sqrt{5})$$

Chaque caractère contribue au plus $h$ au coût total. Ainsi

$$\boxed{\operatorname{Coût}(c)\le n\bigl(\log_\varphi(n)+\log_\varphi(\sqrt{5})\bigr)}$$

On peut prendre **$K=\log_\varphi(\sqrt{5})$**.

## Partie IV — Équilibrage optimal

### Q16

#### Solution

L’auxiliaire prend en argument la première case libre et renvoie la prochaine case libre. Après l’écriture des $k+1$ feuilles, le dernier indice écrit est $k$.

```ocaml
let maxf = 1000
let q = Array.make maxf Vide

let initialiserQ c =
  let rec remplir i = function
    | Vide -> i
    | Feuille _ as feuille ->
        q.(i) <- feuille;
        i + 1
    | Noeud (_, g, d) ->
        let j = remplir i g in
        remplir j d
  in
  remplir 0 c - 1
```

Comme le permet l’énoncé, on suppose la fonction `phase1 : corde -> corde` déjà écrite.

### Q17

#### Solution

On repère chaque occurrence par son indice initial. Sur une corde auxiliaire de mots à valeurs entières, on remplace le premier caractère de chaque feuille par cet indice, sans changer sa longueur. Les feuilles sont non vides, ce qui rend ce marquage possible. Les décisions de `phase1` dépendent uniquement des longueurs et des positions, donc les fusions et réinsertions sont les mêmes sur les deux entrées. Les deux arbres de phase 1 ont la même forme et les indices de l’arbre auxiliaire identifient les occurrences de `c1` à leurs positions correspondantes.

```ocaml
let prof = Array.make maxf 0

let initialiserProf c c1 =
  let prochain = ref 0 in
  let rec reperer = function
    | Vide -> Vide
    | Feuille (n, _ :: suite) ->
        let i = !prochain in
        incr prochain;
        Feuille (n, i :: suite)
    | Feuille (_, []) -> assert false
    | Noeud (n, g, d) ->
        let g_repere = reperer g in
        let d_repere = reperer d in
        Noeud (n, g_repere, d_repere)
  in
  let c1_reperee = phase1 (reperer c) in
  ignore (initialiserQ c);
  let rec relever p arbre repere =
    match arbre, repere with
    | Feuille _, Feuille (_, i :: _) -> prof.(i) <- p
    | Noeud (_, g, d), Noeud (_, g_repere, d_repere) ->
        relever (p + 1) g g_repere;
        relever (p + 1) d d_repere
    | _ -> assert false
  in
  relever 0 c1 c1_reperee
```

Au départ de `relever` la profondeur est nulle. Elle augmente d’une unité à chaque descente. **`prof.(i)` contient la profondeur de l’occurrence $x_i$ dans `c1`**, même si plusieurs occurrences ont le même mot ou partagent un objet feuille. L’appel à `initialiserQ c` remet les feuilles originales dans `q` après la phase sur la corde repérée.

### Q18

#### Solution

On maintient l’indice de la première feuille encore disponible. En entrant dans un sous-arbre à profondeur $p$, cette feuille est celle située le plus à gauche dans ce sous-arbre. Si sa profondeur vaut $p$, le sous-arbre se réduit à elle. Sinon, elle est plus profonde et la racine du sous-arbre a deux enfants. On lit successivement l’enfant gauche et l’enfant droit à profondeur $p+1$.

```ocaml
let reconstruire () =
  let prochain = ref 0 in
  let rec lire p =
    let i = !prochain in
    if prof.(i) = p then begin
      incr prochain;
      q.(i)
    end else begin
      let g = lire (p + 1) in
      let d = lire (p + 1) in
      concat g d
    end
  in
  lire 0
```

Par récurrence sur un arbre dont l’existence est admise, chaque appel reconstruit le sous-arbre correspondant et consomme exactement ses feuilles. **L’appel à la racine consomme donc les $k+1$ feuilles, en ordre**, avec les profondeurs demandées. Les anciennes valeurs au-delà de l’indice $k$ ne sont jamais consultées.

### Q19

#### Solution

```ocaml
let equilibrerOpt c =
  match c with
  | Vide -> Vide
  | _ ->
      let c1 = phase1 c in
      initialiserProf c c1;
      reconstruire ()
```

La corde reconstruite possède les feuilles originales dans leur ordre. Chaque occurrence conserve sa profondeur $p_i$ de la phase 1, donc la somme pondérée des profondeurs est conservée. **Le coût atteint l’optimum pour l’ordre des feuilles imposé**, par le résultat admis sur la phase 1.

## Bilan

Les longueurs mémorisées rendent la concaténation immédiate et dirigent l’accès aux caractères. L’extraction réutilise les sous-arbres inclus dans l’intervalle. L’équilibrage de Fibonacci borne la hauteur et le coût total, tandis que Garsia–Wachs réalise l’optimum du coût en conservant l’ordre des feuilles.
