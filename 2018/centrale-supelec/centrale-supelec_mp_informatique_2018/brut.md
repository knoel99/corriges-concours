# Centrale-Supélec MP — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique de l'option informatique du concours Centrale-Supélec, filière MP, session 2018 : 4 heures, calculatrices autorisées, langage imposé Caml. Le sujet (6 pages) s'intitule « Étude du jeu Ricochet Robots » : sur un plateau de 16 × 16 cases muni de murs et de 4 robots, un robot se déplace en ligne droite dans l'une des quatre directions cardinales jusqu'à rencontrer un obstacle (mur ou autre robot) ; on cherche le nombre minimal de coups amenant un robot donné sur une case cible.

Le sujet comporte quatre parties et 29 questions :

- **Partie I — Déplacement d'un robot dans une grille (Q1–Q6)** : représentation des obstacles par deux tableaux de lignes d'obstacles, recherche dichotomique, calcul des 4 cases atteintes depuis chaque case, prise en compte des autres robots, complexité de l'énumération brute des suites de coups ;
- **Partie II — Quelques fonctions utilitaires (Q7–Q11)** : tri par insertion, fonctions `mem1` et `assoc` sur les listes de couples, rappel de la file à deux listes (coût amorti) ;
- **Partie III — Tables de hachage (Q12–Q22)** : famille de fonctions de hachage polynomiale, tables de largeur fixée (création, recherche, élément, ajout, suppression), espérance de complexité sous hachage uniforme simple, tables dynamiques avec réarrangement sur des largeurs puissances de 3 ;
- **Partie IV — Résolution du jeu des robots (Q23–Q29)** : graphe des positions des robots, décompte des sommets, génération des successeurs, parcours en largeur (terminaison, sommets atteints, reconstruction du chemin par les prédecesseurs, optimalité, complexité).

Notions mobilisées : tableaux et récursivité en Caml, complexité (logarithmique, quadratique, exponentielle, amortie), listes de couples, dictionnaires par tables de hachage, graphes orientés et parcours en largeur.

**Limite de la source** : extraction texte sans OCR ; les figures 1, 2 et 4 sont illisibles, mais les données utiles figurent en clair dans le texte (la représentation Caml des obstacles, figure 3, est donnée explicitement ; les directions ouest/est/nord/sud sont nommées dans l'énoncé). Aucune réponse ci-dessous ne dépend d'une figure illisible.

## Partie I — Déplacement d'un robot dans une grille

### Q1
#### Solution
Posons `n = Array.length t`. On maintient deux indices `g` et `d` vérifiant l'invariant :

$$t.(g) \le a < t.(d+1)$$

Initialement `g = 0` et `d = n-2`, ce qui est valide puisque $a \ge t.(0)$ et $a < t.(n-1) = t.(d+1)$ par hypothèse. Tant que $d - g > 1$, on pose $m = (g+d)/2$ (on a $g < m < d$) : si $t.(m) \le a$, on remplace $g$ par $m$ ; sinon $a < t.(m) \le t.(m+1)$ et on remplace $d$ par $m$, ce qui conserve l'invariant. En sortie de boucle $d = g+1$, donc $i = g$ convient.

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

**Complexité** : l'intervalle $[g, d]$ est au moins divisé par deux à chaque tour, donc $O(\log n)$ tours, chacun en $O(1)$ : la fonction est bien en complexité **logarithmique** en la taille du tableau.

### Q2
#### Solution
Par convention (énoncé), `obstacles_lignes.(a)` est le tableau trié des numéros de lignes **verticales** possédant un obstacle sur la ligne $a$, et `obstacles_colonnes.(b)` le tableau trié des numéros de lignes **horizontales** possédant un obstacle sur la colonne $b$ ; les bords $0$ et $N$ y figurent toujours.

- **Ouest** : la colonne atteinte est la plus grande ligne verticale $v \le b$ de `obstacles_lignes.(a)`, c'est-à-dire `lig.(i)` où $i$ est l'indice donné par `dichotomie b lig` (car $lig.(i) \le b < lig.(i+1)$) ;
- **Est** : la première ligne verticale strictement supérieure à $b$ est `lig.(i+1)` ; on s'arrête une case avant, soit la colonne `lig.(i+1) - 1` ;
- **Nord** : la ligne `col.(j)` où $j = \text{dichotomie } a \ col$ ;
- **Sud** : la ligne `col.(j+1) - 1`.

Si le robot est contre un obstacle dans une direction, la valeur trouvée est $(a,b)$ elle-même (par exemple ouest : si $b \in lig$, alors $lig.(i) = b$).

```ocaml
let deplacements_grille (a, b) =
  let lig = obstacles_lignes.(a) in
  let col = obstacles_colonnes.(b) in
  let i = dichotomie b lig in
  let j = dichotomie a col in
  [| (a, lig.(i)); (a, lig.(i + 1) - 1); (col.(j), b); (col.(j + 1) - 1, b) |]
```

Le tableau renvoyé contient les 4 cases atteintes dans l'ordre ouest/est/nord/sud. Coût : deux dichotomies, soit $O(\log N)$.

### Q3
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

**Complexité de création** : $N^2$ cases, chacune calculée en $O(\log N)$ (deux dichotomies), soit un temps de

$$\boxed{O(N^2 \log N)}$$

et une occupation mémoire de $O(N^2)$ (la matrice contient $N^2$ tableaux de 4 couples).

### Q4
#### Solution
Le robot en $(c,d)$ ne bloque le robot en $(a,b)$ que s'il se trouve sur la demi-droite issue de $(a,b)$ dans la direction considérée, strictement entre $(a,b)$ et la case atteinte dans la grille vide. Par exemple pour l'ouest, où la case atteinte est $(a, y_0)$ avec $y_0 \le b$ : blocage si $c = a$ et $y_0 \le d < b$, et la nouvelle case atteinte est $(a, d+1)$.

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

Aucun changement n'est effectué si le robot est déjà contre un obstacle dans la direction (par exemple $y_0 = b$, la condition $y_0 \le d < b$ est alors fausse). Si plusieurs robots bloquent la même direction, les applications successives ne gardent que le bloqueur le plus proche, car la condition teste $d$ contre la case courante.

### Q5
#### Solution
```ocaml
let deplacements_robots (a, b) q =
  let t = copy_vect mat_deplacements.(a).(b) in
  List.iter (fun (c, d) -> modif t (a, b) (c, d)) q ;
  t
```

On copie le tableau de la matrice globale `mat_deplacements` (par `copy_vect`) pour ne pas modifier la matrice, puis on applique `modif` pour chaque autre robot de la liste `q`. Coût : $O(|q|)$, chaque `modif` étant en $O(1)$.

### Q6
#### Solution
À chaque coup, on choisit l'un des 4 robots et l'une des 4 directions, soit $4 \times 4 = 16$ choix. Le nombre de suites de $k$ coups est donc $16^k$, et le nombre total de suites de longueur au plus $k$ vaut :

$$\sum_{i=0}^{k} 16^i = \frac{16^{k+1} - 1}{15}$$

**Complexité : $O(16^k)$** (exponentielle en $k$ ; en mémoire également si l'on stocke toutes les suites). Avec $p$ robots en général, ce serait $O((4p)^k)$. C'est cette explosion combinatoire qui motive le parcours en largeur de la partie IV.

## Partie II — Quelques fonctions utilitaires

La sous-partie II.C ne comporte pas de question à rédiger : elle rappelle seulement le type `file` à deux listes et admet que toute suite de $p$ opérations `enfiler`/`defiler` à partir d'une file vide se fait en $O(p)$ (coût amorti $O(1)$ par opération), ce qui sera utilisé pour le parcours en largeur de la partie IV.

### Q7
#### Solution
```ocaml
let rec insertion x = function
  | [] -> [x]
  | y :: q -> if x <= y then x :: y :: q else y :: insertion x q
```

La liste `q` étant triée, on parcourt jusqu'au premier élément `y` supérieur ou égal à `x` et on insère `x` devant ; le résultat reste trié.

### Q8
#### Solution
```ocaml
let rec tri_insertion = function
  | [] -> []
  | x :: q -> insertion x (tri_insertion q)
```

On trie la queue récursivement, puis on insère la tête dans la liste triée obtenue.

### Q9
#### Solution
- **Pire cas** : liste triée par ordre décroissant. L'insertion du $i$-ème élément parcourt les $i$ éléments déjà insérés, d'où un coût total $\sum_{i=1}^{n} i = \frac{n(n+1)}{2}$ :

$$\boxed{O(n^2)}$$

- **Meilleur cas** : liste déjà triée par ordre croissant ; chaque insertion s'arrête au premier élément, en $O(1)$, d'où un coût total :

$$\boxed{O(n)}$$

- Si tous les éléments, excepté peut-être un, sont dans l'ordre croissant, chaque insertion coûte $O(1)$ sauf au plus une qui parcourt toute la liste : le coût total est encore $O(n)$.

### Q10
#### Solution
```ocaml
let rec mem1 x = function
  | [] -> false
  | (a, _) :: q -> a = x || mem1 x q
```

### Q11
#### Solution
```ocaml
let rec assoc x = function
  | [] -> raise Not_found
  | (a, y) :: q -> if a = x then y else assoc x q
```

Si la clé `x` est présente, on renvoie la seconde composante du premier couple dont la première composante vaut `x`. Si elle est absente (cas non précisé par l'énoncé), on lève une exception.

## Partie III — Tables de hachage

### Q12
#### Solution
La quantité $P_w(N) = \left(\sum_{i=0}^{p-1} (a_i + b_i N)\, N^{2i}\right) \bmod w$ est un polynôme en la base $N^2$ dont les coefficients sont $c_i = a_i + b_i N$ : on reconnaît un schéma de Horner, d'où la version récursive :

```ocaml
let rec hachage_liste w = function
  | [] -> 0
  | (a, b) :: q -> ((a + b * N) + N * N * hachage_liste w q) mod w
```

Le `mod w` à chaque étape maintient les valeurs calculées petites. (L'énoncé écrit « $0 \le a_i, b_i < N-1$ », coquille lue « $< N$ », sans effet sur le code.)

### Q13
#### Solution
```ocaml
let creer_table h w =
  { hache = h; donnees = make_vect w []; largeur = w }
```

### Q14
#### Solution
```ocaml
let recherche t k =
  mem1 k t.donnees.(t.hache k)
```

### Q15
#### Solution
```ocaml
let element t k =
  assoc k t.donnees.(t.hache k)
```

### Q16
#### Solution
```ocaml
let ajout t k e =
  let i = t.hache k in
  if not (mem1 k t.donnees.(i)) then
    t.donnees.(i) <- (k, e) :: t.donnees.(i)
```

Si la clé est déjà présente, aucun changement n'est effectué.

### Q17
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

Si la clé est absente, l'alvéole est recopiée à l'identique (aucun changement effectif).

### Q18
#### Solution
Le coût de la recherche de la clé absente $k$ vaut $O(1)$ pour le calcul du haché (hypothèse de l'énoncé) plus le parcours de l'alvéole d'indice $h_w(k)$. Notons $X_j$ la variable indicatrice « la $j$-ème clé stockée se trouve dans l'alvéole $h_w(k)$ » ; sous l'hypothèse de hachage uniforme simple, chaque clé a une probabilité $1/w$ d'atterrir dans cette alvéole, indépendamment des autres. La longueur $L$ de l'alvéole vérifie donc :

$$E[L] = \sum_{j=1}^{n} \Pr(X_j = 1) = n \times \frac{1}{w} = \alpha$$

L'espérance du coût total est $1 + E[L]$, d'où :

$$\boxed{O(1 + \alpha)}$$

### Q19
#### Solution
La clé cherchée $k$ est ici l'une des $n$ clés présentes, choisie uniformément. Son alvéole contient $k$ elle-même, et chacune des $n-1$ autres clés s'y trouve avec probabilité $1/w$ (indépendance du hachage uniforme simple, même conditionnellement au fait que $k$ soit présente). L'espérance de la longueur parcourue vaut donc :

$$E[L] = 1 + \frac{n-1}{w} = 1 + \alpha - \frac{1}{w}$$

d'où un coût moyen de la recherche fructueuse en :

$$\boxed{O(1 + \alpha)}$$

### Q20
#### Solution
```ocaml
let creer_table_dyn h =
  { hache = h; taille = 0; donnees = make_vect 1 []; largeur = 1 }
```

### Q21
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

**Complexité** : allocation du nouveau tableau en $O(w_2)$, parcours des $w$ anciennes alvéoles et réinsertion des $n$ couples, chaque haché étant en $O(1)$ par hypothèse, soit au total :

$$\boxed{O(n + w + w_2)}$$

(le champ `taille` est inchangé).

### Q22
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

Après l'ajout (si la clé était absente), si la taille dépasse strictement $3w$, on réarrange la table sur la largeur $w_2 = 3w$, ce qui ramène le facteur de remplissage $\alpha = n/w$ à une valeur $\le 1$ environ. Chaque ajout est en $O(1 + \alpha)$ en moyenne, et une série de $p$ ajouts dans une table initialement vide prend un temps $O(p)$ (énoncé).

## Partie IV — Résolution du jeu des robots

### Q23
#### Solution
Le robot principal occupe l'une des $N^2$ cases. Les $p-1$ autres robots occupent $p-1$ cases distinctes parmi les $N^2 - 1$ restantes ; comme la liste `autres_robots` est triée (ordre lexicographique imposé), chaque configuration correspond à une combinaison et non à un arrangement. Le nombre de sommets vaut donc :

$$|S| = N^2 \binom{N^2 - 1}{p-1}$$

Pour $p = 4$ et $N = 16$ :

$$\binom{255}{3} = \frac{255 \times 254 \times 253}{6} = 2\,731\,135$$

$$\boxed{|S| = 256 \times 2\,731\,135 = 699\,170\,560 \approx 7{,}0 \times 10^{8}}$$

### Q24
#### Solution
On suppose définie la matrice globale `mat_deplacements = matrice_deplacements ()`. Pour chaque robot (le principal, puis chaque autre), on calcule ses 4 déplacements avec `deplacements_robots` en passant la liste des positions des autres robots, et l'on reconstruit le sommet en re-triant la liste `autres_robots` (afin de respecter la représentation canonique triée) :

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

La fonction renvoie $4p$ sommets (4 par robot) ; certains peuvent être égaux à `s` (mouvement bloqué). L'égalité entre sommets est l'égalité structurelle de Caml, et la clé de hachage d'un sommet est la liste `robot :: autres_robots`, hachée par `hachage_liste`.

### Q25
#### Solution
Lorsqu'un sommet $s'$ est marqué (`b_s' <- vrai`), il est immédiatement enfilé ; comme son booléen ne repasse jamais à faux, **chaque sommet est enfilé au plus une fois**. La file ne contient donc jamais plus de $|S|$ éléments, et chaque tour de la boucle `tant que` en défile un : il y a au plus $|S|$ tours. La boucle interne parcourt un nombre fini de voisins. L'algorithme termine donc. (Note de lecture : dans le pseudo-code, `b_s0 <- vrai` se comprend après l'initialisation de tous les `b_s` à faux.)

### Q26
#### Solution
Montrons par récurrence sur $k$ que tout sommet $s$ relié à $s_0$ par un chemin de longueur $k$ est marqué à la fin.

- $k = 0$ : $s = s_0$, marqué dès l'initialisation.
- Hérédité : soit $s$ atteint par un chemin $s_0 \to \dots \to s' \to s$ de longueur $k+1$. Par hypothèse de récurrence, $s'$ est marqué, donc enfilé, donc (par terminaison) défilé ; lors du défilage de $s'$, si $b_s$ est encore faux, la boucle interne pose `b_s <- vrai` (et `π_s <- s'`). Dans tous les cas, $b_s$ vaut vrai à la fin.

Ainsi, tout sommet pour lequel il existe un chemin de $s_0$ à $s$ est visité (marqué) par l'algorithme.

### Q27
#### Solution
Pour un sommet marqué $s$, on considère la chaîne $s$, $\pi(s)$, $\pi(\pi(s))$, … : chaque $\pi(s')$ a été défilé avant que $s'$ ne soit marqué, donc cette chaîne remonte strictement vers des sommets défilés de plus en plus tôt et aboutit nécessairement au point fixe $s_0$ ($\pi(s_0) = s_0$). En renversant la chaîne, on obtient une suite $s_0 = u_0, u_1, \dots, u_m = s$ où chaque $(u_j, u_{j+1})$ est un arc (car $u_{j+1}$ a été marqué en défilant $u_j$) : c'est un **chemin de $s_0$ à $s$**, que l'on retrouve en partant de $s$ et en suivant les prédecesseurs jusqu'à $s_0$.

### Q28
#### Solution
Montrons que les sommets sont défilés par distance croissante à $s_0$. Invariant : la file contient, dans l'ordre, des sommets de distance $d$, puis éventuellement de distance $d+1$, avec $d$ croissant. C'est vrai initialement (file = $[s_0]$, $d = 0$). Quand on défile un sommet $s$ de distance $d$ et qu'on marque un voisin $s'$ non encore marqué, on a $d(s') = d + 1$ : en effet $d(s') > d$ (sinon $s'$ aurait été marqué plus tôt) et le chemin passant par $s$ donne $d(s') \le d+1$. Le sommet $s'$ est enfilé en fin de file, ce qui préserve l'invariant.

Par conséquent $\pi(s)$ est à distance $d(s) - 1$ de $s_0$, et le chemin reconstruit en Q27 comporte exactement $d(s)$ arcs : c'est un **plus court chemin** de $s_0$ à $s$. Le parcours en largeur fournit donc une solution en nombre minimal de déplacements.

### Q29
#### Solution
Chaque sommet est défilé au plus une fois : les opérations sur la file, sur `b` et sur `π` coûtent $O(1)$ par sommet, soit $O(|S|)$ au total. Pour chaque sommet défilé $s$, la boucle interne parcourt tous ses voisins ; avec des listes d'adjacence, chaque arc est examiné exactement une fois (à partir de son origine), soit $O(|A|)$. Au total :

$$\boxed{O(|S| + |A|)}$$

En remplaçant les tableaux `b` et `π` par un dictionnaire implanté dans une table de hachage dynamique (clés = sommets, éléments = prédecesseur $\pi(s)$ ; test `b_s'` remplacé par la présence de la clé $s'$), le parcours en largeur de ce graphe donne une solution optimale du jeu, en temps linéaire en la taille du graphe exploré et en mémoire linéaire en le nombre de sommets visités.

## Bilan

- **Partie I** : dichotomie sur tableau trié (invariant d'encadrement $t.(g) \le a < t.(d+1)$, complexité $O(\log n)$) ; les obstacles sont des numéros de lignes de séparation (bords $0$ et $N$ toujours présents) ; ouest = plus grande ligne verticale $\le b$, est = première ligne verticale $> b$ moins 1 (idem nord/sud avec les horizontales) ; un robot bloque au plus proche ; énumération brute des suites de $k$ coups en $O((4p)^k) = O(16^k)$ pour 4 robots.
- **Partie II** : tri par insertion $O(n^2)$ au pire, $O(n)$ au mieux et sur une liste quasi triée ; `mem1`/`assoc` sur listes de couples ; file à deux listes, $p$ opérations en $O(p)$ (amorti $O(1)$).
- **Partie III** : hachage polynomial $P_w(N) = (\sum (a_i + b_i N) N^{2i}) \bmod w$ (Horner en base $N^2$) ; table de largeur fixée : recherche/ajout/suppression dans l'alvéole $h(k)$ ; sous hachage uniforme simple, recherche infructueuse et fructueuse en $O(1+\alpha)$ en espérance ; table dynamique : réarrangement sur $w_2$ en $O(n+w+w_2)$, largeur triplée si taille $> 3w$, $p$ ajouts en $O(p)$.
- **Partie IV** : $N^2 \binom{N^2-1}{p-1}$ sommets (699 170 560 pour $N=16$, $p=4$) ; BFS : terminaison (chaque sommet enfilé une fois), correction (récurrence sur la longueur du chemin), chemin reconstruit par $\pi$, optimalité (défilement par distance croissante), complexité $O(|S|+|A|)$ ; dictionnaire par table de hachage dynamique pour remplacer `b` et `π`.
- **Limites** : les figures 1, 2 et 4 de la source texte sont illisibles (extraction sans OCR) ; aucune question n'y fait appel, les données utiles (représentation des obstacles, directions cardinales) figurant en clair dans le texte. Rien n'a été inventé.
