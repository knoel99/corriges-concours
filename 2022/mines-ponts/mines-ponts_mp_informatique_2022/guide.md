# Mines-Ponts MP — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'option informatique de la filière MP du concours Mines-Ponts 2022 : **3 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 9 pages, **un problème unique de 27 questions** à traiter en **OCaml**. Le fil conducteur est la correction orthographique d'un mot « brouillé » : mesurer la distance d'édition entre le mot saisi et un mot proposé, stocker un corpus de propositions dans un trie, puis fouiller ce trie avec un automate acceptant les « voisins » du mot brouillé.

**Découpage et notions mobilisées** :

- **Section 1 — Une mesure des erreurs de saisie (Q1–Q10)** : récursivité terminale et preuve de terminaison (Q1–Q4), distance de Levenshtein, programmation dynamique avec mémoïsation matricielle (Q5–Q9), décomposition d'un alignement optimal (Q10).
- **Section 2 — Fouille dans un trie (Q11–Q22)** : structure persistante `trie = Node of trie char_map`, appartenance, insertion, élagage (Q11–Q18), complexité d'énumération des voisins (Q19), filtrage d'un trie par un système de transitions déterministe (Q20–Q22).
- **Section 3 — Système de transitions des voisins (Q23–Q27)** : scripts de transformation (suppr, subs, h-ins-puis-id), équivalence avec la distance (Q23–Q25), automate non déterministe des voisins et adaptation de `trie_filter` (Q26–Q27).

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6–7 minutes par question. Les questions de code courtes et sûres (Q7, Q8, Q13–Q16, Q18, Q21) rapportent vite des points : les faire sans attendre. Les questions de preuve (Q2, Q3, Q10, Q19, Q23) demandent un raisonnement propre mais guidé par l'énoncé. Q24–Q26 sont le cœur du sujet : bien lire les définitions de script avant de coder. **Questions abordables à ne pas laisser passer** : Q1–Q6 (récurrence classique), Q7–Q9 (mémoïsation standard), Q13–Q18 (manipulations de trie directes), Q20 (automate de pattern matching), Q26 (reprendre Q24–Q25).

**Limite de la source** : la figure 1 (exemple de trie, Q11) n'est pas lisible dans l'extraction texte du sujet ; la méthode est donnée en Q11 et la limite est signalée dans la revue.

## Section 1 — Une mesure des erreurs de saisie

**Rappel de cours.** En OCaml, une fonction récursive `let rec f z = match z with ...` termine si un paramètre décroît strictement (pour un ordre bien fondé) à chaque appel ; un appel en position terminale ne fait pas croître la pile. La complexité en espace compte la mémoire vivante : entrée + résultats intermédiaires + valeur de retour. Pour la distance d'édition (Levenshtein) entre deux mots de longueurs $m$ et $n$ : on pose $d_{i,j}$ la distance entre les préfixes de longueurs $i$ et $j$, avec les bords $d_{i,0}=i$ et $d_{0,j}=j$, et la récurrence fondamentale relie $d_{i+1,j+1}$ à $d_{i,j}$, $d_{i,j+1}$, $d_{i+1,j}$.

### Q1
> [!INDICATION]
> Quelle branche force le type de la valeur de retour, et donc celui des éléments de la liste ?

> [!INDICATION]
> `max_int` est une constante bien connue : quel est son type ?

#### Solution
La branche `[] -> max_int` impose que la valeur de retour soit de type `int` (car `max_int : int`) ; la branche `[a] -> a` impose alors que les éléments de la liste soient des `int`. D'où :

$$\boxed{\texttt{mystere : int list -> int}}$$

### Q2
> [!INDICATION]
> Comparer la longueur de la liste passée à l'appel récursif à celle de `z` dans le cas `a::b::y`.

> [!INDICATION]
> La longueur décroît-elle d'au moins 1 à chaque appel ? Que se passe-t-il quand elle vaut 0 ou 1 ?

#### Solution
Dans le cas `a::b::y`, la liste passée à l'appel récursif est `((if a <= b then a else b)::y)`, de longueur $|z|-1$ : la longueur diminue d'exactement 1 à chaque appel. Tant qu'elle vaut au moins 2, on retombe dans le cas `a::b::y` ; dès qu'elle vaut 0 ou 1, un cas de base s'applique. Pour $|z| = n$, il y a exactement $n-1$ appels récursifs ($n$ appels au total avec l'appel initial) : **le calcul termine toujours**, quelle que soit l'entrée.

> [!METHODE]
> Pour prouver la terminaison d'une récursion sur liste : exhiber un entier positif (ici la longueur) qui décroît strictement à chaque appel et bloque sur les cas de base.

### Q3
> [!INDICATION]
> Que calcule `mystere` sur `[a]` ? Sur `a::b::y`, à quoi se ramène le calcul ?

> [!INDICATION]
> Démontrer par récurrence sur la longueur que la valeur de retour est le minimum de la liste.

#### Solution
Commentaire : « La fonction `mystere` calcule le minimum des éléments de la liste `z` (et renvoie `max_int` si `z` est vide) ».

**Propriété** : pour toute liste non vide $z$, `mystere z` est le minimum de $z$ ; pour $z=[]$, la valeur de retour est `max_int` (élément neutre de `min`).

*Démonstration* par récurrence sur $n=|z|$. Si $n=1$, `mystere [a] = a = min z`. Si $n \ge 2$, $z = a::b::y$ et `mystere z = mystere (min(a,b)::y)` ; la liste `min(a,b)::y` est non vide de longueur $n-1$, donc par hypothèse de récurrence le résultat vaut $\min(\min(a,b), \min y) = \min(a,b,\min y)$, soit le minimum de $z$.

### Q4
> [!INDICATION]
> L'appel récursif est-il en position terminale ? Quelle place prend la pile ?

> [!INDICATION]
> À chaque étape, quelle mémoire vivante reste-t-il (entrée + liste courante) ? Peut-on faire moins que la taille de l'entrée ?

#### Solution
L'appel récursif est en position terminale, donc la pile est constante. À l'étape $k$ on alloue une liste de longueur $n-k$ ; l'ancienne devient inutilisée. Mémoire vivante : l'entrée (longueur $n$) plus la liste courante (au plus $n-1$), où $n = |z|$. La complexité en espace est donc :

$$\boxed{O(n)}$$

C'est **optimal** : stocker l'entrée seule exige déjà $O(n)$.

> [!PIEGE]
> Ne pas confondre espace alloué au total (chaque étape alloue une nouvelle liste) et espace vivant : la question porte sur la mémoire utilisée à un instant donné.

### Q5
> [!INDICATION]
> Quelle suite d'opérations transforme pref_i(b) en le mot vide ? Et le mot vide en pref_j(c) ?

#### Solution
Supprimer les $i$ symboles de $\mathrm{pref}_i(b)$ (et $i$ suffisent) :

$$d_{i,0} = i$$

Insérer les $j$ symboles de $\mathrm{pref}_j(c)$ :

$$d_{0,j} = j$$

### Q6
> [!INDICATION]
> Examiner la dernière opération d'un alignement optimal de pref_{i+1}(b) et pref_{j+1}(c) : que devient le coût si b_{i+1} = c_{j+1} ?

> [!INDICATION]
> Trois cas selon que la dernière opération apparie b_{i+1} à c_{j+1}, supprime b_{i+1}, ou insère c_{j+1}.

#### Solution
Avec $\delta = 0$ si $b_{i+1}=c_{j+1}$ et $\delta = 1$ sinon :

$$d_{i+1,j+1} = \min\begin{cases} d_{i,j} + \delta \\ d_{i,j+1} + 1 \\ d_{i+1,j} + 1 \end{cases}$$

(identité/substitution, suppression de $b_{i+1}$, insertion de $c_{j+1}$).

> [!METHODE]
> Programmation dynamique sur les préfixes : poser la récurrence sur les longueurs, initialiser les bords (Q5), remplir la matrice par diagonales ou ligne par ligne.

### Q7
> [!INDICATION]
> `Array.make n v` crée un tableau de longueur `n` initialisé avec `v` ; écrire une fonction auxiliaire récursive qui remplit les cases 0, 1, … dans l'ordre de la liste.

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
> [!INDICATION]
> Construire la matrice `d` de taille (m+1)×(n+1) avec `Array.make_matrix`, initialiser les bords (Q5), puis remplir d.(i+1).(j+1) avec la récurrence de Q6 en utilisant les tableaux de Q7 pour tester l'égalité des symboles.

> [!INDICATION]
> La valeur de retour est la case d.(m).(n).

#### Solution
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

> [!PIEGE]
> Les indices des tableaux de symboles commencent à 0 : le symbole $b_{i+1}$ est `tb.(i)`, pas `tb.(i+1)`.

### Q9
> [!INDICATION]
> Combien de cases remplit la double boucle de Q8, à coût constant chacune ?

> [!INDICATION]
> Chaque mot c de lc a une longueur ≤ nmax : sommer les coûts des appels à `distance` dans le `List.filter`.

#### Solution
La double boucle remplit $(m+1)(n+1)$ cases à coût constant : `distance b c` coûte $O(m\cdot n)$. Chaque $c \in \ell_c$ a $|c| \le n_{max}$, donc chaque appel coûte $O(m\,n_{max})$ et au total :

$$\boxed{O\Big(\sum_{c\in\ell_c} m\,|c|\Big) = O\big(|\ell_c|\, m\, n_{max}\big)}$$

### Q10
> [!INDICATION]
> Dans un alignement optimal, isoler les opérations de coût 0 (identités) : quels symboles apparient-elles ?

> [!INDICATION]
> Entre deux identités consécutives, borner le coût de transformation d'un bloc de longueur p en un bloc de longueur q : au moins max(p,q), et max(p,q) suffisent.

#### Solution
Soit un alignement optimal de coût $k = \mathrm{dist}(b,c)$. Les identités apparient des symboles égaux $x_0,\dots,x_{r-1}$ de $b$ et de $c$, qui découpent les deux mots en blocs :

$$b = b_0\,x_0\,b_1\,x_1\,\dots\,x_{r-1}\,b_r$$

$$c = c_0\,x_0\,c_1\,x_1\,\dots\,x_{r-1}\,c_r$$

Transformer un bloc de longueur $p$ en un bloc de longueur $q$ exige au moins $\max(p,q)$ opérations (chaque opération traite au plus un symbole de chaque bloc), et $\max(p,q)$ suffisent ($\min(p,q)$ substitutions + $|p-q|$ insertions/suppressions). Le script étant optimal :

$$\boxed{k = \sum_{i=0}^{r} \max\bigl(|b_i|,\,|c_i|\bigr)}$$

> [!METHODE]
> Pour décomposer un alignement optimal : repérer les symboles « bien appariés » (coût 0), et raisonner sur les blocs entre eux ; min(p,q) substitutions + |p−q| insertions/suppressions est le coût minimal entre deux blocs.

### Q11
> [!INDICATION]
> Relire la définition : un mot appartient au trie ssi son épellation suivie de `$` est un chemin d'arêtes depuis la racine. Comment lit-on les mots sur le dessin ?

#### Solution
Les mots du trie sont les étiquettes des **chemins de la racine jusqu'à une arête étiquetée `$`** (chaque mot se termine par le symbole terminateur `$`). La légende annonce **9 mots** pour **28 arêtes**.

**Limite** : l'extraction texte ne conserve pas la géométrie de la figure 1 ; la liste nominative des 9 mots n'est pas récupérable avec certitude depuis le texte seul (elle figure sur le PDF original). Aucun mot n'est inventé ; la limite est signalée dans la revue.

## Section 2 — Fouille dans un trie

**Rappel de cours.** Un trie (arbre préfixe) stocke un ensemble de mots sur un alphabet $\Sigma$ augmenté du symbole terminateur `$` : chaque arête porte un symbole, et l'arête `$` termine un mot et mène au trie vide. Ici le trie est **persistant** : `type trie = Node of trie char_map`, où `'a char_map` est un dictionnaire persistant clé `char` → valeur `'a` (`CharMap.empty`, `CharMap.add`, `CharMap.find` en temps constant, `CharMap.is_empty`, `CharMap.filter_map`). La persistance signifie que `add` renvoie une nouvelle structure sans modifier l'ancienne : les anciennes versions restent utilisables et partagées. Un système de transitions déterministe est un triplet $(Q,\hat q,\delta)$ avec $\delta : Q\times\Sigma \to Q$ partiellement définie ; un mot est accepté ssi le chemin existe (tous les états sont finals).

### Q12
> [!INDICATION]
> Deux structures concrètes usuelles pour réaliser un dictionnaire : penser « accès direct par hachage » et « arbre ordonné ».

#### Solution
- **table de hachage** : insertion en $O(1)$ en moyenne (au pire $O(n)$) ;
- **arbre binaire de recherche équilibré** (AVL, rouge-noir) : insertion en $O(\log n)$.

(La liste d'associations, insertion en $O(n)$, est aussi une réponse possible.)

### Q13
> [!INDICATION]
> Le trie vide n'a qu'un sommet et zéro arête : `Node` d'un dictionnaire vide. Le trie du mot vide contient le chemin d'une seule arête `$` menant au trie vide.

#### Solution
```ocaml
let trie_vide : trie = Node CharMap.empty;;
let trie_motvide : trie = Node (CharMap.add '$' trie_vide CharMap.empty);;
```

### Q14
> [!INDICATION]
> Un trie contenant le seul mot [x] est le chemin x puis `$` : réutiliser `trie_motvide`.

#### Solution
```ocaml
let trie_singleton (x:char) : trie =
  Node (CharMap.add x trie_motvide CharMap.empty);;
```

### Q15
> [!INDICATION]
> Suivre les arêtes c_1, …, c_n avec `CharMap.find` ; au bout, le mot appartient au trie ssi une arête `$` existe (cas c = [] : tester `$` à la racine).

#### Solution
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
> [!INDICATION]
> Récursion sur le mot : si l'arête x existe, insérer la suite dans le sous-trie correspondant ; sinon créer la branche manquante à partir du trie vide. Au mot vide, poser l'arête `$` vers `trie_vide`.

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

> [!PIEGE]
> Ne pas oublier le cas `c = []` : c'est lui qui pose le `$` terminal. `CharMap.add` remplace l'ancienne association si la clé existait : l'insertion du mot vide dans un trie contenant déjà `ε` ne change rien, comme attendu.

### Q17
> [!INDICATION]
> Que signifie « persistant » pour `char_map` ? `trie_add` modifie-t-il `trie_vide` ?

> [!INDICATION]
> Combien d'instances de la valeur `trie_vide` la construction partage-t-elle ?

#### Solution
Exactement **un seul exemplaire** de `trie_vide` coexiste. `char_map` est persistant : `CharMap.add` renvoie un nouveau dictionnaire sans modifier l'ancien, et `trie_add` construit de nouveaux nœuds sans jamais toucher à `trie_vide`. Les 9 `trie_add` successifs se **partagent** la même valeur `trie_vide` (partage structurel) : une seule instance existe en mémoire.

> [!METHODE]
> Persistance = immuabilité + partage structurel : compter les instances d'une valeur, pas les références.

### Q18
> [!INDICATION]
> Compléter `filtre` : que renvoyer pour une arête `$` ? Pour les autres arêtes, élaguer récursivement le sous-trie et ne garder l'arête que s'il reste au moins un mot (dictionnaire non vide).

> [!INDICATION]
> `CharMap.filter_map f d` garde l'association (x, t) si `f t = Some t'` ; utiliser `CharMap.is_empty` sur le sous-trie élagué.

#### Solution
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
> [!INDICATION]
> Combien d'opérations élémentaires au plus pour passer de b à un mot à distance ≤ k ? Une opération est déterminée par sa position (≤ m+k) et éventuellement un symbole (28) : combien de scripts au plus ?

> [!INDICATION]
> Chaque mot de `b a une longueur ≤ m+k : quel est le coût d'un `trie_mem` ? Sommer sur la liste.

#### Solution
Tout mot $bb$ à distance $\le k$ de $b$ ($m=|b|$) s'obtient par au plus $k$ opérations ; une opération est déterminée par sa position (au plus $m+k$) et, pour insertion/substitution, par le symbole (28) : au plus $(28(m+k))^k$ scripts, chacun produisant au plus un mot. Donc :

$$|\ell_b| = O\bigl((m+k)^k\bigr)$$

Comme $k$ est fixé, on obtient $|\ell_b| = O(m^k)$.

Chaque `trie_mem bb t` descend le long d'au plus $m+k+1$ arêtes, en $O(m+k)$. La complexité totale est donc $O\bigl(|\ell_b|\,(m+k)\bigr)$, soit :

$$\boxed{O\bigl(m^{k+1}\bigr)}$$

### Q20
> [!INDICATION]
> Automate de reconnaissance de facteur (style KMP) : l'état = longueur du plus long préfixe de `ccmp` qui est suffixe du mot lu. Quels états, quelles transitions ?

> [!INDICATION]
> Rendre la transition depuis l'état « ccm » sur 'p' indéfinie : ainsi tout mot contenant `ccmp` n'a pas de chemin acceptant.

#### Solution
États $0,1,2,3$, initial $0$, tous finals ; aucune transition depuis 3 sur `'p'` :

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

L'état atteint après lecture de $w$ est la longueur du plus long préfixe de `ccmp` suffixe de $w$ (tronqué à 3) ; la transition manquante bloque exactement les mots contenant `ccmp`.

### Q21
> [!INDICATION]
> Parcourir le trie en parallèle de l'automate : à chaque arête x du nœud d'état q, garder l'arête ssi `delta q x` est défini, et poursuivre dans le sous-trie avec l'état image.

#### Solution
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
> [!INDICATION]
> Chaque arête du trie est traitée une fois, avec un appel à `delta` (temps constant supposé) ; combien d'associations parcourt-on au total ?

#### Solution
Chaque arête est examinée une seule fois, avec un appel à `delta` en temps constant ; les dictionnaires sur `char` ont un domaine borné (28 clés) :

$$\boxed{O(|t|)}$$

## Section 3 — Système de transitions des voisins d'un mot brouillé

**Rappel de cours.** Un script de transformation d'un mot $c^0 = c^0_1\dots c^0_n$ vers $b^0$ est une suite de $n$ transformations élémentaires (`suppr`, `subs`, `h-ins-puis-id`) ; la factorisation de $b^0$ en $\beta_1\dots\beta_n$ est alors unique : `suppr` produit $\varepsilon$, `subs` produit un symbole distinct de $c^0_j$, `h-ins-puis-id` produit $h+1$ symboles se terminant par $c^0_j$. Coûts : 1, 1, $h$. Un système de transitions non déterministe accepte un mot ssi un chemin existe (tous les états finals).

### Q23
> [!INDICATION]
> (⇒) Prolonger un script optimal de c vers b par une identité sur le `$` final. (⇐) Un k-script de `c$` vers `b$` est un script d'édition : que vaut `dist(b$,c$)` ? Et pourquoi `dist(b,c) ≤ dist(b$,c$)` (retirer le dernier symbole des deux mots) ?

#### Solution
($\Rightarrow$) Si $\mathrm{dist}(b,c) \le k$, un script optimal de $c$ vers $b$, prolongé par `0-ins-puis-id` sur le `$` final de $c\$$, est un k-script de $c\$$ vers $b\$$.

($\Leftarrow$) Un k-script de $c\$$ vers $b\$$ de coût $\kappa \le k$ montre $\mathrm{dist}(c\$,b\$) \le k$. Or $\mathrm{dist}(b,c) \le \mathrm{dist}(b\$,c\$)$ : dans tout alignement de $b\$$ et $c\$$, supprimer le dernier symbole des deux mots laisse un alignement de $b$ et $c$ de coût inférieur ou égal ; l'autre sens est l'ajout de l'identité sur les `$`. D'où :

$$\boxed{\mathrm{dist}(b,c) \le k \iff \exists\ \text{k-script de } c\$ \text{ vers } b\$}$$

### Q24
> [!INDICATION]
> `b$` s'écrit p·s. Quelles formes peut prendre β_{j+1} selon l'appellation de τ_{j+1}, et quelles conditions sur le coût κ + coût(τ_{j+1}) ≤ k ?

> [!INDICATION]
> `suppr` : β = ε. `subs` : β = un symbole y ≠ c_{j+1}, donc s doit commencer par y. `h-ins-puis-id` : β = u·c_{j+1} avec |u| = h, donc c_{j+1} doit apparaître dans s.

#### Solution
Avec $b\$ = p\,s$ et $0 \le j < n$, les complétions possibles en lisant $c_{j+1}$ :

- `suppr` : si $\kappa+1 \le k$ ; préfixe atteint $p$ ;
- `subs` : si $s$ commence par $y \ne c_{j+1}$ et $\kappa+1 \le k$ ; préfixe atteint $p\,y$ ;
- `h-ins-puis-id` : pour toute factorisation $s = u\,c_{j+1}\,v$ avec $|u|=h$ (toute occurrence de $c_{j+1}$ dans $s$), si $\kappa+h \le k$ ; préfixe atteint $p\,u\,c_{j+1}$.

### Q25
> [!INDICATION]
> j = n : on lit le `$` final de `c$`. Le facteur β_{n+1} produit est un suffixe de `b$`, donc se termine par `$` ; le dernier symbole de `c$` étant `$`, quelle appellation reste-t-il ?

> [!INDICATION]
> Écrire s = u·`$` avec h = |u| : condition κ + h ≤ k.

#### Solution
$b\$$ se termine par `$`, donc $s = u\,\$$ avec $h = |u|$. Seul `h-ins-puis-id` convient, avec $\beta_{n+1} = u\,\$$, et la complétion est possible **si et seulement si** :

$$\kappa + h \le k$$

Le préfixe atteint est alors $b\$$ tout entier (cas $h=0$ : `0-ins-puis-id`).

### Q26
> [!INDICATION]
> Poser etat = (p, κ) : préfixe p de `b$` produit et coût κ. Quelles transitions depuis (p,κ) en lisant x ? Reprendre Q24 (et Q25 pour le `$` final).

> [!INDICATION]
> Coder `etat_initial` et `delta` (liste des états successeurs) ; `b$` se calcule une fois pour toutes. Tous les états sont finals.

#### Solution
$Q = \{(p,\kappa) : p$ préfixe de $b\$ $,\ 0 \le \kappa \le k\}$, $\hat q = (\varepsilon,0)$, tous les états finals, et depuis $(p,\kappa)$ avec $b\$ = p\,s$, en lisant $x$ :

- $(p,\kappa+1)$ si $\kappa+1 \le k$ ;
- $(p\,y,\kappa+1)$ si $s = y::s'$, $y \ne x$, $\kappa+1 \le k$ ;
- $(p\,u\,x,\kappa+|u|)$ pour toute factorisation $s = u\,x\,v$, si $\kappa+|u| \le k$.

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

Le système accepte exactement les mots $w$ tels qu'un k-script de $w$ vers un préfixe de $b\$$ existe ; par Q23, les mots prolongés $c\$$ acceptés sont exactement ceux avec $\mathrm{dist}(b,c) \le k$, et tout préfixe d'un tel $c\$$ est accepté.

> [!PIEGE]
> `delta` renvoie une **liste** d'états (système non déterministe) : ne pas se restreindre à une seule transition. Le coût `h` de `h-ins-puis-id` est la longueur du préfixe inséré u, pas 1.

### Q27
> [!INDICATION]
> Remplacer l'état unique q par nœud par une liste d'états L ; garder l'arête x ssi un q de L a des successeurs, et propager l'union des successeurs.

> [!INDICATION]
> Combien d'états au plus dans une liste (préfixes de `b$` × coûts ≤ k) ? Combien coûte un appel à `delta` ? Pourquoi éviter la déterminisation (construction par sous-ensembles) ?

#### Solution
Adaptation : liste d'états par nœud du trie, racine = `[etat_initial b k]` ; pour chaque arête $x$ depuis un nœud portant $L$, on garde l'arête si $\exists q\in L,\ \texttt{delta k q x} \ne []$, et l'on propage $L' = \bigcup_{q\in L}\texttt{delta k q x}$. Tous les états étant finals, un mot est accepté ssi sa liste finale est non vide.

**Complexité** : au plus $(m+1)(k+1) = O(mk)$ états par liste, chaque appel à `delta` coûte $O(m)$ (parcours du suffixe), chaque arête teste toute la liste :

$$\boxed{O\bigl(|t|\, m k \cdot m\bigr) = O\bigl(|t|\, m^2\, k\bigr)}$$

**Pourquoi ne pas déterminiser** : la construction par sous-ensembles produirait jusqu'à $2^{O(mk)}$ états (exponentiel) ; l'adaptation directe reste polynomiale en $m$, $k$, $|t|$.

> [!METHODE]
> Face à un automate non déterministe, penser « ensemble d'états courants » plutôt que déterminisation : la simulation par sous-ensembles est polynomiale ici car l'ensemble d'états est de taille $O(mk)$, pas exponentielle une fois borné.

## Bilan

**Méthodes à retenir** :

- **Récursivité sur listes** : terminaison par décroissance d'un entier (longueur), récursion terminale pour l'espace, preuve par récurrence de la propriété calculée (Q1–Q4).
- **Programmation dynamique** : distance de Levenshtein, bords $d_{i,0}=i$, $d_{0,j}=j$, récurrence à trois termes, matrice $(m+1)\times(n+1)$, complexité $O(mn)$ (Q5–Q9) ; décomposition d'un alignement optimal en blocs entre identités, $k=\sum\max(|b_i|,|c_i|)$ (Q10).
- **Tries persistants** : `trie = Node of trie char_map`, `trie_mem`, `trie_add`, `trie_trim`, partage structurel (un seul `trie_vide`) (Q13–Q18) ; énumération des voisins $O(m^k)$, filtrage d'une liste de voisins en $O(m^{k+1})$ (Q19).
- **Automates** : automate de pattern matching à 4 états pour exclure un facteur (Q20) ; filtrage d'un trie par automate déterministe en $O(|t|)$ (Q21–Q22) ; scripts de transformation et automate non déterministe des voisins à états $(p,\kappa)$, $O(|t|m^2k)$ sans déterminisation (Q23–Q27).

**Pré-requis à revoir** : récursivité terminale et complexité en espace en OCaml, mémoïsation matricielle, structures persistantes (`char_map`), automates déterministes et non déterministes, construction par sous-ensembles et son coût.

**Questions classiques transposables** : Q3 (min d'une liste par récursion), Q6/Q8 (Levenshtein par DP), Q10 (alignement optimal), Q16/Q18 (insertion et élagage dans un trie persistant), Q20 (automate d'exclusion d'un facteur), Q23 (équivalence scripts/distance), Q26–Q27 (simulation d'un automate non déterministe sur un trie).

**Limites** : la figure 1 (Q11) est illisible dans l'extraction texte ; la méthode (chemins racine → `$`) et les données de la légende (9 mots, 28 arêtes) sont données, la liste nominative des mots n'est pas inventée — voir la revue.
