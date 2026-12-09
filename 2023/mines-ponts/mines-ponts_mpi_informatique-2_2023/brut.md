# Mines-Ponts MPI — Informatique 2 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Seconde épreuve d'informatique du concours Mines-Télécom 2023, réservée à la filière MPI (École des Ponts ParisTech, ISAE-SUPAERO, ENSTA Paris, Télécom Paris, Mines Paris, Mines Saint-Étienne, Mines Nancy, IMT Atlantique, ENSAE Paris, Chimie ParisTech - PSL). Durée 4 h ; calculatrice et tout dispositif électronique interdits. L'énoncé (12 pages) comporte un problème unique de **38 questions** en quatre sections, déclarées traitables séparément à condition d'avoir lu la section 1 :

- **Section 1 — Complexité de Kolmogoroff** (Q1–Q8) : définition de $K(y)$ via une machine universelle OCaml `eval : string -> string` ; majorations de $K(y_0)$ pour $y_0$ = « 1 » suivi de $10^{10}$ zéros (l'entier $10^{10^{10}}$ écrit en décimal) ; non-calculabilité de $K$ ; décompresseurs et théorème d'invariance ;
- **Section 2 — Huffman** (Q9–Q14) : type et valeur d'un code OCaml obscur, comptage des caractères, arbre de Huffman, longueur 239 bits ;
- **Section 3 — Interlude** (Q15–Q17) : portée des variables, cellules `ref` et closures à travers trois propositions de `new_string` ;
- **Section 4 — De Bruijn** (Q18–Q38) : grammaires $G_0$, $G_1$, $G_2$, $G$, automate de Glushkov, analyse syntaxique en OCaml, termes de De Bruijn et codage binaire, substitution sans capture, réduction, et décompresseur $B$ ($K_B(y_0) \le 70$).

Le codage demandé est en **OCaml exclusivement**. Les questions de dessin (arbre de Huffman Q13, automate de Glushkov Q19, terme de De Bruijn Q30) sont décrites en texte structuré dans ce corrigé.

**Limite de la source** : le sujet a été extrait en texte à partir du PDF ; le résultat admis de la question 38 (interprétation de $\pi$) comporte une formule dont l'exposant a été partiellement perdu dans l'extraction ; l'interprétation retenue, $n^{n^n}$, est cohérente avec la borne annoncée $K_B(y_0) \le 70$ (longueur calculée : exactement 70). Aucun schéma n'étant lisible en texte, les questions de dessin sont traitées par description textuelle précise.

## Section 1 — Complexité de Kolmogoroff

### Q1
#### Solution
La chaîne $x_0 = y_0$ décrit $y_0$ (par hypothèse de l'énoncé, `eval x0` termine et renvoie $y_0$), donc :

$$K(y_0) \le |x_0| = 1 + 10^{10}$$

### Q2
#### Solution
Avec $n' = \lfloor n/2 \rfloor$, on a $n - 2n' \in \{0, 1\}$, donc :

$$10^n = 10^{\,n-2n'} \times \left(10^{n'}\right)^2$$

Stratégie « diviser pour régner » : on calcule $m = 10^{\lfloor n/2 \rfloor}$ récursivement, puis on élève au carré (et on multiplie par 10 si $n$ est impair) :

```ocaml
let rec exp10 n =
  if n = 0 then 1
  else
    let m = exp10 (n / 2) in
    if n mod 2 = 0 then m * m else 10 * m * m
```

Alors `string_of_int (exp10 (exp10 10))` vaut `string_of_int (10^(10^10)) = y0` : la chaîne

```ocaml
let rec exp10 n = if n = 0 then 1 else let m = exp10 (n / 2) in if n mod 2 = 0 then m * m else 10 * m * m in string_of_int (exp10 (exp10 10))
```

est une description de $y_0$, de longueur environ $1{,}2 \times 10^2$ caractères (constante, « à $10^2$ près »), d'où :

$$K(y_0) \le |x| \approx 1{,}2 \times 10^{2}$$

### Q3
#### Solution
Sur une machine réelle : (i) les entiers OCaml sont codés sur 63 bits, et $10^{10^{10}}$ dépasse de loin $2^{62}$ → débordement immédiat ; (ii) même avec des entiers de taille arbitraire, $10^{10^{10}}$ comporte $10^{10}+1$ chiffres, soit environ $3{,}3 \times 10^{10}$ bits $\approx 4{,}1$ Go, et `string_of_int` produirait en outre une chaîne de $10^{10}$ caractères ($\approx 10$ Go) ; (iii) le temps de calcul (une trentaine d'élévations au carré de nombres de plus en plus grands) serait prohibitif. C'est la machine idéale de l'énoncé (mémoire infinie, types natifs de taille quelconque) qui rend le calcul possible en théorie.

### Q4
#### Solution
Bijection $\varphi : \mathbb{N} \to \Sigma^*$ : $\varphi(0) = $ « » (chaîne vide) ; pour $n \ge 1$, on écrit $n$ en base 256 en **numération bijective** (chiffres $1..256$) et on remplace le chiffre $k$ par `Char.chr (k-1)` :

```ocaml
let phi (n : int) : string =
  if n = 0 then ""
  else begin
    let b = Buffer.create 16 in
    let rec aux m =
      if m > 0 then begin
        let d = (m - 1) mod 256 in
        Buffer.add_char b (Char.chr d);
        aux ((m - 1) / 256)
      end
    in
    aux n;
    Buffer.contents b
  end
```

Toute chaîne non vide correspond à exactement un entier $n \ge 1$ (numération bijective), et 0 à la chaîne vide : $\varphi$ est bijective.

### Q5
#### Solution

```ocaml
let rec psi (m : int) : int =
  let n = ref 0 in
  while kolmogoroff (phi !n) < m do incr n done;
  !n
```

### Q6
#### Solution
Par définition de $\psi(m)$ comme minimum, on a $K(\varphi(\psi(m))) \ge m$.

Réciproquement, l'application $m \mapsto \varphi(\psi(m))$ est calculée par le programme fixe `psi` de la question 5 à partir de $m$ seul : il existe donc un programme enveloppe $W$ de longueur constante tel que `eval (W ^ lit(m)) = phi (psi m)`, d'où :

$$K(\varphi(\psi(m))) \le K(m) + c \le \lceil \log_2 m \rceil + c' = O(\log m)$$

(car $K(m)$ est majorée par la longueur de l'écriture binaire de $m$ plus une constante). Pour $m$ assez grand, l'encadrement $m \le K(\varphi(\psi(m))) \le c \log m$ est absurde. **Conclusion : la fonction `kolmogoroff` ne peut pas exister — $K$ n'est pas calculable** (indécidable, au même titre que le problème de l'arrêt).

### Q7
#### Solution
Un tel programme s'appelle un **compilateur** (compiler) : il transforme un code source écrit dans un langage en un code équivalent dans un second langage.

### Q8
#### Solution
Soit $z$ une description de $y$ par rapport à $D$ de longueur minimale $|z| = K_D(y)$, et soit $\mathrm{src}_d$ le code source de `d`. La chaîne $x$ formée du code enveloppe « `(fun z -> eval (d z))` », suivi du littéral de $\mathrm{src}_d$ et du littéral de $z$, est un code OCaml valide et `eval x = eval (d z) = y` : c'est une description de $y$ au sens universel. Donc :

$$K(y) \le |x| = K_D(y) + |\mathrm{src}_d| + O(1) = K_D(y) + c_D$$

C'est le **théorème d'invariance** : changer de décompresseur ne change la complexité de Kolmogoroff qu'à une constante additive près, constante qui ne dépend que de $D$.

## Section 2 — Estimation par le décompresseur de Huffman

### Q9
#### Solution
`t : int -> int` (avec `t e = 10^e`), puis `n = t 10 : int`, et l'expression complète vaut `t n` :

$$\boxed{\text{le type de } x_0 \text{ est } \texttt{int}}$$

### Q10
#### Solution

$$t\,10 = 10^{10} \quad \text{donc} \quad eval\,x_0 = t\,(t\,10) = 10^{10^{10}}$$

### Q11
#### Solution
Ce qui rend $x_0$ impénétrable : identificateurs d'une seule lettre (`t`, `e`, `n`), absence totale d'espaces, d'indentation et de commentaires, réutilisation/masquage de la variable `n` (le `let n = e-1` interne masque le `n` externe), `if-then-else` tassé sur une ligne, et valeur finale cachée dans la dernière expression `t n` après le `in`.

### Q12
#### Solution

```ocaml
let count (x : string) : (char, int) Hashtbl.t =
  let d = Hashtbl.create 256 in
  String.iter (fun c ->
    let n = match Hashtbl.find_opt d c with Some n -> n | None -> 0 in
    Hashtbl.replace d c (n + 1)
  ) x;
  d
```

### Q13
#### Solution
Fréquences triées : `c f h r s - *` : 1 ; `0` : 3 ; `i l 1 =` : 4 ; `n t` : 8 ; `e` : 10 ; ` ` (espace) : 19 (total 71, conforme à $|x_0| = 71$). Fusions successives de Huffman (deux plus petites fréquences) : 1+1, 1+1, 1+1, 1+2, 2+2, 3+3, 4+4, 4+4, 4+6, 8+8, 8+8, 10+10, 16+16, 19+20, 32+39. Un arbre de Huffman associé (chaque nœud interne est la somme de ses deux fils ; on place les feuilles de gauche à droite) :

```text
racine (71)
├── 32
│   ├── 16
│   │   ├── 8
│   │   │   ├── 4
│   │   │   │   ├── 2  → h(1), r(1)
│   │   │   │   └── 2  → s(1), -(1)
│   │   │   └── i(4)
│   │   └── 8
│   │       ├── l(4)
│   │       └── 1(4)
│   └── 16  → n(8), t(8)
└── 39
    ├── ' ' (19)
    └── 20
        ├── 10
        │   ├── =(4)
        │   └── 6
        │       ├── 3
        │       │   ├── *(1)
        │       │   └── 2  → c(1), f(1)
        │       └── 0(3)
        └── e(10)
```

### Q14
#### Solution
La longueur du codage de Huffman vaut la somme des poids de tous les nœuds internes (équivalent à $\sum_\sigma |x_0|_\sigma \times \text{profondeur}(\sigma)$) :

$$|z_0| = 2+2+2+3+4+6+8+8+10+16+16+20+32+39+71 = 239$$

Le décompresseur $H$ transforme $z_0$ en $x_0$ et renvoie la chaîne « `string_of_int (x0)` » ; donc `eval (h z0) = string_of_int (eval x0) = string_of_int (10^(10^10)) = y0`, d'où :

$$\boxed{K_H(y_0) \le |z_0| = 239 \text{ bits}}$$

## Section 3 — Interlude : la fonction new_string

### Q15
#### Solution
- `new_string1` : `seed1` est déclarée dans le `let` englobant ; sa portée couvre toute la définition de la fonction, et la fermeture `fun () -> inc seed1` la capture : la cellule est créée **une seule fois** et partagée par tous les appels → chaînes toutes distinctes (« a# », « aa# », « aaa# », …). **Conforme.**
- `new_string2` : `seed2` est déclarée **dans le corps de la fonction** ; sa portée est un seul appel : la cellule est recréée à chaque appel, qui retourne donc toujours « a# ». **Non conforme.**
- `new_string3` : `seed3` est déclarée au **niveau supérieur** : portée globale ; `new_string3` incrémente la cellule globale à chaque appel → chaînes distinctes. **Conforme.**

### Q16
#### Solution
C'est **new_string2** qui viole la spécification. Test discriminant :

```ocaml
let a = new_string2 () and b = new_string2 () in a <> b   (* vaut false : le test échoue *)
```

alors que pour `new_string1` et `new_string3`, deux appels successifs renvoient des chaînes distinctes (`a <> b` vaut `true`).

### Q17
#### Solution
C'est **new_string3** qui est plus propice aux erreurs : l'état (`seed3`) est une cellule **globale**, visible de tout le programme — n'importe quel autre code peut la modifier (`inc seed3`, `seed3 := ...`), ce qui fait perdre la garantie d'unicité sans aucun contrôle ; l'état n'est pas encapsulé (et la fonction n'est pas sûre en cas d'accès concurrents). Avec `new_string1`, l'état est privé, enfermé dans la closure.

## Section 4 — Estimation par le décompresseur de De Bruijn

### Q18
#### Solution
Les mots dérivables de $V$ sont exactement les mots sur $\{a, b\}$ suivis de `#` :

$$\boxed{L(G_0) = (a \mid b)^* \#}$$

### Q19
#### Solution
Automate de Glushkov de $(a \mid b)^* \#$ : positions $1 = a$, $2 = b$, $3 = \#$ ; état initial 0, unique état final 3 ; $\mathrm{First} = \{1,2,3\}$, $\mathrm{Last} = \{3\}$, $\mathrm{Follow}(1) = \mathrm{Follow}(2) = \{1,2,3\}$, $\mathrm{Follow}(3) = \varnothing$. Transitions :

| depuis | `a` | `b` | `#` |
|---|---|---|---|
| 0 (initial) | 1 | 2 | 3 (final) |
| 1 | 1 | 2 | 3 |
| 2 | 1 | 2 | 3 |

### Q20
#### Solution

```ocaml
let rec parseV (w : char list) : string * char list =
  match w with
  | 'a' :: r -> let (v, s) = parseV r in ("a" ^ v, s)
  | 'b' :: r -> let (v, s) = parseV r in ("b" ^ v, s)
  | '#' :: r -> ("#", r)
  | _ -> raise SyntaxError
```

### Q21
#### Solution
Pour $w \in L(G_1)$, posons $f(w) = \#( - \#)$. Par induction structurelle : $f(\_) = 0$ et $f((w_1 w_2)) = f(w_1) + f(w_2) = 0$. De plus, tout préfixe strict $p$ de $w$ vérifie $f(p) > 0$ : les préfixes stricts de $(w_1 w_2)$ sont « ( », « ( »$p_1$ avec $p_1$ préfixe de $w_1$, « $(w_1$ », et « $(w_1 p_2$ » avec $p_2$ préfixe strict de $w_2$, tous de balance $\ge 1$ par hypothèse de récurrence. Si $w$ était préfixe strict d'un $w' \in L(G_1)$, on aurait $f(w) > 0$, contredisant $f(w) = 0$. Donc $L(G_1)$ est **sans préfixe**.

### Q22
#### Solution
Soit $w \in L(G_1)$, $w \neq \_$. Alors $w$ commence par « ( » (sinon, par sans-préfixe, $w = \_$). Le découpage $w = (w_1 w_2)$ est unique : $w_1$ est l'unique segment après la parenthèse ouvrante dont la balance retombe à 0 pour la première fois (il existe, à la fin de $w$, et la première retombée est unique). Par récurrence structurelle, $w_1$ et $w_2$ ont chacun un unique arbre d'analyse, et la seule règle applicable est $T \to (T\,T)$. La grammaire $G_1$ **n'est pas ambiguë**.

### Q23
#### Solution
Soit $w \in L(G_2)$. Si $w$ commence par « ( », seule la règle $T \to (T\,T)$ convient, et le découpage est unique (même argument de balance que Q21–Q22, avec `var` à la place de `_`). Si $w$ commence par `var` : ou bien $w = var$ (règle $T \to var$, seule possible car $T \to var \to T$ exige « -> » après le `var`), ou bien $w = var \to u$ avec $u \in L(G_2)$ (règle $T \to var \to T$, seule possible) ; le suffixe $u$ est alors déterminé et possède, par récurrence sur la longueur, un unique arbre d'analyse. La grammaire $G_2$ **n'est pas ambiguë**.

### Q24
#### Solution

```ocaml
let rec parseT (w : char list) : ada * char list =
  match w with
  | '(' :: r ->
      let (t1, r1) = parseT r in
      let (t2, r2) = parseT r1 in
      (match r2 with
       | ')' :: r3 -> (A (t1, t2), r3)
       | _ -> raise SyntaxError)
  | ('a' | 'b' | '#') :: _ ->
      let (v, r) = parseV w in
      (match r with
       | '-' :: '>' :: r2 ->
           (try
              let (t, r3) = parseT r2 in
              (F (v, t), r3)
            with SyntaxError -> (V v, r))
       | _ -> (V v, r))
  | _ -> raise SyntaxError
```

### Q25
#### Solution

```ocaml
let parse (w : string) : ada =
  let (a, s) = parseT (charlist_of_string w) in
  if s = [] then a else raise SyntaxError
```

### Q26
#### Solution
**Non.** On a $\lceil n \rceil = $ « b#->a#-> » suivi de $(« (b# ») ^n \, « a# » \, ( « ) » )^n$. Si un automate fini à $p$ états reconnaissait $\{\lceil n \rceil\}$, le lemme de pompage appliqué à $\lceil p \rceil$ (le segment pompé, situé dans les $p$ premiers caractères, est contenu dans le bloc $(« (b# »)^n$) modifierait le nombre de « (b# » sans modifier le nombre de « ) », produisant un mot hors du langage. Le langage n'est pas rationnel : **aucun automate fini ne le reconnaît**.

### Q27
#### Solution

```ocaml
let int_of_ada (a : ada) : int =
  match a with
  | F (v2, F (v1, body)) when v1 <> v2 ->
      let rec aux b n =
        match b with
        | V v -> if v = v1 then n else raise SyntaxError
        | A (V v2', r) when v2' = v2 -> aux r (n + 1)
        | _ -> raise SyntaxError
      in
      aux body 0
  | _ -> raise SyntaxError
```

### Q28
#### Solution
Un **arbre binaire de recherche** (de préférence équilibré : AVL, arbre rouge-noir) — c'est la réalisation usuelle du type abstrait « ensemble ordonné », par exemple le module `Set` d'OCaml.

### Q29
#### Solution
Traduction directe des trois règles d'inférence :

```ocaml
let rec free_vars (a : ada) : StringSet.t =
  match a with
  | V v -> StringSet.singleton v
  | A (a1, a2) -> StringSet.union (free_vars a1) (free_vars a2)
  | F (v, a1) -> StringSet.remove v (free_vars a1)
```

### Q30
#### Solution
Dans $\lceil n \rceil = b\# \to a\# \to (b\# (b\# \dots (b\#\, a\#) \dots))$, la feuille $a\#$ a pour lieur le $F$ le plus proche, avec **aucun** $F$ d'une autre variable entre les deux → indice 1. Chaque feuille $b\#$ a exactement **un** $F$ d'une autre variable (le $F$ de $a\#$) entre elle et son lieur → indice 2. Le terme de De Bruijn est donc (n occurrences de `Vdb 2`) :

```text
Fdb
└── Fdb
    └── Adb
        ├── Vdb 2
        └── Adb
            ├── Vdb 2
            └── Adb
                ├── Vdb 2
                └── ...
                    └── Adb
                        ├── Vdb 2
                        └── Vdb 1
```

### Q31
#### Solution
On propage la liste des variables liées (la plus interne en tête) ; chaque `Fdb` introduit une variable fraîche engendrée par `new_string` :

```ocaml
let ada_of_tdb (t : tdb) : ada =
  let rec aux (env : string list) (t : tdb) : ada =
    match t with
    | Vdb u ->
        (try V (List.nth env (u - 1))
         with Failure _ -> raise SyntaxError)
    | Adb (t1, t2) -> A (aux env t1, aux env t2)
    | Fdb t1 ->
        let v = new_string () in
        F (v, aux (v :: env) t1)
  in
  aux [] t
```

### Q32
#### Solution
Posons $X_n$ le sous-terme `Adb (Vdb 2, Adb (Vdb 2, ..., Adb (Vdb 2, Vdb 1)))` avec $n$ feuilles `Vdb 2`. Les tailles vérifient $|\overline{Vdb\ u}| = u+1$, $|\overline{Adb(t_1,t_2)}| = 2 + |\overline{t_1}| + |\overline{t_2}|$, $|\overline{Fdb\ t}| = 2 + |\overline{t}|$. Donc $|X_1| = 2 + 3 + 2 = 7$ et $|X_n| = |X_{n-1}| + 5$ :

$$|X_n| = 5n + 2$$

Le terme de $\lceil n \rceil$ est `Fdb (Fdb (X_n))`, d'où :

$$\boxed{|\overline{t}| = 2 + 2 + (5n + 2) = 5n + 6}$$

### Q33
#### Solution
Le codage est décodable de façon unique : à chaque nœud, le premier bit vaut 1 → forme `Vdb u` avec $u$ = nombre de 1 consécutifs avant le premier 0 ; sinon le deuxième bit vaut 1 → `Adb`, ou 0 → `Fdb`. Les trois préfixes possibles sont disjoints, donc la racine de $t$ est déterminée de façon unique par $\overline{t}$ ; on conclut par récurrence structurelle sur les sous-termes (les restes étant des chaînes identiques). Si $\overline{t} = \overline{t'}$ avec $t \ne t'$, les racines diffèrent, donc les préfixes diffèrent : contradiction. **L'encodage est injectif.**

### Q34
#### Solution

```ocaml
let decode (z : string) : tdb =
  let rec aux (w : char list) : tdb * char list =
    match w with
    | '1' :: r ->
        let rec ones r u =
          match r with
          | '1' :: r2 -> ones r2 (u + 1)
          | '0' :: r2 -> (u, r2)
          | _ -> raise SyntaxError
        in
        let (u, r') = ones r 1 in
        (Vdb u, r')
    | '0' :: '1' :: r ->
        let (t1, r1) = aux r in
        let (t2, r2) = aux r1 in
        (Adb (t1, t2), r2)
    | '0' :: '0' :: r ->
        let (t1, r1) = aux r in
        (Fdb t1, r1)
    | _ -> raise SyntaxError
  in
  let (t, r) = aux (charlist_of_string z) in
  if r = [] then t else raise SyntaxError
```

### Q35
#### Solution

```ocaml
let rec substitute v by_a in_b =
  match in_b with
  | V v1 -> if v = v1 then by_a else in_b
  | A (b1, b2) -> A (substitute v by_a b1, substitute v by_a b2)
  | F (v1, b1) ->
      if v = v1 then in_b
      else if StringSet.mem v1 (free_vars by_a) then begin
        let v1' = new_string () in
        let b1' = substitute v1 (V v1') b1 in
        F (v1', substitute v by_a b1')
      end
      else F (v1, substitute v by_a b1)
```

### Q36
#### Solution

```ocaml
let rec reduce_one_step (a : ada) : ada =
  match a with
  | V _ -> raise NoReduction
  | F (v, a1) -> F (v, reduce_one_step a1)
  | A (a1, a2) ->
      (match a1 with
       | V _ -> A (a1, reduce_one_step a2)
       | F (v, a11) -> substitute v a2 a11
       | A _ -> A (reduce_one_step a1, a2))
```

(la non-définition d'une réduction interne propage `NoReduction`, ce qui correspond au cas « non défini » de $\triangleright$).

### Q37
#### Solution

```ocaml
let rec interpret (a : ada) : ada =
  try interpret (reduce_one_step a)
  with NoReduction -> a
```

### Q38
#### Solution
D'après le résultat admis dans l'énoncé, $\pi = (a\# \to ((a\#\,a\#)\,a\#)\,\lceil n \rceil)$ s'interprète (`interpret (parse pi)`) en une incarnation de $n^{n^n}$. Avec **$n = 10$**, on obtient une incarnation de $10^{10^{10}}$, dont la chaîne décimale est $y_0$. Soit $z_0$ le codage binaire du terme de De Bruijn de $\pi_{10} = (a\# \to ((a\#\,a\#)\,a\#)\,\lceil 10 \rceil)$ : sa structure est `Adb (Fdb B, T)` avec $B = Adb(Adb(Vdb 1, Vdb 1), Vdb 1)$ (taille 10) et $T$ = terme de $\lceil 10 \rceil$ (taille $5 \times 10 + 6 = 56$), donc :

$$|z_0| = 2 + (2 + 10) + 56 = 70$$

Alors `decompB z0` vaut « `string_of_int (int_of_ada (interpret (ada_of_tdb (decode z0))))` », et `eval (decompB z0) = string_of_int (10^(10^10)) = y0` :

$$\boxed{K_B(y_0) \le |z_0| = 70 \text{ bits}}$$

## Bilan

- **Section 1** : $K(y_0) \le 10^{10} + 1$ (description triviale $x_0 = y_0$), puis $K(y_0) \approx 10^2$ par diviser-pour-régner (`exp10`) ; $K$ n'est pas calculable (argument $m \le K(\varphi(\psi(m))) = O(\log m)$) ; invariance $K(y) \le K_D(y) + c_D$ ; un programme qui traduit un code source d'un langage vers un autre est un **compilateur**.
- **Section 2** : type de $x_0$ = `int`, valeur $10^{10^{10}}$ ; `count` par `Hashtbl` ; arbre de Huffman, $|z_0| = 239$ = somme des poids des nœuds internes ; $K_H(y_0) \le 239$.
- **Section 3** : portée de `seed1` (closure, conforme), `seed2` (par appel, non conforme), `seed3` (globale, conforme mais dangereuse) ; test discriminant `a <> b`.
- **Section 4** : $L(G_0) = (a \mid b)^* \#$ et son automate de Glushkov ; $G_1$ sans préfixe et non ambiguë (balance $\#( - \#)$), $G_2$ non ambiguë ; `parseV`, `parseT`, `parse` ; $\{\lceil n \rceil\}$ non rationnel (lemme de pompage) ; `int_of_ada` ; `free_vars` ; terme de De Bruijn de $\lceil n \rceil$ (`Fdb (Fdb (... Vdb 2 ... Vdb 1))`), codage de longueur $5n+6$, injectif ; `decode` ; substitution sans capture (renommage par `new_string`) ; `reduce_one_step`, `interpret` ; $K_B(y_0) \le 70$ avec $n = 10$.
- **Méthodes à retenir** : diviser pour régner sur les exposants ; invariance de la complexité de Kolmogoroff ; somme des poids des nœuds internes pour la longueur d'un codage de Huffman ; balance $\#( - \#)$ pour les langages de parenthèses ; lemme de pompage ; indices de De Bruijn (1 = lieur le plus proche) et codage binaire `1…10` / `01` / `00` ; bêta-réduction avec substitution sans capture.
- **Limites** : les questions de dessin (Q13, Q19, Q30) sont traitées par description textuelle, aucun schéma SVG n'étant produit dans ce lot ; le résultat admis de Q38 (exposant partiellement perdu dans l'extraction texte) est interprété comme $n^{n^n}$, cohérent avec la borne 70.
