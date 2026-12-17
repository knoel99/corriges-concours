# Mines-Ponts MP — Informatique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'informatique du concours Mines-Ponts, filière MP, session 2016 : durée 3 h, calculatrice autorisée, **Caml obligatoire** (programmes écrits en syntaxe OCaml). Le sujet comporte **deux exercices indépendants et 24 questions** :

- **Exercice 1 — Graphe du Web (Q1–Q11)** : fonctions utilitaires sur les listes (`aplatir`, `tri_fusion`, `unique` avec un dictionnaire), crawler en largeur puis en profondeur, construction de la matrice d'adjacence d'un crawl, matrice de surf aléatoire et calcul itératif du PageRank ;
- **Exercice 2 — Automates probabilistes (Q12–Q24)** : probabilité d'un mot dans un automate probabiliste sur $\Sigma = \{0,1\}$, lien avec les automates non déterministes, langages stochastiques $L_\eta(A)$, écritures finies en base 2 et comparaison de $0,\alpha_1\dots\alpha_n{}_2$ à un seuil $\eta$.

**Figures** : le mini-graphe est entièrement déterminé par les exemples des Q5–Q7 (neuf hyperliens : $p_1 \to p_2, p_5$ ; $p_2 \to p_1, p_4$ ; $p_3 \to p_5, p_6$ ; $p_4 \to p_3, p_5$ ; $p_5 \to p_5$ ; $p_6$ sans lien sortant), la table de $A_0$ est donnée dans le texte, et les étiquettes de $A_1$ également ; aucune réponse ne dépend d'une figure illisible.

## Exercice 1 — Graphe du Web

### Q1
#### Solution

```ocaml
let rec aplatir = function
  | [] -> []
  | (x, lx) :: suite -> x :: lx @ aplatir suite
```

Chaque couple `(x, lx)` contribue `x` puis les éléments de `lx`, dans l'ordre. Par exemple `aplatir [("a", ["b"; "c"]); ("d", ["e"])]` renvoie `["a"; "b"; "c"; "d"; "e"]`.

### Q2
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

On coupe la liste en deux moitiés, on trie récursivement chaque moitié, puis on fusionne en prenant à chaque étape le couple de plus grande seconde composante (ordre **décroissant** ; le `>=` conserve la stabilité). Coût de la fusion : $O(n)$ à chaque niveau, et il y a $O(\log n)$ niveaux :

$$\boxed{T(n) = 2\,T(n/2) + O(n) \text{ donc } T(n) = O(n \log n)}$$

### Q3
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

`dict` associe à chaque chaîne déjà vue sa position dans `l0` ; `l0` est construite à l'envers (chaîne la plus récente en tête) et renversée à la fin, ce qui donne l'ordre de première occurrence. `k` est le nombre de chaînes distinctes déjà vues, donc la position de la prochaine chaîne nouvelle. Exemple : `unique ["x"; "zz"; "x"; "x"; "zz"; "yt"]` renvoie `(["x"; "zz"; "yt"], dict)` avec `x -> 0`, `zz -> 1`, `yt -> 2`.

### Q4
#### Solution

La boucle traite les $n$ éléments de la liste une fois. Pour chaque élément, `contient` coûte $O(\log m)$ où $m$ est le nombre d'entrées du dictionnaire (au plus le nombre d'éléments distincts), et `ajoute` n'est appelé que pour les éléments nouveaux, au coût $O(\log m)$ également. D'où :

$$\boxed{\text{complexité de } \texttt{unique} = O(n \log m) \subseteq O(n \log n)}$$

### Q5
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

Parcours en largeur : la file FIFO contient les pages découvertes non encore visitées ; le dictionnaire `visites` mémorise les pages déjà rencontrées, donc chaque page n'est visitée (et `recupere_liens` appelée sur elle) **au plus une fois**, et seules des pages distinctes figurent dans le résultat. Sur le mini-graphe, `crawler_bfs 4 "p1"` renvoie bien :

```ocaml
["p1", ["p2"; "p5"]; "p2", ["p1"; "p4"]; "p5", ["p5"]; "p4", ["p3"; "p5"]]
```

(ordre de visite $p_1, p_2, p_5, p_4$).

### Q6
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

Même principe avec une pile LIFO : en empilant les voisins non encore vus en conservant leur ordre lexicographique en tête de pile, la page rencontrée **le plus récemment** est visitée en priorité. Sur le mini-graphe, `crawler_dfs 4 "p1"` renvoie :

```ocaml
["p1", ["p2"; "p5"]; "p2", ["p1"; "p4"]; "p4", ["p3"; "p5"]; "p3", ["p5"; "p6"]]
```

(ordre de visite $p_1, p_2, p_4, p_3$), conforme à l'exemple de l'énoncé.

### Q7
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

`aplatir crawl` aplati en une liste toutes les URL visitées et tous les liens découverts ; `unique` renvoie la liste `l` des URL distinctes (dans l'ordre de première occurrence) et le dictionnaire de leurs indices. Ensuite, pour chaque couple `(v, lv)` du crawl (chaque page **visitée**), chaque lien $v \to w$ incrémente `g.(i).(j)`. Ainsi les pages découvertes mais non visitées (comme $p_3$ dans le crawl BFS) figurent dans `l` avec une ligne nulle, et leurs propres liens (non récupérés) n'apparaissent pas. Sur l'exemple de l'énoncé :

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

### Q8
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

$k_i = \sum_j G_{ij}$ est le nombre de liens sortant de la page $i$ (multiplicités comprises). Si $k_i = 0$, la ligne $i$ de $M$ vaut $1/n$ ; sinon $M_{ij} = (1-d)\,G_{ij}/k_i + d/n$. Chaque ligne de $M$ somme à 1.

### Q9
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

On calcule chaque composante $w_j = \sum_i v_i M_{ij}$ du vecteur ligne $w = vM$.

### Q10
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

On part de $v^{(0)}$ uniforme ($v^{(0)}_i = 1/n$), on itère $v^{(p+1)} = v^{(p)} M$ via `multiplie`, et on s'arrête dès que $\lVert v^{(p+1)} - v^{(p)} \rVert_1 = \sum_i |w_i - v_i| \le \theta$ ; on renvoie alors $v^{(p+1)}$. (La terminaison est assurée dès que $d > 0$, d'après l'énoncé.)

### Q11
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

On enchaîne `construit_graphe`, `surf_aleatoire` et `pagerank`, on associe à chaque URL de `l` son score $v_i$, puis on trie la liste de couples par **score décroissant** avec `tri_fusion` (Q2). Le résultat est la liste des couples `(u, s)` triée par $s$ décroissant.

## Exercice 2 — Automates probabilistes

Rappel des transitions de $A_0 = (\{q_0, q_1\}, q_0, \{q_1\}, \Pr)$ : depuis $q_0$, $\Pr(q_0 \xrightarrow{0} q_0) = 3/4$, $\Pr(q_0 \xrightarrow{0} q_1) = 1/4$, $\Pr(q_0 \xrightarrow{1} q_0) = 1$ ; depuis $q_1$, $\Pr(q_1 \xrightarrow{0} q_0) = \Pr(q_1 \xrightarrow{1} q_0) = 1$.

### Q12
#### Solution

- Mot vide : le seul chemin de longueur nulle est l'état $q_0$ (probabilité 1), d'arrivée $q_0 \notin F$ ; il n'y a aucun chemin acceptant :

$$\boxed{\Pr(\varepsilon) = 0}$$

- Mot `0` : chemins $q_0 \xrightarrow{0} q_0$ (non acceptant, $3/4$) et $q_0 \xrightarrow{0} q_1$ (acceptant, $1/4$) :

$$\boxed{\Pr(0) = \frac{1}{4}}$$

- Mot `010` : les quatre chemins sont
  - $q_0 \xrightarrow{0} q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_0$ : $\frac{3}{4}\cdot 1 \cdot \frac{3}{4} = \frac{9}{16}$, non acceptant ;
  - $q_0 \xrightarrow{0} q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_1$ : $\frac{3}{4}\cdot 1 \cdot \frac{1}{4} = \frac{3}{16}$, acceptant ;
  - $q_0 \xrightarrow{0} q_1 \xrightarrow{1} q_0 \xrightarrow{0} q_0$ : $\frac{1}{4}\cdot 1 \cdot \frac{3}{4} = \frac{3}{16}$, non acceptant ;
  - $q_0 \xrightarrow{0} q_1 \xrightarrow{1} q_0 \xrightarrow{0} q_1$ : $\frac{1}{4}\cdot 1 \cdot \frac{1}{4} = \frac{1}{16}$, acceptant.

$$\boxed{\Pr(010) = \frac{3}{16} + \frac{1}{16} = \frac{1}{4}}$$

### Q13
#### Solution

Montrons d'abord, par récurrence sur $|u|$, que la somme des probabilités de **tous** les chemins pour $u$ vaut 1 :

$$\sum_{\rho \text{ chemin pour } u} \Pr(\rho) = 1$$

- Si $u = \varepsilon$, le seul chemin est l'état $q_0$, de probabilité 1.
- Si $u = v\alpha$ avec $|v| = n$ et $\alpha \in \Sigma$, tout chemin pour $u$ s'écrit de manière unique $\rho = \rho' \cdot (q \xrightarrow{\alpha} q')$ où $\rho'$ est un chemin pour $v$ d'arrivée $q$. Alors :

$$\sum_{\rho} \Pr(\rho) = \sum_{\rho'} \Pr(\rho') \sum_{q'} \Pr(q, \alpha, q') = \sum_{\rho'} \Pr(\rho') \cdot 1 = 1$$

par hypothèse de récurrence, puisque $\sum_{q'} \Pr(q,\alpha,q') = 1$. En séparant les chemins acceptants (arrivée dans $F$) et non acceptants dans cette somme égale à 1, on obtient :

$$\boxed{\Pr(u) = 1 - \sum_{\rho \text{ non acceptant pour } u} \Pr(\rho)}$$

### Q14
#### Solution

Une transition d'arrivée en $q_1$ n'existe que depuis $q_0$, par la lettre $0$ ($\Pr(q_0 \xrightarrow{0} q_1) = 1/4 > 0$). Donc un mot $u$ admet un chemin acceptant (de probabilité $> 0$) si et seulement si $u$ est non vide et se termine par $0$. Par ailleurs, toute transition étiquetée par $1$ arrive en $q_0$ (depuis $q_0$ comme depuis $q_1$), donc tout mot se terminant par $1$ n'a que des chemins d'arrivée $q_0$. Ainsi :

$$\boxed{\Pr(u) = 0 \iff u = \varepsilon \text{ ou } u \text{ se termine par } 1}$$

Pour $\Pr(u) = 1$ : si $u$ se termine par $1$ (ou $u = \varepsilon$), on vient de voir que $\Pr(u) = 0$. Si $u$ se termine par $0$, le chemin qui boucle sur $q_0$ à chaque lettre (transition $q_0 \xrightarrow{0} q_0$ de probabilité $3/4$ à chaque $0$, et $q_0 \xrightarrow{1} q_0$ de probabilité 1 à chaque $1$) est un chemin pour $u$, de probabilité $(3/4)^{\#\{i : u_i = 0\}} > 0$, d'arrivée $q_0$ : il est non acceptant, donc $\Pr(u) < 1$. Finalement :

$$\boxed{\{u \in \Sigma^* : \Pr(u) = 1\} = \varnothing}$$

### Q15
#### Solution

D'après Q14, les mots de probabilité non nulle sont exactement les mots non vides se terminant par $0$ :

$$\boxed{L = \{\Pr(u) > 0\} = \Sigma^*\,0 \text{, d'expression rationnelle } (0 \mid 1)^*\,0}$$

### Q16
#### Solution

Soit $A = (Q, q_0, F, \Pr)$. Posons $A' = (Q, q_0, F, \delta)$ avec, pour tout $q, \alpha$ :

$$\delta(q, \alpha) = \{\, q' \in Q \mid \Pr(q, \alpha, q') > 0 \,\}$$

Un mot $u$ est accepté par $A'$ ssi il existe un chemin $q_0 \xrightarrow{u} q_f$ dans $A'$ avec $q_f \in F$, c'est-à-dire un chemin $\rho$ pour $u$ dans $A$ dont toutes les transitions ont une probabilité strictement positive. Or $\Pr(\rho) = \prod \Pr(\text{transitions de } \rho)$ est strictement positif exactement dans ce cas, et $\Pr(u)$ est une somme de termes positifs : $\Pr(u) > 0$ ssi l'un au moins de ces termes est strictement positif. Donc :

$$\boxed{u \in L(A') \iff \Pr(u) > 0}$$

### Q17
#### Solution

D'après Q16, l'automate non déterministe $A'$ associé à $A_0$ a pour transitions $q_0 \xrightarrow{0} q_0$, $q_0 \xrightarrow{0} q_1$, $q_0 \xrightarrow{1} q_0$, $q_1 \xrightarrow{0} q_0$, $q_1 \xrightarrow{1} q_0$ ; il reconnaît $(0 \mid 1)^* 0$. Déterminisons par la construction des sous-ensembles (états accessibles) :

| état | lecture de 0 | lecture de 1 |
|---|---|---|
| $A = \{q_0\}$ (initial) | $B = \{q_0, q_1\}$ | $A$ |
| $B = \{q_0, q_1\}$ (final) | $B$ | $A$ |

L'automate déterministe à deux états $A$ (initial) et $B$ (final), avec $A \xrightarrow{0} B$, $A \xrightarrow{1} A$, $B \xrightarrow{0} B$, $B \xrightarrow{1} A$, reconnaît exactement les mots se terminant par $0$ — c'est le DFA minimal de $(0 \mid 1)^* 0$.

### Q18
#### Solution

Soit $L$ un langage rationnel. Il existe un automate **déterministe complet** $A' = (Q, q_0, F, \delta)$ qui reconnaît $L$ (compléter éventuellement par un puits). Définissons l'automate probabiliste $A = (Q, q_0, F, \Pr)$ par :

$$\Pr(q, \alpha, q') = 1 \text{ si } q' = \delta(q, \alpha), \quad 0 \text{ sinon}$$

La condition de normalisation $\sum_{q'} \Pr(q,\alpha,q') = 1$ est vérifiée. Pour tout mot $u$, il existe un unique chemin pour $u$ dans $A$ (le chemin déterministe), de probabilité 1, et il est acceptant ssi $u \in L$. Donc $\Pr(u) = 1$ si $u \in L$, $\Pr(u) = 0$ sinon. Avec $\eta = 0 \in [0,1[$ :

$$\boxed{L_0(A) = \{\, u : \Pr(u) > 0 \,\} = L}$$

Tout langage rationnel est donc stochastique.

### Q19
#### Solution

Transitions de $A_1$ : depuis $q_0$, $\Pr(q_0 \xrightarrow{0} q_0) = 1$, $\Pr(q_0 \xrightarrow{1} q_0) = \Pr(q_0 \xrightarrow{1} q_1) = 1/2$ ; depuis $q_1$, $\Pr(q_1 \xrightarrow{0} q_0) = \Pr(q_1 \xrightarrow{0} q_1) = 1/2$, $\Pr(q_1 \xrightarrow{1} q_1) = 1$. Le chemin $q_0 \xrightarrow{0} q_0 \xrightarrow{1} q_1 \xrightarrow{1} q_1 \xrightarrow{0} q_0 \xrightarrow{1} q_1$ a pour probabilité :

$$\Pr(\rho) = 1 \cdot \frac{1}{2} \cdot 1 \cdot \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{8}$$

$$\boxed{\Pr(\rho) = \frac{1}{8} = 0{,}001_2}$$

### Q20
#### Solution

Chemins d'étiquette `10` depuis $q_0$ :
- $q_0 \xrightarrow{1} q_0 \xrightarrow{0} q_0$ : $\frac{1}{2} \cdot 1 = \frac{1}{2}$, arrivée $q_0$ (non acceptant) ;
- $q_0 \xrightarrow{1} q_1 \xrightarrow{0} q_0$ : $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$, arrivée $q_0$ (non acceptant) ;
- $q_0 \xrightarrow{1} q_1 \xrightarrow{0} q_1$ : $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$, arrivée $q_1$ (acceptant).

$$\boxed{\Pr(10) = \frac{1}{4} = 0{,}01_2}$$

### Q21
#### Solution

Par propagation des masses (programmation dynamique), en partant de la masse 1 en $q_0$ :

- après `1` : $q_0 : \frac{1}{2}$, $q_1 : \frac{1}{2}$ ;
- après `11` : $q_0 : \frac{1}{4}$, $q_1 : \frac{3}{4}$ ;
- après `110` : $q_0 : \frac{5}{8}$, $q_1 : \frac{3}{8}$ ;
- après `1101` : $q_0 : \frac{5}{16}$, $q_1 : \frac{11}{16}$.

La probabilité de `1101` est la masse arrivée en $q_1$ :

$$\boxed{\Pr(1101) = \frac{11}{16} = 0{,}1011_2}$$

### Q22
#### Solution

Toutes les probabilités de transition de $A_1$ sont des puissances de 2 ($1 = 2^0$ et $\frac{1}{2} = 2^{-1}$). Soit $u$ de longueur $n$ et $\rho$ un chemin pour $u$ : $\Pr(\rho)$ est le produit de $n$ facteurs valant $2^0$ ou $2^{-1}$, donc $\Pr(\rho) = 2^{-w(\rho)}$ avec $w(\rho) \le n$. Il y a au plus $2^n$ chemins pour $u$, d'où :

$$\Pr(u) = \sum_{\rho \text{ acceptant pour } u} 2^{-w(\rho)} = \frac{m}{2^n}, \qquad m = \sum_{\rho \text{ acceptant}} 2^{\,n - w(\rho)} \in \mathbb{N}$$

Posons $m = \sum_{i=1}^{n} b_i\, 2^{n-i}$ l'écriture binaire de $m$ sur $n$ bits. Alors :

$$\boxed{\Pr(u) = \frac{m}{2^n} = \sum_{i=1}^{n} b_i\, 2^{-i} = 0{,}b_1 b_2 \dots b_n{}_2}$$

ce qui prouve que $\Pr(u)$ admet une écriture finie en base 2 (au plus $n$ chiffres après la virgule), et l'expression $0,b_1\dots b_n{}_2$ est correcte par définition de la notation positionnelle (la dernière égalité ci-dessus se lit terme à terme).

### Q23
#### Solution

Soit $u = \alpha_1 \dots \alpha_n$ et posons $g(u) = 0,\alpha_n \dots \alpha_1{}_2$. On a $g(\varepsilon) = 0 = \Pr(\varepsilon)$, et pour toute lettre $\alpha$ :

$$g(v\alpha) = \frac{\alpha + g(v)}{2}$$

Montrons par récurrence sur $|u|$ que $\Pr(u) = g(u)$. C'est vrai pour $\varepsilon$. Soit $v$ un mot tel que $\Pr(v) = g(v)$, et notons $p_v$ la masse totale des chemins pour $v$ d'arrivée $q_1$ (donc $\Pr(v) = p_v$), la masse en $q_0$ valant $1 - p_v$. Alors :

- $\Pr(v0) = p_v \cdot \Pr(q_1 \xrightarrow{0} q_1) = \frac{p_v}{2}$ (la transition $q_0 \xrightarrow{0} q_1$ est de probabilité nulle dans $A_1$) ;
- $\Pr(v1) = (1 - p_v)\cdot\frac{1}{2} + p_v \cdot 1 = \frac{1 + p_v}{2}$.

On reconnaît les relations de $g$ : $\Pr(v0) = \frac{g(v)}{2} = g(v0)$ et $\Pr(v1) = \frac{1+g(v)}{2} = g(v1)$. La récurrence conclut :

$$\boxed{\Pr(u) = 0,\alpha_n \alpha_{n-1} \dots \alpha_1{}_2 \quad \text{pour tout } u = \alpha_1\dots\alpha_n}$$

Par conséquent :

$$\boxed{L_\eta(A_1) = \{\,\alpha_1 \dots \alpha_n \in \Sigma^* \mid 0,\alpha_n \dots \alpha_1{}_2 > \eta \,\}}$$

### Q24
#### Solution

Choisissons un seuil **irrationnel** $\eta \in [0,1[$, par exemple $\eta = \frac{\sqrt{2}}{2}$. Par définition, $L_\eta(A_1)$ est stochastique (témoin $A_1$ et $\eta$). Montrons qu'il n'est pas rationnel. D'après Q23 :

$$L_\eta(A_1) = \{\alpha_1\dots\alpha_n : 0,\alpha_n\dots\alpha_1{}_2 > \eta\} = \mathrm{rev}(D_\eta), \qquad D_\eta = \{x \in \Sigma^* : 0,x_2 > \eta\}$$

où $\mathrm{rev}$ renverse les mots ; les langages rationnels étant clos par renversement, il suffit de montrer que $D_\eta$ n'est pas rationnel. Écrivons $\eta = 0,e_1 e_2 e_3 \dots_2$ ; comme $\eta$ est irrationnel, cette écriture n'est pas ultimement périodique. Pour $m \ge 1$, soit $p_m = e_1 \dots e_m$ (préfixe de longueur $m$) et $t_m = 0,e_{m+1} e_{m+2} \dots_2$ (la « queue » restante, $\eta = 0,p_m{}_2 + t_m / 2^m$). Alors, pour tout suffixe $z$ :

$$0,p_m z{}_2 > \eta \iff 0,z_2 > t_m$$

Les $t_m$ sont deux à deux distincts : si $t_m = t_n$ avec $m < n$, l'écriture de $\eta$ serait périodique de période $n - m$ à partir du rang $m+1$, donc ultimement périodique, contradiction. Pour $m < n$ avec $t_m < t_n$, choisissons $z$ tel que $t_m < 0,z_2 < t_n$ (un préfixe assez long de l'écriture de $t_n$ convient : il approche $t_n$ par valeurs inférieures et finit par dépasser $t_m$). Alors $p_m z \in D_\eta$ mais $p_n z \notin D_\eta$ : les préfixes $p_m$ forment une famille infinie de classes de Myhill–Nerode deux à deux distinctes. Par le théorème de Myhill–Nerode, $D_\eta$ n'est pas rationnel, donc $L_\eta(A_1)$ non plus :

$$\boxed{\text{Il existe des langages stochastiques qui ne sont pas rationnels.}}$$

## Bilan

- **Exercice 1 (graphe du Web, Caml)** : `aplatir` se code par récursion avec concaténation ; `tri_fusion` par découpe en deux + fusion, en $O(n \log n)$ ; `unique` maintient un dictionnaire clef → indice, en $O(n \log m)$ ; les crawlers BFS/DFS diffèrent seulement par la structure de données (file FIFO vs pile LIFO) et le marquage des pages vues dans un dictionnaire ; `construit_graphe` = `aplatir` + `unique` + remplissage de la matrice d'adjacence ; `surf_aleatoire` traite à part les pages sans lien sortant (ligne uniforme $1/n$) ; `pagerank` itère $v \leftarrow vM$ depuis le vecteur uniforme jusqu'à $\lVert \Delta v \rVert_1 \le \theta$. Points de vigilance : ordre de première occurrence dans `unique`, ordre lexicographique préservé en tête de pile en DFS, une page non visitée a une ligne nulle dans $G$.
- **Exercice 2 (automates probabilistes)** : $\Pr(u)$ est la somme des probabilités des chemins acceptants ; la somme de tous les chemins pour $u$ vaut toujours 1 (récurrence sur $|u|$), d'où $\Pr(u) = 1 - \sum_{\text{non acceptants}} \Pr(\rho)$ ; $\Pr(u) > 0$ ssi l'automate non déterministe des transitions positives accepte $u$ (Q16), ce qui relie langage stochastique « seuil 0 » et langage rationnel (Q18 : tout rationnel est stochastique avec $\eta = 0$) ; pour $A_1$, toutes les probabilités de transition sont des puissances de 2, donc $\Pr(u) = m/2^{|u|}$ admet une écriture binaire finie, et vaut exactement $0,\mathrm{rev}(u)_2$ (Q23) ; en prenant $\eta$ irrationnel, $L_\eta(A_1) = \mathrm{rev}\{x : 0,x_2 > \eta\}$ n'est pas rationnel (Myhill–Nerode sur les préfixes de l'écriture binaire de $\eta$), ce qui prouve l'existence de langages stochastiques non rationnels.
- **Questions transposables** : tri fusion sur les secondes composantes (Q2), dictionnaire + liste auxiliaire pour numéroter des éléments distincts (Q3–Q4), BFS/DFS avec marquage (Q5–Q6), matrice d'adjacence d'un graphe implicite (Q7), matrice stochastique d'une marche aléatoire (Q8), produit vecteur–matrice et itération jusqu'à convergence en norme 1 (Q9–Q11), énumération/propagation des chemins d'un automate probabiliste (Q12, Q20–Q21), récurrence sur la longueur du mot (Q13, Q22–Q23), construction des transitions positives (Q16–Q17), déterminisation par sous-ensembles (Q17), Myhill–Nerode (Q24).
