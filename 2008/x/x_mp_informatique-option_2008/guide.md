# X MP — Informatique (option) 2008 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

**Langage choisi** · OCaml (Caml)

## Présentation du sujet

Cette épreuve de quatre heures, à traiter sans calculatrice, porte sur des chaînes de caractères représentées par des cordes. Une feuille contient un mot et un nœud représente la concaténation de ses deux fils. Les longueurs mémorisées permettent de décider localement où se trouve un caractère, même quand la corde représente un texte très long.

- **Partie I, Q1 à Q4.** Les fonctions sur les listes mettent en place l’indexation à partir de zéro et les opérations de découpe. Distinguez le préfixe construit maillon par maillon et le suffixe déjà présent dans la liste.
- **Partie II, Q5 à Q9.** On exploite le type somme et l’invariant de longueur. L’extraction est la question centrale de la partie, car son contrat porte aussi sur le partage des sous-arbres.
- **Partie III, Q10 à Q15.** Des classes de longueur à seuils de Fibonacci organisent les fusions. Il faut suivre les reports à la main, prouver l’invariant d’une insertion et relier le parenthésage final à la borne de hauteur.
- **Partie IV, Q16 à Q19.** On utilise la phase de fusion donnée par l’énoncé. Il reste à suivre les profondeurs des occurrences, puis à lire ces profondeurs dans l’ordre des feuilles pour reconstruire une corde optimale.

Les premières fonctions et l’initialisation de Fibonacci s’écrivent vite. Pour les parties III et IV, gardez du temps pour dessiner les états intermédiaires de la file ou du parcours avant d’écrire le code. Cherchez chaque question, ouvrez une indication en cas de blocage, puis reprenez votre essai avant de lire la solution.

## Partie I — Préliminaires sur les mots

Une liste OCaml est vide ou formée d’une tête suivie d’une queue. Le filtrage `a :: suite` donne accès à ces deux éléments en temps constant. L’expression `a :: suite` en position de construction alloue un maillon qui réutilise la queue donnée.

**Rappel de cours.** Pour justifier une fonction récursive sur un indice, fixez le sens de cet indice dans l’appel courant. Après un retrait de tête, la propriété à démontrer porte sur la queue avec un indice réduit d’une unité. Un accumulateur, comme en Q1, se justifie en formulant la quantité qu’il représente à l’entrée de la fonction auxiliaire.

### Q1

> [!INDICATION]
> Parcourez la liste en tenant à jour le nombre de maillons déjà rencontrés.

#### Solution

L’accumulateur `n` compte les maillons déjà parcourus. Lorsque la liste restante est vide, il contient la longueur du mot.

```ocaml
type mot = int list

let longueurMot (x : mot) =
  let rec compter n = function
    | [] -> n
    | _ :: suite -> compter (n + 1) suite
  in
  compter 0 x
```

> [!METHODE]
> Prouvez l’invariant sous la forme « compteur courant augmenté de la longueur restante égale longueur initiale ». Le temps est linéaire en la longueur et la récursion terminale utilise une pile de taille constante.

### Q2

> [!INDICATION]
> Repérez le cas où le caractère cherché est en tête. Exprimez le nouvel indice après avoir écarté la tête.

#### Solution

Le caractère d’indice zéro est la tête. Supprimer la tête diminue de un l’indice du caractère recherché.

```ocaml
let rec iemeCar i (x : mot) =
  match x with
  | [] -> invalid_arg "iemeCar"
  | a :: suite ->
      if i = 0 then a else iemeCar (i - 1) suite
```

Pour un indice valide $i$, chaque appel retire exactement une tête tant que $i$ est strictement positif. L’accès inspecte au plus $i+1$ maillons. Cette fonction sera appelée avec le rang local du caractère dans une feuille de corde.

### Q3

> [!INDICATION]
> Traitez séparément une demande de longueur nulle. Pour une demande positive, raisonnez sur la tête et la queue.

#### Solution

Pour un préfixe de longueur positive, on conserve la tête devant le préfixe de longueur réduite de la queue.

```ocaml
let rec prefixe k (x : mot) : mot =
  if k = 0 then []
  else
    match x with
    | [] -> invalid_arg "prefixe"
    | a :: suite -> a :: prefixe (k - 1) suite
```

Le préfixe coûte $O(k+1)$ en temps et crée $k$ cellules. Dans ce code, la pose de la tête attend le résultat de l’appel récursif.

> [!PIEGE]
> La valeur $k$ est une longueur. En partant de l’indice zéro, le dernier caractère conservé est à l’indice $k-1$ lorsque le préfixe est non vide.

### Q4

> [!INDICATION]
> Après avoir sauté un maillon, décrivez la même demande avec la queue. Que peut-on renvoyer quand il ne reste rien à sauter ?

#### Solution

Après avoir écarté `k` maillons, on renvoie directement la liste restante.

```ocaml
let rec suffixe k (x : mot) : mot =
  if k = 0 then x
  else
    match x with
    | [] -> invalid_arg "suffixe"
    | _ :: suite -> suffixe (k - 1) suite
```

> [!METHODE]
> Une fois arrivé à la première cellule du suffixe, vous disposez de la valeur à rendre. L’opération prend $O(k+1)$ en temps et partage la queue entière.

## Partie II — Opérations sur les cordes

La longueur stockée dans un nœud est une information calculée à la construction et lue ensuite en temps constant. La définition de `concat` centralise cette mise à jour.

**Rappel de cours.** Un arbre persistant permet à plusieurs valeurs de garder une référence au même sous-arbre. Une mise à jour peut fabriquer les seuls nœuds nécessaires à son résultat. Sur un intervalle demi-ouvert, une borne finale égale à la séparation entre deux enfants appartient au domaine de l’extraction gauche. Un indice de départ égal à cette séparation désigne le premier caractère de l’enfant droit.

### Q5

> [!INDICATION]
> Cherchez dans quels constructeurs la longueur est déjà stockée.

#### Solution

**La lecture de la longueur est en temps constant.**

```ocaml
type corde =
  | Vide
  | Feuille of int * mot
  | Noeud of int * corde * corde

let longueur = function
  | Vide -> 0
  | Feuille (n, _) | Noeud (n, _, _) -> n
```

### Q6

> [!INDICATION]
> Utilisez la fonction de Q1 et examinez l’invariant imposé à une feuille de corde.

#### Solution

On utilise la longueur calculée en Q1. Une feuille non vide garde la liste d’origine.

```ocaml
let nouvelleCorde x =
  let n = longueurMot x in
  if n = 0 then Vide else Feuille (n, x)
```

> [!PIEGE]
> Le mot vide relève du constructeur `Vide`. Le champ longueur d’une feuille représente toujours un entier strictement positif.

### Q7

> [!INDICATION]
> Étudiez d’abord les cas où l’un des deux arguments est vide. Dans le cas général, disposez-vous déjà de la longueur à mémoriser ?

#### Solution

`Vide` est neutre. Dans le cas restant, les deux enfants sont non vides et la longueur mémorisée est leur somme. **La concaténation est en temps constant.**

```ocaml
let concat c1 c2 =
  match c1, c2 with
  | Vide, c | c, Vide -> c
  | _ -> Noeud (longueur c1 + longueur c2, c1, c2)
```

Le nœud neuf, lorsqu’il est nécessaire, stocke les deux cordes en tant qu’enfants. Un calcul de longueur qui reparcourrait les caractères ferait perdre l’intérêt de cette représentation.

### Q8

> [!INDICATION]
> Comparez l’indice demandé avec le nombre de caractères du fils gauche.

> [!INDICATION]
> Calculez le rang local dans le fils droit en comptant les caractères qui le précèdent dans la corde courante.

#### Solution

Si l’indice atteint la longueur du fils gauche, on passe dans le fils droit et on retranche cette longueur. Dans une feuille, on applique `iemeCar` à l’indice local.

```ocaml
let rec caractere i = function
  | Vide -> invalid_arg "caractere"
  | Feuille (_, x) -> iemeCar i x
  | Noeud (_, g, d) ->
      let ng = longueur g in
      if i < ng then caractere i g
      else caractere (i - ng) d
```

Si la feuille atteinte est à profondeur $p$ et le rang local du caractère est $r$, le temps est $O(p+r+1)$. La partie III étudie séparément la contribution des $p$ arêtes parcourues.

> [!PIEGE]
> Avec une indexation à partir de zéro, le test qui sélectionne le fils gauche est strict. À l’égalité, le rang local dans le fils droit vaut zéro.

### Q9

> [!INDICATION]
> Repérez le cas où un appel doit restituer toute la corde qu’il reçoit.

> [!INDICATION]
> Dans un nœud, placez les deux bornes de la tranche par rapport à la longueur du fils gauche. Dans le cas où elle chevauche les deux côtés, déterminez la longueur de chacun des morceaux.

#### Solution

L’intervalle demandé est $[i,i+m[$ dans la corde courante. S’il la couvre entièrement, on restitue le sous-arbre d’origine. Dans un nœud, on descend dans un seul enfant si l’intervalle y est inclus. S’il traverse la séparation, la partie de gauche a pour longueur `ng - i` et celle de droite commence à l’indice zéro.

```ocaml
let rec sousCorde i m c =
  if i = 0 && m = longueur c then c
  else
    match c with
    | Vide -> invalid_arg "sousCorde"
    | Feuille (n, x) ->
        let reste = suffixe i x in
        let extrait = if m = n - i then reste else prefixe m reste in
        Feuille (m, extrait)
    | Noeud (_, g, d) ->
        let ng = longueur g in
        if i >= ng then sousCorde (i - ng) m d
        else
          let mg = ng - i in
          if m <= mg then sousCorde i m g
          else concat (sousCorde i mg g) (sousCorde 0 (m - mg) d)
```

La découpe préserve les longueurs et le mot voulu par récurrence sur l’arbre. **Tout sous-arbre entièrement inclus dans l’intervalle est partagé**, directement ou à l’intérieur d’un sous-arbre plus grand partagé. Une feuille tronquée qui conserve la fin de son mot partage également la liste du suffixe.

Les sous-arbres maximaux intégralement compris dans la tranche forment les morceaux que l’on peut reprendre d’un seul tenant. Seules les branches qui rencontrent une extrémité de la tranche demandent une descente prolongée. À chaque profondeur, au plus deux sous-arbres sont partiellement couverts, ce qui donne $O(h+1)$ opérations sur les nœuds pour une corde de hauteur $h$, en plus du travail sur les listes des feuilles tronquées.

> [!METHODE]
> Traitez la restitution d’un sous-arbre complet avant le filtrage récursif. Ce test préserve le partage même lorsque la tranche traverse la racine puis couvre entièrement l’un de ses fils.

## Partie III — Équilibrage

Le poids d’une feuille est le nombre de caractères qu’elle contient. La partie III facture à chacun d’eux la profondeur de la feuille, c’est-à-dire le nombre d’arêtes parcourues depuis la racine.

**Rappel de cours.** Après les deux termes initiaux égaux à 1, Fibonacci est strictement croissante. Une classe de longueur a une borne inférieure incluse et une borne supérieure exclue. Pour deux blocs de la même classe, la somme de leurs longueurs se compare facilement au seuil de la classe suivante. La fonction `concat` a un effet sur la hauteur qui dépend du nombre d’arguments non vides.

Pour une preuve d’invariant de tableau, distinguez les cases intactes, les cases vidées et la case où s’achève l’insertion. La preuve doit aussi montrer que la retenue est admissible à la case suivante.

### Q10

> [!INDICATION]
> Relevez les six mots sur le schéma du PDF, puis écrivez leurs longueurs dans l’ordre des feuilles.

> [!INDICATION]
> Préparez les seuils de Fibonacci. À chaque report, effacez la case visitée et comparez la longueur après fusion avec la borne supérieure de la case suivante.

#### Solution

Le schéma de la page 4 du PDF donne, de gauche à droite, `Ec`, `oleP`, `o`, `lytech`, `ni` et `que`. Les feuilles $A$ à $F$ désignent ces six mots, de longueurs respectives 2, 4, 1, 6, 2 et 3. On note $U\star V$ le nœud obtenu par concaténation.

| Feuille insérée | Cases occupées après l’insertion, dans l’ordre décroissant | Longueurs des blocs |
|---|---|---|
| $A$ | Case 3 · $A$ | 2 |
| $B$ | Case 5 · $A\star B$ | 6 |
| $C$ | Case 5 · $A\star B$, case 2 · $C$ | 6, 1 |
| $D$ | Case 7 · $(A\star B)\star(C\star D)$ | 13 |
| $E$ | Case 7 · $(A\star B)\star(C\star D)$, case 3 · $E$ | 13, 2 |
| $F$ | Case 7 · $(A\star B)\star(C\star D)$, case 5 · $E\star F$ | 13, 5 |

À l’insertion de $D$, le bloc $C\star D$ de longueur 7 remonte jusqu’à la case 5, où il est ajouté à droite de $A\star B$. La longueur obtenue vaut $F_7$, borne exclue de la case 6, d’où la case 7.

La corde renvoyée est

$$\boxed{c_{\text{équilibrée}}=\bigl((A\star B)\star(C\star D)\bigr)\star(E\star F)}$$

Elle représente **`EcolePolytechnique`**. Ses quatre premières feuilles sont à profondeur 3 et les deux dernières à profondeur 2.

$$\boxed{\operatorname{Coût}(c)=3(2+4+1+6)+2(2+3)}$$

Son coût est **49**, contre 58 dans l’arbre initial.

Au dernier report, le bloc $E\star F$ atteint la longueur 5 en case 3. Il franchit aussi la case 4, dont la borne supérieure est 5, et s’arrête donc en case 5. Cette façon de vérifier les égalités aux seuils explique aussi le passage de la case 6 à la case 7 lors de l’insertion de $D$.

> [!METHODE]
> Contrôlez la trace en lisant les cases non vides par indices décroissants après chaque insertion. Vous devez retrouver le préfixe des feuilles déjà traitées.

### Q11

> [!INDICATION]
> Comparez le plus grand indice à initialiser à celui de la dernière case de `file`. Dans quel ordre les termes doivent-ils être calculés ?

#### Solution

La case d’indice 44 contient la borne supérieure de la dernière classe. Elle est calculée par la même récurrence que les autres.

```ocaml
let tailleMax = 44
let fib = Array.make (tailleMax + 1) 0

let initialiserFib () =
  fib.(0) <- 0;
  fib.(1) <- 1;
  for i = 2 to tailleMax do
    fib.(i) <- fib.(i - 1) + fib.(i - 2)
  done

let () = initialiserFib ()
```

> [!PIEGE]
> Le dernier indice de `fib` est aussi la borne d’arrêt incluse de la boucle d’initialisation. Cette case sert à tester un report depuis la dernière case de `file`.

### Q12

> [!INDICATION]
> Calculez la fusion dans l’ordre demandé, puis utilisez la précondition pour réduire le test d’appartenance à la classe.

> [!INDICATION]
> Repérez la longueur à partir de laquelle aucune case de la file ne peut accueillir la fusion. Cherchez un test qui la détecte avant l’addition.

#### Solution

La longueur de la fusion est au moins $F_i$ par la précondition. Une fusion qui atteindrait $F_{44}$ ne tient dans aucune case et les reports ne peuvent que l’allonger. On détecte ce cas avant l’addition. On efface chaque case traversée au retour de l’appel récursif, ce qui préserve `file` en cas de saturation.

```ocaml
let file = Array.make tailleMax Vide

let rec inserer c i =
  let bloc = file.(i) in
  if longueur c >= fib.(tailleMax) - longueur bloc then
    invalid_arg "inserer : tableau file sature";
  let fusion = concat bloc c in
  if longueur fusion < fib.(i + 1) then
    file.(i) <- fusion
  else begin
    inserer fusion (i + 1);
    file.(i) <- Vide
  end
```

En case 43, une fusion admissible est stockée puisque sa longueur est strictement inférieure à $F_{44}$. Une longueur totale strictement inférieure à $F_{44}$ suffit donc pour que toutes les insertions de Q14 tiennent dans le tableau.

L’ordre d’écriture permet de différer tous les effacements jusqu’au dépôt final. Pendant la descente récursive, seuls les indices supérieurs sont consultés. Au retour, les cases traversées sont vidées. Le cas hors capacité est détecté avant toute modification de cette insertion.

### Q13

> [!INDICATION]
> Distinguez une case vide d’une case occupée. Dans le deuxième cas, minorez la longueur de chacun des deux blocs.

> [!INDICATION]
> Comparez cette somme à `fib.(i + 1)`, puis faites le bilan sur les hauteurs du bloc déposé ou reporté.

#### Solution

À l’étape $i$, la corde à insérer a une longueur au moins $F_i$ et une hauteur au plus $i-2$. Si la case $i$ est vide, la fusion conserve ces propriétés. Si la case est occupée, les deux cordes ont une longueur au moins $F_i$. En notant $s$ la longueur de la fusion, on a

$$s\ge 2F_i$$

$$2F_i\ge F_{i+1}$$

La seconde inégalité découle de $F_{i-1}\le F_i$. La fusion de deux cordes non vides part donc toujours en retenue et sa hauteur est au plus $i-1$. Avec une case vide, une éventuelle retenue a elle aussi une hauteur au plus $i-1$. Dans les deux cas, un report satisfait la précondition de l’appel à l’indice $i+1$.

**Une corde déposée dans la case $i$ satisfait l’invariant**, puisque le dépôt se fait nécessairement dans une case vide et dans la bonne classe de longueur. Un report libère la case après le succès de l’insertion à un indice supérieur. Les cases hors du trajet de l’insertion conservent leur valeur.

> [!METHODE]
> Vérifiez l’invariant au point où le tableau est rendu au code appelant. En cas de fusion dans une case occupée, la croissance de la hauteur est absorbée par le passage à l’indice suivant.

### Q14

> [!INDICATION]
> Écrivez un parcours qui insère le fils gauche avant le fils droit et pensez à l’état de `file` au début d’un nouvel appel.

> [!INDICATION]
> Au rassemblement, cherchez comment ajouter successivement les blocs pour que les grands indices soient à gauche et que les petits aient déjà été assemblés.

#### Solution

On parcourt les feuilles de gauche à droite. Lors d’une insertion à la case $i$, les blocs d’indices inférieurs déjà rencontrés sont intégrés à la retenue, derrière le bloc éventuellement présent en $i$. La lecture par indices décroissants représente ainsi, après chaque insertion, le préfixe des feuilles déjà traité.

On assemble ensuite depuis les indices faibles, en plaçant chaque nouveau bloc **à gauche** de l’accumulateur. Cela donne les blocs dans l’ordre décroissant, avec les concaténations parenthésées à droite.

```ocaml
let equilibrer c =
  Array.fill file 0 tailleMax Vide;
  let rec placer = function
    | Vide -> ()
    | Feuille _ as feuille -> inserer feuille 2
    | Noeud (_, g, d) ->
        placer g;
        placer d
  in
  placer c;
  let resultat = ref Vide in
  for i = 2 to tailleMax - 1 do
    resultat := concat file.(i) !resultat
  done;
  !resultat
```

Chaque feuille est admissible au départ en case 2, puisqu’elle a une hauteur nulle et une longueur au moins $F_2$. Une corde vide produit `Vide`.

Après avoir traité la case $i$, l’accumulateur représente exactement le suffixe de blocs qui occupe les cases 2 à $i$, lus dans l’ordre décroissant. Le bloc d’indice $i+1$ le précède dans cet ordre. Avec $L$ feuilles et un tableau de $M$ cases, le parcours et les insertions demandent au plus $O(LM+M)$ opérations. Ici $M$ est fixé à 44.

> [!PIEGE]
> Ajouter les blocs successivement à droite d’un accumulateur parcouru par indices décroissants conserve le texte, mais peut faire grossir la hauteur du premier bloc à chaque étape. Le parenthésage intervient dans la preuve suivante.

### Q15

> [!INDICATION]
> Raisonnez sur la hauteur de l’accumulateur juste après la case d’indice $i$.

> [!INDICATION]
> Repérez une case qui donne à la fois une information sur la longueur totale et une borne sur le nombre d’étapes utiles de la reconstruction. Appliquez ensuite l’estimation de Fibonacci.

#### Solution

Notons $R_i$ l’accumulateur après la case $i$ et prenons $R_1$ vide. Pour $i\ge2$, montrons que la hauteur de $R_i$ est au plus $i-1$. La hauteur de $R_1$ vaut zéro. À l’étape $i$, $R_{i-1}$ et le bloc de la case $i$ ont tous deux une hauteur au plus $i-2$. Leur concaténation augmente le maximum d’au plus un, d’où la borne par récurrence.

Soit $j$ le plus grand indice d’une case occupée. Le résultat est $R_j$ et sa hauteur $h$ vérifie $h+1\le j$. Sa longueur $n$ contient au moins celle du bloc de la case $j$. On a donc $n\ge F_j$, et la croissance de Fibonacci donne

$$\boxed{n\ge F_{h+1}}$$

L’inégalité admise entraîne $n\ge\varphi^h/\sqrt{5}$. En prenant le logarithme, on obtient

$$h\le\log_\varphi(n)+\log_\varphi(\sqrt{5})$$

Chaque caractère contribue au plus $h$ au coût total. Ainsi

$$\boxed{\operatorname{Coût}(c)\le n\bigl(\log_\varphi(n)+\log_\varphi(\sqrt{5})\bigr)}$$

On peut prendre **$K=\log_\varphi(\sqrt{5})$**.

Le choix du dernier indice occupé concentre les deux informations. La taille du bloc qui s’y trouve contrôle la longueur par le bas. Le même indice borne la hauteur de l’assemblage par le haut. Pour passer de la hauteur au coût, appliquez la borne de hauteur à chaque terme de la somme pondérée, puis utilisez que la somme des poids est $n$.

> [!METHODE]
> Lorsqu’une borne de taille est exponentielle en la hauteur, prenez le logarithme dans une base supérieure à 1. Ici le facteur constant $1/\sqrt{5}$ devient une constante additive dans la borne sur la hauteur.

## Partie IV — Équilibrage optimal

La première phase manipule des blocs à partir de leurs longueurs. La deuxième phase repart de l’ordre des feuilles de la corde d’origine et utilise leurs profondeurs issues de la première phase.

**Rappel de cours.** Un parcours gauche-droite des feuilles d’un arbre binaire respecte l’ordre de la concaténation. Dans un parcours muni d’une profondeur, la racine est au niveau zéro et chaque passage à un enfant augmente le niveau d’une unité. Lorsqu’une référence mutable sert de curseur, deux liaisons `let` successives fixent explicitement l’ordre des appels qui la modifient.

### Q16

> [!INDICATION]
> Donnez à l’auxiliaire le premier indice libre. Son retour doit indiquer à quel indice reprendre après le fils gauche.

#### Solution

L’auxiliaire prend en argument la première case libre et renvoie la prochaine case libre. Après l’écriture des $k+1$ feuilles, le dernier indice écrit est $k$.

```ocaml
let maxf = 1000
let q = Array.make maxf Vide

let initialiserQ c =
  let rec remplir i = function
    | Vide -> i
    | Feuille _ as feuille ->
        q.(i) <- feuille;
        i + 1
    | Noeud (_, g, d) ->
        let j = remplir i g in
        remplir j d
  in
  remplir 0 c - 1
```

Comme le permet l’énoncé, on suppose la fonction `phase1 : corde -> corde` déjà écrite.

Cette convention marche aussi avec une seule feuille. L’auxiliaire appelle une fois la branche feuille, écrit en case 0 et renvoie 1. La fonction publique renvoie donc 0. La partie IV confie à l’énoncé le choix des paires et leur réinsertion.

### Q17

> [!INDICATION]
> Distinguez la valeur d’une feuille et son occurrence dans l’ordre initial. Que se passe-t-il si deux occurrences portent le même mot ?

> [!INDICATION]
> Recensez les informations utilisées pour choisir les fusions de `phase1`. Cherchez comment suivre des occurrences distinctes tout en gardant ces informations inchangées.

#### Solution

On repère chaque occurrence par son indice initial. Sur une corde auxiliaire de mots à valeurs entières, on remplace le premier caractère de chaque feuille par cet indice, sans changer sa longueur. Les feuilles sont non vides, ce qui rend ce marquage possible. Les décisions de `phase1` dépendent uniquement des longueurs et des positions, donc les fusions et réinsertions sont les mêmes sur les deux entrées. Les deux arbres de phase 1 ont la même forme et les indices de l’arbre auxiliaire identifient les occurrences de `c1` à leurs positions correspondantes.

```ocaml
let prof = Array.make maxf 0

let initialiserProf c c1 =
  let prochain = ref 0 in
  let rec reperer = function
    | Vide -> Vide
    | Feuille (n, _ :: suite) ->
        let i = !prochain in
        incr prochain;
        Feuille (n, i :: suite)
    | Feuille (_, []) -> assert false
    | Noeud (n, g, d) ->
        let g_repere = reperer g in
        let d_repere = reperer d in
        Noeud (n, g_repere, d_repere)
  in
  let c1_reperee = phase1 (reperer c) in
  ignore (initialiserQ c);
  let rec relever p arbre repere =
    match arbre, repere with
    | Feuille _, Feuille (_, i :: _) -> prof.(i) <- p
    | Noeud (_, g, d), Noeud (_, g_repere, d_repere) ->
        relever (p + 1) g g_repere;
        relever (p + 1) d d_repere
    | _ -> assert false
  in
  relever 0 c1 c1_reperee
```

Au départ de `relever` la profondeur est nulle. Elle augmente d’une unité à chaque descente. **`prof.(i)` contient la profondeur de l’occurrence $x_i$ dans `c1`**, même si plusieurs occurrences ont le même mot ou partagent un objet feuille. L’appel à `initialiserQ c` remet les feuilles originales dans `q` après la phase sur la corde repérée.

Pour voir la difficulté, prenez des longueurs 2, 2 et 1, avec deux premiers mots égaux. La phase 1 fusionne les deux dernières occurrences, puis réinsère leur bloc avant la première. Un appariement selon le premier mot égal disponible échange alors les deux premières occurrences. Garder le poids et suivre l’indice évite ce changement de profil, même si les deux feuilles proviennent du même objet.

Cette solution exécute une phase 1 auxiliaire. Le marquage requiert un seul nouveau maillon par feuille, grâce au partage de la queue du mot. Le parcours parallèle après cette phase est linéaire en le nombre d’occurrences.

> [!METHODE]
> Avant de comparer des éléments qu’un algorithme peut permuter, identifiez ce qui distingue leurs occurrences. Un indice d’origine suit une occurrence même lorsque sa valeur et son poids coïncident avec ceux d’une autre.

### Q18

> [!INDICATION]
> Pour lire un sous-arbre, considérez la première feuille disponible et comparez sa profondeur à celle de la racine du sous-arbre.

> [!INDICATION]
> Si vous devez construire les deux fils, réfléchissez à ce que le premier appel doit avoir consommé avant le deuxième.

#### Solution

On maintient l’indice de la première feuille encore disponible. En entrant dans un sous-arbre à profondeur $p$, cette feuille est celle située le plus à gauche dans ce sous-arbre. Si sa profondeur vaut $p$, le sous-arbre se réduit à elle. Sinon, elle est plus profonde et la racine du sous-arbre a deux enfants. On lit successivement l’enfant gauche et l’enfant droit à profondeur $p+1$.

```ocaml
let reconstruire () =
  let prochain = ref 0 in
  let rec lire p =
    let i = !prochain in
    if prof.(i) = p then begin
      incr prochain;
      q.(i)
    end else begin
      let g = lire (p + 1) in
      let d = lire (p + 1) in
      concat g d
    end
  in
  lire 0
```

Par récurrence sur un arbre dont l’existence est admise, chaque appel reconstruit le sous-arbre correspondant et consomme exactement ses feuilles. **L’appel à la racine consomme donc les $k+1$ feuilles, en ordre**, avec les profondeurs demandées. Les anciennes valeurs au-delà de l’indice $k$ ne sont jamais consultées.

Pour un profil de profondeurs $(1,2,2)$, la lecture à profondeur zéro ouvre un nœud. Le fils gauche consomme la première feuille à profondeur 1. Le fils droit ouvre un second nœud et consomme les deux feuilles à profondeur 2. En général, il y a un appel par nœud interne ou feuille, d’où un temps linéaire en le nombre de feuilles.

> [!PIEGE]
> Le curseur est modifié lors de la lecture. Liez d’abord le résultat du fils gauche, puis celui du fils droit, pour garantir que les feuilles sont consommées dans cet ordre.

### Q19

> [!INDICATION]
> Suivez ce que produit chaque fonction sur une corde non vide. Comparez les contributions des feuilles au coût avant et après la reconstruction.

#### Solution

```ocaml
let equilibrerOpt c =
  match c with
  | Vide -> Vide
  | _ ->
      let c1 = phase1 c in
      initialiserProf c c1;
      reconstruire ()
```

La corde reconstruite possède les feuilles originales dans leur ordre. Chaque occurrence conserve sa profondeur $p_i$ de la phase 1, donc la somme pondérée des profondeurs est conservée. **Le coût atteint l’optimum pour l’ordre des feuilles imposé**, par le résultat admis sur la phase 1.

Deux propriétés admises interviennent. La première garantit la valeur du coût calculé en phase 1 pour le problème à ordre fixé. La seconde garantit que les profondeurs de cette phase sont réalisables dans cet ordre. Le code reconstruit cet arbre en reprenant les mots originaux.

## Bilan

- **Listes et partage.** Reprenez Q3 et Q4 en dessinant les maillons conservés. En Q9, le raisonnement se transpose aux arbres qui stockent la taille de leurs sous-structures.
- **Invariants et hauteur.** Retrouvez Q13 en suivant séparément le seuil de longueur et la hauteur d’une retenue. En Q15, refaire la récurrence sur les accumulateurs permet de vérifier l’effet du parenthésage.
- **Parcours et reconstruction.** Q16 utilise un indice transmis par retour, Q18 un curseur partagé entre les appels. Comparez sur un arbre à trois feuilles ce que ces deux mécanismes mémorisent et à quel moment ils avancent.
- **Coût pondéré.** Chaque feuille contribue par son poids multiplié par sa profondeur. Pour l’équilibrage optimal, la reconstruction préserve les profondeurs obtenues en phase 1 et rétablit l’ordre des feuilles.
