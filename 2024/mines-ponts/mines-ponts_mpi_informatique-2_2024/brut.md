# Mines-Ponts MPI — Informatique 2 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c73d4fcf4d24f3d38bed255fa36c42849316c3cb#diff-1b22d6cec1d19621e8102be515c71cd7d145cc2552cb540d17fa73993c272c70) |

## Présentation du sujet

L’épreuve dure 4 heures et comporte 36 questions. La première partie construit en OCaml des flots dont la tête est disponible et la queue différée. Les trois parties suivantes utilisent cette représentation pour estimer un cardinal, combiner des registres à décalage et énumérer des objets combinatoires. On reprend le type du sujet :

```ocaml
type 'a stream = Nil | Cons of 'a * (unit -> 'a stream)
```

## Partie I — Flots de données

**1.1. Motivation**

### Q1
#### Solution

```text
list_finite -> [1 | o] -> [2 | o] -> [3 | o] -> []

list_ones   -> [1 | o] --+
                ^        |
                +--------+
```

Chaque bloc `(::)` a deux champs : la tête et la queue. Il y a trois blocs dans le premier cas, **un seul bloc, dont la queue pointe sur lui-même**, dans le second. Ce sont des blocs de données OCaml, stockés dans le **tas** pour les allocations dynamiques, et non dans la pile des appels. Une constante peut aussi être placée en données statiques par le compilateur.

### Q2
#### Solution

*Stack* signifie **pile**, ici pile des appels. Notons `f` la fonction auxiliaire. Pour rendre `f 0 1`, il faut construire `0 :: f 1 1` ; pour rendre `f 1 1`, il faut construire `1 :: f 1 2` ; viennent ensuite `1 :: f 2 3`, puis `2 :: f 3 5`, etc.

L’évaluation est stricte : la queue doit être disponible pour que le constructeur puisse rendre son résultat. Il n’y a aucun cas d’arrêt et chaque appel attend le résultat du suivant. **La pile déborde avant qu’une liste soit rendue.**

### Q3
#### Solution

**La compilation réussit ; l’erreur survient à l’exécution.** La définition récursive est licite et bien typée. C’est l’initialisation de `list_fibo` au lancement de `./fibo` qui provoque le débordement de pile.

**1.2. Définition des flots de données**

### Q4
#### Solution

```ocaml
let integers : int stream =
  let rec depuis n =
    Cons (n, fun () -> depuis (n + 1))
  in
  depuis 0
```

Comme dans l’énoncé, on fait abstraction de la borne des `int` pour parler de tous les naturels. Sur machine, l’énumération croissante n’est exacte que jusqu’à `Int.max_int`.

### Q5
#### Solution

```ocaml
let rec range (a : int) (b : int) : int stream =
  if a >= b then Nil
  else Cons (a, fun () -> range (a + 1) b)
```

### Q6
#### Solution

**Non.** Il n’existe qu’un ensemble dénombrable de programmes OCaml : un code source est un texte fini sur un alphabet fini. En revanche, les suites à valeurs dans les deux seules chaînes `"a"` et `"b"` sont déjà indénombrables. Si on numérote ces suites, on peut en construire une qui, à chaque rang $n$, choisit la chaîne différente de celle au même rang dans la suite numéro $n$. Elle échappe à la numérotation. Toutes ne peuvent donc pas être engendrées par un programme. Si le terme de rang $n$ est donné par une fonction totale calculable `sigma`, on peut en revanche former `map sigma integers` avec la fonction de Q11, dans le modèle d’entiers du sujet.

**1.3. Quelques manipulations de base des flots de données**

### Q7
#### Solution

```ocaml
let hd (u : 'a stream) : 'a =
  match u with
  | Nil -> failwith "hd"
  | Cons (x, _) -> x
```

### Q8
#### Solution

```ocaml
let tl (u : 'a stream) : 'a stream =
  match u with
  | Nil -> failwith "tl"
  | Cons (_, suite) -> suite ()
```

### Q9
#### Solution

```ocaml
let rec of_list (l : 'a list) : 'a stream =
  match l with
  | [] -> Nil
  | x :: xs -> Cons (x, fun () -> of_list xs)
```

### Q10
#### Solution

```ocaml
let rec iter (f : 'a -> unit) (t : int) (u : 'a stream) : unit =
  if t > 0 then
    match u with
    | Nil -> ()
    | Cons (x, suite) ->
        f x;
        if t > 1 then iter f (t - 1) (suite ())
```

La queue suivant la dernière valeur demandée n’est pas forcée.

### Q11
#### Solution

```ocaml
let rec map (f : 'a -> 'b) (u : 'a stream) : 'b stream =
  match u with
  | Nil -> Nil
  | Cons (x, suite) ->
      Cons (f x, fun () -> map f (suite ()))
```

### Q12
#### Solution

```ocaml
let rec zip (w : 'a stream array) : 'a array stream =
  if Array.exists (function Nil -> true | Cons _ -> false) w then
    Nil
  else
    Cons (Array.map hd w, fun () -> zip (Array.map tl w))
```

Le premier `Nil` rencontré à un rang empêche la production du tableau de ce rang. Pour un tableau de zéro flot, cette définition donne, par convention naturelle, un flot infini de tableaux vides.

### Q13
#### Solution

```ocaml
let rec intertwin (u : 'a stream) (v : 'a stream) : 'a stream =
  match u with
  | Nil -> v
  | Cons (x, suite) ->
      Cons (x, fun () -> intertwin v (suite ()))
```

### Q14
#### Solution

`product_wrong ones ones` appelle récursivement `product_wrong ones ones` pour calculer `part1` avant de rendre son premier `Cons`. Cet appel ne termine pas normalement. Il faut **déplacer les deux liaisons dans la fonction de queue** :

```ocaml
let rec product (u1 : 'a stream) (u2 : 'b stream) : ('a * 'b) stream =
  match u1, u2 with
  | Nil, _ | _, Nil -> Nil
  | Cons (x, sx), Cons (y, sy) ->
      Cons ((x, y), fun () ->
        let part1 = product (sx ()) u2 in
        let part2 = map (fun z -> (x, z)) (sy ()) in
        intertwin part1 part2)
```

Les couples de positions se répartissent sans recouvrement entre la tête $(0,0)$, `part1` (premier indice strictement positif) et `part2` (premier indice nul, second strictement positif). L’entrelacement ne prive aucune branche de ses termes : un élément de rang fini dans une branche ressort à rang fini. Par récurrence sur le premier indice, **tout couple de positions est émis exactement une fois**, y compris pour deux flots infinis productifs.

**1.4. Filtre d’un flot**

### Q15
#### Solution

**Zéro est le code de sortie indiquant le succès** au système qui a lancé le programme. Ce n’est pas un affichage du nombre zéro.

### Q16
#### Solution

**Le problème de l’arrêt est indécidable.** Il n’existe pas d’algorithme qui, pour tout programme et toute entrée, termine et réponde correctement à la question : « L’exécution de ce programme sur cette entrée termine-t-elle ? »

### Q17
#### Solution

**Il n’existe pas de tel filtre total**, même pour des prédicats qui terminent toujours. Supposons-le disponible. Dans le modèle de calcul du sujet, on pourrait écrire :

```ocaml
let termine_normalement x =
  match filter (fun n -> run x n = 0) integers with
  | Nil -> false
  | Cons _ -> true
```

Si `x` termine sans erreur, il existe un budget $n$ strictement supérieur à son temps de calcul : le flot filtré est non vide. Si `x` ne termine pas, aucun budget ne convient et le résultat exigé est `Nil`. Appliqué à du code simulant une machine et terminant normalement si et seulement si elle s’arrête, ce test déciderait l’arrêt, contrairement à Q16. Un filtre qui parcourt la source jusqu’au prochain succès est seulement **partiel** : il peut chercher indéfiniment.

## Partie II — Estimation du cardinal d’un flot de données

### Q18
#### Solution

```ocaml
let rec ffs (h : int) : int =
  if h = 0 then 63
  else if h mod 2 = 1 then 1
  else 1 + ffs (h / 2)
```

Pour $h>0$, le résultat est un plus le nombre de zéros terminaux de l’écriture binaire.

### Q19
#### Solution

Soit $p$ le nombre de valeurs effectivement parcourues. **Le code naïf fourni utilise $\Theta(1+p)$ mots pour la table, contre $\Theta(1)$ mots auxiliaires pour Flajolet-Martin**, hors flot d’entrée et taille des chaînes référencées.

En effet, `Hashtbl.add` ajoute une liaison à chaque passage, même si la clé existe déjà. `Hashtbl.length` compte ces liaisons : le code renvoie donc $p$ converti en flottant, et non, en général, le cardinal distinct. En remplaçant `add` par `replace`, la table utiliserait $\Theta(1+s_p)$ mots pour $s_p$ chaînes distinctes observées et rendrait le bon compte.

Flajolet-Martin ne retient qu’un maximum entre 0 et 63 ; `iter` est récursive terminale et la profondeur de `ffs` est bornée. Pour calculer effectivement $2^r$ en flottant, `2. ** float_of_int !r` évite aussi le débordement possible du décalage entier de la ligne 33.

### Q20
#### Solution

```ocaml
let harmonic_mean (z : float array) : float =
  let n = Array.length z in
  if n = 0 then failwith "harmonic_mean";
  let minimum = ref z.(0) in
  let maximum = ref z.(0) in
  for i = 1 to n - 1 do
    minimum := min !minimum z.(i);
    maximum := max !maximum z.(i)
  done;
  let somme = ref 0. in
  for i = 0 to n - 1 do
    somme := !somme +. !minimum /. z.(i)
  done;
  min !maximum (!minimum *. (float_of_int n /. !somme))
```

Multiplier le numérateur et le dénominateur par le plus petit terme donne la même moyenne et évite de calculer l’inverse d’un flottant très petit. La moyenne est au plus égale au maximum, qui sert de borne en cas d’arrondi.

### Q21
#### Solution

Avec la constante globale `m = 16` du sujet :

```ocaml
let hll_update (r : int array) (x : string) : unit =
  let h = String.hash x in
  let i = h mod m in
  r.(i) <- max r.(i) (ffs (h / m))
```

Seule la classe du reste $i$ reçoit `x`. Le rang est calculé sur le **quotient entier** ; les autres maxima sont conservés. La valeur initiale d’une classe vide est 0.

### Q22
#### Solution

```ocaml
let mean_estimate (r : int array) : float =
  let z = Array.map (fun k -> 2. ** float_of_int k) r in
  alpha16 *. float_of_int m *. harmonic_mean z
```

Avec `alpha16 = 0.6731`, c’est bien l’estimateur demandé :

$$
\boxed{\widehat{s}=\frac{\alpha_{16}\,m^2}{\displaystyle\sum_{i=0}^{m-1}2^{-r_i}}}
$$

### Q23
#### Solution

**Les lectures de la ligne 46 sont en concurrence avec les écritures effectuées par `hll_update` aux lignes 38 et 42** sur `r_u` et `r_v` respectivement. Les deux fils auxiliaires, eux, n’écrivent pas dans le même tableau.

On peut utiliser **un mutex commun**. Chaque auxiliaire le prend pour une mise à jour et le libère aussitôt. Le fil principal le prend pendant toute la construction du tableau local `r` de la ligne 46. Il le libère avant l’estimation, l’affichage et l’attente. On obtient ainsi un instantané cohérent des maxima.

## Partie III — Chiffrement par flot de booléens

### Q24
#### Solution

Posons $A=X(\varphi,\varphi)$ et $\Gamma=\{A\}$. Pour $P=\varphi$ puis $P=\neg\varphi$, construisons le sous-arbre suivant, en projetant respectivement le premier puis le second membre de $A$ :

$$
\Pi_P=
\dfrac{
  \dfrac{\overline{\Gamma\vdash A}^{\rm ax}}{\Gamma\vdash P\lor P}\;(\land e)
  \qquad
  \overline{\Gamma,P\vdash P}^{\rm ax}
  \qquad
  \overline{\Gamma,P\vdash P}^{\rm ax}
}{\Gamma\vdash P}\;(\lor e).
$$

Les deux arbres demandés sont alors :

$$
\dfrac{\Pi_\varphi\qquad\Pi_{\neg\varphi}}{\Gamma\vdash\bot}\;(\neg e)
$$

$$
\dfrac{\overline{\bot\vdash\bot}^{\rm ax}}{\bot\vdash A}\;(\bot e).
$$

### Q25
#### Solution

Posons $E=X(\bot,\psi)$ et $\Gamma=\{E\}$. La projection gauche donne la disjonction à éliminer :

$$
\dfrac{
  \dfrac{\overline{\Gamma\vdash E}^{\rm ax}}{\Gamma\vdash\bot\lor\psi}\;(\land e)
  \qquad
  \dfrac{\overline{\Gamma,\bot\vdash\bot}^{\rm ax}}{\Gamma,\bot\vdash\psi}\;(\bot e)
  \qquad
  \overline{\Gamma,\psi\vdash\psi}^{\rm ax}
}{\Gamma\vdash\psi}\;(\lor e).
$$

Pour la réciproque, avec $\Delta=\{\psi\}$ :

$$
\dfrac{
  \dfrac{\overline{\Delta\vdash\psi}^{\rm ax}}{\Delta\vdash\bot\lor\psi}\;(\lor i)
  \qquad
  \dfrac{
    \dfrac{\overline{\Delta,\bot\vdash\bot}^{\rm ax}}{\Delta\vdash\neg\bot}\;(\neg i)
  }{\Delta\vdash\neg\bot\lor\neg\psi}\;(\lor i)
}{\Delta\vdash E}\;(\land i).
$$

### Q26
#### Solution

Pour toute valeur $x$, les deux disjonctions de $X(x,x)$ imposent simultanément $x$ et sa négation. On obtient donc la valeur $F$.

Dans $X(F,y)$, la première disjonction vaut $y$ et la seconde est vraie. Ainsi :

$$
\boxed{(x\oplus x)\oplus y=y}
$$

Les deux fonctions sont égales sur tout $\mathbb B^2$.

### Q27
#### Solution

```ocaml
let lfsr (g : bool array) (c : int list) : bool stream =
  let m = Array.length g in
  let rec somme s acc = function
    | [] -> acc
    | i :: indices -> somme s (acc <> s.(i)) indices
  in
  let rec produire s =
    Cons (s.(0), fun () ->
      let b = somme s false c in
      let suivant =
        Array.init m (fun i -> if i = m - 1 then b else s.(i + 1))
      in
      produire suivant)
  in
  if m = 0 then
    let rec zeros = Cons (false, fun () -> zeros) in
    zeros
  else
    produire (Array.copy g)
```

Au rang $n$, `s` contient les bits de $b_n$ à $b_{n+m-1}$. L’inégalité de deux booléens réalise leur XOR ; `false` est le neutre, y compris pour une connexion vide.

Si $m=0$, la connexion est nécessairement vide et la récurrence impose directement $b_n=F$ pour tout $n$.

### Q28
#### Solution

```ocaml
let logical_map (phi : formula) (w : bool stream array) : bool stream =
  let rec eval a = function
    | Var j -> a.(j - 1)
    | Not p -> not (eval a p)
    | And (p, q) -> eval a p && eval a q
    | Or (p, q) -> eval a p || eval a q
  in
  map (fun a -> eval a phi) (zip w)
```

`zip w` fournit une valuation à chaque rang. La variable $x_j$ correspond à l’indice OCaml $j-1$.

### Q29
#### Solution

**Oui.** Bob régénère les registres à partir des germes et connexions partagés. Au même rang qu’Alice, il calcule le même bit de masque $p_n$ avec $\psi_0$. Pour le bit reçu $d_n=p_n\oplus c_n$, il obtient, par associativité et Q26 :

$$
\begin{aligned}
p_n\oplus d_n
  &= (p_n\oplus p_n)\oplus c_n \\
  &= c_n .
\end{aligned}
$$

Que le dernier exposant répété `(1)` dans la formule transmise soit lu littéralement ou comme `(k)`, il suffit de reproduire la convention utilisée à l’émission.

## Partie IV — Énumération d’objets combinatoires

**4.1. Flot des mots de Dyck**

### Q30
#### Solution

Prenons pour terminaux $a,b$, pour seul non-terminal et axiome $S$, et pour productions :

$$
\boxed{S\longrightarrow\varepsilon\ \mid\ aSbS}
$$

Le produit de Q14 n’utilise que les têtes de ses sources au rang zéro. Pour atteindre un rang $j>0$, il avance d’un rang dans chaque source pour former les deux branches de sa queue. Atteindre le rang $j-1$ de leur entrelacement requiert au plus $j-1$ avancées dans chacune des branches. Par récurrence sur $j$, le produit n’utilise donc aucun maillon source de rang supérieur à $j$.

La tête de `dyck` est $\varepsilon$. Pour accéder à son maillon de rang $n>0$, on accède au rang $n-1$ du produit de `dyck` par lui-même. Seuls des maillons de rang strictement inférieur à $n$ sont requis, ce qui établit par récurrence que chacun est accessible.

Si $x$ et $y$ sont émis, Q14 garantit que leur couple apparaît dans le produit. Le mot $axby$ est donc émis. Une induction sur l’arbre de dérivation donne $L(G)\subseteq D$.

Réciproquement, à part le mot vide, tout mot émis est de la forme $axby$ avec $x$ et $y$ émis et strictement plus courts. Une récurrence sur la longueur donne $D\subseteq L(G)$.

### Q31
#### Solution

**La grammaire est non ambiguë.** Pour un mot, appelons hauteur d’un préfixe son nombre de $a$ moins son nombre de $b$. Par induction sur la construction, tout mot engendré finit à hauteur zéro et ses préfixes ont des hauteurs positives ou nulles : dans $axby$, la lecture de $x$ s’effectue au-dessus ou au niveau de la hauteur 1, puis le $b$ indiqué ramène à zéro, avant la lecture de $y$.

Ainsi, dans un mot non vide, **le premier retour à zéro fixe l’unique coupure** $a\,x\,b\,y$. Les deux sous-mots sont plus courts, donc ont chacun un unique arbre par récurrence ; $\varepsilon$ a lui aussi un unique arbre. Enfin, $\varepsilon$ n’est émis qu’en tête. Si chacun des sous-mots $x,y$ est émis une seule fois, Q14 émet une seule fois leur couple de positions. Par récurrence sur la longueur, **aucun mot n’est émis deux fois**.

**4.2. Flot des permutations d’un tableau**

### Q32
#### Solution

$A(1)=1$. Pour $k\ge 2$, les $k$ tours effectuent chacun un appel de taille $k-1$, sans affichage supplémentaire. Ainsi $A(k)=kA(k-1)$, d’où :

$$
\boxed{A(k)=k!}
$$

Cette formule vaut pour $k\ge 1$. Pour $k\le 0$, le pseudo-code exécute une boucle vide, donc $A(k)=0$.

### Q33
#### Solution

Raisonnons par récurrence. À $k=1$, l’affichage ne modifie rien. Dans tous les cas, les cases d’indice au moins $k$ ne sont pas touchées. Notons $a_0,\ldots,a_{k-1}$ le préfixe initial.

- **$k$ pair.** Par hypothèse de récurrence, chaque sous-appel, de taille impaire, restitue son préfixe inchangé. Restent les échanges successifs de la dernière case avec les cases $0,1,\ldots,k-1$.

  La case 0 reçoit $a_{k-1}$. Chaque case $i$ de 1 à $k-2$ reçoit $a_{i-1}$. La dernière garde $a_{k-2}$ après l’ultime échange avec elle-même. C’est la rotation à droite annoncée.

- **$k$ impair supérieur à 1.** À chaque tour, le sous-appel fait tourner à droite les $k-1$ premières cases. Sur un préfixe courant $(v_0,\ldots,v_{k-1})$, il place $v_{k-2}$ en tête.

  L’échange des extrémités achève la rotation à droite du préfixe entier et donne $(v_{k-1},v_0,\ldots,v_{k-2})$. Après $k$ telles rotations, le tableau est inchangé.

Ceci établit **$P(k)$ pour tout $k\ge 1$**.

### Q34
#### Solution

Étiquetons les cases initiales et raisonnons par récurrence pour $k\ge 1$. Le cas $k=1$ est immédiat. Pendant chaque sous-appel, la dernière case du préfixe reste fixe et, par récurrence, toutes les permutations des $k-1$ autres étiquettes sont affichées.

D’après le détail des tours de Q33, les étiquettes en dernière position **au début des sous-appels** sont successivement :

- pour $k$ pair : $a_{k-1},a_0,a_1,\ldots,a_{k-2}$ ;
- pour $k$ impair supérieur à 1 : $a_{k-1},a_{k-2},\ldots,a_0$.

Chaque étiquette occupe donc cette position pour exactement un sous-appel. On obtient **toutes les permutations des $k$ cases, exactement une fois chacune**, sans modifier le suffixe. Des cases de valeurs égales peuvent donner des affichages identiques.

Pour $k=0$, la permutation du préfixe vide laisserait le tableau entier inchangé. Le pseudo-code n’effectue aucun affichage dans ce cas.

### Q35
#### Solution

```ocaml
let pivot (k : int) (i : int) (t : 'a array) : unit =
  let j = if k mod 2 = 0 then i else 0 in
  let h = k - 1 in
  let x = t.(j) in
  t.(j) <- t.(h);
  t.(h) <- x
```

### Q36
#### Solution

Une pile de couples `(k,i)`, du niveau intérieur au niveau extérieur, mémorise les boucles en attente du retour de leur sous-appel numéro `i`. À une feuille, on livre l’état du tableau ; sa queue reprend au premier pivot en attente.

```ocaml
let permstream_of_array (t : 'a array) : 'a array stream =
  let rec descendre k pile =
    if k <= 1 then pile
    else descendre (k - 1) ((k, 0) :: pile)
  in
  let rec emettre a pile =
    Cons (Array.copy a, fun () -> reprendre (Array.copy a) pile)
  and reprendre a = function
    | [] -> Nil
    | (k, i) :: reste ->
        pivot k i a;
        if i + 1 < k then
          let pile = descendre (k - 1) ((k, i + 1) :: reste) in
          emettre a pile
        else
          reprendre a reste
  in
  let n = Array.length t in
  if n = 0 then Nil
  else emettre (Array.copy t) (descendre n [])
```

`descendre` suit les premiers sous-appels jusqu’à un affichage. `reprendre` effectue le pivot, **même au dernier tour**, puis descend dans le sous-appel suivant ou remonte d’un niveau. L’ordre est donc celui du pseudo-code.

Le tableau rendu et le tableau de reprise sont des copies distinctes de l’état privé. Une même queue peut être redemandée sans déplacer son point de départ. Pour $n$ cases, l’espace de travail est **$O(n)$** en parcours séquentiel sans conservation des sorties passées ; on ne construit pas les $n!$ permutations à l’avance.

Pour $n=0$, le code reproduit l’absence d’affichage de `Heap(0,t)`. Si l’on veut énumérer aussi l’unique permutation vide, on peut remplacer cette branche par `Cons ([||], fun () -> Nil)`.

## Bilan

Un flot permet de différer la production du terme suivant, pas de décider qu’aucun terme futur ne conviendra. L’estimation de cardinal conserve des maxima au lieu des données ; la logique du XOR permet de retirer un masque connu ; les deux dernières énumérations reposent respectivement sur une décomposition unique des mots et sur la mémorisation des appels de Heap restant à exécuter.
