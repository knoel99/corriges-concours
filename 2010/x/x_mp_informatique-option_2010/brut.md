# X MP — Informatique (option) 2010 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Plus proche ancêtre commun » comporte 18 questions. Elle traite successivement du calcul direct dans un arbre, de la réduction à un minimum sur un tour eulérien, des opérations sur les bits, du cas des arbres binaires complets et de la réduction inverse d'un minimum sur un segment à un problème d'ancêtre commun.

**Langage choisi** · Caml (syntaxe OCaml). Dans les quatre premières parties, `a` désigne l'arbre donné et `n` son nombre de nœuds. Les procédures de remplissage sont appelées avant les requêtes correspondantes. Les identifiants Caml `matrice`, `b` et `binv` représentent les tableaux $M$, $B$ et $B^{-1}$ de l'énoncé.

```ocaml
type arbre = Noeud of int * arbre list
```

## Partie I — Une solution simple

### Q1

#### Solution

La taille d'un sous-arbre est un plus la somme des tailles des sous-arbres de ses fils. La fonction récursive renvoie cette taille après l'avoir écrite dans le tableau.

```ocaml
let taille = Array.make n 0

let remplir_taille () =
  let rec visiter (Noeud (i, fils)) =
    let total =
      List.fold_left (fun somme enfant -> somme + visiter enfant) 1 fils
    in
    taille.(i) <- total;
    total
  in
  ignore (visiter a)
```

Chaque nœud est visité une fois et chaque cellule d'une liste de fils est traitée une fois. Il y a $n-1$ cellules au total, d'où **un temps en $O(n)$**.

### Q2

#### Solution

Par (P), le sous-arbre $j$ occupe exactement l'intervalle d'entiers allant de $j$ à $j+\mathrm{taille}[j]-1$. On teste son appartenance en **temps constant**.

```ocaml
let appartient i j =
  j <= i && i < j + taille.(j)
```

### Q3

#### Solution

On part de la racine. Tant qu'un fils du nœud courant contient les deux cibles, on descend chez ce fils.

```ocaml
let ppac1 i j =
  let rec descendre (Noeud (u, fils)) =
    let rec chercher = function
      | [] -> u
      | (Noeud (v, _) as enfant) :: suite ->
          if appartient i v && appartient j v then descendre enfant
          else chercher suite
    in
    chercher fils
  in
  descendre a
```

Le nœud courant est toujours un ancêtre commun. Si aucun fils ne convient, soit une cible est le nœud courant, soit les cibles sont dans deux sous-arbres de fils distincts. Dans les deux cas, le nœud courant est leur PPAC. Les listes de fils parcourues correspondent à des nœuds distincts et comptent ensemble au plus $n-1$ cellules. **Le temps est en $O(n)$.**

## Partie II — Une solution plus efficace

### Q4

#### Solution

Le premier terme du tour est la racine. Chaque arête est ensuite parcourue une fois vers son fils et une fois en sens inverse. On ajoute un terme à l'arrivée de chaque traversée. Comme l'arbre a $n-1$ arêtes, la longueur du tour est

$$\boxed{m=2n-1}$$

### Q5

#### Solution

Le curseur est l'indice de la prochaine case à écrire. On enregistre la première occurrence de chaque nœud au moment d'y entrer.

```ocaml
let m = 2 * (n - 1) + 1
let euler = Array.make m 0
let index = Array.make n 0

let remplir_euler () =
  let curseur = ref 0 in
  let emettre i =
    euler.(!curseur) <- i;
    incr curseur
  in
  let rec visiter (Noeud (i, fils)) =
    index.(i) <- !curseur;
    emettre i;
    List.iter (fun enfant -> visiter enfant; emettre i) fils
  in
  visiter a
```

L'entrée dans chaque nœud et les retours de ses fils reproduisent la définition du tour. Les $m$ écritures et les visites des $n$ nœuds prennent **un temps en $O(n)$**.

### Q6

#### Solution

Soit $u$ le PPAC de $i$ et $j$. Dans le tour, la visite du sous-arbre $u$ forme un bloc contigu qui contient toutes les occurrences de ses nœuds. Le segment entre les occurrences choisies de $i$ et $j$ est donc inclus dans ce bloc. Par (P), toutes ses étiquettes sont au moins égales à $u$.

Si $u$ est l'une des deux cibles, il apparaît à une extrémité du segment. Sinon, les cibles sont dans deux sous-arbres de fils distincts de $u$. Le tour écrit $u$ entre les visites de ces deux sous-arbres. **Dans les deux cas, $u$ est le minimum du segment**, quel que soit le choix des occurrences.

### Q7

#### Solution

Pour $x\geq 2$, une puissance $2^r$ avec $r\geq 1$ est inférieure ou égale à $x$ si et seulement si $2^{r-1}$ est inférieure ou égale au quotient entier de $x$ par deux. À $x=1$, l'exposant maximal est zéro.

```ocaml
let rec log2 x =
  if x = 1 then 0
  else 1 + log2 (x / 2)
```

La fonction calcule **$\lfloor\log_2 x\rfloor$** en $O(1+\log x)$ opérations.

### Q8

#### Solution

Un bloc de longueur un a pour minimum son unique élément. Un bloc de longueur $2^j$, pour $j\geq 1$, se découpe en deux blocs contigus de longueur $2^{j-1}$. Ainsi,

$$M[i][j]=\min\bigl(M[i][j-1],M[i+2^{j-1}][j-1]\bigr)$$

On calcule les colonnes dans l'ordre croissant. On préremplit aussi une table des logarithmes entiers des longueurs pour la Q9.

```ocaml
let k = log2 m
let matrice = Array.make_matrix m (k + 1) 0
let log_longueur = Array.make (m + 1) 0

let remplir_M () =
  for longueur = 2 to m do
    log_longueur.(longueur) <- 1 + log_longueur.(longueur / 2)
  done;
  for i = 0 to m - 1 do
    matrice.(i).(0) <- euler.(i)
  done;
  for j = 1 to k do
    let demi = 1 lsl (j - 1) in
    for i = 0 to m - 2 * demi do
      matrice.(i).(j) <-
        min matrice.(i).(j - 1) matrice.(i + demi).(j - 1)
    done
  done
```

On remplit au plus $m(k+1)$ cases de $M$ en temps constant par case. La table auxiliaire coûte $O(m)$ grâce à la récurrence de la Q7. **Le temps et l'espace du prétraitement sont en $O(n\log n)$ pour $n\geq 2$**, avec un coût constant si $n=1$.

### Q9

#### Solution

On note $L$ la longueur $j-i+1$ et $H$ la plus grande puissance de deux inférieure ou égale à $L$. Les blocs de longueur $H$ qui commencent en $i$ et qui finissent en $j$ sont inclus dans le segment et le couvrent, puisque $L<2H$. Le minimum du segment est donc le minimum de leurs deux minima, même si les blocs se recouvrent.

```ocaml
let minimum i j =
  let exposant = log_longueur.(j - i + 1) in
  let longueur = 1 lsl exposant in
  min matrice.(i).(exposant) matrice.(j - longueur + 1).(exposant)
```

La table donne l'exposant par un seul accès. **La requête est en temps constant.**

### Q10

#### Solution

On ordonne les indices des deux occurrences et on applique la Q6. **La requête est en temps constant.**

```ocaml
let ppac2 i j =
  let p = index.(i) and q = index.(j) in
  minimum (min p q) (max p q)
```

## Partie III — Opérations sur les bits des entiers primitifs

### Q11

#### Solution

Pour $x>0$, on effectue des décalages à droite jusqu'à obtenir $1$. Chaque décalage abaisse d'une unité l'indice du bit de poids fort. Le nombre de décalages donne donc **l'indice recherché** et vaut au plus $N-1$.

```ocaml
let bit_fort x =
  let rec chercher y indice =
    if y = 1 then indice
    else chercher (y lsr 1) (indice + 1)
  in
  chercher x 0
```

Le temps est en **$O(N)$**.

### Q12

#### Solution

On remplace la version précédente et on préremplit la table pour les entiers de $1$ à $255$. On utilise $-1$ en case zéro comme sentinelle, uniquement pour initialiser la récurrence. Un décalage permet de garder les bits de rang au moins $16$ quand ils existent. Dans la moitié qui contient le bit recherché, un test indique si la valeur tient sur un octet ou s'il faut encore la décaler de huit bits.

```ocaml
let bit_octet =
  let table = Array.make 256 (-1) in
  for x = 1 to 255 do
    table.(x) <- 1 + table.(x / 2)
  done;
  table

let bit_fort x =
  if x < 256 then bit_octet.(x)
  else if x < 65536 then 8 + bit_octet.(x lsr 8)
  else
    let haut = x lsr 16 in
    if haut < 256 then 16 + bit_octet.(haut)
    else 24 + bit_octet.(haut lsr 8)
```

Dans chaque branche, la valeur consultée est entre $1$ et $255$. Dans la dernière, $x<2^{30}$ assure que le décalage de $24$ positions au total laisse au plus six bits. Un décalage ne s'exécute que lorsque la valeur testée est assez grande pour que sa largeur le permette. **Il y a au plus deux décalages par appel.**

## Partie IV — Cas particulier d’un arbre binaire complet

### Q13

#### Solution

On prend le premier fils à gauche et le second à droite. Pour un nœud interne de hauteur $h$, son code comporte un bit d'arrêt au rang $h$ et des zéros aux rangs inférieurs. Le fils gauche efface le bit de rang $h$ et place son bit d'arrêt au rang $h-1$. Le fils droit conserve le bit de rang $h$ et place son bit d'arrêt au même rang $h-1$. Ainsi, à partir du code du père, on soustrait $2^{h-1}$ à gauche et on l'ajoute à droite.

```ocaml
let b = Array.make n 0
let binv = Array.make (n + 1) 0

let remplir_B () =
  let rec visiter (Noeud (i, fils)) code poids =
    b.(i) <- code;
    binv.(code) <- i;
    match fils with
    | [] -> ()
    | [gauche; droite] ->
        let demi = poids lsr 1 in
        visiter gauche (code - demi) demi;
        visiter droite (code + demi) demi
    | _ -> assert false
  in
  let poids_racine = n / 2 + 1 in
  visiter a poids_racine poids_racine
```

Le poids d'arrêt de la racine vaut $2^d$, soit $\lfloor n/2\rfloor+1$, et constitue à lui seul son code. À chaque appel, `poids` est le poids du bit d'arrêt. On visite chaque nœud une fois, en **temps total $O(n)$**.

### Q14

#### Solution

Comme les nœuds sont incomparables pour l'ascendance, leurs chemins se séparent avant le bit d'arrêt de chacun de leurs codes. Le bit de poids fort du OU exclusif représente la première bifurcation. Les bits de rang strictement supérieur à $k$ codent le chemin commun et le bit de rang $k$ code le premier choix de fils différent. **L'indice $k$ est la hauteur du PPAC $u$.**

On conserve le préfixe commun, on met le bit de rang $k$ à $1$ et on efface les bits de rang inférieur. En notation Caml, **le code du PPAC est `((b.(i) lsr k) lor 1) lsl k`**.

### Q15

#### Solution

On suppose les tableaux `taille`, `b` et `binv` remplis. Les tests d'ascendance couvrent aussi le cas d'égalité. Dans le cas restant, le OU exclusif est non nul et la Q14 donne le code dont on lit l'inverse.

```ocaml
let ppac3 i j =
  if appartient j i then i
  else if appartient i j then j
  else
    let code = b.(i) in
    let k = bit_fort (code lxor b.(j)) in
    binv.(((code lsr k) lor 1) lsl k)
```

Avec la version de la Q12, chaque branche utilise un nombre borné d'opérations primitives. **La requête est en temps constant.**

## Partie V — Application

### Q16

#### Solution

Chaque nœud créé correspond à un sous-problème non vide. Sur les $n$ sous-problèmes, chacun examine au plus $n$ éléments, d'où une borne $O(n^2)$. Si $T$ est strictement croissant, le minimum est toujours en tête du segment et le seul appel récursif porte sur un segment de longueur inférieure d'une unité. Le coût est alors proportionnel à la somme des longueurs de $1$ à $n$. **Le pire cas est en $\Theta(n^2)$.**

### Q17

#### Solution

La pile contient la branche droite en ordre inverse. Chaque fragment a pour racine un nœud de cette branche et contient son éventuel sous-arbre gauche dans la liste de fils. Son lien droit est représenté par la présence du fragment précédent dans l'ordre de la pile.

À l'insertion de $v$, on dépile les racines de valeur strictement supérieure à $v$. On recolle les fragments retirés de bas en haut dans l'arbre, en attachant à droite de chaque racine le sous-arbre déjà recollé. Le résultat devient le fils gauche éventuel de $v$. On empile $v$ au-dessus du préfixe conservé. À la fin, on recolle de la même manière tous les fragments qui restent.

```ocaml
let construire_A t =
  let avec_droit (Noeud (valeur, fils) as noeud) = function
    | None -> noeud
    | Some droite -> Noeud (valeur, fils @ [droite])
  in
  let rec inserer valeur pile retires =
    match pile with
    | (Noeud (v, _) as tete) :: suite when v > valeur ->
        inserer valeur suite (Some (avec_droit tete retires))
    | _ ->
        let fils = match retires with None -> [] | Some gauche -> [gauche] in
        Noeud (valeur, fils) :: pile
  in
  let pile = ref [Noeud (t.(0), [])] in
  for i = 1 to Array.length t - 1 do
    pile := inserer t.(i) !pile None
  done;
  let rec fermer pile droite =
    match pile with
    | [] -> droite
    | tete :: suite -> fermer suite (Some (avec_droit tete droite))
  in
  match fermer !pile None with
  | Some arbre -> arbre
  | None -> assert false
```

La comparaison stricte conserve les nœuds de valeur égale à $v$. Elle réalise le choix de la dernière racine de la branche de valeur au plus $v$. Le type demandé représente un fils unique par une liste singleton dans les deux orientations. Avec deux fils, le gauche précède le droit.

### Q18

#### Solution

Chaque élément est empilé une fois. Il est dépilé au plus une fois pendant les insertions ou le recollement final. Chaque dépilement coûte $O(1)$, car la liste à gauche de `@` a au plus un élément. Chaque insertion demande au plus un test d'arrêt supplémentaire après ses dépilements. **Le temps total est donc en $O(n)$ et l'espace en $O(n)$.**

## Bilan

Le calcul direct utilise les intervalles de numéros de sous-arbres. Pour un arbre général, le tour eulérien ramène le PPAC à deux lectures de minima après un prétraitement en $O(n\log n)$. Pour un arbre binaire complet, un prétraitement linéaire construit les codes et une requête combine les tests d'ascendance et le bit de la première divergence. La construction par pile de la dernière partie donne en temps linéaire l'arbre qui ramène les minima de segments à des requêtes de PPAC.
