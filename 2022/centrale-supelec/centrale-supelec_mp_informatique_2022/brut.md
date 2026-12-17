# Centrale-Supélec MP — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/24f14477778334da412f4d080c2639ec0f5c2be3#diff-82718120caccba9755164c96c7ea6df05cf6149ede08b0d9148a63bfd737c1f6) |

## Présentation du sujet

L'épreuve d'option informatique dure 4 heures et comporte 50 questions. La partie I construit un automate déterministe minimal par transposition et déterminisation. La partie II passe d'un automate à une expression rationnelle par l'étoile d'une matrice. La partie III effectue le passage inverse par les dérivées partielles d'Antimirov. Les programmes sont écrits en Caml ; les coûts indiqués sont des coûts temporels dans le pire cas.

## Partie I — Mots et automates

### I.A — Miroir d'un mot et automate transposé

### Q1
#### Solution

L'automate peut lire un préfixe quelconque sur les boucles de 0. Pour atteindre 2, il doit ensuite lire $ab$ sur le chemin de 0 à 2, puis ne lire que des $a$. En renversant l'ordre des lettres et des facteurs, on obtient les deux langages, donnés ici par leurs expressions rationnelles :

$$\boxed{L_1=(a+b)^\star ab\,a^\star}$$

$$\boxed{\widetilde L_1=a^\star ba(a+b)^\star}$$

### Q2
#### Solution

```text
    ↺ a                         ↺ a,b
→  [2]  ───b──→  [1]  ───a──→  [0]  →
```

L'état initial est 2, l'état final est 0. Les deux boucles en 0 et la boucle en 2 sont conservées.

### Q3
#### Solution

On prend $I'=F$, $F'=I$ et

$$\boxed{T'=\{(q',c,q)\mid(q,c,q')\in T\}}.$$

À tout chemin de $i$ à $f$ étiqueté par $w$ correspond, dans le transposé, le chemin de $f$ à $i$ étiqueté par $\widetilde w$. Cette correspondance est involutive et vaut aussi pour les chemins de longueur nulle. Elle échange exactement les chemins acceptants des deux automates, avec renversement du mot lu.

### Q4
#### Solution

```ocaml
let transpose a =
  { nb = a.nb; init = a.final; final = a.init;
    trans = List.map (fun (p,c,q) -> (q,c,p)) a.trans }
```

### Q5
#### Solution

Si $m$ est la longueur de la liste des transitions, `List.map` traite $m$ triplets en temps constant chacun. Les listes initiale et finale sont échangées sans copie. Le coût est **$O(1+m)$**.

### I.B — Palindromes et rationalité

### Q6
#### Solution

```ocaml
let palindrome s =
  let rec test i j =
    i >= j || (s.[i] = s.[j] && test (i+1) (j-1))
  in
  test 0 (String.length s - 1)
```

Chaque appel compare les extrémités de la portion restante. Pour une chaîne de longueur $n$, il y a au plus $\lfloor n/2\rfloor$ comparaisons, soit un temps **$O(1+n)$**. Le test d'arrêt précède tout accès à la chaîne.

### Q7
#### Solution

Si $\Sigma=\{a\}$, chaque mot $a^n$ est son propre miroir. Ainsi **$\mathrm{Pal}(\Sigma)=a^\star$ est rationnel**.

### Q8
#### Solution

Prenons deux lettres distinctes $a,b$. Si les palindromes formaient un langage rationnel, leur intersection avec $a^\star ba^\star$ serait reconnaissable. Or cette intersection vaut

$$K=\{a^kba^k\mid k\geq 0\}.$$

Dans un automate déterministe complet à $n$ états reconnaissant $K$, deux des $n+1$ préfixes $\varepsilon,a,\ldots,a^n$, disons $a^i$ et $a^j$ avec $i<j$, conduiraient au même état. Le suffixe $ba^i$ serait alors accepté après les deux préfixes, alors que seul $a^iba^i$ appartient à $K$. Contradiction : **$\mathrm{Pal}(\Sigma)$ n'est pas rationnel**.

### Q9
#### Solution

$L_{q,q'}$ est reconnu par $(Q,\{q\},\{q'\},T)$. Un chemin de $A$ est acceptant si et seulement si ses extrémités sont respectivement initiale et finale, d'où

$$\boxed{L_A=\bigcup_{i\in I,\ f\in F}L_{i,f}}.$$

### Q10
#### Solution

$(\Sigma^2)^\star$ est l'ensemble des mots de longueur paire. Si $w=uv$ est un palindrome avec $|u|=|v|$, la seconde moitié de $w$ est le miroir de sa première moitié, donc $v=\widetilde u$. Réciproquement, $u\widetilde u$ est de longueur paire et invariant par miroir, y compris pour $u=\varepsilon$. Ainsi

$$\boxed{\mathrm{Pal}(\Sigma)\cap(\Sigma^2)^\star=\{u\widetilde u\mid u\in\Sigma^\star\}}.$$

### Q11
#### Solution

Le miroir de $a^kb$ est $ba^k$, d'où

$$\boxed{D(a^\star b)=\{a^k b^2 a^k\mid k\geq 0\}}.$$

Si $w=a^i b^j$, alors $w\widetilde w=a^i b^{2j}a^i$. Réciproquement, si $w\widetilde w\in a^\star b^\star a^\star$, le mot $w$ n'utilise que $a,b$. Un $a$ situé après un $b$ dans $w$ séparerait ce $b$ de son symétrique dans $w\widetilde w$, en contradiction avec l'unicité du bloc de $b$ lorsqu'il existe. Ainsi

$$\boxed{R(a^\star b^\star a^\star)=a^\star b^\star}.$$

### Q12
#### Solution

**$D(L)$ n'est pas toujours reconnaissable.** Le langage $D(a^\star b)$ de Q11 ne l'est pas : dans un automate déterministe fini, deux préfixes $a^i,a^j$ avec $i<j$ aboutiraient au même état, alors que le suffixe $b^2a^i$ les distingue.

**$R(L)$ est toujours reconnaissable.** En coupant un chemin acceptant étiqueté par $w\widetilde w$ à l'état $q$ atteint après $w$, on obtient l'équivalence

$$\boxed{R(L)=\bigcup_{i\in I,\ q\in Q,\ f\in F}\left(L_{i,q}\cap\widetilde{L_{q,f}}\right)}.$$

En effet, les deux conditions de l'intersection donnent aussi deux chemins qui se recollent en $q$. On conclut par Q3, Q9 et la stabilité des langages reconnaissables par intersection et union finies.

### I.C — Déterminisation

### Q13
#### Solution

```ocaml
let a2 =
  { nb = 4; init = [0]; final = [3];
    trans = [(0,'b',0); (0,'a',1); (1,'b',0);
             (0,'b',2); (2,'a',3)] }
```

Les retours élémentaires en 0 lisent $b$ ou $ab$. Le départ de 0 vers 2 impose le suffixe final $ba$. Le langage est donc exactement $(b+ab)^\star ba$.

### Q14
#### Solution

Dans $\widetilde{\mathcal A}_2$, l'état initial est 3. Pour chaque partie, on réunit les destinations par la lettre considérée. Les parties finales sont celles contenant 0.

| État de $\mathcal A_3$ | Partie de départ de la transition | $a$ | $b$ |
|---|---|---|---|
| $e_0$ | $\{3\}$ | $e_1$ | $e_2$ |
| $e_1$ | $\{2\}$ | $e_2$ | $e_3$ |
| $e_2$ | $\varnothing$ | $e_2$ | $e_2$ |
| $e_3$ | $\{0\}$ | $e_2$ | $e_4$ |
| $e_4$ | $\{0,1\}$ | $e_3$ | $e_4$ |

**Initial : $e_0$. Finaux : $e_3,e_4$.** Toutes ces parties sont accessibles et la table est fermée par transition.

### Q15
#### Solution

La partie initiale est l'ensemble des états finaux de $\mathcal A_3$. La transition par $c$ depuis une partie $S$ donne l'ensemble des prédécesseurs par $c$ des éléments de $S$ dans la table de Q14.

| État de $\mathcal A_4$ | Partie | $a$ | $b$ |
|---|---|---|---|
| $q_0$ | $\{e_3,e_4\}$ | $q_1$ | $q_2$ |
| $q_1$ | $\{e_4\}$ | $q_3$ | $q_0$ |
| $q_2$ | $\{e_1,e_3,e_4\}$ | $q_4$ | $q_2$ |
| $q_3$ | $\varnothing$ | $q_3$ | $q_3$ |
| $q_4$ | $\{e_0,e_4\}$ | $q_3$ | $q_0$ |

**Initial : $q_0$. Final : $q_4$**, seule partie contenant $e_0$.

### Q16
#### Solution

La déterminisation conserve le langage ; deux transpositions le renversent deux fois. Donc

$$\boxed{L_{\mathcal A_4}=L_2=(b+ab)^\star ba}.$$

### Q17
#### Solution

```ocaml
let rec supprimer = function
  | [] -> []
  | x :: t ->
      if List.mem x t then supprimer t else x :: supprimer t
```

On conserve exactement la dernière occurrence de chaque valeur.

### Q18
#### Solution

Sur une liste de longueur $p$ sans doublon, les appels à `List.mem` font $(p-1)+(p-2)+\cdots+1$ comparaisons. C'est aussi un majorant pour toute liste de cette longueur. Le coût est **$O(p^2)$**, à comparaison élémentaire de coût constant.

### Q19
#### Solution

```ocaml
let est_dans q k = (k / pow.(q)) mod 2 = 1
```

La division entière décale le chiffre binaire de rang $q$ jusqu'aux unités ; le reste modulo 2 l'isole. Coût **$O(1)$** avec les entiers du sujet.

### Q20
#### Solution

```ocaml
let ajoute q k =
  if est_dans q k then k else k + pow.(q)

let numero l =
  List.fold_left (fun k q -> ajoute q k) 0 l
```

L'accumulateur code l'ensemble des valeurs déjà lues : $2^q$ n'est ajouté que si le bit correspondant est nul.

### Q21
#### Solution

```ocaml
let intersecte l k = List.exists (fun q -> est_dans q k) l
```

### Q22
#### Solution

```ocaml
let etat_suivant k t =
  List.fold_left
    (fun (ka,kb) (p,c,q) ->
       if not (est_dans p k) then (ka,kb)
       else match c with
         | 'a' -> (ajoute q ka, kb)
         | 'b' -> (ka, ajoute q kb)
         | _ -> invalid_arg "etat_suivant")
    (0,0) t
```

Les deux accumulateurs codent les destinations déjà rencontrées depuis la partie $k$, pour chaque lettre.

### Q23
#### Solution

```ocaml
let rec cherche (k : int) = function
  | [] -> -1
  | (u,v) :: t -> if k = u then v else cherche k t
```

### Q24
#### Solution

On explore les parties depuis `numero a.init` avec une pile. La liste `noms` enregistre le numéro définitif **dès la découverte** : chaque partie découverte est empilée une seule fois.

```ocaml
let determinise a =
  let noms = ref [] and pile = ref [] and nb = ref 0 in
  let fin = ref [] and tr = ref [] in
  let inscrire k =
    let v = cherche k !noms in
    if v <> -1 then v
    else begin
      let i = !nb in
      incr nb;
      noms := (k,i) :: !noms;
      pile := (k,i) :: !pile;
      i
    end
  in
  let initial = inscrire (numero a.init) in
  let rec explorer () =
    match !pile with
    | [] -> ()
    | (k,i) :: reste ->
        pile := reste;
        (if intersecte a.final k then fin := i :: !fin);
        let ka,kb = etat_suivant k a.trans in
        let ia = inscrire ka in
        let ib = inscrire kb in
        tr := (i,'a',ia) :: (i,'b',ib) :: !tr;
        explorer ()
  in
  explorer ();
  { nb = !nb; init = [initial]; final = !fin; trans = !tr }
```

Chaque état inscrit est accessible. Inversement, l'exploration traite les deux successeurs de chaque partie inscrite ; à l'arrêt, aucune partie accessible ne manque. Une partie est finale exactement lorsqu'elle rencontre `a.final`. La partie vide est traitée comme toute autre partie.

### Q25
#### Solution

Notons $\ell_I$, $\ell_F$ et $\ell_T$ les longueurs des listes d'états initiaux, d'états finaux et de transitions. L'initialisation coûte $O(1+\ell_I)$.

Pour chacune des $N$ parties, on parcourt les transitions et au plus toute la liste des états finaux, puis on effectue deux recherches parmi au plus $N$ couples. Le coût est en $O\bigl(1+\ell_I+N(\ell_T+\ell_F+N)\bigr)$.

Si ces listes codent les ensembles sans répétition, les longueurs $\ell_I$ et $\ell_F$ sont majorées par $n$. L'alphabet binaire donne $\ell_T\leq 2n^2$. Le coût est alors

$$\boxed{O\bigl(N(n^2+N)\bigr)}.$$

### I.D — Algorithme de Brzozowski

### Q26
#### Solution

Notons $S_u=\delta^\star(I,u)$ la partie atteinte dans $A_{\mathrm{det}}$ : son état initial est la partie $I$. Si $q\in S_u$, il existe dans $A$ un chemin d'un état initial à $q$ étiqueté par $u$. Le miroir étant accessible depuis $f$, il y existe un chemin de $f$ à $q$, disons d'étiquette $z$. Dans $A$, son renversé va de $q$ à $f$ en lisant $w=\widetilde z$. Par concaténation, **$uw\in L$**.

### Q27
#### Solution

Soient $u^{-1}L=v^{-1}L$ et $q\in S_u$. Prenons le suffixe $w$ construit en Q26, avec un chemin de $q$ à $f$ d'étiquette $w$. Puisque $uw\in L$, on a $vw\in L$. Sur un chemin acceptant pour $vw$, soit $p$ l'état atteint après $v$. Dans le miroir, $p$ et $q$ sont tous deux atteints depuis $f$ par $\widetilde w$. Le miroir étant déterministe, $p=q$. On a donc $q\in S_v$. L'inclusion inverse suit en échangeant $u$ et $v$, d'où **$S_u=S_v$**.

### Q28
#### Solution

$B=(\widetilde A)_{\mathrm{det}}$ est déterministe accessible et reconnaît $\widetilde L$. Posons $C=\widetilde B$. Cet automate reconnaît $L$, a pour unique état final l'état initial de $B$, et son miroir $B$ est déterministe accessible. Q27 s'applique donc à $C$ : **$C_{\mathrm{det}}$ reconnaît $L$ et vérifie $(*)$**.

### Q29
#### Solution

```ocaml
let minimal a =
  determinise (transpose (determinise (transpose a)))
```

Dans tout déterministe complet reconnaissant $L$, deux mots arrivant au même état ont le même quotient de $L$. Ici la réciproque est garantie par $(*)$. Les états accessibles correspondent donc exactement aux quotients distincts : **l'automate est minimal parmi les déterministes complets**. On fait abstraction de la borne de représentation des parties, comme demandé.

## Partie II — Expression rationnelle associée à un automate

### II.A — Simplification d'expressions rationnelles équivalentes

**II.A.1)**

### Q30
#### Solution

```ocaml
type exprat =
  | Vide | Epsilon | Lettre of char
  | Union of exprat * exprat
  | Concat of exprat * exprat
  | Etoile of exprat

let rec lettre = function
  | Vide | Epsilon -> 0
  | Lettre _ -> 1
  | Union (e,f) | Concat (e,f) -> lettre e + lettre f
  | Etoile e -> lettre e
```

Chaque feuille `Lettre` compte une fois ; on trouve bien $2+4+1=7$ dans l'exemple.

### Q31
#### Solution

```ocaml
let rec est_vide = function
  | Vide -> true
  | Epsilon | Lettre _ | Etoile _ -> false
  | Union (e,f) -> est_vide e && est_vide f
  | Concat (e,f) -> est_vide e || est_vide f
```

Un produit de deux langages non vides contient la concaténation de deux de leurs mots. Toute étoile contient $\varepsilon$.

**II.A.2)**

### Q32
#### Solution

```ocaml
let se = function
  | Etoile Vide | Etoile Epsilon -> Epsilon
  | Etoile (Etoile e) -> Etoile e
  | e -> e
```

### Q33
#### Solution

Notons $\mathsf{Vide}$ l'expression du langage vide. Chaque réduction $b\cdot\mathsf{Vide}\equiv\mathsf{Vide}$ élimine une concaténation et rend possible la réduction au niveau supérieur. Après les $n$ concaténations, on réduit $a+\mathsf{Vide}$ en $a$. Il faut **exactement $n+1$ applications**.

### Q34
#### Solution

```ocaml
let rec simplifie = function
  | Union (e,f) -> su (Union (simplifie e, simplifie f))
  | Concat (e,f) -> sc (Concat (simplifie e, simplifie f))
  | Etoile e -> se (Etoile (simplifie e))
  | e -> e
```

Après simplification des fils, une règle à la racine renvoie un fils déjà simplifié ou une constante ; si aucune ne s'applique, le nœud reconstruit est irréductible. Cela prouve le résultat par induction sur l'expression.

### II.B — Matrices d'expressions rationnelles

**II.B.1)**

### Q35
#### Solution

```ocaml
type mat = exprat array array

let somme (a : mat) (b : mat) =
  Array.mapi (fun i ligne ->
    Array.mapi (fun j e -> Union (e, b.(i).(j))) ligne) a
```

On construit un tableau par ligne et un constructeur par case sans copier les sous-expressions. Le coût est $O(1+n+np)$, soit **$O(np)$** pour des dimensions positives.

### Q36
#### Solution

```ocaml
let produit (a : mat) (b : mat) =
  let p = Array.length b in
  let q = if p = 0 then 0 else Array.length b.(0) in
  Array.init (Array.length a) (fun i ->
    Array.init q (fun j ->
      let s = ref Vide in
      for k = 0 to p-1 do
        s := Union (!s, Concat (a.(i).(k), b.(k).(j)))
      done;
      !s))
```

Chaque case accumule l'union des $p$ concaténations dans l'ordre premier facteur, second facteur. Un tableau sans ligne ne stocke aucune largeur. On convient qu'il représente la matrice de taille $0\times 0$. Le coût est $O(1+n+npq)$, soit **$O(npq)$** pour des dimensions positives.

**II.B.2) Étude de l'étoile d'une matrice de taille 2**

### Q37
#### Solution

Posons $U=(a+bd^\star c)^\star$ et $V=(d+ca^\star b)^\star$. Les retours élémentaires en 0 lisent $a$ ou $bd^\star c$, et ceux en 1 lisent $d$ ou $ca^\star b$. Pour passer de 0 à 1, on lit $a^\star b$ jusqu'à la première arrivée en 1, puis on suit un chemin fermé en 1, éventuellement vide. Le raisonnement est le même dans l'autre sens. La matrice des expressions représentant les $L_{i,j}$ est donc

$$\begin{pmatrix}U&a^\star bV\\ d^\star cU&V\end{pmatrix}.$$

**II.B.3) Étoile d'une matrice carrée de taille quelconque**

### Q38
#### Solution

Posons $r=n-1$. On conserve $D^\star$, la ligne $P=a^\star B$ et la colonne $H=D^\star C$. Voici les coûts des calculs non récursifs :

| Calcul | Temps |
|---|---|
| $a^\star$, puis $P$ | $O(1)$, puis $O(r)$ |
| $H$ | $O(r^2)$ |
| $BH$, somme avec $a$, étoile scalaire donnant $A'$ | $O(r)$, puis $O(1)$ chacune |
| $CP$, somme avec $D$ | $O(r^2)$ chacun |
| $B'=PD'$, $C'=HA'$ | $O(r^2)$, $O(r)$ |

Les deux étoiles d'ordre $r$ sont celles de $D$ et de $D+CP$. Découpage et recollement coûtent au plus $O(n^2)$. Ainsi

$$C(n)=2C(n-1)+O(n^2).$$

Après division par $2^n$, les surcoûts se somment en $O(\sum_{k=2}^n k^2/2^k)=O(1)$. Le temps est **$O(2^n)$**, et même d'ordre $2^n$ puisque l'arbre contient au moins $2^{n-1}$ appels de base.

### Q39
#### Solution

Posons $h=n/2$. On calcule $A^\star,D^\star$, puis $P=A^\star B$, $H=D^\star C$, puis les étoiles de $A+BH$ et de $D+CP$, donnant $A',D'$. On termine par $PD'$ et $HA'$. Il y a quatre appels de taille $h$, six produits en $O(h^3)$ chacun et deux sommes en $O(h^2)$ chacune. Avec les copies de blocs :

$$C(n)=4C(n/2)+O(n^3).$$

Au niveau $j$, le coût hors appels est en $O(n^3/2^j)$ ; les feuilles sont au nombre de $n^2$. La somme des coûts donne **$O(n^3)$**.

### Q40
#### Solution

On peut partager $n$ en $\lfloor n/2\rfloor$ et $\lceil n/2\rceil$. L'arbre des coûts est majoré par celui de la puissance de deux $p$ immédiatement supérieure ou égale à $n$ : à toute profondeur, le nombre d'appels et leurs tailles sont majorés par ceux de cet arbre. Comme $p<2n$ pour $n\geq 1$, on conserve **$O(n^3)$**.

On pourrait aussi compléter à la taille $p$ par des indices isolés, avec des coefficients $\mathsf{Vide}$. Après le calcul de l'étoile, le bloc extrait représente les mêmes langages de chemins entre indices d'origine.

### Q41
#### Solution

```ocaml
let rec etoile (m : mat) : mat =
  let n = Array.length m in
  if n = 0 then [||]
  else if n = 1 then [| [| Etoile (m.(0).(0)) |] |]
  else
    let h = n / 2 in
    let a,b,c,d = decouper m h (n-h) in
    let sa = etoile a and sd = etoile d in
    let p = produit sa b and r = produit sd c in
    let aa = etoile (somme a (produit b r)) in
    let dd = etoile (somme d (produit c p)) in
    recoller aa (produit p dd) (produit r aa) dd
```

### II.C — Algorithme de Conway

### Q42
#### Solution

On choisit $x_i=\varepsilon$ si $i\in I$, et $x_i=\mathsf{Vide}$ sinon. De même, $y_j=\varepsilon$ si $j\in F$, et $y_j=\mathsf{Vide}$ sinon. Dans le coefficient du produit, le terme $x_i[M_A^\star]_{i,j}y_j$ représente le langage vide sauf si $i\in I$ et $j\in F$, auquel cas il représente $L_{i,j}$. D'après Q9,

$$\boxed{\mathcal L\bigl([XM_A^\star Y]_{0,0}\bigr)=L_A}.$$

### Q43
#### Solution

```ocaml
let langage a =
  let n = a.nb in
  if n = 0 then Vide
  else
    let m = Array.init n (fun _ -> Array.make n Vide) in
    List.iter (fun (i,c,j) ->
      m.(i).(j) <- su (Union (m.(i).(j), Lettre c))) a.trans;
    let x = [| Array.make n Vide |] in
    let y = Array.init n (fun _ -> [| Vide |]) in
    List.iter (fun i -> x.(0).(i) <- Epsilon) a.init;
    List.iter (fun j -> y.(j).(0) <- Epsilon) a.final;
    (produit (produit x (etoile m)) y).(0).(0)
```

Notons $\ell_I$, $\ell_F$ et $\ell_T$ les longueurs des listes d'états initiaux, d'états finaux et de transitions. Pour $n\geq 1$, la construction de $M_A$ coûte $O(n^2+\ell_T)$.

Les deux vecteurs coûtent $O(n+\ell_I+\ell_F)$ à construire, puis les produits coûtent respectivement $O(n^2)$ et $O(n)$. Avec l'étoile, le temps est en $O(n^3+\ell_I+\ell_F+\ell_T)$.

Si les listes codent des ensembles sans répétition, cela donne **$O(n^3+|T|)$**, soit **$O(n^3)$ à alphabet fixé**, car $|T|\leq |\Sigma|n^2$. Cette borne compte la construction de l'expression avec partage des sous-expressions.

## Partie III — Automate des dérivées d'Antimirov

### Q44
#### Solution

Notons $K=(ab+b)^\star$, écrivons $E=K(ba)$ et posons $P=(bK)(ba)$. Les dérivées de $ab+b$ par $a$ et $b$ valent respectivement $\{b\}$ et $\{\varepsilon\}$. Celles de $K$ valent donc $\{bK\}$ et $\{K\}$. Comme $K$ contient le mot vide dans son langage, il faut aussi dériver $ba$, ce qui donne respectivement $\varnothing$ et $\{a\}$. Ainsi

$$\boxed{\partial_a(E)=\{P\}}$$

$$\boxed{\partial_b(E)=\{E,a\}}.$$

### Q45
#### Solution

Depuis $P$, seule la lecture de $b$ est possible et redonne $E$. Depuis l'expression $a$, la lecture de $a$ donne $\varepsilon$. L'expression $\varepsilon$ n'a aucun successeur. Le graphe est donc :

```text
→ [E] ──a──→ [P] ──b──→ [E]
  [E] ──b──→ [E]
  [E] ──b──→ [a] ──a──→ [ε] →
```

Les occurrences de $E$ désignent le même sommet. Parmi les quatre expressions atteintes, seule $\varepsilon$ représente un langage qui contient le mot vide. **$Q=\{E,P,a,\varepsilon\}$, $I=\{E\}$, $F=\{\varepsilon\}$.**

### Q46
#### Solution

Un mot $t$ appartient à $v^{-1}(u^{-1}L)$ si et seulement si $vt\in u^{-1}L$, c'est-à-dire si et seulement si $u(vt)\in L$. Par associativité, c'est la condition $t\in(uv)^{-1}L$. Donc **$v^{-1}(u^{-1}L)=(uv)^{-1}L$**.

### Q47
#### Solution

Le quotient par une lettre commute aux unions. En appliquant la propriété admise à chaque expression de $S$, on obtient $\mathcal L(\partial_x(S))=x^{-1}\mathcal L(S)$. Pour $w=\varepsilon$, $\partial_\varepsilon(S)=S$.

En réunissant l'identité $\partial_{ux}(G)=\partial_x(\partial_u(G))$ pour les expressions $G$ de $S$, on obtient $\partial_{ux}(S)=\partial_x(\partial_u(S))$ car la dérivation ensembliste commute aux unions. Si le résultat est vrai pour $u$, alors

$$\begin{aligned}
\mathcal L(\partial_{ux}(S))
 &=\mathcal L(\partial_x(\partial_u(S)))\\
 &=x^{-1}\mathcal L(\partial_u(S))\\
 &=x^{-1}(u^{-1}\mathcal L(S))\\
 &=(ux)^{-1}\mathcal L(S),
\end{aligned}$$

par Q46. La propriété est démontrée pour tout mot par récurrence.

### Q48
#### Solution

Pour le mot vide, l'ensemble atteint est $\{E\}=\partial_\varepsilon(E)$.

Supposons que l'ensemble atteint après $u$ soit $\partial_u(E)$. Pour tout $G$ de cet ensemble, $\partial_x(G)\subseteq\partial_{ux}(E)$. Chaque expression obtenue appartient bien à $Q$ et constitue donc un successeur de $G$ par $x$.

L'ensemble atteint après $ux$ est la réunion de ces dérivées, soit $\partial_x(\partial_u(E))=\partial_{ux}(E)$. La récurrence donne l'égalité demandée.

### Q49
#### Solution

D'après Q48, $w$ est accepté si et seulement si $\partial_w(E)$ contient une expression dont le langage contient $\varepsilon$. Cela équivaut à $\varepsilon\in\mathcal L(\partial_w(E))$, donc par Q47 à $\varepsilon\in w^{-1}\mathcal L(E)$, soit $w\in\mathcal L(E)$. **L'automate reconnaît exactement $\mathcal L(E)$.**

### Q50
#### Solution

Raisonnons par induction sur la syntaxe. Les ensembles $Q(\mathsf{Vide})$ et $Q(\varepsilon)$ sont vides, puisque toutes les dérivées par une lettre sont vides. Pour une lettre $x$, $Q(x)=\{\varepsilon\}$. La borne est donc vraie aux feuilles. En réunissant (III.1) à (III.3) sur tous les mots non vides, et en notant que les suffixes utilisés sont non vides, on obtient :

$$\begin{aligned}
Q(G+H)&=Q(G)\cup Q(H),\\
Q(GH)&\subseteq \bigl(Q(G)\cdot\{H\}\bigr)\cup Q(H),\\
Q(G^\star)&\subseteq Q(G)\cdot\{G^\star\}.
\end{aligned}$$

L'image d'un ensemble par concaténation avec une expression fixée n'a pas plus d'éléments que cet ensemble. Le cardinal est donc majoré par $\|G\|+\|H\|$ dans les deux cas binaires et par $\|G\|$ pour l'étoile, d'après l'hypothèse d'induction. C'est à chaque fois le nombre d'occurrences de lettres de l'expression construite.

$$\boxed{|Q(E)|\leq\|E\|}$$

L'ensemble de tous les états est $Q(E)\cup\{E\}$ : **l'automate d'Antimirov est fini et possède au plus $\|E\|+1$ états.**

## Bilan

Deux miroirs et deux déterminisations accessibles donnent le déterministe complet minimal. Dans l'autre sens, l'étoile matricielle équilibrée construit en temps cubique à alphabet fixé une expression à sous-expressions partagées. Enfin, les dérivées partielles construisent un automate non déterministe dont le nombre d'états est linéaire en nombre d'occurrences de lettres.
