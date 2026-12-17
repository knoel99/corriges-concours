# X MP — Informatique (option) 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Épreuve de quatre heures, sans calculatrice, intitulée « Ce polynôme est-il positif ? ». Les 24 questions construisent successivement une arithmétique de grands entiers, des nombres dyadiques et des listes à deux bouts. Ces structures servent à certifier la positivité au sens large d'un polynôme sur un intervalle à l'aide de ses coefficients de Bernstein. **Langage choisi · Caml (syntaxe OCaml).**

## Partie I — Grands entiers

### Q1

#### Solution

La valeur représentée par `chiffre :: n` est le chiffre ajouté à la valeur de `n` multipliée par la base. Le zéro est représenté par la liste vide. Un zéro de tête est permis dès que la suite est non vide, puisque la tête est le chiffre de poids faible.

```ocaml
let base = 10_000

type nat = int list

let echouer message = failwith message

let cons_nat c (n : nat) : nat =
  match n with
  | [] when c = 0 -> []
  | _ -> c :: n
```

### Q2

#### Solution

À chaque rang, on effectue la division euclidienne de la somme des deux chiffres et de la retenue par `base`. Le total est au plus `2 * base - 1`, donc la nouvelle retenue vaut 0 ou 1 et le calcul tient dans un entier machine. Un chiffre manquant vaut zéro. La décomposition euclidienne justifie par récurrence la somme calculée, et `cons_nat` conserve la forme canonique.

```ocaml
let add_nat (n1 : nat) (n2 : nat) : nat =
  let rec ajouter retenue l1 l2 =
    match l1, l2 with
    | [], [] -> cons_nat retenue []
    | a :: suite, [] | [], a :: suite ->
        let somme = a + retenue in
        let haut = ajouter (somme / base) suite [] in
        cons_nat (somme mod base) haut
    | a :: suite1, b :: suite2 ->
        let somme = a + b + retenue in
        let haut = ajouter (somme / base) suite1 suite2 in
        cons_nat (somme mod base) haut
  in
  ajouter 0 n1 n2
```

### Q3

#### Solution

Une liste canonique non vide représente un entier strictement positif. Lorsque les deux listes sont non vides, une différence d'au moins une unité entre les entiers représentés par les queues pèse au moins `base` dans les entiers complets. Elle l'emporte donc sur la différence des chiffres de tête, dont la valeur absolue est au plus `base - 1`. On compare les têtes si les queues représentent le même entier.

```ocaml
let rec cmp_nat (n1 : nat) (n2 : nat) =
  match n1, n2 with
  | [], [] -> 0
  | [], _ :: _ -> -1
  | _ :: _, [] -> 1
  | a :: suite1, b :: suite2 ->
      let comparaison = cmp_nat suite1 suite2 in
      if comparaison <> 0 then comparaison
      else if a < b then -1
      else if a > b then 1
      else 0
```

### Q4

#### Solution

L'auxiliaire calcule la différence de ses deux arguments diminuée de l'emprunt, qui vaut 0 ou 1. Si le calcul au rang courant donne un entier négatif, on ajoute `base` au chiffre et on emprunte une unité au rang suivant. Le chiffre obtenu est dans l'intervalle requis, puisque la différence brute est comprise entre `-base` et `base - 1`. Sous l'hypothèse $n_1\ge n_2$, l'emprunt final est nul. `cons_nat` retire les zéros de poids fort.

```ocaml
let sous_nat (n1 : nat) (n2 : nat) : nat =
  let rec soustraire emprunt l1 l2 =
    match l1, l2 with
    | [], [] ->
        if emprunt = 0 then [] else echouer "Emprunt final"
    | [], _ :: _ -> echouer "Premier entier trop court"
    | a :: suite1, _ ->
        let c, suite2 =
          match l2 with
          | [] -> 0, []
          | c :: suite -> c, suite
        in
        let difference = a - c - emprunt in
        let chiffre, suivant =
          if difference < 0 then difference + base, 1
          else difference, 0
        in
        cons_nat chiffre (soustraire suivant suite1 suite2)
  in
  soustraire 0 n1 n2
```

### Q5

#### Solution

Soit $B$ la base. Pour une liste de tête $a$ et de queue représentant $u$, on divise d'abord $u$ par 2. Si $u=2q+r$, on obtient

$$a+Bu=2Bq+(a+Br).$$

Le quotient par 2 de $a+Br$ est le chiffre à placer devant le quotient de la queue, et son reste est celui de l'entier complet. Comme $B$ est paire, ce reste est aussi celui de $a$ par 2. La borne $a+Br\le 2B-1$ assure que le calcul est représentable et que le chiffre du quotient est strictement inférieur à $B$.

```ocaml
let rec div2_nat (n : nat) : nat * int =
  match n with
  | [] -> [], 0
  | c :: suite ->
      let quotient_haut, reste_haut = div2_nat suite in
      let valeur = c + base * reste_haut in
      cons_nat (valeur / 2) quotient_haut, valeur mod 2
```

### Q6

#### Solution

On change le signe en conservant la valeur absolue. Les deux signes du zéro sont autorisés.

```ocaml
type z = { signe : int; nat : nat }

let neg_z (entier : z) : z =
  { entier with signe = -entier.signe }
```

### Q7

#### Solution

Lorsque les signes coïncident, on additionne les valeurs absolues. Avec des signes opposés, on soustrait la plus petite valeur absolue de la plus grande et on retient le signe du terme de plus grande valeur absolue. En cas d'égalité avec des signes opposés, le résultat est le zéro de signe $1$.

```ocaml
let add_z (z1 : z) (z2 : z) : z =
  if z1.signe = z2.signe then
    { signe = z1.signe; nat = add_nat z1.nat z2.nat }
  else
    let comparaison = cmp_nat z1.nat z2.nat in
    if comparaison = 0 then
      { signe = 1; nat = [] }
    else if comparaison > 0 then
      { signe = z1.signe; nat = sous_nat z1.nat z2.nat }
    else
      { signe = z2.signe; nat = sous_nat z2.nat z1.nat }
```

### Q8

#### Solution

On double la valeur absolue $p$ fois et on conserve le signe. Le cas $p=0$ donne l'identité. Un zéro peut être renvoyé immédiatement.

```ocaml
let mul_puiss2_z p (entier : z) : z =
  let rec doubler puissance magnitude =
    if puissance = 0 then magnitude
    else doubler (puissance - 1) (add_nat magnitude magnitude)
  in
  if entier.nat = [] then entier
  else { entier with nat = doubler p entier.nat }
```

### Q9

#### Solution

On divise successivement la valeur absolue par 2 tant que le reste est nul. Après $p$ divisions exactes, la valeur absolue initiale est $2^p$ fois la valeur absolue courante. Le premier reste égal à 1 désigne donc la valeur absolue impaire cherchée. Chaque division exacte d'un entier strictement positif par 2 le fait décroître strictement, ce qui assure la terminaison.

```ocaml
let decomp_puiss2_z (entier : z) : z * int =
  if entier.nat = [] then echouer "Décomposition de zéro"
  else
    let rec extraire p magnitude =
      let quotient, reste = div2_nat magnitude in
      if reste = 1 then { entier with nat = magnitude }, p
      else extraire (p + 1) quotient
    in
    extraire 0 entier.nat
```

## Partie II — Nombres dyadiques

### Q10

#### Solution

On diminue l'exposant d'une unité lorsque la mantisse est non nulle. La mantisse garde sa valeur et vérifie toujours l'invariant. Un zéro peut être renvoyé tel quel.

```ocaml
type dya = { m : z; e : int }

let div2_dya (d : dya) : dya =
  if d.m.nat = [] then d
  else { d with e = d.e - 1 }
```

### Q11

#### Solution

On prend $e=\min(e_1,e_2)$ pour exposant commun. Les différences $e_i-e$ sont positives ou nulles. La mantisse provisoire $m$ est calculée par addition entière.

$$m=m_1\,2^{e_1-e}+m_2\,2^{e_2-e}.$$

Si $m$ est non nulle, on la décompose sous la forme $2^p u$ avec $u$ impair. On reporte ensuite $p$ sur l'exposant. Si cette somme est nulle, on choisit l'exposant zéro. Le cas d'un argument nul est traité directement.

```ocaml
let add_dya (d1 : dya) (d2 : dya) : dya =
  if d1.m.nat = [] then d2
  else if d2.m.nat = [] then d1
  else
    let exposant = min d1.e d2.e in
    let m1 = mul_puiss2_z (d1.e - exposant) d1.m in
    let m2 = mul_puiss2_z (d2.e - exposant) d2.m in
    let somme = add_z m1 m2 in
    if somme.nat = [] then { m = somme; e = 0 }
    else
      let impaire, puissance = decomp_puiss2_z somme in
      { m = impaire; e = exposant + puissance }
```

### Q12

#### Solution

On additionne le premier argument à l'opposé du second. Changer le signe d'une mantisse préserve l'invariant, et `add_dya` normalise le résultat.

```ocaml
let sous_dya (d1 : dya) (d2 : dya) : dya =
  let oppose = { d2 with m = neg_z d2.m } in
  add_dya d1 oppose
```

## Partie III — Listes à deux bouts

```ocaml
type ldb = { lg : int; g : dya list; ld : int; d : dya list }

let c = 3
let ldb_vide = { lg = 0; g = []; ld = 0; d = [] }
```

Le code des Q13 à Q18 convient pour toute constante $c\ge 2$. Le contenu de `l` est `l.g @ List.rev l.d`.

### Q13

#### Solution

Les deux longueurs étant exactes, le contenu est vide si et seulement si elles sont toutes deux nulles.

```ocaml
let ldb_est_vide l =
  l.lg = 0 && l.ld = 0
```

### Q14

#### Solution

Si `g` est non vide, sa tête est l'élément demandé. Si `g` est vide, l'invariant (2) impose $l_d\le 1$, donc `d` est un singleton sous la précondition de non-vacuité.

```ocaml
let premier_g l =
  match l.g, l.d with
  | x :: _, _ | [], [x] -> x
  | [], _ -> echouer "premier_g : LDB vide ou invalide"
```

### Q15

#### Solution

```ocaml
let inverse_ldb l =
  { lg = l.ld; g = l.d; ld = l.lg; d = l.g }
```

Le nouveau contenu `l.d @ List.rev l.g` est le miroir de `l.g @ List.rev l.d`. L'échange conserve l'exactitude des longueurs et permute les deux inégalités de (2). **Le coût est constant.**

### Q16

#### Solution

Pour $a\ge 2$, l'inégalité $a\le cb+1$ équivaut à $a-2<cb$. On peut alors tester $\lfloor(a-2)/c\rfloor<b$. Pour $a\le1$, elle est automatique. Ce test évite de calculer le produit $cb$.

```ocaml
let invariant_ldb l =
  let respecte a b =
    a <= 1 || (a - 2) / c < b
  in
  if respecte l.lg l.ld && respecte l.ld l.lg then
    l
  else
    let longueur = l.lg + l.ld in
    let lg = longueur / 2 in
    let ordre = l.g @ List.rev l.d in
    let rec couper reste prefixe_inverse suite =
      if reste = 0 then
        List.rev prefixe_inverse, suite
      else
        match suite with
        | x :: xs -> couper (reste - 1) (x :: prefixe_inverse) xs
        | [] -> echouer "invariant_ldb : longueurs incohérentes"
    in
    let g, droite = couper lg [] ordre in
    { lg; g; ld = longueur - lg; d = List.rev droite }
```

Le découpage préserve le contenu, les nouvelles longueurs sont exactes et diffèrent d'au plus une unité, ce qui implique (2). **Le coût est constant avec (2) et linéaire en la longueur lors d'un rééquilibrage.**

### Q17

#### Solution

```ocaml
let ajoute_g x l =
  invariant_ldb { l with lg = l.lg + 1; g = x :: l.g }
```

La liste gauche reçoit `x` en tête et sa longueur augmente d'une unité. Le rééquilibrage éventuel rétablit (2) en conservant ce contenu.

### Q18

#### Solution

Si `g` est non vide, on retire sa tête, on décrémente son compteur et on rééquilibre. Si `g` est vide, la LDB est un singleton porté par `d`, comme en Q14. Les opérations à droite se déduisent des opérations à gauche par passage au miroir.

```ocaml
let enleve_g l =
  match l.g, l.d with
  | _ :: suite, _ ->
      invariant_ldb { l with lg = l.lg - 1; g = suite }
  | [], [_] -> ldb_vide
  | [], _ -> echouer "enleve_g : LDB vide ou invalide"

let ajoute_d x l = inverse_ldb (ajoute_g x (inverse_ldb l))
let premier_d l = premier_g (inverse_ldb l)
let enleve_d l = inverse_ldb (enleve_g (inverse_ldb l))
```

### Q19

#### Solution

Pour $c=3$, entre deux rééquilibrages, la droite garde une longueur $b$ et seule l'inégalité sur la gauche peut devenir fausse. Le premier dépassement survient à gauche pour une longueur $3b+2$, donc à une longueur totale $4b+2$. Tous les rééquilibrages interviennent ainsi à longueur paire, le premier à la longueur $2$.

Si $r_j$ est la longueur au $j$-ième rééquilibrage, la droite contient ensuite $r_j/2$ éléments. On obtient

$$r_{j+1}=2r_j+2.$$

Si $r_k$ est le dernier rééquilibrage avant ou à la longueur $N$, alors $r_j\le 2^{-(k-j)}r_k$. La somme des longueurs de rééquilibrage est bornée par $2r_k$, donc par $2N$. Sans rééquilibrage, cette somme est nulle.

Avec les $N$ coûts de base constants et les surcoûts de rééquilibrage, le coût total vaut $\Theta(N)$. **Le coût moyen par ajout est $\Theta(1)$ pour $N\ge 1$.**

## Partie IV — Polynômes de Bernstein

### Q20

#### Solution

La formule suivante résulte de la récurrence définissant les $B_i^k$. Elle vaut pour $k=0$. Au passage de $k-1$ à $k$, chacun des deux termes de la récurrence est un multiple de $X^i(1-X)^{k-i}$ et la relation de Pascal donne le coefficient, y compris aux bords où l'un des termes est nul.

$$B_i^k(X)=\binom{k}{i}X^i(1-X)^{k-i}.$$

Chaque $B_i^k(x)$ est positif ou nul sur $[0,1]$. Il en est donc de même de $I(p)(x)$ si tous les $d_i$ sont positifs ou nuls. Le polynôme vide correspond à la somme nulle.

Pour $p=\langle 2;-1;2\rangle$, le développement en degré 2 donne

$$I(p)(x)=2(1-x)^2-2x(1-x)+2x^2.$$

$$I(p)(x)=6\left(x-\tfrac12\right)^2+\tfrac12.$$

**La réciproque est fausse.** Le coefficient médian vaut $-1$, alors que $I(p)$ est strictement positif sur l'intervalle.

### Q21

#### Solution

Les deux listes raffinées ont tous leurs coefficients positifs. Par Q20, leurs polynômes sont positifs ou nuls sur $[0,1]$. Par (3), le raffinement gauche certifie la positivité de $I(p)$ sur $[0,\tfrac12]$. Par (4), le raffinement droit la certifie sur $[\tfrac12,1]$. L'union des deux intervalles est $[0,1]$.

Les coefficients raffinés valent tous au moins $1/2$. Comme $B_0^2+B_1^2+B_2^2=1$, leur retrancher $1/2$ revient à soustraire $1/2$ au polynôme raffiné.

Le même raisonnement donne donc, pour tout $x$ de $[0,1]$, le minorant suivant.

$$\boxed{I(p)(x)\ge\tfrac12}$$

### Q22

#### Solution

On teste les coefficients avant de consulter le budget, de sorte qu'un certificat soit encore accepté au dernier niveau. Les deux listes internes contiennent tous les coefficients. Un dyadique est positif ou nul si sa mantisse est nulle ou de signe $+1$.

```ocaml
type poly = ldb

let test_pos (p : poly) =
  let coefficient_non_negatif d =
    d.m.nat = [] || d.m.signe = 1
  in
  let coefficients_non_negatifs p =
    List.for_all coefficient_non_negatif p.g
    && List.for_all coefficient_non_negatif p.d
  in
  let rec tester profondeur p =
    if coefficients_non_negatifs p then true
    else if profondeur = 0 then false
    else
      tester (profondeur - 1) (raffine_g p)
      && tester (profondeur - 1) (raffine_d p)
  in
  tester 12 p
```

La profondeur maximale choisie est 12 et chaque appel récursif diminue le budget d'une unité, ce qui assure la terminaison. Par récurrence sur le budget, un résultat vrai est correct. Il provient soit du test de Q20, soit de deux résultats vrais sur les raffinements, qui certifient les deux moitiés de l'intervalle comme en Q21. **Un résultat faux signifie que le test n'a pas obtenu de certificat.**

### Q23

#### Solution

À taille $k$ fixée, l'interprétation $I$ est injective sur les suites de coefficients.

En effet, considérons une combinaison linéaire des $B_i^k$ dont le premier coefficient non nul est celui d'indice $j$. Par la formule de Q20, le terme en $X^j$ a pour coefficient $d_j\binom{k}{j}$, qui est non nul. L'injectivité est immédiate pour la taille $-1$.

La multiplication $c\cdot p$ multiplie chaque coefficient par $c$, si bien que $I(c\cdot p)=cI(p)$. Pour $x$ réel, les deux identités de raffinement donnent

$$I(\operatorname{raffine}_g(c\cdot p))(x)=c\,I(p)(x/2).$$

$$I(\operatorname{raffine}_g(c\cdot p))(x)=I(c\cdot\operatorname{raffine}_g p)(x).$$

$$I(\operatorname{raffine}_d(c\cdot p))(x)=c\,I(p)(\tfrac12+x/2).$$

$$I(\operatorname{raffine}_d(c\cdot p))(x)=I(c\cdot\operatorname{raffine}_d p)(x).$$

Les tailles étant conservées, l'injectivité s'applique aux deux paires. Les égalités portent sur le contenu des LDB.

$$\boxed{\operatorname{raffine}_g(c\cdot p)=c\cdot\operatorname{raffine}_g p}$$

$$\boxed{\operatorname{raffine}_d(c\cdot p)=c\cdot\operatorname{raffine}_d p}$$

### Q24

#### Solution

Avec $p=\langle1;-2;4\rangle$, la formule de Q20 donne

$$I(p)(x)=(1-3x)^2.$$

Ce polynôme est positif ou nul sur $[0,1]$. L'identité (3) donne le polynôme $(1-3x/2)^2$ pour le raffinement gauche. En développant le carré dans la base de Bernstein de degré 2, on obtient

$$\operatorname{raffine}_g p=\langle1;-\tfrac12;\tfrac14\rangle.$$

En effet, le triplet donne $(1-x)^2-x(1-x)+x^2/4$, soit le carré voulu, et Q23 établit l'unicité à cette taille.

Dans l'arbre de décomposition, suivons les arêtes gauche, droite, gauche, droite, etc. Notons $p_j$ le polynôme à la profondeur $j$ sur ce chemin. L'identité admise et l'homogénéité de Q23 donnent, par récurrence,

$$p_{2r}=16^{-r}p.$$

$$p_{2r+1}=16^{-r}\operatorname{raffine}_g p.$$

Dans les deux cas, le coefficient médian est strictement négatif. À chaque niveau du chemin, le test des coefficients échoue. Si la racine était acceptée, la conjonction obligerait à accepter chaque nœud suivant de ce chemin jusqu'à la profondeur limite, où l'absence de certificat impose un retour faux. **Le test renvoie faux pour toute profondeur maximale, bien que le polynôme soit positif ou nul sur l'intervalle.**

## Bilan

L'arithmétique exacte maintient les formes canoniques des naturels et des dyadiques. Les listes à deux bouts donnent un coût total linéaire pour la suite d'insertions étudiée. En base de Bernstein, des coefficients tous positifs ou nuls certifient la positivité. Le raffinement applique ce test aux sous-intervalles, et le chemin de Q24 établit l'incomplétude de la méthode.
