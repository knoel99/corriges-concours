# Mines-Ponts MPI — Informatique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Seconde épreuve d'informatique du concours Mines-Télécom 2023, réservée à la filière MPI (École des Ponts ParisTech, ISAE-SUPAERO, ENSTA Paris, Télécom Paris, Mines Paris, Mines Saint-Étienne, Mines Nancy, IMT Atlantique, ENSAE Paris, Chimie ParisTech - PSL). Durée 4 h ; calculatrice et tout dispositif électronique interdits. L'énoncé (12 pages) comporte un problème unique de **38 questions** en quatre sections, déclarées traitables séparément à condition d'avoir lu la section 1. Le codage se fait en **OCaml exclusivement**, en reprenant les en-têtes fournis.

**Découpage et notions mobilisées** :

- **Section 1 — Complexité de Kolmogoroff (Q1–Q8)** : définition de $K(y)$ via une machine universelle OCaml `eval : string -> string` (si `x` est le code d'une expression OCaml de type `string`, `eval x` renvoie sa valeur ; sinon `eval x` ne termine pas) ; majorations de $K(y_0)$ pour $y_0$ = « 1 » suivi de $10^{10}$ zéros, c'est-à-dire l'entier $10^{10^{10}}$ en décimal ; bijection $\mathbb{N} \to \Sigma^*$ ; non-calculabilité de $K$ (argument diagonal) ; décompresseurs et théorème d'invariance.
- **Section 2 — Huffman (Q9–Q14)** : inférence de type et évaluation d'un code OCaml obscurci, comptage des caractères par dictionnaire (`Hashtbl`), arbre de Huffman, longueur du codage (239 bits).
- **Section 3 — Interlude (Q15–Q17)** : portée (lexicale) des variables, cellules mutables `ref`, closures et encapsulation, à travers trois propositions de `new_string : unit -> string`.
- **Section 4 — De Bruijn (Q18–Q38)** : grammaires formelles ($G_0$, $G_1$, $G_2$, $G$), expression régulière, automate de Glushkov, langages sans préfixe et grammaires non ambiguës, analyse syntaxique descendante en OCaml (`parseV`, `parseT`, `parse`), entiers de Church $\lceil n \rceil$, variables libres, termes de De Bruijn et codage binaire injectif, substitution sans capture, réduction en un pas, interpréteur, et décompresseur $B$ ($K_B(y_0) \le 70$).

**Difficulté et gestion du temps** : 4 h pour 38 questions, soit environ 6 minutes par question en moyenne. Les questions courtes et sûres (Q1, Q7, Q9, Q10, Q11, Q18, Q28, Q29) rapportent vite ; les questions de programmation (Q12, Q20, Q24, Q25, Q27, Q31, Q34, Q35, Q36, Q37) demandent du soin mais pas de justification de correction. Les preuves (Q6, Q8, Q21, Q22, Q23, Q26, Q33) demandent un argument structuré court. **Questions abordables à ne pas manquer** : Q1–Q3, Q7, Q9–Q14, Q15–Q17, Q18–Q20, Q28–Q29, Q38 (la longueur 70 se retrouve par la formule de Q32).

**Limite de la source** : extraction texte du PDF ; le résultat admis de Q38 (interprétation de $\pi$) a un exposant partiellement perdu (« $n^{n^n}$ » retenu, cohérent avec la borne 70) ; les questions de dessin (Q13, Q19, Q30) sont décrites en texte structuré, aucun schéma n'étant lisible.

## Section 1 — Complexité de Kolmogoroff

Cette section définit la complexité de Kolmogoroff $K(y)$ comme la longueur de la plus courte chaîne $x$ telle que `eval x` termine et renvoie $y$, et enchaîne majorations concrètes de $K(y_0)$, preuve de non-calculabilité et invariance par changement de décompresseur. **Rappel de cours** : une description de $y$ est un programme (chaîne de caractères) qui « imprime » $y$ ; il y a au plus $256^k$ programmes de longueur $\le k$, donc au plus $\sum_{i<m} 256^i$ chaînes de complexité $< m$ : il existe des chaînes de complexité arbitrairement grande. $K(y) \le |y| + O(1)$ (programme « imprimer la chaîne littérale »).

### Q1
> [!INDICATION]
> $K(y)$ est la longueur de la **plus courte** description de $y$ ; or $x_0 = y_0$ est une description de $y_0$.

#### Solution
La chaîne $x_0 = y_0$ décrit $y_0$ (par hypothèse de l'énoncé, `eval x0` termine et renvoie $y_0$), donc :

$$K(y_0) \le |x_0| = 1 + 10^{10}$$

### Q2
> [!INDICATION]
> Avec $n' = \lfloor n/2 \rfloor$, écrire $10^n$ à l'aide de $(10^{n'})^2$ et d'un facteur 10 éventuel (parité de $n$).

> [!INDICATION]
> `exp10 n` calcule $10^n$ par récurrence sur `exp10 (n/2)` (diviser pour régner) ; conclure par `string_of_int (exp10 (exp10 10))`. La longueur du code obtenu est une constante, de l'ordre de $10^2$.

#### Solution
On a $n - 2n' \in \{0, 1\}$, donc :

$$10^n = 10^{\,n-2n'} \times \left(10^{n'}\right)^2$$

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

> [!METHODE]
> Pour majorer $K(y)$, exhiber **une** description courte de $y$ : un programme récursif compact qui calcule $y$ vaut mieux que le littéral de $y$.

### Q3
> [!INDICATION]
> Penser taille mémoire : combien de chiffres a $10^{10^{10}}$ ? Les entiers OCaml sont sur 63 bits — que vaut $2^{62}$ devant $10^{10^{10}}$ ?

#### Solution
Sur une machine réelle : (i) les entiers OCaml sont codés sur 63 bits, et $10^{10^{10}}$ dépasse de loin $2^{62}$ → débordement immédiat ; (ii) même avec des entiers de taille arbitraire, $10^{10^{10}}$ comporte $10^{10}+1$ chiffres, soit environ $3{,}3 \times 10^{10}$ bits $\approx 4{,}1$ Go, et `string_of_int` produirait en outre une chaîne de $10^{10}$ caractères ($\approx 10$ Go) ; (iii) le temps de calcul (une trentaine d'élévations au carré de nombres de plus en plus grands) serait prohibitif. C'est la machine idéale de l'énoncé (mémoire infinie, types natifs de taille quelconque) qui rend le calcul possible en théorie.

### Q4
> [!INDICATION]
> Il faut une bijection, donc atteindre **toutes** les chaînes, y compris celles qui commencent par le caractère de code 0. Penser numération en base 256 « bijective » (chiffres 1..256), et traiter à part la chaîne vide.

#### Solution
Bijection $\varphi : \mathbb{N} \to \Sigma^*$ : $\varphi(0) = $ « » (chaîne vide) ; pour $n \ge 1$, on écrit $n$ en base 256 en **numération bijective** (chiffres $1..256$, sans chiffre 0) et on remplace le chiffre $k$ par `Char.chr (k-1)` :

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

Toute chaîne non vide correspond à exactement un entier $n \ge 1$, et 0 à la chaîne vide : $\varphi$ est bijective.

> [!PIEGE]
> L'écriture usuelle en base 256 (chiffres 0..255) n'est **pas** surjective sur $\Sigma^*$ à cause des « zéros de tête » : c'est pourquoi on utilise la numération bijective.

### Q5
> [!INDICATION]
> Parcourir les entiers $n = 0, 1, 2, \dots$ et s'arrêter au premier tel que `kolmogoroff (phi n) >= m` ; utiliser une cellule `ref` et une boucle `while`.

#### Solution

```ocaml
let rec psi (m : int) : int =
  let n = ref 0 in
  while kolmogoroff (phi !n) < m do incr n done;
  !n
```

### Q6
> [!INDICATION]
> Le minimum garantit $K(\varphi(\psi(m))) \ge m$. Dans l'autre sens : $\varphi(\psi(m))$ est **calculée par un programme fixe à partir de $m$ seul** (le `psi` de Q5), donc sa complexité est $\le K(m) + c$, et $K(m) = O(\log m)$ (écriture binaire de $m$).

#### Solution
Par définition de $\psi(m)$ comme minimum, on a $K(\varphi(\psi(m))) \ge m$.

Réciproquement, l'application $m \mapsto \varphi(\psi(m))$ est calculée par le programme fixe `psi` de la question 5 à partir de $m$ seul : il existe donc un programme enveloppe $W$ de longueur constante tel que `eval (W ^ lit(m)) = phi (psi m)`, d'où :

$$K(\varphi(\psi(m))) \le K(m) + c \le \lceil \log_2 m \rceil + c' = O(\log m)$$

Pour $m$ assez grand, l'encadrement $m \le K(\varphi(\psi(m))) \le c \log m$ est absurde. **Conclusion : la fonction `kolmogoroff` ne peut pas exister — $K$ n'est pas calculable** (indécidable, au même titre que le problème de l'arrêt).

> [!METHODE]
> C'est l'**argument diagonal** classique : si $K$ était calculable, on construirait une chaîne de complexité à la fois $\ge m$ et $O(\log m)$, contradiction pour $m$ grand.

### Q7
> [!INDICATION]
> Comment appelle-t-on un programme qui traduit un code source d'un langage de programmation vers un autre langage ?

#### Solution
Un **compilateur** (compiler).

### Q8
> [!INDICATION]
> Soit $z$ une description de $y$ pour $D$ de longueur minimale. Construire une description **universelle** de $y$ en embarquant le code de `d` dans un programme enveloppe fixe, appliqué à $z$. La différence des longueurs ne dépend que de $D$.

#### Solution
Soit $z$ une description de $y$ par rapport à $D$ de longueur minimale $|z| = K_D(y)$, et soit $\mathrm{src}_d$ le code source de `d`. La chaîne $x$ formée du code enveloppe « `(fun z -> eval (d z))` », suivi du littéral de $\mathrm{src}_d$ et du littéral de $z$, est un code OCaml valide et `eval x = eval (d z) = y` : c'est une description de $y$ au sens universel. Donc :

$$K(y) \le |x| = K_D(y) + |\mathrm{src}_d| + O(1) = K_D(y) + c_D$$

C'est le **théorème d'invariance** : changer de décompresseur ne change la complexité de Kolmogoroff qu'à une constante additive près, constante qui ne dépend que de $D$.

> [!METHODE]
> Invariance de Kolmogoroff : deux « machines universelles » (ou deux décompresseurs) ne diffèrent que d'une constante additive — toujours exhiber le programme de simulation de l'une par l'autre.

## Section 2 — Estimation par le décompresseur de Huffman

Cette section exploite un code OCaml volontairement obscurci qui calcule $10^{10^{10}}$, puis compresse ce code par Huffman : la chaîne compressée, lue par un décompresseur fixe $H$, décrit $y_0$ en 239 bits. **Rappel de cours** : l'algorithme de Huffman construit un arbre binaire optimal en fusionnant itérativement les deux nœuds de plus petites fréquences ; la longueur du codage vaut la somme des poids des nœuds internes, aussi égale à $\sum_\sigma f_\sigma \times \text{profondeur}(\sigma)$.

### Q9
> [!INDICATION]
> Typer `t` (récurrence : `t 0 = 1`, `t e = 10 * t (e-1)`), puis `n = t 10`, puis l'expression finale `t n`.

#### Solution
`t : int -> int` (avec `t e = 10^e`), puis `n = t 10 : int`, et l'expression complète vaut `t n` :

$$\boxed{\text{le type de } x_0 \text{ est } \texttt{int}}$$

### Q10
> [!INDICATION]
> `t e` vaut $10^e$ : calculer d'abord `t 10`, puis appliquer `t` au résultat.

#### Solution

$$t\,10 = 10^{10} \quad \text{donc} \quad eval\,x_0 = t\,(t\,10) = 10^{10^{10}}$$

### Q11
> [!INDICATION]
> Lister ce qui empêche un humain de lire vite ce code : noms de variables, espaces, commentaires, réutilisation de noms, structure.

#### Solution
Ce qui rend $x_0$ impénétrable : identificateurs d'une seule lettre (`t`, `e`, `n`), absence totale d'espaces, d'indentation et de commentaires, réutilisation/masquage de la variable `n` (le `let n = e-1` interne masque le `n` externe), `if-then-else` tassé sur une ligne, et valeur finale cachée dans la dernière expression `t n` après le `in`.

### Q12
> [!INDICATION]
> Parcourir la chaîne avec `String.iter` ; pour chaque caractère, lire l'effectif courant avec `Hashtbl.find_opt` et le remettre à jour.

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
> [!INDICATION]
> Trier les fréquences, puis fusionner itérativement les **deux plus petites** (file d'attente) jusqu'à la racine ; chaque nœud interne porte la somme des fréquences de ses fils.

#### Solution
Fréquences triées : `c f h r s - *` : 1 ; `0` : 3 ; `i l 1 =` : 4 ; `n t` : 8 ; `e` : 10 ; ` ` (espace) : 19 (total 71, conforme à $|x_0| = 71$). Fusions successives : 1+1, 1+1, 1+1, 1+2, 2+2, 3+3, 4+4, 4+4, 4+6, 8+8, 8+8, 10+10, 16+16, 19+20, 32+39. Un arbre de Huffman associé :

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

> [!PIEGE]
> En cas d'égalité de fréquences, plusieurs arbres de Huffman sont possibles ; tous ont la **même longueur totale de codage** (même somme des poids internes).

### Q14
> [!INDICATION]
> Longueur du codage = somme des poids des nœuds internes (ou $\sum f_\sigma \times$ profondeur). Ensuite : $H$ renvoie « `string_of_int (x)` », donc `eval (h z0) = string_of_int (eval x0)`.

#### Solution
La longueur du codage de Huffman vaut la somme des poids de tous les nœuds internes :

$$|z_0| = 2+2+2+3+4+6+8+8+10+16+16+20+32+39+71 = 239$$

Le décompresseur $H$ transforme $z_0$ en $x_0$ et renvoie la chaîne « `string_of_int (x0)` » ; donc `eval (h z0) = string_of_int (eval x0) = string_of_int (10^(10^10)) = y0`, d'où :

$$\boxed{K_H(y_0) \le |z_0| = 239 \text{ bits}}$$

## Section 3 — Interlude : la fonction new_string

Cette section confronte trois portées possibles d'une cellule `ref` dans la définition d'une fonction `unit -> string` qui doit produire une chaîne **inédite à chaque appel**. **Rappel de cours** : la portée (lexicale) d'une variable est la portion de code où elle est visible ; une `let ... in fun () -> ...` crée la cellule **une fois** à l'évaluation du `let`, et la closure la capture (état persistant) ; une cellule déclarée dans le corps de la fonction est recréée à **chaque appel** ; une cellule de niveau supérieur est **globale**.

### Q15
> [!INDICATION]
> Pour chaque proposition, repérer **où** est déclaré le `ref` (dans le `let` englobant, dans le corps de la fonction, au niveau supérieur) et **combien de fois** la cellule est créée.

#### Solution
- `new_string1` : `seed1` est déclarée dans le `let` englobant ; sa portée couvre toute la définition de la fonction, et la closure `fun () -> inc seed1` la capture : la cellule est créée **une seule fois** et partagée par tous les appels → chaînes toutes distinctes (« a# », « aa# », « aaa# », …). **Conforme.**
- `new_string2` : `seed2` est déclarée **dans le corps de la fonction** ; sa portée est un seul appel : la cellule est recréée à chaque appel, qui retourne donc toujours « a# ». **Non conforme.**
- `new_string3` : `seed3` est déclarée au **niveau supérieur** : portée globale ; `new_string3` incrémente la cellule globale à chaque appel → chaînes distinctes. **Conforme.**

### Q16
> [!INDICATION]
> Tester deux appels successifs : la spécification exige que les deux chaînes soient distinctes.

#### Solution
C'est **new_string2** qui viole la spécification. Test discriminant :

```ocaml
let a = new_string2 () and b = new_string2 () in a <> b   (* vaut false : le test échoue *)
```

alors que pour `new_string1` et `new_string3`, deux appels successifs renvoient des chaînes distinctes (`a <> b` vaut `true`).

### Q17
> [!INDICATION]
> Parmi les deux fonctions conformes, laquelle expose son état au reste du programme ?

#### Solution
C'est **new_string3** qui est plus propice aux erreurs : l'état (`seed3`) est une cellule **globale**, visible de tout le programme — n'importe quel autre code peut la modifier (`inc seed3`, `seed3 := ...`), ce qui fait perdre la garantie d'unicité sans aucun contrôle ; l'état n'est pas encapsulé (et la fonction n'est pas sûre en cas d'accès concurrents). Avec `new_string1`, l'état est privé, enfermé dans la closure.

> [!METHODE]
> Pour un état persistant local à une fonction, préférer `let f = let c = ref ... in fun () -> ...` : la closure encapsule la cellule.

## Section 4 — Estimation par le décompresseur de De Bruijn

Cette section construit un modèle de calcul épuré : un langage de lambda-calcul sans noms de variables (indices de De Bruijn), avec analyse syntaxique, codage binaire, substitution sans capture et réduction. **Rappel de cours** : une grammaire est un quadruplet $(N, \Gamma, S, \Pi)$ ; une dérivation $\Rightarrow^*$ relie $S$ aux mots de $L(G)$. L'automate de Glushkov d'une expression régulière a pour états les positions des symboles, avec $\mathrm{First}$, $\mathrm{Last}$ et $\mathrm{Follow}$. Un langage est **sans préfixe** si aucun mot du langage n'est préfixe strict d'un autre. L'indice de De Bruijn d'une variable vaut 1 + le nombre de lieurs (`F`) de variables **différentes** entre la feuille et son propre lieur.

### Q18
> [!INDICATION]
> Quels mots dérivent de $V$ avec les règles $V \to aV \mid bV \mid \#$ ?

#### Solution
Les mots sur $\{a, b\}$ suivis de `#` :

$$\boxed{L(G_0) = (a \mid b)^* \#}$$

### Q19
> [!INDICATION]
> Positions : 1 = `a`, 2 = `b`, 3 = `#`. Calculer First, Last et Follow de $(a \mid b)^* \#$, puis les transitions de l'automate de Glushkov (état initial 0, états finales = Last).

#### Solution
$\mathrm{First} = \{1,2,3\}$, $\mathrm{Last} = \{3\}$, $\mathrm{Follow}(1) = \mathrm{Follow}(2) = \{1,2,3\}$, $\mathrm{Follow}(3) = \varnothing$. Automate de Glushkov (0 initial, 3 final) :

| depuis | `a` | `b` | `#` |
|---|---|---|---|
| 0 (initial) | 1 | 2 | 3 (final) |
| 1 | 1 | 2 | 3 |
| 2 | 1 | 2 | 3 |

### Q20
> [!INDICATION]
> Consommer les `a` et `b` récursivement jusqu'au `#` ; le préfixe reconnu est la variable (avec son `#`), le reste est le suffixe. Lever `SyntaxError` si la pré-condition n'est pas satisfaite.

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
> [!INDICATION]
> Poser $f(w) = \#( - \#)$ et montrer par induction structurelle que tout $w \in L(G_1)$ vérifie $f(w) = 0$ et que tout préfixe strict de $w$ a $f > 0$. Conclure : un préfixe strict d'un mot du langage aurait $f > 0$, impossible pour un mot du langage.

#### Solution
Par induction structurelle : $f(\_) = 0$ et $f((w_1 w_2)) = f(w_1) + f(w_2) = 0$. De plus, tout préfixe strict $p$ de $w$ vérifie $f(p) > 0$ : les préfixes stricts de $(w_1 w_2)$ sont « ( », « ( »$p_1$ avec $p_1$ préfixe de $w_1$, « $(w_1$ », et « $(w_1 p_2$ » avec $p_2$ préfixe strict de $w_2$, tous de balance $\ge 1$ par hypothèse de récurrence. Si $w$ était préfixe strict d'un $w' \in L(G_1)$, on aurait $f(w) > 0$, contredisant $f(w) = 0$. Donc $L(G_1)$ est **sans préfixe**.

> [!METHODE]
> Pour les langages de parenthèses, la **balance** $\#( - \#)$ est l'outil standard : mot du langage = balance nulle et préfixes de balance $\ge 0$ (ici $> 0$ pour les préfixes stricts).

### Q22
> [!INDICATION]
> Un mot non vide de $L(G_1)$ commence forcément par « ( ». Le découpage $(w_1 w_2)$ est unique : $w_1$ est le segment après « ( » dont la balance retombe à 0 pour la première fois. Conclure par récurrence structurelle.

#### Solution
Soit $w \in L(G_1)$, $w \neq \_$ : $w$ commence par « ( » (sinon, par sans-préfixe, $w = \_$). Le découpage $w = (w_1 w_2)$ est unique (première retombée de la balance à 0). Par récurrence structurelle, $w_1$ et $w_2$ ont chacun un unique arbre d'analyse, et la seule règle applicable est $T \to (T\,T)$. La grammaire $G_1$ **n'est pas ambiguë**.

### Q23
> [!INDICATION]
> Distinguer selon le premier symbole du mot : « ( » (règle $T \to (T\,T)$, découpage unique par balance) ou `var` (deux règles possibles, disjointes : le mot vaut `var`, ou commence par `var ->`). Récurrence sur la longueur.

#### Solution
Soit $w \in L(G_2)$. Si $w$ commence par « ( », seule la règle $T \to (T\,T)$ convient, avec découpage unique (balance). Si $w$ commence par `var` : ou bien $w = var$ (règle $T \to var$), ou bien $w = var \to u$ avec $u \in L(G_2)$ (règle $T \to var \to T$) ; le suffixe $u$ est déterminé et possède, par récurrence sur la longueur, un unique arbre d'analyse. La grammaire $G_2$ **n'est pas ambiguë**.

### Q24
> [!INDICATION]
> Selon le premier caractère : « ( » → deux `parseT` successifs puis « ) » (constructeur `A`) ; `a`, `b` ou `#` → `parseV`, puis si « -> » suit, un `parseT` (constructeur `F`), sinon la variable seule (constructeur `V`). Gérer le préfixe maximal avec un `try ... with SyntaxError`.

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
> [!INDICATION]
> Convertir la chaîne en `char list` (`charlist_of_string`), appeler `parseT`, et exiger que le suffixe restant soit vide.

#### Solution

```ocaml
let parse (w : string) : ada =
  let (a, s) = parseT (charlist_of_string w) in
  if s = [] then a else raise SyntaxError
```

### Q26
> [!INDICATION]
> Reconnaître dans $\lceil n \rceil$ le bloc $(« (b# »)^n « a# » (« ) »)^n$ et appliquer le **lemme de pompage** (le segment pompé tombe dans les $p$ premiers caractères).

#### Solution
**Non.** $\lceil n \rceil = $ « b#->a#-> » suivi de $(« (b# »)^n \, « a# » \, (« ) » )^n$. Si un automate fini à $p$ états reconnaissait $\{\lceil n \rceil\}$, le lemme de pompage appliqué à $\lceil p \rceil$ modifierait le nombre de « (b# » sans modifier le nombre de « ) » : le mot pompé serait hors du langage. Le langage n'est pas rationnel : **aucun automate fini ne le reconnaît**.

> [!METHODE]
> Pour montrer qu'un langage infini n'est pas rationnel : lemme de pompage, en choisissant un mot dont la partie « comptée » (ici $n$) apparaît à deux endroits qu'il faut faire varier ensemble.

### Q27
> [!INDICATION]
> Un mot qui incarne $n$ a la forme $F(v_2, F(v_1, body))$ avec `body` = applications emboîtées `A (V v2, ... A (V v2, V v1))` contenant $n$ fois `V v2`. Compter ces `A (V v2, ...)` par récursion.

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
> [!INDICATION]
> Quelle structure de données maintient un ensemble d'éléments **ordonnés** avec recherche, insertion et suppression efficaces ?

#### Solution
Un **arbre binaire de recherche** (de préférence équilibré : AVL, arbre rouge-noir) — c'est la réalisation usuelle du type abstrait « ensemble ordonné », par exemple le module `Set` d'OCaml.

### Q29
> [!INDICATION]
> Traduire directement les trois règles d'inférence de la définition de $VL(a)$ avec `StringSet.singleton`, `StringSet.union` et `StringSet.remove`.

#### Solution

```ocaml
let rec free_vars (a : ada) : StringSet.t =
  match a with
  | V v -> StringSet.singleton v
  | A (a1, a2) -> StringSet.union (free_vars a1) (free_vars a2)
  | F (v, a1) -> StringSet.remove v (free_vars a1)
```

### Q30
> [!INDICATION]
> Règle de l'indice de De Bruijn : $u = 1 +$ nombre de lieurs `F` de variables **différentes** entre la feuille et son propre lieur. Ici : `a#` → 1 ; chaque `b#` → 2 (un seul `F` intermédiaire, celui de `a#`).

#### Solution
Le terme de De Bruijn de $\lceil n \rceil$ est `Fdb (Fdb (...))` avec $n$ feuilles `Vdb 2` et une feuille terminale `Vdb 1` :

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
> [!INDICATION]
> Propager une liste d'environnement des variables liées (la plus interne en tête) ; `Vdb u` désigne la $u$-ième variable de l'environnement ; chaque `Fdb` introduit une variable fraîche via `new_string`.

#### Solution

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

> [!PIEGE]
> L'indice 1 désigne le lieur **le plus proche** (tête de l'environnement), pas le plus externe : `List.nth env (u-1)` avec l'environnement construit « la plus interne d'abord ».

### Q32
> [!INDICATION]
> Tailles des codages : `Vdb u` → $u+1$ bits ; `Adb(t1,t2)` → $2 + |t1| + |t2|$ ; `Fdb t` → $2 + |t|$. Poser $X_n$ le sous-terme à $n$ feuilles `Vdb 2` et établir une récurrence ($|X_n| = |X_{n-1}| + 5$).

#### Solution
Avec $X_n$ = `Adb (Vdb 2, Adb (Vdb 2, ..., Adb (Vdb 2, Vdb 1)))` ($n$ feuilles `Vdb 2`) : $|X_1| = 2 + 3 + 2 = 7$ et $|X_n| = |X_{n-1}| + 5$, donc :

$$|X_n| = 5n + 2$$

Le terme de $\lceil n \rceil$ est `Fdb (Fdb (X_n))`, d'où :

$$\boxed{|\overline{t}| = 2 + 2 + (5n + 2) = 5n + 6}$$

### Q33
> [!INDICATION]
> Montrer que la racine d'un terme est décodable sans ambiguïté à partir des premiers bits (1…10 → `Vdb`, 01 → `Adb`, 00 → `Fdb`), puis conclure par récurrence structurelle.

#### Solution
À chaque nœud, le premier bit vaut 1 → forme `Vdb u` avec $u$ = nombre de 1 consécutifs avant le premier 0 ; sinon le deuxième bit vaut 1 → `Adb`, ou 0 → `Fdb`. Les trois préfixes sont disjoints, donc la racine de $t$ est déterminée de façon unique par $\overline{t}$ ; on conclut par récurrence structurelle sur les sous-termes. Si $\overline{t} = \overline{t'}$ avec $t \ne t'$, les racines diffèrent, donc les préfixes diffèrent : contradiction. **L'encodage est injectif.**

### Q34
> [!INDICATION]
> Écrire un décodeur auxiliaire `aux : char list -> tdb * char list` qui lit la racine selon les (un ou deux) premiers bits, puis décode récursivement les sous-termes ; `Vdb u` se décode en comptant les 1 consécutifs. Exiger que tout soit consommé.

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
> [!INDICATION]
> Traduire les trois règles. Attention au troisième cas : si le lieur `v1` apparaît libre dans l'arbre substitué `by_a`, il faut le **renommer** (variable fraîche via `new_string`) dans `b1` avant de substituer, pour éviter la capture.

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

> [!METHODE]
> Substitution **sans capture** : toujours tester si le lieur courant est libre dans le terme substitué ; si oui, renommer le lieur avec une variable fraîche (`new_string`) avant de continuer.

### Q36
> [!INDICATION]
> Traduire les trois cas de $\triangleright$ : `V` → non défini (`NoReduction`) ; `F (v, a1)` → réduire dans le corps ; `A (a1, a2)` → si `a1 = V _`, réduire `a2` ; si `a1 = F (v, a11)`, c'est la bêta-réduction `substitute v a2 a11` ; sinon réduire `a1`.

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
> [!INDICATION]
> Appliquer `reduce_one_step` en boucle jusqu'à ce qu'elle lève `NoReduction` ; renvoyer le dernier arbre obtenu.

#### Solution

```ocaml
let rec interpret (a : ada) : ada =
  try interpret (reduce_one_step a)
  with NoReduction -> a
```

### Q38
> [!INDICATION]
> Utiliser le résultat admis avec $n = 10$ : $\pi_{10} = (a\# \to ((a\#\,a\#)\,a\#)\,\lceil 10 \rceil)$ s'interprète en une incarnation de $10^{10^{10}}$. Encoder en binaire le terme de De Bruijn de $\pi_{10}$ et calculer sa longueur avec les tailles de Q32 ($|Vdb 1| = 2$, `Adb` → +2, `Fdb` → +2, $|\lceil 10 \rceil| = 56$).

#### Solution
D'après le résultat admis dans l'énoncé, $\pi = (a\# \to ((a\#\,a\#)\,a\#)\,\lceil n \rceil)$ s'interprète en une incarnation de $n^{n^n}$. Avec **$n = 10$**, on obtient une incarnation de $10^{10^{10}}$, dont la chaîne décimale est $y_0$. Soit $z_0$ le codage binaire du terme de De Bruijn de $\pi_{10}$ : sa structure est `Adb (Fdb B, T)` avec $B = Adb(Adb(Vdb 1, Vdb 1), Vdb 1)$ (taille 10) et $T$ = terme de $\lceil 10 \rceil$ (taille $5 \times 10 + 6 = 56$), donc :

$$|z_0| = 2 + (2 + 10) + 56 = 70$$

Alors `decompB z0` vaut « `string_of_int (int_of_ada (interpret (ada_of_tdb (decode z0))))` », et `eval (decompB z0) = string_of_int (10^(10^10)) = y0` :

$$\boxed{K_B(y_0) \le |z_0| = 70 \text{ bits}}$$

> [!METHODE]
> Chaîne des descriptions : $K(y_0) \le 10^{10}+1$ (littéral) $\to \approx 10^2$ (programme `exp10`) $\to 239$ bits (Huffman) $\to 70$ bits (lambda-calcul + De Bruijn). Chaque changement de décompresseur ne gagne qu'une constante (invariance), mais le choix d'un langage épuré fait gagner un facteur énorme sur cette chaîne particulière.

## Bilan

**Méthodes à retenir** :

- **Kolmogoroff** : majorer $K(y)$ en exhibant une description courte ; $K$ non calculable (argument diagonal $m \le K(\varphi(\psi(m))) = O(\log m)$) ; invariance $K(y) \le K_D(y) + c_D$ (programme de simulation) ; bijection $\mathbb{N} \to \Sigma^*$ par numération bijective en base 256 (Q1–Q8).
- **Huffman** : arbre construit en fusionnant les deux plus petites fréquences ; longueur = somme des poids des nœuds internes (Q12–Q14).
- **Portée et closures** : `let f = let c = ref ... in fun () -> ...` encapsule un état persistant ; un `ref` dans le corps de la fonction est recréé à chaque appel ; un `ref` global est exposé (Q15–Q17).
- **Grammaires et automates** : automate de Glushkov (First/Last/Follow) ; balance $\#( - \#)$ pour montrer qu'un langage de parenthèses est sans préfixe et non ambigu ; lemme de pompage contre la rationalité (Q18–Q26).
- **Lambda-calcul et De Bruijn** : analyse descendante récursive (`parseV`, `parseT`, `parse`) ; entiers de Church $\lceil n \rceil$ ; variables libres (`StringSet`) ; indice de De Bruijn = 1 + nombre de lieurs intermédiaires distincts ; codage binaire `1…10` / `01` / `00`, injectif, de longueur $5n+6$ pour $\lceil n \rceil$ ; substitution sans capture (renommage par `new_string`) ; bêta-réduction et interpréteur (Q27–Q37) ; $K_B(y_0) \le 70$ avec $n = 10$ (Q38).

**Pré-requis à revoir** : types et évaluation en OCaml (`let rec`, `ref`, closures, `Hashtbl`), grammaires formelles et automates finis, lemme de pompage, lambda-calcul (substitution, bêta-réduction) et indices de De Bruijn, complexité de Kolmogoroff et indécidabilité.

**Questions classiques transposables** : Q2 (diviser pour régner sur les exposants), Q6 (non-calculabilité par diagonalisation), Q8 (invariance), Q13–Q14 (Huffman), Q15–Q17 (portée/closures), Q21–Q23 (balance et non-ambiguïté), Q26 (pompage), Q30–Q32 (De Bruijn et tailles), Q35–Q37 (substitution et réduction), Q38 (chaînage des décompresseurs).

**Limites** : questions de dessin (Q13, Q19, Q30) traitées en texte structuré, aucun schéma n'étant lisible dans la source ; le résultat admis de Q38 (exposant partiellement perdu dans l'extraction) est interprété comme $n^{n^n}$, cohérent avec la borne annoncée 70.
