# X MP — Informatique (option) 2007 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures porte sur le codage de Reed–Solomon sur le corps $\mathbb F_p$. Elle étudie successivement l'évaluation en chaque point, les opérations sur les polynômes, leur accélération et l'évaluation simultanée à l'aide d'arbres. Les programmes sont écrits en Caml. Les coefficients sont donnés en ordre croissant de degré, et les opérations dans $\mathbb F_p$ sont comptées à coût unitaire.

## Partie I — Codage de Reed-Solomon, première version

### Q1

#### Solution

Si la liste est de la forme `a :: suite`, le polynôme s'écrit $U(X)=a+XU_1(X)$, où $U_1$ est représenté par `suite`. On évalue cette décomposition récursivement. On suppose `p` et `inv` disponibles comme dans l'énoncé.

```ocaml
type poly = int list;;

let reduire a =
  let r = a mod p in
  if r < 0 then r + p else r;;

let valeur (u : poly) x =
  let x = reduire x in
  let rec horner = function
    | [] -> 0
    | a :: suite -> (a + x * horner suite) mod p
  in
  horner u;;
```

Après réduction de $x$, chaque entier intermédiaire dans Horner est au plus $p(p-1)<2^{30}$.

### Q2

#### Solution

On évalue le même polynôme en tous les éléments de la liste, dans leur ordre.

```ocaml
let rec codage alpha a =
  match alpha with
  | [] -> []
  | x :: suite -> valeur a x :: codage suite a;;
```

### Q3

#### Solution

Horner effectue au plus une multiplication et une addition dans $\mathbb F_p$ par coefficient de $U$. Pour un message de longueur $k$, **`valeur` coûte $O(k)$**. Comme `codage` effectue $n$ évaluations, **il coûte $O(nk)$**.

## Partie II — Polynômes

### Q4

#### Solution

On additionne les coefficients de même rang. Dès qu'une liste est épuisée, le suffixe de l'autre est celui du résultat.

```ocaml
let rec addition u v =
  match u, v with
  | [], _ -> v
  | _, [] -> u
  | a :: us, b :: vs -> (a + b) mod p :: addition us vs;;
```

Il y a **$\min(\ell_U,\ell_V)$ additions** dans $\mathbb F_p$.

### Q5

#### Solution

Quand seul le second opérande possède encore des coefficients, on prend leurs opposés.

```ocaml
let rec soustraction u v =
  match u, v with
  | _, [] -> u
  | [], b :: vs -> reduire (-b) :: soustraction [] vs
  | a :: us, b :: vs -> reduire (a - b) :: soustraction us vs;;
```

Chaque coefficient de $V$ est traité une fois. **Le coût est $O(\ell_V)$**.

### Q6

#### Solution

On multiplie chaque coefficient par $s$, soit **$\ell_U$ multiplications** dans $\mathbb F_p$.

```ocaml
let rec produitParScalaire u s =
  match u with
  | [] -> []
  | a :: suite -> (a * s) mod p :: produitParScalaire suite s;;
```

### Q7

#### Solution

Pour $U=a+XU_1$, le produit est $aV+X(U_1V)$. La multiplication par $X$ s'obtient en préfixant la liste par un zéro.

```ocaml
let produit u v =
  let rec multiplier = function
    | [] -> []
    | [a] -> produitParScalaire v a
    | a :: suite ->
        addition (produitParScalaire v a) (0 :: multiplier suite)
  in
  match v with
  | [] -> []
  | _ -> multiplier u;;
```

Chaque étape multiplie $\ell_V$ coefficients par un scalaire et effectue au plus $\ell_V$ additions. **Le coût est $O(\ell_U\ell_V)$**. Pour deux listes non vides, le résultat a $\ell_U+\ell_V-1$ coefficients, quitte à conserver des zéros de plus haut degré.

### Q8

#### Solution

On parcourt le dividende de haut en bas. Si le coefficient courant de degré $j$ est $a$, avec $j\ge d_V$, on ajoute au quotient le terme de degré $j-d_V$ et de coefficient $a/v_{d_V}$. La soustraction du multiple correspondant de $V$ annule le coefficient de degré $j$. Les coefficients de degrés inférieurs sont mis à jour avant l'étape suivante.

```ocaml
let rec longueur = function
  | [] -> 0
  | _ :: suite -> 1 + longueur suite;;

let renverser liste =
  let rec aux resultat = function
    | [] -> resultat
    | a :: suite -> aux (a :: resultat) suite
  in
  aux [] liste;;

let rec sauterZeros = function
  | 0 :: suite -> sauterZeros suite
  | liste -> liste;;

let quotientReste u v =
  let v_decroissant = sauterZeros (renverser v) in
  match v_decroissant with
  | [] -> failwith "Diviseur nul"
  | b :: suite_v ->
      let nb = longueur u - longueur v_decroissant + 1 in
      if nb <= 0 then ([], u)
      else
        let inverse = inv b in
        let rec diviser nb courant quotient =
          if nb = 0 then (quotient, renverser courant)
          else
            match courant with
            | [] -> failwith "Dividende trop court"
            | a :: suite_u ->
                let q = (a * inverse) mod p in
                let suite_corrigee =
                  soustraction suite_u (produitParScalaire suite_v q)
                in
                diviser (nb - 1) suite_corrigee (q :: quotient)
        in
        diviser nb (renverser u) [];;

let division u v =
  let q, _ = quotientReste u v in
  q;;
```

À chaque étape, `courant` représente en ordre décroissant le dividende diminué des multiples de $V$ déjà soustraits. On peut donc retirer sa tête après annulation. Les coefficients trouvés sont préfixés au quotient, qui se retrouve en ordre croissant. À l'arrêt, le reste a au plus $d_V$ coefficients. Le cas d'un dividende initialement trop court donne directement le quotient nul.

Pour un diviseur de longueur exacte $\ell_V$, on effectue $\max(0,\ell_U-\ell_V+1)$ étapes de coût $O(\ell_V)$, avec une seule inversion si ce nombre est positif. La borne est **$O(\ell_V\max(0,\ell_U-\ell_V+1))$** en opérations dans $\mathbb F_p$.

### Q9

#### Solution

Le calcul précédent fournit le reste en même temps que le quotient.

```ocaml
let modulo u v =
  let _, r = quotientReste u v in
  r;;
```

La borne de Q8 s'applique avec $\deg V+1$ pour longueur du diviseur. Comme cette longueur est au plus $\ell_V$, le coût est notamment **$O(\ell_U\ell_V)$**, même si la liste du diviseur non nul comporte des zéros aux degrés les plus élevés.

## Partie III — Multiplication et division rapide

### Q10

#### Solution

On calcule les trois produits suivants.

$$W_b=U_bV_b$$

$$W_h=U_hV_h$$

$$P=(U_b+U_h)(V_b+V_h)$$

Par développement, le terme intermédiaire est $W_m=P-W_b-W_h$. On obtient le produit sous la forme demandée.

$$\boxed{UV=X^{2e}W_h+X^eW_m+W_b}$$

### Q11

#### Solution

`separer` prend un préfixe et rend aussi le suffixe qui le suit. `decaler` préfixe le nombre de zéros demandé.

```ocaml
let rec separer taille liste =
  if taille = 0 then ([], liste)
  else
    match liste with
    | [] -> ([], [])
    | a :: suite ->
        let premiers, derniers = separer (taille - 1) suite in
        (a :: premiers, derniers);;

let rec decaler exposant u =
  if exposant = 0 then u
  else 0 :: decaler (exposant - 1) u;;

let rec produitRapide u v =
  match u, v with
  | [], [] -> []
  | [a], [b] -> [(a * b) mod p]
  | _ ->
      let e = longueur u / 2 in
      let ub, uh = separer e u in
      let vb, vh = separer e v in
      let wb = produitRapide ub vb in
      let wh = produitRapide uh vh in
      let p_milieu = produitRapide (addition ub uh) (addition vb vh) in
      let wm = soustraction (soustraction p_milieu wb) wh in
      addition wb (addition (decaler e wm) (decaler (2 * e) wh));;
```

Les deux opérandes ont la même longueur. Si elle est impaire, les deux sommes ont la longueur des parties hautes, car l'addition conserve les coefficients représentés. La correction découle de Q10 et d'une récurrence sur la longueur. Pour $\ell>0$, le résultat a $2\ell-1$ coefficients, puisque le terme décalé de $2e$ a cette longueur et que les autres termes sont plus courts.

Pour $\ell$ puissance de deux, les trois appels portent sur des listes de longueur $\ell/2$ et le coût local est $O(\ell)$. Au niveau $j$, le coût est $O(\ell(3/2)^j)$ jusqu'à $j=\log_2\ell$. La somme est **$O(\ell^{\gamma})$**, où $\gamma=\log_2 3$. Pour une longueur quelconque $\ell\ge 1$, on peut borner les tailles au niveau $j$ par $N/2^j$, où $N$ est la plus petite puissance de deux supérieure ou égale à $\ell$. La même somme donne $O(N^\gamma)$, donc $O(\ell^\gamma)$.

### Q12

#### Solution

Posons $d=\ell-1$, $e=\lfloor\ell/2\rfloor$ et $t=d-e$. Soit $W$ le polynôme des $2e-1$ premiers coefficients de $U$. Pour $\ell\ge 2$, le premier appel donne le quotient $Q_h$ et le reste $R_h$ de $U_h$ par $V_h$. Avec $S$ défini dans l'énoncé, on obtient

$$U-X^e Q_h V=X^e S+W$$

Les termes de $S$ sont de degré au plus $d-1$ car $\deg R_h<t$, $\deg Q_h\le t$ et $\deg V_b<e$. Comme $2e$ vaut $d$ ou $d+1$, on a $d-1\le 2t$. Le second appel divise donc $S$ par $V_h$. Notons $Q_b$ et $R_b$ ses résultats. La borne sur $\deg S$ donne $\deg Q_b\le e-1$. L'identité précédente devient

$$U-(X^eQ_h+Q_b)V=X^eR_b+W-Q_bV_b$$

Le premier terme à droite est de degré inférieur à $e+t=d$. Les deux autres sont de degré au plus $2e-2$, donc inférieur à $d$. **Le quotient est $X^eQ_h+Q_b$**, et le membre de droite est le reste.

On programme ensemble quotient et reste pour exploiter $R_h$ et $R_b$. `ajuster` fixe la longueur d'une liste, par ajout de zéros aux degrés élevés ou suppression du suffixe. Dans les appels ci-dessous, les coefficients supprimés sont nuls. `produitAjuste` adapte la multiplication rapide à deux longueurs différentes.

```ocaml
let rec ajuster taille u =
  if taille = 0 then []
  else
    match u with
    | [] -> 0 :: ajuster (taille - 1) []
    | a :: suite -> a :: ajuster (taille - 1) suite;;

let produitAjuste u v =
  let lu = longueur u in
  let lv = longueur v in
  if lu = 0 || lv = 0 then []
  else
    let taille = max lu lv in
    let w = produitRapide (ajuster taille u) (ajuster taille v) in
    ajuster (lu + lv - 1) w;;

let rec quotientResteRapide l u v =
  match u, v with
  | [a], [b] -> ([(a * inv b) mod p], [])
  | _ ->
      let e = l / 2 in
      let m = l - e in
      let ub, uh = separer (2 * e) u in
      let vb, vh = separer e v in
      let w, bord = separer (2 * e - 1) ub in
      let qh, rh = quotientResteRapide m uh vh in
      let s =
        soustraction (addition (decaler e rh) (decaler (e - 1) bord))
          (produitAjuste qh vb)
      in
      let qb, rb = quotientResteRapide m (ajuster (2 * m - 1) s) vh in
      let q = addition (decaler e qh) qb in
      let r =
        soustraction (addition (decaler e rb) w) (produitAjuste qb vb)
      in
      (q, ajuster (l - 1) r);;

let divisionRapide u v =
  let q, _ = quotientResteRapide (longueur v) u v in
  q;;
```

La base est la division par une constante non nulle. À chaque étape, $V_h$ a exactement $m=\lceil\ell/2\rceil$ coefficients et le même coefficient dominant que $V$. Les dividendes récursifs sont représentés sur $2m-1$ coefficients. Le résultat est représenté sur $\ell$ coefficients pour le quotient et $\ell-1$ pour le reste.

Le coût local est $O(\ell^\gamma)$ d'après Q11. Lorsque $\ell$ est une puissance de deux, les deux appels sont de taille $\ell/2$ et le coût du niveau $j$ est $O(\ell^\gamma(2/3)^j)$. **Le coût total est $O(\ell^\gamma)$**. Pour une longueur quelconque, on majore de nouveau les tailles par $N/2^j$ avec $N$ la puissance de deux immédiatement supérieure ou égale à $\ell$. La série donne encore $O(\ell^\gamma)$.

### Q13

#### Solution

On lit le reste renvoyé par `quotientResteRapide`. Pour appeler cette fonction, on débarrasse $V$ des éventuels zéros de haut degré et on met $U$ à la longueur requise. Si $\deg U<\deg V$, le reste est directement $U$.

```ocaml
let epurer u =
  renverser (sauterZeros (renverser u));;

let moduloRapide u v =
  let v = epurer v in
  let l = longueur v in
  if l = 0 then failwith "Diviseur nul"
  else
    let u = epurer u in
    let taille = longueur u in
    if taille < l then u
    else if taille > 2 * l - 1 then failwith "Dividende de degre trop grand"
    else
      let _, r = quotientResteRapide l (ajuster (2 * l - 1) u) v in
      r;;
```

Le coût en opérations de corps est **$O((\deg V+1)^\gamma)$** sous l'hypothèse $\deg U\le 2\deg V$. Dans le cas de référence où $U$ et $V$ ont respectivement $2\ell-1$ et $\ell$ coefficients avec $\deg V=\ell-1$, la borne passe de $O(\ell^2)$ par Q9 à $O(\ell^\gamma)$.

## Partie IV — Codage par évaluation multi-points

### Q14

#### Solution

Un paquet de $s>1$ points est scindé en un préfixe de $\lceil s/2\rceil$ points et le suffixe de $\lfloor s/2\rfloor$ points. Le cas d'un seul point donne une feuille d'étiquette $X-\alpha_i$. Toute étiquette est un produit unitaire de degré égal au nombre de feuilles qu'elle couvre. Les deux degrés fils diffèrent donc d'au plus un. À profondeur $j$, un paquet contient au plus $\lceil n/2^j\rceil$ points. La hauteur est au plus $\lceil\log_2 n\rceil$, et elle ne peut être inférieure puisque tout arbre binaire de hauteur $h$ possède au plus $2^h$ feuilles. **L'arbre est optimal et les feuilles sont dans l'ordre des points.**

```ocaml
type arbre = Vide | Noeud of poly * arbre * arbre;;

let etiquette = function
  | Vide -> failwith "Arbre vide"
  | Noeud (m, _, _) -> m;;

let arbreSousProduitsAvec multiplier alpha =
  let rec construire taille points =
    match taille, points with
    | _, [] -> Vide
    | 1, a :: _ -> Noeud ([reduire (-a); 1], Vide, Vide)
    | _ ->
        let taille_gauche = (taille + 1) / 2 in
        let a_gauche, a_droite = separer taille_gauche points in
        let gauche = construire taille_gauche a_gauche in
        let droite = construire (taille - taille_gauche) a_droite in
        let m = multiplier (etiquette gauche) (etiquette droite) in
        Noeud (m, gauche, droite)
  in
  construire (longueur alpha) alpha;;

let arbreSousProduits alpha =
  arbreSousProduitsAvec produitAjuste alpha;;
```

Pour la variante classique, on passe `produit` à `arbreSousProduitsAvec`. À un nœud de taille $s$, le coût du produit est $O(s^b)$ avec $b=2$ dans ce cas et $b=\gamma$ avec `produitAjuste`. Si $n=2^h$, les $2^j$ nœuds du niveau $j$ ont chacun la taille $n/2^j$. Le coût du niveau est $O(n^b2^{(1-b)j})$. La somme géométrique donne **$O(n^2)$ avec `produit` et $O(n^\gamma)$ avec `produitRapide`**. Pour un $n$ quelconque, les mêmes coûts résultent d'une majoration par la puissance de deux supérieure ou égale à $n$.

### Q15

#### Solution

Si $m$ est l'étiquette du père et $v$ celle d'un fils, alors $v$ divise $m$. La différence entre $A$ et $A\bmod m$ est multiple de $v$, donc le reste demandé au fils est

$$A\bmod v=(A\bmod m)\bmod v$$

Pour ce fils de degré $s$, le frère a un degré au plus $s+1$. Le reste du père a donc un degré au plus $2s$, ce qui permet l'appel à `moduloRapide`. À la racine, le degré du message est inférieur à celui de l'étiquette, donc le reste est $A$. L'appel classique à la racine couvre également le cas d'un polynôme $A$ quelconque.

```ocaml
let arbreRestesAvec calculer_reste arbre a =
  let rec construire t r =
    match t with
    | Vide -> Vide
    | Noeud (_, gauche, droite) ->
        Noeud (r, descendre gauche r, descendre droite r)
  and descendre t r =
    match t with
    | Vide -> Vide
    | Noeud (m, _, _) -> construire t (calculer_reste r m)
  in
  match arbre with
  | Vide -> Vide
  | Noeud (m, _, _) -> construire arbre (modulo a m);;

let arbreRestes arbre a =
  arbreRestesAvec moduloRapide arbre a;;
```

Pour un nœud de degré $s$, la réduction a un coût $O(s^\gamma)$ avec `moduloRapide` et $O(s^2)$ avec `modulo`, car le dividende a au plus $2s+1$ coefficients. Pour le message, la racine n'effectue aucune opération de corps. La somme par niveaux de Q14 donne **$O(n^\gamma)$ avec les fonctions rapides et $O(n^2)$ avec les fonctions classiques**, même si $n$ n'est pas une puissance de deux. Pour un $A$ de longueur $\ell_A$ quelconque, il faut ajouter le coût $O((n+1)\max(0,\ell_A-n))$ de la réduction classique à la racine.

### Q16

#### Solution

Le reste de $A$ par $X-\alpha_i$ est constant. En évaluant la division euclidienne en $\alpha_i$, on voit que cette constante vaut $A(\alpha_i)$. On lit donc les étiquettes des feuilles de gauche à droite, avec un accumulateur représentant le suffixe déjà construit. La liste vide représente le reste nul.

```ocaml
let codageArbre alpha a =
  let produits = arbreSousProduits alpha in
  let restes = arbreRestes produits a in
  let rec lire t suite =
    match t with
    | Vide -> suite
    | Noeud (r, Vide, Vide) ->
        let valeur_feuille = match r with [] -> 0 | b :: _ -> b in
        valeur_feuille :: suite
    | Noeud (_, gauche, droite) ->
        let suite = lire droite suite in
        lire gauche suite
  in
  lire restes [];;
```

La lecture est linéaire en nombre de nœuds. Les deux constructions donnent un coût total **$O(n^{\log_2 3})$** en opérations de corps.

## Bilan

L'évaluation séparée coûte $O(nk)$. La multiplication à trois appels de Karatsuba permet la division rapide, puis la construction et l'exploitation des arbres de sous-produits en $O(n^{\log_2 3})$ opérations dans $\mathbb F_p$.
