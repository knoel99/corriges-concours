# Centrale-Supélec MP — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6017c6e18c1b72f6a989d2c170a0ff2d028d986a#diff-2d234f0f65943c9671d38a4b3d0149240b184484a57b0fb329dbe8f67976ed06) |

## Présentation du sujet

Épreuve d'informatique de l'option informatique du concours Centrale-Supélec, filière MP, session 2018 : 4 heures, calculatrices autorisées, langage imposé Caml. Le sujet (6 pages) s'intitule « Étude du jeu Ricochet Robots » : sur un plateau de 16 × 16 cases muni de murs et de 4 robots, un robot se déplace en ligne droite dans l'une des quatre directions cardinales jusqu'à rencontrer un obstacle (mur ou autre robot) ; on cherche le nombre minimal de coups amenant un robot donné sur une case cible.

Le sujet comporte quatre parties et 29 questions :

- **Partie I — Déplacement d'un robot dans une grille (Q1–Q6)** : représentation des obstacles par deux tableaux de lignes d'obstacles, recherche dichotomique, calcul des 4 cases atteintes depuis chaque case, prise en compte des autres robots, complexité de l'énumération brute des suites de coups ;
- **Partie II — Quelques fonctions utilitaires (Q7–Q11)** : tri par insertion, fonctions `mem1` et `assoc` sur les listes de couples, rappel de la file à deux listes (coût amorti) ;
- **Partie III — Tables de hachage (Q12–Q22)** : famille de fonctions de hachage polynomiale, tables de largeur fixée (création, recherche, élément, ajout, suppression), espérance de complexité sous hachage uniforme simple, tables dynamiques avec réarrangement sur des largeurs puissances de 3 ;
- **Partie IV — Résolution du jeu des robots (Q23–Q29)** : graphe des positions des robots, décompte des sommets, génération des successeurs, parcours en largeur (terminaison, sommets atteints, reconstruction du chemin par les prédécesseurs, optimalité, complexité).

Notions mobilisées : tableaux et récursivité en Caml, complexité (logarithmique, quadratique, exponentielle, amortie), listes de couples, dictionnaires par tables de hachage, graphes orientés et parcours en largeur.

Les programmes sont écrits en OCaml. Pour reprendre les types et les fonctions du sujet, on utilise les définitions suivantes après les tableaux d'obstacles de la figure 3. La variable globale `taille_grille` représente $N$. On suppose les types `table_hachage`, `table_dyn` et `sommet` déclarés au moment où le sujet les introduit.

```ocaml
type 'a vect = 'a array
let copy_vect = Array.copy
let make_vect = Array.make
let taille_grille = Array.length obstacles_lignes
```

## Partie I — Déplacement d'un robot dans une grille

### Q1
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

Si l'écart $d-g$ vaut $h$ avant un tour, il vaut au plus $\lceil h/2\rceil$ ensuite. Le nombre de tours est donc en $O(\log n)$ et chaque tour coûte $O(1)$. La complexité est **logarithmique** en la taille du tableau.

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
  let m = Array.make_matrix taille_grille taille_grille [||] in
  for a = 0 to taille_grille - 1 do
    for b = 0 to taille_grille - 1 do
      m.(a).(b) <- deplacements_grille (a, b)
    done
  done ;
  m

let mat_deplacements = matrice_deplacements ()
```

**Complexité de création** : $N^2$ cases, chacune calculée en $O(\log N)$ (deux dichotomies), soit un temps de

$$\boxed{O(N^2 \log N)}$$

et une occupation mémoire de $O(N^2)$ (la matrice contient $N^2$ tableaux de 4 couples).

### Q4
#### Solution
Le robot en $(c,d)$ bloque le robot en $(a,b)$ s'il occupe une case de son trajet, départ exclu et arrivée incluse. Le déplacement s'arrête alors sur la case précédente.

Par exemple, pour l'ouest, si la case atteinte sans l'autre robot est $(a,y_0)$, le blocage a lieu lorsque $c=a$ et $y_0\le d<b$. La nouvelle case atteinte est $(a,d+1)$.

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

Aucun changement n'est effectué si le robot est déjà contre un obstacle dans la direction (par exemple $y_0 = b$, la condition $y_0 \le d < b$ est alors fausse). Si plusieurs robots bloquent la même direction, les applications successives ne gardent que le bloqueur le plus proche, car chaque test tient compte de la dernière case d'arrivée calculée.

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

En parcourant l'arbre des suites, on calcule chaque position à partir de celle de son préfixe en temps constant pour quatre robots, grâce à Q5. Le temps total est donc **$O(16^k)$**. Avec $p$ robots, l'arbre compte $O((4p)^k)$ nœuds.

Si l'on recopie ou rejoue séparément chaque suite de longueur $k$, le temps passe à $O(k\,16^k)$. Stocker toutes ces suites sans partager leurs préfixes occupe aussi $O(k\,16^k)$ cases mémoire.

## Partie II — Quelques fonctions utilitaires

La sous-partie II.C ne comporte pas de question à rédiger : elle rappelle seulement le type `file` à deux listes et admet que toute suite de $p$ opérations `enfiler`/`defiler` à partir d'une file vide se fait en $O(p)$ (coût amorti $O(1)$ par opération), ce qui sera utilisé pour le parcours en largeur de la partie IV.

### Q7
#### Solution
```ocaml
let rec insertion x = function
  | [] -> [x]
  | y :: q -> if x <= y then x :: y :: q else y :: insertion x q
```

On insère `x` devant le premier élément supérieur ou égal à `x`. S'il n'en existe aucun, on ajoute `x` en fin de liste. Comme `q` est triée, ces deux opérations préservent l'ordre croissant.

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
- **Pire cas** — Pour une liste strictement décroissante, les insertions se font de droite à gauche, toujours en fin de liste. À la $i$-ème insertion, on compare la valeur aux $i-1$ éléments déjà insérés. Le nombre de comparaisons est $\sum_{i=1}^{n}(i-1)=n(n-1)/2$, d'où la complexité

$$\boxed{O(n^2)}$$

- **Meilleur cas** : liste déjà triée par ordre croissant ; chaque insertion s'arrête au premier élément, en $O(1)$, d'où un coût total :

$$\boxed{O(n)}$$

- Si tous les éléments sauf peut-être un sont dans l'ordre croissant, l'insertion de l'élément exceptionnel peut coûter $O(n)$. Chaque autre élément est inférieur ou égal à tous ceux qui le suivent dans la liste initiale, sauf éventuellement cet élément exceptionnel. Il ne dépasse donc qu'un élément au plus lors de son insertion, pour un coût $O(1)$. Le coût total reste **$O(n)$**.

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
  | (a, b) :: q ->
      let n = taille_grille in
      ((a + b * n) + n * n * hachage_liste w q) mod w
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
  if mem1 k t.donnees.(i) then
    t.donnees.(i) <- aux t.donnees.(i)
```

Si la clé est absente, `mem1` évite toute réécriture de l'alvéole. Sinon, `aux` retire l'unique couple de clé `k`.

### Q18
#### Solution
La clé $k$ étant absente, on examine toute l'alvéole d'indice $h_w(k)$. Notons $L$ sa longueur et $X_j$ l'indicatrice de l'événement « la $j$-ème clé stockée se trouve dans cette alvéole ».

Sous l'hypothèse de hachage uniforme simple, chaque clé stockée s'y trouve avec probabilité $1/w$. Comme $L$ est la somme des indicatrices, la linéarité de l'espérance donne

$$\begin{aligned}
E[L] &= \sum_{j=1}^{n} E[X_j] \\
     &= \frac{n}{w} \\
     &= \alpha.
\end{aligned}$$

Le hachage prend un temps constant par hypothèse. En comptant une comparaison de clés en temps constant, le coût moyen est donc en $O(1+E[L])$, soit

$$\boxed{O(1 + \alpha)}$$

### Q19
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

Au premier dépassement du seuil, la taille vaut $3w+1$. La nouvelle largeur est $3w$, donc le facteur de remplissage devient

$$\alpha' = 1 + \frac{1}{3w} > 1.$$

Il reste ainsi borné par 3 après chaque opération. L'ajout qui déclenche le réarrangement coûte $O(w)$ d'après Q21. Sous l'hypothèse de l'énoncé d'un coût $O(1+\alpha)$ hors réarrangement, les $p$ ajouts à partir d'une table vide coûtent au total $O(p)$, soit $O(1)$ amorti par ajout.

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
On suppose définie la matrice globale `mat_deplacements = matrice_deplacements ()`. Pour déplacer le robot principal, les autres positions restent triées. Pour déplacer un robot secondaire `x`, on retire sa position de la liste complète `autres`. Les positions restantes, avec celle du principal, sont les obstacles mobiles. On réinsère la nouvelle position grâce à Q7.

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

La fonction renvoie $4p$ sommets (4 par robot) ; certains peuvent être égaux à `s` (mouvement bloqué). L'égalité entre sommets est l'égalité structurelle de Caml, et la clé de hachage d'un sommet est la liste `robot :: autres_robots`, hachée par `hachage_liste`.

### Q25
#### Solution
Dans l'ordre imprimé de l'algorithme 1, l'initialisation à faux efface le marquage de $s_0$. Seul $s_0$ peut alors être enfilé deux fois, donc même cette version termine après au plus $|S|+1$ défilements. Mais si aucun arc ne revient à $s_0$, ce sommet reste non marqué, en contradiction avec Q26.

Pour Q25 à Q29, on initialise donc tous les booléens à faux **avant** de marquer $s_0$ et de l'enfiler.

Tout sommet est marqué dès son entrée dans la file et le reste. **Chaque sommet est donc enfilé au plus une fois.** Il y a au plus $|S|$ enfilements au total, donc au plus $|S|$ tours de boucle puisque chacun défile un sommet. La boucle interne parcourt un nombre fini de voisins. L'algorithme termine.

### Q26
#### Solution
Montrons par récurrence sur $k$ que tout sommet $s$ relié à $s_0$ par un chemin de longueur $k$ est marqué à la fin.

- $k = 0$ : $s = s_0$, marqué dès l'initialisation.
- Hérédité : soit un chemin $s_0 \to \dots \to s' \to s$ de longueur $k+1$. Par hypothèse de récurrence, $s'$ est marqué, donc enfilé, donc défilé par terminaison (Q25). Lors du défilage de $s'$, si $b_s$ est encore faux, la boucle interne pose `b_s <- vrai` (et `π_s <- s'`). Dans tous les cas, $b_s$ vaut vrai à la fin.

Ainsi, tout sommet pour lequel il existe un chemin de $s_0$ à $s$ est visité (marqué) par l'algorithme.

### Q27
#### Solution
On part de $s$ et on suit les prédécesseurs jusqu'à $s_0$. Pour tout sommet marqué $v\ne s_0$, le sommet $\pi(v)$ a été défilé avant le marquage de $v$. Les dates de défilement décroissent donc strictement à chaque étape.

La remontée finit au seul sommet marqué sans prédécesseur antérieur, $s_0$, pour lequel $\pi(s_0)=s_0$.

On renverse la liste obtenue. Chaque paire consécutive $(\pi(v),v)$ est un arc parcouru lors du marquage de $v$. On a donc un **chemin de $s_0$ à $s$**, de longueur nulle si $s=s_0$.

### Q28
#### Solution
La distance d'un sommet accessible est la longueur minimale d'un chemin depuis $s_0$. Montrons par récurrence qu'au début du traitement de la distance $d$, **la file contient exactement les sommets de distance $d$ et les sommets marqués sont exactement ceux de distance au plus $d$**. Pour $d=0$, seul $s_0$ est marqué et dans la file.

Les sommets de distance $d$ sortent tous avant les nouveaux sommets, ajoutés en queue. Tout voisin encore non marqué a une distance strictement supérieure à $d$ par hypothèse de récurrence. L'arc qui mène à lui donne un chemin de longueur $d+1$. Sa distance vaut donc $d+1$, et son prédécesseur est à distance $d$.

Réciproquement, tout sommet de distance $d+1$ a, sur un plus court chemin, un prédécesseur de distance $d$. Il est donc découvert au plus tard lors du traitement de ce prédécesseur. À la fin de cette étape, la file contient exactement les sommets de distance $d+1$, chacun une seule fois, et tous les sommets à distance au plus $d+1$ sont marqués. Cela prouve l'hérédité.

Chaque pas de la remontée de Q27 diminue donc la distance d'une unité jusqu'à $s_0$. Le chemin obtenu a pour longueur la distance de $s$ à $s_0$. C'est un **plus court chemin**. Pour le jeu, le premier sommet découvert où le robot principal atteint la cible donne ainsi le nombre minimal de déplacements.

### Q29
#### Solution
L'initialisation des tableaux `b` et `π` coûte $O(|S|)$. Chaque sommet est enfilé et défilé au plus une fois. Les opérations de file, les marquages et les écritures des prédécesseurs coûtent donc $O(|S|)$ au total.

Seules les listes d'adjacence des sommets accessibles sont parcourues, chacune une fois. Chaque arc examiné demande un test de marquage en temps constant, même quand son extrémité a déjà été visitée. Cette partie coûte au plus $O(|A|)$. La complexité totale est donc

$$\boxed{O(|S| + |A|)}$$

Pour le jeu, le dictionnaire associe à chaque sommet découvert son prédécesseur, en commençant par associer $s_0$ à lui-même. La présence d'une clé tient lieu de marquage. Pour un nombre fixé de robots, l'espace occupé par la file et le dictionnaire est linéaire en nombre de sommets découverts. Sous les hypothèses de hachage et de coût des Q18–Q22, le temps moyen du parcours est linéaire en la taille du graphe exploré.

## Bilan

- **Partie I** : dichotomie sur tableau trié (invariant d'encadrement $t.(g) \le a < t.(d)$, complexité $O(\log n)$) ; les obstacles sont des numéros de lignes de séparation (bords $0$ et $N$ toujours présents) ; ouest = plus grande ligne verticale $\le b$, est = première ligne verticale $> b$ moins 1 (idem nord/sud avec les horizontales) ; un robot bloque au plus proche.
- **Q6** — L'arbre des suites de coups jusqu'à la profondeur $k$ compte $O((4p)^k)$ nœuds, soit $O(16^k)$ pour 4 robots.
- **Partie II** : tri par insertion $O(n^2)$ au pire, $O(n)$ au mieux et sur une liste quasi triée ; `mem1`/`assoc` sur listes de couples ; file à deux listes, $p$ opérations en $O(p)$ (amorti $O(1)$).
- **Partie III** : hachage polynomial $P_w(N) = (\sum (a_i + b_i N) N^{2i}) \bmod w$ (Horner en base $N^2$) ; table de largeur fixée : recherche/ajout/suppression dans l'alvéole $h(k)$ ; sous hachage uniforme simple, recherche infructueuse et fructueuse en $O(1+\alpha)$ en espérance.
  Pour la table dynamique, le réarrangement coûte $O(n+w+w_2)$. On triple la largeur si la taille dépasse $3w$. Sous l'hypothèse de Q22, $p$ ajouts à partir d'une table vide coûtent $O(p)$.
- **Partie IV** : $N^2 \binom{N^2-1}{p-1}$ sommets (699 170 560 pour $N=16$, $p=4$) ; BFS : terminaison (chaque sommet enfilé au plus une fois), correction (récurrence sur la longueur du chemin), chemin reconstruit par $\pi$, optimalité (défilement par distance croissante), complexité $O(|S|+|A|)$ ; dictionnaire par table de hachage dynamique pour remplacer `b` et `π`.
