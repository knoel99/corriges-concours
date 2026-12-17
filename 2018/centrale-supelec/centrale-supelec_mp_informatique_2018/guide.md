# Centrale-Supélec MP — Informatique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6017c6e18c1b72f6a989d2c170a0ff2d028d986a#diff-9cd5a73dc39afc31b82f5925f474b85444bb7b59dd7cc03c84b85caa1454cc48) |

## Présentation du sujet

Épreuve d'informatique de l'option informatique du concours Centrale-Supélec, filière MP, session 2018 : **4 heures, calculatrices autorisées**, langage imposé **Caml**. Le sujet (6 pages), « Étude du jeu Ricochet Robots », part d'un jeu de société : sur un plateau de 16 × 16 cases muni de murs et de 4 robots, un robot se déplace en ligne droite dans une direction cardinale jusqu'à rencontrer un obstacle (mur ou autre robot) ; le but est de trouver le nombre minimal de coups amenant un robot donné sur une case cible.

**Découpage et notions mobilisées** — quatre parties, 29 questions :

- **Partie I — Déplacement d'un robot dans une grille (Q1–Q6)** : représentation des obstacles par deux tableaux de lignes d'obstacles (les bords 0 et 16 sont des obstacles), recherche dichotomique dans un tableau trié, calcul des 4 cases atteintes depuis chaque case, prise en compte des autres robots comme obstacles mobiles, et complexité de l'énumération brute des suites de coups. Notions : tableaux Caml, dichotomie, complexité logarithmique vs exponentielle ;
- **Partie II — Quelques fonctions utilitaires (Q7–Q11)** : tri par insertion et son coût, fonctions `mem1`/`assoc` sur les listes de couples, rappel de la file à deux listes au coût amorti O(1). Notions : listes chaînées, récursivité, complexité au pire/meilleur cas, analyse amortie ;
- **Partie III — Tables de hachage (Q12–Q22)** : famille de fonctions de hachage polynomiale en base $N^2$, tables de largeur fixée (création, recherche, élément, ajout, suppression), espérance de complexité sous l'hypothèse de hachage uniforme simple (facteur de remplissage $\alpha = n/w$), puis tables dynamiques avec réarrangement sur des largeurs puissances de 3. Notions : dictionnaires, hachage, espérance, redimensionnement ;
- **Partie IV — Résolution du jeu (Q23–Q29)** : graphe orienté dont les sommets sont les positions des robots, décompte des sommets, génération des successeurs, puis parcours en largeur : terminaison, correction, reconstruction du chemin par les prédécesseurs, optimalité, complexité $O(|S| + |A|)$. Notions : graphes, parcours en largeur, plus courts chemins.

**Difficulté et gestion du temps** : 4 h pour 29 questions, soit environ 8 minutes par question — il faut avancer sans s'arrêter. Les questions de code courtes et sûres (Q7–Q8, Q10–Q11, Q13–Q17, Q20–Q22) rapportent vite des points ; les calculs d'espérance (Q18–Q19) demandent de préciser ce que l'on compte. Pour le parcours en largeur (Q25–Q28), il faut justifier l'ordre des visites. **Questions abordables à ne pas manquer** : Q1–Q2 (dichotomie classique), Q7–Q11 (listes), Q13–Q17 (hachage, code mécanique), Q23 (dénombrement), Q25–Q29 (cours sur le BFS).

Les programmes sont écrits en OCaml. Pour reprendre les types et les fonctions du sujet, on utilise les définitions suivantes après les tableaux d'obstacles de la figure 3. La variable globale `taille_grille` représente $N$. On suppose les types `table_hachage`, `table_dyn` et `sommet` déclarés au moment où le sujet les introduit.

```ocaml
type 'a vect = 'a array
let copy_vect = Array.copy
let make_vect = Array.make
let taille_grille = Array.length obstacles_lignes
```

## Partie I — Déplacement d'un robot dans une grille

Cette partie fait calculer les déplacements d'un robot dans une grille munie de murs, d'abord seul (Q1–Q3), puis en présence des autres robots (Q4–Q5), et évalue l'approche brutale par énumération (Q6).

**Rappel de cours** : les cases sont numérotées par des couples $(a,b) \in \llbracket 0, N-1 \rrbracket^2$ (ligne, colonne).

Les lignes de séparation (horizontales et verticales) sont numérotées dans $\llbracket 0, N \rrbracket$, la case $(a,b)$ étant délimitée par les verticales $b$ et $b+1$ et les horizontales $a$ et $a+1$. Une recherche dichotomique dans un tableau trié maintient un invariant d'encadrement et progresse en divisant l'intervalle par deux.

### Q1
> [!INDICATION]
> Tableau strictement croissant et recherche de l'indice encadrant $a$ : penser « recherche dichotomique ».

> [!INDICATION]
> Maintenir deux indices $g < d$ tels que $t.(g) \le a < t.(d)$. Quelle valeur doit prendre $d-g$ pour que la réponse soit connue ?

#### Solution
Posons `n = Array.length t`. Les hypothèses imposent $n \ge 2$. On initialise `g = 0` et `d = n - 1`, ce qui donne l'invariant

$$t.(g) \le a < t.(d).$$

Tant que $d-g>1$, le milieu $m=\lfloor(g+d)/2\rfloor$ vérifie $g<m<d$. On compare alors `t.(m)` à `a`.

Si $t.(m)\le a$, on remplace $g$ par $m$. Sinon, on remplace $d$ par $m$.

L'encadrement est conservé et l'écart diminue strictement. À la sortie, $d=g+1$, donc $g$ est l'unique indice cherché par stricte croissance du tableau.

```ocaml
let dichotomie (a : int) t =
  let n = Array.length t in
  let g = ref 0 and d = ref (n - 1) in
  while !d - !g > 1 do
    let m = (!g + !d) / 2 in
    if t.(m) <= a then g := m else d := m
  done ;
  !g
```

Si l'écart $d-g$ vaut $h$ avant un tour, il vaut au plus $\lceil h/2\rceil$ ensuite. Il y a donc au plus $\lceil\log_2(n-1)\rceil$ tours de coût constant. La complexité en temps est

$$\boxed{O(\log n)}$$

> [!METHODE]
> Dichotomie sur tableau trié : toujours poser l'invariant d'encadrement avant d'écrire la boucle, et vérifier qu'il est initialisable, conservé, et qu'il implique le résultat en sortie.

### Q2
> [!INDICATION]
> Sur la ligne $a$, repérer les deux murs qui encadrent la case de colonne $b$. Faire de même sur la colonne pour les déplacements verticaux.

> [!INDICATION]
> Réutiliser `dichotomie`. De quel côté d'une ligne de séparation se trouve la dernière case accessible quand on avance vers l'est ?

#### Solution
Par convention (énoncé), `obstacles_lignes.(a)` est le tableau trié des lignes **verticales** avec obstacle sur la ligne $a$, et `obstacles_colonnes.(b)` celui des lignes **horizontales** avec obstacle sur la colonne $b$ ; $0$ et $N$ y figurent toujours (bords).

On note `lig = obstacles_lignes.(a)` et `col = obstacles_colonnes.(b)`. Les indices `i = dichotomie b lig` et `j = dichotomie a col` repèrent les murs qui encadrent le robot. On obtient les cases suivantes.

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
  let m = Array.make_matrix taille_grille taille_grille [||] in
  for a = 0 to taille_grille - 1 do
    for b = 0 to taille_grille - 1 do
      m.(a).(b) <- deplacements_grille (a, b)
    done
  done ;
  m

let mat_deplacements = matrice_deplacements ()
```

**Complexité de création** : $N^2$ cases, chacune en $O(\log N)$ (deux dichotomies) :

$$\boxed{O(N^2 \log N) \ \text{en temps}, \quad O(N^2) \ \text{en mémoire}}$$

### Q4
> [!INDICATION]
> Examiner les cases du trajet du robot en $(a,b)$. Que se passe-t-il si le robot en $(c,d)$ occupe exactement la case d'arrivée prévue ?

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

Le trajet à tester exclut la case de départ et inclut la case d'arrivée. Si le robot est déjà contre un obstacle, le test de la direction concernée échoue. Par exemple, $y_0=b$ rend $y_0\le d<b$ faux. Si plusieurs robots bloquent la même direction, les applications successives ne gardent que le bloqueur le plus proche, car la condition compare à la case courante.

> [!METHODE]
> Un robot ne raccourcit le trajet que s'il se trouve sur celui-ci. On s'arrête alors sur la case qui le précède immédiatement.

### Q5
> [!INDICATION]
> Quelle partie de la matrice faut-il copier pour que les appels successifs à `modif` laissent le calcul initial intact ?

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

En parcourant l'arbre des suites, on calcule chaque position à partir de celle de son préfixe en temps constant pour quatre robots, grâce à Q5. Le temps total est donc **$O(16^k)$**. Avec $p$ robots, l'arbre compte $O((4p)^k)$ nœuds.

Si l'on recopie ou rejoue séparément chaque suite de longueur $k$, le temps passe à $O(k\,16^k)$. Stocker toutes ces suites sans partager leurs préfixes occupe aussi $O(k\,16^k)$ cases mémoire.

#### Compléments de cours — Partie I (dichotomie et déplacements)

**Recherche dichotomique.** Dans un tableau strictement croissant, on maintient l'encadrement $t.(g) \le a < t.(d)$. On remplace l'une des bornes par l'indice médian tant qu'elles ne sont pas consécutives. On obtient l'indice recherché en $O(\log n)$ comparaisons (Q1).

**Représentation des obstacles.** Les murs sont des segments de lignes de séparation : un obstacle vertical sur la ligne $a$ est repéré par le numéro de sa ligne verticale, un obstacle horizontal sur la colonne $b$ par le numéro de sa ligne horizontale. Les bords du plateau (lignes 0 et $N$) sont toujours présents, ce qui garantit l'existence des indices dans les dichotomies (Q2).

**Déplacement « ricochet ».** Seules les lignes portant un obstacle sur le trajet comptent. Vers l'ouest, la colonne d'arrivée est le plus grand indice de mur vertical inférieur ou égal à $b$ sur la ligne $a$. Vers l'est, on retranche 1 à l'indice du premier mur vertical strictement à droite.

On raisonne de même au nord et au sud avec les murs horizontaux de la colonne $b$. Si un mur borde déjà la case dans la direction choisie, le robot reste en $(a,b)$. Un autre robot sur le trajet l'arrête une case avant lui (Q2, Q4).

**Coûts.** `deplacements_grille` : $O(\log N)$ ; `matrice_deplacements` : $O(N^2 \log N)$ en temps, $O(N^2)$ en mémoire (Q3).

L'énumération de toutes les suites de $k$ coups avec $p$ robots visite $O((4p)^k)$ nœuds, $O(16^k)$ pour $p = 4$ (Q6).

## Partie II — Quelques fonctions utilitaires

Cette partie fournit les briques de base utilisées ensuite : tri par insertion (Q7–Q9), listes de couples (Q10–Q11), et rappelle la file à deux listes (II.C, sans question). **Rappel de cours** : une liste chaînée Caml se parcourt récursivement (`[]` et `x :: q`) ; l'insertion choisit la première position qui respecte l'ordre croissant ; une liste de couples `(clé, valeur)` se traite comme une liste avec `mem1`/`assoc` ; une file à deux listes (`entree`, `sortie`) a un coût amorti $O(1)$ par opération car chaque élément bascule au plus une fois de `entree` vers `sortie`.

### Q7
> [!INDICATION]
> Comparer `x` à la tête de la liste triée. Dans quel cas peut-on conserver toute cette liste comme suffixe ?

#### Solution
```ocaml
let rec insertion x = function
  | [] -> [x]
  | y :: q -> if x <= y then x :: y :: q else y :: insertion x q
```

On insère `x` devant le premier élément supérieur ou égal à `x`. S'il n'en existe aucun, on ajoute `x` en fin de liste. Comme `q` est triée, ces deux opérations préservent l'ordre croissant.

### Q8
> [!INDICATION]
> Si la queue est déjà triée par un appel récursif, comment réutiliser Q7 pour traiter la tête ?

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
> Si l'on retire l'élément exceptionnel, la liste est triée. Combien d'éléments déjà insérés un autre élément peut-il alors dépasser ?

#### Solution
- **Pire cas** — Pour une liste strictement décroissante, les insertions se font de droite à gauche, toujours en fin de liste. À la $i$-ème insertion, on compare la valeur aux $i-1$ éléments déjà insérés. Le nombre de comparaisons est $\sum_{i=1}^{n}(i-1)=n(n-1)/2$, d'où la complexité

$$\boxed{O(n^2)}$$

- **Meilleur cas** : liste déjà croissante ; chaque insertion s'arrête au premier élément en $O(1)$ :

$$\boxed{O(n)}$$

- Si tous les éléments sauf peut-être un sont dans l'ordre croissant, l'insertion de l'élément exceptionnel peut coûter $O(n)$. Chaque autre élément est inférieur ou égal à tous ceux qui le suivent dans la liste initiale, sauf éventuellement cet élément exceptionnel. Il ne dépasse donc qu'un élément au plus lors de son insertion, pour un coût $O(1)$. Le coût total reste **$O(n)$**.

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

## Partie III — Tables de hachage

On construit une fonction de hachage puis un dictionnaire à alvéoles. L'étude du coût moyen des recherches explique l'intérêt de faire varier la largeur de la table.

### Q12
> [!INDICATION]
> La somme $\sum_{i=0}^{p-1} (a_i + b_i N) N^{2i}$ est un polynôme en la base $N^2$ dont les coefficients sont $c_i = a_i + b_i N$ : écrire le schéma de Horner récursivement sur la liste.

> [!INDICATION]
> Comparer le poids d'un couple dans la liste complète et dans sa queue. À quel moment peut-on réduire le résultat modulo $w$ ?

#### Solution
```ocaml
let rec hachage_liste w = function
  | [] -> 0
  | (a, b) :: q ->
      let n = taille_grille in
      ((a + b * n) + n * n * hachage_liste w q) mod w
```

Le premier couple contribue $a+bN$. Dans la queue, les indices diminuent de 1. Multiplier son haché par $N^2$ rétablit donc les bonnes puissances, et la réduction modulo $w$ à chaque étape conserve le reste final. (Coquille de l'énoncé « $< N-1$ » lue « $< N$ ».)

> [!PIEGE]
> Le polynôme s'évalue en $N$. Comme on traite deux coordonnées par appel, le décalage d'un couple multiplie le poids par $N^2$.

### Q13
> [!INDICATION]
> Quel contenu initial donner à chacune des $w$ alvéoles pour que la table soit vide ?

#### Solution
```ocaml
let creer_table h w =
  { hache = h; donnees = make_vect w []; largeur = w }
```

### Q14
> [!INDICATION]
> Calculer l'alvéole d’indice `t.hache k`, puis tester si la clé `k` figure parmi les premières composantes des couples de cette alvéole (`mem1`, Q10).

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
> Quel test doit précéder l'insertion en tête de liste pour que deux ajouts de la même clé préservent sa première valeur ?

#### Solution
```ocaml
let ajout t k e =
  let i = t.hache k in
  if not (mem1 k t.donnees.(i)) then
    t.donnees.(i) <- (k, e) :: t.donnees.(i)
```

> [!PIEGE]
> En cas de doublon, `assoc` renverrait la valeur la plus récente. Supprimer la première occurrence ferait alors réapparaître l'ancienne valeur.

### Q17
> [!INDICATION]
> Filtrer l'alvéole d’indice `t.hache k` en retirant le premier couple dont la première composante vaut `k` (fonction auxiliaire récursive).

#### Solution
```ocaml
let suppression t k =
  let i = t.hache k in
  let rec aux = function
    | [] -> []
    | (a, v) :: q -> if a = k then q else (a, v) :: aux q
  in
  if mem1 k t.donnees.(i) then
    t.donnees.(i) <- aux t.donnees.(i)
```

Si la clé est absente, `mem1` évite toute réécriture de l'alvéole. Sinon, `aux` retire l'unique couple de clé `k`.

### Q18
> [!INDICATION]
> Coût de la recherche = calcul du haché (O(1) par hypothèse) + parcours de l'alvéole $h_w(k)$. Quelle est l'espérance de la longueur de cette alvéole sous hachage uniforme simple ?

> [!INDICATION]
> Chaque clé stockée a probabilité $1/w$ d'être dans l'alvéole visée, indépendamment des autres : utiliser la linéarité de l'espérance avec des indicatrices.

#### Solution
La clé étant absente, on examine les $L$ couples de l'alvéole $h_w(k)$. Soit $X_j$ l'indicatrice de l'événement « la $j$-ème clé stockée est dans cette alvéole ».

Sous hachage uniforme simple, $\Pr(X_j=1)=1/w$. Comme $L$ est la somme des indicatrices, la linéarité de l'espérance donne

$$\begin{aligned}
E[L] &= \sum_{j=1}^{n} E[X_j] \\
     &= \frac{n}{w} \\
     &= \alpha.
\end{aligned}$$

Le hachage prend un temps constant par hypothèse. En comptant une comparaison de clés en temps constant, le coût moyen est donc en $O(1+E[L])$, soit

$$\boxed{O(1 + \alpha)}$$

### Q19
> [!INDICATION]
> Ici la clé cherchée est l'une des $n$ clés présentes, choisie uniformément : son alvéole contient au moins la clé elle-même. Combien d'autres clés y sont en espérance ?

> [!INDICATION]
> Conditionnellement au choix de la clé, chacune des $n-1$ autres clés est encore dans l'alvéole avec probabilité $1/w$.

#### Solution
Soit $L$ la longueur de l'alvéole de la clé choisie uniformément parmi les $n$ clés présentes. Cette alvéole contient nécessairement la clé choisie. Par indépendance, chacune des $n-1$ autres clés s'y trouve avec probabilité $1/w$. La linéarité de l'espérance donne

$$E[L] = 1 + \frac{n-1}{w}.$$

La recherche s'arrête au rang $R$ de la clé dans son alvéole. Pour une table donnée, une fois l'alvéole fixée, les rangs de $1$ à $L$ sont équiprobables. Leur moyenne vaut $(L+1)/2$. En faisant la moyenne sur les alvéoles choisies et les hachages, on obtient

$$\begin{aligned}
E[R] &= \frac{E[L]+1}{2} \\
     &= 1+\frac{n-1}{2w}.
\end{aligned}$$

En incluant le hachage, la recherche fructueuse a donc un coût moyen en

$$\boxed{O(1 + \alpha)}$$

> [!PIEGE]
> La longueur de l'alvéole compte toutes les clés qui s'y trouvent. Le parcours s'arrête dès qu'il rencontre la clé cherchée. Si deux clés sont seules dans la même alvéole, on fait une ou deux comparaisons, soit $1{,}5$ en moyenne.

### Q20
> [!INDICATION]
> Quels champs décrivent le nombre de clés et le nombre d'alvéoles ? Ces deux nombres sont-ils égaux au départ ?

#### Solution
```ocaml
let creer_table_dyn h =
  { hache = h; taille = 0; donnees = make_vect 1 []; largeur = 1 }
```

### Q21
> [!INDICATION]
> Les clés d'une même alvéole restent-elles regroupées si l'on change de largeur ? Pour chaque couple, déterminer quel argument passer à `t.hache`.

> [!INDICATION]
> Complexité : compter l'allocation ($w_2$), le parcours des anciennes alvéoles ($w$) et les réinsertions ($n$, haché en $O(1)$).

#### Solution
```ocaml
let rearrange_dyn t w2 =
  let nouvelles = make_vect w2 [] in
  for i = 0 to t.largeur - 1 do
    List.iter
      (fun (k, e) ->
        let j = t.hache w2 k in
        nouvelles.(j) <- (k, e) :: nouvelles.(j))
      t.donnees.(i)
  done ;
  t.donnees <- nouvelles ;
  t.largeur <- w2
```

**Complexité** :

$$\boxed{O(n + w + w_2)}$$

L'allocation coûte $O(w_2)$. On visite les $w$ anciennes alvéoles et on réinsère les $n$ couples en tête de liste, en temps constant par couple puisque le hachage est supposé de coût constant. Le champ `taille` reste inchangé.

> [!METHODE]
> Réarrangement d'une table de hachage : toujours réinsérer les couples un par un via la **nouvelle** fonction de hachage (avec la nouvelle largeur), jamais copier les alvéoles telles quelles.

### Q22
> [!INDICATION]
> À quel moment faut-il tester le seuil de remplissage ? Distinguer une clé déjà présente de celle qui fait franchir le seuil.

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

Au premier dépassement du seuil, la taille vaut $3w+1$. La nouvelle largeur est $3w$, donc le facteur de remplissage devient

$$\alpha' = 1 + \frac{1}{3w} > 1.$$

Il reste ainsi borné par 3 après chaque opération. L'ajout qui déclenche le réarrangement coûte $O(w)$ d'après Q21. Sous l'hypothèse de l'énoncé d'un coût $O(1+\alpha)$ hors réarrangement, les $p$ ajouts à partir d'une table vide coûtent au total $O(p)$, soit $O(1)$ amorti par ajout.

#### Compléments de cours — Parties II et III (listes, files, hachage)

**Tri par insertion.** `insertion x q` insère `x` dans la liste triée `q` à la première position où l'ordre le permet ; `tri_insertion` insère la tête dans le tri de la queue. Coût = somme des positions d'insertion : $O(n^2)$ au pire (liste décroissante), $O(n)$ au mieux (liste croissante) et sur une liste quasi triée (Q7–Q9).

**Listes de couples (mini-dictionnaire linéaire).** `mem1 x q` teste la présence de la clé, `assoc x q` renvoie la valeur du premier couple de clé `x` (Q10–Q11) ; ce sont ces fonctions qui implantent la recherche dans une alvéole.

**File à deux listes.** On enfile en tête de `entree` et on défile en tête de `sortie`. Pour défiler quand `sortie` est vide, on y transfère `entree` en ordre inverse et on vide `entree`. Chaque élément bascule au plus une fois. À partir d'une file vide, $p$ opérations licites coûtent $O(p)$ au total, soit $O(1)$ amorti par opération (II.C).

**Tables de hachage de largeur fixée.** Une table est un tableau de $w$ alvéoles (listes de couples) ; la clé $k$ va dans l'alvéole $h(k)$. `creer_table` initialise les alvéoles vides. `recherche`, `element`, `ajout` (sans doublon), `suppression` se ramènent à `mem1`/`assoc` et à une insertion/filtrage dans l'alvéole $h(k)$ (Q13–Q17).

**Hachage uniforme simple et facteur de remplissage.** Chaque clé est hachée uniformément et indépendamment des autres. Avec $n$ clés stockées et $\alpha=n/w$, on effectue en moyenne $\alpha$ comparaisons pour une clé absente (Q18) et $1+(n-1)/(2w)$ pour une clé présente choisie uniformément (Q19). Avec le hachage, le coût moyen est dans les deux cas en $O(1+\alpha)$.

**Tables dynamiques.** Pour garder $\alpha$ borné sans connaître $n$ à l'avance, `rearrange_dyn t w2` réinsère les couples dans un tableau de $w_2$ alvéoles en $O(n+w+w_2)$ (Q21). La fonction `ajout_dyn` triple la largeur quand `taille > 3 * largeur` (Q22).

Sous l'hypothèse de coût de Q22, $p$ ajouts à partir d'une table vide coûtent $O(p)$ au total. Le choix de puissances de 3 pour $N=16$ est une heuristique de l'énoncé.

## Partie IV — Résolution du jeu des robots

Dernière partie : on modélise le jeu par un graphe dont les sommets sont les positions des robots (Q23–Q24), puis on applique le parcours en largeur (algorithme 1) et on prouve ses propriétés (Q25–Q29). **Rappel de cours** : dans un graphe orienté $G = (S, A)$, le parcours en largeur (BFS) depuis $s_0$ maintient une file, un tableau de booléens « déjà vu » et un tableau de prédécesseurs $\pi$ ; il visite les sommets par distance croissante à $s_0$, d'où des plus courts chemins ; avec des listes d'adjacence sa complexité est $O(|S| + |A|)$.

### Q23
> [!INDICATION]
> Commencer par placer le robot principal. Quel rôle joue le tri imposé à la liste des positions restantes ?

> [!INDICATION]
> Si l'on permute deux robots secondaires, obtient-on un nouveau sommet ? En déduire le type de dénombrement à utiliser.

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
> Pour chaque robot, distinguer les positions qui bloquent son mouvement de celles qui figureront dans le champ `autres_robots` après son déplacement.

> [!INDICATION]
> Quand on traite le robot `x` dans `x :: q`, où retrouver les robots déjà traités ? Penser à conserver la liste initiale.

#### Solution
```ocaml
let sommets_accessibles s =
  let r = s.robot and autres = s.autres_robots in
  let depl x obstacles = Array.to_list (deplacements_robots x obstacles) in
  let depuis_principal =
    List.map
      (fun r' -> { robot = r'; autres_robots = autres })
      (depl r autres)
  in
  let rec aux = function
    | [] -> []
    | x :: q ->
        let fixes = List.filter (fun y -> y <> x) autres in
        let suite =
          List.map
            (fun x' -> { robot = r; autres_robots = insertion x' fixes })
            (depl x (r :: fixes))
        in
        suite @ aux q
  in
  depuis_principal @ aux autres
```

Les positions sont distinctes. Le filtre appliqué à `autres` retire donc uniquement `x`, y compris quand on a déjà parcouru plusieurs robots. La liste `fixes` reste triée. Le robot principal fait obstacle au déplacement de `x`, puis `insertion` (Q7) replace la nouvelle position parmi les robots secondaires.

Chaque robot fournit quatre sommets, soit $4p$ au total. Un mouvement bloqué redonne `s`. Pour hacher un sommet, on peut appliquer `hachage_liste` à `robot :: autres_robots`.

> [!PIEGE]
> Sans le tri, deux listes décrivant les mêmes positions dans des ordres différents seraient des clés distinctes pour l'égalité structurelle de Caml, même si leurs hachés coïncidaient.

### Q25
> [!INDICATION]
> Borner le nombre total de passages dans la file. Vérifier dans quel ordre il faut initialiser les booléens et marquer le sommet de départ.

> [!INDICATION]
> Chaque tour de la boucle principale défile un élément ; la boucle interne est finie. Conclure sur le nombre maximal de tours.

#### Solution
Dans l'ordre imprimé de l'algorithme 1, l'initialisation à faux efface le marquage de $s_0$. Seul $s_0$ peut alors être enfilé deux fois, donc même cette version termine après au plus $|S|+1$ défilements. Mais si aucun arc ne revient à $s_0$, ce sommet reste non marqué, en contradiction avec Q26.

Pour Q25 à Q29, on initialise donc tous les booléens à faux **avant** de marquer $s_0$ et de l'enfiler.

Tout sommet est marqué dès son entrée dans la file et le reste. **Chaque sommet est donc enfilé au plus une fois.** Il y a au plus $|S|$ enfilements au total, donc au plus $|S|$ tours de boucle puisque chacun défile un sommet. La boucle interne parcourt un nombre fini de voisins. L'algorithme termine.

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
> Partir de $s$ et suivre $\pi$ jusqu'à $s_0$. Pour $s'\ne s_0$ visité, à quel instant l'arc $(\pi(s'),s')$ est-il examiné ?

#### Solution
On part de $s$ et on suit les prédécesseurs jusqu'à $s_0$. Pour tout sommet marqué $v\ne s_0$, le sommet $\pi(v)$ a été défilé avant le marquage de $v$. Les dates de défilement décroissent donc strictement à chaque étape.

La remontée finit au seul sommet marqué sans prédécesseur antérieur, $s_0$, pour lequel $\pi(s_0)=s_0$.

On renverse la liste obtenue. Chaque paire consécutive $(\pi(v),v)$ est un arc parcouru lors du marquage de $v$. On a donc un **chemin de $s_0$ à $s$**, de longueur nulle si $s=s_0$.

### Q28
> [!INDICATION]
> Regrouper les défilements par distance à $s_0$. Quels sommets sont déjà marqués au début du traitement d'une distance donnée ?

> [!INDICATION]
> Quand on marque $s'$ en défilant $s$ de distance $d$, quelle est la distance de $s'$ ? En déduire l'effet d'un pas de $s'$ à $\pi(s')$ sur la distance, puis la longueur du chemin de Q27.

#### Solution
La distance d'un sommet accessible est la longueur minimale d'un chemin depuis $s_0$. Montrons par récurrence qu'au début du traitement de la distance $d$, **la file contient exactement les sommets de distance $d$ et les sommets marqués sont exactement ceux de distance au plus $d$**. Pour $d=0$, seul $s_0$ est marqué et dans la file.

Les sommets de distance $d$ sortent tous avant les nouveaux sommets, ajoutés en queue. Tout voisin encore non marqué a une distance strictement supérieure à $d$ par hypothèse de récurrence. L'arc qui mène à lui donne un chemin de longueur $d+1$. Sa distance vaut donc $d+1$, et son prédécesseur est à distance $d$.

Réciproquement, tout sommet de distance $d+1$ a, sur un plus court chemin, un prédécesseur de distance $d$. Il est donc découvert au plus tard lors du traitement de ce prédécesseur. À la fin de cette étape, la file contient exactement les sommets de distance $d+1$, chacun une seule fois, et tous les sommets à distance au plus $d+1$ sont marqués. Cela prouve l'hérédité.

Chaque pas de la remontée de Q27 diminue donc la distance d'une unité jusqu'à $s_0$. Le chemin obtenu a pour longueur la distance de $s$ à $s_0$. C'est un **plus court chemin**. Pour le jeu, le premier sommet découvert où le robot principal atteint la cible donne ainsi le nombre minimal de déplacements.

> [!METHODE]
> BFS = distances croissantes : la file FIFO garantit que les sommets sont traités par distance croissante, d'où l'optimalité des chemins reconstruits via $\pi$. C'est le cœur des Q26–Q28.

### Q29
> [!INDICATION]
> Distinguer le coût d'initialisation, les opérations de file et les tests effectués sur chaque liste d'adjacence parcourue. Toutes les listes sont-elles nécessairement lues ?

#### Solution
L'initialisation des tableaux `b` et `π` coûte $O(|S|)$. Chaque sommet est enfilé et défilé au plus une fois. Les opérations de file, les marquages et les écritures des prédécesseurs coûtent donc $O(|S|)$ au total.

Seules les listes d'adjacence des sommets accessibles sont parcourues, chacune une fois. Chaque arc examiné demande un test de marquage en temps constant, même quand son extrémité a déjà été visitée. Cette partie coûte au plus $O(|A|)$. La complexité totale est donc

$$\boxed{O(|S| + |A|)}$$

Pour le jeu, le dictionnaire associe à chaque sommet découvert son prédécesseur, en commençant par associer $s_0$ à lui-même. La présence d'une clé tient lieu de marquage. Pour un nombre fixé de robots, l'espace occupé par la file et le dictionnaire est linéaire en nombre de sommets découverts. Sous les hypothèses de hachage et de coût des Q18–Q22, le temps moyen du parcours est linéaire en la taille du graphe exploré.

#### Compléments de cours — Partie IV (graphe du jeu et parcours en largeur)

**Graphe du jeu.** Un sommet est un record `{robot; autres_robots}` avec la liste triée ; les arcs vont d'une configuration à celles obtenues par un mouvement licite de l'un des $p$ robots (4p successeurs, Q24). Nombre de sommets : $N^2 \binom{N^2-1}{p-1}$, soit 699 170 560 pour $N=16$, $p=4$ (Q23) — d'où l'intérêt d'une structure de dictionnaire efficace (partie III).

**Parcours en largeur (BFS).** On place $s_0$ dans la file après l'avoir marqué. Tant que la file est non vide, on défile un sommet $s$. Pour chacun de ses voisins $s'$ encore non marqués, on le marque, on pose $\pi(s')=s$ et on l'enfile.

Chaque sommet est enfilé au plus une fois (Q25). Tout sommet accessible est marqué par récurrence sur la longueur du chemin (Q26). La remontée par $\pi$ puis le renversement donnent un chemin valide (Q27). Les sommets sont défilés par distance croissante, donc ce chemin est un plus court chemin (Q28). La complexité est $O(|S| + |A|)$ avec des listes d'adjacence et des opérations de file en $O(1)$ (Q29).

**Implantation par dictionnaire.** Le dictionnaire associe à chaque sommet découvert son prédécesseur. Avec un nombre fixé de robots et sous l'hypothèse de hachage uniforme simple, le test de présence d'un sommet coûte $O(1+\alpha)$ en espérance.

## Bilan

**Méthodes à retenir** :

- Dichotomie dans un tableau trié : invariant d'encadrement $t.(g) \le a < t.(d)$, complexité $O(\log n)$ (Q1) ; déplacements « ricochet » = arrêt à la première ligne de séparation obstacle, bords 0 et $N$ toujours présents (Q2–Q4) ;
- Tri par insertion : coût = somme des positions d'insertion, $O(n^2)$ au pire, $O(n)$ au mieux ou quasi trié (Q7–Q9) ; listes de couples `mem1`/`assoc` (Q10–Q11) ; file à deux listes, $O(1)$ amorti (II.C) ;
- Tables de hachage (Q12–Q22) — Hachage polynomial en base $N^2$ et recherche par `mem1` ou `assoc`. Sous hachage uniforme simple, les nombres moyens de comparaisons sont $n/w$ en cas d'échec et $1+(n-1)/(2w)$ en cas de succès pour une clé uniforme. Le réarrangement coûte $O(n+w+w_2)$ et la largeur triple au dépassement du seuil.
- Graphe du jeu : $N^2 \binom{N^2-1}{p-1}$ sommets (Q23), $4p$ déplacements par sommet avec maintien de la liste triée (Q24) ; BFS : terminaison, correction, chemin par $\pi$, optimalité (distances croissantes), complexité $O(|S|+|A|)$ (Q25–Q29) ; dictionnaire par table de hachage dynamique pour remplacer `b` et `π`.

**Prérequis à revoir** : dichotomie et analyse de complexité (log, $n^2$, exponentielle, amortie) ; listes Caml et récursivité ; espérance et linéarité ; hachage (hypothèse uniforme simple, facteur de remplissage) ; graphes, listes d'adjacence, parcours en largeur et plus courts chemins.

**Questions classiques transposables à d'autres sujets** : Q1 (dichotomie), Q2 (modélisation par lignes de séparation), Q6 (taille de l'arbre des suites de coups en $O((4p)^k)$), Q9 (coûts du tri par insertion), Q18–Q19 (espérance sous hachage uniforme simple), Q21 (réarrangement), Q23 (dénombrement avec liste triée = combinaisons), Q25–Q29 (théorèmes du BFS).
