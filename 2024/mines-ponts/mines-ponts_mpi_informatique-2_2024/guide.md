# Mines-Ponts MPI — Informatique 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c73d4fcf4d24f3d38bed255fa36c42849316c3cb#diff-e6de179ce392d9a9b321d9160bced4dc804d21eda512ac0c8dbb7ce92ccf905d) |

## Présentation du sujet

Le problème part d’une question propre à un langage strict : comment livrer la tête d’une suite alors que le calcul de sa queue n’est pas terminé ? La réponse consiste à stocker dans chaque maillon **une fonction qui produira la queue**, plutôt que la queue elle-même. Les 36 questions exploitent ensuite cette distinction entre une valeur et un calcul.

| Partie | Questions | Travail principal |
|---|---|---|
| Flots de données | Q1 à Q17 | Représentation mémoire, programmation récursive, entrelacement équitable, limite de calculabilité. |
| Estimation du cardinal | Q18 à Q23 | Hachage, invariant de maxima, espace auxiliaire et accès concurrents. Les résultats probabilistes sont admis. |
| Chiffrement par flot de booléens | Q24 à Q29 | Preuves en déduction naturelle, évaluation de formules et génération d’un masque. |
| Énumération d’objets combinatoires | Q30 à Q36 | Grammaire non ambiguë, preuve de l’algorithme de Heap et transformation en producteur de permutations. |

**Organisation des 4 heures.** Un découpage possible est de consacrer 65 minutes à la première partie, 35 à la deuxième, 45 à la troisième et 75 à la dernière, avec 20 minutes pour reprendre une preuve ou relire le code. Q7–Q13, Q18, Q20–Q22 et Q35 sont des occasions d’avancer avec des fonctions courtes. Les difficultés qui méritent un brouillon sont la réduction de Q17 et l’état de reprise à construire en Q36. Les parties II, III et IV sont indépendantes les unes des autres : on peut y utiliser les primitives de la partie I, même si l’on n’a pas terminé leur rédaction.

## Partie I — Flots de données

**1.1. Motivation.** Avant d’écrire une fonction récursive, il faut savoir ce que l’évaluation doit construire *immédiatement*. Une valeur cyclique déjà représentée en mémoire et un calcul qui ne finit jamais sont deux choses différentes.

### Q1
> [!INDICATION]
> Dessiner les deux champs d’un seul constructeur `(::)`. Pour le second exemple, se demander quelle adresse doit contenir le champ de queue une fois la définition établie.

#### Solution

```text
list_finite -> [1 | o] -> [2 | o] -> [3 | o] -> []

list_ones   -> [1 | o] --+
                ^        |
                +--------+
```

Le premier champ de chaque bloc contient un entier. Le deuxième désigne le reste de la liste ; `[]` marque la fin, sans nécessiter un autre bloc à deux champs. Pour `list_ones`, le reste est précisément la liste que l’on définit. Il suffit que le deuxième champ pointe sur le bloc lui-même. La lecture peut durer indéfiniment, mais **le graphe ne contient qu’un bloc**.

La région attendue est le **tas** pour les maillons alloués, par opposition à la pile qui sert aux appels. Le placement éventuel d’une constante en zone de données statiques par un compilateur ne change pas le dessin.

### Q2
> [!INDICATION]
> Écrire le premier appel qui doit rendre un `int list`. Avant qu’il puisse rendre quoi que ce soit, quelle autre valeur de type `int list` doit être disponible ?

#### Solution

*Stack* signifie **pile**. Si `f` désigne la fonction locale, voici le travail en attente durant l’évaluation :

```text
f 0 1
0 :: (f 1 1)
0 :: (1 :: (f 1 2))
0 :: (1 :: (1 :: (f 2 3)))
```

Ces lignes représentent des expressions à évaluer, **pas des préfixes déjà rendus**. OCaml évalue les arguments du constructeur. L’appel `f 1 1` doit donc finir pour que `f 0 1` rende son résultat, et ainsi de suite. Il n’existe aucune branche qui rende immédiatement une liste. À chaque étage, une construction `(::)` attend un retour : la pile des appels en attente finit par déborder.

> [!PIEGE]
> La croissance des nombres de Fibonacci n’est pas l’explication du message. Même si toutes les têtes calculées étaient égales à 1, cette fonction appellerait toujours sa propre queue avant de rendre la tête.

### Q3
> [!INDICATION]
> Séparer le contrôle du programme source de l’initialisation des variables lorsque le programme est lancé.

#### Solution

`ocamlopt` peut vérifier les types et produire du code pour cette fonction : l’appel récursif porte sur deux entiers et la construction demandée a bien le type `int list`. **La compilation réussit.**

L’exécutable doit ensuite donner une valeur à la définition de niveau supérieur `list_fibo`. Il lance donc `f 0 1` aussitôt, même si aucun affichage n’est prévu. **C’est à l’exécution que survient le débordement de pile.**

**1.2. Définition des flots de données.** Le type à employer désormais est :

```ocaml
type 'a stream = Nil | Cons of 'a * (unit -> 'a stream)
```

Dans `fun () -> expression`, créer la fonction n’évalue pas `expression`. L’évaluation a lieu à l’application de cette fonction à `()`.

### Q4
> [!INDICATION]
> Comme pour le flot de Fibonacci du sujet, chercher un état initial et une fonction qui sait produire un maillon à partir de l’état courant.

#### Solution

```ocaml
let integers : int stream =
  let rec depuis n =
    Cons (n, fun () -> depuis (n + 1))
  in
  depuis 0
```

L’état `n` est la tête à fournir. L’appel `depuis 0` rend un maillon sans appeler `depuis 1`. C’est seulement lorsqu’on demande sa queue que `depuis 1` est exécutée.

**Convention sur les entiers.** Pour décrire la suite mathématique, on ignore le débordement des entiers, comme pour Fibonacci dans le sujet. Avec le type machine `int`, le préfixe reste exact jusqu’à `Int.max_int` inclus ; aucune fonction de ce type ne peut rendre ensuite l’entier mathématique suivant.

### Q5
> [!INDICATION]
> Chercher une condition d’intervalle vide qui couvre aussi le cas où les bornes sont données dans l’ordre décroissant.

#### Solution

```ocaml
let rec range (a : int) (b : int) : int stream =
  if a >= b then Nil
  else Cons (a, fun () -> range (a + 1) b)
```

Quand `a < b`, il reste d’abord `a` à fournir, puis exactement l’intervalle qui commence à `a + 1` avec la même borne supérieure. Ainsi `range 3 4` a une seule tête, 3, et sa queue est vide. Le test `a = b` seul serait insuffisant si `a > b` au départ.

### Q6
> [!INDICATION]
> Le problème ne fournit pas de fonction donnant le terme de rang $n$. Comparer le nombre de suites possibles avec le nombre de descriptions finies que l’on peut écrire.

#### Solution

Un programme OCaml est un texte fini ; les textes finis peuvent se ranger par longueur, puis par ordre lexicographique à longueur fixée. Les programmes qui engendrent effectivement une suite infinie ne forment donc **au plus qu’un ensemble dénombrable**.

Il suffit pourtant de deux chaînes pour obtenir davantage de suites. Si l’on prétend les numéroter, on peut construire une suite qui diffère de la suite numéro $n$ en position $n$, en choisissant `"b"` si celle-ci porte `"a"` et `"a"` sinon. Cette suite est absente de la numérotation. **Il n’existe donc pas nécessairement de flot OCaml qui encode la suite prescrite.**

En revanche, si l’on *dispose* d’une fonction totale calculant $\sigma_n$ à partir de $n$, le problème de représentation est résolu : `map sigma integers` convient dans le modèle du sujet. C’est l’existence de cette fonction pour une suite arbitraire qui est fausse.

**1.3. Quelques manipulations de base des flots de données.** Pour chaque primitive, on peut écrire d’abord la réponse à deux questions : « Puis-je décider maintenant entre `Nil` et `Cons` ? » et « Quels calculs dois-je réserver à la fonction de queue ? »

### Q7
> [!INDICATION]
> Faire une analyse des deux constructeurs. Pour l’exception, chercher l’effet de `failwith` sur une chaîne.

#### Solution

```ocaml
let hd (u : 'a stream) : 'a =
  match u with
  | Nil -> failwith "hd"
  | Cons (x, _) -> x
```

Le premier champ existe déjà : aucune fonction de queue n’est appelée. `failwith "hd"` lève exactement `Failure "hd"`.

### Q8
> [!INDICATION]
> Comparer le type du deuxième champ de `Cons` avec le type de retour imposé pour `tl`.

#### Solution

```ocaml
let tl (u : 'a stream) : 'a stream =
  match u with
  | Nil -> failwith "tl"
  | Cons (_, suite) -> suite ()
```

Ici la demande du client porte précisément sur la queue. Il faut donc **appliquer** `suite`, de type `unit -> 'a stream`. Écrire simplement `suite` rendrait un producteur et non le flot demandé.

### Q9
> [!INDICATION]
> Mettre en correspondance les deux constructeurs de la liste et les deux constructeurs du flot. La conversion doit-elle parcourir toute la liste pour rendre son premier maillon ?

#### Solution

```ocaml
let rec of_list (l : 'a list) : 'a stream =
  match l with
  | [] -> Nil
  | x :: xs -> Cons (x, fun () -> of_list xs)
```

Au premier appel, on n’inspecte que le premier constructeur de `l`. Une demande de queue reprendra la conversion sur `xs`. Cela convient même à la liste cyclique de Q1 : chaque demande finie ne déclenche qu’un nombre fini d’étapes.

### Q10
> [!INDICATION]
> Il y a deux causes indépendantes d’arrêt : le budget et la source. Examiner aussi ce qu’il est nécessaire de calculer quand le budget vaut exactement un.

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

Si `t <= 0`, le `if` sans `else` ne fait rien et rend `()`. Sinon, un `Nil` met immédiatement fin au parcours. Devant un `Cons`, l’effet `f x` a lieu **avant** les effets sur les termes suivants. Une fois cet effet réalisé, on demande la queue seulement si le budget permet encore de traiter une valeur. La queue peut alors révéler que le flot est épuisé.

> [!METHODE]
> Un budget de lecture compte les valeurs demandées, pas les appels à `tl`. En particulier, lire une valeur d’un flot non vide ne requiert aucun appel à `tl`. L’appel récursif de cette version est terminal.

### Q11
> [!INDICATION]
> Pour rendre la tête du résultat, de quelles informations a-t-on besoin sur la source ? Même question pour la demande ultérieure de sa queue.

#### Solution

```ocaml
let rec map (f : 'a -> 'b) (u : 'a stream) : 'b stream =
  match u with
  | Nil -> Nil
  | Cons (x, suite) ->
      Cons (f x, fun () -> map f (suite ()))
```

Un flot vide reste vide. Un flot non vide fournit immédiatement `f x` ; la transformation du reste est suspendue. Placer `let reste = map f (suite ())` avant `Cons` ferait perdre cette propriété et empêcherait de traiter un flot infini.

### Q12
> [!INDICATION]
> Voir les sources comme les colonnes d’un tableau. Quel test faut-il faire avant de pouvoir construire une ligne entière sans exception ?

#### Solution

```ocaml
let rec zip (w : 'a stream array) : 'a array stream =
  if Array.exists (function Nil -> true | Cons _ -> false) w then
    Nil
  else
    Cons (Array.map hd w, fun () -> zip (Array.map tl w))
```

Après le test, toutes les têtes existent, donc `Array.map hd w` forme la ligne courante. Pour la ligne suivante, chaque colonne avance d’un maillon. Si l’une d’elles est alors épuisée, le nouvel appel renvoie `Nil` sans tenter de lire sa tête. La longueur du résultat, en présence d’une source finie et d’au moins une source, est celle de la source la plus courte.

Pour `w = [||]`, il n’y a aucune colonne susceptible de manquer : cette convention donne une ligne vide à chaque rang. L’exemple à trois colonnes du sujet ne nécessite pas de cas spécial.

### Q13
> [!INDICATION]
> Désigner par le premier argument le flot qui a la priorité à ce tour. Après avoir fourni une valeur, à quel argument revient la priorité ?

#### Solution

```ocaml
let rec intertwin (u : 'a stream) (v : 'a stream) : 'a stream =
  match u with
  | Nil -> v
  | Cons (x, suite) ->
      Cons (x, fun () -> intertwin v (suite ()))
```

L’inversion des arguments assure l’alternance sans compteur de parité. Dès que le flot prioritaire est vide, on rend l’autre **tel quel** : on ne perd pas sa tête et on n’a pas à recopier sa queue. Si les deux flots sont infinis, aucun ne doit attendre l’épuisement de l’autre.

### Q14
> [!INDICATION]
> Essayer deux sources égales à `ones`. Dans le programme donné, déterminer si le premier `Cons` a déjà été rendu lorsque le calcul de `part1` commence.

> [!INDICATION]
> Représenter les positions des couples par un quadrillage. Séparer la case d’origine, le reste de sa ligne, et les autres lignes. À quel moment faut-il commencer à construire ces deux derniers ensembles ?

#### Solution

Avec `product_wrong ones ones`, la queue du premier `ones` est encore `ones`. L’évaluation du `let part1` relance donc le même appel, avant que l’appel initial puisse rendre un seul couple. La présence de `fun () ->` à la dernière ligne ne retarde que ce qui se trouve **dans** cette fonction.

On conserve le partage du quadrillage proposé dans le sujet, en déplaçant les deux `let` :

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

Si l’un des flots est vide, il n’existe aucun couple. Sinon, le premier couple est disponible sans avancer les sources. Pour vérifier que l’infinité des sources ne fait oublier aucun résultat, fixons un couple de positions $(i,j)$ :

- Si $i=0$, le couple est en tête pour $j=0$, ou à une position finie de `part2` pour $j>0$.
- Si $i>0$, le couple correspond à la position $(i-1,j)$ du produit servant de `part1`. Par récurrence sur $i$, il y est atteint en temps fini.
- L’entrelacement de Q13 rend chaque terme de position finie de chacune des branches après un nombre fini de demandes. Les trois provenances sont disjointes.

On énumère donc chaque **couple de positions** exactement une fois. Si les valeurs des sources se répètent, cela ne signifie pas que les couples de *valeurs* sont distincts.

> [!PIEGE]
> Différer le calcul ne suffit pas si l’on remplace l’entrelacement par une concaténation. Une première branche infinie empêcherait alors d’atteindre la seconde.

**1.4. Filtre d’un flot.** Ici la difficulté change : il ne s’agit plus de mieux placer un appel récursif, mais de déterminer si la spécification admet un programme qui répond dans tous les cas.

### Q15
> [!INDICATION]
> Distinguer une valeur visible sur la sortie standard d’une information remise au processus qui a lancé le programme.

#### Solution

Dans `return 0` à la fin de `main`, comme dans `exit 0`, **0 signifie que le programme signale une terminaison réussie**. Le processus appelant peut examiner ce code de sortie ; aucune écriture du caractère `0` à l’écran n’est impliquée.

### Q16
> [!INDICATION]
> Préciser le quantificateur sur les programmes étudiés et les deux obligations qui définissent un décideur : donner la bonne réponse et la donner dans quel délai ?

#### Solution

Il n’existe pas de décideur du problème de l’arrêt : **aucun algorithme ne termine sur tous les couples (programme, entrée) en répondant correctement si le programme s’arrête sur l’entrée donnée**. On peut aussi fixer l’entrée dans le texte du programme à tester, ce qui ramène à une question sur des programmes fermés.

Simuler est bien un moyen de constater un arrêt lorsqu’il se produit. Ce n’est pas un moyen de répondre « ne s’arrêtera pas » pour tous les autres cas.

### Q17
> [!INDICATION]
> Une longue suite d’échecs du prédicat ne dit pas si le terme suivant réussira. Que devrait certifier une réponse `Nil` sur une source infinie ?

> [!INDICATION]
> Associer à chaque rang une simulation limitée dans le temps. Chercher quelle information donnerait le seul constructeur extérieur du flot filtré.

#### Solution

Supposons que `filter` termine toujours pour un prédicat total et un flot dont chaque maillon est accessible. Pour un code `x`, examinons le prédicat `fun n -> run x n = 0`. **Chaque test termine**, grâce au chronomètre de l’énoncé. Dans le modèle usuel où les budgets entiers parcourent tous les naturels, la fonction suivante serait alors totale :

```ocaml
let termine_normalement x =
  match filter (fun n -> run x n = 0) integers with
  | Nil -> false
  | Cons _ -> true
```

Si l’exécution de `x` réussit en $N$ étapes, le budget $N+1$ est retenu, donc la réponse est `true`. Si l’exécution est infinie, tous les tests échouent et le filtre est tenu de rendre `Nil`, donc la réponse est `false`. Il suffit de considérer les programmes simulant une machine sans erreur et terminant normalement à son arrêt : on obtiendrait pour ces machines le décideur interdit par Q16. **Le filtre demandé n’existe pas en toute généralité.**

Le même argument peut se formuler sans un compteur machine supposé illimité : on produit, à raison d’un pas de simulation par maillon, un booléen disant si la configuration est arrêtée, en conservant une configuration arrêtée une fois atteinte. Filtrer sur les booléens vrais donnerait le même test impossible.

> [!METHODE]
> Pour une réduction, préciser les deux issues observables. Ici, on ne compte pas les termes du résultat, on n’en demande même pas la queue : distinguer `Cons` de `Nil` suffirait déjà à décider l’arrêt.

> [!PIEGE]
> Un programme qui saute les termes refusés et recommence peut être utile, mais sur `filter is_negative ones` il cherche indéfiniment au lieu de rendre `Nil`. L’échec de ce programme seul ne prouverait pas l’impossibilité ; c’est le rôle de la réduction.

## Partie II — Estimation du cardinal d’un flot de données

Le cardinal demandé est le nombre de **valeurs distinctes**, pas le nombre de termes lus. Ici, les hachés sont modélisés sur 62 bits. L’analyse probabiliste est admise : le travail consiste à traduire les formules et à déterminer ce que chaque programme garde en mémoire.

### Q18
> [!INDICATION]
> Lire les exemples en partant du bit de droite. Quelle opération permet d’enlever un zéro terminal, et quel cas n’a aucun bit à trouver ?

#### Solution

Un entier impair a son premier bit activé en position 1. Pour un entier pair non nul, la division entière par 2 enlève le zéro terminal, ce qui réduit d’une unité la position cherchée. On traite zéro par la convention du sujet.

```ocaml
let rec ffs (h : int) : int =
  if h = 0 then 63
  else if h mod 2 = 1 then 1
  else 1 + ffs (h / 2)
```

Par exemple, 8 donne successivement 4, 2 puis 1 : trois zéros ont été supprimés, le résultat est donc 4. Sur des hachés de 62 bits, le nombre d’appels est borné par une constante.

### Q19
> [!INDICATION]
> Tester mentalement le code naïf sur une source qui répète une seule chaîne. Relire dans l’annexe ce que compte `Hashtbl.length`, et non ce que l’on aimerait qu’il compte.

#### Solution

Notons $p$ le nombre de valeurs réellement visitées et $s_p$ le nombre de valeurs distinctes parmi elles. Sauf épuisement de la source, $p=t$ pour un budget positif. Dans la version naïve, **l’opération choisie est `add`** : même la deuxième occurrence d’une même clé crée une nouvelle liaison. Le tableau de hachage conserve donc $p$ liaisons, et la fonction renvoie $p$ en flottant. Pour une même chaîne répétée mille fois, ce serait mille et non un.

| Calcul | Ce qui reste en mémoire au cours du parcours | Espace auxiliaire en mots |
|---|---|---|
| Naïf tel qu’imprimé | Une liaison par occurrence lue | $\Theta(1+p)$ pour la table |
| Naïf avec `Hashtbl.replace htb x ()` | Une liaison par clé distincte | $\Theta(1+s_p)$ pour la table |
| Flajolet-Martin | Le plus grand rang rencontré | $\Theta(1)$ |

On ne compte ici ni la représentation initiale du flot ni la taille variable des contenus des chaînes. La table garde aussi les chaînes référencées en vie. Dans Flajolet-Martin, une fois le maximum mis à jour, la chaîne n’a plus à être retenue ; `iter` ne construit pas de pile qui croîtrait avec $p$.

> [!PIEGE]
> Le commentaire de la ligne 33 ne change pas le type de `1 lsl !r` : le décalage est fait en entier **avant** la conversion en flottant. Aux plus grands rangs, `2. ** float_of_int !r` est une façon de calculer la puissance sans ce débordement.

### Q20
> [!INDICATION]
> Le dénominateur de la moyenne harmonique est une somme. Déterminer quelle contribution un seul élément doit ajouter à l’accumulateur.

#### Solution

Pour $n>0$ valeurs strictement positives, la moyenne harmonique est $n$ divisé par la somme des inverses. Pour éviter qu’un inverse déborde, on multiplie le numérateur et le dénominateur par le plus petit terme. Chaque quotient ajouté est alors au plus égal à 1.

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

Après le traitement de $j$ cases, `somme` contient la somme des $j$ quotients calculés. Le terme minimal contribue exactement 1, donc la somme complète est strictement positive. Comme la moyenne est au plus égale au plus grand terme, le dernier `min` évite qu’un arrondi fasse dépasser cette borne. Le cas vide ne définit pas une moyenne. Dans l’application suivante, le tableau aura 16 cases.

### Q21
> [!INDICATION]
> Faire une division euclidienne du haché par `m`. Identifier la donnée qui choisit le registre puis celle sur laquelle porte la mesure à inscrire dans ce registre.

#### Solution

Si $h=qm+i$ avec $0\le i<m$, le reste $i$ choisit la classe. Le sujet demande de mesurer le rang du premier bit activé de $q$. À l’insertion d’une chaîne, seule cette classe peut voir son maximum augmenter :

```ocaml
let hll_update (r : int array) (x : string) : unit =
  let h = String.hash x in
  let i = h mod m in
  r.(i) <- max r.(i) (ffs (h / m))
```

`m` est la constante globale 16. Les registres sont initialisés à 0, valeur inférieure à tout rang observé. Si la chaîne a déjà été vue, rejouer exactement la même mise à jour ne change pas le maximum : il n’est donc pas nécessaire de garder une table des chaînes présentes.

> [!PIEGE]
> Avec 16 classes, les quatre bits de poids faible servent déjà au choix de la classe. Appliquer `ffs` à `h` plutôt qu’à `h / m` réutiliserait ces bits et ne respecterait pas la postcondition.

### Q22
> [!INDICATION]
> Relire la quantité estimée par un registre : est-ce le cardinal total ou celui d’une classe ? Distinguer aussi une puissance de deux d’un rang de bit.

#### Solution

On forme d’abord les estimations de classe $z_i=2^{r_i}$. La formule admise applique **la moyenne harmonique à ces estimations**, non aux rangs. Restent les deux facteurs `m` et `alpha16` :

```ocaml
let mean_estimate (r : int array) : float =
  let z = Array.map (fun k -> 2. ** float_of_int k) r in
  alpha16 *. float_of_int m *. harmonic_mean z
```

Pour vérifier les facteurs, on peut développer la moyenne :

$$
\begin{aligned}
\widehat{s}
  &= \alpha_{16}\,m\,\operatorname{Harm}(2^{r_0},\ldots,2^{r_{m-1}})\\
  &= \frac{\alpha_{16}\,m^2}{\displaystyle\sum_{i=0}^{m-1}2^{-r_i}} .
\end{aligned}
$$

Ici $m=16$ et $\alpha_{16}=0{,}6731$. Le résultat est une **estimation**, pas un compte exact à arrondir ou à corriger dans cette question.

### Q23
> [!INDICATION]
> Pour chacun des deux tableaux, identifier qui écrit et qui lit. Si les lectures individuelles étaient atomiques, l’ensemble des 16 lectures de paires formerait-il automatiquement un instantané ?

#### Solution

`r_u` a un écrivain, le fil de la ligne 39 exécutant la mise à jour de la ligne 38, et un lecteur, le fil principal à la ligne 46. Il en est de même pour `r_v`, avec les lignes 43 et 42. **Les conflits sont lecture-écriture entre le principal et chaque auxiliaire** ; les auxiliaires ne modifient pas les mêmes registres entre eux.

Un protocole correct consiste à créer un seul `Mutex` partagé :

1. À chaque appel de mise à jour, prendre le verrou, exécuter `hll_update` sur le tableau concerné, puis libérer le verrou.
2. Dans le fil principal, prendre le même verrou pour toute la construction du tableau neuf par `Array.init`, puis le libérer. Les tableaux sources ne changent pas pendant cette copie avec maximum.
3. Calculer `mean_estimate r`, afficher et attendre **hors** de la section critique : `r` est désormais local.

Le maximum case par case est justifié parce que le maximum sur l’union de deux ensembles est le maximum de leurs maxima, avec ici 0 pour une classe vide. La synchronisation porte sur l’acquisition des données à réunir.

> [!PIEGE]
> Verrouiller autour de tout `iter` empêcherait le fil principal d’obtenir le verrou pendant un parcours potentiellement très long. À l’opposé, verrouiller seulement `print_float` ne protégerait aucune des lectures en conflit.

## Partie III — Chiffrement par flot de booléens

Il y a deux niveaux de raisonnement. En Q24–Q25, il faut produire des **preuves syntaxiques** avec les règles de l’annexe. Ensuite, on travaille sur les **valeurs** booléennes, et l’opération définie par la formule est le XOR.

### Q24
> [!INDICATION]
> Développer $X$ et repérer une disjonction dont les deux branches portent la même formule. Consulter les trois prémisses de la règle d’élimination de la disjonction.

> [!INDICATION]
> Pour obtenir une contradiction, chercher séparément les deux prémisses d’une élimination de la négation. Pour la réciproque, examiner la règle qui accepte l’hypothèse disponible à elle seule.

#### Solution

Écrivons $A=(\varphi\lor\varphi)\land(\neg\varphi\lor\neg\varphi)$ et $\Gamma=\{A\}$. Pour aller de la conjonction à une contradiction, il faut tirer de $\Gamma$ aussi bien $\varphi$ que $\neg\varphi$. On peut dessiner une seule fois le patron d’arbre commun.

Pour $P$ égal à $\varphi$ ou à $\neg\varphi$, la projection appropriée de la conjonction donne $P\lor P$. Dans chaque branche du raisonnement par cas, $P$ est alors une hypothèse, donc un axiome conclut :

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

En utilisant la projection gauche dans $\Pi_\varphi$ et la droite dans $\Pi_{\neg\varphi}$, on achève le premier arbre :

$$
\dfrac{\Pi_\varphi\qquad\Pi_{\neg\varphi}}{\Gamma\vdash\bot}\;(\neg e).
$$

Pour le deuxième sens, on dispose de l’antilogie comme hypothèse. Son élimination autorise toute conclusion, y compris $A$ :

$$
\dfrac{\overline{\bot\vdash\bot}^{\rm ax}}{\bot\vdash A}\;(\bot e).
$$

> [!PIEGE]
> Il n’existe pas dans l’annexe de règle permettant de projeter directement une disjonction sur son terme gauche. Même lorsque les termes coïncident, on justifie le passage par les deux branches de $(\lor e)$.

### Q25
> [!INDICATION]
> Dans un sens, choisir une projection de la conjonction puis faire une preuve par cas. Dans l’autre, regarder le connecteur le plus extérieur de la conclusion à construire.

> [!INDICATION]
> Pour introduire une négation, ajouter temporairement l’hypothèse à nier. Quelle hypothèse donnerait immédiatement la contradiction nécessaire ici ?

#### Solution

Posons $E=(\bot\lor\psi)\land(\neg\bot\lor\neg\psi)$ et $\Gamma=\{E\}$. La première projection suffit. Si son membre gauche $\bot$ est réalisé, on obtient $\psi$ par élimination de $\bot$ ; si son membre droit $\psi$ est réalisé, il n’y a rien à ajouter :

$$
\dfrac{
  \dfrac{\overline{\Gamma\vdash E}^{\rm ax}}{\Gamma\vdash\bot\lor\psi}\;(\land e)
  \qquad
  \dfrac{\overline{\Gamma,\bot\vdash\bot}^{\rm ax}}{\Gamma,\bot\vdash\psi}\;(\bot e)
  \qquad
  \overline{\Gamma,\psi\vdash\psi}^{\rm ax}
}{\Gamma\vdash\psi}\;(\lor e).
$$

Dans l’autre sens, prenons $\Delta=\{\psi\}$. Pour prouver une conjonction, on établit les deux membres dans ce même contexte. Pour le premier, introduire la disjonction par la droite suffit. Pour le second, on sait prouver $\neg\bot$ : supposer $\bot$ donne immédiatement $\bot$. L’arbre entier est :

$$
\dfrac{
  \dfrac{\overline{\Delta\vdash\psi}^{\rm ax}}{\Delta\vdash\bot\lor\psi}\;(\lor i)
  \qquad
  \dfrac{
    \dfrac{\overline{\Delta,\bot\vdash\bot}^{\rm ax}}{\Delta\vdash\neg\bot}\;(\neg i)
  }{\Delta\vdash\neg\bot\lor\neg\psi}\;(\lor i)
}{\Delta\vdash E}\;(\land i).
$$

> [!METHODE]
> Construire un arbre à partir de sa racine quand la conclusion impose une introduction ; partir des hypothèses quand leur connecteur fournit une élimination utile. Ici, les deux sens d’une même équivalence appellent des stratégies différentes.

### Q26
> [!INDICATION]
> Interpréter les deux séquents admis dans une même valuation. On peut aussi séparer le calcul en une opération intérieure et une opération extérieure.

#### Solution

Les deux séquents admis assurent, par correction des règles, que les deux formules ont la même valeur dans toute valuation : la vérité de chacune entraîne celle de l’autre.

On peut le vérifier sans arbre supplémentaire. Dans $X(x,x)$, la première disjonction impose $x$ et la seconde impose sa négation. Les deux exigences sont incompatibles, donc $x\oplus x=F$.

Dans $X(F,y)$, la première disjonction a la valeur de $y$ et la seconde est vraie. D’où l’identité **pour tous les couples** :

$$
\boxed{(x\oplus x)\oplus y=y}
$$

### Q27
> [!INDICATION]
> Décrire le contenu d’un tableau de longueur $m$ à l’instant où la tête $b_n$ doit être émise. Quelles anciennes valeurs interviennent encore dans le calcul du nouveau bit ?

> [!INDICATION]
> Chercher une opération OCaml sur deux booléens qui est vraie exactement lorsqu’un seul des deux est vrai. Choisir une valeur initiale qui convient aussi à la connexion vide.

#### Solution

L’invariant est le suivant : en entrant dans `produire s` au rang $n$, la case $i$ porte $b_{n+i}$. On émet donc `s.(0)`. Pour préparer la suite, on calcule le XOR des cases de la connexion **sur l’ancien état**, puis on décale et on insère ce bit en dernière case.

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

Sur des booléens, `<>` réalise le XOR. La somme commence à `false`, qui est aussi le résultat pour `c = []`. Le premier tableau vérifie l’invariant par définition du germe ; le tableau `suivant` contient alors les bits de $b_{n+1}$ à $b_{n+m}$, ce qui prouve la conservation de l’invariant.

Pour un germe vide, la connexion est vide. La récurrence impose alors $b_n=F$ à tout rang, ce que fournit `zeros`.

Les tableaux successifs ne sont pas modifiés après leur création. Demander deux fois la queue d’un même maillon repart ainsi du même état. Un seul tableau mutable partagé par toutes les queues ne donnerait pas cette garantie sans précaution supplémentaire.

### Q28
> [!INDICATION]
> Séparer deux tâches : réunir les valeurs des variables à un instant donné, puis évaluer un arbre de formule dans cette valuation.

#### Solution

La première tâche est exactement `zip w` : sa tête au rang $n$ est le tableau des bits des différents registres au même rang. Pour la seconde, le type `formula` suggère une récursion structurelle :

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

`Var 1` doit lire la première case, donc `a.(0)`. Les trois autres branches suivent la sémantique des connecteurs. `map` change la nature de la tête, qui passe d’un tableau de booléens à un booléen, sans changer le rang temporel.

### Q29
> [!INDICATION]
> Distinguer le bit reçu de ce que Bob peut calculer sans lire le canal. Chercher comment faire apparaître deux occurrences du même bit dans une somme XOR.

#### Solution

Les germes, les connexions et la formule sont connus de Bob. Les récurrences étant déterministes, il peut reconstruire **le même masque, rang par rang**, en partant du même rang initial. Notons $p_n$ son bit de masque et $d_n$ le bit transmis. Alice a calculé $d_n=p_n\oplus c_n$. Bob combine de nouveau avec $p_n$ :

$$
\begin{aligned}
p_n\oplus d_n
  &=p_n\oplus(p_n\oplus c_n)\\
  &=(p_n\oplus p_n)\oplus c_n\\
  &=c_n .
\end{aligned}
$$

La deuxième ligne utilise l’associativité ; la dernière, Q26. **Bob récupère toujours le flot initial**, en reproduisant exactement la combinaison et l’alignement d’Alice. L’exposant `(1)` répété au dernier argument dans le texte ne modifie pas le principe : en lecture littérale, il reprendrait lui aussi la valeur du premier registre à cet endroit.

> [!PIEGE]
> On vient de montrer la possibilité de déchiffrer pour le destinataire. L’identité algébrique ne démontre aucune propriété de confidentialité du masque.

## Partie IV — Énumération d’objets combinatoires

**4.1. Flot des mots de Dyck.** La difficulté n’est pas seulement de fournir une règle de construction : pour l’énumération sans répétition, il faudra aussi pouvoir *inverser* cette règle de manière unique.

### Q30
> [!INDICATION]
> Traduire les deux provenances possibles d’une tête du flot en productions. Pour l’égalité des langages, distinguer « tout mot dérivable apparaît » de « tout mot émis est dérivable ».

#### Solution

La première valeur est la chaîne vide. Les suivantes sont produites par `f`, qui encadre le premier mot par `a` et `b` puis lui accole le second. La grammaire a donc pour seul non-terminal et axiome $S$, pour alphabet terminal $\{a,b\}$ et pour règles :

$$
\boxed{S\longrightarrow\varepsilon\ \mid\ aSbS}
$$

Le rang 0 de `dyck` est immédiatement disponible. Pour ses rangs suivants, on borne par récurrence les rangs des maillons que le produit de Q14 demande à ses sources. Sa tête ne demande que les têtes. Pour son rang $j>0$, former les deux branches de sa queue avance d’un rang dans chaque source. Ensuite, obtenir le rang $j-1$ de l’entrelacement demande au plus $j-1$ avancées dans chaque branche. La borne par récurrence sur la branche récursive, et le fait que `map` avance d’un seul maillon à la fois dans l’autre, donnent un rang maximal de $j$ dans les sources.

Ainsi, pour le rang $n>0$ de `dyck`, on utilise le rang $n-1$ du produit, qui ne requiert que des rangs antérieurs de `dyck`. Par récurrence, chaque maillon est donc accessible.

Vérifions ensuite les deux inclusions :

- De la grammaire au flot, on raisonne sur l’arbre. Le cas $\varepsilon$ est la tête du flot. Si les mots des deux sous-arbres sont émis, le produit équitable de Q14 finit par donner leur couple et `map f` émet le mot de la racine.
- Du flot à la grammaire, on raisonne sur la longueur. Un mot non vide émis provient de la fonction `f` et s’écrit $axby$ avec $x,y$ émis et strictement plus courts. Ils sont dérivables par récurrence ; une production de plus donne le mot entier.

### Q31
> [!INDICATION]
> Lire `a` comme une parenthèse ouvrante et `b` comme une parenthèse fermante. Chercher comment identifier, dans le mot terminé, le `b` introduit à la racine de l’arbre.

> [!INDICATION]
> Une coupure unique donne deux mots plus courts. Pour passer des arbres aux émissions du flot, rappeler ce que Q14 garantit sur les couples de positions.

#### Solution

La propriété cherchée est la **non-ambiguïté** : à chaque mot du langage correspond un unique arbre de dérivation. Pour la prouver, comptons, sur chaque préfixe lu, les `a` moins les `b`. Cette hauteur est initialement nulle. Par induction sur la construction des mots, elle ne devient jamais négative et elle vaut zéro à la fin. En effet, dans $axby$, le premier `a` monte à 1 ; pendant $x$ on ne descend pas en dessous de 1 et on finit à 1 ; le `b` ramène à 0 ; enfin $y$ vérifie la même propriété à partir de 0.

Il s’ensuit que le `b` de la production extérieure est **la lettre du premier retour à hauteur zéro**. Par exemple, dans `aabbab`, le premier retour a lieu après `aabb`, pas à la toute fin : la coupure extérieure donne `x = "ab"` et `y = "ab"`. En général, il n’existe qu’une telle coupure. Les arbres des deux sous-mots sont uniques par récurrence sur la longueur, et l’arbre du mot vide l’est directement.

Pour le flot, on raisonne également par longueur. La chaîne vide apparaît à la première position seulement, car `f` ajoute deux lettres. Pour un mot non vide, le couple de sous-mots est imposé. Chacun apparaît une fois par récurrence, et le couple de leurs positions n’est pris qu’une fois par `product`. **Il n’y a donc pas de doublon.**

> [!METHODE]
> La non-ambiguïté concerne l’arbre, pas l’ordre dans lequel on développe ses nœuds. Développer d’abord le sous-arbre gauche ou d’abord le droit ne fait pas deux arbres différents.

**4.2. Flot des permutations d’un tableau.** Pour Heap, distinguer trois objets : le nombre de feuilles, la transformation *finale* du tableau après un appel entier et les états *intermédiaires* affichés aux feuilles. Les trois questions suivantes les étudient dans cet ordre.

### Q32
> [!INDICATION]
> Dessiner l’arbre des appels pour une petite valeur de $k$. Quels nœuds exécutent réellement l’instruction « afficher » ?

#### Solution

Il y a un affichage uniquement au cas de base : $A(1)=1$. Pour $k\ge 2$, la boucle va de 0 à $k-1$ **inclus**, donc crée $k$ sous-appels de taille $k-1$. Aucun pivot n’affiche. On obtient :

$$
A(k)=kA(k-1).
$$

L’itération de cette récurrence donne **$A(k)=k!$ pour $k\ge1$**. Par exemple, `Heap(3,t)` fait trois appels de taille 2, qui affichent deux fois chacun. Pour $k\le 0$, la boucle est vide, donc le nombre d’affichages est nul.

### Q33
> [!INDICATION]
> Supposer connu l’effet final de l’appel de taille $k-1$. Étudier un tour comme la composition de cet effet et de l’échange écrit après le sous-appel.

> [!INDICATION]
> Pour $k$ pair, suivre ce qui transite par la dernière case. Pour $k$ impair, comparer un préfixe entier avant et après un seul tour.

#### Solution

La récurrence porte sur $k$. À $k=1$, on affiche mais on ne modifie rien. Supposons le résultat établi à $k-1$. Les opérations ne touchent que les $k$ premières cases ; le suffixe sera donc le même à la sortie.

**Taille paire.** Chaque sous-appel a une taille impaire ; il peut afficher plusieurs tableaux, mais rend le préfixe tel qu’il l’a trouvé. Pour l’état final, il ne reste donc à suivre que les pivots. Si le préfixe initial est $(a_0,\ldots,a_{k-1})$ :

- l’échange d’indice 0 place $a_{k-1}$ en case 0 et laisse $a_0$ dans la dernière case ;
- pour $1\le i\le k-2$, le pivot place en case $i$ l’ancienne valeur $a_{i-1}$ venue de la dernière case, et y envoie $a_i$ ;
- pour $i=k-1$, la dernière case, qui porte désormais $a_{k-2}$, est échangée avec elle-même.

On a bien obtenu $(a_{k-1},a_0,\ldots,a_{k-2})$, une rotation à droite.

**Taille impaire supérieure à 1.** Regardons cette fois un seul tour sur un préfixe courant $(v_0,\ldots,v_{k-1})$. Le sous-appel, de taille paire, produit la rotation des $k-1$ premières cases. Juste avant le pivot, le préfixe est :

$$
(v_{k-2},v_0,\ldots,v_{k-3},v_{k-1}).
$$

Le pivot échange les deux extrémités. On obtient $(v_{k-1},v_0,\ldots,v_{k-2})$ : **un seul tour** a donc réalisé une rotation à droite sur $k$ cases. Les $k$ tours en réalisent $k$, ce qui ramène chaque case à sa place. La récurrence est établie.

> [!PIEGE]
> Il existe plusieurs versions de l’algorithme de Heap. Ici le pivot est effectué **après chaque sous-appel, y compris le dernier**. Changer cette convention peut changer l’état final utilisé dans la preuve.

### Q34
> [!INDICATION]
> Pendant un sous-appel, isoler la case qui ne participe pas aux permutations. Examiner ensuite ses valeurs aux débuts de deux sous-appels consécutifs, à l’aide de Q33.

#### Solution

Pour traiter aussi les tableaux contenant des doublons, imaginons que chaque case initiale porte une étiquette différente. Montrons par récurrence que toutes les permutations des étiquettes des $k$ premières cases sont affichées. C’est vrai pour $k=1$.

À taille $k>1$, chaque sous-appel fixe l’étiquette de la case $k-1$. Par récurrence, il affiche toutes les permutations des $k-1$ autres étiquettes. Il reste donc une question précise : **les $k$ sous-appels fixent-ils les $k$ étiquettes différentes ?**

- Si $k$ est pair, les sous-appels sont d’effet final nul et l’échange qui suit le sous-appel $i$ amène la valeur initiale de la case $i$ en dernière position, pour $i<k-1$. Les valeurs fixées sont donc $a_{k-1}$ d’abord, puis $a_0,\ldots,a_{k-2}$.
- Si $k$ est impair, chaque tour complet est une rotation à droite, d’après Q33. Les dernières valeurs en début de tour sont donc $a_{k-1},a_{k-2},\ldots,a_0$.

La réponse est oui dans les deux cas. Chaque permutation a une unique dernière étiquette : elle appartient au groupe d’affichages d’un seul sous-appel, où elle apparaît par récurrence. Cela donne exactement toutes les permutations de positions et le suffixe reste inchangé. En oubliant les étiquettes, deux sorties peuvent coïncider si les valeurs initiales ne sont pas distinctes.

La propriété s’applique à $k\ge 1$. Pour $k=0$, l’unique permutation du préfixe vide laisserait le tableau inchangé. Or, comme en Q32, le pseudo-code n’affiche aucun tableau à cette taille.

> [!METHODE]
> Compter $k!$ affichages n’aurait pas suffi : un algorithme pourrait afficher $k!$ fois le même tableau. La partition par dernière étiquette donne ici l’argument d’exhaustivité manquant.

### Q35
> [!INDICATION]
> Une des deux adresses échangées ne dépend pas de la parité. Déterminer l’autre avant de modifier le tableau.

#### Solution

```ocaml
let pivot (k : int) (i : int) (t : 'a array) : unit =
  let j = if k mod 2 = 0 then i else 0 in
  let h = k - 1 in
  let x = t.(j) in
  t.(j) <- t.(h);
  t.(h) <- x
```

L’indice `h` est toujours celui de la dernière case du préfixe, et non nécessairement de la dernière case du tableau entier. La variable `x` sauvegarde la valeur avant son écrasement. Si `j = h`, ces instructions laissent la case inchangée, comme le demande le pseudo-code.

### Q36
> [!INDICATION]
> À chaque affichage, le programme récursif pourrait s’arrêter en notant, pour chaque boucle englobante, le tour dont le sous-appel est en cours. Quelles données suffisent pour décrire un étage de cette pile ?

> [!INDICATION]
> Juste après une feuille, identifier la prochaine instruction à exécuter. Si une boucle se termine, son appelant est lui-même en attente ; sinon, il faut rejoindre la première feuille du sous-appel suivant.

> [!INDICATION]
> Une case de flot fournit un tableau et une fonction. Vérifier ce qui se passerait si le lecteur modifiait le tableau rendu, ou appelait deux fois la même fonction de queue.

#### Solution

On remplace la pile implicite des appels par une liste de couples `(k,i)`. Un tel couple signifie : « le sous-appel `Heap(k-1,...)` du tour `i` de `Heap(k,...)` est engagé ; **à son retour il faudra faire `pivot k i`** ». Le sommet de pile est le niveau le plus intérieur.

Trois opérations suffisent :

1. `descendre` suit les sous-appels du premier tour jusqu’à une feuille, en empilant les niveaux traversés. Cette descente ne comporte aucun pivot.
2. `emettre` correspond à la ligne d’affichage. Elle rend le tableau courant et suspend la reprise.
3. `reprendre` simule le retour d’un sous-appel. Elle applique le pivot en attente. S’il reste un tour, elle enregistre son indice et descend jusqu’à sa première feuille. Sinon, elle revient à l’appelant en dépilant.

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

**Vérification de l’ordre.** Pour trois étiquettes `a`, `b`, `c`, la première feuille correspond à la pile `[(2,0); (3,0)]` et émet `abc`. Le pivot `(2,0)` conduit à `bac`. Après sa feuille, on exécute le dernier pivot du niveau 2, puis le pivot du niveau 3 : la nouvelle descente commence par `cab`. La suite complète est `abc`, `bac`, `cab`, `acb`, `bca`, `cba`. Plus généralement, les cadres décrivent exactement les instructions restant à exécuter à une feuille du pseudo-code ; ils assurent donc l’ordre demandé à chaque reprise.

**Propriété des tableaux.** L’état `a` capturé par `emettre` reste privé. La tête est une copie, et l’application de la fonction de queue repart, elle aussi, d’une copie. Modifier une case du tableau renvoyé ne change donc pas l’ordre des futures permutations ; répéter une demande de queue reproduit la même énumération.

**Coût.** Pour $n$ cases, la pile comporte au plus $n-1$ cadres si $n\ge1$. La transition parcourt au plus $O(n)$ cadres et copie un tableau de taille $n$. En lecture séquentielle, l’espace de travail est **linéaire en $n$**, en plus des sorties que le lecteur choisit de conserver. Le nombre total de tableaux produits est factoriel, mais ils ne sont jamais tous préconstruits.

Pour le tableau vide, `Heap(0,t)` n’affiche rien et le code rend `Nil`. Si l’on veut énumérer l’unique permutation de zéro case, on peut remplacer cette branche par `Cons ([||], fun () -> Nil)`.

## Bilan

- **Valeur ou calcul ?** Dans `Cons (x, suite)`, `x` est disponible et `suite` est une fonction. Ce seul test de type permet de retrouver `tl`, `map`, `zip` et l’emplacement des appels dans `product`.
- **Production ou décision ?** Produire un témoin lorsqu’il existe ne revient pas à décider son inexistence. C’est la distinction à réutiliser dans les raisonnements sur les flots infinis et l’arrêt.
- **Que résume l’état ?** En HyperLogLog, un registre résume une classe de hachés et se combine par maximum. Dans un LFSR, un tableau résume une fenêtre ordonnée de bits ; le nouveau bit se calcule avant de perdre l’ancien état.
- **Pourquoi l’énumération est-elle correcte ?** Pour les mots, chercher une décomposition inverse unique. Pour les permutations, séparer les affichages selon la dernière case. Pour passer ensuite de l’algorithme récursif au flot, noter ce que chaque appel devra faire *à son retour*, et ne conserver que cette information.
