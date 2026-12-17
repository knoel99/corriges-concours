# Centrale-Supélec MP — Informatique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d’option informatique, d’une durée de 4 heures, calculatrice autorisée. La partie I construit le code de Gray et ses circuits de conversion. La partie II étudie le rang des combinaisons, puis utilise un parcours à deux changements de bits pour résoudre un problème de sac à dos à cardinal imposé. Les programmes sont écrits en Caml, en syntaxe OCaml.

## Partie I — Code binaire de Gray

### I.A — Ordre lexicographique

### Q1
#### Solution

Une liste Caml de type `int list` est immuable : on ne peut pas en modifier les entiers en place. On représente donc le mot par une **liste de références distinctes**, une par bit, poids fort en tête.

```ocaml
let rec suivant (t : int ref list) : bool =
  match t with
  | [] -> false
  | b :: s ->
      if suivant s then true
      else if !b = 0 then (b := 1; true)
      else (b := 0; false)
```

On incrémente d’abord le suffixe. S’il déborde, il a été remis à zéro et la retenue arrive en `b`. Ainsi `false` signifie exactement que le mot initial ne contenait que des 1.

### Q2
#### Solution

```ocaml
let affiche_nuplet (t : int list) : unit =
  print_endline ("[" ^ String.concat "; " (List.map string_of_int t) ^ "]")

let affiche_tous (n : int) : unit =
  let frais (_ : int) : int ref = ref 0 in
  let lire (b : int ref) : int = !b in
  let t = List.init n frais in
  let ecrire () : unit = affiche_nuplet (List.map lire t) in
  ecrire ();
  while suivant t do ecrire () done
```

Le premier mot est affiché avant toute incrémentation ; le débordement qui suit le dernier mot ne produit aucun affichage.

### I.B — Construction réfléchie

### Q3
#### Solution

```ocaml
(* ajout : 'a -> 'a list list -> 'a list list *)
let rec ajout a = function
  | [] -> []
  | t :: s -> (a :: t) :: ajout a s
```

Chaque mot reçoit le préfixe `a`, sans changer sa position dans la liste.

### Q4
#### Solution

```ocaml
let rec monte (n : int) : int list list =
  if n = 1 then [[0]; [1]]
  else ajout 0 (monte (n - 1)) @ ajout 1 (descend (n - 1))
and descend (n : int) : int list list =
  if n = 1 then [[1]; [0]]
  else ajout 1 (monte (n - 1)) @ ajout 0 (descend (n - 1))
```

Renverser une concaténation échange ses deux blocs et renverse chacun d’eux. Cela justifie la seconde équation à partir de la première, par récurrence.

### Q5
#### Solution

En comptant l’appel initial, les deux fonctions ont le même nombre d’appels $T(n)$. On a $T(1)=1$ et, pour $n>1$, $T(n)=1+2T(n-1)$. Ainsi :

$$\boxed{T(n)=2^n-1}$$

À partir de `monte n`, cela fait $2^{n-1}$ appels à `monte` et $2^{n-1}-1$ à `descend`, puisque chaque nœud interne appelle une fois chaque fonction. Les deux nombres sont échangés à partir de `descend n`.

### Q6
#### Solution

Il suffit de **ne calculer qu’une fois la liste de taille inférieure** :

```ocaml
let rec monte_partage (n : int) : int list list =
  if n = 1 then [[0]; [1]]
  else
    let l = monte_partage (n - 1) in
    ajout 0 l @ ajout 1 (List.rev l)
```

On obtient le sens descendant par renversement. Il n’y a plus que **$n$ appels à `monte_partage`**, appel initial compris. Ce décompte ne comprend pas les opérations sur les listes : le résultat contient toujours $2^n$ mots.

### I.C — Numéro et valeur d’un mot de Gray

### Q7
#### Solution

Augmenter la largeur d’un bit préfixe par 0 la première moitié de la nouvelle liste : la valeur $g(k)$ est donc indépendante de la largeur suffisante choisie. À la largeur $n+1$, l’indice $2^n+r$ désigne le mot de position $r$ dans le bloc préfixé par 1. Son suffixe a pour indice $2^n-1-r$ dans la liste de largeur $n$ lue à l’endroit. D’où :

$$\boxed{g(2^n+r)=2^n+g(2^n-1-r)}$$

Pour $n=0$, la formule se lit $g(1)=1+g(0)$, ce qui est bien vérifié.

### Q8
#### Solution

Raisonnons par récurrence sur la largeur, zéros initiaux autorisés. Sur un bit, le codage est l’identité. À la largeur $n+1$, si $b_n=0$, le préfixe de Gray est 0 et la formule pour le suffixe résulte directement de la récurrence.

Si $b_n=1$, le préfixe de Gray est 1. D’après Q7, l’indice à coder sur les $n$ bits restants a pour bits $\bar b_{n-1}\cdots\bar b_0$, par complément dans $2^n-1$. Son bit de Gray de poids fort est $\bar b_{n-1}=b_{n-1}\oplus 1$. Pour les autres bits, complémenter les deux opérandes d’un XOR ne le change pas. Avec $b_{n+1}=0$, on a donc à toutes les positions :

$$\boxed{a_j=b_j\oplus b_{j+1}\qquad(0\le j\le n)}$$

### Q9
#### Solution

Le bit $j$ de $\lfloor k/2\rfloor$ est le bit $j+1$ de $k$, ou 0 au-delà du poids fort. Par Q8 :

$$\boxed{g(k)=k\oplus\lfloor k/2\rfloor}$$

La formule vaut aussi pour $k=0$.

### Q10
#### Solution

À partir de $b_{n+1}=0$, l’équation de Q8 impose successivement $b_j=a_j\oplus b_{j+1}$. Il vient :

$$\boxed{b_j=\bigoplus_{i=j}^{n} a_i}$$

Chaque mot de sortie possède ainsi un unique antécédent à largeur fixée. Préfixer la sortie par des zéros ne fait que préfixer cet antécédent par les mêmes zéros. **L’inversion est donc bien définie et unique sur $\mathbb N$** : $g$ est bijective.

### I.D — Circuits logiques

### Q11
#### Solution

Chaque paire entre parenthèses représente les deux fils d’entrée d’une porte ; un même signal peut alimenter plusieurs fils.

```text
 b2       ─────────────────→ a2
(b2, b1)  ──→ [ XOR ] ─────→ a1
(b1, b0)  ──→ [ XOR ] ─────→ a0
```

Il faut **deux XOR**, placés en parallèle.

### Q12
#### Solution

On réutilise le bit binaire déjà décodé pour produire le suivant :

```text
 a2       ─────────────────→ b2
(b2, a1)  ──→ [ XOR ] ─────→ b1
(b1, a0)  ──→ [ XOR ] ─────→ b0
```

Il faut **deux XOR**, cette fois en cascade.

### Q13
#### Solution

Dans le sens direct, relier $b_{n-1}$ à $a_{n-1}$ et, pour chaque $j<n-1$, les entrées $b_{j+1},b_j$ à une porte XOR de sortie $a_j$.

Dans le sens inverse, relier $a_{n-1}$ à $b_{n-1}$, puis produire $b_j$ avec une porte XOR d’entrées $b_{j+1},a_j$, en descendant jusqu’à $j=0$.

**Minimum : $n-1$ portes dans chacun des deux sens.** En effet, hors poids fort, les $n-1$ sorties sont des fonctions distinctes, chacune dépendant de plusieurs entrées. Aucune n’est un simple fil d’entrée et une porte n’a qu’une sortie.

## Partie II — Énumération des combinaisons

### II.A — Combinaisons de trois éléments

### Q14
#### Solution

```ocaml
let comb3 (n : int) : unit =
  for i = 0 to n - 3 do
    for j = i + 1 to n - 2 do
      for k = j + 1 to n - 1 do
        affiche_nuplet [i; j; k]
      done
    done
  done
```

Les bornes imposent $i<j<k$. À préfixe fixé, la coordonnée suivante croît : l’ordre est lexicographique.

### II.B — Ordre lexicographique et rang

### Q15
#### Solution

À la position $i$, toute combinaison vérifie $i\le c_i\le n-p+i$, puisqu’il faut placer $i$ éléments avant et $p-1-i$ après. Les deux bornes sont simultanément réalisables :

- **Première :** $(0,1,\ldots,p-1)$.
- **Dernière :** $(n-p,n-p+1,\ldots,n-1)$.

### Q16
#### Solution

On cherche la position **la plus à droite** qui n’a pas atteint sa borne. On l’incrémente puis on minimise le suffixe.

```ocaml
let comb_suivante (n : int) (c : int array) : unit =
  let p = Array.length c in
  let j = ref (p - 1) in
  while !j >= 0 && c.(!j) = n - p + !j do decr j done;
  if !j < 0 then invalid_arg "comb_suivante";
  c.(!j) <- c.(!j) + 1;
  for i = !j + 1 to p - 1 do
    c.(i) <- c.(i - 1) + 1
  done
```

Aucune progression n’est possible en conservant un préfixe plus long. À partir du premier indice modifié, on a fait le plus petit choix possible à chaque position. Avec la sentinelle $c_p=n$, le pivot est le **plus grand** indice $j$ tel que $c_{j+1}>c_j+1$, et non le plus petit comme le suggère l’indication du sujet.

### Q17
#### Solution

```ocaml
let enumere (n : int) (p : int) : unit =
  let identite (i : int) : int = i in
  let c = Array.init p identite in
  affiche_nuplet (Array.to_list c);
  while p > 0 && c.(0) < n - p do
    comb_suivante n c;
    affiche_nuplet (Array.to_list c)
  done
```

Pour $p>0$, dès que $c_0=n-p$, la stricte croissance impose toute la dernière combinaison. Le programme couvre aussi $p=0$ par un unique affichage.

### Q18
#### Solution

Notons $R(c)$ le nombre demandé, sans compter $c$ elle-même. Avec $c_{-1}=-1$, une combinaison antérieure diffère pour la première fois à un indice $i$ où elle prend une valeur $t$ comprise entre $c_{i-1}+1$ et $c_i-1$. Il reste à choisir $p-1-i$ éléments parmi $n-1-t$. Ainsi :

$$R(c)=\sum_{i=0}^{p-1}\ \sum_{t=c_{i-1}+1}^{c_i-1}\binom{n-1-t}{p-1-i}$$

Une forme plus courte s’obtient en comptant les combinaisons **postérieures**. Si la première différence est en $i$, leurs $p-i$ derniers éléments sont tous choisis parmi les $n-1-c_i$ éléments strictement supérieurs à $c_i$. Par complément :

$$\boxed{R(c)=\binom np-1-\sum_{i=0}^{p-1}\binom{n-1-c_i}{p-i}}$$

On convient que $\binom uv=0$ si $0\le u<v$.

### Q19
#### Solution

Fixons le degré $p\ge1$. Choisissons $n$ assez grand pour que $\binom np>N$ ; c’est possible même en fixant les $p-1$ premiers éléments, puisque le dernier a alors jusqu’à $n-p+1$ choix. Il existe une combinaison $c$ avec exactement $N$ combinaisons après elle : celle de rang $\binom np-1-N$. Par Q18, en posant $n_k=n-1-c_{p-k}$ :

$$\boxed{N=\sum_{k=1}^{p}\binom{n_k}{k}}$$

La stricte croissance des $c_i$ donne $0\le n_1<\cdots<n_p$. L’argument vaut également pour $N=0$.

### Q20
#### Solution

Posons $d=m-p+1$. Par symétrie puis par la formule de Pascal :

$$\binom{m-k}{p-k}=\binom{m-k+1}{d}-\binom{m-k}{d}$$

En sommant, les termes intermédiaires s’annulent. Les termes extrêmes sont $\binom{m+1}{d}$ et $\binom{d}{d}=1$. D’où :

$$\boxed{\sum_{k=0}^{p-1}\binom{m-k}{p-k}=\binom{m+1}{p}-1}$$

Pour $p=0$, les deux membres valent 0.

### Q21
#### Solution

Soit $m=n_p$ dans une décomposition de degré $p$. La croissance stricte impose $m\ge p-1$ et $n_i\le m-p+i$. Pour $m\ge p$, Q20 donne donc :

$$N\le\sum_{i=1}^{p}\binom{m-p+i}{i}=\binom{m+1}{p}-1$$

Le dernier terme seul fournit la borne inférieure. Si $m=p-1$, tous les $n_i$ valent $i-1$ et $N=0$. Dans tous les cas :

$$\boxed{\binom{m}{p}\le N<\binom{m+1}{p}}$$

Sur les entiers $m\ge p-1$, la suite $\binom mp$ est strictement croissante par Pascal. Ainsi $n_p$ est forcé. En retranchant $\binom{n_p}{p}$ et en appliquant le même raisonnement au degré inférieur, on détermine successivement tous les $n_i$. **La décomposition est unique à degré fixé**, y compris pour 0.

### II.C — Sac à dos à cardinal imposé

### Q22
#### Solution

Parcourir les combinaisons comme en Q17, en remplaçant l’affichage par le calcul de la masse et de la valeur des $p$ objets. **Conserver une copie de la combinaison admissible de plus grande valeur rencontrée**, en acceptant la première admissible comme optimum provisoire. Le test est « masse $<M$ » suivant le texte. L’exhaustivité garantit l’optimalité ; si aucune combinaison n’est admissible, il n’y a pas de solution.

### Q23
#### Solution

Une somme de $p$ termes demande $p-1$ additions lorsqu’on l’initialise au premier terme. En calculant systématiquement les deux sommes, on effectue :

$$\boxed{2(p-1)\binom np\ \text{additions}}$$

Si la valeur n’est calculée qu’après un test de masse réussi, le nombre devient $(p-1)(\binom np+A)$, où $A$ est le nombre de combinaisons admissibles.

### II.D — Ordre de Gray à poids fixé

### Q24
#### Solution

Au sous-ensemble $C$, associer le mot $a_{n-1}\cdots a_0$ où **$a_i=1$ si et seulement si $i\in C$**. Les mots obtenus sont exactement ceux qui contiennent $p$ bits à 1. On conserve la convention « poids fort en tête » : l’objet 0 correspond au bit de droite.

### Q25
#### Solution

```ocaml
let rec monte (n : int) (p : int) : int list list =
  if p < 0 || p > n then []
  else if n = 0 then [[]]
  else
    ajout 0 (monte (n - 1) p)
    @ ajout 1 (descend (n - 1) (p - 1))
and descend (n : int) (p : int) : int list list =
  if p < 0 || p > n then []
  else if n = 0 then [[]]
  else
    ajout 1 (monte (n - 1) (p - 1))
    @ ajout 0 (descend (n - 1) p)
```

Préfixer par 0 laisse le poids à produire inchangé ; préfixer par 1 le diminue d’une unité. Les deux blocs restent dans l’ordre de Q4. À longueur nulle, il existe un seul mot de poids nul, la liste vide.

### Q26
#### Solution

Notons $F_{n,p}$ et $L_{n,p}$ le premier et le dernier mot de `monte n p`. Le premier prend des 0 tant qu’il reste assez de places pour les 1. Le dernier, si $p>0$, est le dernier du bloc préfixé par 1 : son suffixe est donc le **premier** de `monte (n-1) (p-1)`. Ainsi :

$$\boxed{F_{n,p}=0^{n-p}1^p}$$

$$\boxed{L_{n,p}=1\,0^{n-p}1^{p-1}\quad(p>0)}$$

Pour $p=0$, les deux extrémités valent $0^n$.

### Q27
#### Solution

Par récurrence sur $n$, les transitions internes à chaque bloc ont la propriété voulue : préfixer par un bit fixe ou inverser le sens de lecture conserve le nombre de différences. Les listes réduites à un mot n’ont pas de transition interne.

À la jonction, pour $0<p<n$ et $m=n-1$, on passe de $0L_{m,p}$ à $1L_{m,p-1}$. Le premier bit change. Les deux suffixes diffèrent en une seule position par Q26 : pour $p\ge2$, l’un a un 1 terminal de plus à la place d’un 0 ; pour $p=1$, on compare $10^{m-1}$ à $0^m$. Cela achève la récurrence pour `monte`, donc pour sa liste inverse `descend`.

Enfin, $L_{n,p}$ et $F_{n,p}$ diffèrent aux positions de poids $2^{n-1}$ et $2^{p-1}$ seulement. **Chaque transition, retour compris, échange un 1 et un 0.** Pour les poids dégénérés $p=0,n$, le retour du mot unique à lui-même ne change aucun bit.

### Q28
#### Solution

**Le signe dépend du sens du parcours.** La congruence imprimée correspond à `descend`. Pour `monte`, avec $r=g^{-1}(a)$ et $r'=g^{-1}(a')$, c’est $r'-r$ qui est congru à $2^j$. Par exemple, pour $n=3,p=1$, `monte` commence par $001,010$, de rangs 1 et 3 ; $1-3$ vaut 6 modulo 8, ni 2 ni 4.

Dans le sens décroissant on applique l’écart admis ; dans le sens croissant on l’applique à la même paire lue en sens inverse. On teste donc, par $j$ **croissant** à partir de 1, les rangs $r+2^j$ pour `monte`, ou $r-2^j$ pour `descend`, modulo $2^n$. On rend le premier dont le mot de Gray est de poids $p$ : le vrai voisin figure parmi les essais et aucun mot de poids $p$ ne peut le précéder dans le sens choisi.

Le calcul sur des listes de bits évite toute borne de largeur liée aux entiers machine.

```ocaml
let rec decode (haut : int) (a : int list) : int list =
  match a with
  | [] -> []
  | x :: s ->
      let b = haut lxor x in b :: decode b s

let rec encode (haut : int) (r : int list) : int list =
  match r with
  | [] -> []
  | b :: s -> (haut lxor b) :: encode b s

let poids (a : int list) : int = List.fold_left (+) 0 a

(* Ici seulement, le bit de poids faible est en tete. *)
let rec deplace (plus : bool) (j : int) (r : int list) : int list =
  match r with
  | [] -> []
  | b :: s ->
      if j > 0 then b :: deplace plus (j - 1) s
      else
        let propage = if plus then b = 1 else b = 0 in
        (1 - b) :: (if propage then deplace plus 0 s else s)

let voisin (plus : bool) (a : int list) : int list =
  let n = List.length a and p = poids a in
  if p = 0 || p = n then a
  else
    let r = List.rev (decode 0 a) in
    let rec essai (j : int) : int list =
      if j > max p (n - p) then failwith "aucun saut"
      else
        let r' = deplace plus j r in
        let a' = encode 0 (List.rev r') in
        if poids a' = p then a' else essai (j + 1)
    in
    essai 1

let suivant (a : int list) : int list = voisin true a
let suivant_descend (a : int list) : int list = voisin false a
```

`deplace` propage une retenue ou un emprunt à partir du bit $j$. Abandonner la retenue ou l’emprunt final réalise la réduction modulo $2^n$.

### II.E — Remplissage optimal

### Q29
#### Solution

1. Partir de $F_{n,p}$, qui sélectionne les indices $0,\ldots,p-1$. Calculer la masse $S$ et la valeur $V$ de cette sélection. Initialiser le meilleur choix à « absent ».
2. Pour le mot courant, si $S<M$ et si le meilleur choix est absent ou de valeur strictement inférieure à $V$, mémoriser le choix courant et sa valeur.
3. Calculer le mot suivant par Q28. Si c’est le mot initial, arrêter. Sinon, repérer l’indice $u$ passant de 1 à 0 et l’indice $v$ passant de 0 à 1. Mettre à jour les totaux :
   
   $$S\leftarrow S-m_u+m_v$$
   
   $$V\leftarrow V-v_u+v_v$$

   Prendre le nouveau mot comme mot courant et revenir à l’étape 2.
4. **Rendre les $p$ indices marqués dans le meilleur choix**, ou signaler qu’il n’existe aucun remplissage admissible.

Q27 justifie les mises à jour et Q25 l’exhaustivité. Après l’initialisation, chaque changement de sélection coûte deux additions et deux soustractions sur les masses et valeurs, indépendamment de $p$.

## Bilan

Le rang binaire et le mot de Gray associé se convertissent dans les deux sens avec $n-1$ portes XOR. L’ordre lexicographique permet de compter les combinaisons par préfixes et d’établir l’existence et l’unicité de la décomposition combinatoire. L’ordre de Gray restreint au poids $p$ fournit un autre avantage : passer d’une sélection à la suivante ne demande de remplacer qu’un objet.
