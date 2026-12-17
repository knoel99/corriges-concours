# Centrale-Supélec MP — Informatique 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c2b78c639d265f164d2328528a3555944abeb1b#diff-ae7efddcc7b14e902496da1d217dbab65957847757a291c9e4f3c0a356ad71fa) |

## Présentation du sujet

L'épreuve « Optimisation de réseau » dure 4 heures et comporte 36 questions. La partie I établit des propriétés des arbres et programme le tri fusion. La partie II étudie Kruskal inversé. La partie III réduit la satisfaisabilité en 3-FNC à un problème d'arbre de Steiner. La partie IV utilise les distances de Floyd-Warshall pour construire un arbre approché. Les programmes sont en OCaml. On note $n=|S|$ et $m=|A|$ lorsqu'il s'agit d'analyser un algorithme de graphe.

## Partie I — Généralités

### Q1
#### Solution

```text
s3 --6-- s0 --7-- s2 --5-- s1
         |
         7
         |
         s4
```

**Poids : 25.**

### Q2
#### Solution

Partons des $n$ sommets isolés et ajoutons les $m$ arêtes une à une. Chaque ajout diminue le nombre de composantes d'au plus un. Si le graphe final est connexe et non vide, il faut donc **au moins $n-1$ arêtes**.

Si le graphe final est sans cycle, chaque ajout relie deux composantes distinctes : sinon, une chaîne déjà présente formerait un cycle avec la nouvelle arête. Le nombre final de composantes vaut donc $n-m$. Pour $n\geq 1$, il est au moins égal à un, d'où **$m\leq n-1$**. L'hypothèse usuelle de non-vacuité est nécessaire à cette seconde inégalité.

### Q3
#### Solution

On suppose $n\geq 1$. Un arbre étant connexe et sans cycle, les deux bornes de Q2 donnent $m=n-1$.

- Si $G$ est connexe avec $n-1$ arêtes et possédait un cycle, on pourrait supprimer une arête de ce cycle sans perdre la connexité. Il resterait un graphe connexe à $n-2$ arêtes, contrairement à Q2.
- Si $G$ est sans cycle avec $n-1$ arêtes, le décompte de Q2 donne exactement une composante : $G$ est connexe.

**Chacune des trois propriétés caractérise donc un arbre.**

### Q4
#### Solution

**Il faut supposer $G$ connexe** : deux sommets isolés donnent un contre-exemple à l'existence. Sous cette hypothèse, supprimer des arêtes de cycles jusqu'à disparition des cycles fournit un arbre couvrant. Il y a un nombre fini d'arbres couvrants, donc un minimum de poids.

Si deux arbres minimaux distincts $T$ et $U$ existaient, soit $a$ l'arête la plus légère de leur différence symétrique. Quitte à échanger les arbres, on a $a\in T\setminus U$.

La chaîne de $U$ entre les extrémités de $a$ franchit la coupure définie par les deux composantes de $T-a$. Une de ses arêtes $b$ franchissant cette coupure appartient à $U\setminus T$.

Par injectivité, $f(a)<f(b)$. Or $U+a-b$ est un arbre couvrant plus léger que $U$, contradiction. **Le minimum est unique.**

### Q5
#### Solution

Si $a$ appartenait à $T^*$, sa suppression séparerait cet arbre en deux composantes. Le reste du cycle reliant les extrémités de $a$, il contient une arête $b$ entre les deux composantes.

L'injectivité des poids donne $f(b)<f(a)$. L'arbre couvrant $T^*-a+b$ serait plus léger que $T^*$. Ainsi **$a\notin B^*$**.

### Q6
#### Solution

```ocaml
let rec separation = function
  | [] -> ([], [])
  | [x] -> ([x], [])
  | x :: y :: suite ->
      let a, b = separation suite in
      (x :: a, y :: b)
```

Chaque paire consécutive fournit un élément à chaque liste ; seul un dernier élément isolé peut créer un écart de taille un.

### Q7
#### Solution

```ocaml
let rec fusion a b =
  match a, b with
  | [], l | l, [] -> l
  | x :: xs, y :: ys ->
      if x <= y then x :: fusion xs b
      else y :: fusion a ys
```

La plus petite des deux têtes est un minimum des éléments restants. Une seule occurrence est consommée à chaque étape.

### Q8
#### Solution

```ocaml
let rec tri_fusion = function
  | [] -> []
  | [x] -> [x]
  | l ->
      let a, b = separation l in
      fusion (tri_fusion a) (tri_fusion b)
```

Pour une liste de longueur $N$, à comparaison de coût constant, le temps dans le pire cas est **$\Theta(N\log N)$**.

## Partie II — Algorithme de Kruskal inversé

### Q9
#### Solution

Kruskal part d'une forêt de sommets isolés et examine les arêtes par poids **croissant**. Il ajoute une arête si ses extrémités sont dans deux composantes distinctes, qu'il réunit. Sur un graphe connexe, il peut s'arrêter après $n-1$ ajouts.

Le tri coûte $O(m\log(m+1))$. Une structure d'ensembles disjoints avec union par taille permet les tests et unions en $O(\log n)$ chacun. Pour un graphe simple connexe à au moins deux sommets, le temps total est **$O(m\log n)$**, aussi noté $O(m\log(m+1))$.

### Q10
#### Solution

```text
s0 --3-- s1 --7-- s4 --12-- s5 --4-- s6 --9-- s8 --2-- s7
                  |         |
                  5         1
                  |         |
                  s2        s3
```

**Poids : 43.**

### Q11
#### Solution

```ocaml
type graphe = (int * float) list array

let tri_aretes (g : graphe) =
  let l = ref [] in
  Array.iteri (fun s voisins ->
    List.iter (fun (t, p) ->
      if s < t then l := (p, s, t) :: !l
    ) voisins
  ) g;
  List.rev (tri_fusion !l)
```

Le test $s<t$ sélectionne une seule des deux entrées d'adjacence de chaque arête. Le premier champ du triplet est la clé principale du tri.

### Q12
#### Solution

```ocaml
let connectes (g : graphe) s t poids_max =
  let vu = Array.make (Array.length g) false in
  (* visite : int -> unit ; explore les voisins admissibles. *)
  let rec visite u =
    vu.(u) <- true;
    List.iter (fun (v, p) ->
      if p < poids_max && not vu.(v) then visite v
    ) g.(u)
  in
  visite s;
  vu.(t)
```

Le parcours marque exactement la composante de $s$ dans le graphe des arêtes de poids strictement inférieur au seuil. Après initialisation du tableau, chaque sommet marqué est exploré une fois et chaque entrée d'adjacence est lue au plus une fois. **Temps : $O(n+m)$.**

### Q13
#### Solution

```ocaml
let kruskal_inverse (g : graphe) =
  let arbre = Array.make (Array.length g) [] in
  List.iter (fun (p, s, t) ->
    if not (connectes g s t p) then begin
      arbre.(s) <- (t, p) :: arbre.(s);
      arbre.(t) <- (s, p) :: arbre.(t)
    end
  ) (tri_aretes g);
  arbre
```

À l'examen d'une arête de poids $p$, toutes les arêtes plus légères sont encore présentes. Une arête plus lourde précédemment conservée était un **pont** (sa suppression déconnectait le graphe) ; elle ne peut se trouver sur un cycle ultérieur, puisqu'on ne fait que supprimer des arêtes. Ainsi, avec des poids distincts, un cycle courant contenant l'arête examinée existe exactement lorsque ses extrémités sont reliées dans le graphe initial par des arêtes de poids strictement inférieur à $p$. C'est précisément le test de suppression.

### Q14
#### Solution

Les sommets ne changent pas et une suppression n'a lieu que si la connexité est préservée. Si un cycle subsistait à la fin, toutes ses arêtes auraient été présentes lors de l'examen de chacune d'elles. L'arête examinée aurait alors pu être supprimée et ne serait pas dans le cycle final. Contradiction. Le résultat est donc **un arbre couvrant**.

### Q15
#### Solution

Maintenons l'invariant : **les arêtes courantes contiennent un arbre couvrant de poids minimal du graphe initial**. C'est vrai au départ. Une conservation d'arête ne modifie pas l'ensemble courant.

Si $a$ est supprimée, elle appartient à un cycle courant $C$. Aucune autre arête de $C$ ne peut avoir été examinée et conservée auparavant : elle serait un pont, même dans le graphe courant. L'ordre de traitement donne donc $f(b)\leq f(a)$ pour les autres arêtes $b$ de $C$.

Soit $U$ un arbre optimal contenu dans l'ensemble courant. Si $a\notin U$, il reste disponible. Sinon, $C-a$ contient une arête $b$ entre les composantes de $U-a$.

L'arbre $U-a+b$ n'est pas plus lourd que $U$, donc est encore optimal, et subsiste après la suppression. L'invariant est établi. À la fin, l'arbre de Q14 contient un arbre couvrant optimal et lui est donc égal. **La preuve autorise les ex æquo.**

### Q16
#### Solution

La constitution et le tri de la liste coûtent $O(n+m\log(m+1))$. Les $m$ appels à `connectes` coûtent chacun $O(n+m)$. Pour un graphe connexe à au moins deux sommets :

$$\boxed{O\bigl(m(n+m)\bigr)=O(m^2).}$$

Cette borne est atteinte, par exemple, sur des graphes denses dont les $n-1$ arêtes les plus légères forment un arbre couvrant : le parcours de Q12 explore tout le graphe pour chaque poids supérieur. Cette version est donc plus coûteuse dans le pire cas que Kruskal avec ensembles disjoints.

## Partie III — Difficulté du calcul de l'arbre optimal

### Q17
#### Solution

La figure 3 omet $s_5$ et l'arête $s_2s_5$. On utilise la définition écrite de $G_1$.

**L'arbre demandé avec strictement moins de deux sommets de Steiner n'existe pas.** Le terminal $s_5$ impose son unique voisin $s_2$. Pour raccorder $s_4$, il faut aussi $s_0$ ou $s_3$. Cela impose deux sommets non terminaux distincts. A fortiori, zéro sommet de Steiner ne suffit pas.

Le minimum est **deux**, atteint par la chaîne suivante :

```text
s5 -- s2 -- s1 -- s3 -- s4
```

### III.A — De la satisfaisabilité au stable

### Q18
#### Solution

Pour le graphe défini par la liste d'arêtes de l'énoncé, **$\{s_1,s_4,s_5\}$ est un stable de cardinal maximal 3** : aucune arête n'en joint deux sommets. Les trois arêtes disjointes $s_0s_4$, $s_1s_3$ et $s_2s_5$ partitionnent les six sommets en trois paires adjacentes. Un stable ne peut prendre qu'un sommet au plus dans chaque paire.

### Q19
#### Solution

Notons les sommets par des lettres, dans l'ordre des littéraux de chaque clause :

| Clause | Sommets, avec leur littéral |
|---|---|
| 1 | $a:\neg v_0$, $b:v_2$ |
| 2 | $c:v_0$, $d:\neg v_1$, $e:\neg v_2$ |
| 3 | $f:v_1$, $g:\neg v_2$ |
| 4 | $h:\neg v_0$, $i:\neg v_1$, $j:v_2$ |

Voici le dessin en deux familles de traits à **superposer en identifiant les lettres identiques**. En haut, les cliques de clauses ; en bas, les arêtes entre littéraux opposés.

```text
a──b      c       f──g      h
         ╱ ╲               ╱ ╲
        d───e             i───j

a──c──h     d──f──i     b──e
                        │  │
                        g──j
```

### Q20
#### Solution

Chaque $S_j$ est une clique, donc le stable contient au plus un sommet de chaque clause. Avec $m$ sommets pour $m$ clauses, il en contient **exactement un par clause**. Les littéraux sélectionnés ne se contredisent pas, puisque deux occurrences complémentaires seraient adjacentes.

On rend vraie toute variable sélectionnée positivement et fausse toute variable sélectionnée négativement ; les autres reçoivent une valeur arbitraire. Cette valuation rend vrai au moins le littéral choisi de chaque clause : **c'est un modèle de $\varphi$**.

### Q21
#### Solution

Partant d'un modèle, choisissons dans chaque clause une occurrence de littéral vrai. Ces $m$ sommets sont dans des clauses distinctes et deux littéraux vrais sous la même valuation ne peuvent être complémentaires. Il n'y a donc entre eux aucune arête : **ils forment un stable de taille $m$**.

### III.B — Du stable à l'arbre de Steiner

### Q22
#### Solution

Soit $I$ le stable et $D=S\setminus I$. Toute arête de $G$ a une extrémité dans $D$, sinon ses deux extrémités seraient dans $I$.

Dans $G'$, $D$ forme une clique. Prenons un arbre couvrant de cette clique, puis attachons chaque terminal $s_a$ par une seule arête à une extrémité de $a$ appartenant à $D$. Chaque ajout est celui d'une feuille.

L'arbre obtenu a exactement **$|D|=|S|-k$ sommets de Steiner**. Si $D$ est vide, $A$ et $X$ le sont aussi. Le graphe vide convient d'après les définitions du sujet, puisqu'il est connexe par vacuité et sans cycle.

### Q23
#### Solution

Notons $D$ les $k$ sommets non terminaux de l'arbre. Si l'arbre a au moins deux sommets, chaque terminal $s_a$ a un voisin dans l'arbre. Ses seuls voisins possibles sont les extrémités de $a$.

Ainsi $D$ rencontre toute arête de $G$. Son complémentaire **$S\setminus D$ est un stable de cardinal $|S|-k$**.

Ceci s'applique en particulier si $|A|\geq 2$. Si $A$ est vide, la conclusion est immédiate. Il y a une exception à l'énoncé si $G$ a une seule arête $a$. L'arbre réduit à $s_a$ a alors zéro sommet de Steiner et $S$ contient deux sommets adjacents.

### Q24
#### Solution

Posons $N=|S_\varphi|$ et notons $\alpha$ la taille maximale d'un stable de $G_\varphi$. Par Q20–Q21 et la partition en $m$ cliques, la formule est satisfaisable exactement si $\alpha=m$. Pour au moins deux arêtes de $G_\varphi$, Q22–Q23 donnent, dans le graphe transformé :

$$\boxed{k_{\min}=N-\alpha.}$$

Il suffit donc de tester si le minimum renvoyé vaut **$N-m$**. Avec le test de décision « strictement moins de », le seuil équivalent est $N-m+1$. Si $G_\varphi$ a zéro ou une arête, on lit directement $\alpha$. La valeur est respectivement $N$ ou $N-1$.

Il y a au plus $3m$ sommets dans $G_\varphi$ et $O(m^2)$ arêtes. Le second graphe ajoute un sommet par arête, une clique sur les anciens sommets et deux incidences par ancien couple adjacent. Les deux constructions sont polynomiales. **Un algorithme polynomial de minimisation donnerait donc un test polynomial de satisfaisabilité en 3-FNC.**

## Partie IV — Approximation du problème

### IV.A — Algorithme de Floyd-Warshall

### Q25
#### Solution

```ocaml
let matrice_adjacence (g : graphe) =
  let n = Array.length g in
  let mat = Array.make_matrix n n infinity in
  Array.iteri (fun s voisins ->
    List.iter (fun (t, p) -> mat.(s).(t) <- p) voisins
  ) g;
  mat
```

La diagonale vaut ici **`infinity`**, puisqu'il n'y a pas de boucle.

### Q26
#### Solution

Sans sommet intermédiaire, il faut une arête directe entre deux sommets distincts ; de $s$ à lui-même, la chaîne réduite à $s$ a un poids nul. **$M^{(0)}$ est la matrice d'adjacence dont on a remplacé la diagonale par des zéros.**

### Q27
#### Solution

Une chaîne admissible à l'étape $k+1$ peut éviter $k$ comme intermédiaire. Sinon, elle se décompose en $k$ en deux chaînes admissibles à l'étape $k$. Dans les deux cas, son poids est au moins le minimum ci-dessous.

Réciproquement, une chaîne de l'étape $k$ reste admissible. Pour la seconde possibilité, si les deux distances sont finies, concaténons deux chaînes minimales en $k$ ; on peut supprimer les portions fermées éventuellement créées sans augmenter le poids, les poids étant non négatifs. On obtient une chaîne admissible. Avec la convention de distance infinie, il vient :

$$\boxed{M^{(k+1)}_{st}=\min\bigl(M^{(k)}_{st},\,M^{(k)}_{sk}+M^{(k)}_{kt}\bigr).}$$

### Q28
#### Solution

```ocaml
let floyd_warshall mat =
  let n = Array.length mat in
  let dist = Array.map Array.copy mat in
  let pred = Array.make_matrix n n (-1) in
  for s = 0 to n - 1 do
    dist.(s).(s) <- 0.;
    for t = 0 to n - 1 do
      if s <> t && dist.(s).(t) < infinity then pred.(s).(t) <- s
    done
  done;
  for k = 0 to n - 1 do
    for s = 0 to n - 1 do
      for t = 0 to n - 1 do
        let via = dist.(s).(k) +. dist.(k).(t) in
        if via < dist.(s).(t) then begin
          dist.(s).(t) <- via;
          pred.(s).(t) <- pred.(k).(t)
        end
      done
    done
  done;
  (dist, pred)
```

La ligne et la colonne $k$ des distances ne changent pas pendant l'étape $k$, car la distance diagonale est nulle : le calcul en place applique Q27. La ligne $k$ des prédécesseurs reste donc elle aussi inchangée. On laisse $-1$ sur la diagonale, la chaîne triviale n'ayant pas de prédécesseur.

Initialement, les prédécesseurs reconstruisent les arêtes directes. À l'étape $k$, si une chaîne minimale de $s$ à $t$ existait et que la distance ne diminue pas, aucun préfixe de cette chaîne ne peut être amélioré. Sinon, on pourrait le raccorder à l'ancien suffixe et ôter les répétitions pour améliorer la distance jusqu'à $t$. La chaîne reste donc inchangée.

Si la distance diminue via $k$, considérons l'ancienne chaîne du pivot à $t$. Pour chaque sommet de cette chaîne après le pivot, la distance depuis $s$ diminue aussi. Sinon, une ancienne chaîne de $s$ jusqu'à ce sommet, suivie du suffixe vers $t$, donnerait après effacement des répétitions une chaîne admissible avant le pivot et de poids au plus égal à la nouvelle distance. Cela contredit l'amélioration stricte.

Les prédécesseurs mis à jour remontent donc jusqu'à $k$ dans cette chaîne, puis suivent l'ancienne chaîne de $s$ à $k$, restée inchangée. La reconstruction donne ainsi une chaîne minimale à chaque étape.

### Q29
#### Solution

L'initialisation est quadratique et les trois boucles imbriquées effectuent $n^3$ mises à l'essai de coût constant. **Temps : $\Theta(n^3)$.**

### Q30
#### Solution

```ocaml
let chaine_min pred s t =
  (* remonte : int -> int list -> int list ;
     complete le suffixe en remontant la ligne de s. *)
  let rec remonte u suffixe =
    if u = s then s :: suffixe
    else
      let v = pred.(s).(u) in
      if v = -1 then [] else remonte v (u :: suffixe)
  in
  remonte t []
```

Avec la matrice de Q28, on obtient la chaîne dans l'ordre de $s$ vers $t$. La fonction renvoie `[s]` si $s=t$ et `[]` si la destination est inaccessible.

### IV.B — Solution approchée

### Q31
#### Solution

Si $X=\varnothing$, la construction donne le graphe vide, qui est un arbre au sens de l'énoncé. Sinon, le remplacement d'une arête de $T_1$ par une chaîne conserve la liaison entre ses extrémités et raccorde chaque sommet inséré. Ainsi $H_2$ est un sous-graphe connexe de $G$ contenant $X$.

Un arbre couvrant de $H_2$ contient tous ses sommets, donc tous les terminaux. **$T$ est un arbre de Steiner de $G$.**

### Q32
#### Solution

Supprimer une feuille non terminale et son unique arête ne supprime aucun terminal. La chaîne entre deux sommets restants n'utilisait pas la feuille : le résultat reste connexe, et il est sans cycle comme sous-graphe d'un arbre. Le poids baisse exactement du poids de l'arête enlevée. **Il décroît strictement si ce poids est strictement positif**, et au sens large si un poids nul est permis. On peut itérer la suppression.

### Q33
#### Solution

**La première inégalité et la garantie de facteur deux sont fausses pour la règle littérale $st\in B_1\setminus A$.** Comme contre-exemple, prenons deux terminaux $u,v$, une arête directe de poids 10 et un détour $u-z-v$ de poids 1 par arête. L'unique arête de $T_1$ a pour poids métrique 2, mais elle existe dans $A$ : elle n'est pas remplacée. Le poids rendu est 10, contre un optimum de 2.

**Règle corrigée :** réaliser chaque arête de $T_1$ par une chaîne de poids $d_G(s,t)$, y compris si une arête directe plus chère existe. Alors $H_2$ est l'union de ces chaînes ; les arêtes communes n'y sont comptées qu'une fois. Les poids étant non négatifs et $T$ étant contenu dans $H_2$, on obtient **$f(T)\leq g(T_1)$**.

Si $X=\varnothing$, l'arbre renvoyé a un poids nul et la borne est immédiate. Sinon, parcourons $T^*$ en aller-retour à partir d'un terminal, en suivant chaque arête une fois dans chaque sens. La marche a un poids $2f(T^*)$. Les terminaux pris dans l'ordre de leur première visite forment une chaîne couvrante de $H_1$ : la distance entre deux terminaux successifs ne dépasse pas le poids du tronçon de marche correspondant. Ces tronçons étant disjoints dans la marche, la chaîne a un poids au plus $2f(T^*)$. L'arbre minimal $T_1$ ne coûte pas plus que cette chaîne. Pour la règle corrigée :

$$\boxed{f(T)\leq 2f(T^*).}$$

### Q34
#### Solution

```ocaml
let renumeroter tab_x =
  let n = Array.length tab_x in
  let num = Array.make n (-1) in
  let k = ref 0 in
  for s = 0 to n - 1 do
    if tab_x.(s) then begin
      num.(s) <- !k;
      incr k
    end
  done;
  num
```

Les cases vraies reçoivent successivement les entiers de 0 à $|X|-1$.

### Q35
#### Solution

Les poids de $H_1$ et de $H_2$ ne sont pas forcément distincts. On emploie donc Kruskal inversé avec suppression effective et rétablissement des ponts. La fonction principale ci-dessous applique la règle littérale de l'énoncé ; la modification donnant la garantie de Q33 est précisée ensuite.

```ocaml
(* ajoute : graphe -> int -> int -> float -> unit ;
   insere une arete dans les deux listes. *)
let ajoute (g : graphe) s t p =
  g.(s) <- (t, p) :: g.(s);
  g.(t) <- (s, p) :: g.(t)

(* acpm : graphe -> graphe ;
   arbre couvrant minimal, meme en cas d'egalite de poids. *)
let acpm (g : graphe) =
  let h = Array.copy g in
  List.iter (fun (_, s, t) ->
    let ls = h.(s) and lt = h.(t) in
    h.(s) <- List.filter (fun (v, _) -> v <> t) ls;
    h.(t) <- List.filter (fun (v, _) -> v <> s) lt;
    if not (connectes h s t infinity) then begin
      h.(s) <- ls;
      h.(t) <- lt
    end
  ) (tri_aretes g);
  h

let steiner_approche (g : graphe) tab_x =
  let n = Array.length g in
  let mat = matrice_adjacence g in
  let dist, pred = floyd_warshall mat in
  let nx = renumeroter tab_x in
  let q = 1 + Array.fold_left max (-1) nx in
  let orig = Array.make q 0 in
  Array.iteri (fun s i -> if i >= 0 then orig.(i) <- s) nx;

  let h1 = Array.make q [] in
  for i = 0 to q - 1 do
    for j = i + 1 to q - 1 do
      ajoute h1 i j dist.(orig.(i)).(orig.(j))
    done
  done;
  let t1 = acpm h1 in

  let y = Array.copy tab_x in
  let utilise = Array.make_matrix n n false in
  (* marque : int list -> unit ; enregistre les aretes d'une chaine. *)
  let rec marque = function
    | u :: ((v :: _) as suite) ->
        y.(u) <- true;
        y.(v) <- true;
        utilise.(u).(v) <- true;
        utilise.(v).(u) <- true;
        marque suite
    | _ -> ()
  in
  Array.iteri (fun i voisins ->
    List.iter (fun (j, _) ->
      if i < j then begin
        let u = orig.(i) and v = orig.(j) in
        if mat.(u).(v) < infinity then marque [u; v]
        else marque (chaine_min pred u v)
      end
    ) voisins
  ) t1;

  let ny = renumeroter y in
  let h2 = Array.make (1 + Array.fold_left max (-1) ny) [] in
  Array.iteri (fun u voisins ->
    List.iter (fun (v, p) ->
      if u < v && utilise.(u).(v) then ajoute h2 ny.(u) ny.(v) p
    ) voisins
  ) g;
  acpm h2
```

Pour la **version à facteur deux**, remplacer le test sur `mat.(u).(v)` et ses deux branches par `marque (chaine_min pred u v)`. La sortie est numérotée suivant `ny`, dans l'ordre croissant des anciens numéros de $Y$ ; elle ne contient pas de sommets isolés ajoutés pour représenter $S\setminus Y$. Pour $X$ vide, le code renvoie l'arbre vide de Q31.

### Q36
#### Solution

Posons $q=|X|$. Floyd-Warshall coûte $\Theta(n^3)$.

Sur un graphe connexe à $v$ sommets et $e$ arêtes, `acpm` coûte $O(v+e(v+e))$. À chaque essai, les deux filtrages et le parcours sont en $O(v+e)$, et la borne totale absorbe le tri. Sur $H_1$, complet, cela donne $O(1+q^4)$.

Le développement des $q-1$ arêtes pour $q\geq 1$ coûte $O(qn)$. Le marquage matriciel et la relecture de $G$ pour constituer $H_2$ coûtent en plus $O(n^2+m)$.

Le dernier `acpm` travaille sur au plus $n$ sommets et $m$ arêtes. Une borne du temps total, valable pour les deux règles de développement, est donc :

$$\boxed{O\bigl(n^3+q^4+m(n+m)\bigr).}$$

Pour $G$ connexe non trivial, on peut écrire **$O(n^3+q^4+m^2)$**.

## Bilan

Kruskal inversé conserve la connexité et préserve l'existence d'un arbre couvrant optimal, mais ses tests répétés de connexité sont coûteux. La réduction de la partie III porte sur le nombre de sommets **non terminaux**. Dans le cas pondéré, la garantie d'approximation repose sur une condition différente : payer, dans le graphe initial, au plus la distance facturée à chaque liaison de l'arbre métrique. Cela impose de développer aussi les arêtes directes qui ne réalisent pas cette distance.
