# X MP — Informatique (option) 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Plus proche ancêtre commun » comporte 18 questions. Elle traite successivement du calcul direct dans un arbre, de la réduction à un minimum sur un tour eulérien, des opérations sur les bits, du cas des arbres binaires complets et de la réduction inverse d'un minimum sur un segment à un problème d'ancêtre commun.

L'épreuve dure **quatre heures**, sans calculatrice. Les Q1 à Q5, Q7, Q10, Q11 et Q16 sont des points d'entrée courts. On peut traiter les parties dans un autre ordre en conservant les résultats intermédiaires nécessaires. En particulier, la Q15 réemploie la Q2 et la Q12, et la Q10 repose sur les Q6 et Q9. Garder du temps pour vérifier le chevauchement des blocs en Q9 et pour décrire l'état de la pile aux Q17 et Q18.

Les notions principales sont les parcours d'arbres, les invariants, le prétraitement de tableaux, les manipulations de bits et l'analyse amortie. Dans les exemples d'arbres, les relations utilisées se lisent aussi dans le tour eulérien écrit ou se déduisent des conventions du sujet.

**Langage choisi** · Caml (syntaxe OCaml). Dans les quatre premières parties, `a` désigne l'arbre donné et `n` son nombre de nœuds. Les procédures de remplissage sont appelées avant les requêtes correspondantes. Les identifiants Caml `matrice`, `b` et `binv` représentent les tableaux $M$, $B$ et $B^{-1}$ de l'énoncé.

```ocaml
type arbre = Noeud of int * arbre list
```

## Partie I — Une solution simple

**Rappel de cours.** Un parcours postfixe traite les fils avant leur père. Il permet de calculer une donnée locale à partir des résultats des appels récursifs. Ici, la numérotation (P) transforme ensuite un problème de parcours en un test sur un intervalle d'entiers.

### Q1

> [!INDICATION]
> Chercher quelle information un appel doit renvoyer à son père, en plus de la valeur qu'il écrit dans le tableau.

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

> [!METHODE]
> Donner deux rôles distincts à l'appel récursif est commode. Il retourne au père la taille utile au calcul en cours et laisse dans le tableau la taille destinée aux futures requêtes. Sur une feuille, le parcours de la liste vide laisse la somme initiale égale à un.

### Q2

> [!INDICATION]
> Traduire la propriété (P) en bornes d'un intervalle. Quelle information de la Q1 fixe la borne de fin ?

#### Solution

Par (P), le sous-arbre $j$ occupe exactement l'intervalle d'entiers allant de $j$ à $j+\mathrm{taille}[j]-1$. On teste son appartenance en **temps constant**.

```ocaml
let appartient i j =
  j <= i && i < j + taille.(j)
```

> [!PIEGE]
> Le second argument désigne la racine du sous-arbre. La borne supérieure est exclue. Si le sous-arbre commence au nœud $4$ et contient six nœuds, il contient $4$ et $9$, tandis que $10$ est extérieur.

### Q3

> [!INDICATION]
> Partir d'un nœud dont on sait que le sous-arbre contient les deux nœuds cherchés.

> [!INDICATION]
> Examiner les fils. Que signifie l'échec de la descente si l'une des cibles est le nœud courant ?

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

> [!METHODE]
> L'invariant explique à la fois la descente et l'arrêt. Les sous-arbres de fils distincts sont disjoints, donc au plus un fils peut convenir. Sur une chaîne, on peut descendre très loin, mais le travail à chaque niveau reste borné par le nombre de fils de ce niveau.

## Partie II — Une solution plus efficace

**Rappel de cours.** Un tableau peut être prétraité pour répondre à de nombreuses requêtes sur des segments. Un tour eulérien mémorise les passages par chaque nœud à l'aller et au retour. La table des minima exploite l'idempotence de l'opération minimum. Une valeur présente dans deux blocs compte autant qu'une valeur présente une seule fois.

### Q4

> [!INDICATION]
> Entre deux termes successifs de la séquence, suivre le déplacement effectué dans l'arbre. Combien de fois la définition fait-elle franchir une arête ?

#### Solution

Le premier terme du tour est la racine. Chaque arête est ensuite parcourue une fois vers son fils et une fois en sens inverse. On ajoute un terme à l'arrivée de chaque traversée. Comme l'arbre a $n-1$ arêtes, la longueur du tour est

$$\boxed{m=2n-1}$$

Si l'arbre est réduit à sa racine, il n'y a aucune traversée d'arête. La formule donne bien un seul terme. Pour une racine qui n'a qu'un fils feuille, les trois termes sont l'entrée dans la racine, l'entrée dans la feuille et le retour à la racine.

### Q5

> [!INDICATION]
> Repérer la prochaine case libre avec un curseur partagé par tous les appels.

> [!INDICATION]
> Utiliser une occurrence dont on sait exactement quand elle est produite par le parcours.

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

> [!PIEGE]
> La réécriture du père après chaque fils concerne `euler`. On affecte `index` au moment de l'entrée, avant l'incrément, ce qui vise exactement la case où le nœud va être écrit. N'importe quelle autre occurrence serait aussi valable si son indice était correctement mémorisé.

### Q6

> [!INDICATION]
> Considérer le bloc du tour correspondant au sous-arbre du PPAC. Repérer quels numéros peuvent apparaître à l'intérieur.

> [!INDICATION]
> Si aucun des deux nœuds n'est le PPAC, examiner la transition entre les visites des deux fils qui les contiennent.

#### Solution

Soit $u$ le PPAC de $i$ et $j$. Dans le tour, la visite du sous-arbre $u$ forme un bloc contigu qui contient toutes les occurrences de ses nœuds. Le segment entre les occurrences choisies de $i$ et $j$ est donc inclus dans ce bloc. Par (P), toutes ses étiquettes sont au moins égales à $u$.

Si $u$ est l'une des deux cibles, il apparaît à une extrémité du segment. Sinon, les cibles sont dans deux sous-arbres de fils distincts de $u$. Le tour écrit $u$ entre les visites de ces deux sous-arbres. **Dans les deux cas, $u$ est le minimum du segment**, quel que soit le choix des occurrences.

Avec les premières occurrences de $5$ et $8$ dans l'exemple (1), le segment lu est `[5; 4; 6; 4; 7; 8]`. Le passage par $4$ marque le retour depuis un fils avant la descente vers un autre.

> [!PIEGE]
> Le minimum porte sur les **numéros** grâce à (P). Pour des étiquettes arbitraires, un descendant pourrait porter un numéro inférieur à celui de son ancêtre et invalider ce raisonnement.

### Q7

> [!INDICATION]
> Regarder comment varie l'exposant recherché quand l'entier donné est divisé par deux, avec quotient entier.

#### Solution

Pour $x\geq 2$, une puissance $2^r$ avec $r\geq 1$ est inférieure ou égale à $x$ si et seulement si $2^{r-1}$ est inférieure ou égale au quotient entier de $x$ par deux. À $x=1$, l'exposant maximal est zéro.

```ocaml
let rec log2 x =
  if x = 1 then 0
  else 1 + log2 (x / 2)
```

La fonction calcule **$\lfloor\log_2 x\rfloor$** en $O(1+\log x)$ opérations.

Par exemple, en partant de $13$, les quotients successifs sont $6$, $3$, puis $1$. Les trois divisions correspondent à l'exposant $3$ de la plus grande puissance de deux admissible. Le calcul reste exact au passage d'une puissance de deux.

### Q8

> [!INDICATION]
> Commencer par les segments réduits à un élément. Couper un segment de longueur puissance de deux en deux blocs dont les minima sont déjà connus.

> [!INDICATION]
> Prévoir l'information dont une requête aura besoin pour choisir directement une colonne.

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

> [!METHODE]
> La condition sur l'indice de départ est liée à la dernière case du bloc. Le départ maximal est autorisé et se situe à une longueur de bloc de la fin du tableau. La borne de la boucle est donc inclusive, même pour la dernière colonne de la matrice.

### Q9

> [!INDICATION]
> Chercher deux segments de même longueur parmi ceux précalculés, l'un appuyé à gauche et l'autre à droite.

> [!INDICATION]
> Vérifier la couverture du segment à l'aide de la puissance de deux suivante. Que change le chevauchement pour un minimum ?

#### Solution

On note $L$ la longueur $j-i+1$ et $H$ la plus grande puissance de deux inférieure ou égale à $L$. Les blocs de longueur $H$ qui commencent en $i$ et qui finissent en $j$ sont inclus dans le segment et le couvrent, puisque $L<2H$. Le minimum du segment est donc le minimum de leurs deux minima, même si les blocs se recouvrent.

```ocaml
let minimum i j =
  let exposant = log_longueur.(j - i + 1) in
  let longueur = 1 lsl exposant in
  min matrice.(i).(exposant) matrice.(j - longueur + 1).(exposant)
```

La table donne l'exposant par un seul accès. **La requête est en temps constant.**

Prenons les indices de $2$ à $7$. La longueur totale est de six et les deux blocs utilisés couvrent les indices de $2$ à $5$ et de $4$ à $7$. Le chevauchement répète les indices $4$ et $5$. Si la longueur demandée est déjà une puissance de deux, les deux blocs sont identiques.

> [!PIEGE]
> La fonction de la Q7 appelle récursivement le même calcul après chaque division. Pour garantir la borne de la requête, on déplace tous ces calculs dans le prétraitement de la Q8.

### Q10

> [!INDICATION]
> Réutiliser la réduction de la Q6. L'ordre des arguments impose-t-il l'ordre de leurs occurrences dans le tour ?

#### Solution

On ordonne les indices des deux occurrences et on applique la Q6. **La requête est en temps constant.**

```ocaml
let ppac2 i j =
  let p = index.(i) and q = index.(j) in
  minimum (min p q) (max p q)
```

Si $i$ et $j$ coïncident, les deux indices sont égaux. Le minimum du segment réduit à cette case renvoie directement le nœud. Les tables sont partagées par toutes les requêtes sur le même arbre.

## Partie III — Opérations sur les bits des entiers primitifs

**Rappel de cours.** Si l'entier positif $x$ a son bit de poids fort au rang $r$, alors $2^r$ est la plus grande puissance de deux qui ne dépasse pas $x$. Un décalage logique à droite de $p$ places correspond à la division entière par $2^p$. En Caml, `lsr` et `lsl` sont les décalages, `lxor` est le OU exclusif et `lor` est le OU bit à bit.

### Q11

> [!INDICATION]
> Suivre le déplacement du bit recherché après chaque décalage. Identifier une valeur d'arrêt où son rang est connu.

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

> [!METHODE]
> Le compteur mesure la position initiale du bit qui devient le bit des unités à l'arrêt. Par exemple, $(10110)_2$ devient successivement $(1011)_2$, $(101)_2$, $(10)_2$ et $(1)_2$. Le rang initial du bit dominant est quatre.

### Q12

> [!INDICATION]
> Découper mentalement le mot en octets. Utiliser des comparaisons pour repérer la partie qui contient un bit à $1$ de rang maximal.

> [!INDICATION]
> Vérifier les cas où le mot est court et où le bit recherché est dans le quatrième octet.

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

Les frontières $256$ et $65\,536$ sont les premières valeurs qui débordent respectivement d'un et de deux octets. Ainsi $256$ donne l'octet $1$ après un décalage de huit, et $65\,536$ donne l'octet $1$ après un décalage de seize. Le résultat de la table est relatif à l'octet retenu. On ajoute le nombre de positions retirées pour le convertir en rang dans le mot initial.

> [!PIEGE]
> L'entrée zéro de la table facilite le calcul de l'entrée un. La spécification de `bit_fort` porte sur les entrées positives et les appels de la Q15 respectent cette condition.

## Partie IV — Cas particulier d’un arbre binaire complet

**Rappel de cours.** Les chemins issus de la racine codent les nœuds d'un arbre binaire ordonné. Quand un chemin est un préfixe d'un autre, le premier nœud est un ancêtre du second. Plus généralement, le plus long préfixe commun décrit le PPAC. Le bit d'arrêt permet de distinguer un chemin court de ses prolongements.

### Q13

> [!INDICATION]
> Transmettre à chaque appel le code courant et le poids de son bit d'arrêt. Pour un fils, comparer le rôle des deux positions autour du bit d'arrêt du père.

> [!INDICATION]
> Calculer le poids initial à partir du nombre de nœuds, puis déterminer le poids du prochain bit d'arrêt en une opération.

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

Sur l'exemple de hauteur deux, la racine porte le code $4$ et le poids d'arrêt $4$. Une descente donne un poids d'arrêt de $2$. Les codes des deux fils sont alors $2$ et $6$. Une seconde descente donne un poids d'arrêt de $1$ et des codes impairs aux feuilles. Pour une racine seule, le code est $1$ et aucune descente n'est nécessaire.

### Q14

> [!INDICATION]
> Lire le OU exclusif de gauche à droite en faisant abstraction des zéros initiaux. Relier son premier $1$ à une décision du chemin dans l'arbre.

> [!INDICATION]
> Pour recoder l'ancêtre, repérer ce qu'il faut garder du préfixe et où replacer le bit d'arrêt.

#### Solution

Comme les nœuds sont incomparables pour l'ascendance, leurs chemins se séparent avant le bit d'arrêt de chacun de leurs codes. Le bit de poids fort du OU exclusif représente la première bifurcation. Les bits de rang strictement supérieur à $k$ codent le chemin commun et le bit de rang $k$ code le premier choix de fils différent. **L'indice $k$ est la hauteur du PPAC $u$.**

On conserve le préfixe commun, on met le bit de rang $k$ à $1$ et on efface les bits de rang inférieur. En notation Caml, **le code du PPAC est `((b.(i) lsr k) lor 1) lsl k`**.

Dans l'exemple, les codes de $3$ et $5$ sont $(011)_2$ et $(101)_2$. Leur OU exclusif vaut $(110)_2$. Le bit dominant est au rang $2$ et le code reconstruit est $(100)_2$, celui de la racine.

> [!METHODE]
> Le décalage à droite amène le bit divergent au rang zéro. Le OU avec $1$ force ce bit, puis le décalage inverse remet le préfixe en place et ajoute les zéros terminaux. L'opération fonctionne aussi lorsque le bit divergent est le plus haut possible.

### Q15

> [!INDICATION]
> Traiter les configurations de la définition du PPAC avant d'appliquer le résultat de la Q14. Quel tableau permet de revenir du code à l'étiquette ?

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

> [!PIEGE]
> Le bit d'arrêt peut créer une divergence entre les **codes** d'un ancêtre et de son descendant, alors que leurs chemins ne bifurquent pas. Pour les codes $(010)_2$ et $(011)_2$ des nœuds $1$ et $3$, la formule de la Q14 donnerait le code de $3$. Le test d'ascendance renvoie correctement $1$.

## Partie V — Application

**Rappel de cours.** L'arbre défini à partir de $T$ est un arbre cartésien pour le minimum. Dans un parcours infixe, les positions reviennent dans l'ordre du tableau. La racine de chaque sous-arbre porte une valeur minimale parmi ses descendants. On peut représenter la branche droite par une pile dont le sommet est le nœud le plus profond. Le coût total s'obtient en comptant les empilements et les dépilements sur toutes les insertions.

### Q16

> [!INDICATION]
> Chercher quelle position du minimum forme le sous-problème le plus grand. Imaginer un tableau dont tous les segments récursifs reproduisent cette situation.

#### Solution

Chaque nœud créé correspond à un sous-problème non vide. Sur les $n$ sous-problèmes, chacun examine au plus $n$ éléments, d'où une borne $O(n^2)$. Si $T$ est strictement croissant, le minimum est toujours en tête du segment et le seul appel récursif porte sur un segment de longueur inférieure d'une unité. Le coût est alors proportionnel à la somme des longueurs de $1$ à $n$. **Le pire cas est en $\Theta(n^2)$.**

Sur un tableau de quatre éléments strictement croissant, les recherches du minimum portent donc sur des tailles $4$, $3$, $2$ et $1$. Le coût à un niveau dépend de la longueur du segment parcouru. Il faut additionner ces coûts sur toute la chaîne d'appels.

### Q17

> [!INDICATION]
> Si la branche droite est une pile, le nouveau nœud se compare d'abord au sommet. Identifier ce que représente le suffixe retiré dans l'arbre après insertion.

> [!INDICATION]
> Pendant le dépilement, mémoriser le sous-arbre déjà recollé et examiner de quel côté le placer au dépilement suivant.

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

Sur le tableau `[2; 4; 3; 3]`, l'arrivée du premier $3$ dépile $4$ et l'attache à gauche du nouveau nœud. La racine $2$ reste dans la pile. Le second $3$ ne retire aucun nœud et devient fils droit du premier $3$ lors du recollement final. Le premier $3$ est donc le minimum retenu sur le sous-tableau `[4; 3; 3]`.

> [!PIEGE]
> La comparaison stricte fait passer à droite les occurrences égales et produit le choix du minimum le plus à gauche. Deux occurrences d'une même valeur restent deux nœuds distincts. Pour appliquer ensuite `ppac2`, garder l'indice d'origine dans chaque fragment pendant la construction. Une numérotation en préordre produit (P). Une table associe alors chaque indice d'origine à son numéro et une autre donne la valeur portée par chaque numéro.

### Q18

> [!INDICATION]
> Observer le devenir d'un fragment une fois dépilé. Compter les dépilements sur l'ensemble de l'algorithme et examiner la longueur des listes concaténées.

#### Solution

Chaque élément est empilé une fois. Il est dépilé au plus une fois pendant les insertions ou le recollement final. Chaque dépilement coûte $O(1)$, car la liste à gauche de `@` a au plus un élément. Chaque insertion demande au plus un test d'arrêt supplémentaire après ses dépilements. **Le temps total est donc en $O(n)$ et l'espace en $O(n)$.**

> [!METHODE]
> Une insertion peut dépiler presque toute la branche droite. Cette dépense est imputée aux fragments retirés, qui ne reviendront plus sur la pile. Le comptage donne une borne sur le coût cumulé, même lorsqu'une insertion isolée est longue.

## Bilan

- **Parcours et invariants.** Identifier l'information renvoyée par un appel récursif, puis justifier l'état conservé pendant une descente. Les Q1, Q3 et Q6 se transposent à d'autres calculs sur des sous-arbres.
- **Coût du prétraitement et coût des requêtes.** Pour un arbre arbitraire, le tour eulérien, la table des minima et la table des logarithmes permettent une requête en temps constant après un prétraitement en $O(n\log n)$. La Q9 utilise la couverture par des blocs qui peuvent se chevaucher. Pour une somme, un tel chevauchement compterait deux fois les mêmes termes.
- **Représentation binaire.** Dans un arbre binaire complet, les codes transportent le chemin et un bit d'arrêt. Les tests d'ascendance protègent les cas où un chemin se termine avant l'autre. Le test par octets de la Q12 et la reconstruction du préfixe de la Q14 s'appliquent à d'autres calculs sur des mots binaires.
- **Pile et analyse amortie.** Compter les opérations par fragment, comme en Q18, établit le coût linéaire de la construction de l'arbre cartésien. Une fois les positions reliées aux nœuds numérotés, le prétraitement de la partie II fournit le minimum d'un segment de $T$ à partir de ses deux extrémités.
