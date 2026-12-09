# Centrale-Supélec MP — Informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de l'option informatique du concours Centrale-Supélec, filière MP, session 2018 : **4 heures, calculatrices autorisées**, langage imposé **Caml**. Le sujet (6 pages), « Étude du jeu Ricochet Robots », part d'un jeu de société : sur un plateau de 16 × 16 cases muni de murs et de 4 robots, un robot se déplace en ligne droite dans une direction cardinale jusqu'à rencontrer un obstacle (mur ou autre robot) ; le but est de trouver le nombre minimal de coups amenant un robot donné sur une case cible.

**Découpage et notions mobilisées** — quatre parties, 29 questions :

- **Partie I — Déplacement d'un robot dans une grille (Q1–Q6)** : représentation des obstacles par deux tableaux de lignes d'obstacles (les bords 0 et 16 sont des obstacles), recherche dichotomique dans un tableau trié, calcul des 4 cases atteintes depuis chaque case, prise en compte des autres robots comme obstacles mobiles, et complexité de l'énumération brute des suites de coups. Notions : tableaux Caml, dichotomie, complexité logarithmique vs exponentielle ;
- **Partie II — Quelques fonctions utilitaires (Q7–Q11)** : tri par insertion et son coût, fonctions `mem1`/`assoc` sur les listes de couples, rappel de la file à deux listes au coût amorti O(1). Notions : listes chaînées, récursivité, complexité au pire/meilleur cas, analyse amortie ;
- **Partie III — Tables de hachage (Q12–Q22)** : famille de fonctions de hachage polynomiale en base $N^2$, tables de largeur fixée (création, recherche, élément, ajout, suppression), espérance de complexité sous l'hypothèse de hachage uniforme simple (facteur de remplissage $\alpha = n/w$), puis tables dynamiques avec réarrangement sur des largeurs puissances de 3. Notions : dictionnaires, hachage, espérance, redimensionnement ;
- **Partie IV — Résolution du jeu (Q23–Q29)** : graphe orienté dont les sommets sont les positions des robots, décompte des sommets, génération des successeurs, puis parcours en largeur : terminaison, correction, reconstruction du chemin par les prédecesseurs, optimalité, complexité $O(|S| + |A|)$. Notions : graphes, parcours en largeur, plus courts chemins.

**Difficulté et gestion du temps** : 4 h pour 29 questions, soit environ 8 minutes par question — il faut avancer sans s'arrêter. Les questions de code courtes et sûres (Q7–Q8, Q10–Q11, Q13–Q17, Q20–Q22) rapportent vite des points ; les preuves d'espérance (Q18–Q19) et de BFS (Q25–Q28) demandent un invariant bien posé. **Questions abordables à ne pas manquer** : Q1–Q2 (dichotomie classique), Q7–Q11 (listes), Q13–Q17 (hachage, code mécanique), Q23 (dénombrement), Q25–Q29 (cours sur le BFS).

**Limite de la source** : extraction texte sans OCR ; les figures 1, 2 et 4 sont illisibles, mais les données utiles figurent en clair dans le texte (représentation Caml des obstacles en figure 3, directions ouest/est/nord/sud nommées). Aucune réponse ne dépend d'une figure illisible.

## Partie I — Déplacement d'un robot dans une grille

Cette partie fait calculer les déplacements d'un robot dans une grille munie de murs, d'abord seul (Q1–Q3), puis en présence des autres robots (Q4–Q5), et évalue l'approche brutale par énumération (Q6). **Rappel de cours** : les cases sont numérotées par des couples $(a,b) \in \llbracket 0, N-1 \rrbracket^2$ (ligne, colonne) ; les lignes de séparation (horizontales et verticales) sont numérotées dans $\llbracket 0, N \rrbracket$, la case $(a,b)$ étant délimitée par les verticales $b$ et $b+1$ et les horizontales $a$ et $a+1$. Une recherche dichotomique dans un tableau trié maintient un invariant d'encadrement et progresse en divisant l'intervalle par deux.

### Q1
> [!INDICATION]
> Tableau strictement croissant et recherche de l'indice encadrant $a$ : penser « recherche dichotomique ».

> [!INDICATION]
> Maintenir deux indices $g \le d$ avec l'invariant $t.(g) \le a < t.(d+1)$, comparer $a$ à l'élément médian, et ne conserver que la moitié utile de l'intervalle.

#### Solution
Posons `n = Array.length t`. Initialement `g = 0` et `d = n-2`, ce qui satisfait l'invariant $t.(g) \le a < t.(d+1)$ car $a \ge t.(0)$ et $a < t.(n-1) = t.(d+1)$ par hypothèse. Tant que $d - g > 1$, on pose $m = (g+d)/2$ (on a $g < m < d$) : si $t.(m) \le a$, on remplace $g$ par $m$ ; sinon $a < t.(m) \le t.(m+1)$ et on remplace $d$ par $m$, ce qui conserve l'invariant. En sortie de boucle $d = g+1$, donc $i = g$ convient.

```ocaml
let dichotomie a t =
  let n = Array.length t in
  let g = ref 0 and d = ref (n - 2) in
  while !d - !g > 1 do
    let m = (!g + !d) / 2 in
    if t.(m) <= a then g := m else d := m
  done ;
  !g
```

**Complexité** : l'intervalle $[g,d]$ est au moins divisé par deux à chaque tour, donc $O(\log n)$ tours en $O(1)$ chacun :

$$\boxed{O(\log n)}$$

> [!METHODE]
> Dichotomie sur tableau trié : toujours poser l'invariant d'encadrement avant d'écrire la boucle, et vérifier qu'il est initialisable, conservé, et qu'il implique le résultat en sortie.

### Q2
> [!INDICATION]
> Un obstacle vertical sur la ligne $a$ est un numéro de ligne verticale ; le déplacement vers l'ouest s'arrête à la plus grande ligne verticale $\le b$ présente sur la ligne $a$. Penser de même pour est/nord/sud.

> [!INDICATION]
> Réutiliser `dichotomie` : l'indice $i$ tel que $lig.(i) \le b < lig.(i+1)$ fournit directement la case ouest `lig.(i)` et la case est `lig.(i+1) - 1`.

#### Solution
Par convention (énoncé), `obstacles_lignes.(a)` est le tableau trié des lignes **verticales** avec obstacle sur la ligne $a$, et `obstacles_colonnes.(b)` celui des lignes **horizontales** avec obstacle sur la colonne $b$ ; $0$ et $N$ y figurent toujours (bords). Avec $lig = obstacles\_lignes.(a)$, $col = obstacles\_colonnes.(b)$, $i = dichotomie\ b\ lig$ et $j = dichotomie\ a\ col$ :

- ouest : $(a, lig.(i))$ ;
- est : $(a, lig.(i+1) - 1)$ ;
- nord : $(col.(j), b)$ ;
- sud : $(col.(j+1) - 1, b)$.

Si le robot est contre un obstacle dans une direction, la valeur trouvée est $(a,b)$ elle-même (par exemple si $b \in lig$, alors $lig.(i) = b$ et l'ouest vaut $(a,b)$).

```ocaml
let deplacements_grille (a, b) =
  let lig = obstacles_lignes.(a) in
  let col = obstacles_colonnes.(b) in
  let i = dichotomie b lig in
  let j = dichotomie a col in
  [| (a, lig.(i)); (a, lig.(i + 1) - 1); (col.(j), b); (col.(j + 1) - 1, b) |]
```

Le tableau renvoyé contient les 4 cases atteintes dans l'ordre ouest/est/nord/sud. Coût : deux dichotomies, $O(\log N)$.

> [!PIEGE]
> Ne pas confondre `obstacles_lignes` (obstacles **verticaux** indexés par ligne) et `obstacles_colonnes` (obstacles **horizontaux** indexés par colonne) ; et le cas « bloqué » doit redonner $(a,b)$, ce que fait naturellement la formule.

### Q3
> [!INDICATION]
> Double boucle sur $(a,b) \in \llbracket 0, N-1 \rrbracket^2$, stockage dans une matrice allouée par `make_matrix` (ou `Array.make_matrix`) avec un contenu neutre, et appel de `deplacements_grille`.

#### Solution
```ocaml
let matrice_deplacements () =
  let m = Array.make_matrix N N [||] in
  for a = 0 to N - 1 do
    for b = 0 to N - 1 do
      m.(a).(b) <- deplacements_grille (a, b)
    done
  done ;
  m
```

**Complexité de création** : $N^2$ cases, chacune en $O(\log N)$ (deux dichotomies) :

$$\boxed{O(N^2 \log N) \ \text{en temps}, \quad O(N^2) \ \text{en mémoire}}$$

### Q4
> [!INDICATION]
> Le robot en $(c,d)$ ne bloque que s'il est sur la demi-droite issue de $(a,b)$ dans la direction considérée, strictement entre $(a,b)$ et la case atteinte dans la grille vide ; la nouvelle case atteinte est alors la case juste avant $(c,d)$.

> [!INDICATION]
> Tester $c = a$ pour ouest/est et $d = b$ pour nord/sud, en comparant $d$ (resp. $c$) à la coordonnée de la case atteinte dans `t`.

#### Solution
```ocaml
let modif t (a, b) (c, d) =
  if c = a then begin
    let (_, y0) = t.(0) in
    if y0 <= d && d < b then t.(0) <- (a, d + 1) ;
    let (_, y1) = t.(1) in
    if b < d && d <= y1 then t.(1) <- (a, d - 1)
  end ;
  if d = b then begin
    let (x2, _) = t.(2) in
    if x2 <= c && c < a then t.(2) <- (c + 1, b) ;
    let (x3, _) = t.(3) in
    if a < c && c <= x3 then t.(3) <- (c - 1, b)
  end
```

Si le robot est déjà contre un obstacle dans la direction, aucune condition n'est vraie (par exemple $y_0 = b$ rend $y_0 \le d < b$ faux) : aucun changement, comme voulu. Si plusieurs robots bloquent la même direction, les applications successives ne gardent que le bloqueur le plus proche, car la condition compare à la case courante.

> [!METHODE]
> Un robot est un obstacle ponctuel : dans chaque direction, il raccourcit le déplacement à la case qui le précède immédiatement.

### Q5
> [!INDICATION]
> Copier d'abord le tableau de la matrice globale avec `copy_vect`, puis appliquer `modif` à chaque élément de la liste `q` avec `List.iter`.

#### Solution
```ocaml
let deplacements_robots (a, b) q =
  let t = copy_vect mat_deplacements.(a).(b) in
  List.iter (fun (c, d) -> modif t (a, b) (c, d)) q ;
  t
```

La matrice globale `mat_deplacements` n'est pas modifiée (copie par `copy_vect`). Coût : $O(|q|)$, chaque `modif` étant en $O(1)$.

> [!PIEGE]
> Ne pas écrire `let t = mat_deplacements.(a).(b)` sans copie : `modif` modifierait la matrice globale, faussant tous les appels suivants.

### Q6
> [!INDICATION]
> À chaque coup, combien de choix au total (nombre de robots × nombre de directions) ? Le nombre de suites de longueur $\le k$ est une somme géométrique.

#### Solution
À chaque coup : 4 robots × 4 directions = 16 choix. Le nombre de suites de $k$ coups est $16^k$, et le nombre de suites de longueur au plus $k$ vaut :

$$\sum_{i=0}^{k} 16^i = \frac{16^{k+1} - 1}{15}$$

**Complexité : $O(16^k)$** — exponentielle en $k$ (et en mémoire si l'on stocke tout). Avec $p$ robots en général : $O((4p)^k)$. C'est cette explosion qui motive le parcours en largeur de la partie IV.

#### Compléments de cours — Partie I (dichotomie et déplacements)

**Recherche dichotomique.** Dans un tableau trié $t$ de taille $n$, chercher l'indice $i$ tel que $t.(i) \le a < t.(i+1)$ se fait en maintenant deux indices $g, d$ avec l'invariant $t.(g) \le a < t.(d+1)$ ; chaque étape compare $a$ à $t.(m)$, $m = (g+d)/2$, et remplace $g$ ou $d$ par $m$. L'intervalle est divisé par deux à chaque tour : $O(\log n)$ comparaisons (Q1).

**Représentation des obstacles.** Les murs sont des segments de lignes de séparation : un obstacle vertical sur la ligne $a$ est repéré par le numéro de sa ligne verticale, un obstacle horizontal sur la colonne $b$ par le numéro de sa ligne horizontale. Les bords du plateau (lignes 0 et $N$) sont toujours présents, ce qui garantit l'existence des indices dans les dichotomies (Q2).

**Déplacement « ricochet ».** Dans une direction, le robot franchit toutes les lignes de séparation sans obstacle jusqu'à la première rencontrée : ouest = plus grande ligne verticale $\le b$ sur la ligne $a$ ; est = (première ligne verticale $> b$) − 1 ; idem en nord/sud avec les horizontales de la colonne $b$. Si la ligne $b$ (ou $b+1$, $a$, $a+1$) est elle-même un obstacle, le robot ne bouge pas et la case atteinte est $(a,b)$ (Q2, Q4).

**Coûts.** `deplacements_grille` : $O(\log N)$ ; `matrice_deplacements` : $O(N^2 \log N)$ en temps, $O(N^2)$ en mémoire (Q3) ; énumération de toutes les suites de $k$ coups avec $p$ robots : $O((4p)^k)$ nœuds, $O(16^k)$ pour $p = 4$ (Q6).

## Partie II — Quelques fonctions utilitaires

Cette partie fournit les briques de base utilisées ensuite : tri par insertion (Q7–Q9), listes de couples (Q10–Q11), et rappelle la file à deux listes (II.C, sans question). **Rappel de cours** : une liste chaînée Caml se parcourt récursivement (`[]` et `x :: q`) ; l'insertion dans une liste triée se fait à la première position où l'ordre est violé ; une liste de couples `(clé, valeur)` se traite comme une liste avec `mem1`/`assoc` ; une file à deux listes (`entree`, `sortie`) a un coût amorti $O(1)$ par opération car chaque élément bascule au plus une fois de `entree` vers `sortie`.

### Q7
> [!INDICATION]
> Parcourir la liste triée jusqu'au premier élément `y` supérieur ou égal à `x`, et insérer `x` juste avant.

#### Solution
```ocaml
let rec insertion x = function
  | [] -> [x]
  | y :: q -> if x <= y then x :: y :: q else y :: insertion x q
```

La liste `q` étant triée, insérer `x` devant le premier `y >= x` conserve le tri.

### Q8
> [!INDICATION]
> Trier une liste, c'est insérer sa tête dans le tri de sa queue.

#### Solution
```ocaml
let rec tri_insertion = function
  | [] -> []
  | x :: q -> insertion x (tri_insertion q)
```

### Q9
> [!INDICATION]
> Pire cas : quelle liste fait parcourir toute la liste à chaque insertion ? Meilleur cas : quelle liste fait insérer en tête à chaque fois ?

> [!INDICATION]
> Cas « quasi trié » : combien d'éléments au maximum peuvent être « mal placés », et quel coût total en résulte ?

#### Solution
- **Pire cas** : liste triée par ordre décroissant ; l'insertion du $i$-ème élément parcourt $i$ éléments, d'où $\sum_{i=1}^n i = \frac{n(n+1)}{2}$ :

$$\boxed{O(n^2)}$$

- **Meilleur cas** : liste déjà croissante ; chaque insertion s'arrête au premier élément en $O(1)$ :

$$\boxed{O(n)}$$

- Si tous les éléments sauf peut-être un sont en ordre croissant, au plus un élément parcourt toute la liste à son insertion, les autres coûtent $O(1)$ : le coût total est $O(n)$.

> [!METHODE]
> Tri par insertion : le coût total est la somme des positions d'insertion ; c'est ce qui donne $O(n^2)$ au pire et $O(n)$ sur une liste triée ou quasi triée.

### Q10
> [!INDICATION]
> Parcours récursif de la liste de couples, en ne testant que la première composante de chaque couple.

#### Solution
```ocaml
let rec mem1 x = function
  | [] -> false
  | (a, _) :: q -> a = x || mem1 x q
```

### Q11
> [!INDICATION]
> Même parcours que `mem1`, mais en renvoyant la seconde composante du premier couple trouvé ; prévoir le cas où la clé est absente.

#### Solution
```ocaml
let rec assoc x = function
  | [] -> raise Not_found
  | (a, y) :: q -> if a = x then y else assoc x q
```

Cas absent non précisé par l'énoncé : on lève une exception.

### Q12
> [!INDICATION]
> La somme $\sum_{i=0}^{p-1} (a_i + b_i N) N^{2i}$ est un polynôme en la base $N^2$ dont les coefficients sont $c_i = a_i + b_i N$ : écrire le schéma de Horner récursivement sur la liste.

> [!INDICATION]
> Cas de base : liste vide. Étape : le premier couple contribue $(a + bN)$, le reste de la liste est multiplié par $N^2$ ; réduire modulo $w$ à chaque étape.

#### Solution
```ocaml
let rec hachage_liste w = function
  | [] -> 0
  | (a, b) :: q -> ((a + b * N) + N * N * hachage_liste w q) mod w
```

Vérification : pour $q = [(a_0,b_0); (a_1,b_1)]$, on obtient $(a_0 + b_0 N) + N^2 (a_1 + b_1 N) \bmod w = \sum_i (a_i + b_i N) N^{2i} \bmod w$. Le `mod w` à chaque étape maintient les valeurs petites. (Coquille de l'énoncé « $< N-1$ » lue « $< N$ ».)

> [!PIEGE]
> La base du polynôme est $N^2 = N \times N$, pas $N$ : le coefficient du couple d'indice $i$ est pondéré par $N^{2i}$.

### Q13
> [!INDICATION]
> Un record à trois champs ; `make_vect w []` alloue $w$ alvéoles vides.

#### Solution
```ocaml
let creer_table h w =
  { hache = h; donnees = make_vect w []; largeur = w }
```

### Q14
> [!INDICATION]
> Calculer l'alvéole `hache k`, puis tester si la clé `k` figure parmi les premières composantes des couples de cette alvéole (`mem1`, Q10).

#### Solution
```ocaml
let recherche t k =
  mem1 k t.donnees.(t.hache k)
```

### Q15
> [!INDICATION]
> Même alvéole ; renvoyer la valeur associée avec `assoc` (Q11).

#### Solution
```ocaml
let element t k =
  assoc k t.donnees.(t.hache k)
```

### Q16
> [!INDICATION]
> N'ajouter le couple `(k, e)` que si la clé est absente de l'alvéole ; l'ajout se fait en tête de liste, en $O(1)$.

#### Solution
```ocaml
let ajout t k e =
  let i = t.hache k in
  if not (mem1 k t.donnees.(i)) then
    t.donnees.(i) <- (k, e) :: t.donnees.(i)
```

> [!PIEGE]
> Sans le test d'absence, un ajout écraserait sémantiquement une ancienne valeur en créant un doublon de clé (deux couples de même clé dans l'alvéole), et `assoc` renverrait toujours la valeur la plus récente mais `recherche`/`suppression` deviendraient incohérentes.

### Q17
> [!INDICATION]
> Filtrer l'alvéole `hache k` en retirant le premier couple dont la première composante vaut `k` (fonction auxiliaire récursive).

#### Solution
```ocaml
let suppression t k =
  let i = t.hache k in
  let rec aux = function
    | [] -> []
    | (a, v) :: q -> if a = k then q else (a, v) :: aux q
  in
  t.donnees.(i) <- aux t.donnees.(i)
```

Si la clé est absente, l'alvéole est recopiée à l'identique.

### Q18
> [!INDICATION]
> Coût de la recherche = calcul du haché (O(1) par hypothèse) + parcours de l'alvéole $h_w(k)$. Quelle est l'espérance de la longueur de cette alvéole sous hachage uniforme simple ?

> [!INDICATION]
> Chaque clé stockée a probabilité $1/w$ d'être dans l'alvéole visée, indépendamment des autres : utiliser la linéarité de l'espérance avec des indicatrices.

#### Solution
Soit $L$ la longueur de l'alvéole $h_w(k)$ et $X_j$ l'indicatrice « la $j$-ème clé stockée est dans cette alvéole ». Sous hachage uniforme simple, $\Pr(X_j = 1) = 1/w$ indépendamment, donc par linéarité de l'espérance :

$$E[L] = \sum_{j=1}^{n} \Pr(X_j = 1) = n \times \frac{1}{w} = \alpha$$

Le coût moyen est $1 + E[L]$, d'où :

$$\boxed{O(1 + \alpha)}$$

### Q19
> [!INDICATION]
> Ici la clé cherchée est l'une des $n$ clés présentes, choisie uniformément : son alvéole contient au moins la clé elle-même. Combien d'autres clés y sont en espérance ?

> [!INDICATION]
> Conditionnellement au choix de la clé, chacune des $n-1$ autres clés est encore dans l'alvéole avec probabilité $1/w$.

#### Solution
L'alvéole de la clé choisie contient la clé elle-même (1) plus chacune des $n-1$ autres clés avec probabilité $1/w$ :

$$E[L] = 1 + \frac{n-1}{w} = 1 + \alpha - \frac{1}{w}$$

d'où un coût moyen de recherche fructueuse en :

$$\boxed{O(1 + \alpha)}$$

> [!PIEGE]
> Ne pas oublier la clé elle-même dans le compte (d'où le « 1 + »), et ne pas écrire $n/w$ au lieu de $(n-1)/w$ pour les autres clés.

### Q20
> [!INDICATION]
> Record dynamique : largeur initiale 1, taille 0, une seule alvéole vide (`make_vect 1 []`).

#### Solution
```ocaml
let creer_table_dyn h =
  { hache = h; taille = 0; donnees = make_vect 1 []; largeur = 1 }
```

### Q21
> [!INDICATION]
> Allouer un nouveau tableau de $w_2$ alvéoles vides, réinsérer chaque couple $(k,e)$ de l'ancienne table dans l'alvéole `hache w2 k`, puis remplacer `donnees` et `largeur`.

> [!INDICATION]
> Complexité : compter l'allocation ($w_2$), le parcours des anciennes alvéoles ($w$) et les réinsertions ($n$, haché en $O(1)$).

#### Solution
```ocaml
let rearrange_dyn t w2 =
  let new_data = make_vect w2 [] in
  for i = 0 to t.largeur - 1 do
    List.iter
      (fun (k, e) ->
        let j = t.hache w2 k in
        new_data.(j) <- (k, e) :: new_data.(j))
      t.donnees.(i)
  done ;
  t.donnees <- new_data ;
  t.largeur <- w2
```

**Complexité** :

$$\boxed{O(n + w + w_2)}$$

(allocation $O(w_2)$, parcours des $w$ alvéoles, $n$ réinsertions à haché constant ; `taille` inchangé).

> [!METHODE]
> Réarrangement d'une table de hachage : toujours réinsérer les couples un par un via la **nouvelle** fonction de hachage (avec la nouvelle largeur), jamais copier les alvéoles telles quelles.

### Q22
> [!INDICATION]
> Ajouter si la clé est absente, incrémenter `taille`, puis tester la condition de redimensionnement : si `taille > 3 * largeur`, réarranger sur `3 * largeur`.

#### Solution
```ocaml
let ajout_dyn t k e =
  let w = t.largeur in
  let i = t.hache w k in
  if not (mem1 k t.donnees.(i)) then begin
    t.donnees.(i) <- (k, e) :: t.donnees.(i) ;
    t.taille <- t.taille + 1 ;
    if t.taille > 3 * t.largeur then rearrange_dyn t (3 * t.largeur)
  end
```

Après redimensionnement sur $w_2 = 3w$, le facteur de remplissage $\alpha = n/w_2$ retombe à environ 1, ce qui garantit les coûts moyens $O(1+\alpha)$ ; une série de $p$ ajouts dans une table initialement vide prend un temps $O(p)$ (amorti, énoncé).

#### Compléments de cours — Parties II et III (listes, files, hachage)

**Tri par insertion.** `insertion x q` insère `x` dans la liste triée `q` à la première position où l'ordre le permet ; `tri_insertion` insère la tête dans le tri de la queue. Coût = somme des positions d'insertion : $O(n^2)$ au pire (liste décroissante), $O(n)$ au mieux (liste croissante) et sur une liste quasi triée (Q7–Q9).

**Listes de couples (mini-dictionnaire linéaire).** `mem1 x q` teste la présence de la clé, `assoc x q` renvoie la valeur du premier couple de clé `x` (Q10–Q11) ; ce sont ces fonctions qui implantent la recherche dans une alvéole.

**File à deux listes.** Le type `{mutable entree; mutable sortie}` implante une file : on enfile en tête de `entree`, on défile en tête de `sortie`, et quand `sortie` est vide on la remplace par `entree` renversée. Chaque élément bascule au plus une fois de `entree` vers `sortie` : $p$ opérations `enfiler`/`defiler` coûtent $O(p)$ au total, soit $O(1)$ amorti par opération (II.C).

**Tables de hachage de largeur fixée.** Une table est un tableau de $w$ alvéoles (listes de couples) ; la clé $k$ va dans l'alvéole $h(k)$. `creer_table`, `recherche`, `element`, `ajout` (sans doublon), `suppression` se ramènent à `mem1`/`assoc` et à une insertion/filtrage dans l'alvéole $h(k)$ (Q13–Q17).

**Hachage uniforme simple et facteur de remplissage.** Hypothèse : chaque clé a probabilité $1/w$ d'aller dans chaque alvéole, indépendamment. Avec $n$ clés stockées et $\alpha = n/w$ : recherche infructueuse en espérance $1 + n/w = 1 + \alpha$ (Q18) ; recherche fructueuse (clé uniforme parmi les présentes) en espérance $1 + (n-1)/w$ (Q19). Dans les deux cas : $O(1+\alpha)$.

**Tables dynamiques.** Pour garder $\alpha$ borné sans connaître $n$ à l'avance, on redimensionne : `rearrange_dyn t w2` réinsère les $n$ couples dans un tableau de $w_2$ alvéoles en $O(n + w + w_2)$ (Q21) ; `ajout_dyn` triple la largeur quand `taille > 3 * largeur` (Q22), ce qui garantit $p$ ajouts en $O(p)$ au total. Largeurs puissances de 3 bien adaptées à la famille `hachage_liste` avec $N = 16$.

## Partie IV — Résolution du jeu des robots

Dernière partie : on modélise le jeu par un graphe dont les sommets sont les positions des robots (Q23–Q24), puis on applique le parcours en largeur (algorithme 1) et on prouve ses propriétés (Q25–Q29). **Rappel de cours** : dans un graphe orienté $G = (S, A)$, le parcours en largeur (BFS) depuis $s_0$ maintient une file, un tableau de booléens « déjà vu » et un tableau de prédecesseurs $\pi$ ; il visite les sommets par distance croissante à $s_0$, d'où des plus courts chemins ; avec des listes d'adjacence sa complexité est $O(|S| + |A|)$.

### Q23
> [!INDICATION]
> Le robot principal a $N^2$ cases possibles. Les $p-1$ autres robots occupent des cases distinctes parmi les $N^2-1$ restantes : attention, la liste `autres_robots` est triée, donc l'ordre ne compte pas.

> [!INDICATION]
> Compter des combinaisons, pas des arrangements. Pour $p=4$, $N=16$ : calculer $256 \times \binom{255}{3}$.

#### Solution
Le robot principal occupe l'une des $N^2$ cases ; les $p-1$ autres robots occupent $p-1$ cases distinctes parmi les $N^2-1$ restantes, sans ordre (liste triée imposée) :

$$|S| = N^2 \binom{N^2 - 1}{p-1}$$

Pour $p = 4$, $N = 16$ :

$$\binom{255}{3} = \frac{255 \times 254 \times 253}{6} = 2\,731\,135$$

$$\boxed{|S| = 256 \times 2\,731\,135 = 699\,170\,560 \approx 7{,}0 \times 10^{8}}$$

> [!PIEGE]
> Erreur classique : compter $N^2 (N^2-1)(N^2-2)(N^2-3)$ (arrangements). La liste `autres_robots` étant triée, chaque configuration n'apparaît qu'une fois : ce sont des combinaisons.

### Q24
> [!INDICATION]
> Pour chaque robot (le principal, puis chaque autre de la liste), calculer ses 4 déplacements avec `deplacements_robots`, en passant la liste des positions des **autres** robots ; reconstruire le sommet en re-triant `autres_robots` avec `tri_insertion`.

> [!INDICATION]
> Pour déplacer un robot autre que le principal, la liste des autres robots est le robot principal suivi du reste de la liste. Au total : 4 déplacements × p robots = 4p sommets.

#### Solution
```ocaml
let sommets_accessibles s =
  let r = s.robot and autres = s.autres_robots in
  let depl x others = Array.to_list (deplacements_robots x others) in
  let depuis_principal =
    List.map
      (fun r' -> { robot = r'; autres_robots = tri_insertion autres })
      (depl r autres)
  in
  let rec aux = function
    | [] -> []
    | x :: q ->
        let suite =
          List.map
            (fun x' -> { robot = r; autres_robots = tri_insertion (x' :: q) })
            (depl x (r :: q))
        in
        suite @ aux q
  in
  depuis_principal @ aux autres
```

La fonction renvoie $4p$ sommets ; certains peuvent être égaux à `s` (mouvement bloqué). La liste `autres_robots` est re-triée pour respecter la représentation canonique : l'égalité structurelle de Caml fait alors de deux sommets « égaux » la même clé, hachée par `hachage_liste` sur la liste `robot :: autres_robots`.

> [!PIEGE]
> Oublier de re-trier `autres_robots` après le déplacement d'un autre robot : deux sommets identiques auraient des listes dans des ordres différents, donc des hachés différents — le dictionnaire les compterait deux fois.

### Q25
> [!INDICATION]
> Montrer que la file reste finie : un sommet ne peut être enfilé qu'au moment où son booléen passe de faux à vrai, et ce booléen ne change qu'une fois.

> [!INDICATION]
> Chaque tour de la boucle principale défile un élément ; la boucle interne est finie. Conclure sur le nombre maximal de tours.

#### Solution
Lorsqu'un sommet $s'$ est marqué (`b_s' <- vrai`), il est immédiatement enfilé ; comme son booléen ne repasse jamais à faux, **chaque sommet est enfilé au plus une fois**. La file contient donc au plus $|S|$ éléments, et chaque tour de la boucle `tant que` en défile un : au plus $|S|$ tours, la boucle interne parcourant un nombre fini de voisins. L'algorithme termine. (Note de lecture : `b_s0 <- vrai` se comprend après l'initialisation de tous les `b_s` à faux.)

> [!METHODE]
> Pour la terminaison d'un parcours de graphe : l'argument clé est « chaque sommet entre dans la file au plus une fois ».

### Q26
> [!INDICATION]
> Récurrence sur la longueur $k$ du chemin de $s_0$ à $s$ : au rang $k+1$, le prédécesseur $s'$ du chemin est marqué, donc enfilé, donc défilé ; que se passe-t-il alors pour $s$ ?

#### Solution
Récurrence sur $k$ : tout sommet $s$ relié à $s_0$ par un chemin de longueur $k$ est marqué à la fin.

- $k = 0$ : $s = s_0$, marqué à l'initialisation.
- Hérédité : soit $s_0 \to \dots \to s' \to s$ un chemin de longueur $k+1$. Par hypothèse de récurrence, $s'$ est marqué, donc enfilé, donc (terminaison, Q25) défilé ; lors du défilage de $s'$, si $b_s$ est encore faux, la boucle interne pose `b_s <- vrai` (et `π_s <- s'`). Dans tous les cas $b_s$ vaut vrai à la fin.

Ainsi tout sommet pour lequel il existe un chemin de $s_0$ à $s$ est visité.

### Q27
> [!INDICATION]
> Partir de $s$ et suivre $\pi$ : pourquoi cette chaîne aboutit-elle à $s_0$ en un nombre fini d'étapes, et pourquoi chaque couple $(\pi(s'), s')$ est-il un arc ?

#### Solution
Pour un sommet marqué $s$, la chaîne $s, \pi(s), \pi(\pi(s)), \dots$ remonte vers des sommets défilés de plus en plus tôt (car $\pi(s')$ est défilé avant que $s'$ ne soit marqué) ; elle aboutit donc au point fixe $s_0$ ($\pi(s_0) = s_0$) en un nombre fini d'étapes. En renversant, on obtient $s_0 = u_0, u_1, \dots, u_m = s$ avec $(u_j, u_{j+1})$ arc pour tout $j$ : c'est un **chemin de $s_0$ à $s$**, obtenu en suivant les prédecesseurs de $s$ jusqu'à $s_0$ puis en renversant.

### Q28
> [!INDICATION]
> Montrer que les sommets sont défilés par distance croissante à $s_0$ : invariant sur le contenu de la file (sommets de distance $d$, puis de distance $d+1$).

> [!INDICATION]
> Quand on marque $s'$ en défilant $s$ de distance $d$, quelle est la distance de $s'$ ? En déduire la distance de $\pi(s)$, puis la longueur du chemin de Q27.

#### Solution
Invariant : la file contient, dans l'ordre, des sommets de distance $d$ puis éventuellement $d+1$, avec $d$ croissant (vrai initialement : file = $[s_0]$, $d=0$). En défilant $s$ de distance $d$, un voisin $s'$ non marqué vérifie $d(s') = d+1$ (car $d(s') > d$ sinon $s'$ serait déjà marqué, et le chemin par $s$ donne $d(s') \le d+1$) ; enfilé en fin de file, $s'$ préserve l'invariant. Donc $\pi(s)$ est à distance $d(s)-1$, et le chemin reconstruit en Q27 a exactement $d(s)$ arcs : c'est un **plus court chemin** de $s_0$ à $s$. Le BFS fournit donc une solution en nombre minimal de coups.

> [!METHODE]
> BFS = distances croissantes : la file FIFO garantit que les sommets sont traités par distance croissante, d'où l'optimalité des chemins reconstruits via $\pi$. C'est le cœur des Q26–Q28.

### Q29
> [!INDICATION]
> Compter : chaque sommet défilé une fois (coût des opérations de file, de `b`, de `π`) ; chaque arc parcouru une fois grâce aux listes d'adjacence.

#### Solution
Chaque sommet est défilé au plus une fois : opérations de file et accès à `b`, `π` en $O(1)$ par sommet, soit $O(|S|)$. Pour chaque sommet défilé $s$, la boucle interne parcourt tous ses voisins ; au total chaque arc est examiné une fois, soit $O(|A|)$. D'où :

$$\boxed{O(|S| + |A|)}$$

En remplaçant `b` et `π` par un dictionnaire en table de hachage dynamique (clé = sommet, élément = prédecesseur $\pi(s)$ ; le test `b_s'` devient la présence de la clé $s'$), le parcours en largeur du graphe du jeu donne une solution optimale, en mémoire linéaire en le nombre de sommets visités.

#### Compléments de cours — Partie IV (graphe du jeu et parcours en largeur)

**Graphe du jeu.** Un sommet est un record `{robot; autres_robots}` avec la liste triée ; les arcs vont d'une configuration à celles obtenues par un mouvement licite de l'un des $p$ robots (4p successeurs, Q24). Nombre de sommets : $N^2 \binom{N^2-1}{p-1}$, soit 699 170 560 pour $N=16$, $p=4$ (Q23) — d'où l'intérêt d'une structure de dictionnaire efficace (partie III).

**Parcours en largeur (BFS).** Depuis $s_0$ : file initialisée avec $s_0$, booléens « vu », prédecesseurs $\pi$. Tant que la file est non vide, on défile $s$ et pour chaque voisin $s'$ non vu on pose `vu`, `π_s' <- s`, et on enfile $s'$. Propriétés : terminaison car chaque sommet est enfilé au plus une fois (Q25) ; tout sommet accessible est marqué (récurrence sur la longueur du chemin, Q26) ; le chemin remontant via $\pi$ jusqu'à $s_0$ est un chemin valide (Q27) ; les sommets sont défilés par distance croissante, donc ce chemin est un plus court chemin (Q28). Complexité $O(|S| + |A|)$ avec des listes d'adjacence et des opérations en $O(1)$ (Q29).

**Implantation « grande échelle ».** Les tableaux `b` et `π`, indexés par des sommets en nombre considérable, sont remplacés par un dictionnaire (table de hachage dynamique) dont la clé est le sommet (haché via `hachage_liste` sur `robot :: autres_robots`) et la valeur le prédecesseur. La recherche « $s'$ déjà vu ? » devient un test de présence de clé en $O(1+\alpha)$ en espérance.

## Bilan

**Méthodes à retenir** :

- Dichotomie dans un tableau trié : invariant d'encadrement $t.(g) \le a < t.(d+1)$, complexité $O(\log n)$ (Q1) ; déplacements « ricochet » = arrêt à la première ligne de séparation obstacle, bords 0 et $N$ toujours présents (Q2–Q4) ;
- Tri par insertion : coût = somme des positions d'insertion, $O(n^2)$ au pire, $O(n)$ au mieux ou quasi trié (Q7–Q9) ; listes de couples `mem1`/`assoc` (Q10–Q11) ; file à deux listes, $O(1)$ amorti (II.C) ;
- Tables de hachage : alvéole $h(k)$, opérations via `mem1`/`assoc` (Q13–Q17) ; hachage polynomial en base $N^2$ (Q12) ; espérance $O(1+\alpha)$ sous hachage uniforme simple, recherche infructueuse $E[L] = n/w$ et fructueuse $E[L] = 1 + (n-1)/w$ (Q18–Q19) ; tables dynamiques, réarrangement en $O(n+w+w_2)$ et redimensionnement ×3 (Q20–Q22) ;
- Graphe du jeu : $N^2 \binom{N^2-1}{p-1}$ sommets (Q23), 4p successeurs par sommet avec liste ré-triée (Q24) ; BFS : terminaison, correction, chemin par $\pi$, optimalité (distances croissantes), complexité $O(|S|+|A|)$ (Q25–Q29) ; dictionnaire par table de hachage dynamique pour remplacer `b` et `π`.

**Pré-requis à revoir** : dichotomie et analyse de complexité (log, $n^2$, exponentielle, amortie) ; listes Caml et récursivité ; espérance et linéarité ; hachage (hypothèse uniforme simple, facteur de remplissage) ; graphes, listes d'adjacence, parcours en largeur et plus courts chemins.

**Questions classiques transposables à d'autres sujets** : Q1 (dichotomie), Q2 (modélisation par lignes de séparation), Q6 (coût de l'énumération brute $O((4p)^k)$), Q9 (coûts du tri par insertion), Q18–Q19 (espérance sous hachage uniforme simple), Q21 (réarrangement), Q23 (dénombrement avec liste triée = combinaisons), Q25–Q29 (théorèmes du BFS).

**Limites** : les figures 1, 2 et 4 de la source texte sont illisibles (extraction sans OCR) ; aucune question n'y fait appel — la représentation des obstacles (figure 3) et les directions cardinales figurent en clair dans le texte. Rien n'a été inventé ; les choix non tranchés par l'énoncé (exception de Q11, lecture de l'algorithme 1) sont signalés dans les solutions.
