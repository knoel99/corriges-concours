# Mines-Ponts MPI — Informatique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/58c7943cb75c9027bcc7acdd42efb15be43c977a#diff-e9e573a6ede62afc2b81e3d56d46159d01e3cad887422d2f3d0c029dc194fb15) |

## Présentation du sujet

Seconde épreuve d'informatique du concours commun Mines-Ponts 2023, également proposée au concours Mines-Télécom, réservée à la filière MPI (École des Ponts ParisTech, ISAE-SUPAERO, ENSTA Paris, Télécom Paris, Mines Paris, Mines Saint-Étienne, Mines Nancy, IMT Atlantique, ENSAE Paris, Chimie ParisTech - PSL). Durée 4 h ; calculatrice et tout dispositif électronique interdits. L'énoncé (12 pages) comporte un problème unique de **38 questions** en quatre sections, déclarées traitables séparément à condition d'avoir lu la section 1. Le codage se fait en **OCaml exclusivement**, en reprenant les en-têtes fournis.

**Découpage et notions mobilisées** :

- **Section 1 — Complexité de Kolmogoroff (Q1–Q8)** : définition de $K(y)$ via une machine universelle OCaml `eval : string -> string` (si `x` est le code d'une expression OCaml de type `string` dont l'exécution se termine sans erreur, `eval x` renvoie sa valeur ; sinon `eval x` ne termine pas) ; majorations de $K(y_0)$ pour la chaîne « 1 » suivie de $10^{10}$ zéros, c'est-à-dire l'entier $10^{10^{10}}$ en décimal ; bijection $\mathbb{N} \to \Sigma^*$ ; non-calculabilité de $K$ (argument diagonal) ; décompresseurs et coût de la simulation.
- **Section 2 — Huffman (Q9–Q14)** : inférence de type et évaluation d'un code OCaml obscurci, comptage des caractères par dictionnaire (`Hashtbl`), arbre de Huffman, longueur du codage (239 bits).
- **Section 3 — Interlude (Q15–Q17)** : portée (lexicale) des variables, cellules mutables `ref`, closures et encapsulation, à travers trois propositions de `new_string : unit -> string`.
- **Section 4 — De Bruijn (Q18–Q38)** : grammaires formelles ($G_0, G_1, G_2, G$), expression régulière, automate de Glushkov, langages sans préfixe et grammaires non ambiguës, analyse syntaxique descendante en OCaml (`parseV`, `parseT`, `parse`), entiers de Church $\lceil n \rceil$, variables libres, termes de De Bruijn et codage binaire injectif, substitution sans capture, réduction en un pas, interpréteur, et décompresseur $B$ ($K_B(y_0) \le 70$).

**Difficulté et gestion du temps** : 4 h pour 38 questions, soit environ 6 minutes par question en moyenne. Les questions courtes et sûres (Q1, Q7, Q9, Q10, Q11, Q18, Q28, Q29) rapportent vite ; les questions de programmation (Q12, Q20, Q24, Q25, Q27, Q31, Q34, Q35, Q36, Q37) demandent du soin mais pas de justification de correction. Les preuves (Q6, Q8, Q21, Q22, Q23, Q26, Q33) demandent un argument structuré court. **Questions abordables à ne pas manquer** : Q1–Q3, Q7, Q9–Q14, Q15–Q17, Q18–Q20, Q28–Q29, Q38 (la longueur 70 se retrouve par la formule de Q32).

## Section 1 — Complexité de Kolmogoroff

Cette section définit la complexité de Kolmogoroff $K(y)$ comme la longueur de la plus courte chaîne $x$ telle que `eval x` termine et renvoie $y$. Elle enchaîne majorations concrètes, preuve de non-calculabilité et comparaison avec un décompresseur fixé.

Il existe exactement $256^k$ chaînes de longueur $k$. Chacune décrit au plus une sortie. On peut décrire toute chaîne par un littéral OCaml en échappant les caractères spéciaux, mais ces échappements peuvent allonger le code.

### Q1
> [!INDICATION]
> Distinguer les chiffres de $y_0$ du code source OCaml qui renvoie ces chiffres sous forme de chaîne.

#### Solution
La chaîne $y_0$ contient un chiffre 1 et $10^{10}$ zéros. L'identification $x_0=y_0$ proposée par le sujet suggère donc la borne $10^{10}+1$ si l'on ne compte que les chiffres.

Au sens strict de la définition de `eval`, les chiffres seuls forment un entier. Pour décrire $y_0$, on les entoure de deux guillemets doubles, qui font partie du code source. Cette description donne

$$\boxed{K(y_0) \le |y_0|+2 = 10^{10}+3}$$

### Q2
> [!INDICATION]
> Avec $n' = \lfloor n/2 \rfloor$, écrire $10^n$ à l'aide de $(10^{n'})^2$ et d'un facteur 10 éventuel (parité de $n$).

> [!INDICATION]
> Mémoriser le résultat de l'unique appel récursif avant de le multiplier par lui-même. Compter les caractères de l'expression complète, conversion comprise.

#### Solution
Avec $n' = \lfloor n/2 \rfloor$, on a $n - 2n' \in \{0, 1\}$, donc

$$10^n = 10^{\,n-2n'} \times \left(10^{n'}\right)^2$$

```ocaml
let rec exp10 n =
  if n = 0 then 1
  else
    let m = exp10 (n / 2) in
    if n mod 2 = 0 then m * m else 10 * m * m
```

Sur la machine idéale, `exp10 (exp10 10)` calcule $10^{10^{10}}$. Après conversion, la chaîne obtenue est $y_0$. Le code source suivant

```ocaml
let rec exp10 n = if n = 0 then 1 else let m = exp10 (n / 2) in if n mod 2 = 0 then m * m else 10 * m * m in string_of_int (exp10 (exp10 10))
```

compte 141 caractères, espaces compris, sans saut de ligne final. On obtient donc

$$\boxed{K(y_0) \le 141}$$

> [!METHODE]
> Pour majorer $K(y)$, exhiber **une** description courte de $y$ : un programme récursif compact qui calcule $y$ vaut mieux que le littéral de $y$.

### Q3
> [!INDICATION]
> Comparer la capacité d'un `int` sur une machine 64 bits à la valeur cherchée. Quelle place occuperait son écriture décimale ?

#### Solution
Sur une machine 64 bits usuelle, le type `int` d'OCaml est signé sur 63 bits. Le premier calcul donne bien $10^{10}$, mais les multiplications du second dépassent la limite $2^{62}-1$. La conversion finale donnerait donc un résultat erroné.

Même avec des entiers de taille arbitraire, il faudrait environ $10^{10}\log_2 10 \simeq 3{,}3 \times 10^{10}$ bits, soit $4{,}15$ Go, pour le seul entier, puis $10^{10}+1$ caractères (environ 10 Go) pour la chaîne. Les multiplications et la conversion décimale de si grands entiers sont coûteuses.

### Q4
> [!INDICATION]
> Il faut une bijection, donc atteindre **toutes** les chaînes, y compris celles qui commencent par le caractère de code 0. Penser numération en base 256 « bijective » (chiffres 1..256), et traiter à part la chaîne vide.

#### Solution
On pose $\varphi(0)=\varepsilon$. Pour $n\ge 1$, on écrit $n$ en base 256 en **numération bijective** (chiffres de 1 à 256), en commençant par le chiffre de poids faible. On remplace chaque chiffre $k$ par `Char.chr (k-1)`.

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

La division euclidienne de $n-1$ par 256 détermine le premier caractère et un quotient strictement inférieur à $n$. L'inverse est donné par $N(\varepsilon)=0$ et $N(cw)=1+\operatorname{code}(c)+256N(w)$, ce qui prouve la bijectivité.

> [!PIEGE]
> L'écriture usuelle en base 256 (chiffres 0..255) n'est **pas** surjective sur $\Sigma^*$ à cause des « zéros de tête » : c'est pourquoi on utilise la numération bijective.

### Q5
> [!INDICATION]
> Parcourir les entiers $n = 0, 1, 2, \dots$ et s'arrêter au premier tel que `kolmogoroff (phi n) >= m` ; utiliser une cellule `ref` et une boucle `while`.

#### Solution

```ocaml
let psi (m : int) : int =
  let n = ref 0 in
  while kolmogoroff (phi !n) < m do incr n done;
  !n
```

### Q6
> [!INDICATION]
> Combien de programmes ont une longueur strictement inférieure à $m$ ? Dans un programme qui calcule `phi (psi m)`, repérer la seule partie du texte qui dépend de $m$.

#### Solution
Il existe au plus $\sum_{i=0}^{m-1}256^i$ descriptions de longueur strictement inférieure à $m$. Elles ne peuvent décrire toutes les chaînes. Comme $\varphi$ est surjective, la recherche de Q5 aboutit si `kolmogoroff` existe. Le premier indice retenu vérifie

$$K(\varphi(\psi(m))) \ge m.$$

Sous cette même hypothèse, on écrit les définitions fixes de `kolmogoroff`, `phi` et `psi` dans des `let … in`, puis `phi (psi …)` en remplaçant les points par l'écriture décimale de $m$. Cette expression renvoie la chaîne cherchée. Seuls les chiffres de $m$ varient. Pour $m\ge 1$ et une constante $C$ indépendante de $m$,

$$K(\varphi(\psi(m))) \le C+1+\lfloor\log_{10}m\rfloor.$$

Cette borne en $O(\log m)$ est strictement inférieure à $m$ pour $m$ assez grand. La contradiction montre que **$K$ n'est pas calculable**.

> [!METHODE]
> C'est l'**argument diagonal** classique : si $K$ était calculable, on construirait une chaîne de complexité à la fois $\ge m$ et $O(\log m)$, contradiction pour $m$ grand.

### Q7
> [!INDICATION]
> Comment appelle-t-on un programme qui traduit un code source d'un langage de programmation vers un autre langage ?

#### Solution
Un **compilateur** (compiler).

### Q8
> [!INDICATION]
> Séparer la partie fixe du programme qui simule `d` et la partie qui représente une description minimale $z$. Quel coût faut-il supposer pour cette représentation ?

#### Solution
Si $D$ ne décrit pas $y$, on pose $K_D(y)=+\infty$ et l'inégalité est immédiate. Sinon, soit $z$ une description minimale de $y$ pour $D$.

On inclut la définition de `d` dans un programme fixe qui se termine par `eval (d …)`, en insérant à la place des points une expression de valeur $z$. L'exécution renvoie bien $y$ par définition de $D$.

La borne demandée suppose qu'on puisse insérer $z$ pour un coût d'au plus $|z|+c$ caractères, avec $c$ indépendant de $z$. C'est le cas pour une chaîne de bits, qu'il suffit d'entourer de guillemets. En ajoutant à $c$ la longueur de la partie fixe, on obtient sous cette convention

$$\boxed{K(y)\le K_D(y)+c_D}.$$

Pour $z\in\Sigma^*$ quelconque, l'énoncé ne précise pas cette convention. Dans un littéral OCaml ordinaire, le nombre de guillemets ou de barres obliques inverses à échapper peut être arbitrairement grand. En codant chaque caractère par une barre oblique inverse et trois chiffres décimaux, cet argument garantit seulement $K(y)\le 4K_D(y)+O(1)$.

> [!METHODE]
> Pour obtenir une inégalité dans chaque sens, il faudrait pouvoir simuler chacune des deux machines par l'autre à coût additif constant. Un décompresseur arbitraire peut même être constant.

## Section 2 — Estimation par le décompresseur de Huffman

Cette section exploite un code OCaml volontairement obscurci qui calcule $10^{10^{10}}$, puis compresse ce code par Huffman : la chaîne compressée, lue par un décompresseur fixe $H$, décrit $y_0$ en 239 bits. **Rappel de cours** : l'algorithme de Huffman construit un arbre binaire optimal en fusionnant itérativement les deux nœuds de plus petites fréquences ; la longueur du codage vaut la somme des poids des nœuds internes, aussi égale à $\sum_\sigma f_\sigma \times \text{profondeur}(\sigma)$.

### Q9
> [!INDICATION]
> Typer `t` (récurrence : `t 0 = 1`, `t e = 10 * t (e-1)`), puis `n = t 10`, puis l'expression finale `t n`.

#### Solution
Le test `e=0` impose `e : int`. Les branches `1` et `10*t n` sont de type `int`, donc `t : int -> int`. Comme `n = t 10` est un entier, l'application finale `t n` est de type `int`. **L'expression dénotée par $x_0$ est donc de type `int`.**

### Q10
> [!INDICATION]
> Partir de `t 0` et établir par récurrence la valeur de `t e` pour $e\ge 0$. Appliquer ensuite deux fois cette formule.

#### Solution

Pour $e\ge 0$, la définition donne $t(0)=1$ et $t(e+1)=10\,t(e)$. Par récurrence, $t(e)=10^e$. Le code calcule d'abord $t(10)=10^{10}$, puis

$$\boxed{t(t(10))=10^{10^{10}}}.$$

C'est la valeur entière de l'expression OCaml. L'appel `eval x0`, lui, ne termine pas puisque `eval` exige une expression de type `string`.

### Q11
> [!INDICATION]
> Lister ce qui empêche un humain de lire vite ce code : noms de variables, espaces, commentaires, réutilisation de noms, structure.

#### Solution
Les identificateurs d'une seule lettre (`t`, `e`, `n`), l'absence d'indentation et de commentaires et le `if-then-else` tassé sur une seule ligne gênent la lecture. Les 19 espaces séparent à peine les éléments du code. Le nom `n` est réutilisé pour deux valeurs de rôles différents dans des portées disjointes.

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
> Trier les fréquences, puis fusionner itérativement les **deux plus petites** à l'aide d'une file de priorité. Chaque nœud interne porte la somme des fréquences de ses fils.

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
> Additionner les poids des nœuds internes. Quel est le type de l'expression obtenue une fois le code décompressé placé dans `string_of_int (…)` ?

#### Solution
La longueur du codage de Huffman vaut la somme des poids de tous les nœuds internes :

$$|z_0| = 2+2+2+3+4+6+8+8+10+16+16+20+32+39+71 = 239$$

Le décompresseur $H$ insère le texte décompressé $x_0$ entre `string_of_int (` et `)`. L'expression complète a donc le type `string` et convertit l'entier de Q10 en $y_0$. Ainsi `eval (h z0)` renvoie $y_0$, d'où

$$\boxed{K_H(y_0) \le |z_0| = 239 \text{ bits}}$$

## Section 3 — Interlude : la fonction new_string

Cette section confronte trois portées possibles d'une cellule `ref` dans la définition d'une fonction `unit -> string` qui doit produire une chaîne **inédite à chaque appel**. **Rappel de cours** : la portée (lexicale) d'une variable est la portion de code où elle est visible ; l'expression `let c = ref ... in fun () -> ...` crée la cellule **une fois** à l'évaluation du `let`, et la closure la capture (état persistant) ; une cellule déclarée dans le corps de la fonction est recréée à **chaque appel** ; une cellule de niveau supérieur est **globale**.

### Q15
> [!INDICATION]
> Pour chaque proposition, repérer **où** est déclaré le `ref` (dans le `let` englobant, dans le corps de la fonction, au niveau supérieur) et **combien de fois** la cellule est créée.

#### Solution
- `new_string1` lie `seed1` dans l'expression `fun () -> inc seed1`. La fermeture capture la cellule créée **une seule fois** et partagée par tous les appels. Les chaînes « a# », « aa# », « aaa# », … sont toutes distinctes. **Conforme.**
- `new_string2` lie `seed2` dans l'expression `inc seed2`. La création de la cellule se trouve dans le corps de la fonction et se répète à chaque appel, qui retourne donc toujours « a# ». **Non conforme.**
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
C'est **new_string3** qui est plus propice aux erreurs. La cellule globale `seed3` est accessible au reste du programme. Par exemple, après un premier appel, l'affectation `seed3 := "#"` fait produire une seconde fois « a# » à l'appel suivant. Avec `new_string1`, l'état reste privé dans la fermeture.

> [!METHODE]
> Pour un état persistant local à une fonction, préférer `let f = let c = ref ... in fun () -> ...` : la closure encapsule la cellule.

## Section 4 — Estimation par le décompresseur de De Bruijn

La grammaire $G$ utilise des variables nommées. Le codage de De Bruijn remplace ces noms par des indices pour les termes clos. On reconstruit ensuite des noms pour la substitution sans capture et la réduction.

**Rappel de cours**. Une grammaire est un quadruplet $(N, \Gamma, S, \Pi)$. Une dérivation $\Rightarrow^*$ relie $S$ aux mots de $L(G)$. L'automate de Glushkov comporte un état initial supplémentaire et un état par position de symbole. Un langage est **sans préfixe** si aucun de ses mots n'est préfixe strict d'un autre.

### Q18
> [!INDICATION]
> Quels mots dérivent de $V$ avec les règles $V \to aV \mid bV \mid \#$ ?

#### Solution
Les mots sur $\{a, b\}$ suivis de `#` :

$$\boxed{L(G_0) = (a \mid b)^* \#}$$

### Q19
> [!INDICATION]
> Numéroter les positions de `a`, `b` et `#` dans $(a \mid b)^* \#$. Déterminer les positions initiales, les positions finales et les successeurs de chaque position.

#### Solution
Les positions 1, 2 et 3 correspondent respectivement à `a`, `b` et `#`. On a $\mathrm{First} = \{1,2,3\}$, $\mathrm{Last} = \{3\}$, $\mathrm{Follow}(1) = \mathrm{Follow}(2) = \{1,2,3\}$ et $\mathrm{Follow}(3) = \varnothing$. L'état initial est 0 et le seul état final est 3.

| depuis | `a` | `b` | `#` |
|---|---|---|---|
| 0 (initial) | 1 | 2 | 3 (final) |
| 1 | 1 | 2 | 3 |
| 2 | 1 | 2 | 3 |
| 3 (final) | — | — | — |

```text
             a ↺
             (1) ───────#──────┐
            ↗ │ ▲              │
           a  b a              ▼
    → (0) ────┼─┼───────#───▶ ((3))
           b  │ │              ▲
            ↘ ▼ │              │
             (2) ───────#──────┘
             b ↻
```

### Q20
> [!INDICATION]
> Consommer les `a` et `b` récursivement jusqu'au `#` ; le préfixe reconnu est la variable (avec son `#`), le reste est le suffixe. Lever `SyntaxError` si la pré-condition n'est pas satisfaite.

#### Solution

```ocaml
exception SyntaxError

let rec parseV (w : char list) : string * char list =
  match w with
  | 'a' :: r -> let (v, s) = parseV r in ("a" ^ v, s)
  | 'b' :: r -> let (v, s) = parseV r in ("b" ^ v, s)
  | '#' :: r -> ("#", r)
  | _ -> raise SyntaxError
```

### Q21
> [!INDICATION]
> Suivre la différence entre le nombre de parenthèses ouvrantes et celui de parenthèses fermantes. Comparer un mot entier à ses préfixes stricts non vides.

#### Solution
Notons $f(p)$ le nombre de parenthèses ouvrantes de $p$ moins le nombre de fermantes. Montrons par induction structurelle que $f(w)=0$ pour tout $w\in L(G_1)$ et que $f(p)>0$ pour tout préfixe strict **non vide** de $w$.

Le mot `_` a une balance nulle et aucun préfixe strict non vide. Pour $w=(w_1w_2)$, les deux fils ont une balance nulle par hypothèse, donc le mot entier aussi. Un préfixe strict non vide contient la parenthèse ouvrante, puis un préfixe de $w_1$ ou bien tout $w_1$ et un préfixe de $w_2$. Ces préfixes, éventuellement vides ou complets, ont une balance positive ou nulle. La balance totale vaut donc au moins 1.

Si un mot du langage était préfixe strict d'un autre, sa balance serait à la fois nulle et strictement positive, car aucun mot du langage n'est vide. Ainsi $L(G_1)$ est **sans préfixe**.

> [!METHODE]
> Le préfixe vide a toujours une balance nulle. On peut l'écarter ici car les règles de $G_1$ ne produisent jamais le mot vide.

### Q22
> [!INDICATION]
> Traiter d'abord le mot `_`. Si deux analyses d'une application donnaient des premiers fils de longueurs différentes, quel serait le lien entre les mots de ces deux fils ?

#### Solution
Le mot `_` a pour seule production possible $T\to\_$. Tout autre mot est de la forme $(w_1w_2)$. Dans deux découpages, les deux premiers fils seraient des préfixes du même mot après la parenthèse ouvrante. L'un serait donc préfixe de l'autre. Par Q21, ils sont égaux, ce qui détermine aussi le second fils. Par récurrence sur la longueur, chaque fils a un unique arbre d'analyse. Ainsi $G_1$ **n'est pas ambiguë**.

### Q23
> [!INDICATION]
> La règle des fonctions permet de prolonger `var`. Quel symbole commence alors le prolongement ? Peut-il aussi commencer le deuxième fils d'une application ?

#### Solution
Dans $L(G_2)$, `var` est préfixe strict de `var->var`. Montrons que si un mot du langage en prolonge strictement un autre, le prolongement commence toujours par `->`. On raisonne par induction sur le mot court.

- Pour `var`, seule la règle de fonction permet de le prolonger.
- Pour `var->` suivi d'un corps, le mot long a le même début et prolonge strictement le corps. On applique l'hypothèse d'induction à celui-ci.
- Pour une application, la parenthèse fermante qui correspond à la première est nécessairement le dernier symbole. En effet, chaque sous-terme a une balance nulle et ses préfixes ont une balance positive ou nulle, par induction sur les trois règles. Aucun prolongement n'est donc possible dans ce cas.

La règle à la racine est imposée par le premier symbole et, pour `var`, par la présence éventuelle d'une suite. Dans une application, si deux premiers fils différaient, le plus long prolongerait le plus court par un suffixe commençant par `->`. Dans l'autre découpage, ce symbole devrait commencer le second fils, ce qui est impossible. Le découpage est donc unique. Par récurrence sur la longueur des mots, l'analyse des fils l'est aussi. Ainsi $G_2$ **n'est pas ambiguë**.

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
> Sur un chemin acceptant, repérer l'état atteint après l'en-tête puis après chaque bloc `(b#`. Que se passe-t-il si deux de ces états coïncident ?

#### Solution
**Non.** Le mot $\lceil n\rceil$ se compose de l'en-tête `b#->a#->`, de $n$ blocs `(b#`, de `a#` et de $n$ parenthèses fermantes.

Supposons qu'un automate à $p$ états reconnaisse ce langage. Sur un chemin acceptant $\lceil p\rceil$, relevons les $p+1$ états atteints après l'en-tête puis après chacun des $p$ blocs. Deux de ces états coïncident. En supprimant la boucle qui les sépare, on obtient un chemin acceptant avec strictement moins de blocs et toujours $p$ parenthèses fermantes. Le mot ainsi accepté n'appartient pas au langage, d'où la contradiction.

> [!METHODE]
> Pour appliquer le lemme de l'étoile à un endroit précis, repérer directement une boucle sur le chemin acceptant, entre deux frontières de blocs.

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
> En remontant de chaque feuille vers le premier `F` qui lie son nom, combien de nœuds `F` intermédiaires rencontre-t-on ?

#### Solution
La feuille `a#` est liée par le `F` le plus proche, d'où l'indice 1. Pour chaque feuille `b#`, on franchit le `F` de `a#` avant de rencontrer le lieur de `b#`, d'où l'indice 2. Le terme de De Bruijn de $\lceil n\rceil$ est donc `Fdb (Fdb (...))` avec $n$ feuilles `Vdb 2` et une feuille terminale `Vdb 1`.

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

Pour $n=0$, le corps se réduit à `Vdb 1` et le terme est `Fdb (Fdb (Vdb 1))`.

### Q31
> [!INDICATION]
> Propager une liste d'environnement des variables liées (la plus interne en tête) ; `Vdb u` désigne la $u$-ième variable de l'environnement ; chaque `Fdb` introduit une variable fraîche via `new_string`.

#### Solution

On utilise la fonction `new_string` fournie en section 4.3 pour donner un nom inédit à chaque lieur.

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
> Compter séparément les bits des deux `Fdb`, ceux de la feuille terminale et ceux qu'ajoute chaque nouvelle application.

#### Solution
Notons $X_n$ le corps situé sous les deux `Fdb` et $L_n$ la longueur de son codage. Pour $n=0$, `Vdb 1` a pour code `10`, donc $L_0=2$.

Pour passer de $X_n$ à $X_{n+1}$, on ajoute une application (préfixe `01`) et son fils gauche `Vdb 2` (code `110`). Ainsi $L_{n+1}=L_n+5$, d'où

$$L_n=5n+2.$$

Le terme de $\lceil n \rceil$ est `Fdb (Fdb (X_n))`, d'où :

$$\boxed{|\widehat{t}| = 2 + 2 + (5n + 2) = 5n + 6}$$

### Q33
> [!INDICATION]
> Pour séparer les deux fils d'une application, montrer qu'on peut lire un terme en tête d'une chaîne en laissant intact un suffixe arbitraire.

#### Solution
Définissons un lecteur qui reconnaît un terme au début d'un mot binaire. Montrons par induction structurelle que, pour tout arbre $t$ à indices positifs et tout suffixe $s$, la lecture de $\widehat t\,s$ rend exactement le couple $(t,s)$.

- Si le mot commence par `1`, on compte les $u$ bits `1` consécutifs et on consomme le premier `0`. On retrouve `Vdb u` et il reste $s$.
- Après `00`, on lit l'unique fils. Par hypothèse d'induction, on le retrouve en laissant $s$, puis on applique `Fdb`.
- Après `01`, on lit le fils gauche dans $\widehat{t_1}\widehat{t_2}s$. Par hypothèse d'induction, il reste exactement $\widehat{t_2}s$. Une seconde lecture restitue le fils droit et laisse $s$. On reconstitue alors `Adb (t1, t2)`.

Ces choix sont déterministes. Avec le suffixe vide, deux codes égaux redonnent donc le même arbre. **Le codage est injectif.**

### Q34
> [!INDICATION]
> Faire renvoyer à l'auxiliaire le sous-arbre décodé et la liste des caractères restants. Compter aussi les lieurs disponibles pour vérifier les indices. Exiger que tout soit consommé.

#### Solution

Dans la définition de la page 9, chaque feuille doit avoir un lieur. On transmet donc le nombre de `Fdb` rencontrés sur le chemin courant. Le code `10` seul, par exemple, désignerait une variable sans lieur.

```ocaml
let decode (z : string) : tdb =
  let rec aux profondeur (w : char list) : tdb * char list =
    match w with
    | '1' :: r ->
        let rec ones r u =
          match r with
          | '1' :: r2 -> ones r2 (u + 1)
          | '0' :: r2 -> (u, r2)
          | _ -> raise SyntaxError
        in
        let (u, r') = ones r 1 in
        if u > profondeur then raise SyntaxError;
        (Vdb u, r')
    | '0' :: '1' :: r ->
        let (t1, r1) = aux profondeur r in
        let (t2, r2) = aux profondeur r1 in
        (Adb (t1, t2), r2)
    | '0' :: '0' :: r ->
        let (t1, r1) = aux (profondeur + 1) r in
        (Fdb t1, r1)
    | _ -> raise SyntaxError
  in
  let (t, r) = aux 0 (charlist_of_string z) in
  if r = [] then t else raise SyntaxError
```

Si l'on autorise aussi les termes ouverts, il suffit d'omettre le test `u > profondeur`.

### Q35
> [!INDICATION]
> Distinguer d'abord le cas où le lieur masque la variable à substituer. Sinon, quand ce lieur risque-t-il de capturer une variable libre de `by_a` ?

#### Solution

```ocaml
let rec substitute (v : string) (by_a : ada) (in_b : ada) : ada =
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
> Sous `F (v1, b1)`, la substitution s'arrête si `v1 = v`. Sinon, lorsque `v1` est libre dans le terme à insérer, renommer le lieur avec une variable fraîche avant de poursuivre.

### Q36
> [!INDICATION]
> Traduire les trois cas de $\triangleright$ : `V` → non défini (`NoReduction`) ; `F (v, a1)` → réduire dans le corps ; `A (a1, a2)` → si `a1 = V _`, réduire `a2` ; si `a1 = F (v, a11)`, c'est la bêta-réduction `substitute v a2 a11` ; sinon réduire `a1`.

#### Solution

```ocaml
exception NoReduction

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
> Comparer l'entier admis pour $\pi$ à celui dont $y_0$ est l'écriture décimale. Séparer le coût du terme fixe de celui de l'entier codé en Q32. Vérifier le type de l'argument de `decode` dans le code produit.

#### Solution
D'après le résultat admis dans l'énoncé, $\pi = (a\# \to ((a\#\,a\#)\,a\#)\,\lceil n \rceil)$ s'interprète en une incarnation de $n^{n^n}$. Avec **$n = 10$**, on obtient une incarnation de $10^{10^{10}}$, dont la chaîne décimale est $y_0$.

Soit $z_0$ le codage binaire du terme de De Bruijn de $\pi_{10}$. Ce terme a la forme `Adb (Fdb B, T)`.

- Le corps `B` vaut `Adb (Adb (Vdb 1, Vdb 1), Vdb 1)`. Ses deux applications et ses trois feuilles coûtent $2\times 2+3\times 2=10$ bits.
- Le terme `T` de $\lceil 10\rceil$ coûte $5\times 10+6=56$ bits d'après Q32.

Avec l'application extérieure et le `Fdb` de gauche, on obtient

$$|z_0| = 2 + (2 + 10) + 56 = 70$$

Explicitement, $z_0$ est la concaténation de `010001011010100000`, de dix copies de `01110` et de `10`. Le premier bloc code l'application extérieure, la fonction de gauche et les deux `Fdb` de droite. Chaque bloc répété code une application suivie de `Vdb 2`.

**Deux précisions sur l'énoncé.** Par définition, `decompB` renvoie du code source, qui commence toujours par `string_of_int`. Il ne peut donc pas renvoyer directement $y_0$. De plus, le code imprimé insère les chiffres sans guillemets après `decode`, qui attend une chaîne. Aucune entrée binaire ne convient à la lettre.

Pour la lecture attendue, on remplace `^ z ^` par `^ (Printf.sprintf "%S" z) ^` afin d'insérer un littéral OCaml. Notons $B'$ ce décompresseur corrigé. Dans le code produit, `decode` puis `ada_of_tdb` reconstruisent l'arbre de $\pi_{10}$ à un renommage des variables liées près. La substitution sans capture préserve ces liaisons. Par le résultat admis, `interpret` puis `int_of_ada` donnent l'entier voulu. Après conversion décimale, `eval (decompB' z0)` renvoie donc $y_0$ et $K_{B'}(y_0)\le 70$.

Pour le décompresseur $B$ **tel qu'imprimé**, la définition précédant Q7 autorise toute description dans $\Sigma^*$. Prenons pour description $z$ le texte suivant, sans saut de ligne final.

```ocaml
(let w="0111001110" in "010001011010100000"^w^w^w^w^w^"10")
```

Cette expression parenthésée vaut $z_0$, car `w` contient deux blocs `01110`. Insérée telle quelle après `decode`, elle fournit bien les 70 bits sous forme de chaîne. Ainsi `eval (decompB z)` renvoie $y_0$ et les 59 caractères du texte donnent

$$\boxed{K_B(y_0)\le 59\le 70}.$$

> [!METHODE]
> Distinguer la longueur en bits d'un codage binaire et la longueur en caractères d'un programme OCaml. La définition de $K_D$ demande de vérifier la sortie de `eval (d z)`. Relire le code produit par `d` permet de repérer une erreur de type avant de conclure.

## Bilan

**Méthodes à retenir** :

- **Kolmogoroff**. Une description courte fournit une borne supérieure. La non-calculabilité de $K$ découle de la contradiction entre la borne inférieure $m$ et le coût en $O(\log m)$ du programme hypothétique. La simulation de $D$ à coût additif constant suppose une représentation des données à ce coût (Q1–Q8).
- **Huffman** : arbre construit en fusionnant les deux plus petites fréquences ; longueur = somme des poids des nœuds internes (Q12–Q14).
- **Portée et closures** : `let f = let c = ref ... in fun () -> ...` encapsule un état persistant ; un `ref` dans le corps de la fonction est recréé à chaque appel ; un `ref` global est exposé (Q15–Q17).
- **Grammaires et automates**. Automate de Glushkov (First/Last/Follow), balance des parenthèses pour $G_1$, symbole de prolongement pour $G_2$ et boucle sur un chemin acceptant pour prouver la non-rationalité (Q18–Q26).
- **Lambda-calcul et De Bruijn** : analyse descendante récursive (`parseV`, `parseT`, `parse`) ; entiers de Church $\lceil n \rceil$ ; variables libres (`StringSet`) ; indice de De Bruijn = 1 + nombre de nœuds `F` entre la feuille et son lieur le plus proche de même nom ; codage binaire `1…10` / `01` / `00`, injectif, de longueur $5n+6$ pour $\lceil n \rceil$ ; substitution sans capture (renommage par `new_string`) ; bêta-réduction et interpréteur (Q27–Q37) ; $K_B(y_0) \le 70$ avec $n = 10$ (Q38).

**Prérequis à revoir**. Types et évaluation en OCaml (`let rec`, `ref`, fermetures, `Hashtbl`), grammaires formelles et automates finis, lemme de l'étoile et décidabilité. Le sujet introduit la complexité de Kolmogoroff, les indices de De Bruijn et les règles de substitution et de réduction.

**Questions classiques transposables** : Q2 (diviser pour régner sur les exposants), Q6 (non-calculabilité par diagonalisation), Q8 (invariance), Q13–Q14 (Huffman), Q15–Q17 (portée/closures), Q21–Q23 (balance et non-ambiguïté), Q26 (pompage), Q30–Q32 (De Bruijn et tailles), Q35–Q37 (substitution et réduction), Q38 (construction d'une description binaire).
