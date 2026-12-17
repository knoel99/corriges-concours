# X MP — Informatique (option) 2009 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Elle étudie une méthode de preuve de la positivité d'un polynôme sur $[0,1]$. Les 24 questions construisent les outils nécessaires, des entiers exacts jusqu'au découpage de l'intervalle. **Langage choisi** · Caml, avec la syntaxe d'OCaml pour les déclarations de types.

- **I. Grands entiers (Q1 à Q9)** — listes de chiffres, retenues, comparaison, puis passage des naturels aux entiers signés.
- **II. Nombres dyadiques (Q10 à Q12)** — mantisse et exposant entier, mise en facteur d'une puissance de deux et normalisation.
- **III. Listes à deux bouts (Q13 à Q19)** — représentation par deux listes, invariant d'équilibre et coût amorti.
- **IV. Polynômes de Bernstein (Q20 à Q24)** — certificat par le signe des coefficients, subdivision en deux et exemple où la preuve échoue à toute profondeur.

Les premières questions sur les constructeurs, le signe, l'exposant et les extrémités des listes sont courtes. Il est utile de garder du temps pour justifier la propagation des retenues en partie I, compter les rééquilibrages en Q19 et exhiber en Q24 une branche qui persiste à toute profondeur. Les parties se lisent séparément en reprenant au besoin les interfaces déjà données. Chercher chaque question avant d'ouvrir son indication, puis refaire le raisonnement avant de lire la solution.

## Partie I — Grands entiers

La liste code un entier en commençant par le chiffre des unités. La valeur d'une liste construite par `c :: suite` est donc $c+bN$, où $b$ désigne `base` et $N$ la valeur de `suite`. Les preuves suivent cette décomposition et s'appuient sur la division euclidienne et la récurrence sur les listes.

### Q1

> [!INDICATION]
> Regardez ce que devient le dernier chiffre quand on ajoute une tête à une liste vide, puis à une liste non vide.

#### Solution

```ocaml
let base = 10_000

type nat = int list

let echouer message = failwith message

let cons_nat c (n : nat) : nat =
  match n with
  | [] when c = 0 -> []
  | _ -> c :: n
```

Si `n` est non vide, le dernier chiffre de `c :: n` est celui de `n`. Le chiffre ajouté $c$ est autorisé par le contrat de la fonction. Si `n` est vide, `c` représente à lui seul la valeur recherchée, et le test traite le cas où cette valeur vaut zéro. **Le résultat représente $c+bN$ sous forme canonique.**

> [!METHODE]
> Centraliser la construction dans une fonction qui connaît l'invariant. L'addition, la soustraction et la division pourront alors reconstruire leur résultat chiffre par chiffre, même lorsque les chiffres de poids fort disparaissent.

### Q2

> [!INDICATION]
> Procédez comme pour une addition posée en suivant l'ordre dans lequel les chiffres sont stockés.

> [!INDICATION]
> Écrivez le contrat d'un appel qui reçoit une retenue. Examinez ce qu'il doit encore produire quand les deux listes sont épuisées.

#### Solution

On utilise `ajouter r n1 n2`, qui représente la somme des valeurs des deux listes augmentée de la retenue $r$. À chaque étape, le reste modulo $b$ donne le chiffre à construire et le quotient par $b$ donne la retenue du rang suivant. Une liste épuisée fournit un chiffre nul tant que l'autre se poursuit.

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

La somme locale $s$ est comprise entre $0$ et $2b-1$ et tient donc dans un entier machine. Le quotient appartient à $\{0,1\}$, ce qui conserve l'hypothèse sur la retenue d'un appel à l'autre. L'identité de division euclidienne justifie la reconstruction par `cons_nat`.

$$s=(s\bmod b)+b\left\lfloor\frac{s}{b}\right\rfloor$$

Quand les deux listes sont vides, la retenue contient exactement ce qu'il reste à écrire. Chaque appel consomme au moins un chiffre, donc la fonction termine. Avec la retenue initiale nulle, **`add_nat` représente la somme et préserve l'invariant.**

> [!PIEGE]
> La fin des deux listes peut laisser une retenue. En base dix, l'addition de `[9; 9]` et `[1]` doit produire `[0; 0; 1]`.

### Q3

> [!INDICATION]
> Demandez-vous quel chiffre départage deux listes quand leurs chiffres de poids fort diffèrent.

> [!INDICATION]
> Décomposez la différence des valeurs en une différence des têtes et un multiple de la base provenant des queues.

#### Solution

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

Une liste non vide canonique représente un entier strictement positif. Si les deux listes sont non vides, notons $a_1$ et $a_2$ leurs chiffres de tête. Les valeurs de leurs queues sont $U$ et $V$. La différence des nombres représentés vaut

$$N_1-N_2=b(U-V)+(a_1-a_2).$$

Lorsque les queues représentent des valeurs différentes, le premier terme a une valeur absolue d'au moins $b$ et le second d'au plus $b-1$. La comparaison des têtes intervient donc seulement lorsque les queues représentent le même entier. **La fonction renvoie exactement le signe de $N_1-N_2$.**

> [!METHODE]
> La structure des listes donne accès aux poids faibles. Pour exploiter en priorité les poids forts, descendre par appels récursifs et utiliser les têtes à la remontée.

### Q4

> [!INDICATION]
> Reprenez la démarche de l'addition posée en prenant une retenue qui représente une unité empruntée.

> [!INDICATION]
> Si la différence locale est négative, cherchez un chiffre dans l'intervalle autorisé en ajoutant la base. Déterminez ce que l'appel récursif doit alors soustraire.

#### Solution

Soient $a$ et $c$ les chiffres courants, et $r$ l'emprunt reçu. Le naturel passé en premier a au moins autant de chiffres que le second, par l'invariant et l'ordre des valeurs. On traite donc une liste de droite épuisée comme une suite de chiffres nuls. Posons

$$t=a-c-r.$$

Si $t$ est négatif, on choisit le chiffre $t+b$ et on transmet un emprunt de $1$. Sinon, le chiffre est $t$ et l'emprunt suivant est nul. En notant $u$ le chiffre et $r'$ le nouvel emprunt, ces deux cas réalisent

$$t=u-br'.$$

Pour des queues de valeurs $U$ et $V$, la différence à représenter devient ainsi $u+b(U-V-r')$. Si cette différence est positive ou nulle, $U-V-r'$ l'est aussi, puisque $0\le u<b$. L'appel récursif respecte donc son contrat.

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

L'emprunt final est impossible puisque l'invariant de l'auxiliaire garantit une différence positive ou nulle. La valeur locale $t$ est entre $-b$ et $b-1$, si bien que tous les calculs tiennent en machine et que `chiffre` est dans l'intervalle autorisé. **`sous_nat` représente $N_1-N_2$ sous forme canonique.**

> [!PIEGE]
> En base dix, `[0; 0; 1]` moins `[1]` donne `[9; 9]`. Le zéro de poids fort disparaît lors de la reconstruction, exactement comme tous les chiffres si les deux nombres sont égaux.

### Q5

> [!INDICATION]
> Dans quel ordre examine-t-on les chiffres lors d'une division posée ? Comparez cet ordre à celui de la liste.

> [!INDICATION]
> Décomposez la valeur de la queue en deux fois son quotient et son reste. Insérez cette décomposition dans $N=c+bU$, où $U$ est la valeur de la queue.

#### Solution

On divise d'abord par deux la valeur $U$ de la queue. Si cette division fournit le quotient $q$ et le reste $r$, la valeur entière peut s'écrire

$$N=2bq+(c+br).$$

Le calcul local porte sur $v=c+br$. Son quotient par $2$ est le chiffre de poids faible du quotient de $N$ par $2$. Son reste est le reste de la division de $N$.

Comme $v$ est compris entre $0$ et $2b-1$, le calcul de cette valeur se fait en machine et son quotient est bien un chiffre.

```ocaml
let rec div2_nat (n : nat) : nat * int =
  match n with
  | [] -> [], 0
  | c :: suite ->
      let quotient_haut, reste_haut = div2_nat suite in
      let valeur = c + base * reste_haut in
      cons_nat (valeur / 2) quotient_haut, valeur mod 2
```

La branche vide renvoie le quotient et le reste de zéro, et `cons_nat` rétablit la forme canonique si le quotient perd un chiffre. **Le résultat est le couple quotient, reste de la division euclidienne par deux.** La base paire garantit en particulier que le reste de la division est la parité du chiffre d'unités pour une liste non vide.

> [!METHODE]
> Distinguer les deux sens de propagation. Une retenue d'addition va des unités vers les poids forts, alors qu'un reste de division revient des poids forts vers les unités.

### Q6

> [!INDICATION]
> Relisez le rôle des deux champs du type `z`. Lequel représente une quantité conservée par opposition ?

#### Solution

```ocaml
type z = { signe : int; nat : nat }

let neg_z (entier : z) : z =
  { entier with signe = -entier.signe }
```

L'opération conserve la magnitude et transforme un signe autorisé en l'autre signe autorisé. Si la magnitude est vide, le nouvel enregistrement représente encore zéro. **La valeur représentée est l'opposé de celle de l'entrée.**

### Q7

> [!INDICATION]
> Séparez les cas suivant les signes, puis ramenez chaque calcul aux opérations sur les valeurs absolues.

> [!INDICATION]
> Quand les signes diffèrent, utilisez Q3 pour que la soustraction respecte sa précondition.

#### Solution

Si les signes coïncident, le signe commun se met en facteur. Sinon, on compare les magnitudes avant la soustraction. La magnitude finale est la plus grande diminuée de la plus petite, et le signe est celui du terme de plus grande magnitude. En cas d'égalité, les deux termes s'annulent et on peut choisir le signe $1$.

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

Ces opérations sur les listes rendent une magnitude canonique. Si l'un des entiers est nul, sa magnitude vide intervient comme une valeur absolue nulle dans chacune des branches. **La somme est correcte pour les deux représentations du zéro.**

> [!PIEGE]
> Pour reconnaître la valeur zéro, tester la magnitude vide. Le signe seul peut être négatif alors que la valeur vaut zéro.

### Q8

> [!INDICATION]
> Ramenez l'exposant $p$ à un nombre de répétitions d'une opération déjà disponible.

#### Solution

```ocaml
let mul_puiss2_z p (entier : z) : z =
  let rec doubler puissance magnitude =
    if puissance = 0 then magnitude
    else doubler (puissance - 1) (add_nat magnitude magnitude)
  in
  if entier.nat = [] then entier
  else { entier with nat = doubler p entier.nat }
```

La multiplication par $2^p$ conserve le signe de tout entier non nul. Après $j$ itérations de l'auxiliaire, sa magnitude représente $2^j$ fois la magnitude de départ, et son compteur vaut $p-j$. Cette relation se maintient grâce à `add_nat`, qui rend à chaque fois une liste canonique.

Le compteur atteint zéro après $p$ étapes, y compris le cas $p=0$. **Le résultat représente $2^p z$.**

> [!PIEGE]
> Ajouter un zéro en tête de la liste revient à multiplier par la base. La base de calcul est paire, et elle peut être différente de deux.

### Q9

> [!INDICATION]
> Reprenez la division euclidienne de Q5 et interprétez le reste comme un test de parité.

> [!INDICATION]
> Pendant les divisions exactes, suivez le lien entre la valeur courante, la valeur initiale et le nombre de divisions réussies.

#### Solution

Une magnitude paire non nulle peut être remplacée par sa moitié en augmentant l'exposant. La première magnitude impaire rencontrée donne la magnitude de $u$. Son signe est celui de l'entrée.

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

Pour une magnitude courante $M$ et un compteur $p$, l'invariant est

$$|z|=2^p M.$$

Si le reste est nul, $M$ est pair et strictement positif. Son quotient est donc strictement positif et strictement inférieur à $M$. Le processus termine, et le dernier reste vaut $1$. **Le couple rendu vérifie $z=2^p u$ avec $u$ impair.** L'imparité garantit que l'exposant est maximal et l'énoncé suppose qu'il tient en machine.

> [!PIEGE]
> La division qui donne un reste égal à $1$ sert seulement à reconnaître l'imparité. À cette étape il faut renvoyer la magnitude courante, celle que l'on vient de tester.

## Partie II — Nombres dyadiques

Un dyadique se lit sous la forme $m2^e$. Pour les valeurs non nulles, l'exigence d'une mantisse impaire fixe la puissance de deux qui doit figurer dans l'exposant. La partie I fournit l'arithmétique exacte pour déplacer des facteurs $2$ entre la mantisse et l'exposant.

### Q10

> [!INDICATION]
> Réécrivez le facteur $1/2$ comme une puissance de deux et combinez les puissances.

#### Solution

```ocaml
type dya = { m : z; e : int }

let div2_dya (d : dya) : dya =
  if d.m.nat = [] then d
  else { d with e = d.e - 1 }
```

Pour une mantisse non nulle, diminuer l'exposant d'une unité divise bien la valeur par deux et conserve la mantisse impaire. Le cas nul rend une représentation possible de zéro, qui est son propre quotient. **La division modifie au plus un exposant et se fait en temps constant.**

### Q11

> [!INDICATION]
> Pour additionner deux mantisses par `add_z`, il faut d'abord donner la même valeur à leurs unités. Mettez une puissance de deux en facteur.

> [!INDICATION]
> Choisissez l'exposant commun qui permet d'utiliser seulement des puissances de deux entières dans les mantisses. Examinez ce que devient l'invariant une fois la somme effectuée.

#### Solution

On pose $e=\min(e_1,e_2)$. Les deux écarts $e_i-e$ sont positifs ou nuls et, selon l'hypothèse de l'énoncé sur les exposants, représentables en machine. Les mantisses alignées sont donc des entiers. La formule est

$$m_1 2^{e_1}+m_2 2^{e_2}=\bigl(m_1 2^{e_1-e}+m_2 2^{e_2-e}\bigr)2^e.$$

La somme entière entre parenthèses peut être paire. Si elle est non nulle, Q9 extrait la puissance de deux qui la divise et l'ajoute à l'exposant. Si elle est nulle, on choisit l'exposant zéro. Traiter au début les entrées nulles évite de tenir compte de leurs exposants, qui sont arbitraires.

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

Par exemple, $3\cdot 2^{-2}$ et $1\cdot 2^{-2}$ ont déjà le même exposant. Leur somme donne d'abord la mantisse $4$ avec l'exposant $-2$. On obtient finalement la mantisse $1$ et l'exposant $0$. **La valeur est conservée lors de la normalisation et la mantisse finale est nulle ou impaire.**

> [!METHODE]
> Pour additionner deux nombres sous forme mantisse-exposant, distinguer l'alignement, le calcul sur les entiers et la remise sous forme normalisée. Ici, aligner sur le plus petit exposant évite toute perte de précision.

### Q12

> [!INDICATION]
> Quel changement permet de ramener une soustraction à une addition déjà écrite ? Vérifiez qu'il préserve le contrat du type `dya`.

#### Solution

```ocaml
let sous_dya (d1 : dya) (d2 : dya) : dya =
  let oppose = { d2 with m = neg_z d2.m } in
  add_dya d1 oppose
```

La négation de la mantisse conserve son imparité si elle était impaire et conserve sa nullité si elle était nulle. L'enregistrement `oppose` vérifie donc l'invariant avant l'appel à `add_dya`. Cet appel prend aussi en charge la normalisation, notamment lorsque les deux valeurs se compensent. **Le résultat représente la différence exacte $d_1-d_2$.**

## Partie III — Listes à deux bouts

Une liste chaînée permet d'accéder à sa tête en temps constant. La LDB utilise cette propriété aux deux extrémités grâce à deux listes rangées en sens opposés. Les compteurs évitent de parcourir les listes pour décider s'il faut les rééquilibrer.

```ocaml
type ldb = { lg : int; g : dya list; ld : int; d : dya list }

let c = 3
let ldb_vide = { lg = 0; g = []; ld = 0; d = [] }
```

Le code des Q13 à Q18 vaut pour tout choix de $c\ge2$. Le contenu de la LDB est obtenu en concaténant la liste gauche et le miroir de la liste droite. Dans le code, `@` désigne la concaténation.

### Q13

> [!INDICATION]
> Examinez ce que mesurent les deux compteurs de l'enregistrement.

#### Solution

L'invariant (1) garantit que les compteurs `lg` et `ld` donnent exactement les longueurs des deux listes. La concaténation est vide si et seulement si chaque liste est vide. On teste donc les deux compteurs en temps constant.

```ocaml
let ldb_est_vide l =
  l.lg = 0 && l.ld = 0
```

### Q14

> [!INDICATION]
> Examinez d'abord le cas où la liste gauche possède une tête. Si elle est vide, exploitez l'inégalité qui borne la longueur de la droite.

#### Solution

Si la liste gauche commence par $x$, le contenu de la LDB commence lui aussi par $x$. Quand cette liste est vide, on a $l_g=0$. La seconde inégalité de (2) donne alors $l_d\le 1$. Puisque la LDB est supposée non vide, la droite contient exactement un élément. Son ordre de rangement est sans effet dans ce cas.

```ocaml
let premier_g l =
  match l.g, l.d with
  | x :: _, _ | [], [x] -> x
  | [], _ -> echouer "premier_g : LDB vide ou invalide"
```

> [!METHODE]
> Appliquez l'invariant au cas limite avant de programmer la branche correspondante. Ici, la borne obtenue évite une recherche en fin de liste.

### Q15

> [!INDICATION]
> Le miroir d'une concaténation inverse l'ordre des deux morceaux. Appliquez cette propriété à la représentation de la LDB.

#### Solution

Notons $G$ et $D$ les deux listes en mémoire et $\operatorname{rev}$ l'opération miroir. Le contenu est $G\mathbin{@}\operatorname{rev}(D)$. Comme le miroir est une involution, le miroir du contenu s'écrit

$$\operatorname{rev}\bigl(G\mathbin{@}\operatorname{rev}(D)\bigr)=D\mathbin{@}\operatorname{rev}(G).$$

Il suffit d'échanger les listes et leurs compteurs. L'échange permute les deux inégalités de (2), donc l'invariant est conservé.

```ocaml
let inverse_ldb l =
  { lg = l.ld; g = l.d; ld = l.lg; d = l.g }
```

**Le coût est constant**, puisque l'on réutilise les deux listes existantes.

### Q16

> [!INDICATION]
> Séparez le test de l'invariant de la reconstruction et utilisez les longueurs mémorisées pour le test.

> [!INDICATION]
> Pour reconstruire, reconstituez l'ordre de lecture, coupez au milieu et examinez dans quel sens chaque morceau doit être rangé.

#### Solution

Pour tester $a\le cb+1$, le cas $a\le1$ est immédiat. Sinon, l'inégalité est équivalente à $a-2<cb$.

Comme $a-2\ge0$ et $c>0$, on peut faire la division entière et tester $\lfloor(a-2)/c\rfloor<b$. Cette formulation évite un dépassement de capacité dû au produit $cb$. On applique le même test aux deux inégalités.

Si l'une échoue, on construit la liste des éléments de gauche à droite. Avec $n$ éléments, on prend les $\lfloor n/2\rfloor$ premiers pour la liste gauche. Il reste $\lceil n/2\rceil$ éléments, à ranger en ordre inverse dans la liste droite. Dans l'auxiliaire de découpage, on accumule en ordre inverse les éléments déjà prélevés. Une fois le compte atteint, un seul renversement remet le préfixe en ordre.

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

Au retour, remettre la droite en ordre de lecture redonne le suffixe. La concaténation avec la gauche retrouve donc l'ordre logique initial. Les deux compteurs valent les longueurs des deux morceaux. Leur différence vaut au plus une unité, ce qui suffit pour satisfaire les deux inégalités puisque $c\ge2$.

Le test seul coûte $\Theta(1)$ et rend exactement son argument lorsqu'il réussit. La reconstruction combine un nombre constant d'opérations qui traversent chacune au plus $n$ cellules. Elle visite tous les éléments et coûte $\Theta(n)$.

> [!PIEGE]
> Ajouter chaque élément prélevé en fin de préfixe ferait reparcourir un préfixe de plus en plus long. L'accumulateur inversé permet un ajout en tête en temps constant, puis un seul renversement.

### Q17

> [!INDICATION]
> Modifiez d'abord la liste qui représente cette extrémité et le compteur associé. Examinez ensuite quel invariant pourrait nécessiter une réparation.

#### Solution

L'ajout en tête de la liste gauche réalise l'insertion à gauche dans l'ordre logique. L'incrément simultané de son compteur préserve (1). L'argument transmis à la fonction de rééquilibrage a donc des longueurs exactes, comme l'exige la précondition de Q16. Cette fonction conserve le nouveau contenu et garantit (2).

```ocaml
let ajoute_g x l =
  invariant_ldb { l with lg = l.lg + 1; g = x :: l.g }
```

### Q18

> [!INDICATION]
> Traitez séparément le cas où la gauche porte le premier élément et le cas limite étudié en Q14.

#### Solution

Lorsque la gauche est non vide, on retire sa tête et on diminue son compteur d'une unité. Le rééquilibrage éventuel intervient après le retrait et conserve le contenu ainsi obtenu. Si la gauche est vide, l'invariant (2) et la non-vacuité imposent que la droite soit un singleton. Le retrait donne alors la LDB vide.

```ocaml
let enleve_g l =
  match l.g, l.d with
  | _ :: suite, _ ->
      invariant_ldb { l with lg = l.lg - 1; g = suite }
  | [], [_] -> ldb_vide
  | [], _ -> echouer "enleve_g : LDB vide ou invalide"
```

Le miroir échange les deux extrémités. On peut donc mettre en œuvre les opérations symétriques à l'aide des fonctions précédentes. Lorsque l'on renvoie une LDB, le second miroir rétablit son orientation.

```ocaml
let ajoute_d x l = inverse_ldb (ajoute_g x (inverse_ldb l))
let premier_d l = premier_g (inverse_ldb l)
let enleve_d l = inverse_ldb (enleve_g (inverse_ldb l))
```

### Q19

> [!INDICATION]
> Pendant une série d'ajouts à gauche sans rééquilibrage, repérez quel compteur reste fixe et à quel moment la borne sur l'autre compteur est franchie.

> [!INDICATION]
> Écrivez une relation entre les longueurs de deux rééquilibrages successifs. Pour borner le coût, comparez les longueurs précédentes à celle du dernier rééquilibrage effectivement réalisé.

#### Solution

Entre deux rééquilibrages, notons $b$ le nombre d'éléments à droite. L'ajout d'un élément à gauche assouplit la borne sur la droite et risque de faire dépasser à gauche le seuil $3b+1$. Le premier dépassement intervient donc pour $3b+2$ éléments à gauche. Avec les $b$ éléments de droite, le rééquilibrage se fait à la longueur $4b+2$, toujours paire. Le processus part de deux listes vides, donc le premier rééquilibrage survient à la longueur $2$.

Soit $r_j$ la longueur au $j$-ième rééquilibrage. La longueur $r_j$ étant paire, le nouveau partage place exactement $r_j/2$ éléments à droite. Si la suite des ajouts atteint le prochain rééquilibrage, celui-ci se fait à la longueur

$$r_{j+1}=2r_j+2.$$

Par exemple, les premiers rééquilibrages surviennent aux longueurs $2$, $6$ et $14$. Si le dernier rééquilibrage atteint a lieu à la longueur $r_k$, chaque longueur précédente est au plus la moitié de la suivante. On obtient

$$r_1+\cdots+r_k\le 2r_k(1-2^{-k}).$$

Le facteur issu de la somme géométrique est inférieur à $2$, et $r_k\le N$. L'ensemble des rééquilibrages coûte donc $O(N)$. Les ajouts qui suivent le dernier rééquilibrage, jusqu'à la longueur $N$, ont uniquement leur coût constant. Si $N=1$, aucun rééquilibrage n'est déclenché et l'unique ajout coûte également un temps constant.

Les $N$ insertions ont chacune un coût de base constant, d'où une borne inférieure en $\Omega(N)$. Le coût total vaut $\Theta(N)$. **Le coût moyen est donc $\Theta(1)$ par ajout pour cette suite d'opérations.**

> [!METHODE]
> Une analyse amortie porte sur le coût total d'une suite d'opérations déterminée. Un ajout qui déclenche un rééquilibrage peut prendre un temps linéaire en la longueur courante. La borne moyenne résulte ici de l'espacement entre ces ajouts coûteux.

## Partie IV — Polynômes de Bernstein

Une LDB de $k+1$ nombres dyadiques fournit les coefficients dans la famille de Bernstein d'indice $k$. Le test de la Q20 s'applique directement à ces coefficients. En Q21 et Q22, les raffinements servent à refaire le test sur des sous-intervalles. Les Q23 et Q24 étudient ce que l'algorithme peut certifier même lorsque la profondeur autorisée augmente.

**Rappel de cours.** La récurrence de Pascal apparaît chaque fois que deux contributions voisines sont additionnées en passant d'un degré au suivant. Pour prouver qu'une famille de polynômes est libre, on peut regarder le premier monôme dont le coefficient pourrait être non nul dans une combinaison linéaire.

### Q20

> [!INDICATION]
> Pour un $x$ fixé dans l'intervalle, étudiez le signe des multiplicateurs dans la récurrence des polynômes de Bernstein.

> [!INDICATION]
> Pour le contre-exemple, écrivez les trois polynômes de la famille d'indice 2. Cherchez ensuite une forme canonique du trinôme obtenu.

#### Solution

Sur $[0,1]$, les multiplicateurs $1-x$ et $x$ sont positifs ou nuls. La valeur initiale $B_0^0$ est positive et les termes hors indices sont nuls. Une récurrence sur $k$ donne ainsi la positivité au sens large de tous les $B_i^k$ sur l'intervalle.

Si tous les $d_i$ sont positifs ou nuls, $I(p)$ est une somme de termes positifs ou nuls. Le polynôme vide donne la somme nulle.

On peut préciser l'expression des polynômes de Bernstein. Au rang $k=0$, la formule ci-dessous redonne $B_0^0$. Supposons-la au rang $k-1$. Le facteur $1-X$ du premier terme de la récurrence et le facteur $X$ du second conduisent tous deux à la puissance $X^i(1-X)^{k-i}$. Les coefficients binomiaux s'ajoutent selon la relation de Pascal. Aux deux bords, seul le terme d'indice admissible contribue.

$$B_i^k(X)=\binom{k}{i}X^i(1-X)^{k-i}.$$

En particulier, à l'indice 2, les trois polynômes sont $(1-X)^2$, $2X(1-X)$ et $X^2$, dans cet ordre. Pour $p=\langle2;-1;2\rangle$, le coefficient médian multiplie donc $2x(1-x)$.

$$I(p)(x)=2(1-x)^2-2x(1-x)+2x^2.$$

$$I(p)(x)=6\left(x-\tfrac12\right)^2+\tfrac12.$$

Le minimum vaut $1/2$ et est atteint pour $x=1/2$. **La réciproque est fausse, puisque le coefficient médian vaut $-1$ et que le polynôme est strictement positif.**

### Q21

> [!INDICATION]
> Appliquez le test de la Q20 à chaque liste raffinée. Déterminez les images de l'intervalle de départ par les deux changements de variable.

#### Solution

Écrivons $p=\langle2;-1;2\rangle$. Les coefficients de chaque liste raffinée étant positifs, Q20 donne deux certificats sur $[0,1]$ dans la variable $x$ du polynôme raffiné.

Pour le certificat gauche, on utilise (3). La division par deux envoie $[0,1]$ sur $[0,\tfrac12]$. Pour le droit, (4) utilise $\tfrac12+x/2$, qui parcourt $[\tfrac12,1]$.

La positivité au sens large est donc certifiée sur les deux moitiés.

On obtient même un minorant. Dans chaque liste raffinée, tous les coefficients valent au moins $1/2$. Par la formule de Q20, la somme $B_0^2+B_1^2+B_2^2$ est le polynôme $(1-X+X)^2$, soit 1.

En retranchant $1/2$ à chaque coefficient, on soustrait donc $1/2$ au polynôme. Les nouvelles listes ont des coefficients positifs ou nuls. On obtient donc, pour tout $y$ de $[0,1]$, le minorant suivant.

$$\boxed{I(p)(y)\ge\tfrac12}$$

Le raffinement fournit ainsi deux certificats là où le coefficient médian négatif empêchait d'appliquer le test direct à $p$.

> [!METHODE]
> Quand un changement de variable intervient dans un certificat, indiquez les bornes de l'intervalle dans la variable d'origine. C'est leur union qui permet de conclure.

### Q22

> [!INDICATION]
> Associez à chaque appel un budget de niveaux encore disponibles. Repérez le test que vous pouvez faire immédiatement, y compris au dernier niveau.

> [!INDICATION]
> Si ce test échoue et qu'il reste du budget, demandez-vous quelles garanties les résultats récursifs doivent fournir pour couvrir tout l'intervalle.

#### Solution

Le signe de $m\,2^e$ est celui de $m$, puisque $2^e$ est strictement positif. Le champ de signe n'est significatif que si la valeur absolue est non nulle. Le test doit donc accepter un zéro de signe $-1$ aussi bien qu'un zéro de signe $+1$.

On peut examiner les deux listes internes dans leur ordre de stockage. L'ordre des coefficients est sans effet sur le test « tous positifs ou nuls ». La LDB vide satisfait ce test, ce qui est cohérent avec la convention de la somme vide. Les deux fonctions de raffinement sont celles que l'énoncé autorise à appeler directement.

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

La profondeur maximale vaut ici 12, en comptant la racine à la profondeur zéro. Même avec un budget nul, l'appel examine les coefficients avant de conclure. S'il faut subdiviser, le budget décroît de un et deux appels au plus sont effectués. L'arbre effectivement exploré est donc fini.

Pour démontrer la correction d'un retour vrai, raisonnons par récurrence sur le budget. Au niveau de budget nul, seul le test direct peut réussir, et Q20 en établit la correction. Avec un budget positif, ce test peut encore réussir. Sinon, il faut que les deux appels sur les raffinements réussissent. L'hypothèse de récurrence donne un certificat pour chacun, et le raisonnement de Q21 les transporte aux deux demi-intervalles du polynôme courant. On obtient ainsi un certificat pour l'intervalle entier.

> [!PIEGE]
> Un coefficient négatif bloque le certificat direct. Q20 montre qu'il peut apparaître même pour un polynôme partout strictement positif. Un retour faux après épuisement du budget représente donc un échec de la preuve.

### Q23

> [!INDICATION]
> Interprétez les deux membres de chaque égalité comme des polynômes. Utilisez (3) et (4), puis cherchez sous quelle condition cette comparaison permet de retrouver les coefficients.

> [!INDICATION]
> Dans une combinaison de polynômes de Bernstein, examinez le terme de plus bas degré fourni par le premier coefficient non nul.

#### Solution

Fixons une taille $k\ge0$. Soit une combinaison à coefficients $d_i$ dont au moins un coefficient est non nul, et soit $j$ le plus petit indice pour lequel $d_j\ne0$.

Dans $B_i^k$, le facteur $X^i$ fixe le premier degré possible. Ainsi les indices $i>j$ ne contribuent pas au terme de degré $j$. Le facteur $(1-X)^{k-j}$ a pour terme constant 1.

La contribution de $B_j^k$ au coefficient de $X^j$ vaut donc $d_j\binom{k}{j}$, qui est non nulle. La combinaison ne peut être identiquement nulle.

Ainsi, deux suites de même taille interprétées comme le même polynôme ont les mêmes coefficients. Pour la taille $-1$, la liste vide est la seule suite. Cette unicité concerne les valeurs dyadiques et l'ordre logique de la LDB.

Multiplier chaque coefficient par $c$ revient, après interprétation, à multiplier le polynôme par $c$. L'identité (3) donne

$$I(\operatorname{raffine}_g(c\cdot p))(x)=c\,I(p)(x/2).$$

Appliquée à $p$ puis multipliée par $c$, la même identité donne

$$I(c\cdot\operatorname{raffine}_g p)(x)=c\,I(p)(x/2).$$

Pour le côté droit, le raisonnement utilise (4) avec l'autre changement de variable.

$$I(\operatorname{raffine}_d(c\cdot p))(x)=c\,I(p)(\tfrac12+x/2).$$

$$I(c\cdot\operatorname{raffine}_d p)(x)=c\,I(p)(\tfrac12+x/2).$$

Dans chaque cas, les deux suites comparées ont la taille de $p$. L'injectivité à taille fixée donne les deux égalités, y compris lorsque $c=0$.

$$\boxed{\operatorname{raffine}_g(c\cdot p)=c\cdot\operatorname{raffine}_g p}$$

$$\boxed{\operatorname{raffine}_d(c\cdot p)=c\cdot\operatorname{raffine}_d p}$$

> [!METHODE]
> Pour remonter d'une égalité entre objets mathématiques à une égalité entre leurs coefficients, précisez la famille et la taille à laquelle vous travaillez. Par exemple, les suites $\langle1\rangle$ et $\langle1;1\rangle$ représentent toutes deux le polynôme constant 1, à deux tailles différentes.

### Q24

> [!INDICATION]
> Développez le polynôme associé à la liste proposée et cherchez à écrire le résultat sous forme d'un carré.

> [!INDICATION]
> L'identité admise décrit deux arêtes successives dans l'arbre des raffinements. Servez-vous de l'homogénéité pour les répéter. Examinez aussi ce qui se passe au nœud intermédiaire.

#### Solution

Pour $p=\langle1;-2;4\rangle$, Q20 donne

$$I(p)(x)=(1-x)^2-4x(1-x)+4x^2.$$

$$I(p)(x)=(1-3x)^2.$$

Le polynôme est donc positif ou nul sur $[0,1]$ et s'annule en $x=1/3$. Le test direct échoue à la racine, puisque le coefficient médian de $p$ est négatif.

Pour étudier le premier raffinement gauche, on utilise (3), puis on réécrit le terme du premier degré dans le carré avec les trois polynômes de Bernstein de degré 2. L'écriture $1-3x/2=(1-x)-x/2$ permet de reconnaître immédiatement ces trois termes.

$$I(\operatorname{raffine}_g p)(x)=(1-\tfrac32x)^2.$$

$$I(\operatorname{raffine}_g p)(x)=(1-x)^2-x(1-x)+\tfrac14x^2.$$

Le terme croisé est $-\tfrac12$ fois $B_1^2(x)$. Par l'unicité établie en Q23, on obtient

$$\operatorname{raffine}_g p=\langle1;-\tfrac12;\tfrac14\rangle.$$

Considérons la branche qui alterne l'arête gauche et l'arête droite, en commençant à gauche. Si son nœud de profondeur $2r$ contient $16^{-r}p$, son fils gauche contient $16^{-r}\operatorname{raffine}_g p$ par Q23. Après l'arête droite, l'homogénéité et l'identité admise redonnent $p$ multiplié par $16^{-(r+1)}$. En partant de la racine, on obtient donc les listes suivantes le long de la branche.

$$p_{2r}=16^{-r}p.$$

$$p_{2r+1}=16^{-r}\operatorname{raffine}_g p.$$

Le facteur $16^{-r}$ est toujours strictement positif. Le coefficient médian reste donc négatif aux niveaux pairs comme aux niveaux impairs. Pour une profondeur maximale quelconque, supposons que le test accepte la racine. Puisque le test direct échoue à chacun des nœuds de cette branche, la conjonction impose l'acceptation du nœud suivant tant que le budget le permet. Au dernier nœud, le budget est nul et le test direct échoue encore. C'est une contradiction. Cet argument vaut même si l'évaluation s'arrête plus tôt parce qu'une autre branche échoue.

**Le polynôme est positif ou nul sur l'intervalle, pourtant le test renvoie faux à toute profondeur maximale.**

> [!METHODE]
> Une liste de coefficients tous positifs ou nuls, dont au moins un est strictement positif, donne un polynôme strictement positif à l'intérieur de l'intervalle, car chaque $B_i^k$ y est strictement positif. Un zéro intérieur explique ici la persistance de l'échec. Le point $1/3$ n'est jamais une extrémité après une subdivision en moitiés, car toutes les extrémités obtenues sont dyadiques.

## Bilan

- Pour une arithmétique sur listes de chiffres, gardez en tête le sens de stockage. La retenue de l'addition et l'emprunt de la soustraction vont vers les poids forts, tandis que le reste transmis lors d'une division par 2 vient des poids forts.
- Pour additionner deux dyadiques, choisissez un exposant commun avant de calculer la somme entière, puis extrayez les puissances de 2 de la mantisse non nulle. Traitez le zéro par sa valeur absolue.
- Pour une structure munie de compteurs, reliez chaque ligne de code à l'invariant qu'elle préserve. Dans l'analyse amortie, calculez le coût de toute la suite d'opérations, en tenant compte de l'espacement des reconstructions.
- Pour certifier une propriété sur un intervalle découpé, justifiez la couverture des sous-intervalles et la terminaison. Pour prouver l'incomplétude du test, cherchez une obstruction qui persiste sur une branche à toutes les profondeurs.
