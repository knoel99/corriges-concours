# Mines-Ponts MP — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/063d88cd4c34f7c01c4322d8c6923133cc06ad72#diff-2f8cfea29413dd1bf1f3cf42f5067b7b765e83509ce5bae5a0f8c4b81c0f5d72) |

## Présentation du sujet

L’épreuve d’option informatique MP dure **3 heures**, sans calculatrice ni dispositif électronique. Ses 25 questions étudient un même objet, un ordre fini, à l’aide de trois représentations : une matrice de booléens, des listes de sommets et un graphe biparti. Le code demandé est en OCaml.

- **Q1 à Q11 — Relation d’ordre et tri topologique.** Les premiers programmes traduisent des quantificateurs en parcours. La difficulté est ensuite de préciser ce que compte un degré lorsque des sommets ont déjà reçu un numéro.
- **Q12 à Q16 — Chaînes et antichaînes.** Il faut distinguer deux questions de complexité : combien coûte le programme proposé ? Peut-on faire mieux avec un autre programme ? Le tas fournit un algorithme pour les chaînes ; pour les antichaînes, on raisonne sur l’information qu’un algorithme doit nécessairement lire.
- **Q17 à Q25 — Couverture par des chaînes.** La construction se fait dans les deux sens : convertir des chaînes disjointes en arêtes compatibles, puis retrouver les chaînes à partir des seules arêtes retenues.

**Gestion du temps.** Une répartition possible est de consacrer 50 minutes à la première partie, 45 à la deuxième, 70 à la troisième et 15 à la relecture. Les Q1 à Q7, Q17 et Q18 se traitent directement à partir des définitions. En cas de blocage sur le tas ou les chemins augmentants, on peut poursuivre : le résultat d’une question antérieure est utilisable, notamment pour écrire Q24.

On assimile un indice à son sommet : $i\preceq j$ signifie que `r.(i).(j)` vaut `true`. On écrit $i\prec j$ si, de plus, les deux indices sont distincts. **L’ordre $\preceq$ n’est pas l’ordre usuel sur les indices.**

## Partie I — Relation d’ordre et tri topologique

Une case de matrice représente une proposition. Pour passer de la définition au code, on peut chercher d’abord à quoi ressemblerait un contre-exemple. Pour le tri, on gardera la matrice intacte : seuls les degrés de l’ordre restant seront mis à jour.

### Q1
> [!INDICATION]
> Où lit-on dans la matrice une relation d’un sommet avec lui-même ? Utiliser une référence pour conserver le résultat des vérifications déjà faites.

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

Après l’examen d’une portion de la diagonale, `!ok` est vrai si et seulement si toutes les cases examinées sont vraies. Une case fausse suffit à rendre le résultat définitivement faux. La boucle et l’affectation à une référence relèvent du paradigme impératif. La matrice vide donne `true`, conformément au quantificateur universel sur l’ensemble vide.

### Q2
> [!INDICATION]
> Remplacer l’état mutable de la boucle par l’argument d’une fonction récursive. Quelle réponse donner quand il n’y a plus de case à vérifier ?

#### Solution

```ocaml
let check_reflexivity_bis (r:order) : bool =
  let n = Array.length r in
  let rec verifie i =
    i = n || (r.(i).(i) && verifie (i + 1))
  in
  verifie 0
```

`verifie i` signifie « la diagonale est vraie de l’indice `i` jusqu’à la fin ». Le cas `i = n` porte donc la valeur `true`. En OCaml, `||` n’évalue pas son second opérande lorsque le premier est vrai : on ne lit jamais la ligne d’indice `n`. De même, `&&` arrête la vérification dès le premier `false`. Le tableau n’est utilisé qu’en lecture.

### Q3
> [!INDICATION]
> Chercher une paire qui rend fausse l’implication définissant l’antisymétrie. Faut-il examiner la diagonale ? Faut-il examiner deux fois la même paire ?

#### Solution

L’antisymétrie n’interdit pas les boucles. Elle interdit que les deux relations soient vraies entre **deux indices distincts**. Il suffit donc de parcourir la partie strictement au-dessus de la diagonale et de consulter la case symétrique.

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

> [!PIEGE]
> Deux cases symétriques peuvent être toutes deux fausses : les sommets sont alors incomparables. L’antisymétrie n’exige pas qu’exactement l’une des deux cases soit vraie.

### Q4
> [!INDICATION]
> Dessiner mentalement les deux arcs qui constituent l’hypothèse de transitivité. Quelle troisième case faut-il lire quand ces deux arcs existent ?

#### Solution

Une violation est un triplet $(i,j,k)$ pour lequel le trajet de $i$ à $k$ par $j$ existe, mais pas l’arc direct. Quand `r.(i).(j)` est faux, aucun `k` ne peut fournir un contre-exemple pour ce couple.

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

> [!METHODE]
> Pour vérifier une implication, rechercher « hypothèse vraie et conclusion fausse ». On évite ainsi de rejeter les triplets pour lesquels l’hypothèse est simplement fausse.

### Q5
> [!INDICATION]
> Les trois fonctions précédentes testent-elles des conditions alternatives ou cumulatives ?

#### Solution

```ocaml
let is_order (r:order) : bool =
  check_reflexivity r && check_antisymmetry r && check_transitivity r
```

Les trois propriétés sont nécessaires et, ensemble, suffisantes. Cet ordre d’évaluation évite le test des triplets si la diagonale ou une paire a déjà fourni un contre-exemple. La forme carrée de la matrice est une hypothèse de représentation, pas un quatrième axiome.

### Q6
> [!INDICATION]
> Fixer l’extrémité initiale d’un arc. Quel indice de la matrice reste alors constant ?

#### Solution

Fixer l’origine `i` revient à fixer la ligne `r.(i)`. Chaque `true` y représente un arc sortant. `Array.iter` parcourt la ligne et incrémente un compteur à chaque `true`. `Array.map` applique ce comptage à toutes les lignes.

```ocaml
let outdegrees (r:order) : int array =
  let degre ligne =
    let d = ref 0 in
    Array.iter (fun arc -> if arc then d := !d + 1) ligne;
    !d
  in
  Array.map degre r
```

> [!PIEGE]
> Ne pas supprimer le coefficient diagonal. Le graphe de cette partie contient **tous** les arcs de la relation, boucles comprises. La définition changera en Q18.

### Q7
> [!INDICATION]
> Que faut-il mémoriser pendant le parcours pour renvoyer une position plutôt qu’une valeur ? Partir d’une position existante.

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

Avant d’examiner `j`, `!meilleur` est un indice du minimum du préfixe déjà parcouru. En cas d’égalité, conserver l’indice précédent est autorisé. Le coût est linéaire, sans tableau supplémentaire. Le cas vide n’a pas de solution conforme à « un indice valide » ; l’exception rend cette précondition explicite.

### Q8
> [!INDICATION]
> Partir d’un arc dont l’origine porte le dernier numéro. Quelles valeurs sont encore possibles pour le numéro de sa destination ?

#### Solution

Pour $n>0$, soit $x=\tau^{-1}(n-1)$ l’indice portant le dernier numéro. Si $x\preceq j$, la propriété du tri impose $\tau(j)\ge n-1$. Le dernier numéro étant le plus grand, l’injectivité de $\tau$ impose $j=x$.

Il n’y a donc aucun arc sortant vers un autre sommet. Mais $x\preceq x$ par réflexivité : il y a exactement un arc sortant. Tous les autres sommets ont eux aussi au moins leur boucle. La constante cherchée est :

$$\boxed{\delta_0=1}$$

Ce raisonnement ne dit pas que le dernier sommet est l’unique sommet de degré minimum. Plusieurs éléments maximaux peuvent être incomparables.

### Q9
> [!INDICATION]
> Une fois le dernier numéro attribué, à quel ensemble ordonné faut-il appliquer à nouveau l’idée de Q8 ?

> [!INDICATION]
> Garder un tableau de degrés plutôt que recopier une matrice. Déterminer quels sommets perdent un arc quand on retire sa destination.

#### Solution

Dans l’ordre restreint aux indices non numérotés, chaque sommet a encore sa boucle. Il existe un maximal dès que cet ensemble est non vide : en suivant des successeurs stricts, on doit s’arrêter, puisque l’ordre est fini et que la transitivité stricte exclut tout retour à un sommet déjà rencontré. Un maximal n’a que sa boucle comme arc sortant. Inversement, un degré égal à 1 suffit pour être maximal.

On choisit donc un indice de degré minimum et on lui attribue le plus grand numéro encore disponible. Les anciens indices sont exclus de `argmin` par une sentinelle strictement supérieure à tout degré possible.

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

Pour savoir si `i` perd un arc, on lit `r.(i).(x)` : l’arc supprimé allait de `i` **vers** `x`. Il n’y a aucun appel à `argmin` si l’ordre est vide.

> [!PIEGE]
> Le résultat associe **à un indice son numéro**. Écrire `numero.(k) <- x` construirait la permutation inverse : la liste des indices dans l’ordre de passage.

### Q10
> [!INDICATION]
> Séparer deux obligations : prouver que le calcul des degrés reste exact et prouver que les numéros déjà attribués peuvent être conservés.

> [!INDICATION]
> Examiner en particulier les arcs qui traversent la frontière entre sommets numérotés et non numérotés. Quel sens serait incompatible avec le fait de réserver les petits numéros pour la suite ?

#### Solution

Soit $U$ l’ensemble des indices dont le numéro est encore `-1`, et $S$ l’ensemble des indices déjà numérotés. Juste avant le tour $k$, on maintient les faits suivants :

1. **Numéros utilisés.** Le tableau réalise une bijection de $S$ sur les numéros de $k+1$ à $n-1$. L’ensemble $U$ contient $k+1$ indices.
2. **Ordre.** Sur $S$, les numéros respectent $\preceq$. Il n’existe pas d’arc d’un élément de $S$ vers un élément de $U$.
3. **Degrés.** Pour chaque indice de $U$, le degré stocké compte ses successeurs dans $U$, lui-même compris. Pour chaque indice de $S$, la case contient la sentinelle.

**Initialisation.** Aucun numéro n’est attribué ; Q6 compte les successeurs dans l’ensemble entier. Les contraintes portant sur $S$ sont vides.

**Conservation.** Soit $x$ l’indice choisi. D’après l’invariant des degrés et l’existence d’un maximal, $x$ n’a pas de successeur strict dans $U$. Son passage dans $S$ ne crée donc pas d’arc interdit vers les sommets restants.

Il n’y avait pas non plus d’arc d’un ancien sommet de $S$ vers $x$. Les seules relations strictes à vérifier dans le nouveau $S$ qui impliquent $x$ partent donc de lui et aboutissent à un sommet dont le numéro dépasse $k$. Le nouveau numéro est distinct des précédents.

Enfin, on retire exactement la contribution de $x$ à chaque degré restant, puis on dispose bien des degrés du nouvel ensemble $U$.

**Terminaison.** Il y a $n$ tours. Une fois $U$ vide, la bijection porte sur tous les indices, et la propriété d’ordre sur $S$ est celle du tri demandé.

### Q11
> [!INDICATION]
> Compter séparément la construction du tableau de degrés et le coût d’un retrait. Comparer ensuite le total au nombre de coefficients fournis, pas seulement au nombre de sommets.

#### Solution

Le comptage initial lit les $n^2$ coefficients. À chaque tour, `argmin` parcourt $n$ indices et la mise à jour en parcourt encore $n$. La boucle extérieure s’exécute $n$ fois. On a donc :

$$\boxed{T(n)=\Theta(n^2)}$$

Un argument d’entrée occupe déjà $\Theta(n^2)$ cases mémoire. Le programme est donc **quadratique en le nombre de sommets, mais linéaire en la taille de l’entrée**. Les tableaux de degrés et de numéros n’ajoutent qu’un espace linéaire en $n$.

> [!METHODE]
> Recalculer tous les degrés après chaque retrait ferait répéter un parcours de matrice. Le tableau auxiliaire est utile parce que chaque retrait ne change, pour une origine donnée, que la contribution d’une destination.

## Partie II — Chaînes et antichaînes

Pour une chaîne, chaque paire doit être comparable, sans que la liste soit nécessairement écrite en ordre croissant. Pour une antichaîne, chaque paire d’éléments distincts doit être incomparable. Les listes énumérant des parties sont normalement sans répétition ; on distinguera, si un doublon est fourni, le test de la partie sous-jacente du contrôle supplémentaire de son énumération.

### Q12
> [!INDICATION]
> Déterminer ce que teste le prédicat sur deux entiers. Pourrait-il changer de réponse si l’on changeait seulement la matrice d’ordre ?

#### Solution

Pour des entiers, `x > v || x < v` signifie seulement qu’ils sont différents. La tête est comparée à toute la queue, puis la même opération est répétée sur la queue : la fonction donnée est un test d’absence de doublons.

Prenons l’ordre réduit à l’égalité sur deux indices. La liste `[0; 1]` ne contient pas de répétition, mais aucune relation ne relie 0 à 1 dans un sens ou dans l’autre. **La fonction donnée accepte donc une liste qui n’est pas une chaîne.**

```ocaml
let rec is_chain (r:order) (c:int list) : bool =
  match c with
  | [] -> true
  | v :: suite ->
      List.for_all (fun x -> r.(v).(x) || r.(x).(v)) suite
      && is_chain r suite
```

Pour toute paire de positions, l’une devient la tête alors que l’autre est encore dans la queue. Le code vérifie donc bien toutes les comparabilités voulues. Deux occurrences d’un même sommet ne changent pas la propriété de la partie représentée, puisque l’ordre est réflexif. Si l’on doit refuser une énumération avec doublon, le prédicat devient `x <> v && (r.(v).(x) || r.(x).(v))`.

> [!PIEGE]
> Tester seulement les paires consécutives de la liste d’entrée ne suffit pas : deux sommets incomparables peuvent, par exemple, tous deux précéder un troisième, placé entre eux dans la liste.

### Q13
> [!INDICATION]
> Choisir une entrée sur laquelle ni `List.for_all` ni `&&` n’interrompt le calcul. Compter les éléments de chaque queue examinée.

#### Solution

La question vise le **code de l’énoncé**. Sur des indices tous distincts, la première tête déclenche $\gamma-1$ tests, la deuxième $\gamma-2$, et ainsi de suite jusqu’à la dernière, qui n’en déclenche aucun. Le nombre de paires testées vaut :

$$\sum_{j=0}^{\gamma-1}j=\frac{\gamma(\gamma-1)}{2}$$

Chaque test d’entiers coûte un temps constant ; le parcours récursif ajoute un coût linéaire. Aucune autre liste de même longueur ne peut imposer plus de tests. Le pire cas est donc **$\Theta(\gamma^2)$**. Ce n’est pas la durée de chaque appel : si les deux premiers indices sont égaux, le code donné peut répondre `false` en temps constant.

### Q14
> [!INDICATION]
> Chercher une structure en tableau dans laquelle insertion et retrait ne parcourent qu’une branche. Que doit faire une comparaison si l’ordre ne permet pas de décider entre deux éléments ?

> [!INDICATION]
> Distinguer ce que garantit une structure bien formée à un instant donné de ce que garantit une suite complète d’extractions réussies.

#### Solution

Prenons un **tas binaire minimum** de capacité $\gamma$. Il mémorise la matrice par référence ; il ne la recopie pas.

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

**Invariant de forme.** Les cases d’indices 0 à `taille - 1` sont occupées. Elles codent un arbre binaire dont tous les niveaux sont pleins sauf éventuellement le dernier, rempli de gauche à droite. Le père d’une case d’indice $h>0$ est à l’indice $\lfloor(h-1)/2\rfloor$.

**Invariant d’ordre.** L’élément d’un père précède ou égale l’élément de chacun de ses enfants pour `rel`. Par transitivité, la racine précède ou égale tout élément du tas.

Pour comparer deux éléments, on consulte `rel` dans les deux sens si nécessaire. S’ils sont incomparables, on signale un échec ; on ne décide pas arbitrairement que l’un est plus grand. Les opérations sont les suivantes :

- `push` utilise la première case libre. L’élément inséré remonte tant qu’il est strictement inférieur à son père. Lorsqu’un père est décalé vers le bas, il reste inférieur ou égal aux descendants qu’il dominait déjà dans l’arbre au sens de l’ascendance.
- `pop` retire la racine. S’il ne s’agissait pas du seul élément, on replace la dernière feuille à la racine. Pour la faire redescendre, on choisit le plus petit des enfants présents. Si l’élément déplacé précède ou égale cet enfant, il est bien placé ; sinon le plus petit enfant monte, et l’on continue un niveau plus bas.

Ces opérations renvoient `true` quand elles aboutissent, `false` en cas d’incomparabilité rencontrée ou d’opération impossible par la taille. On peut repérer le trajet avant d’effectuer les décalages pour laisser le tas intact en cas d’échec. Dans `is_chain_bis`, la capacité égale la longueur de la liste et on n’extrait jamais à vide.

**Pourquoi le test est exact.** Si l’entrée est une chaîne, la comparaison y est totale : l’algorithme usuel du tas fonctionne jusqu’au bout. Réciproquement, supposons que toutes les opérations réussissent. Considérons deux occurrences et plaçons-nous juste avant l’extraction de la première des deux. Elle est à la racine ; l’autre est encore dans le tas. L’invariant et la transitivité les rendent comparables, dans le sens de l’ordre d’extraction. Cet argument vaut pour toute paire. Il est inutile que `pop` renvoie publiquement la valeur extraite.

Si les doublons doivent être refusés, `pop` peut mémoriser la dernière valeur extraite et refuser une valeur égale à la précédente. En effet, sur une suite d’extractions réussies, les valeurs sont croissantes au sens large : par antisymétrie, deux occurrences égales ne peuvent être séparées que par des valeurs qui leur sont égales.

**Coût.** Le calcul de la longueur et l’allocation prennent $O(\gamma)$. Chacune des au plus $\gamma$ insertions et $\gamma$ extractions effectue un nombre constant de lectures de matrice par niveau. La hauteur est logarithmique : on obtient **$O(\gamma\log\gamma)$** en temps pour $\gamma$ grand, et $O(\gamma)$ en espace supplémentaire.

> [!PIEGE]
> Un tas bien formé n’est pas à lui seul une chaîne : deux enfants de la racine peuvent être incomparables. C’est la réussite de **tous les retraits**, et non des seules insertions, qui certifie le résultat.

### Q15
> [!INDICATION]
> Pour deux sommets distincts, nier leur comparabilité. Conserver le parcours de toutes les paires, puis chercher une entrée qui l’oblige à aller jusqu’au bout.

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

Sur deux indices distincts, il faut que **les deux directions soient absentes**. Le cas d’égalité permet ici de tester la partie sous-jacente. Pour un test qui refuse les doublons, on supprime `x = v ||` : la réflexivité assurera leur rejet. Les deux conventions donnent le même résultat sur toute énumération sans répétition.

Si l’ordre est réduit à l’égalité et que la liste contient $\alpha$ indices distincts, aucune paire ne provoque d’arrêt anticipé. Il y a alors $\alpha(\alpha-1)/2$ tests de coût constant. C’est le maximum possible, d’où **$\Theta(\alpha^2)$ dans le pire cas**.

### Q16
> [!INDICATION]
> Le coût de Q15 ne prouve rien, à lui seul, sur celui d’un autre algorithme. Chercher une entrée positive sur laquelle on pourrait dissimuler un seul contre-exemple.

> [!INDICATION]
> Modifier une case non lue. Pour que l’argument porte, vérifier que la matrice modifiée est encore une relation d’ordre.

#### Solution

On raisonne dans la représentation du sujet : la matrice est fournie sans index auxiliaire déjà calculé, et la lecture d’un coefficient est une opération élémentaire. Prenons $n=\alpha$ et donnons à l’algorithme tous les sommets, avec pour relation l’égalité. La bonne réponse est `true`.

Supposons qu’au cours de cette exécution une case hors diagonale, d’indices $(i,j)$, ne soit pas consultée. Construisons une seconde matrice en mettant seulement cette case à `true`.

- La diagonale n’a pas changé : il y a réflexivité.
- La case opposée reste fausse : il y a antisymétrie.
- Il n’y a qu’un seul arc strict. Il ne peut être suivi d’un second arc strict ; le composer avec une boucle redonne cet arc. Il y a donc transitivité.

La bonne réponse est maintenant `false`. Or l’exécution fait les mêmes lectures et reçoit les mêmes réponses, donc rendrait encore `true`. Cette contradiction impose la lecture de **chaque case hors diagonale** sur la première entrée.

Le pire cas demande au moins $\alpha(\alpha-1)$ lectures. Avec Q15, la complexité optimale dans ce modèle est **quadratique**. La borne $O(\alpha\log_2\alpha)$ proposée dans l’énoncé est donc impossible.

> [!METHODE]
> Pour établir une borne inférieure, exhiber deux entrées valides aux réponses différentes, mais indiscernables tant qu’une certaine donnée n’a pas été lue. Ici, le choix de l’ordre réduit à l’égalité est décisif : la modification locale ne force aucune autre modification par transitivité.

## Partie III — Couverture par des chaînes

Une arête du graphe des poursuites représentera une liaison possible entre deux sommets successifs d’une chaîne. Les deux copies d’un sommet ont des rôles différents : l’une permet de lui donner un suivant, l’autre un précédent. C’est pourquoi un couplage, après identification des copies, peut représenter des chemins de longueur supérieure à un.

### Q17
> [!INDICATION]
> Examiner l’intersection d’une chaîne quelconque de la couverture avec l’antichaîne. A-t-on besoin que les chaînes de la couverture soient disjointes ?

#### Solution

Deux éléments distincts appartenant à une même chaîne sont comparables ; deux éléments distincts de $A$ ne le sont pas. Une chaîne contient donc au plus un élément de $A$.

Chaque élément de $A$ est couvert. Choisissons pour chacun, par exemple, la chaîne de plus petit indice qui le contient. Deux éléments distincts ne peuvent recevoir le même indice. Cette injection de $A$ dans l’ensemble des indices des chaînes donne :

$$\boxed{\alpha\le\lambda}$$

Aucune disjonction des chaînes n’est nécessaire. L’argument fournit une borne inférieure sur la taille d’une couverture, pas à lui seul une couverture qui atteint cette borne.

### Q18
> [!INDICATION]
> Écrire les deux indices de tableau correspondant à l’arête issue d’une comparaison stricte. Distinguer la direction de la comparaison du mode de stockage d’une arête non orientée.

#### Solution

La comparaison $i\prec j$ produit une arête entre la **copie gauche de $i$** et la **copie droite de $j$**. La première porte l’indice `i`, la seconde l’indice `n + j`. On enregistre les deux entrées de voisinage en même temps.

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

Les listes OCaml sont immuables : utiliser `Array.make` avec la liste vide ne pose ici aucun problème de partage. Affecter une nouvelle tête à `p.(i)` ne modifie pas les autres cases.

> [!PIEGE]
> L’inscription réciproque de voisinage se fait dans `p.(n + j)`, pas dans `p.(j)`. Elle ne signifie pas que $j\preceq i$.

### Q19
> [!INDICATION]
> Oublier momentanément la numérotation à $2n$ sommets. Que devient une arête retenue si l’on dessine une flèche entre ses indices d’origine dans $V$ ?

> [!INDICATION]
> Borner les nombres de flèches entrantes et sortantes, puis examiner la possibilité d’un cycle. Interpréter enfin « aussi grand que possible » pour le nombre de parts.

#### Solution

Dessinons la flèche $i\to j$ si le couplage contient l’arête de $w_i$ à $w_{n+j}$. Deux flèches ne peuvent pas sortir de $i$ car elles utiliseraient la même copie gauche. Deux flèches ne peuvent pas entrer en $j$ car elles utiliseraient la même copie droite. Un sommet peut en revanche avoir une flèche entrante **et** une sortante.

Chaque flèche va d’un élément à un élément strictement supérieur pour $\preceq$. Un circuit donnerait, par transitivité stricte, un élément strictement inférieur à lui-même. Ainsi les composantes sont des chemins orientés, en comptant un sommet isolé comme un chemin à un sommet.

Les extrémités de chaque flèche doivent être dans une même part. De proche en proche, c’est donc un chemin entier qui doit être dans une même part. Rien n’impose de réunir deux chemins différents. La partition de cardinal le plus grand est précisément celle qui prend **une part par chemin**. Dans une telle part, deux sommets distincts se rencontrent dans un certain ordre le long du chemin ; la transitivité les rend comparables. Chaque part est bien une chaîne.

### Q20
> [!INDICATION]
> Le tableau fourni permet-il d’avancer ou de reculer le long d’un chemin ? Chercher les extrémités adaptées à ce sens de parcours.

#### Solution

Lorsque `m.(j) = i` avec `i <> -1`, la flèche est `i` vers `j`. Le tableau donne donc directement le **prédécesseur**. Une fin de chemin est un indice qui n’apparaît jamais comme prédécesseur ; on repère toutes ces fins avec un tableau de booléens.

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

Par exemple, pour le chemin $a\to b\to c$, on part de $c$. L’accumulateur contient successivement `[c]`, `[b; c]`, puis `[a; b; c]` : aucune inversion finale n’est nécessaire. Un indice isolé n’a ni suivant ni prédécesseur, si bien que le code produit une chaîne singleton. Chaque sommet est rencontré par une seule remontée, celle qui part de la fin de son chemin.

### Q21
> [!INDICATION]
> Dans une chaîne de plusieurs sommets, quelles liaisons sont indispensables pour retrouver toute la part sans utiliser deux fois une même copie gauche ou droite ?

#### Solution

Une chaîne non vide étant totalement ordonnée, énumérons ses indices selon l’ordre strict de la relation donnée, $i_1\prec\cdots\prec i_t$. Relions la gauche $i_s$ à la droite $n+i_{s+1}$ pour chaque paire **consécutive**. Ces arêtes existent puisque le graphe des poursuites contient toutes les comparaisons strictes.

Un sommet intérieur à la chaîne utilise sa copie droite pour recevoir une arête du précédent, et sa copie gauche pour fournir une arête au suivant. Ce sont deux sommets distincts du graphe biparti. Chaque copie sert au plus une fois dans la chaîne, et les autres chaînes ne la réutilisent pas puisque les parts sont disjointes.

La réunion des arêtes choisies est donc un couplage. Les flèches reconstruites en Q19 forment un chemin par chaîne donnée, y compris pour un singleton, qui ne nécessite aucune arête. On retrouve exactement la partition. Si l’on part d’une famille contenant une chaîne vide, il faut d’abord la supprimer : une part de partition est non vide.

### Q22
> [!INDICATION]
> Compter les arêtes nécessaires à un seul chemin en fonction de son nombre de sommets, puis additionner les contributions.

> [!INDICATION]
> La définition initiale d’une couverture autorise des recouvrements. Comment passer d’une telle couverture à une partition sans augmenter le nombre de chaînes ?

#### Solution

Un chemin de $t$ sommets utilise exactement $t-1$ arêtes du couplage. Dans la somme sur les chemins, chaque sommet est compté une fois et chaque chemin contribue à un terme soustrait de un. On a donc $|M|=n-\lambda$, soit :

$$\boxed{\lambda=n-|M|}$$

Les deux sens de la construction sont nécessaires pour conclure :

- Q19 associe à tout couplage une partition en ce nombre de chaînes.
- Q21 assure qu’aucune partition en chaînes n’est oubliée lorsqu’on cherche parmi les couplages.

Un couplage de cardinal maximum donne donc le minimum de chaînes dans une partition. Inversement, un couplage qui ne serait pas maximum donnerait davantage de chaînes qu’un couplage maximum : sa couverture ne serait pas minimum.

Enfin, dans une couverture quelconque, choisissons pour chaque sommet une seule chaîne qui le contient et retirons-le des autres. Une partie d’une chaîne reste une chaîne. Après suppression des parties vides, on a une partition qui n’utilise pas plus de chaînes que la famille de départ. **Le minimum est le même avec ou sans condition de disjonction.**

### Q23
> [!INDICATION]
> Un voisin déjà pris est-il inutilisable, ou peut-on déplacer son partenaire ? Suivre les réaffectations possibles jusqu’à une droite libre.

> [!INDICATION]
> Maintenir un couplage sur un préfixe de sommets gauches. Au cours d’une tentative, mémoriser les gauches déjà explorées ; décider quand écrire dans le tableau de partenaires.

#### Solution

`m.(j)` contient le partenaire gauche de la droite d’indice global `n + j`, ou `-1`. Pour trouver une place à la gauche `i`, on essaie ses voisins. Si une droite est libre, on la prend. Si elle est occupée, on peut la prendre **à condition que son ancien partenaire ait trouvé une autre place**. On écrit donc dans `m` en remontant d’une recherche qui réussit.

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

**Effet d’une tentative.** Les appels suivent des arêtes depuis les gauches vers leurs voisines, puis des arêtes du couplage depuis les droites occupées vers leurs partenaires. Retenter la propre arête d’une gauche marquée ne mène à rien : le test de `vus` l’écarte. Si une droite libre est atteinte, les affectations successives échangent arêtes retenues et non retenues le long du chemin. Les anciens partenaires restent couplés, et la nouvelle gauche le devient. Le cardinal gagne un. Si la recherche échoue, aucune affectation n’est faite.

**Pourquoi le cardinal final est maximum.** Supposons le couplage maximum sur les gauches déjà traitées, ce qui est vrai pour le préfixe vide. En ajoutant la nouvelle gauche, l’optimum peut augmenter d’au plus un : retirer son éventuelle arête à un nouveau couplage redonne un couplage sur l’ancien préfixe. Un succès atteint donc le nouvel optimum.

Reste à justifier qu’un échec n’a rien fait manquer. S’il existait un couplage plus grand, considérons les arêtes qui appartiennent à un seul des deux couplages. Elles forment des chemins et des cycles alternant entre les deux. Un cycle a autant d’arêtes de chaque sorte ; il doit donc exister un chemin ayant une arête de plus du plus grand couplage. Ses extrémités sont libres pour le couplage courant : c’est un **chemin augmentant**. S’il ne partait pas de la nouvelle gauche, il serait entièrement situé dans l’ancien préfixe, car une gauche libre ne peut pas être intérieure à un tel chemin. Cela contredirait l’optimalité antérieure. Un gain possible est donc détectable depuis la nouvelle gauche, et la recherche explore précisément les réaffectations accessibles depuis elle.

> [!PIEGE]
> Un couplage auquel on ne peut plus **ajouter directement** d’arête est maximal, pas nécessairement maximum. Par exemple, si une gauche a deux voisines et qu’une autre n’a que l’une de ces voisines, un mauvais premier choix doit pouvoir être déplacé. Le tableau `vus` est propre à une tentative, pas à toute la construction.

### Q24
> [!INDICATION]
> Écrire les types successifs des objets à construire, de la matrice d’ordre à la liste de listes. Repérer quelle étape porte l’optimalité.

#### Solution

```ocaml
let minimum_cover (r:order) : int list list =
  chains_of_matching (maximum_matching (bipartite_of_order r))
```

Q18 construit les liaisons autorisées. Q23 en retient un nombre maximum compatible avec les contraintes de couplage. Q20 transforme le tableau de prédécesseurs en chemins disjoints, sans oublier les sommets non couplés et isolés. Enfin, l’identité de Q22 garantit que la couverture a un **nombre minimum de chaînes**. Aucun tri topologique supplémentaire n’est nécessaire.

### Q25
> [!INDICATION]
> Compter le travail d’une seule recherche à l’aide du tableau `vus`. Combien de listes de voisins peut-on reparcourir à la tentative suivante ?

> [!INDICATION]
> Pour tester la précision de la borne, envisager un ordre à deux niveaux dont toutes les gauches du premier niveau ont exactement les mêmes voisins, présentés dans le même ordre.

#### Solution

Notons $f$ le nombre d’arêtes. Les trois étapes de Q24 n’ont pas le même coût :

| Étape | Travail effectué | Temps |
|---|---|---|
| Construction du graphe | Lecture de la matrice et deux ajouts en tête par arête | $\Theta(n^2)$ |
| Recherche du couplage | $n$ tentatives, chacune initialisant `vus` et examinant au plus une fois la liste de chaque gauche | $O(n(n+f))$ |
| Reconstruction | Repérage des fins et un passage par sommet des chemins | $\Theta(n)$ |

Dans une tentative, il peut y avoir plusieurs appels arrivant à la même gauche, mais seul le premier parcourt sa liste ; les autres coûtent un test de marquage, imputable à l’arête qui a provoqué l’appel. Le total est donc $O(n^2+nf)$. L’antisymétrie autorise au plus une comparaison stricte par paire non ordonnée, donc $f\le n(n-1)/2$. On en déduit une borne **cubique**.

Pour établir une borne inférieure pour ce programme, posons $s=\lfloor n/2\rfloor$. Les $s$ premiers sommets sont tous strictement inférieurs à chacun des $s$ suivants, sans comparaisons strictes à l’intérieur de chaque niveau. Si $n$ est impair, on ajoute un dernier sommet incomparable à tous les autres. Q18 fabrique alors pour les premières gauches des listes de voisins identiques, dans le même ordre.

À la première tentative, on prend le premier voisin. À la deuxième, on tente de déplacer son partenaire, qui examine d’abord ce même voisin puis le second. Plus généralement, à la tentative $t$, les $t-1$ premiers voisins sont occupés par des partenaires distincts. La recherche repart au début de la même liste chez chacun d’eux : au niveau suivant, tous les partenaires des premières cases sont déjà marqués, jusqu’au premier qui ne l’est pas ou jusqu’à la droite libre. Les nombres de cases examinées dans les appels successifs sont $1,2,\ldots,t$. Le coût de cette tentative est donc $\Theta(t^2)$, et la somme jusqu’à $s$ est $\Theta(s^3)$.

$$\boxed{T_{\mathrm{pire}}(n)=\Theta(n^3)}$$

Il s’agit du coût de l’algorithme de couplage choisi, et non d’une borne inférieure sur tout algorithme de couverture.

## Bilan

- **Tenir compte de la représentation.** Une ligne donne les successeurs ; une colonne indique qui perd un arc quand on retire sa destination. Le graphe d’ordre inclut les boucles, le graphe des poursuites les exclut.
- **Prouver ce qui permet le prochain choix.** Pour le tri, avoir utilisé des numéros distincts ne suffit pas : il faut aussi que le suffixe déjà numéroté n’ait plus de successeur à numéroter. Pour le tas, c’est l’extraction répétée de racines qui rend toutes les paires comparables.
- **Distinguer coût d’un programme et impossibilité de faire mieux.** Compter les paires explique le coût de Q15. Construire deux ordres indiscernables sans lire une case établit la borne inférieure de Q16.
- **Vérifier une réduction dans les deux sens.** Les chemins issus d’un couplage sont des chaînes, et toute partition en chaînes fournit les arêtes consécutives d’un couplage. C’est cette réciproque qui permet de passer du maximum d’arêtes au minimum de chaînes.

Pour contrôler à la main orientation et indices, deux cas suffisent souvent à révéler une erreur : dans un ordre réduit à l’égalité, aucune poursuite n’est possible et chaque sommet forme sa propre chaîne ; dans un ordre total non vide, les comparaisons consécutives permettent de former une chaîne unique.
