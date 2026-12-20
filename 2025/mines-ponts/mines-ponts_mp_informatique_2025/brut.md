# Mines-Ponts MP — Informatique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3ccf7b0280f31c3efec4f37ddac31c03ec503691#diff-21fa3575f9a7d102e42d287f9cef920e126152097ab3b5100938c0e7a8a234d5) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9cd07965b0ba75fb59b3d0e17ed95a85b35c132#diff-21fa3575f9a7d102e42d287f9cef920e126152097ab3b5100938c0e7a8a234d5) |

## Présentation du sujet

Le problème propose d’apprendre un langage régulier inconnu en interrogeant un oracle. On programme d’abord les mots et les automates en OCaml, puis on établit une borne sur le nombre de mots deux à deux séparables. Cette borne sert à prouver la terminaison de l’apprentissage et la minimalité de l’automate obtenu. Aux Q25 et Q26, on distingue la construction demandée sous les admissions de l’énoncé de celle qui garantit effectivement le résultat de Q27.

## Partie I — Alphabets, mots et automates

### Q1
#### Solution

```ocaml
let cmp_letter (x1:letter) (x2:letter) : int =
  match x1, x2 with
  | A, B -> -1
  | B, A -> 1
  | _ -> 0
```

### Q2
#### Solution

```ocaml
let rec cmp_word (w1:word) (w2:word) : int =
  match w1, w2 with
  | [], [] -> 0
  | [], _ -> -1
  | _, [] -> 1
  | x :: u, y :: v ->
      let k = cmp_letter x y in
      if k = 0 then cmp_word u v else k
```

### Q3
#### Solution

On peut utiliser un **arbre binaire de recherche persistant** :

```ocaml
type 'a dico =
  | Vide
  | Branche of 'a dico * word * 'a * 'a dico
```

L’ensemble des clés présentes est une partie finie de $\Sigma^*$, totalement ordonnée par `cmp_word`, sans doublon. À chaque nœud, **toutes** les clés du sous-arbre gauche sont strictement inférieures à la clé du nœud, et **toutes** celles du sous-arbre droit lui sont strictement supérieures. L’invariant s’applique récursivement. Une insertion reconstruit le chemin modifié sans changer l’ancien arbre.

### Q4
#### Solution

```ocaml
let delta_a : word wordmap =
  WordMap.add [] [A] (WordMap.add [A] [] WordMap.empty)

let delta_b : word wordmap =
  WordMap.add [] [] (WordMap.add [A] [A] WordMap.empty)

let un_a : bool wordmap =
  WordMap.add [] false (WordMap.add [A] true WordMap.empty)
```

### Q5
#### Solution

Avec $\varepsilon$ pour état initial et $a$ pour seul état final, la lecture de $a$ échange les états, celle de $b$ ne change pas l’état. Le langage reconnu est **l’ensemble des mots contenant un nombre impair de lettres $a$**. Une expression régulière est

$$\boxed{b^*ab^*(ab^*ab^*)^*}$$

### Q6
#### Solution

**Non.** L’état initial d’un automate de Glushkov n’est la destination d’aucune transition. Dans l’automate de Q5, il est notamment la destination d’une boucle étiquetée $b$.

### Q7
#### Solution

```ocaml
let automaton_example : automaton =
  { initial = [];
    transitions = (fun q x -> WordMap.find q
                     (match x with A -> delta_a | B -> delta_b));
    finals = (fun q -> WordMap.find q un_a)
  }
```

### Q8
#### Solution

```ocaml
let delta_star (a:automaton) (q:state) (w:word) : state =
  List.fold_left a.transitions q w
```

### Q9
#### Solution

```ocaml
let accepts (a:automaton) (w:word) : bool =
  a.finals (delta_star a a.initial w)
```

## Partie II — Relation de séparabilité par rapport à un langage

### Q10
#### Solution

```ocaml
let separated_by (u1:word) (u2:word) (v:disc) : bool =
  Oracle.mem (u1 @ v) <> Oracle.mem (u2 @ v)
```

### Q11
#### Solution

Associons à $u$ le langage de ses continuations acceptées :

$$R_u=\{v\in\Sigma^*\mid uv\in\Lambda\}.$$

Par définition, $u_1\equiv_\Lambda u_2$ si et seulement si $R_{u_1}=R_{u_2}$. L’égalité des ensembles est réflexive, symétrique et transitive. **L’inséparabilité est donc une relation d’équivalence.**

### Q12
#### Solution

Pour tout suffixe $v$, la composition des parcours donne

$$\delta^*(q_0,u_iv)=\delta^*(\delta^*(q_0,u_i),v).$$

L’état intermédiaire étant le même pour les deux préfixes, l’état d’arrivée est aussi le même. Ainsi $u_1v$ et $u_2v$ ont la même appartenance à $L_A$. Comme cela vaut pour tout $v$, on a **$u_1\equiv_{L_A}u_2$**.

### Q13
#### Solution

Le **théorème de Kleene** affirme qu’un langage est régulier si et seulement s’il est reconnaissable par un automate fini. On peut prendre cet automate déterministe et complet, quitte à le déterminiser et à le compléter.

Choisissons un tel automate pour $L$. D’après Q12, à tout état accessible correspond une seule classe d’inséparabilité : celle de n’importe quel mot qui y mène. Toutes les classes sont obtenues, puisque tout mot mène à un état. Si $N_L$ désigne le nombre de classes de $\equiv_L$, on obtient

$$\boxed{N_L\leq |Q|<\infty.}$$

## Partie III — Arbre discriminant

### Q14
#### Solution

```ocaml
let states_of_disctree (t:disctree) : state list =
  let rec collect t acc =
    match t with
    | Leaf q -> q :: acc
    | Node (l, _, r) -> collect l (collect r acc)
  in
  collect t []
```

Chaque sommet est traité une fois, en temps constant hors appels récursifs : `::` ne recopie pas le mot `q`. Un arbre binaire dont chaque sommet interne a deux fils possède $f-1$ sommets internes pour $f$ feuilles. La complexité est donc **$\Theta(f)$**.

### Q15
#### Solution

Tout mot commençant par $ba$ est hors de $ab^*a$. Les tests aux discriminants $\varepsilon$, $bbbba$ et $aba$ conduisent donc tous à droite. La dernière feuille porte $b$ :

$$\boxed{\lfloor ba\rfloor=b.}$$

### Q16
#### Solution

```ocaml
let rec sift (t:disctree) (u:word) : state =
  match t with
  | Leaf q -> q
  | Node (l, v, r) ->
      if Oracle.mem (u @ v) then sift l u else sift r u
```

### Q17
#### Solution

Pour un chemin dont la liste des discriminants est $P$, la concaténation à chaque test recopie la première liste, de longueur $|u|$. Le coût du parcours est de l’ordre de

$$1+\sum_{v\in P}\bigl(1+|u|+\mu(|u|+|v|)\bigr).$$

Il y a au plus $h$ tests si la hauteur est comptée en arêtes. Pour une fonction de coût $\mu$ non décroissante, une borne de pire cas est donc

$$\boxed{O\!\left(1+h\bigl(1+|u|+\mu(|u|+M)\bigr)\right).}$$

Sans hypothèse de monotonie, on remplace $\mu(|u|+M)$ par $\max_{0\leq k\leq M}\mu(|u|+k)$. Une feuille seule coûte $O(1)$. Il n’y a aucune requête d’équivalence.

### Q18
#### Solution

Les chemins de deux mots de criblats distincts se séparent à un premier embranchement. Soit $v$ l’étiquette de ce sommet. L’un des mots fait prendre le fils gauche, l’autre le fils droit, donc $1_L(u_1v)\ne 1_L(u_2v)$. **Le discriminant recherché est $v$.**

### Q19
#### Solution

C’est la contraposée de Q18 : si les mots sont inséparables, leurs criblats ne peuvent pas être distincts. Donc **$u_1\equiv_L u_2$ implique $\lfloor u_1\rfloor=\lfloor u_2\rfloor$.**

### Q20
#### Solution

Deux étiquettes de feuilles distinctes d’un arbre accessible ont pour criblats ces étiquettes elles-mêmes. Elles sont donc séparables d’après Q18. L’application qui associe à une feuille la classe de son étiquette est injective. Ainsi

$$\boxed{\#\{\text{feuilles de }T\}\leq N_L,}$$

où $N_L$ est fini par Q13 et ne dépend que de $L$.

### Q21
#### Solution

Les étiquettes des feuilles étant distinctes, deux mots de même criblat aboutissent à la même feuille. Ils ont pris le même côté à la racine, dont le test est l’appartenance de $u\varepsilon=u$ à $L$. **Leurs indicatrices d’appartenance à $L$ sont égales.**

## Partie IV — Automate tiré d’un arbre discriminant

### Q22
#### Solution

On enregistre les deux destinations de chaque état à la construction de l’automate.

```ocaml
let automaton_of_disctree (t:disctree) : automaton =
  let add_state d q =
    WordMap.add q (sift t (q @ [A]), sift t (q @ [B])) d
  in
  let d =
    List.fold_left add_state WordMap.empty (states_of_disctree t)
  in
  let f = match t with
    | Node (l, _, _) -> states_of_disctree l
    | Leaf _ -> assert false
  in
  { initial = [];
    transitions = (fun q x ->
      let qa, qb = WordMap.find q d in
      match x with A -> qa | B -> qb);
    finals = (fun q -> List.mem q f)
  }
```

### Q23
#### Solution

Soit `b0 = Oracle.mem []`. On soumet à `Oracle.equiv` l’automate à un état renvoyant toujours `b0`. Comme $L$ n’est ni vide ni plein, cet automate ne le reconnaît pas : on reçoit un contre-exemple $w$, d’appartenance opposée à celle de $\varepsilon$. On met le discriminant $\varepsilon$ à la racine, le mot accepté à gauche et le mot refusé à droite.

```ocaml
let constant b0 : automaton =
  { initial = [];
    transitions = (fun _ _ -> []);
    finals = (fun _ -> b0) }

let premier_crible b0 w =
  if b0 then Node (Leaf [], [], Leaf w)
  else Node (Leaf w, [], Leaf [])
```

Les mots $w$ et $\varepsilon$ sont distincts, et chacun est envoyé sur sa propre feuille. L’arbre est donc **accessible, démêlant et possède la feuille $\varepsilon$**.

### Q24
#### Solution

L’état initial noté $q_\varepsilon$ est $\varepsilon$. Notons $\rho_i$ le reste à lire après $\pi_i$.

Pour $i<\gamma$, la factorisation de $c$ impose de lire $\sigma_i=c_{i+1}\cdots c_{\gamma-1}$. On a alors $\rho_i=c_i\sigma_i$, avec $\sigma_{\gamma-1}=\varepsilon$.

À l’extrémité, $\rho_\gamma=\varepsilon$. Il faut donc lire $\tau_\gamma=p_\gamma$ et $\widehat\tau_\gamma=\widehat p_\gamma$.

Le criblat de $c$ est $p_\gamma$. Par accessibilité, c’est aussi celui de $p_\gamma$. La Q21 donne alors $1_L(p_\gamma)=1_L(c)$.

Pour tout état $q$, l’accessibilité et le test $\varepsilon$ à la racine donnent $1_F(q)=1_L(q)$. Or $\widehat p_\gamma$ est l’état atteint en lisant $c$ dans $A$.

Ainsi $1_L(\widehat p_\gamma)=1_{L_A}(c)$. Les deux réponses sur $c$ diffèrent, puisque c’est un contre-exemple. Donc

$$\boxed{1_L(\tau_\gamma)\ne 1_L(\widehat\tau_\gamma).}$$

### Q25
#### Solution

Sous l’admission de l’énoncé, on parcourt les indices dans l’ordre, en maintenant le préfixe `pref`, son criblat `p` et l’état `q` atteint dans l’automate. On teste explicitement les trois conditions annoncées.

```ocaml
let split (t:disctree) (c:word) : state * state * disc =
  let rec scan pref p q rest =
    match rest with
    | [] -> failwith "aucun indice satisfaisant les conditions"
    | x :: s ->
        let pref' = pref @ [x] in
        let pp = p @ [x] in
        let p' = sift t pref' in
        let q' = sift t (q @ [x]) in
        if p = q && p' <> q' && separated_by pp p' s then
          (pp, p', s)
        else scan pref' p' q' s
  in
  scan [] [] [] c
```

**Limite de l’admission.** Q24 garantit un premier passage de l’égalité des états à leur inégalité, mais pas la séparation par le suffixe indiqué.

Par exemple, prenons $L=\{aa,aaa\}$. Le crible a pour racine $\varepsilon$, pour feuille gauche $aa$ et pour feuille droite $\varepsilon$. L’automate reste en $\varepsilon$ depuis l’état initial.

Pour le contre-exemple $c=aaa$, le seul passage de l’égalité à l’inégalité a lieu à $i=1$. Les deux mots à séparer sont $a$ et $aa$, et le suffixe est $a$.

Or $aa$ et $aaa$ appartiennent tous deux à $L$. **Aucun triplet ne satisfait alors la spécification littérale.**

### Q26
#### Solution

```ocaml
let substitute (t:disctree) ((pp,p,s):state * state * disc) : disctree =
  let branch =
    if Oracle.mem (pp @ s) then Node (Leaf pp, s, Leaf p)
    else Node (Leaf p, s, Leaf pp)
  in
  let rec replace = function
    | Leaf q -> if q = p then branch else Leaf q
    | Node (l, v, r) -> Node (replace l, v, replace r)
  in
  replace t
```

C’est la **substitution dessinée** : si `s` sépare les deux mots, le mot dont la concaténation est acceptée figure à gauche.

En revanche, la garantie de crible ne suit pas de Q25. En effet, pour l’indice annoncé, $p_j=\widehat p_j$, donc

$$\lfloor p_jc_j\rfloor=\widehat p_{j+1}\ne p_{j+1}.$$

Modifier la feuille $p_{j+1}$ ne change donc pas le parcours de `pp` dans l’ancienne partie de l’arbre : il n’atteint pas la nouvelle feuille `pp`. Si son étiquette existait déjà, elle est dupliquée ; sinon l’accessibilité est violée.

### Q27
#### Solution

Sous les deux admissions, la boucle attendue consiste à proposer l’automate de Q22 et, à chaque contre-exemple, à recommencer sur `substitute t (split t c)`. **Pour obtenir un algorithme valide avec les définitions données**, on conserve la substitution et on corrige la coupure.

Posons $B_i=1_L(\widehat p_i\rho_i)$ avec le reste à lire de Q24. Alors $B_0=1_L(c)$, tandis que $B_\gamma=1_{L_A}(c)$. Ces deux valeurs diffèrent, car $c$ est un contre-exemple. Il existe donc deux termes consécutifs différents.

À un tel indice $i$, posons `pp` égal à $\widehat p_i c_i$ et `p` égal à $\widehat p_{i+1}$. La différence des deux termes signifie exactement que $\sigma_i$ sépare `pp` et `p`. De plus, **le criblat de `pp` est `p`**, par définition de la transition.

```ocaml
let split_valide (t:disctree) (c:word) : state * state * disc =
  let rec scan q = function
    | [] -> assert false
    | x :: s ->
        let pp = q @ [x] in
        let p = sift t pp in
        if separated_by pp p s then (pp, p, s)
        else scan p s
  in
  scan [] c

let learn () : automaton =
  let b0 = Oracle.mem [] in
  let a0 = constant b0 in
  let rec boucle t =
    let a = automaton_of_disctree t in
    match Oracle.equiv a with
    | Oracle.Yes -> a
    | Oracle.Counterexample c ->
        boucle (substitute t (split_valide t c))
  in
  match Oracle.equiv a0 with
  | Oracle.Yes -> a0
  | Oracle.Counterexample w -> boucle (premier_crible b0 w)
```

Les mots `pp` et `p` arrivaient à la même feuille `p` et sont distincts puisque séparés. `pp` ne pouvait pas être une ancienne étiquette : par accessibilité son criblat aurait été `pp`. La substitution les envoie désormais chacun sur sa propre feuille et conserve les parcours des autres étiquettes. La racine et la présence de $\varepsilon$ sont préservées. On obtient donc **un crible avec une feuille de plus**.

Un variant est **$N_L-f(T)$**, où $f(T)$ est le nombre de feuilles. Il est entier, non négatif par Q20 et décroît de un à chaque raffinement. Tous les parcours intermédiaires sont finis. L’algorithme termine et ne renvoie un automate que sur la réponse `Oracle.Yes` : **cet automate reconnaît $L$**.

### Q28
#### Solution

Tout automate reconnaissant $L$ a au moins $N_L$ états d’après Q12–Q13. L’automate renvoyé à partir d’un crible en a au plus $N_L$ d’après Q20, et reconnaît $L$. Il a donc **exactement $N_L$ états et est minimal**. Si le premier test d’équivalence réussit, l’automate renvoyé a un seul état, minimum imposé par l’existence d’un état initial.

## Bilan

Les étiquettes d’un crible accessible appartiennent à des classes d’inséparabilité distinctes. Pour ajouter un état, il faut à la fois un suffixe qui distingue deux mots et une feuille à laquelle ces deux mots arrivaient jusque-là. Ces conditions assurent la progression ; l’équivalence avec $L$ transforme finalement la borne sur les feuilles en preuve de minimalité.
