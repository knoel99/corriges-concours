# Centrale-Supélec MP — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/453fe700b51fec9076c047e0c694148594dde215#diff-f41fd37f60fdad484b74034837ce92cf9d94e8888f98c4890fa26a055281ef25) |

## Présentation du sujet

Cette épreuve d'option informatique dure 4 heures, calculatrice autorisée. La partie I (Q1 à Q10), indépendante, porte sur l'insertion et la rotation de mots dans des langages. Les parties II à IV (Q11 à Q39) comparent des représentations d'ensembles d'entiers : structures triées classiques, arbre binaire complet à étiquettes booléennes, puis arbre de van Emde Boas. Les programmes sont en OCaml. Le successeur est toujours **strict**, que l'entier fourni appartienne ou non à l'ensemble.

## Partie I — Langages et automates

### Q1
#### Solution

Insérer un bloc de $a$ dans un mot de $b^*$ donne exactement :

$$\boxed{a^*\triangleright b^*=b^*a^*b^*}$$

Dans un mot de $(ab)^*$, une coupure entre deux blocs $ab$, y compris aux extrémités, donne tous les mots de $(ab)^*(ba)^*(ab)^*$. Une coupure à l'intérieur d'un bloc remplace $ab$ par $a(ba)^k b$, qui est encore une puissance de $ab$. Ainsi :

$$\boxed{(ba)^*\triangleright(ab)^*=(ab)^*(ba)^*(ab)^*}$$

Enfin, l'insertion conserve l'unique $b$. Réciproquement, $a^i b a^j$ s'obtient par insertion de $a^i$ au début de $b a^j$. Ce support est admissible puisque $0\le j$. Donc :

$$\boxed{a^*\triangleright\{a^pba^q:p\le q,\ p,q\in\mathbb N\}=a^*ba^*}$$

### Q2
#### Solution

En notant la réunion $\cup$ :

$$\boxed{L\triangleright(K_1\cup K_2)=(L\triangleright K_1)\cup(L\triangleright K_2)}$$

$$\boxed{L\triangleright(K_1K_2)=(L\triangleright K_1)K_2\cup K_1(L\triangleright K_2)}$$

$$\boxed{L\triangleright K_1^*=L\cup K_1^*(L\triangleright K_1)K_1^*}$$

Dans le produit de zéro facteur, l'insertion donne exactement $L$. Dans un produit d'au moins un facteur de $K_1$, on choisit un facteur contenant la coupure, éventuellement à son bord : lui seul subit l'insertion. Réciproquement, chaque mot de la seconde branche correspond à une telle insertion.

Le terme $L$ est indispensable en général. Prenons $K_1=K_2=\varnothing$. Les deux langages $L\triangleright K_i$ sont vides pour tout choix de $L$, alors que $L\triangleright K_1^*=L$.

### Q3
#### Solution

Fixons $L$ régulier et raisonnons par induction sur une expression régulière de $K$.

L'insertion dans le langage vide donne le langage vide. L'insertion dans $\{\varepsilon\}$ donne $L$. Pour une lettre $x$, l'insertion dans $\{x\}$ donne $L\{x\}\cup\{x\}L$. Ces langages sont réguliers.

Les trois formules de Q2 et la stabilité par réunion, produit et étoile établissent l'hérédité. **$L\triangleright K$ est régulier.**

### Q4
#### Solution

Prenons $L=a^*$ et $K=\{a^pba^q:p\le q,\ p,q\in\mathbb N\}$. Par Q1, **$L\triangleright K=a^*ba^*$ est régulier**.

Supposons qu'un automate fini déterministe reconnaisse $K$. Deux préfixes $a^i$ et $a^j$, avec $i<j$, conduiraient au même état.

En poursuivant par $ba^i$, on devrait obtenir le même verdict. Or $a^iba^i\in K$ et $a^jba^i\notin K$. C'est contradictoire. **$K$ n'est pas régulier.**

### Q5
#### Solution

Soient $\mathcal A_K=(Q_K,I_K,F_K,\Delta_K)$ et $\mathcal A_L=(Q_L,I_L,F_L,\Delta_L)$. On lit le début du mot de $K$ dans une première copie de $\mathcal A_K$.

Depuis l'état $q$, on lit le mot inséré dans la copie de $\mathcal A_L$ associée à cet état. On reprend ensuite la lecture en $q$ dans une seconde copie de $\mathcal A_K$.

L'automate construit est $(Q',I',F',\Delta')$, avec des états d'étiquettes distinctes :

$$Q'=\{q^-,q^+:q\in Q_K\}\ \sqcup\ \{[q,s]:q\in Q_K,\ s\in Q_L\}$$

$$I'=\{i^-:i\in I_K\}$$

$$F'=\{f^+:f\in F_K\}$$

Les transitions de $\Delta'$ sont exactement les suivantes :

- $q^-\xrightarrow{x}r^-$ et $q^+\xrightarrow{x}r^+$ pour $(q,x,r)\in\Delta_K$ ;
- $[q,s]\xrightarrow{x}[q,t]$ pour $q\in Q_K$ et $(s,x,t)\in\Delta_L$ ;
- $q^-\xrightarrow{\varepsilon}[q,i]$ pour $q\in Q_K$ et $i\in I_L$ ;
- $[q,f]\xrightarrow{\varepsilon}q^+$ pour $q\in Q_K$ et $f\in F_L$.

### Q6
#### Solution

Une rotation déplace la dernière lettre en tête. Pour $L_1=(ab)^*$ :

$$\boxed{\sigma(L_1)=(ba)^*}$$

$$\boxed{\widehat L_1=(ab)^*\cup(ba)^*}$$

En effet, la deuxième rotation redonne le mot initial, et $\varepsilon$ est fixe.

Pour $L_2=a^*(ba\mid b)$, les mots $a^nba$ donnent $a^{n+1}b$. Les mots $a^nb$ donnent $ba^n$. Ainsi :

$$\boxed{\sigma(L_2)=aa^*b\cup ba^*}$$

$$\boxed{\widehat L_2=a^*ba^*}$$

Chaque rotation conserve l'unique $b$ ; réciproquement, toutes ses positions sont obtenues en faisant tourner $a^nb$.

### Q7
#### Solution

Posons $D=\{\varepsilon\}$ si $I\cap F\ne\varnothing$, et $D=\varnothing$ sinon. Alors :

$$\boxed{\sigma(L)=D\cup\bigcup_{i\in I,\,q\in Q,\,f\in F}(L_{q,f}\cap X)L_{i,q}}$$

Sur un chemin acceptant non vide, le préfixe $u$ mène de $i$ à $q$. La dernière transition mène de $q$ à $f$ en lisant la lettre $x$.

La rotation de $ux$ est donc $xu$. Inversement, un mot de l'un de ces produits fournit ces deux chemins, donc provient de $ux\in L$. Le terme $D$ traite exactement le chemin acceptant de longueur nulle.

### Q8
#### Solution

Pour reconnaître $L_{q,r}$, on conserve les transitions de l'automate. On choisit $q$ comme seul état initial et $r$ comme seul état final. Le langage fini $X$ est régulier. La formule de Q7 ne fait intervenir que des intersections, concaténations et réunions finies de langages réguliers. **$\sigma(L)$ est régulier.**

### Q9
#### Solution

La rotation inverse $\tau$ fixe $\varepsilon$. Pour une lettre $x$, elle transforme $xu$ en $ux$. Pour un langage régulier $M$, dans un automate le reconnaissant, on isole cette fois la première lettre :

$$\tau(M)=D\cup\bigcup_{i\in I,\,q\in Q,\,f\in F} L_{q,f}(L_{i,q}\cap X)$$

Ici $D=M\cap\{\varepsilon\}$. Cette réunion est régulière comme en Q8. Si $\sigma(L)$ était régulier, $\tau(\sigma(L))=L$ le serait. **La non-régularité est donc préservée par $\sigma$.**

### Q10
#### Solution

En $|v|$ rotations, le mot $uv$ devient $vu$. Sur un mot non vide, on peut réduire le nombre de rotations modulo sa longueur, de sorte que toute rotation itérée s'obtient par un tel échange de facteurs. Pour un automate reconnaissant $L$, on coupe donc un chemin acceptant à l'état $q$ :

$$\boxed{\widehat L=\bigcup_{i\in I,\,q\in Q,\,f\in F}L_{q,f}L_{i,q}}$$

Le mot vide est inclus exactement si un état est initial et final. La réunion est finie, donc **$\widehat L$ est régulier si $L$ l'est**.

**La réciproque est fausse.** Le langage $K$ de Q4 n'est pas régulier. Il contient $ba^n$ pour tout $n$ et n'a que des mots à un seul $b$. Ainsi $\widehat K=a^*ba^*$.

## Partie II — Représentations classiques d'ensembles

**II.A — Avec une liste triée**

### Q11
#### Solution

```ocaml
let rec succ_list l x =
  match l with
  | [] -> -1
  | y :: suite -> if y > x then y else succ_list suite x
```

Le premier élément strictement supérieur à `x` est le plus petit qui convienne. Le pire cas parcourt les $n$ éléments : **$\Theta(n+1)$**.

**II.B — Avec un vecteur trié**

### Q12
#### Solution

| Opération | Méthode | Temps dans le pire cas |
|---|---|---|
| Maximum | Lire $n$ dans `t.(0)` ; si $n>0$, lire `t.(n)`, sinon signaler l'ensemble vide. | $\Theta(1)$ |
| Appartenance | Rechercher par dichotomie aux indices 1 à $n$. | $\Theta(\log_2(n+2))$ |
| Insertion | Trouver le rang, décaler le suffixe d'une case vers la droite en partant de la fin, écrire $x$, incrémenter `t.(0)`. | $\Theta(n+1)$ |

### Q13
#### Solution

```ocaml
let succ_vect t x =
  let n = t.(0) in
  let rec cherche g d =
    if g = d then g
    else
      let m = g + (d - g) / 2 in
      if t.(m) <= x then cherche (m + 1) d
      else cherche g m
  in
  let j = cherche 1 (n + 1) in
  if j = n + 1 then -1 else t.(j)
```

Le premier indice de valeur $>x$, pris égal à $n+1$ par défaut, reste dans $[g,d]$. L'indice fictif $n+1$ n'est jamais lu.

### Q14
#### Solution

À chaque comparaison, l'écart $d-g$ est au plus divisé par deux, avec arrondi inférieur. Le pire cas requiert $\lceil\log_2(n+1)\rceil$ comparaisons : les $n+1$ rangs de réponse sont possibles et la dichotomie les répartit par moitiés. Le temps est **$\Theta(\log_2(n+2))$**, soit $\Theta(\log n)$ asymptotiquement.

### Q15
#### Solution

On fusionne les deux séquences triées. Selon la convention de II.B, les entrées et la sortie ont $N+1$ cases, cardinal compris. Si on lit littéralement Q15 avec des entrées de longueur $N$, on alloue `Array.length t1 + 1` cases en sortie pour pouvoir y ranger $N$ clés.

```ocaml
let union_vect t1 t2 =
  let (n1, n2) = (t1.(0), t2.(0)) in
  let r = Array.make (Array.length t1) 0 in
  let (i, j, k) = (ref 1, ref 1, ref 0) in
  while !i <= n1 || !j <= n2 do
    let y =
      if !i > n1 then t2.(!j)
      else if !j > n2 then t1.(!i)
      else if t1.(!i) <= t2.(!j) then t1.(!i)
      else t2.(!j)
    in
    k := !k + 1;
    r.(!k) <- y;
    if !i <= n1 && t1.(!i) = y then i := !i + 1;
    if !j <= n2 && t2.(!j) = y then j := !j + 1
  done;
  r.(0) <- !k;
  r
```

Chaque minimum restant est émis une seule fois, même s'il est présent dans les deux entrées.

**II.C — Avec un arbre binaire de recherche**

### Q16
#### Solution

```ocaml
type abr = Nil | Noeud of int * abr * abr

let rec min_abr a =
  match a with
  | Nil -> -1
  | Noeud (y, Nil, _) -> y
  | Noeud (_, g, _) -> min_abr g
```

Dans un arbre non vide, **le minimum est le nœud le plus à gauche**.

### Q17
#### Solution

```ocaml
let rec partitionne_abr a x =
  match a with
  | Nil -> (false, Nil, Nil)
  | Noeud (y, g, d) ->
      if x = y then (true, g, d)
      else if x < y then
        let (b, u, v) = partitionne_abr g x in
        (b, u, Noeud (y, v, d))
      else
        let (b, u, v) = partitionne_abr d x in
        (b, Noeud (y, g, u), v)
```

Si $x<y$, la racine et tout le fils droit sont du côté $>x$. La partie du fils gauche à leur rattacher contient les clés strictement entre $x$ et $y$. L'autre cas est symétrique.

### Q18
#### Solution

```ocaml
let insertion_abr a x =
  let (_, g, d) = partitionne_abr a x in
  Noeud (x, g, d)
```

Les deux arbres excluent $x$, donc la nouvelle racine en est l'unique occurrence. La partition suit un chemin et reconstruit au plus un nœud par niveau. Pour un arbre non vide de hauteur $h$, le pire temps est **$\Theta(h+1)$**, atteint en choisissant pour $x$ la clé d'un nœud de profondeur maximale. Pour $n=|E|$, il est **$\Theta(n+1)$**, un arbre pouvant être réduit à une chaîne. Dans le cas vide, seule la nouvelle racine est créée.

### Q19
#### Solution

```ocaml
let rec union_abr a b =
  match a, b with
  | Nil, _ -> b
  | _, Nil -> a
  | Noeud (x, g, d), t ->
      let (_, u, v) = partitionne_abr t x in
      Noeud (x, union_abr g u, union_abr d v)
```

La racine $x$ du premier arbre sert de pivot. La partition du second permet de réunir récursivement les deux côtés $<x$, puis les deux côtés $>x$, sans dupliquer le pivot.

## Partie III — Représentation par arbres binaires complets

On pose $U=2^p$. Les $U$ feuilles codent, de gauche à droite, les entiers de 0 à $U-1$.

### Q20
#### Solution

Il y a $2^k$ nœuds à la profondeur $k$, précédés de $2^k-1$ nœuds. Leurs numéros sont donc **de $2^k$ à $2^{k+1}-1$ inclus**.

Le nœud $i$ est à la profondeur $\lfloor\log_2 i\rfloor$, donc son sous-arbre a :

$$\boxed{2^{p-\lfloor\log_2 i\rfloor}\text{ feuilles}}$$

### Q21
#### Solution

Écrivons $i=2^k+j$, où $j$ est le rang à partir de zéro sur le niveau. Les fils ont pour rangs $2j$ et $2j+1$ au niveau suivant.

Leurs numéros sont donc **$2i$ et $2i+1$** si $i$ n'est pas une feuille. Inversement, le père de $i>1$ a pour numéro **$\lfloor i/2\rfloor$**. La racine n'a pas de père.

### Q22
#### Solution

```ocaml
type ensemble = bool array

let appartient e x =
  let u = Array.length e / 2 in
  x >= 0 && x < u && e.(u + x)
```

Les gardes excluent les entiers hors univers avant l'accès à la feuille. **Temps $\Theta(1)$.**

### Q23
#### Solution

```ocaml
let fabrique l u =
  let e = Array.make (2 * u) false in
  let rec marque cles =
    match cles with
    | [] -> ()
    | x :: suite ->
        e.(u + x) <- true;
        marque suite
  in
  marque l;
  for j = 1 to u - 1 do
    let i = u - j in
    e.(i) <- e.(2 * i) || e.(2 * i + 1)
  done;
  e
```

Les fils sont calculés avant leur père. Le coût est $\Theta(U+|\ell|)$, soit **$\Theta(2^p)$** puisque les éléments sont distincts et dans l'univers.

### Q24
#### Solution

```ocaml
let insere e k =
  let rec monte i =
    if i <> 0 && not e.(i) then begin
      e.(i) <- true;
      monte (i / 2)
    end
  in
  monte (Array.length e / 2 + k)
```

Au premier `true`, tous les ancêtres valent déjà `true`. **Meilleur cas $\Theta(1)$**, notamment si $k$ est déjà présent.

### Q25
#### Solution

```ocaml
let supprime e k =
  let rec eteint i =
    e.(i) <- false;
    if i > 1 then begin
      let j = i / 2 in
      if not (e.(2 * j) || e.(2 * j + 1)) then eteint j
    end
  in
  let i = Array.length e / 2 + k in
  if e.(i) then eteint i
```

La propagation cesse dès qu'un fils maintient son père à `true`. Supprimer l'unique élément éteint tout le chemin jusqu'à la racine : **pire cas $\Theta(p+1)$**.

### Q26
#### Solution

```ocaml
let minlocal e i =
  let u = Array.length e / 2 in
  let rec descend j =
    if j >= u then j - u
    else if e.(2 * j) then descend (2 * j)
    else descend (2 * j + 1)
  in
  if e.(i) then descend i else -1
```

Dans un sous-arbre non vide, on privilégie le fils gauche s'il contient un élément. On atteint la première feuille vraie. **Temps $\Theta(1)$ si le sous-arbre est vide, $\Theta(1+p-\lfloor\log_2 i\rfloor)$ sinon.**

### Q27
#### Solution

À chaque étape, le nœud $i$ code un bloc consécutif contenant $x$.

**Dans ce bloc, aucun élément de $E$ n'est strictement supérieur à $x$.** Cet invariant est vrai pour la feuille initiale.

Si le voisin droit du même niveau existe et est vide, on peut monter : si $i$ est fils gauche, le père ajoute ce voisin vide ; si $i$ est fils droit, le père n'ajoute que des valeurs à gauche. L'invariant est conservé.

Si $i$ est le dernier du niveau, le bloc finit en $U-1$ : il n'y a pas de successeur. Sinon, lorsque le voisin est non vide, son minimum est le premier élément possible après $x$, puisque les deux blocs sont consécutifs. La remontée termine au plus tard à la racine. **L'algorithme renvoie donc exactement le successeur demandé ou $-1$.**

### Q28
#### Solution

```ocaml
let successeur e x =
  let u = Array.length e / 2 in
  let rec cherche i fin =
    if i = fin then -1
    else if e.(i + 1) then minlocal e (i + 1)
    else cherche (i / 2) (fin / 2)
  in
  if x < 0 then minlocal e 1
  else if x >= u then -1
  else cherche (u + x) (Array.length e - 1)
```

`fin` est le dernier numéro du niveau courant ; son père est le dernier du niveau précédent. Le test de bord coûte donc un temps constant.

### Q29
#### Solution

Soit $r$ le nombre de remontées avant de trouver le bloc non vide contenant le successeur $y$. La descente de `minlocal` comporte $r$ arêtes. Le coût total est en $O(1+r)$.

Si $r\ge1$, juste avant la dernière remontée, le voisin droit, de longueur $2^{r-1}$, était vide. Par l'invariant de Q27, ce bloc est entièrement entre $x$ et $y$. Ainsi :

$$y-x\ge 2^{r-1}+1$$

Cette inégalité borne $r$ par $1+\log_2(y-x)$. Si $r=0$, le coût est constant. Dans les deux cas il existe une constante indépendante de $E$ et de $p$ telle que :

$$\boxed{T(x)\le K\bigl(\log_2(y-x)+2\bigr)}$$

### Q30
#### Solution

```ocaml
let cardinal e =
  let rec compte x n =
    if x = -1 then n
    else compte (successeur e x) (n + 1)
  in
  compte (minlocal e 1) 0
```

Depuis le minimum, les successeurs parcourent chaque élément une et une seule fois.

### Q31
#### Solution

Si $n=0$, le temps est **$\Theta(1)$**. Sinon, notons $x_1<\cdots<x_n$ les éléments, $x_{n+1}=U$ et $d_i=x_{i+1}-x_i$.

La recherche du minimum coûte $\Theta(p+1)$. Par Q29, y compris la borne admise pour le dernier appel, les autres opérations coûtent $O(n+\sum_i\log_2 d_i)$. Comme la somme des écarts vaut $U-x_1$, la concavité donne

$$
\begin{aligned}
\sum_{i=1}^n\log_2 d_i &\le n\log_2\left(\frac{U-x_1}{n}\right)\\
&\le n\log_2(U/n).
\end{aligned}
$$

Comme $p=\log_2 n+\log_2(U/n)$, le coût initial est absorbé. Pour $n\ge1$, le **temps dans le pire cas** est :

$$\boxed{\Theta\bigl(n(1+\log_2(2^p/n))\bigr)}$$

En effet, pour $n\ge2$, on peut choisir $0,s,\ldots,(n-1)s$ avec $s=2^{\lfloor\log_2(U/n)\rfloor}$. Après $r$ remontées réussissant à localiser le successeur, les deux clés sont dans deux blocs adjacents de taille $2^r$, donc leur écart est au plus $2^{r+1}-1$.

Pour un écart $s$, il faut ainsi $r\ge\log_2 s$. Les $n-1$ appels réussis atteignent l'ordre annoncé. Pour $n=1$, la recherche initiale du minimum suffit à l'atteindre.

### Q32
#### Solution

La structure offre **l'appartenance en temps constant**, des mises à jour en $O(p+1)$ sans décalage ni équilibrage, et un successeur dont le coût dépend de l'écart à parcourir. L'énumération d'un ensemble dense coûte $O(n)$. Contrairement à un simple tableau de présence, on peut sauter des blocs vides.

En contrepartie, **l'univers doit être borné et la mémoire est en $\Theta(2^p)$**, même pour un singleton. Cette structure convient à un univers connu, de taille comparable au cardinal, avec de nombreux tests et recherches ordonnées. Pour un ensemble très clairsemé, un arbre binaire de recherche stockant seulement les clés occupe moins d'espace.

## Partie IV — Arbres de van Emde Boas

L'ordre est $N=2^{2^p}$. Pour $N>2$, on note $b=\sqrt N$. Il y a $b$ blocs et un résumé, tous d'ordre $b$. Le minimum est conservé **hors des blocs**.

### Q33
#### Solution

À la racine, `mini = 0` et `maxi = 14`. Après retrait de 0 et décomposition par blocs de largeur 4 :

| Indice dans `ex_veb.table` | Ensemble codé |
|---|---|
| 0 | $\{2,3\}$ |
| 1 | $\{1,3\}$ |
| 2 | $\varnothing$ |
| 3 | $\{1,2\}$ |
| 4 (résumé) | $\{0,1,3\}$ |

Dans le bloc 3, après retrait du minimum 1, il reste 2, de quotient 1 et de reste 0 modulo 2. Ainsi `ex_veb.table.(3)` vaut :

```ocaml
{ mini = 1; maxi = 2;
  table = [| { mini = -1; maxi = -1; table = [||] };
             { mini = 0; maxi = 0; table = [||] };
             { mini = 1; maxi = 1; table = [||] } |] }
```

### Q34
#### Solution

```ocaml
type veb = { mutable mini : int; mutable maxi : int; table : veb array }

let rec creer_veb p =
  if p = 0 then { mini = -1; maxi = -1; table = [||] }
  else
    let rec ordre r =
      if r = 0 then 2
      else
        let b = ordre (r - 1) in
        b * b
    in
    let b = ordre (p - 1) in
    { mini = -1; maxi = -1;
      table = Array.init (b + 1) (fun _ -> creer_veb (p - 1)) }
```

L'ordre se calcule en partant de 2 et en élevant au carré à chaque niveau. `Array.init` appelle la fonction de création pour chaque indice. Les enfants sont donc distincts, ce qui est nécessaire puisque leurs champs sont mutables.

### Q35
#### Solution

Pour $q=2^{2^s}$, une racine carrée décrémente $s$ d'une unité. Après $s$ réductions on atteint 2. Avec $C(2)=O(1)$ :

$$\boxed{C(q)=O(1+\log_2\log_2 q)}$$

Si le travail propre à chaque appel est en $\Theta(1)$, la borne est en $\Theta(1+\log_2\log_2 q)$.

### Q36
#### Solution

```ocaml
let rec appartient_veb v x =
  if v.mini = -1 || x < v.mini || x > v.maxi then false
  else if x = v.mini || x = v.maxi then true
  else if Array.length v.table = 0 then false
  else
    let b = Array.length v.table - 1 in
    appartient_veb v.table.(x / b) (x mod b)
```

À l'ordre 2 les extrêmes suffisent. Dans le cas restant, $x$ ne peut se trouver que dans le bloc de son quotient. Le pire temps est **$\Theta(1+\log_2\log_2 N)$** : un seul appel d'ordre $\sqrt N$ par niveau. La profondeur est atteinte, par exemple dans les univers pleins pour les clés définies par $z_2=0$ et $z_{b^2}=b+z_b$ : on descend chaque fois dans le bloc plein d'indice 1.

### Q37
#### Solution

```ocaml
let rec successeur_veb v x =
  if v.mini = -1 || x >= v.maxi then -1
  else if x < v.mini then v.mini
  else if Array.length v.table = 0 then v.maxi
  else
    let b = Array.length v.table - 1 in
    let (h, l) = (x / b, x mod b) in
    let c = v.table.(h) in
    if l < c.maxi then
      b * h + successeur_veb c l
    else
      let j = successeur_veb v.table.(b) h in
      if j = -1 then -1 else b * j + v.table.(j).mini
```

Après les gardes, le minimum global ne peut être la réponse. Si le bloc courant contient un reste supérieur à `l`, on y cherche le successeur. Sinon, on cherche dans le résumé le premier bloc non vide d'indice strictement supérieur et on lit son minimum. **Un seul des deux appels récursifs est effectué.** Le pire temps est **$\Theta(1+\log_2\log_2 N)$** ; les clés $z_N$ de Q36 dans un univers plein imposent de descendre jusqu'à l'ordre 2.

### Q38
#### Solution

```ocaml
let remplit_vide v x =
  v.mini <- x;
  v.maxi <- x

let rec insertion_veb v x =
  if v.mini = -1 then remplit_vide v x
  else if x = v.mini || x = v.maxi then ()
  else if Array.length v.table = 0 then begin
    if x < v.mini then v.mini <- x
    else if x > v.maxi then v.maxi <- x
  end
  else begin
    let y =
      if x < v.mini then begin
        let ancien = v.mini in
        v.mini <- x;
        ancien
      end else x
    in
    if y > v.maxi then v.maxi <- y;
    let b = Array.length v.table - 1 in
    let (h, l) = (y / b, y mod b) in
    let c = v.table.(h) in
    if c.mini = -1 then begin
      remplit_vide c l;
      insertion_veb v.table.(b) h
    end else
      insertion_veb c l
  end
```

Si $x$ devient le nouveau minimum, c'est **l'ancien minimum** qu'il faut insérer dans les blocs. Quand un bloc vide devient singleton, sa mise à jour est constante et la récursion porte sur le résumé. Quand il est déjà occupé, seul le bloc reçoit un appel. Les doublons ne changent pas l'ensemble. Par Q35, **le coût est $O(1+\log_2\log_2 N)$**.

### Q39
#### Solution

La place du nœud et de son tableau, hors enfants, est en $\Theta(\sqrt N)$ pour $N>2$. D'où $M(2)=\Theta(1)$ et :

$$\boxed{M(N)=(\sqrt N+1)M(\sqrt N)+\Theta(\sqrt N)}$$

Le nombre $F(N)$ de feuilles d'ordre 2 vaut $F(2)=1$ et vérifie $F(b^2)=(b+1)F(b)$. Comme $(b+1)(b-1)=b^2-1$, on obtient par induction $F(N)=N-1$. Chaque nœud interne a au moins deux enfants, donc le nombre total de nœuds est en $\Theta(F(N))$. Il y a une case de tableau par arête et un coût fixe par nœud. Ainsi :

$$\boxed{M(N)=\Theta(N)}$$

## Bilan

Les transformations de langages s'étudient en repérant la coupure d'un chemin acceptant. Pour les ensembles, le paramètre de complexité change selon la structure : cardinal pour les séquences, hauteur pour l'ABR, taille des blocs pour les arbres complets. Les arbres de van Emde Boas obtiennent le temps $O(1+\log\log N)$ grâce à un seul appel récursif d'ordre $\sqrt N$ par étape, au prix d'un espace linéaire en la taille de l'univers.
