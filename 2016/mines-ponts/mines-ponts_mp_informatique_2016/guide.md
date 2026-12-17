# Mines-Ponts MP — Informatique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'informatique du concours Mines-Ponts, filière MP, session 2016 : durée **3 h**, calculatrice autorisée, **Caml obligatoire** — tous les programmes sont écrits en syntaxe OCaml, et l'énoncé autorise à réutiliser les fonctions des questions précédentes ainsi que des fonctions auxiliaires. Le sujet comporte **deux exercices indépendants et 24 questions** :

- **Exercice 1 — Graphe du Web (Q1–Q11)** : on modélise le Web comme un graphe orienté de pages reliées par des hyperliens, collecté par un *crawler*. On code d'abord des utilitaires de listes (Q1–Q4 : `aplatir`, `tri_fusion`, `unique` + dictionnaire), puis deux crawlers (Q5–Q6 : largeur et profondeur d'abord), la construction de la matrice d'adjacence du sous-graphe découvert (Q7), puis la matrice de surf aléatoire (Q8), le produit vecteur–matrice (Q9), le PageRank par itération (Q10) et son calcul complet sur un crawl (Q11). **Notions mobilisées** : listes et récursion en OCaml, complexité du tri fusion, dictionnaire (fonctions fournies en $O(\log n)$), parcours de graphe BFS/DFS avec marquage des sommets, tableaux à deux dimensions (`int vect vect`), matrices stochastiques, point fixe et norme 1.
- **Exercice 2 — Automates probabilistes (Q12–Q24)** : sur l'alphabet $\Sigma = \{0,1\}$, on calcule la probabilité $\Pr(u)$ d'un mot $u$ (somme des probabilités des chemins acceptants), on relie $\Pr(u) > 0$ aux automates non déterministes (Q16–Q17), on montre que tout langage rationnel est stochastique (Q18), puis on exploite les écritures finies en base 2 des probabilités dans $A_1$ (Q19–Q23) pour exhiber un langage stochastique non rationnel (Q24). **Notions mobilisées** : automates finis et déterminisation par sous-ensembles, langages rationnels, chaînes de Markov sur un graphe fini, écriture en base 2 d'un réel, théorème de Myhill–Nerode.

**Difficulté et gestion du temps** : 3 h pour 24 questions, soit environ 7 minutes par question. Les questions de code courtes et sûres (Q1–Q3, Q8–Q11) et les calculs directs (Q12, Q19–Q21) rapportent vite des points : les faire en premier. Les preuves (Q13, Q16, Q18, Q22–Q24) demandent plus de soin : Q13 et Q22–Q23 sont des récurrences sur la longueur du mot, Q16 est une équivalence d'existence de chemin, Q18 recycle un automate déterministe, Q24 combine Q23 et Myhill–Nerode. **Questions abordables à ne pas manquer** : Q1–Q5, Q8–Q12, Q15, Q19–Q21. **Limite de la source** : les schémas (mini-graphe, automates $A_0$ et $A_1$) sont des figures dans le PDF original ; mais le texte fournit la table complète de $A_0$, les exemples de sortie des Q5–Q7 qui déterminent les neuf arcs du mini-graphe, et les étiquettes de $A_1$ — aucune question ne dépend d'une figure illisible, et tout est recoupé dans la revue.

## Exercice 1 — Graphe du Web

Cet exercice enchaîne des utilitaires de listes (Q1–Q4) et un crawler double (Q5–Q7), puis le calcul du PageRank (Q8–Q11). **Rappels de cours** : en OCaml, une liste se traite le plus souvent par récursion sur la tête et la queue (`function [] -> ... | t :: q -> ...`) ; `l1 @ l2` concatène en recopiant `l1` ; `List.rev` renverse en $O(n)$. Le **tri fusion** coupe la liste en deux, trie chaque moitié récursivement et fusionne en $O(n)$ : $T(n) = 2T(n/2) + O(n) = O(n \log n)$. Un **dictionnaire** (type abstrait fourni ici) associe une valeur à chaque clef ; `ajoute`, `contient`, `valeur` coûtent $O(\log n)$ où $n$ est le nombre d'entrées. Pour un **parcours de graphe**, on maintient un ensemble/dictionnaire des sommets déjà rencontrés, et une file (BFS, premier arrivé premier visité) ou une pile (DFS, dernier arrivé premier visité). La **matrice d'adjacence** $G$ d'un graphe à $n$ sommets numérotés de 0 à $n-1$ vérifie $G_{ij}$ = nombre d'arcs de $i$ vers $j$. Enfin, une matrice **stochastique** a chaque ligne qui somme à 1 ; le PageRank est le vecteur propre de la matrice de surf aléatoire pour la valeur propre 1, calculé ici par itération $v \leftarrow vM$ jusqu'à convergence en norme 1.

### Q1
> [!INDICATION]
> Récursion sur la liste de couples : le premier élément du résultat est la première composante du premier couple.

> [!INDICATION]
> Pour le reste du couple `(x, lx)`, tous les éléments de `lx` viennent juste après `x` ; penser à l'opérateur de concaténation `@`.

#### Solution

```ocaml
let rec aplatir = function
  | [] -> []
  | (x, lx) :: suite -> x :: lx @ aplatir suite
```

Chaque couple `(x, lx)` contribue `x` puis les éléments de `lx`, dans l'ordre. Par exemple `aplatir [("a", ["b"; "c"]); ("d", ["e"])]` renvoie `["a"; "b"; "c"; "d"; "e"]`, ce qui correspond bien à la définition : `aplatir [(x1, lx1); ...; (xn, lxn)] = [x1; y11; ...; y1k1; x2; ...; yn1; ...; ynkn]`.

> [!METHODE]
> Pour aplatir une liste de « blocs » (élément + liste), on écrit la récursion directement sur la structure `x :: lx @ aplatir suite` : l'élément isolé précède toujours son bloc.

### Q2
> [!INDICATION]
> C'est l'algorithme de tri fusion classique : couper la liste en deux moitiés, trier récursivement chaque moitié, puis fusionner les deux listes triées.

> [!INDICATION]
> Dans la fusion, on compare les **secondes composantes** des couples de tête, et on prend d'abord celle qui est la plus grande (ordre décroissant).

> [!INDICATION]
> Pour la complexité : poser la récurrence sur le nombre n de couples, avec une fusion et un découpage linéaires.

#### Solution

```ocaml
let rec tri_fusion l =
  let n = List.length l in
  if n <= 1 then l
  else begin
    let rec scinde i acc = function
      | [] -> (List.rev acc, [])
      | t :: q ->
          if i = 0 then (List.rev acc, t :: q)
          else scinde (i - 1) (t :: acc) q
    in
    let g, d = scinde (n / 2) [] l in
    let rec fusion a b =
      match a, b with
      | [], _ -> b
      | _, [] -> a
      | (x, y) :: r, (x', y') :: s ->
          if y >= y' then (x, y) :: fusion r b
          else (x', y') :: fusion a s
    in
    fusion (tri_fusion g) (tri_fusion d)
  end
```

La fusion compare les secondes composantes et prend d'abord la plus grande ; le `>=` rend le tri **stable** (à composantes égales, l'élément de la moitié gauche passe d'abord). Complexité : la fusion et le découpage coûtent $O(n)$ à chaque niveau, et il y a $O(\log n)$ niveaux :

$$\boxed{T(n) = 2\,T(n/2) + O(n) \text{ donc } T(n) = O(n \log n)}$$

> [!PIEGE]
> Ne pas confondre l'ordre : on veut le tri **décroissant** sur la seconde composante, donc le test est `y >= y'` et pas `y <= y'`.

### Q3
> [!INDICATION]
> Parcourir la liste en maintenant deux accumulateurs : la liste des chaînes distinctes déjà vues (à l'envers) et un dictionnaire qui associe à chaque chaîne sa position.

> [!INDICATION]
> La position d'une chaîne nouvelle est simplement le nombre de chaînes distinctes déjà vues : maintenir un compteur.

> [!INDICATION]
> Renvoyer la liste des chaînes distinctes dans l'ordre de première occurrence : penser à renverser l'accumulateur en fin de parcours.

#### Solution

```ocaml
let unique liste =
  let rec aux dict l0 k = function
    | [] -> (List.rev l0, dict)
    | t :: q ->
        if contient t dict then aux dict l0 k q
        else aux (ajoute t k dict) (t :: l0) (k + 1) q
  in
  aux (dictionnaire_vide ()) [] 0 liste
```

`contient t dict` teste si la chaîne a déjà été vue ; si oui, on passe à la suite sans rien changer. Sinon, on l'ajoute au dictionnaire avec la position `k` (nombre de distincts déjà vus), on l'empile dans `l0`, et on incrémente `k`. À la fin, `List.rev l0` remet les chaînes dans l'ordre de première occurrence. Exemple : `unique ["x"; "zz"; "x"; "x"; "zz"; "yt"]` renvoie `(["x"; "zz"; "yt"], dict)` avec `x -> 0`, `zz -> 1`, `yt -> 2`.

### Q4
> [!INDICATION]
> Compter le nombre d'opérations de dictionnaire effectuées au total : une lecture par élément de la liste, une écriture par élément nouveau.

> [!INDICATION]
> Le dictionnaire contient au plus m entrées, où m est le nombre d'éléments distincts ; chaque opération coûte O(log m).

#### Solution

La boucle traite chacun des $n$ éléments exactement une fois. Pour chaque élément, `contient` coûte $O(\log m)$ (le dictionnaire a au plus $m$ entrées) ; `ajoute` n'est appelé que pour les $m$ éléments distincts, au coût $O(\log m)$ également. Le parcours et les mises à jour des accumulateurs sont en $O(1)$. D'où :

$$\boxed{\text{complexité de } \texttt{unique} = O(n \log m) \subseteq O(n \log n)}$$

### Q5
> [!INDICATION]
> Parcours en largeur : une **file** (FIFO) des pages à visiter, initialisée avec l'URL de départ, et un dictionnaire des pages déjà rencontrées.

> [!INDICATION]
> Quand on dépile une page v, on appelle `recupere_liens v` une fois, on ajoute le couple (v, l) au résultat, et on enfile les liens de l qui n'ont jamais été rencontrés.

> [!INDICATION]
> S'arrêter quand n pages distinctes ont été visitées, ou quand la file est vide.

#### Solution

```ocaml
let crawler_bfs n u =
  let visites = ref (ajoute u 1 (dictionnaire_vide ())) in
  let file = ref [u] in
  let res = ref [] in
  let compteur = ref 0 in
  while !compteur < n && !file <> [] do
    let v = List.hd !file in
    file := List.tl !file;
    let l = recupere_liens v in
    res := (v, l) :: !res;
    incr compteur;
    let rec enfile = function
      | [] -> ()
      | t :: q ->
          if contient t !visites then enfile q
          else begin
            visites := ajoute t 1 !visites;
            file := !file @ [t];
            enfile q
          end
    in
    enfile l
  done;
  List.rev !res
```

Le dictionnaire `visites` garantit que chaque page n'est enfilée (donc visitée, donc passée à `recupere_liens`) **au plus une fois** : le résultat ne contient que des pages distinctes, dans l'ordre de visite, et sa longueur est au plus $n$. Sur le mini-graphe de l'énoncé ($p_1 \to p_2, p_5$ ; $p_2 \to p_1, p_4$ ; $p_4 \to p_3, p_5$ ; $p_5 \to p_5$ ; $p_3 \to p_5, p_6$), on obtient bien l'exemple donné :

```ocaml
crawler_bfs 4 "p1"
= ["p1", ["p2"; "p5"]; "p2", ["p1"; "p4"]; "p5", ["p5"]; "p4", ["p3"; "p5"]]
```

> [!METHODE]
> BFS = file FIFO + marquage à l'enfilage. DFS (Q6) = pile LIFO + même marquage : ne changer que la structure de données et l'ordre d'empilement.

### Q6
> [!INDICATION]
> Même schéma que Q5, mais avec une **pile** (LIFO) : la page rencontrée le plus récemment est visitée en priorité.

> [!INDICATION]
> Pour respecter l'exemple de l'énoncé, empiler les voisins non encore vus en conservant leur ordre lexicographique en tête de pile (le premier lien de la liste doit finir au sommet).

#### Solution

```ocaml
let crawler_dfs n u =
  let visites = ref (ajoute u 1 (dictionnaire_vide ())) in
  let pile = ref [u] in
  let res = ref [] in
  let compteur = ref 0 in
  while !compteur < n && !pile <> [] do
    let v = List.hd !pile in
    pile := List.tl !pile;
    let l = recupere_liens v in
    res := (v, l) :: !res;
    incr compteur;
    let nouveaux = ref [] in
    List.iter
      (fun t ->
        if not (contient t !visites) then begin
          visites := ajoute t 1 !visites;
          nouveaux := t :: !nouveaux
        end)
      l;
    pile := List.rev !nouveaux @ !pile
  done;
  List.rev !res
```

`List.rev !nouveaux @ !pile` remet les nouveaux voisins dans l'ordre lexicographique avec le premier en tête de pile. Sur le mini-graphe :

```ocaml
crawler_dfs 4 "p1"
= ["p1", ["p2"; "p5"]; "p2", ["p1"; "p4"]; "p4", ["p3"; "p5"]; "p3", ["p5"; "p6"]]
```

(ordre de visite $p_1, p_2, p_4, p_3$), conforme à l'exemple de l'énoncé.

> [!PIEGE]
> Si l'on empile les voisins dans l'ordre inverse, le parcours DFS donne $p_1, p_5, p_4, \dots$ au lieu de $p_1, p_2, p_4, p_3$ : l'ordre d'empilement fait partie de la stratégie demandée.

### Q7
> [!INDICATION]
> Commencer par récupérer toutes les URL du crawl (visitées + découvertes) : penser à `aplatir` puis `unique` (Q1, Q3).

> [!INDICATION]
> Ensuite, pour chaque couple (v, lv) du crawl, chaque lien v → w incrémente l'entrée (indice de v, indice de w) de la matrice ; les pages découvertes mais non visitées auront une ligne nulle.

#### Solution

```ocaml
let construit_graphe crawl =
  let l, dict = unique (aplatir crawl) in
  let n = List.length l in
  let g = Array.make_matrix n n 0 in
  List.iter
    (fun (v, lv) ->
      let i = valeur v dict in
      List.iter
        (fun w ->
          let j = valeur w dict in
          g.(i).(j) <- g.(i).(j) + 1)
        lv)
    crawl;
  (l, g)
```

`aplatir crawl` produit la liste de toutes les URL (chaque page visitée suivie de ses liens) ; `unique` renvoie la liste `l` des URL distinctes dans l'ordre de première occurrence et le dictionnaire de leurs indices. Le remplissage ne parcourt que les couples `(v, lv)` **présents dans le crawl** : seules les pages visitées voient leurs liens comptés. Sur l'exemple de l'énoncé (crawl BFS de Q5) :

$$l = [\"p1\"; \"p2\"; \"p5\"; \"p4\"; \"p3\"]$$

$$
G = \begin{pmatrix}
0 & 1 & 1 & 0 & 0 \\
1 & 0 & 0 & 1 & 0 \\
0 & 0 & 1 & 0 & 0 \\
0 & 0 & 1 & 0 & 1 \\
0 & 0 & 0 & 0 & 0
\end{pmatrix}
$$

$p_3$ apparaît (découverte via $p_4$) avec une ligne nulle (non visitée dans ce crawl) ; $p_6$ n'apparaît pas (jamais découverte) : conforme à l'énoncé.

### Q8
> [!INDICATION]
> Pour chaque ligne i, calculer d'abord k_i = somme des G_ij (nombre de liens sortant de la page i).

> [!INDICATION]
> Deux cas : si k_i = 0, toute la ligne vaut 1/n ; sinon M_ij = (1−d)·G_ij/k_i + d/n.

#### Solution

```ocaml
let surf_aleatoire d g =
  let n = Array.length g in
  let m = Array.make_matrix n n 0. in
  for i = 0 to n - 1 do
    let k = ref 0 in
    for j = 0 to n - 1 do
      k := !k + g.(i).(j)
    done;
    for j = 0 to n - 1 do
      if !k = 0 then m.(i).(j) <- 1. /. float_of_int n
      else
        m.(i).(j) <-
          (1. -. d) *. float_of_int g.(i).(j) /. float_of_int !k
          +. d /. float_of_int n
    done
  done;
  m
```

Chaque ligne de $M$ somme à 1 : si $k_i > 0$, $\sum_j M_{ij} = (1-d) + d = 1$ ; si $k_i = 0$, $\sum_j M_{ij} = n \cdot \frac{1}{n} = 1$. C'est bien la matrice de la marche aléatoire du surfeur : avec probabilité $1-d$ il suit un lien sortant uniformément, avec probabilité $d$ il saute sur une page quelconque.

### Q9
> [!INDICATION]
> w_j = somme sur i de v_i · M_ij : on parcourt la colonne j de M, ou mieux on accumule pour chaque i la contribution v_i · M_ij à toutes les composantes.

#### Solution

```ocaml
let multiplie v m =
  let n = Array.length v in
  Array.init n (fun j ->
      let s = ref 0. in
      for i = 0 to n - 1 do
        s := !s +. v.(i) *. m.(i).(j)
      done;
      !s)
```

On calcule chaque composante $w_j = \sum_{i=0}^{n-1} v_i M_{ij}$ du produit $w = vM$ (vecteur ligne fois matrice).

### Q10
> [!INDICATION]
> Partir du vecteur uniforme (toutes les composantes égales à 1/n), puis itérer v ← multiplie v m.

> [!INDICATION]
> Tester l'arrêt avec la norme 1 de la différence : somme des valeurs absolues, `abs_float` en OCaml ; renvoyer le **dernier** vecteur calculé (v^(p+1)), pas l'avant-dernier.

#### Solution

```ocaml
let pagerank theta m =
  let n = Array.length m in
  let v = Array.make n (1. /. float_of_int n) in
  let rec boucle v =
    let w = multiplie v m in
    let ecart = ref 0. in
    for i = 0 to n - 1 do
      ecart := !ecart +. abs_float (w.(i) -. v.(i))
    done;
    if !ecart <= theta then w else boucle w
  in
  boucle v
```

On itère $v^{(p+1)} = v^{(p)} M$ et on s'arrête dès que $\lVert v^{(p+1)} - v^{(p)} \rVert_1 \le \theta$ ; la fonction renvoie $v^{(p+1)}$. (L'énoncé rappelle que l'algorithme termine dès que $d > 0$, par Perron–Frobenius.)

> [!METHODE]
> PageRank = itération d'une application linéaire contractante : partir d'une distribution uniforme, multiplier, tester la convergence en norme 1. Le seuil θ règle la précision, pas la valeur limite.

### Q11
> [!INDICATION]
> Enchaîner les fonctions précédentes : `construit_graphe`, puis `surf_aleatoire d`, puis `pagerank theta`.

> [!INDICATION]
> Il ne reste qu'à associer chaque URL de la liste l à sa composante du vecteur de scores, puis à trier par score décroissant avec `tri_fusion` (Q2).

#### Solution

```ocaml
let calcule_pagerank d theta crawl =
  let l, g = construit_graphe crawl in
  let m = surf_aleatoire d g in
  let v = pagerank theta m in
  let t = Array.of_list l in
  let n = Array.length v in
  let couples = List.init n (fun i -> (t.(i), v.(i))) in
  tri_fusion couples
```

On obtient la liste des couples `(u, s)` — une entrée par URL découverte dans le crawl — triée par score $s$ **décroissant** grâce à `tri_fusion`, qui compare justement les secondes composantes.

#### Compléments de cours — Exercice 1

**Listes en OCaml.** Récursion terminale sur `t :: q` ; `l1 @ l2` concatène en recopiant `l1` (coût $O(|l_1|)$) ; `List.rev` et `List.rev_append` sont linéaires. Pour construire une liste dans l'ordre, on accumule à l'envers puis on renverse (schéma utilisé en Q3).

**Tri fusion.** $T(n) = 2T(n/2) + \Theta(n)$ (fusion linéaire), donc $T(n) = \Theta(n \log n)$ comparaisons ; stable si la fusion départage les égalités du même côté.

**Parcours de graphe.** BFS : file FIFO, on marque les sommets à l'enfilage, ordre « par niveaux ». DFS : pile LIFO, ordre « on plonge dès qu'on découvre ». Dans les deux cas, le dictionnaire des sommets vus garantit que chaque sommet est traité une fois.

**Matrice de surf aléatoire et PageRank.** $M_{ij} = (1-d) G_{ij}/k_i + d/n$ si la page $i$ a $k_i > 0$ liens sortant, et $M_{ij} = 1/n$ sinon ; chaque ligne somme à 1. Le vecteur de PageRank est la distribution stationnaire $v = vM$, atteinte par itération depuis $v^{(0)}$ uniforme tant que $d > 0$ ; le critère d'arrêt est $\lVert v^{(p+1)} - v^{(p)} \rVert_1 \le \theta$.

## Exercice 2 — Automates probabilistes

Cet exercice introduit les **automates probabilistes** : mêmes ingrédients qu'un automate fini, mais la fonction de transition $\Pr(q,\alpha,q')$ est une probabilité, avec la normalisation $\sum_{q'} \Pr(q,\alpha,q') = 1$ pour tout $(q,\alpha)$. La probabilité d'un mot $u$ est la somme des probabilités des **chemins acceptants** pour $u$. **Rappels de cours** : un chemin est une suite de transitions ; sa probabilité est le produit des probabilités de ses transitions. Un automate **non déterministe** accepte un mot s'il existe au moins un chemin acceptant. Un langage est **rationnel** s'il est reconnu par un automate fini (déterministe ou non) ; les langages rationnels sont clos par union, concaténation, étoile, complément, et par **renversement** des mots. Le **théorème de Myhill–Nerode** dit qu'un langage est rationnel ssi son nombre de classes d'équivalence pour la relation « même ensemble de suffixes acceptants » est fini. Enfin, un réel de $[0,1[$ s'écrit $0,b_1 b_2 \dots_2 = \sum_i b_i 2^{-i}$ ; l'écriture est **finie** (un nombre fini de chiffres non nuls) ssi le réel est de la forme $m/2^n$ (dyadique).

Transitions de $A_0$ (données par le texte) : depuis $q_0$, $\Pr(q_0 \xrightarrow{0} q_0) = 3/4$, $\Pr(q_0 \xrightarrow{0} q_1) = 1/4$, $\Pr(q_0 \xrightarrow{1} q_0) = 1$ ; depuis $q_1$, $\Pr(q_1 \xrightarrow{0} q_0) = \Pr(q_1 \xrightarrow{1} q_0) = 1$. Transitions de $A_1$ (étiquettes de la figure) : depuis $q_0$, $\Pr(q_0 \xrightarrow{0} q_0) = 1$, $\Pr(q_0 \xrightarrow{1} q_0) = \Pr(q_0 \xrightarrow{1} q_1) = 1/2$ ; depuis $q_1$, $\Pr(q_1 \xrightarrow{0} q_0) = \Pr(q_1 \xrightarrow{0} q_1) = 1/2$, $\Pr(q_1 \xrightarrow{1} q_1) = 1$. Les deux automates ont $q_0$ initial et $F = \{q_1\}$.

### Q12
> [!INDICATION]
> $\Pr(\varepsilon)$ : un seul chemin de longueur nulle, partant de $q_0$ ; est-il acceptant ?

> [!INDICATION]
> Pour `0` puis `010`, lister **tous** les chemins d'étiquette donnée depuis $q_0$, calculer chacun, et ne sommer que ceux d'arrivée $q_1$.

#### Solution

- Mot vide : le seul chemin de longueur nulle est l'état $q_0$, de probabilité 1, d'arrivée $q_0 \notin F$ ; aucun chemin acceptant :

$$\boxed{\Pr(\varepsilon) = 0}$$

- Mot `0` : chemins $q_0 \xrightarrow{0} q_0$ (probabilité $\frac{3}{4}$, non acceptant) et $q_0 \xrightarrow{0} q_1$ (probabilité $\frac{1}{4}$, acceptant) :

$$\boxed{\Pr(0) = \frac{1}{4}}$$

- Mot `010` : les quatre chemins sont
  - $q_0 \xrightarrow{0} q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_0$ : $\frac{3}{4}\cdot 1 \cdot \frac{3}{4} = \frac{9}{16}$, non acceptant ;
  - $q_0 \xrightarrow{0} q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_1$ : $\frac{3}{4}\cdot 1 \cdot \frac{1}{4} = \frac{3}{16}$, acceptant ;
  - $q_0 \xrightarrow{0} q_1 \xrightarrow{1} q_0 \xrightarrow{0} q_0$ : $\frac{1}{4}\cdot 1 \cdot \frac{3}{4} = \frac{3}{16}$, non acceptant ;
  - $q_0 \xrightarrow{0} q_1 \xrightarrow{1} q_0 \xrightarrow{0} q_1$ : $\frac{1}{4}\cdot 1 \cdot \frac{1}{4} = \frac{1}{16}$, acceptant.

$$\boxed{\Pr(010) = \frac{3}{16} + \frac{1}{16} = \frac{1}{4}}$$

### Q13
> [!INDICATION]
> Commencer par montrer, par récurrence sur |u|, que la somme des Pr(ρ) sur **tous** les chemins pour u vaut 1 : la normalisation $\sum_{q'} \Pr(q,\alpha,q') = 1$ fait télescoper le produit.

> [!INDICATION]
> Pour l'hérédité, écrire u = vα et décomposer chaque chemin pour u en un chemin pour v prolongé d'une transition.

> [!INDICATION]
> Conclure en séparant les chemins acceptants et non acceptants dans la somme égale à 1.

#### Solution

Montrons par récurrence sur $|u|$ que $\sum_{\rho \text{ chemin pour } u} \Pr(\rho) = 1$. Si $u = \varepsilon$, le seul chemin est l'état $q_0$, de probabilité 1. Si $u = v\alpha$, tout chemin pour $u$ s'écrit uniquement $\rho = \rho' \cdot (q \xrightarrow{\alpha} q')$ avec $\rho'$ chemin pour $v$ d'arrivée $q$, donc :

$$\sum_{\rho} \Pr(\rho) = \sum_{\rho'} \Pr(\rho') \sum_{q'} \Pr(q, \alpha, q') = \sum_{\rho'} \Pr(\rho') \cdot 1 = 1$$

par hypothèse de récurrence. En isolant dans cette somme les chemins acceptants (arrivée dans $F$), dont la somme est $\Pr(u)$ par définition :

$$\boxed{\Pr(u) = 1 - \sum_{\rho \text{ non acceptant pour } u} \Pr(\rho)}$$

### Q14
> [!INDICATION]
> Quelles transitions arrivent en q1 ? Une seule : depuis q0, par la lettre 0.

> [!INDICATION]
> Quelles transitions partent d'une lettre 1 ? Toutes arrivent en q0. Que vaut Pr(u) pour un mot finissant par 1 ?

> [!INDICATION]
> Pour Pr(u) = 1, remarquer que depuis q0 la lettre 0 peut aussi boucler sur q0 (probabilité 3/4) : construire un chemin non acceptant de probabilité strictement positive pour tout mot finissant par 0.

#### Solution

Une transition d'arrivée en $q_1$ n'existe que depuis $q_0$, par la lettre $0$. Donc $u$ admet un chemin acceptant de probabilité $> 0$ ssi $u$ est non vide et se termine par $0$. Toute transition étiquetée par $1$ arrive en $q_0$, donc tout mot se terminant par $1$ n'a que des chemins d'arrivée $q_0$. Ainsi :

$$\boxed{\Pr(u) = 0 \iff u = \varepsilon \text{ ou } u \text{ se termine par } 1}$$

Si $u$ se termine par $0$, le chemin qui boucle sur $q_0$ à chaque lettre (transition $q_0 \xrightarrow{0} q_0$ de probabilité $\frac{3}{4}$, transition $q_0 \xrightarrow{1} q_0$ de probabilité 1) est un chemin pour $u$ de probabilité $(3/4)^{\#\{i : u_i = 0\}} > 0$, d'arrivée $q_0$ : non acceptant, donc $\Pr(u) < 1$. Finalement :

$$\boxed{\{u \in \Sigma^* : \Pr(u) = 1\} = \varnothing}$$

> [!PIEGE]
> L'ensemble des mots de probabilité 1 est **vide** : la boucle $q_0 \xrightarrow{0} q_0$ de probabilité 3/4 empêche toute certitude d'atteindre $q_1$. Ne pas répondre « les mots finissant par 0 ».

### Q15
> [!INDICATION]
> D'après Q14, quels mots ont une probabilité non nulle ?

#### Solution

Ce sont exactement les mots non vides se terminant par $0$ :

$$\boxed{L = \{\Pr(u) > 0\} = \Sigma^*\,0 \text{, d'expression rationnelle } (0 \mid 1)^*\,0}$$

### Q16
> [!INDICATION]
> Construire un automate non déterministe sur le **même** ensemble d'états Q, le même état initial et les mêmes états finals, en ne gardant comme transitions que celles de probabilité strictement positive.

> [!INDICATION]
> Pour la preuve : Pr(ρ) > 0 ssi toutes les transitions de ρ sont de probabilité > 0 (c'est un produit) ; et Pr(u), somme de termes positifs, est > 0 ssi l'un d'eux l'est.

#### Solution

Soit $A' = (Q, q_0, F, \delta)$ avec $\delta(q, \alpha) = \{\, q' \in Q \mid \Pr(q, \alpha, q') > 0 \,\}$. Alors $u \in L(A')$ ssi il existe un chemin $q_0 \xrightarrow{u} q_f$ dans $A'$ avec $q_f \in F$, c'est-à-dire un chemin $\rho$ pour $u$ dans $A$ dont toutes les transitions ont une probabilité strictement positive — ce qui équivaut à $\Pr(\rho) = \prod \Pr(\text{transitions}) > 0$. Comme $\Pr(u) = \sum_{\rho \text{ acceptant}} \Pr(\rho)$ est une somme de termes positifs :

$$\boxed{u \in L(A') \iff \Pr(u) > 0}$$

### Q17
> [!INDICATION]
> Appliquer la construction de Q16 à A0 : lister les transitions de probabilité strictement positive.

> [!INDICATION]
> Déterminiser par la construction des sous-ensembles : partir de {q0} et calculer les transitions 0 et 1 des états accessibles.

#### Solution

L'automate non déterministe $A'$ associé à $A_0$ a pour transitions $q_0 \xrightarrow{0} q_0$, $q_0 \xrightarrow{0} q_1$, $q_0 \xrightarrow{1} q_0$, $q_1 \xrightarrow{0} q_0$, $q_1 \xrightarrow{1} q_0$ ; il reconnaît $(0 \mid 1)^* 0$ (Q14–Q15). Construction des sous-ensembles (états accessibles) :

| état | lecture de 0 | lecture de 1 |
|---|---|---|
| $A = \{q_0\}$ (initial) | $B = \{q_0, q_1\}$ | $A$ |
| $B = \{q_0, q_1\}$ (final) | $B$ | $A$ |

L'automate déterministe $A \xrightarrow{0} B$, $A \xrightarrow{1} A$, $B \xrightarrow{0} B$, $B \xrightarrow{1} A$, d'état initial $A$ et d'état final $B$, reconnaît exactement les mots se terminant par $0$ — c'est le DFA minimal de $(0 \mid 1)^* 0$.

### Q18
> [!INDICATION]
> Partir d'un automate **déterministe complet** reconnaissant L (compléter par un puits si nécessaire), et mettre la probabilité 1 sur chacune de ses transitions, 0 ailleurs.

> [!INDICATION]
> Pour ce nouvel automate probabiliste, combien y a-t-il de chemins pour un mot u donné ? Que vaut Pr(u) selon que u ∈ L ou non ? Conclure avec η = 0.

#### Solution

Soit $L$ rationnel, reconnu par un DFA complet $A' = (Q, q_0, F, \delta)$. Posons $\Pr(q, \alpha, q') = 1$ si $q' = \delta(q, \alpha)$, et $0$ sinon : la normalisation $\sum_{q'} \Pr(q,\alpha,q') = 1$ est satisfaite. Pour tout mot $u$, il existe un unique chemin pour $u$ dans $A$, de probabilité 1, acceptant ssi $u \in L$. Donc $\Pr(u) = 1$ si $u \in L$, et $\Pr(u) = 0$ sinon. Avec $\eta = 0 \in [0,1[$ :

$$\boxed{L_0(A) = \{\, u : \Pr(u) > 0 \,\} = L}$$

Tout langage rationnel est donc stochastique.

> [!METHODE]
> Un automate déterministe se « probabilise » trivialement (probabilité 1 sur chaque transition) : le seuil η = 0 isole alors exactement le langage reconnu. C'est le pont entre langages rationnels et langages stochastiques.

### Q19
> [!INDICATION]
> La probabilité d'un chemin est le produit des probabilités de ses transitions ; lire chaque probabilité sur la figure de A1.

> [!INDICATION]
> Pour l'écriture en base 2 de 1/8 : penser aux puissances de 2.

#### Solution

Le chemin $q_0 \xrightarrow{0} q_0 \xrightarrow{1} q_1 \xrightarrow{1} q_1 \xrightarrow{0} q_0 \xrightarrow{1} q_1$ a pour probabilité :

$$\Pr(\rho) = 1 \cdot \frac{1}{2} \cdot 1 \cdot \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{8}$$

$$\boxed{\Pr(\rho) = \frac{1}{8} = 0{,}001_2}$$

### Q20
> [!INDICATION]
> Lister tous les chemins d'étiquette 10 depuis q0 (il y en a trois), calculer chacun, ne garder que ceux d'arrivée q1.

#### Solution

Chemins d'étiquette `10` depuis $q_0$ :
- $q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_0$ : $\frac{1}{2} \cdot 1 = \frac{1}{2}$, arrivée $q_0$ ;
- $q_0 \xrightarrow{1} q_1 \xrightarrow{0} q_0$ : $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$, arrivée $q_0$ ;
- $q_0 \xrightarrow{1} q_1 \xrightarrow{0} q_1$ : $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$, arrivée $q_1$ (acceptant).

$$\boxed{\Pr(10) = \frac{1}{4} = 0{,}01_2}$$

### Q21
> [!INDICATION]
> Méthode efficace : propager les masses de probabilité sur les deux états, lettre par lettre (programmation dynamique), en partant de la masse 1 en q0.

> [!INDICATION]
> La probabilité du mot est la masse totale arrivée en q1 à la fin ; convertir le résultat en base 2.

#### Solution

Propagation des masses, en partant de la masse 1 en $q_0$ :

- après `1` : $q_0 : \frac{1}{2}$, $q_1 : \frac{1}{2}$ ;
- après `11` : $q_0 : \frac{1}{4}$, $q_1 : \frac{3}{4}$ ;
- après `110` : $q_0 : \frac{5}{8}$, $q_1 : \frac{3}{8}$ ;
- après `1101` : $q_0 : \frac{5}{16}$, $q_1 : \frac{11}{16}$.

$$\boxed{\Pr(1101) = \frac{11}{16} = 0{,}1011_2}$$

> [!METHODE]
> Dès qu'un automate probabiliste a peu d'états, la programmation dynamique (vecteur de masses × matrices de transition lettre par lettre) remplace avantageusement l'énumération des chemins.

### Q22
> [!INDICATION]
> Quelles sont les valeurs possibles des probabilités de transition de A1 ? Ce sont des puissances de 2.

> [!INDICATION]
> Un chemin pour un mot de longueur n est un produit de n telles puissances : sa probabilité est 2^(−k) avec k ≤ n. Une somme finie de tels termes est un multiple de 2^(−n).

> [!INDICATION]
> Pour prouver que l'écriture est correcte : écrire m en binaire sur n bits et relire la définition de 0,b1...bn₂.

#### Solution

Toutes les probabilités de transition de $A_1$ valent $1 = 2^0$ ou $\frac{1}{2} = 2^{-1}$. Pour un mot $u$ de longueur $n$ et un chemin $\rho$ pour $u$, $\Pr(\rho) = 2^{-w(\rho)}$ avec $w(\rho) \le n$ ($w(\rho)$ = nombre de transitions de probabilité $\frac{1}{2}$ dans $\rho$). Il y a au plus $2^n$ chemins pour $u$, donc :

$$\Pr(u) = \sum_{\rho \text{ acceptant pour } u} 2^{-w(\rho)} = \frac{m}{2^n}, \qquad m = \sum_{\rho \text{ acceptant}} 2^{\,n - w(\rho)} \in \mathbb{N}$$

Écrivons $m = \sum_{i=1}^{n} b_i\, 2^{n-i}$ en binaire sur $n$ bits. Alors :

$$\boxed{\Pr(u) = \frac{m}{2^n} = \sum_{i=1}^{n} b_i\, 2^{-i} = 0{,}b_1 b_2 \dots b_n{}_2}$$

L'écriture finie en base 2 existe (au plus $n$ chiffres après la virgule) et est correcte : la dernière égalité est la définition même de la notation positionnelle en base 2 appliquée à $m/2^n$.

### Q23
> [!INDICATION]
> Poser g(u) = 0,αn...α1₂ pour u = α1...αn, et établir les relations de récurrence de g : g(v0) et g(v1) en fonction de g(v).

> [!INDICATION]
> Côté automate, exprimer Pr(v0) et Pr(v1) en fonction de p_v = masse des chemins pour v arrivant en q1 (la masse en q0 vaut 1 − p_v) ; utiliser les transitions de A1.

> [!INDICATION]
> Conclure par récurrence sur |u| que Pr(u) = g(u), puis reformuler L_η(A1).

#### Solution

Soit $u = \alpha_1 \dots \alpha_n$ et $g(u) = 0,\alpha_n \dots \alpha_1{}_2$. On a $g(\varepsilon) = 0 = \Pr(\varepsilon)$ et, pour toute lettre $\alpha \in \{0,1\}$ :

$$g(v\alpha) = \frac{\alpha + g(v)}{2}$$

Montrons par récurrence que $\Pr(u) = g(u)$. Soit $p_v$ la masse totale des chemins pour $v$ d'arrivée $q_1$ (donc $\Pr(v) = p_v$ et la masse en $q_0$ vaut $1 - p_v$). D'après les transitions de $A_1$ :

- $\Pr(v0) = p_v \cdot \Pr(q_1 \xrightarrow{0} q_1) = \frac{p_v}{2}$ (car $\Pr(q_0 \xrightarrow{0} q_1) = 0$) ;
- $\Pr(v1) = (1 - p_v)\cdot\frac{1}{2} + p_v \cdot 1 = \frac{1 + p_v}{2}$.

Si $\Pr(v) = g(v) = p_v$, alors $\Pr(v0) = \frac{g(v)}{2} = g(v0)$ et $\Pr(v1) = \frac{1+g(v)}{2} = g(v1)$ : l'hérédité est prouvée. Donc pour tout $u = \alpha_1\dots\alpha_n$ :

$$\boxed{\Pr(u) = 0,\alpha_n \alpha_{n-1} \dots \alpha_1{}_2}$$

et par définition de $L_\eta$ :

$$\boxed{L_\eta(A_1) = \{\,\alpha_1 \dots \alpha_n \in \Sigma^* \mid 0,\alpha_n \dots \alpha_1{}_2 > \eta \,\}}$$

(Vérification sur les exemples : $\Pr(10) = 0{,}01_2 = \frac{1}{4}$ et $\Pr(1101) = 0{,}1011_2 = \frac{11}{16}$, conformes à Q20–Q21.)

### Q24
> [!INDICATION]
> Choisir η **irrationnel** dans [0,1[ (ex. √2/2). Par Q23, L_η(A1) est le renversé de D_η = {x : 0,x₂ > η} ; les rationnels sont clos par renversement, donc il suffit de montrer que D_η n'est pas rationnel.

> [!INDICATION]
> Myhill–Nerode : considérer les préfixes p_m de l'écriture binaire de η. Montrer qu'ils sont deux à deux distinguables, en utilisant que l'écriture de η n'est pas ultimement périodique (η irrationnel).

> [!INDICATION]
> Pour distinguer p_m et p_n (m < n) : poser t_m la « queue » 0,e_{m+1}e_{m+2}...₂ ; on a p_m z ∈ D_η ssi 0,z₂ > t_m ; les t_m sont deux à deux distincts, donc on choisit z entre t_m et t_n.

#### Solution

Prenons $\eta = \frac{\sqrt{2}}{2} \in [0,1[$, irrationnel. Par définition $L_\eta(A_1)$ est stochastique (témoin $A_1$). D'après Q23 :

$$L_\eta(A_1) = \{\alpha_1\dots\alpha_n : 0,\alpha_n\dots\alpha_1{}_2 > \eta\} = \mathrm{rev}(D_\eta), \qquad D_\eta = \{x \in \Sigma^* : 0,x_2 > \eta\}$$

Les langages rationnels étant clos par renversement, si $L_\eta(A_1)$ était rationnel, $D_\eta$ le serait aussi. Montrons que $D_\eta$ ne l'est pas. Écrivons $\eta = 0,e_1 e_2 e_3 \dots_2$ ; comme $\eta$ est irrationnel, cette écriture n'est pas ultimement périodique. Pour $m \ge 1$, soit $p_m = e_1 \dots e_m$ et $t_m = 0,e_{m+1} e_{m+2} \dots_2$, de sorte que $\eta = 0,p_m{}_2 + t_m/2^m$. Alors pour tout suffixe $z$ :

$$0,p_m z{}_2 > \eta \iff 0,z_2 > t_m$$

Les $t_m$ sont deux à deux distincts : si $t_m = t_n$ avec $m < n$, l'écriture de $\eta$ serait périodique de période $n-m$ à partir du rang $m+1$, donc ultimement périodique, ce qui characterise les rationnels — contradiction. Pour $m < n$ avec $t_m < t_n$, un préfixe assez long $z$ de l'écriture de $t_n$ vérifie $t_m < 0,z_2 < t_n$ (il approche $t_n$ par valeurs inférieures et finit par dépasser $t_m$) ; alors $p_m z \in D_\eta$ et $p_n z \notin D_\eta$. Les préfixes $p_m$ forment donc une infinité de classes de Myhill–Nerode deux à deux distinctes : par le théorème de Myhill–Nerode, $D_\eta$ n'est pas rationnel, donc $L_\eta(A_1)$ non plus.

$$\boxed{\text{Il existe des langages stochastiques qui ne sont pas rationnels.}}$$

> [!PIEGE]
> Un seuil dyadique (ex. η = 1/3 ou 1/2) ne convient pas ici : pour η = 1/3, on trouve même D_η = (01)*1Σ*, qui est rationnel. C'est le caractère non ultimement périodique de l'écriture de η qui fait marcher l'argument.

#### Compléments de cours — Exercice 2

**Automates probabilistes.** $\Pr(u)$ est la somme des probabilités des chemins acceptants pour $u$ ; la somme sur **tous** les chemins pour $u$ vaut toujours 1 (récurrence sur $|u|$, Q13). Conséquence : $\Pr(u) > 0$ ssi l'automate non déterministe des transitions de probabilité $> 0$ accepte $u$ (Q16).

**Langages stochastiques.** $L_\eta(A) = \{u : \Pr(u) > \eta\}$. Tout langage rationnel est stochastique (Q18 : DFA probabilisé, seuil 0). La réciproque est fausse (Q24) : avec $A_1$, $\Pr(u) = 0,\mathrm{rev}(u)_2$ (Q23), et pour $\eta$ irrationnel le seuil découpe dans l'ordre lexicographique des écritures binaires, ce qui donne un langage non rationnel (Myhill–Nerode sur les préfixes de l'écriture de $\eta$).

**Écriture en base 2.** $0,b_1 b_2 \dots b_n{}_2 = \sum b_i 2^{-i} = m/2^n$ avec $m = (b_1 \dots b_n)_2$ : les réels à écriture binaire **finie** sont exactement les dyadiques $m/2^n$. Dans $A_1$, toutes les probabilités de transition sont dyadiques de dénominateur 2, donc $\Pr(u)$ est dyadique de dénominateur $2^{|u|}$ (Q22).

**Myhill–Nerode.** Deux préfixes sont distinguables s'il existe un suffixe z tel qu'exactement l'un des deux mots concaténés appartient au langage ; un langage rationnel a un nombre fini de classes, et réciproquement. Utilisé en Q24 avec les préfixes de l'écriture binaire d'un irrationnel.

## Bilan

**Méthodes à retenir** :

- **Côté Caml (exercice 1)** : récursion sur les listes avec accumulateurs renversés (Q1, Q3) ; tri fusion $O(n \log n)$ avec comparaison sur une composante (Q2) ; dictionnaire pour le marquage en $O(\log m)$ par opération (Q3–Q5) ; BFS = file FIFO, DFS = pile LIFO, dans les deux cas marquage des sommets vus (Q5–Q6) ; matrice d'adjacence construite en parcourant les arcs découverts (Q7) ; matrice de surf aléatoire (ligne uniforme si pas de lien sortant) (Q8) ; itération $v \leftarrow vM$ jusqu'à convergence en norme 1 (Q10–Q11).
- **Côté automates (exercice 2)** : énumération ou propagation dynamique des masses sur les chemins (Q12, Q20–Q21) ; récurrence sur la longueur du mot pour sommer les probabilités des chemins (Q13) et pour les écritures en base 2 (Q22–Q23) ; équivalence « probabilité strictement positive » = « transition d'un automate non déterministe » (Q16–Q17) ; déterminisation par sous-ensembles (Q17) ; un DFA se probabilise avec des probabilités 1, donc tout rationnel est stochastique avec $\eta = 0$ (Q18) ; pour $A_1$, $\Pr(u) = 0,\mathrm{rev}(u)_2$ exactement (Q23) ; seuil irrationnel + Myhill–Nerode pour un stochastique non rationnel (Q24).

**Pré-requis à revoir** : listes et récursion en OCaml (`@`, `List.rev`, `Array.init`, `Array.make_matrix`), complexité du tri fusion, parcours de graphe BFS/DFS, matrices stochastiques et point fixe, automates finis et déterminisation, langages rationnels et leurs closures (renversement), écriture en base 2 des réels, théorème de Myhill–Nerode.

**Questions classiques transposables** : Q2 (tri fusion partiel), Q3–Q4 (numéroter des éléments distincts via un dictionnaire), Q5–Q6 (BFS/DFS avec marquage), Q7 (matrice d'adjacence d'un graphe implicite), Q10 (itération matricielle avec critère d'arrêt en norme 1), Q13 (somme des probabilités des chemins = 1), Q16 (transitions positives), Q18 (tout rationnel est stochastique), Q23 (probabilité = valeur binaire du mot renversé), Q24 (stochastique non rationnel).

**Limites** : les schémas du sujet (mini-graphe, figures de $A_0$ et $A_1$) sont des images dans le PDF original ; le mini-graphe est entièrement déterminé par les exemples des Q5–Q7 (neuf arcs), $A_0$ par sa table textuelle, $A_1$ par ses étiquettes, et ces lectures sont recoupées entre elles (normalisation des probabilités, exemples de sorties, cohérence avec Q23) — voir la revue. Aucune question n'a été traitée à partir d'une figure illisible.
