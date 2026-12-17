# Centrale-Supélec MP — Informatique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6206109c6928124d15a7ab84c924e01a856d344a#diff-ffc04f1e8c2929aec64dbc1ec70a365d050d83c37ff31b978fe89bdfbbe949f3) |

## Présentation du sujet

**Arbres couvrants et pavages** — Épreuve de 4 heures, en Caml. Les parties I et II traitent des représentations des graphes et de la reconnaissance des arbres. La partie III construit un arbre couvrant aléatoire par l'algorithme de Wilson. Les parties IV et V le transforment en pavage par des dominos, à l'aide du dual du quadrillage.

## Partie I — Quelques fonctions auxiliaires

### Q1
#### Solution

Chaque arête contribue une fois à la liste de chacune de ses deux extrémités, y compris en présence d'arêtes parallèles.

```ocaml
type graphe = int list array

let nombre_aretes (g : graphe) =
  Array.fold_left (fun acc l -> acc + List.length l) 0 g / 2
```

### Q2
#### Solution

```ocaml
let adj32 =
  [| [|1; 3|]; [|0; 2; 4|]; [|1; 5|];
     [|0; 4|]; [|1; 3; 5|]; [|2; 4|] |]
```

### Q3
#### Solution

```ocaml
let adjacence (g : graphe) = Array.map Array.of_list g
```

Il y a $n$ listes à convertir et la somme de leurs longueurs vaut $2m$. La complexité est **$\mathcal{O}(n+m)$**.

### Q4
#### Solution

Soient $x$ la colonne de $s$ et $y$ sa ligne, à partir de zéro.

Une arête verticale est à la position $y$ dans le bloc de la colonne $x$. Une arête horizontale est à la position $x$ dans le bloc de la ligne $y$, après toutes les verticales.

```ocaml
let rang (p, q) (s, t) =
  let x = s mod p and y = s / p in
  if t - s = p then x * (q - 1) + y
  else p * (q - 1) + y * (p - 1) + x
```

### Q5
#### Solution

```ocaml
let sommets (p, q) i =
  let v = p * (q - 1) in
  if i < v then
    let x = i / (q - 1) and y = i mod (q - 1) in
    let s = y * p + x in
    (s, s + p)
  else
    let j = i - v in
    let y = j / (p - 1) and x = j mod (p - 1) in
    let s = y * p + x in
    (s, s + 1)
```

Pour un rang valide, la première branche n'est jamais prise si $q=1$, ni la seconde si $p=1$.

### Q6
#### Solution

```ocaml
let quadrillage p q : graphe =
  let g = Array.make (p * q) [] in
  let m = p * (q - 1) + q * (p - 1) in
  for i = 0 to m - 1 do
    let s, t = sommets (p, q) i in
    g.(s) <- t :: g.(s);
    g.(t) <- s :: g.(t)
  done;
  g
```

## Partie II — Caractérisation des arbres

**II.A — Propriétés sur les arbres**

### Q7
#### Solution

L'accessibilité par un chemin est réflexive par le chemin de longueur nulle, symétrique par renversement d'un chemin et transitive par concaténation. C'est donc une relation d'équivalence. Chaque $C_s$ contient $s$, leur réunion est $S_n$ et, si deux composantes ont un sommet commun, elles sont toutes deux la classe de ce sommet, donc sont égales. **Les composantes distinctes forment une partition de $S_n$.**

### Q8
#### Solution

L'ensemble des longueurs des chemins de $s$ à $t$ est une partie non vide de $\mathbb N$. Son minimum est la longueur d'un des chemins. Si un sommet de ce chemin apparaissait aux indices $i<j$, on pourrait supprimer les $j-i$ pas allant de la première occurrence à la seconde, sans changer les extrémités. Cela contredirait la minimalité. **Les sommets d'un plus court chemin sont donc deux à deux distincts.**

### Q9
#### Solution

Si les extrémités de $a_k$ étaient déjà reliées dans $G_k$, un plus court chemin entre elles, complété par $a_k$, formerait un cycle de $G$. Les arêtes du chemin sont distinctes et l'arête ajoutée est nouvelle.

Ainsi, chaque insertion fusionne deux composantes distinctes et fait baisser leur nombre d'une unité. Pour un arbre non vide, ce nombre passe de $n$ à $1$ en $m$ insertions. Donc

$$\boxed{m=n-1}$$

### Q10
#### Solution

Pour $n\geq 1$, notons $u$ le nombre d'insertions qui fusionnent deux composantes. Le nombre final de composantes est $n-u$. Une insertion interne à une composante crée un cycle ; réciproquement, la dernière arête insérée d'un cycle est interne, les autres arêtes du cycle reliant déjà ses extrémités.

- Si $G$ est un arbre, il est connexe, acyclique et possède $n-1$ arêtes par Q9.
- Si $G$ est connexe avec $m=n-1$, alors $u=n-1=m$. Il n'y a aucune insertion interne, donc aucun cycle.
- Si $G$ est acyclique avec $m=n-1$, toutes les insertions fusionnent deux composantes ; il reste $n-m=1$ composante.

**Les trois propriétés sont équivalentes.** L'hypothèse de non-vacuité est nécessaire : si l'on déclare le graphe vide connexe par quantification universelle, il est aussi acyclique, mais n'a pas $n-1$ arêtes.

**II.B — Manipulation de partitions**

### Q11
#### Solution

```ocaml
let rec representant a s =
  if a.(s) < 0 then s else representant a a.(s)
```

### Q12
#### Solution

La plus grande hauteur correspond au code le plus négatif. À hauteurs égales, $t$ devient racine et son code diminue de un.

```ocaml
let union a s t =
  let ps = a.(s) and pt = a.(t) in
  if ps < pt then a.(t) <- s
  else begin
    a.(s) <- t;
    if ps = pt then a.(t) <- pt - 1
  end
```

### Q13
#### Solution

Par récurrence sur les réunions. Un singleton a hauteur nulle et cardinal $1$. À hauteurs inégales, la nouvelle hauteur est la plus grande des deux, et la partie correspondante est incluse dans la réunion : la borne est conservée. À hauteurs égales à $h$, la nouvelle hauteur est $h+1$ et les deux parties disjointes ont chacune au moins $2^h$ éléments. La réunion en a au moins $2^{h+1}$. Ainsi,

$$\boxed{|X|\geq 2^{h(s)}}$$

### Q14
#### Solution

Puisque $|X|\leq n$, la hauteur est au plus $\lfloor\log_2 n\rfloor$. La remontée dans `representant` coûte **$\mathcal{O}(1+\log n)$**. La fonction `union` reçoit directement deux représentants et effectue un nombre borné d'accès au tableau : **$\mathcal{O}(1)$**.

### Q15
#### Solution

On teste le nombre d'arêtes puis l'acyclicité selon Q10. Le test $s<t$ traite chaque arête une seule fois.

```ocaml
let est_un_arbre (g : graphe) =
  let n = Array.length g in
  if n = 0 then true
  else if nombre_aretes g <> n - 1 then false
  else
    let a = Array.make n (-1) in
    let ok = ref true in
    Array.iteri (fun s voisins ->
      List.iter (fun t ->
        if s < t then begin
          let rs = representant a s and rt = representant a t in
          if rs = rt then ok := false else union a rs rt
        end) voisins) g;
    !ok
```

Les parties maintenues sont les composantes des arêtes déjà traitées. L'égalité des représentants détecte donc exactement une insertion interne. La branche $n=0$ suit la définition littérale de la connexité du sujet ; avec la convention « un arbre est non vide », on y renvoie `false`.

## Partie III — Algorithme de Wilson : arbre couvrant aléatoire

### Q16
#### Solution

En suivant les successeurs à partir de `debut` et en s'arrêtant à `fin`, on obtient **$(1,2,5,4)$**.

### Q17
#### Solution

**La terminaison est presque sûre, mais il n'y a pas en général de borne déterministe sur le nombre de pas.** Par exemple, sur le chemin $0,1,2$ avec l'arbre réduit à $2$, la marche peut alterner arbitrairement longtemps entre $0$ et $1$.

Pour $n>1$, soit $D$ le degré maximal. Depuis toute extrémité courante hors de l'arbre, il existe un chemin de longueur au plus $L=n-1$ vers l'arbre. La probabilité conditionnelle de l'atteindre dans les $L$ prochains pas est au moins $\delta=D^{-L}>0$. En effet, il suffit de suivre ce chemin, et l'effacement des boucles ne change pas le nouveau sommet courant. Si $H$ est le temps d'atteinte, on en déduit par blocs successifs

$$\mathbb P(H>kL)\leq (1-\delta)^k.$$

Le majorant tend vers zéro. Pour $n=1$, aucune marche n'est nécessaire.

### Q18
#### Solution

```ocaml
type chemin = {debut : int; mutable fin : int; suivant : int array}

let marche_aleatoire adj parent s =
  let c = {debut = s; fin = s;
           suivant = Array.make (Array.length parent) (-1)} in
  while parent.(c.fin) = -2 do
    let v = c.fin in
    let voisins = adj.(v) in
    let u = voisins.(Random.int (Array.length voisins)) in
    c.suivant.(v) <- u;
    c.fin <- u
  done;
  c
```

Si $u$ n'est pas sur le chemin courant, l'écriture le prolonge. Si $u$ y figurait déjà, la lecture depuis `debut` s'arrête désormais à sa première occurrence : seul le préfixe jusqu'à $u$ subsiste. Les successeurs devenus inutiles n'ont pas à être effacés.

### Q19
#### Solution

```ocaml
let greffe parent c =
  let v = ref c.debut in
  while !v <> c.fin do
    let u = c.suivant.(!v) in
    parent.(!v) <- u;
    v := u
  done
```

Le père du point de greffe, déjà dans l'arbre, n'est pas modifié.

### Q20
#### Solution

```ocaml
let wilson (g : graphe) r =
  let adj = adjacence g in
  let parent = Array.make (Array.length g) (-2) in
  parent.(r) <- -1;
  for s = 0 to Array.length g - 1 do
    if parent.(s) = -2 then
      greffe parent (marche_aleatoire adj parent s)
  done;
  parent
```

Chaque chemin simple ne rencontre l'ancien arbre qu'en son dernier sommet. Sa greffe préserve donc la connexité et l'acyclicité. À la fin, tous les sommets ont été incorporés et la racine est restée $r$.

## Partie IV — Arbres couvrants et pavages par des dominos

**IV.A — Exemples**

### Q21
#### Solution

Dans la figure 7, on prolonge chaque domino issu d'une case noire jusqu'à la case noire suivante, puis on oublie le sens. Les indications $(2,4):S$ et $(4,2):W$ donnent par exemple les arêtes $\{9,5\}$ et $\{6,5\}$.

Les dominos gris indiqués occupent les blancs $(3,4)$ et $(6,1)$. Les arêtes $\{9,10\}$ et $\{3,7\}$ sont donc exclues.

Le sommet $3$ n'a plus que $2$ pour voisin possible. L'arête $\{2,3\}$ appartient donc aussi à l'arbre.

On obtient **l'arbre non enraciné suivant**.

```text
 8     9    10 -- 11
 |     |           |
 4 --  5 --  6 --  7
 |           |
 0     1 --  2 --  3
```

### Q22
#### Solution

Enraciner $\mathcal T_2$ en $0$. La figure 8 donne le tableau des pères `[|-1; 0; 6; 2; 0; 1; 5; 3; 9; 10; 6; 10|]`. Pour chaque sommet autre que $0$, placer un domino sur sa case noire et sur le blanc au milieu de l'arête menant à son père.

Les blancs restants sont ceux de l'arbre dual complémentaire. Orienter ses arêtes vers la face extérieure et placer pour chacune un domino de la case grise de l'enfant au blanc traversé. On obtient **11 dominos partant du noir et 6 du gris**. Dans le dessin ci-dessous, les lignes vont de haut en bas, deux lettres identiques forment un domino et le point indique le coin retiré.

```text
H H I I J K K
O O P P J Q Q
D L E F F N G
D L E M B N G
. A A M B C C
```

**IV.B — Calcul de l'arbre couvrant associé à un pavage**

### Q23
#### Solution

Depuis la case noire de $s$, lire la direction de son domino. Un pas dans cette direction mène au blanc couvert ; un second pas mène à la case noire du **père de $s$**. Dans le quadrillage, cela revient à prendre le voisin immédiat dans la direction lue.

### Q24
#### Solution

```ocaml
let coord_noire s = (2 * (s mod p), 2 * (s / p))
```

### Q25
#### Solution

```ocaml
type direction = S | W | N | E

let sommet_direction s d =
  let x = s mod p and y = s / p in
  match d with
  | S when y > 0 -> s - p
  | W when x > 0 -> s - 1
  | N when y + 1 < q -> s + p
  | E when x + 1 < p -> s + 1
  | _ -> -1
```

### Q26
#### Solution

```ocaml
let phi pavage =
  Array.init (p * q) (fun s ->
    if s = 0 then -1
    else
      let x, y = coord_noire s in
      sommet_direction s pavage.(x).(y))
```

## Partie V — Utilisation du dual pour la construction d'un pavage

**V.A — Graphe dual de $G_{p,q}$**

### Q27
#### Solution

Pour chaque rang, calculons le milieu blanc de l'arête et les numéros des deux faces situées de part et d'autre. La convention de `numero` donne $0$ du côté extérieur.

```ocaml
let blanc_faces i =
  let s, t = sommets (p, q) i in
  let xs, ys = coord_noire s and xt, yt = coord_noire t in
  let x = (xs + xt) / 2 and y = (ys + yt) / 2 in
  if xs = xt then
    (x, y, numero (x - 1, y), numero (x + 1, y))
  else
    (x, y, numero (x, y - 1), numero (x, y + 1))

let dual () : graphe =
  let d = Array.make ((p - 1) * (q - 1) + 1) [] in
  let m = p * (q - 1) + q * (p - 1) in
  for i = 0 to m - 1 do
    let _, _, f, h = blanc_faces i in
    d.(f) <- h :: d.(f);
    d.(h) <- f :: d.(h)
  done;
  d
```

Deux rangs donnant les mêmes faces provoquent deux ajouts distincts.

**V.B — Dual d'un arbre couvrant**

### Q28
#### Solution

Dans chaque face du quadrillage, relier le sommet dual aux milieux des côtés dans leur ordre cyclique. Cela découpe la face en secteurs, un par sommet du contour. On procède de même dans la face extérieure avec les côtés du bord. De part et d'autre de chaque demi-arête du quadrillage, les secteurs se rejoignent autour du même sommet primal ; les arcs du dual les séparent des secteurs des autres sommets. Ainsi, **les faces du dual correspondent exactement aux sommets du quadrillage**. Les deux faces incidentes à $a_i^*$ sont celles des deux extrémités de $a_i$. En dualisant de nouveau, on retrouve donc $G_{p,q}$, arête par arête, à la numérotation près.

### Q29
#### Solution

D'un cycle, on extrait un cycle simple en prenant une sous-marche fermée de longueur positive minimale entre deux occurrences d'un sommet. Pour distinguer les deux côtés de ce contour polygonal, on compte modulo deux les intersections d'une demi-droite avec le contour. On fixe une direction non parallèle aux côtés et on décale légèrement la demi-droite si elle passe par un sommet. Quand son origine se déplace sans franchir le contour, la parité reste constante. En effet, au passage de la demi-droite sur un sommet, deux intersections apparaissent ou disparaissent ensemble, ou une seule passe d'un côté incident à l'autre. Quand l'origine traverse l'intérieur d'un côté, une seule intersection est ajoutée ou retirée.

Les deux faces contiguës de part et d'autre d'une arête du contour ont donc des parités différentes. Pour les relier, un chemin dual devrait franchir une arête du contour. Or toutes les arêtes du contour sont dans $B$, donc aucune de leurs duales n'est dans $B^*$. **Le graphe de $B^*$ n'est pas connexe.**

### Q30
#### Solution

Le décompte des sommets et des arêtes donne

$$m=n+n^*-2.$$

Si $B$ est un arbre couvrant, il est connexe. Par Q28 et l'argument de Q29 appliqué au dessin dual, un cycle de $B^*$ séparerait des faces du dual, donc des sommets du primal. Les arêtes duales peuvent être tracées par des lignes polygonales. Deux arêtes parallèles distinctes forment elles aussi un contour simple.

Ainsi $B^*$ est acyclique. De plus $|B|=n-1$, d'où $|B^*|=n^*-1$. Par Q10, **$B^*$ est un arbre couvrant**.

Réciproquement, si $B^*$ est un arbre couvrant, sa connexité interdit tout cycle de $B$ par Q29, et son nombre d'arêtes donne $|B|=n-1$. Donc **$B$ est un arbre couvrant**.

### Q31
#### Solution

```ocaml
let vers_couple parent =
  let m = p * (q - 1) + q * (p - 1) in
  let b = Array.make m false and r = ref (-1) in
  Array.iteri (fun s t ->
    if t = -1 then r := s
    else b.(rang (p, q) (min s t, max s t)) <- true) parent;
  (!r, b)
```

### Q32
#### Solution

Initialiser les pères à `-2`, sauf celui de $r$ mis à `-1`. Faire un parcours en profondeur depuis $r$. Pour chaque voisin $t$ du sommet courant $s$, calculer le rang de l'arête, en ordonnant ses extrémités.

Si elle appartient à $B$ et que $t$ n'est pas découvert, inscrire $s$ comme père de $t$ puis poursuivre depuis $t$. L'arbre étant connexe, le parcours l'atteint tout entier.

**Le parcours se transpose au dual, mais pas le calcul du rang à partir des deux sommets.** Des arêtes parallèles ont les mêmes extrémités. On peut associer aux incidences duales leur rang primal, ou construire d'abord les listes d'adjacence de l'arbre retenu en parcourant ses rangs vrais avec `blanc_faces`, puis parcourir cet arbre.

### Q33
#### Solution

```ocaml
let vers_parent (r, b) =
  let parent = Array.make (p * q) (-2) in
  let rec visite s =
    List.iter (fun t ->
      if parent.(t) = -2 &&
         b.(rang (p, q) (min s t, max s t)) then begin
        parent.(t) <- s;
        visite t
      end) g.(s)
  in
  parent.(r) <- -1;
  visite r;
  parent
```

### Q34
#### Solution

`vers_couple` initialise $m$ booléens et traite $n$ cases en temps constant par case. `vers_parent` initialise $n$ cases, visite chaque sommet une fois et examine les $2m$ incidences des listes. **Les deux complexités sont $\mathcal{O}(n+m)$.**

### Q35
#### Solution

```ocaml
let arbre_dual parent =
  let _, b = vers_couple parent in
  vers_parent_etoile (0, Array.map not b)
```

**V.C — Calcul du pavage associé à un arbre couvrant**

### Q36
#### Solution

Pour chaque arête de $\mathcal T$ orientée de l'enfant au père, couvrir la case noire de l'enfant et le blanc de l'arête. Pour chaque arête orientée de $\mathcal T^*$, couvrir la case grise de l'enfant et le blanc de même rang.

Si le père dual est $0$, sa position n'est pas une coordonnée de l'échiquier. Parmi les côtés de la face enfant donnant sur l'extérieur, prendre **celui dont l'arête primale n'est pas dans $B$**. Il existe puisque le père est $0$ ; il est unique car deux telles arêtes formeraient un cycle de longueur deux dans $\mathcal T^*$. Le domino va jusqu'au blanc de ce côté.

Chaque case colorée à recouvrir est l'enfant d'une unique arête orientée. Chaque blanc est utilisé exactement une fois, puisque son rang est choisi soit dans le primal, soit dans le dual, jamais dans les deux. Les cases appariées sont voisines : **on obtient un pavage**, dont les dominos noirs redonnent $\mathcal T$.

### Q37
#### Solution

```ocaml
let direction_vers (u, v) (x, y) =
  match x - u, y - v with
  | 0, -1 -> S
  | -1, 0 -> W
  | 0, 1 -> N
  | 1, 0 -> E
  | _ -> invalid_arg "direction_vers"

let pavage_aleatoire () =
  let parent = wilson g 0 in
  let _, b = vers_couple parent in
  let pe = vers_parent_etoile (0, Array.map not b) in
  let pav = Array.make_matrix (2 * p - 1) (2 * q - 1) N in
  Array.iteri (fun i pris ->
    let x, y, f, h = blanc_faces i in
    let u, v =
      if pris then
        let s, t = sommets (p, q) i in
        coord_noire (if parent.(s) = t then s else t)
      else
        coord_grise (if pe.(f) = h then f else h)
    in
    pav.(u).(v) <- direction_vers (u, v) (x, y)) b;
  pav
```

Le parcours **par rang** conserve le bon blanc, même lorsque plusieurs arêtes duales ont les mêmes extrémités. Dans la branche duale, la face choisie est l'enfant et n'est donc jamais $0$.

### Q38
#### Solution

Pour pouvoir tirer **tous les pavages du rectangle**, on peut utiliser le rejet.

- Pour $2p$ colonnes et $2q-1$ lignes, tirer sur $E'_{p+1,q}$. Conserver les colonnes $1$ à $2p$ si aucun domino ne les relie à la colonne $0$. Sinon, recommencer.

  La colonne écartée est un segment de $2q-2$ cases, de pavage vertical unique.

- Pour $2p$ colonnes et $2q$ lignes, tirer sur $E'_{p+1,q+1}$. Garder le rectangle des cases $x\geq 1$, $y\geq 1$, sous la même condition de non-franchissement de son bord.

  Le complément est constitué d'une colonne de $2q$ cases et d'une ligne de $2p$ cases, disjointes et séparées par le coin manquant. Leur pavage est unique.

Chaque pavage voulu s'étend donc en exactement un pavage accepté. Celui-ci a une probabilité positive : Wilson peut suivre les pères de l'arbre prescrit à chaque marche. Les essais indépendants terminent presque sûrement, et **un tirage initial uniforme conserve l'uniformité après acceptation**.

Si l'on veut seulement produire *un* pavage aléatoire, on peut aussi compléter $E'_{p,q}$ par une colonne à gauche : apparier le coin manquant à sa nouvelle voisine, puis remplir le reste de la colonne verticalement. Pour le second format, ajouter encore une ligne pavée horizontalement. Cette solution sans rejet impose des dominos au bord.

## Bilan

La réunion par hauteur permet de reconnaître un arbre sans chercher explicitement de cycle. Wilson construit ensuite un arbre couvrant en greffant des marches dont seul le chemin effacé des boucles est conservé. Enfin, le **rang d'une arête** identifie simultanément une arête primale, une arête duale et une case blanche : c'est l'information qui permet de passer de l'arbre au pavage sans ambiguïté au bord.
