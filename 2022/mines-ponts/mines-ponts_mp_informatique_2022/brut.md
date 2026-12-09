# Mines-Ponts MP — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'option informatique de la filière MP du concours Mines-Ponts 2022 (durée 3 h, calculatrice et tout dispositif électronique interdits, énoncé de 9 pages). Un **problème unique de 27 questions**, à traiter en **OCaml**, autour de la correction orthographique : on mesure les erreurs de saisie d'un mot « brouillé » $b$ (par ex. `corekte`) par la **distance d'édition de Levenshtein** jusqu'à un mot « ciblé » $c$ (par ex. `correct`), puis on fouille un corpus de mots ciblés stocké dans un **trie** à l'aide d'un **système de transitions** inspiré de la théorie des automates.

- **Section 1 — Une mesure des erreurs de saisie (Q1–Q10)** : étude de la fonction récursive `mystere` (Q1–Q4), définition et récurrence de la distance de Levenshtein (Q5–Q6), calcul par mémoïsation dans une matrice (Q7–Q9), décomposition d'un alignement optimal (Q10).
- **Section 2 — Fouille dans un trie (Q11–Q22)** : représentation persistante d'un trie (`trie = Node of trie char_map`), appartenance, insertion, élagage (Q11–Q18), filtrage d'un trie par un système de transitions déterministe (Q19–Q22).
- **Section 3 — Système de transitions des voisins d'un mot brouillé (Q23–Q27)** : scripts de transformation et caractérisation de $\mathrm{dist}(b,c) \le k$ (Q23–Q25), construction de l'automate non déterministe des voisins (Q26), adaptation de `trie_filter` (Q27).

**Limite de la source** : la figure 1 (exemple de trie, Q11) n'est pas lisible dans l'extraction texte du sujet ; la méthode est donnée en Q11 et la limite est signalée dans la revue.

## Section 1 — Une mesure des erreurs de saisie

### Q1
#### Solution
La branche `[] -> max_int` impose que la valeur de retour soit de type `int` (car `max_int : int`) ; la branche `[a] -> a` impose alors que les éléments de la liste soient eux aussi des `int`. La signature est donc :

$$\boxed{\texttt{mystere : int list -> int}}$$

### Q2
#### Solution
Quelle que soit l'entrée $z$ respectant le typage, le calcul termine. En effet, dans le cas `a::b::y`, la liste passée à l'appel récursif est `((if a <= b then a else b)::y)`, de longueur $|z|-1$ : la longueur de la liste diminue d'exactement 1 à chaque appel récursif. Tant que la longueur vaut au moins 2, on retombe dans le cas `a::b::y` ; dès que la longueur vaut 0 ou 1, un cas de base s'applique. Pour $|z| = n$, il y a donc exactement $n-1$ appels récursifs (soit $n$ appels au total avec l'appel initial), et `mystere z` termine toujours.

### Q3
#### Solution
Commentaire : « La fonction `mystere` calcule le minimum des éléments de la liste `z` (et renvoie `max_int` si `z` est vide) ».

**Propriété caractérisant la valeur de retour** : pour toute liste non vide $z$, `mystere z` est le plus petit élément de $z$ ; pour $z = []$, la valeur de retour est `max_int` (élément neutre de `min`).

*Démonstration* par récurrence sur $n = |z|$. Si $n = 1$, $z = [a]$ et `mystere z = a = min z`. Si $n \ge 2$, écrivons $z = a::b::y$ : `mystere z = mystere (min(a,b)::y)`. La liste `min(a,b)::y` est non vide et de longueur $n-1$, donc par hypothèse de récurrence `mystere (min(a,b)::y) = min(min(a,b), min y) = min(a, b, min y)`, qui est exactement le minimum de $z$.

### Q4
#### Solution
L'appel récursif est en position terminale (c'est la valeur de retour de la branche), donc la pile reste de taille constante. À l'étape $k$, on alloue une nouvelle liste de longueur $n-k$ ; l'ancienne liste devient inutilisée. La mémoire vivante à tout instant est l'entrée $z$ (longueur $n$) plus la liste intermédiaire courante (longueur au plus $n-1$), où $n = |z|$. La complexité en espace est donc :

$$\boxed{O(n)}$$

C'est **optimal** : stocker l'entrée seule exige déjà un espace $O(n)$.

### Q5
#### Solution
Transformer $\mathrm{pref}_i(b)$ en le mot vide $\varepsilon$ exige $i$ suppressions, et $i$ suffisent :

$$d_{i,0} = i$$

De même, transformer $\varepsilon$ en $\mathrm{pref}_j(c)$ exige $j$ insertions :

$$d_{0,j} = j$$

### Q6
#### Solution
La dernière opération d'un alignement optimal de $\mathrm{pref}_{i+1}(b)$ et $\mathrm{pref}_{j+1}(c)$ porte sur $b_{i+1}$ et $c_{j+1}$ : identité ou substitution (coût $\delta$), suppression de $b_{i+1}$, ou insertion de $c_{j+1}$. D'où la récurrence, avec $\delta = 0$ si $b_{i+1} = c_{j+1}$ et $\delta = 1$ sinon :

$$d_{i+1,j+1} = \min\begin{cases} d_{i,j} + \delta \\ d_{i,j+1} + 1 \\ d_{i+1,j} + 1 \end{cases}$$

### Q7
#### Solution
```ocaml
let array_of_mot (w:mot) : char array =
  let n = List.length w in
  let t = Array.make n ' ' in
  let rec aux i = function
    | [] -> ()
    | a::q -> t.(i) <- a; aux (i+1) q
  in
  aux 0 w;
  t;;
```

### Q8
#### Solution
Mémoïsation dans une matrice $(m+1)\times(n+1)$ remplie ligne par ligne grâce à la récurrence de Q6 :
```ocaml
let distance (b:mot) (c:mot) : int =
  let m = List.length b and n = List.length c in
  let tb = array_of_mot b and tc = array_of_mot c in
  let d = Array.make_matrix (m+1) (n+1) 0 in
  for i = 0 to m do d.(i).(0) <- i done;
  for j = 0 to n do d.(0).(j) <- j done;
  for i = 0 to m-1 do
    for j = 0 to n-1 do
      let cout = if tb.(i) = tc.(j) then 0 else 1 in
      d.(i+1).(j+1) <- min (d.(i).(j) + cout)
                            (min (d.(i+1).(j) + 1) (d.(i).(j+1) + 1))
    done
  done;
  d.(m).(n);;
```

### Q9
#### Solution
La double boucle remplit $(m+1)(n+1)$ cases à coût constant chacune : `distance b c` coûte $O(m\cdot n)$. Chaque mot $c$ de $\ell_c$ a une longueur $\le n_{max}$, donc `distance b c` coûte $O(m\cdot n_{max})$. Au total :

$$\boxed{O\Big(\sum_{c\in\ell_c} m\,|c|\Big) = O\big(|\ell_c|\, m\, n_{max}\big)}$$

### Q10
#### Solution
Prenons un alignement optimal entre $b$ et $c$, de coût $k = \mathrm{dist}(b,c)$. Parmi ses opérations, les identités (coût 0) apparient des symboles égaux de $b$ et de $c$ ; notons $x_0, x_1, \dots, x_{r-1}$ ces symboles, dans l'ordre. Ils découpent $b$ et $c$ en blocs :

$$b = b_0\,x_0\,b_1\,x_1\,\dots\,x_{r-1}\,b_r$$

$$c = c_0\,x_0\,c_1\,x_1\,\dots\,x_{r-1}\,c_r$$

Transformer un bloc $b_i$ de longueur $p$ en un bloc $c_i$ de longueur $q$ exige au moins $\max(p,q)$ opérations (chaque opération traite au plus un symbole de chaque bloc), et $\max(p,q)$ opérations suffisent (\,$\min(p,q)$ substitutions et $|p-q|$ insertions ou suppressions). Un script optimal minimise le coût de chaque bloc, donc :

$$\boxed{k = \sum_{i=0}^{r} \max\bigl(|b_i|,\,|c_i|\bigr)}$$

### Q11
#### Solution
Un mot appartient au trie si et seulement si son épellation suivie de `$` forme un chemin d'arêtes depuis la racine : **les mots du trie sont les étiquettes des chemins de la racine jusqu'à une arête étiquetée `$`**. La légende de la figure 1 annonce **9 mots** pour une taille de **28 arêtes**.

**Limite** : l'extraction texte du sujet ne conserve pas la géométrie de la figure 1, de sorte que la liste nominative des 9 mots n'est pas récupérable avec certitude depuis le texte seul (elle est lisible sur la figure originale). Aucun mot n'est inventé ici ; la limite est signalée dans la revue.

## Section 2 — Fouille dans un trie

### Q12
#### Solution
Deux structures concrètes réalisant le type abstrait dictionnaire :

- la **table de hachage** : insertion en $O(1)$ en moyenne (au pire $O(n)$ en cas de collisions) ;
- l'**arbre binaire de recherche équilibré** (AVL, arbre rouge-noir) : insertion en $O(\log n)$.

(La liste d'associations, insertion en $O(n)$, est aussi une réponse possible.)

### Q13
#### Solution
```ocaml
let trie_vide : trie = Node CharMap.empty;;
let trie_motvide : trie = Node (CharMap.add '$' trie_vide CharMap.empty);;
```

### Q14
#### Solution
```ocaml
let trie_singleton (x:char) : trie =
  Node (CharMap.add x trie_motvide CharMap.empty);;
```

### Q15
#### Solution
Le mot $c = c_1\dots c_n$ appartient au trie ssi le chemin formé des arêtes $c_1,\dots,c_n$ puis `$` existe, c'est-à-dire si l'on peut suivre les arêtes $c_1,\dots,c_n$ puis trouver une arête `$` :
```ocaml
let rec trie_mem (c:mot) (Node tcm:trie) : bool =
  match c with
  | [] -> (match CharMap.find '$' tcm with Some _ -> true | None -> false)
  | x::q ->
      (match CharMap.find x tcm with
       | None -> false
       | Some t -> trie_mem q t);;
```

### Q16
#### Solution
```ocaml
let rec trie_add (c:mot) (Node tcm:trie) : trie =
  match c with
  | [] -> Node (CharMap.add '$' trie_vide tcm)
  | x::q ->
      (match CharMap.find x tcm with
       | None -> Node (CharMap.add x (trie_add q trie_vide) tcm)
       | Some t -> Node (CharMap.add x (trie_add q t) tcm));;
```

### Q17
#### Solution
Il coexiste exactement **un seul exemplaire** de `trie_vide`. Le type `char_map` est **persistant** : `CharMap.add` renvoie un nouveau dictionnaire sans modifier l'ancien, et `trie_add` construit de nouveaux nœuds sans jamais modifier `trie_vide`. Les 9 applications de `trie_add` partagent donc tous la même valeur `trie_vide` (partage structurel) : une seule instance existe en mémoire.

### Q18
#### Solution
On garde une arête $x$ si c'est une terminaison `$`, ou si le sous-trie élagué correspondant contient encore au moins un mot (dictionnaire non vide) :
```ocaml
let rec trie_trim (Node tcm:trie) : trie =
  let filtre (x:char) (y:trie) : trie option =
    if x = '$' then Some y
    else
      match trie_trim y with
      | Node tcm' -> if CharMap.is_empty tcm' then None else Some (Node tcm')
  in
  Node (CharMap.filter_map filtre tcm);;
```

### Q19
#### Solution
Tout mot $bb$ à distance $\le k$ de $b$ (avec $m = |b|$) s'obtient par un script d'au plus $k$ opérations élémentaires. Une opération est déterminée par sa position dans le mot courant (au plus $m+k$ positions) et, pour une insertion ou une substitution, par le symbole choisi (28 symboles) : il y a donc au plus $(28(m+k))^k$ scripts d'au plus $k$ opérations, et chaque script produit au plus un mot. D'où :

$$|\ell_b| = O\bigl((m+k)^k\bigr)$$

Comme $k$ est fixé, on obtient $|\ell_b| = O(m^k)$.

Chaque appel `trie_mem bb t` descend dans le trie le long d'au plus $|bb|+1 \le m+k+1$ arêtes, en $O(m+k)$. La complexité totale du `List.filter` est donc $O\bigl(|\ell_b|\,(m+k)\bigr)$, soit :

$$\boxed{O\bigl(m^{k+1}\bigr)}$$

### Q20
#### Solution
Système de transitions fini (états $0,1,2,3$, état initial $0$, **tous les états sont finals**, aucune transition depuis l'état 3 sur `'p'`) :

```text
  δ(0, x) = 1 si x = 'c', 0 sinon
  δ(1, x) = 2 si x = 'c', 0 sinon
  δ(2, x) = 3 si x = 'm', 2 si x = 'c', 0 sinon
  δ(3, x) = 1 si x = 'c', 0 sinon     (δ(3, 'p') non défini)

           x≠'c'                'c'      ┌───┐  'c'   ┌───┐  'm'   ┌───┐
      ┌──────────┐    ┌──────►(1)◄────│   │◄───────│(2)│◄───────│(3)│
      ▼          │    │      └───┘    │   │  ┌───┐  │   │        │   │ 'c'
   ┌───┐        │    └───────────────┘   └───┤(0)│◄─┘   │   │        ▼
   │(0)│◄───────┘   'c' : (2)→(2), (3)→(1)    └───┘      └───┘   (3)─'p'─► ∅
   └───┘  x≠'c' : (1)→(0), (2)→(0), (3)→(0)
```

L'état atteint après lecture d'un mot $w$ est la longueur du plus long préfixe de `ccmp` qui est suffixe de $w$ (tronqué à 3) ; la transition manquante depuis 3 sur `'p'` bloque exactement les mots contenant `ccmp` comme facteur.

### Q21
#### Solution
On garde une arête $x$ si la transition depuis l'état courant est définie, et l'on poursuit la lecture dans le sous-trie avec l'état image :
```ocaml
let rec trie_filter (qchapeau:etat) (delta:syst_trans) (Node tcm:trie) : trie =
  let filtre (x:char) (y:trie) : trie option =
    match delta qchapeau x with
    | None -> None
    | Some q' -> Some (trie_filter q' delta y)
  in
  Node (CharMap.filter_map filtre tcm);;
```

### Q22
#### Solution
Chaque arête du trie est examinée une seule fois (par `CharMap.filter_map`), avec un appel à `delta` (temps constant par hypothèse) et un appel récursif ; les dictionnaires indexés par `char` ont un domaine borné (28 clés), donc parcourir une association coûte $O(1)$. Au total :

$$\boxed{O(|t|)}$$

## Section 3 — Système de transitions des voisins d'un mot brouillé

### Q23
#### Solution
($\Rightarrow$) Si $\mathrm{dist}(b,c) \le k$, prenons un script optimal de coût $\le k$ transformant $c$ en $b$ ; en le prolongeant par `0-ins-puis-id` sur le `$` final de $c\$$, on obtient un k-script de $c\$$ vers $b\$$.

($\Leftarrow$) Un k-script de $c\$$ vers $b\$$ de coût $\kappa \le k$ est un script d'édition de $c\$$ vers $b\$$ de coût $\kappa$, donc $\mathrm{dist}(c\$,b\$) \le \kappa \le k$. Or $\mathrm{dist}(b,c) \le \mathrm{dist}(b\$,c\$)$ : dans tout alignement de $b\$$ et $c\$$, supprimer le dernier symbole des deux mots (et les opérations qui les consomment) laisse un alignement de $b$ et $c$ de coût inférieur ou égal. L'autre inégalité est immédiate (on ajoute l'identité sur les deux `$`). On conclut :

$$\boxed{\mathrm{dist}(b,c) \le k \iff \exists\ \text{k-script de } c\$ \text{ vers } b\$}$$

### Q24
#### Solution
On a $b\$ = p\,s$. Pour $0 \le j < n$, les complétions possibles de $\tau$ en $\tau_{j+1}$, lisant le symbole $c_{j+1}$, sont :

- `suppr` : toujours possible si $\kappa + 1 \le k$ ; le préfixe atteint reste $p$ ;
- `subs` : si $s$ commence par un symbole $y \ne c_{j+1}$, possible si $\kappa + 1 \le k$ ; le préfixe atteint est $p\,y$ ;
- `h-ins-puis-id` : pour toute factorisation $s = u\,c_{j+1}\,v$ avec $|u| = h$ (c'est-à-dire pour toute occurrence de $c_{j+1}$ dans $s$), possible si $\kappa + h \le k$ ; le préfixe atteint est $p\,u\,c_{j+1}$.

Chacune de ces complétions donne bien un k-script depuis $\mathrm{pref}_{j+1}(c\$)$ vers un préfixe de $b\$$.

### Q25
#### Solution
Pour $j = n$, on lit le dernier symbole `$` de $c\$$. Comme $b\$$ se termine par `$`, on écrit $s = u\,\$$ avec $h = |u|$. Le facteur $\beta_{n+1}$ produit doit être un suffixe de $b\$$ se terminant par `$` ; comme le dernier symbole de $c\$$ est `$`, seule l'appellation `h-ins-puis-id` convient, avec $\beta_{n+1} = u\,\$$. La complétion est possible **si et seulement si** :

$$\kappa + h \le k$$

auquel cas $(\tau_1,\dots,\tau_{n+1})$ est un k-script de $c\$$ vers $b\$$ tout entier. (Le cas $h = 0$, $s = [\$]$, est le `0-ins-puis-id`.)

### Q26
#### Solution
On pose $Q = \{(p,\kappa) : p \text{ préfixe de } b\$ \text{ et } 0 \le \kappa \le k\}$, état initial $\hat q = (\varepsilon, 0)$, **tous les états finals**, et les transitions sont celles de Q24–Q25 : depuis $(p,\kappa)$ avec $b\$ = p\,s$, en lisant $x$ :

- $(p,\kappa+1)$ si $\kappa+1 \le k$ (`suppr`) ;
- $(p\,y,\kappa+1)$ si $s = y::s'$ avec $y \ne x$ et $\kappa+1 \le k$ (`subs`) ;
- $(p\,u\,x,\kappa+|u|)$ pour toute factorisation $s = u\,x\,v$, si $\kappa+|u| \le k$ (`h-ins-puis-id`).

Avec `type etat = mot * int` (préfixe produit, coût) :
```ocaml
let b_etoile = b @ ['$'] ;;   (* b fixé dans toute la section *)

let etat_initial (b:mot) (k:int) : etat = ([], 0);;

let delta (k:int) (q:etat) (x:char) : etat list =
  let p, cout = q in
  let rec drop i l = if i = 0 then l else drop (i-1) (List.tl l) in
  let s = drop (List.length p) b_etoile in
  let res = ref [] in
  if cout + 1 <= k then res := (p, cout + 1) :: !res;
  (match s with
   | y::_ when y <> x && cout + 1 <= k -> res := (p @ [y], cout + 1) :: !res
   | _ -> ());
  let rec scan u = function
    | [] -> ()
    | y::suite ->
        if y = x then
          let h = List.length u in
          if cout + h <= k then res := (p @ u @ [x], cout + h) :: !res;
        scan (u @ [y]) suite
  in
  scan [] s;
  !res;;
```

Le système accepte exactement les mots $w$ tels qu'il existe un k-script de $w$ vers un préfixe de $b\$$ ; d'après Q23, les mots prolongés $c\$$ acceptés sont exactement ceux avec $\mathrm{dist}(b,c) \le k$, et tout préfixe d'un tel $c\$$ est accepté (un préfixe de k-script est un k-script vers un préfixe de $b\$$).

### Q27
#### Solution
On associe à chaque nœud du trie une **liste d'états** : à la racine, la liste vaut `[etat_initial b k]`. Pour chaque arête $x$ menant à un sous-trie $t$ depuis un nœud portant la liste $L$, on garde l'arête si $\exists q \in L,\ \texttt{delta k q x} \ne []$, et l'on poursuit avec la liste $L' = \bigcup_{q \in L} \texttt{delta k q x}$. Tous les états étant finals, un mot du trie est accepté ssi sa liste finale est non vide, ce que reflète le filtrage des arêtes (la dernière arête lue étant `$`).

**Complexité** : il y a au plus $(m+1)(k+1) = O(mk)$ états (préfixes de $b\$$ $\times$ coûts), chaque appel à `delta` coûte $O(m)$ (parcours du suffixe $s$) ; chaque arête du trie teste donc $O(mk)$ états :

$$\boxed{O\bigl(|t|\, m k \cdot m\bigr) = O\bigl(|t|\, m^2\, k\bigr)}$$

**Pourquoi adapter plutôt que déterminiser** : la déterminisation (construction par sous-ensembles) produirait jusqu'à $2^{O(mk)}$ états, c'est-à-dire un nombre **exponentiel** d'états, et le filtrage coûterait un temps exponentiel ; l'adaptation directe de `trie_filter` reste **polynomiale** en $m$, $k$ et $|t|$.

## Bilan

- **Section 1** : `mystere` calcule le minimum d'une liste d'entiers en $n-1$ appels récursifs terminaux (Q1–Q3), espace $O(n)$ optimal (Q4). Distance de Levenshtein : $d_{i,0}=i$, $d_{0,j}=j$, récurrence $d_{i+1,j+1} = \min(d_{i,j}+\delta,\ d_{i,j+1}+1,\ d_{i+1,j}+1)$ (Q5–Q6), calcul par mémoïsation en $O(mn)$ (Q7–Q9). Tout alignement optimal se décompose en blocs entre symboles identiques appariés, avec $k = \sum_i \max(|b_i|,|c_i|)$ (Q10).
- **Section 2** : trie persistant `Node of trie char_map` ; `trie_mem`, `trie_add`, `trie_trim` (élagage) ; un seul exemplaire de `trie_vide` grâce à la persistance (Q17). Filtrage par automate déterministe en $O(|t|)$ (Q21–Q22). La liste des voisins à distance $\le k$ compte $O(m^k)$ mots et se filtre en $O(m^{k+1})$ (Q19).
- **Section 3** : $\mathrm{dist}(b,c) \le k$ équivaut à l'existence d'un k-script de $c\$$ vers $b\$$ (Q23) ; les transitions d'un tel script se lisent localement sur le suffixe de $b\$$ (Q24–Q25), d'où l'automate non déterministe à états $(p,\kappa)$ (Q26) et `trie_filter` adapté en $O(|t| m^2 k)$, préférable à la déterminisation exponentielle (Q27).
- **Limites** : la figure 1 (Q11) est illisible dans l'extraction texte ; méthode donnée, limite signalée dans la revue.
