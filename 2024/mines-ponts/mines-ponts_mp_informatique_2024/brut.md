# Mines-Ponts MP — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/063d88cd4c34f7c01c4322d8c6923133cc06ad72#diff-e83a03705aa026e9ad6a411f5ed6675e0b966e0a3b600fc0f5f5f041ffbf2c6b) |

## Présentation du sujet

Ce problème de 3 heures comporte 25 questions. On vérifie les axiomes d’une relation d’ordre et on construit un tri topologique. On étudie ensuite le coût de reconnaissance des chaînes et des antichaînes. Enfin, on ramène la recherche d’une couverture minimum par des chaînes à celle d’un couplage maximum.

On note $i\preceq j$ lorsque `r.(i).(j)` vaut `true`, et $i\prec j$ lorsque, de plus, $i\ne j$. La matrice est supposée carrée et les indices fournis valides.

## Partie I — Relation d’ordre et tri topologique

### Q1
#### Solution

```ocaml
type order = bool array array

let check_reflexivity (r:order) : bool =
  let ok = ref true in
  for i = 0 to Array.length r - 1 do
    if not (r.(i).(i)) then ok := false
  done;
  !ok
```

### Q2
#### Solution

```ocaml
let check_reflexivity_bis (r:order) : bool =
  let n = Array.length r in
  let rec verifie i =
    i = n || (r.(i).(i) && verifie (i + 1))
  in
  verifie 0
```

La récursion parcourt la diagonale sans modifier de variable ni de tableau.

### Q3
#### Solution

```ocaml
let check_antisymmetry (r:order) : bool =
  let n = Array.length r in
  let ok = ref true in
  for i = 0 to n - 1 do
    for j = i + 1 to n - 1 do
      if r.(i).(j) && r.(j).(i) then ok := false
    done
  done;
  !ok
```

### Q4
#### Solution

```ocaml
let check_transitivity (r:order) : bool =
  let n = Array.length r in
  let ok = ref true in
  for i = 0 to n - 1 do
    for j = 0 to n - 1 do
      if r.(i).(j) then
        for k = 0 to n - 1 do
          if r.(j).(k) && not (r.(i).(k)) then ok := false
        done
    done
  done;
  !ok
```

### Q5
#### Solution

```ocaml
let is_order (r:order) : bool =
  check_reflexivity r && check_antisymmetry r && check_transitivity r
```

### Q6
#### Solution

```ocaml
let outdegrees (r:order) : int array =
  let degre ligne =
    let d = ref 0 in
    Array.iter (fun arc -> if arc then d := !d + 1) ligne;
    !d
  in
  Array.map degre r
```

On compte les `true` sur chaque **ligne**, coefficient diagonal compris.

### Q7
#### Solution

```ocaml
let argmin (d:int array) : int =
  let n = Array.length d in
  if n = 0 then failwith "argmin : tableau vide"
  else begin
    let meilleur = ref 0 in
    for j = 1 to n - 1 do
      if d.(j) < d.(!meilleur) then meilleur := j
    done;
    !meilleur
  end
```

Sur un tableau non vide, on renvoie le premier indice réalisant le minimum. Aucun indice ne convient sur un tableau vide.

### Q8
#### Solution

Supposons $n>0$ et posons $x=\tau^{-1}(n-1)$. Si $x\preceq j$, la propriété du tri impose $\tau(j)\ge n-1$. Le dernier numéro étant le plus grand, l’injectivité de $\tau$ impose $j=x$.

Le seul arc sortant de $v_x$ est donc sa boucle, qui existe par réflexivité. Tout autre sommet possède également sa boucle. On obtient la valeur suivante.

$$\boxed{\delta_0=1}$$

### Q9
#### Solution

Dans tout ordre fini non vide, il existe un élément maximal : une suite de successeurs stricts ne peut ni se répéter ni se prolonger indéfiniment. Dans l’ordre restreint aux sommets restants, les maximaux sont exactement les sommets de degré sortant 1. On en choisit un à chaque tour.

```ocaml
let topological_sort (r:order) : int array =
  let n = Array.length r in
  let numero = Array.make n (-1) in
  let d = outdegrees r in
  for k = n - 1 downto 0 do
    let x = argmin d in
    numero.(x) <- k;
    d.(x) <- n + 1;
    for i = 0 to n - 1 do
      if numero.(i) = -1 && r.(i).(x) then
        d.(i) <- d.(i) - 1
    done
  done;
  numero
```

La sentinelle `n + 1` exclut les sommets déjà numérotés de la recherche du minimum.

### Q10
#### Solution

À l’entrée du tour de numéro $k$, notons $U$ les indices dont le numéro vaut `-1` et $S$ les autres. Les invariants sont :

1. Les numéros de $S$ forment, sans répétition, l’intervalle de $k+1$ à $n-1$. Il reste $k+1$ sommets dans $U$.
2. Les numéros respectent l’ordre sur $S$. Aucun sommet de $S$ n’a de successeur dans $U$.
3. Pour $i\in U$, `d.(i)` compte les $j\in U$ tels que $i\preceq j$. Pour $i\in S$, `d.(i)` vaut `n + 1`.

Initialement $S$ est vide et Q6 donne les degrés voulus.

Au tour $k$, le minimum désigne un maximal $x$ de $U$. On peut lui donner le numéro $k$ car il n’a pas de successeur strict dans $U$, aucun élément de $S$ ne le précède et ses successeurs stricts déjà numérotés ont un numéro supérieur.

Retirer $x$ de $U$ enlève exactement un arc sortant à chacun de ses prédécesseurs restants, d’où la mise à jour des degrés. Les invariants sont donc conservés.

Après les $n$ tours, $U$ est vide : **le tableau est une permutation des numéros qui respecte l’ordre**.

### Q11
#### Solution

`outdegrees` coûte $\Theta(n^2)$. Chacun des $n$ tours effectue une recherche de minimum et un parcours de colonne en $\Theta(n)$. Ainsi :

$$\boxed{T(n)=\Theta(n^2)}$$

Le temps est **linéaire en la taille mémoire de l’entrée**, puisque `r` contient $n^2$ coefficients. Les tableaux supplémentaires occupent $\Theta(n)$ cases.

## Partie II — Chaînes et antichaînes

### Q12
#### Solution

**La spécification est fausse.** Le prédicat `x > v || x < v` équivaut à `x <> v` : la fonction teste l’absence de répétitions sans consulter `r`. Pour l’ordre réduit à l’égalité sur deux sommets, elle accepte `[0; 1]`, qui n’est pas une chaîne.

```ocaml
let rec is_chain (r:order) (c:int list) : bool =
  match c with
  | [] -> true
  | v :: suite ->
      List.for_all (fun x -> r.(v).(x) || r.(x).(v)) suite
      && is_chain r suite
```

Le test porte sur toutes les paires de la partie représentée. Si l’on veut en outre **refuser** une énumération comportant un doublon, on utilise le prédicat `x <> v && (r.(v).(x) || r.(x).(v))`.

### Q13
#### Solution

Pour le code de l’énoncé, une liste de $\gamma$ indices tous distincts impose de tester chaque paire de positions, soit $\gamma(\gamma-1)/2$ évaluations du prédicat. C’est aussi un majorant de leur nombre, car `&&` et `List.for_all` peuvent abréger le calcul. La complexité temporelle **dans le pire cas** est donc :

$$\boxed{\Theta(\gamma^2)}$$

### Q14
#### Solution

On utilise un **tas binaire minimum** :

```ocaml
type hp = {
  rel : order;
  tab : int array;
  mutable taille : int
}

let init (r:order) (gamma:int) : hp =
  { rel = r; tab = Array.make gamma 0; taille = 0 }

let is_empty (q:hp) : bool = q.taille = 0
```

Le préfixe occupé du tableau représente un arbre binaire complet, rempli niveau par niveau de gauche à droite. **Chaque père précède ou égale chacun de ses enfants pour `rel`.** Une comparaison consulte les deux sens de la relation et signale un échec si les éléments sont incomparables.

- `push` ajoute une feuille en fin de préfixe et la fait remonter tant qu’elle précède strictement son père.
- `pop` retire la racine ; s’il reste des éléments, la dernière feuille prend sa place et redescend en choisissant le plus petit enfant, jusqu’à rétablir l’invariant.

L’opération renvoie `false` en cas de comparaison impossible, d’insertion dans un tas plein ou de retrait d’un tas vide ; sinon elle renvoie `true`. Dans le programme donné, capacité et non-vacuité sont respectées.

Si la liste est une chaîne, toutes les comparaisons sont possibles : les opérations ordinaires du tas réussissent. Réciproquement, si toutes réussissent, chaque racine extraite précède ou égale **tous** les éléments encore présents, par transitivité le long des branches. Ainsi, pour toute paire d’occurrences, la première extraite précède ou égale l’autre : la partie représentée est une chaîne. Pour la variante qui interdit les doublons, il suffit de refuser deux extractions successives égales, puisque la suite extraite est alors triée en cas de succès.

L’initialisation coûte $O(\gamma)$, sans copie de `r`. Chacune des au plus $2\gamma$ opérations suit une branche de hauteur $O(\log(\gamma+1))$. **Le temps demandé est bien $O(\gamma\log\gamma)$ asymptotiquement.**

### Q15
#### Solution

```ocaml
let rec is_antichain (r:order) (a:int list) : bool =
  match a with
  | [] -> true
  | v :: suite ->
      List.for_all
        (fun x -> x = v || not (r.(v).(x) || r.(x).(v)))
        suite
      && is_antichain r suite
```

Le cas `x = v` est ignoré si l’on teste la propriété de la partie sous-jacente. Sur une énumération sans répétition, le prédicat se réduit à `not (r.(v).(x) || r.(x).(v))` ; employer directement ce dernier permet aussi de refuser les doublons, par réflexivité.

Sur $\alpha$ sommets distincts de l’ordre réduit à l’égalité, toutes les paires sont testées. Comme en Q13, la complexité dans le pire cas est **$\Theta(\alpha^2)$**.

### Q16
#### Solution

**Non**, dans le modèle d’accès aux coefficients de la matrice fournie, sans prétraitement. Prenons $n=\alpha$, la liste de tous les indices et l’ordre réduit à l’égalité. La réponse doit être `true`.

Si une case hors diagonale `r.(i).(j)` n’est pas lue, changeons-la seule en `true`. La nouvelle relation est encore un ordre : elle possède une seule comparaison stricte, qui ne peut se composer avec une autre comparaison stricte. La liste n’est plus une antichaîne, mais toutes les lectures de l’algorithme sont inchangées. C’est contradictoire.

Il faut donc, sur cette entrée, lire les $\alpha(\alpha-1)$ cases hors diagonale. **Cette borne inférieure quadratique exclut la complexité $O(\alpha\log_2\alpha)$ demandée.**

## Partie III — Couverture par des chaînes

### Q17
#### Solution

Une chaîne contient au plus un élément de $A$, car deux éléments distincts d’une chaîne sont comparables. À chaque élément de $A$, associons l’indice d’une chaîne de la couverture qui le contient. L’application ainsi obtenue est injective, d’où :

$$\boxed{\alpha\le\lambda}$$

### Q18
#### Solution

```ocaml
type bipartite = int list array

let bipartite_of_order (r:order) : bipartite =
  let n = Array.length r in
  let p = Array.make (2 * n) [] in
  for i = 0 to n - 1 do
    for j = 0 to n - 1 do
      if i <> j && r.(i).(j) then begin
        p.(i) <- (n + j) :: p.(i);
        p.(n + j) <- i :: p.(n + j)
      end
    done
  done;
  p
```

### Q19
#### Solution

Sur les indices de $V$, traçons $i\to j$ pour chaque arête du couplage joignant $w_i$ à $w_{n+j}$. Un indice a au plus un successeur et un prédécesseur, car chacune de ses deux copies appartient à au plus une arête du couplage. Un cycle orienté est impossible : en composant ses comparaisons strictes, on obtiendrait $i\prec i$.

Les composantes sont donc des chemins orientés disjoints, sommets isolés compris. Une partition admissible doit réunir dans une même part tous les sommets d’un chemin. Prendre une part par chemin est admissible et maximise le nombre de parts. Enfin, tout sommet d’un chemin précède tous les suivants par transitivité. **Chaque part est une chaîne.**

### Q20
#### Solution

`m.(j)` est le prédécesseur de `j`. On repère les fins de chemins, puis on remonte chaque chemin en plaçant les sommets en tête de liste.

```ocaml
let chains_of_matching (m:int array) : int list list =
  let n = Array.length m in
  let a_un_suivant = Array.make n false in
  Array.iter
    (fun i -> if i <> -1 then a_un_suivant.(i) <- true)
    m;
  let rec remonte j acc =
    if j = -1 then acc else remonte m.(j) (j :: acc)
  in
  let chaines = ref [] in
  for j = 0 to n - 1 do
    if not a_un_suivant.(j) then
      chaines := (remonte j []) :: !chaines
  done;
  !chaines
```

### Q21
#### Solution

Dans chaque chaîne non vide, énumérons les indices selon l’ordre strict de la relation donnée, $i_1\prec\cdots\prec i_t$. Pour chaque $s<t$, prenons l’arête entre $w_{i_s}$ et $w_{n+i_{s+1}}$. Elle existe par définition du graphe des poursuites.

Chaque indice a au plus un suivant et un précédent dans sa chaîne. Comme les chaînes sont disjointes, aucune copie gauche ni droite n’est utilisée deux fois. On obtient **un couplage dont les chemins sont exactement les chaînes fixées**. Les singletons ne fournissent aucune arête. D’éventuelles chaînes vides sont écartées puisqu’elles ne sont pas des parts d’une partition.

### Q22
#### Solution

Un chemin de $t$ sommets utilise $t-1$ arêtes du couplage. En sommant sur les chemins de Q19, on obtient :

$$\boxed{\lambda=n-|M|}$$

Par Q21, toute partition en chaînes est réalisable. Minimiser son nombre de chaînes équivaut donc exactement à maximiser $|M|$.

Cela donne également le minimum parmi les couvertures avec recouvrements : il suffit d’affecter chaque sommet à une seule des chaînes qui le contiennent et de supprimer les parts vides. Les parties restantes sont encore des chaînes, et leur nombre n’a pas augmenté.

### Q23
#### Solution

```ocaml
let maximum_matching (p:bipartite) : int array =
  let n = Array.length p / 2 in
  let m = Array.make n (-1) in
  let rec augmente vus i =
    if vus.(i) then false
    else begin
      vus.(i) <- true;
      List.exists
        (fun w ->
          let j = w - n in
          if m.(j) = -1 || augmente vus (m.(j)) then begin
            m.(j) <- i;
            true
          end else false)
        p.(i)
    end
  in
  for i = 0 to n - 1 do
    ignore (augmente (Array.make n false) i)
  done;
  m
```

La recherche part de la nouvelle gauche `i`, libre. Elle cherche une droite libre, directement ou en déplaçant son partenaire le long d’un chemin alternant. Un succès augmente le cardinal de un.

Par récurrence, le couplage est maximum sur le préfixe des gauches traitées : ajouter une gauche augmente l’optimum d’au plus un. Si un couplage plus grand existe, sa différence symétrique avec le couplage courant contient un chemin augmentant. Ce chemin doit partir de la nouvelle gauche, sinon il existait déjà dans l’ancien préfixe, car une gauche libre ne peut être intérieure à ce chemin. La recherche le détecte s’il existe.

### Q24
#### Solution

```ocaml
let minimum_cover (r:order) : int list list =
  chains_of_matching (maximum_matching (bipartite_of_order r))
```

Par Q19 et Q22, les chaînes obtenues sont disjointes, couvrent $V$ et sont en nombre minimum.

### Q25
#### Solution

Notons $f$ le nombre d’arêtes du graphe des poursuites. Q18 coûte $\Theta(n^2)$. Dans un appel extérieur à `augmente`, chaque liste d’une gauche visitée est parcourue au plus une fois. Avec l’initialisation de `vus`, cela coûte $O(n+f)$ par tentative.

Il y a $n$ tentatives. Q20 coûte $\Theta(n)$ puisque chaque sommet est placé dans une chaîne une seule fois. Le total est $O(n^2+nf)$, donc **$O(n^3)$**.

Cette borne est atteinte pour ce code. Posons $s=\lfloor n/2\rfloor$. Les $s$ premiers sommets sont incomparables entre eux et strictement inférieurs à chacun des $s$ suivants, eux aussi incomparables entre eux. Si $n$ est impair, le dernier sommet est incomparable à tous les autres.

Les $s$ premières gauches ont la même liste de voisins dans le même ordre. À la $t$-ième insertion, les $t-1$ premiers voisins sont occupés. La recherche parcourt successivement des préfixes de longueurs $1,2,\ldots,t$ avant d’atteindre le premier voisin libre.

La somme de ces coûts sur les $s$ insertions est de l’ordre de $s^3$. Comme $s=\lfloor n/2\rfloor$, on obtient la complexité suivante dans le pire cas.

$$\boxed{T_{\mathrm{pire}}(n)=\Theta(n^3)}$$

## Bilan

Le tri topologique par retraits de maximaux prend un temps linéaire en la taille de la matrice. Une chaîne se reconnaît en temps quasi linéaire en la longueur de la liste, tandis que la reconnaissance d’une antichaîne exige un temps quadratique dans le pire cas. Pour la couverture, chaque arête retenue dans un couplage diminue d’une unité le nombre de chemins : le minimum de chaînes vaut $n$ moins le cardinal d’un couplage maximum.
