# Centrale-Supélec MP — Informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6206109c6928124d15a7ab84c924e01a856d344a#diff-b71361174f58ae50674cf6645e8f550762eff514a76c9ea1d573aab5ffecace5) |

## Présentation du sujet

**Arbres couvrants et pavages** relie deux problèmes d'apparence différente : tirer au hasard un arbre dans un graphe, puis recouvrir un échiquier par des dominos. La correspondance devient concrète quand on identifie une case blanche au **milieu d'une arête**. Il faut alors décider lequel de deux arbres, le primal ou le dual, utilise cette arête.

- **I, Q1 à Q6 :** listes d'adjacence, tableaux, division euclidienne et numérotation du quadrillage.
- **II, Q7 à Q15 :** caractérisations d'un arbre, puis représentation d'une partition par une forêt de pointeurs. La hauteur commande le coût de recherche.
- **III, Q16 à Q20 :** marche aléatoire, terminaison presque sûre, effacement des boucles et greffe.
- **IV, Q21 à Q26 :** lecture des dominos comme directions à partir des cases noires et construction réciproque sur un exemple.
- **V, Q27 à Q38 :** dualité plane, parcours d'arbres, changement de représentation et algorithme de pavage.

**Organisation des 4 heures.** On peut réserver environ 30 minutes à I, 55 à II, 40 à III, 25 à IV, 80 à V et 10 à la relecture. Les Q1 à Q3, Q11, Q16, Q24 à Q26 et Q31 sont des points d'entrée courts. Les questions à travailler au brouillon sont surtout Q18 (quel tableau faut-il vraiment maintenir ?), Q29–Q30 (que sépare un cycle ?) et Q36 (quelle arête mène à l'extérieur ?). Une fonction dont le contrat est donné peut servir pour la suite, même si son écriture a posé problème.

## Partie I — Quelques fonctions auxiliaires

On passe de deux numérotations en une dimension, celles des sommets et des arêtes, à un dessin en deux dimensions. Pour vérifier une formule, dessiner une ligne et une colonne suffit souvent.

### Q1
> [!INDICATION]
> Fixer une arête et compter ses occurrences dans l'ensemble des listes, plutôt que d'essayer de reconnaître les voisins déjà rencontrés.

#### Solution

Pour une arête $\{s,t\}$, on lit $t$ dans la liste de $s$ et $s$ dans celle de $t$. La somme des longueurs vaut donc $2m$. S'il y a plusieurs arêtes entre les deux sommets, chaque arête contribue bien pour deux.

```ocaml
type graphe = int list array

let nombre_aretes (g : graphe) =
  Array.fold_left (fun acc l -> acc + List.length l) 0 g / 2
```

> [!PIEGE]
> Supprimer les doublons dans les listes changerait le graphe de la fin du sujet : ce sont les arêtes que l'on compte, pas les couples distincts de voisins.

### Q2
> [!INDICATION]
> Écrire les étiquettes des sommets sur deux lignes superposées, en commençant par celle du bas. Lire ensuite les voisins dans l'ordre des étiquettes des sommets.

#### Solution

La ligne inférieure est $0,1,2$, la supérieure $3,4,5$. Ainsi le sommet $1$ voit ses deux voisins horizontaux et le sommet $4$ au-dessus de lui. Un choix d'ordres possible est :

```ocaml
let adj32 =
  [| [|1; 3|]; [|0; 2; 4|]; [|1; 5|];
     [|0; 4|]; [|1; 3; 5|]; [|2; 4|] |]
```

On peut contrôler la symétrie : par exemple, la présence de $4$ à l'indice $1$ est accompagnée de celle de $1$ à l'indice $4$.

### Q3
> [!INDICATION]
> Quelle opération sur un tableau permet de convertir chacune de ses cases sans changer les indices ?

> [!INDICATION]
> Pour le coût total, additionner les longueurs réelles des listes plutôt que de majorer chaque longueur par le degré maximal.

#### Solution

`Array.of_list` traite une liste d'adjacence ; `Array.map` réalise cette conversion pour tous les sommets.

```ocaml
let adjacence (g : graphe) = Array.map Array.of_list g
```

Il y a un coût de parcours du tableau, même pour les sommets isolés. S'y ajoute un coût linéaire en la somme des degrés. Par Q1, cela donne **$\mathcal{O}(n+m)$**.

> [!METHODE]
> Dans une représentation par listes d'adjacence, un parcours complet coûte un passage par sommet et un passage par incidence. Cette distinction sera à nouveau utile en Q34.

### Q4
> [!INDICATION]
> Retrouver, par division euclidienne de $s$, sa colonne et sa ligne.

> [!INDICATION]
> Pour chaque famille d'arêtes, identifier la taille d'un bloc et la coordonnée qui varie à l'intérieur du bloc. Quelle famille commence au rang zéro ?

#### Solution

Écrivons $s=py+x$, où $x$ est la colonne et $y$ la ligne. Le sommet $s$ est le plus petit des deux numéros : il est donc l'extrémité du bas ou celle de gauche.

- Vers le haut, l'écart des numéros est $p$. Il y a $q-1$ arêtes par colonne et $x$ colonnes complètes précèdent la colonne courante.
- Vers la droite, on doit d'abord sauter toutes les arêtes verticales. Les arêtes horizontales viennent ensuite par blocs de $p-1$ sur chaque ligne.

```ocaml
let rang (p, q) (s, t) =
  let x = s mod p and y = s / p in
  if t - s = p then x * (q - 1) + y
  else p * (q - 1) + y * (p - 1) + x
```

Par exemple, l'arête $\{6,7\}$ de $G_{4,3}$ est horizontale. Son rang est $8+1\times 3+2=13$.

> [!PIEGE]
> Si $p=1$, deux voisins verticaux diffèrent de $1$. Un test « différence égale à 1, donc horizontale » ne serait pas valable pour toutes les dimensions autorisées en partie I.

### Q5
> [!INDICATION]
> Localiser le rang dans l'une des deux familles avant de faire une division. Que représentent le quotient et le reste dans un rangement par blocs ?

#### Solution

Les verticales occupent les rangs strictement inférieurs à $v=p(q-1)$. Dans cette première famille, le quotient par $q-1$ est la colonne. Dans la seconde, on repart à zéro en retranchant $v$ et le quotient par $p-1$ est la ligne. Il reste à réassembler le numéro du premier sommet.

```ocaml
let sommets (p, q) i =
  let v = p * (q - 1) in
  if i < v then
    let x = i / (q - 1) and y = i mod (q - 1) in
    let s = y * p + x in
    (s, s + p)
  else
    let j = i - v in
    let y = j / (p - 1) and x = j mod (p - 1) in
    let s = y * p + x in
    (s, s + 1)
```

**Vérification inverse.** Pour le rang $13$ de l'exemple précédent, l'indice local vaut $5$. Sa division par $3$ donne la ligne $1$ et la colonne $2$ : on retrouve bien $(6,7)$. Il n'y a pas de division par zéro sur un rang valide, car une famille dont les blocs sont vides ne sera pas sélectionnée.

### Q6
> [!INDICATION]
> Utiliser Q5 pour énumérer des arêtes au lieu de traiter séparément les quatre bords du rectangle.

#### Solution

Partir de listes toutes vides. À chaque rang, Q5 donne deux numéros valides, et l'on consigne l'adjacence dans les deux sens.

```ocaml
let quadrillage p q : graphe =
  let g = Array.make (p * q) [] in
  let m = p * (q - 1) + q * (p - 1) in
  for i = 0 to m - 1 do
    let s, t = sommets (p, q) i in
    g.(s) <- t :: g.(s);
    g.(t) <- s :: g.(t)
  done;
  g
```

L'ajout en tête est en temps constant. Le fait que les listes ne soient pas triées est sans conséquence. Pour $G_{1,1}$, la boucle est vide et le tableau contient une liste vide, comme souhaité.

## Partie II — Caractérisation des arbres

**II.A — Propriétés sur les arbres**

La preuve utile à l'algorithme consiste à regarder les arêtes **dans leur ordre d'insertion**. À chaque insertion, il n'y a que deux situations : fusionner deux composantes ou fermer un cycle.

### Q7
> [!INDICATION]
> Chercher une relation d'équivalence dont $C_s$ serait la classe de $s$. Quelles opérations élémentaires peut-on faire sur des chemins ?

#### Solution

Prenons la relation « il existe un chemin de $s$ à $t$ ». Le chemin de longueur nulle donne la réflexivité. Comme les arêtes ne sont pas orientées, on peut lire un chemin à l'envers : c'est la symétrie. La concaténation de chemins donne la transitivité.

Chaque $C_s$ est la classe de $s$, et contient en particulier $s$. Leur réunion contient donc tous les sommets, et ne contient que des sommets.

Enfin, si $v$ appartient à $C_s$ et $C_t$, on peut aller de $s$ à $t$ par $v$. Tout sommet accessible depuis l'un est alors accessible depuis l'autre, donc les deux classes sont égales. **On a les trois propriétés d'une partition.**

### Q8
> [!INDICATION]
> Sur quel ensemble ordonné faut-il prendre un minimum ? Sur un chemin qui repasse à un même sommet, comparer les deux occurrences.

#### Solution

L'appartenance de $t$ à $C_s$ assure l'existence d'au moins un chemin. Les longueurs possibles forment donc un ensemble **non vide d'entiers naturels** : il possède un plus petit élément, qui est réalisé puisqu'il appartient à l'ensemble.

Prenons un chemin de cette longueur. S'il passe deux fois par $v$, on conserve le trajet jusqu'à la première occurrence, puis on reprend le trajet qui suivait la seconde. Le raccord est valide puisque c'est le même sommet. On a supprimé au moins une arête, ce qui est contradictoire. Cela traite aussi le cas $s=t$, où le minimum vaut zéro.

### Q9
> [!INDICATION]
> Imaginer que les extrémités de la prochaine arête sont déjà reliées. Compléter un chemin bien choisi entre elles.

> [!INDICATION]
> Suivre le nombre de composantes depuis le graphe sans arête jusqu'à l'arbre entier.

#### Solution

Soit $a_k=\{s,t\}$. Si $s$ et $t$ sont dans la même composante de $G_k$, Q8 fournit entre eux un chemin sans sommet répété. Il ne contient pas l'arête $a_k$, encore absente. En le refermant par cette arête, on obtient un cycle dans $G$, interdit dans un arbre.

À chaque insertion, les chemins nouveaux raccordent exactement les deux anciennes composantes des extrémités. On perd donc une composante, pas davantage. Initialement il y en a $n$ ; finalement il y en a une puisque l'arbre est connexe et non vide. D'où

$$\boxed{m=n-1}$$

### Q10
> [!INDICATION]
> Dans un graphe quelconque, distinguer le nombre total d'insertions du nombre de fusions de composantes.

> [!INDICATION]
> Si le graphe final contient un cycle, examiner l'instant auquel apparaît la dernière arête de ce cycle.

#### Solution

Supposons $n\geq 1$. Notons $u$ le nombre de fusions. Le nombre final de composantes vaut $n-u$, car une arête interne à une composante ne change pas ce nombre. De plus :

- une insertion interne crée un cycle, par le raisonnement de Q9 ;
- sur un cycle du graphe final, la dernière arête insérée a forcément relié deux sommets déjà reliés par le reste du cycle.

Ainsi **connexe** signifie ici $u=n-1$, tandis qu'**acyclique** signifie $u=m$.

(i) implique (ii) et (iii) par définition d'un arbre et par Q9. Sous (ii), les $n-1$ arêtes ont toutes servi à rendre le graphe connexe : aucune n'a créé de cycle. Sous (iii), toutes les arêtes provoquent des fusions et il reste une seule composante. Dans les deux cas on retrouve (i).

> [!PIEGE]
> Le nombre d'arêtes seul ne suffit pas. Par exemple, un triangle et un sommet isolé ont bien quatre sommets et trois arêtes. Par ailleurs, « connexe donc une composante » suppose un sommet au moins ; la connexité définie par une propriété universelle est vacuement vraie sur l'ensemble vide.

**II.B — Manipulation de partitions**

Ici, les arbres de la forêt servent à **stocker des ensembles**. Un lien de père dans cette structure de données n'a pas à être une arête du graphe d'entrée.

### Q11
> [!INDICATION]
> Distinguer, à partir du signe d'une case, une information de hauteur d'un indice sur lequel poursuivre la recherche.

#### Solution

Un indice de père est positif ou nul ; une valeur négative signale que le sommet consulté est la racine. Il faut alors renvoyer son **indice**, et non pas sa valeur négative.

```ocaml
let rec representant a s =
  if a.(s) < 0 then s else representant a a.(s)
```

La terminaison vient de la structure de forêt : chaque appel passe à un père strictement plus proche de la racine.

### Q12
> [!INDICATION]
> Traduire la comparaison des hauteurs en comparaison des valeurs stockées. Dans quel cas la branche apportée par la petite racine augmente-t-elle la hauteur finale ?

#### Solution

Une racine de hauteur $h$ porte la valeur $-1-h$. Ainsi, si `ps < pt`, c'est l'arbre de $s$ qui est le plus haut et $t$ doit lui être rattaché. Dans l'autre cas, $t$ l'emporte, y compris à égalité.

```ocaml
let union a s t =
  let ps = a.(s) and pt = a.(t) in
  if ps < pt then a.(t) <- s
  else begin
    a.(s) <- t;
    if ps = pt then a.(t) <- pt - 1
  end
```

À hauteurs différentes, la hauteur du plus petit arbre augmentée d'une arête ne dépasse pas la plus grande hauteur. À égalité seulement, il faut ajouter un niveau. Par exemple, pour les représentants $0$ et $7$ de l'exemple, tous deux codés par `-2`, `union a 0 7` écrit `7` dans la case $0$ et `-3` dans la case $7$.

> [!PIEGE]
> Sauvegarder les deux codes avant de modifier le tableau. Après `a.(s) <- t`, la case de $s$ n'indique plus du tout sa hauteur.

### Q13
> [!INDICATION]
> Raisonner par récurrence sur le nombre d'unions. Isoler le seul cas où la hauteur augmente et regarder les tailles des deux parties utilisées à cet instant.

#### Solution

L'invariant à démontrer est le suivant : **chaque racine de hauteur $h$ représente au moins $2^h$ éléments**.

Au départ, une racine représente un singleton et a hauteur zéro. Lors d'une union, les autres arbres ne sont pas modifiés. Si les deux hauteurs diffèrent, la hauteur maximale $h$ est conservée et les $2^h$ éléments au moins de l'arbre le plus haut sont encore là. Si les deux hauteurs valent $h$, la nouvelle hauteur vaut $h+1$. Les parties sont disjointes ; la réunion contient au moins $2^h+2^h=2^{h+1}$ éléments. L'invariant est héréditaire.

> [!METHODE]
> Pour majorer une hauteur, il peut être plus simple de minorer la quantité de données nécessaire pour l'atteindre. Ici, gagner un niveau exige de réunir deux arbres déjà assez grands.

### Q14
> [!INDICATION]
> Borner la longueur de la chaîne de pères. Dans le contrat de `union`, vérifier ce qui est déjà connu sur les deux arguments.

#### Solution

La partie de hauteur $h$ contient au plus $n$ éléments ; Q13 impose donc $h\leq \lfloor\log_2 n\rfloor$. La recherche effectue au plus $h$ déplacements et un dernier test à la racine : temps **$\mathcal{O}(1+\log n)$**, donc logarithmique pour $n\geq 2$. Cette hauteur logarithmique est réalisable en réunissant chaque fois des arbres de même hauteur.

`union` ne fait **aucune recherche** : les indices fournis sont déjà ceux des deux racines. Quelques lectures, comparaisons et écritures suffisent, soit **$\mathcal{O}(1)$**.

### Q15
> [!INDICATION]
> Choisir dans Q10 une caractérisation dont une condition se teste en comptant les arêtes, et l'autre pendant leur insertion.

> [!INDICATION]
> Que contient initialement une partition en singletons ? Comment éviter de tester une deuxième fois une arête lue dans l'autre sens ?

#### Solution

Initialement chaque sommet est sa propre composante : toutes les cases du tableau valent `-1`. Pour insérer $\{s,t\}$, on compare les représentants. S'ils diffèrent, on fusionne ; sinon, on vient de détecter un cycle. Par récurrence, la partition est toujours celle des composantes du sous-graphe examiné.

```ocaml
let est_un_arbre (g : graphe) =
  let n = Array.length g in
  if n = 0 then true
  else if nombre_aretes g <> n - 1 then false
  else
    let a = Array.make n (-1) in
    let ok = ref true in
    Array.iteri (fun s voisins ->
      List.iter (fun t ->
        if s < t then begin
          let rs = representant a s and rt = representant a t in
          if rs = rt then ok := false else union a rs rt
        end) voisins) g;
    !ok
```

Pour $n>0$, avoir passé le test de taille et ne pas avoir détecté de cycle est suffisant par Q10. Pour $n=0$, le code applique littéralement « connexe et acyclique » avec la connexité du texte ; si l'on impose qu'un arbre ait au moins un sommet, remplacer le premier `true` par `false`.

> [!PIEGE]
> Sans `s < t`, on fusionnerait à la lecture de $s$ vers $t$, puis on annoncerait à tort un cycle à la lecture de $t$ vers $s$.

## Partie III — Algorithme de Wilson : arbre couvrant aléatoire

Deux structures coexistent : `parent` dit ce qui est **déjà greffé**, `suivant` décrit un **chemin provisoire**. La marche ne doit pas modifier la première avant d'avoir atteint l'arbre.

### Q16
> [!INDICATION]
> Lire le tableau comme une table de successeurs, pas comme la liste des sommets dans leur ordre de visite.

#### Solution

En partant de $1$, on lit les successeurs $2$, puis $5$, puis $4$. Comme `fin = 4`, on s'arrête sans consulter la case d'indice $4$. **Le chemin est $(1,2,5,4)$**, de longueur trois.

### Q17
> [!INDICATION]
> Distinguer l'existence de suites de choix très longues de la probabilité de ne jamais s'arrêter.

> [!INDICATION]
> Depuis n'importe quel point courant, majorer la longueur d'un trajet imposé jusqu'à l'arbre. En déduire une estimation valable conditionnellement au passé.

#### Solution

Le sommet courant après un tirage est toujours le voisin tiré, que l'on efface ou non une boucle. Il se déplace donc comme une marche ordinaire jusqu'au premier contact avec l'arbre.

Sur un graphe fini connexe à $n>1$ sommets, chaque sommet hors de l'arbre peut l'atteindre en au plus $L=n-1$ pas, d'après Q8. Notons $D$ le degré maximal. À chaque étape d'un trajet prescrit, la probabilité du bon choix est au moins $1/D$. Par conséquent, tant que la marche n'a pas atteint l'arbre, sa probabilité de réussir dans les $L$ pas suivants est au moins $\delta=D^{-L}$, quelle que soit son histoire.

Si elle a survécu à $k$ blocs de $L$ pas, sa probabilité conditionnelle de survivre à un bloc supplémentaire est donc au plus $1-\delta$. Par récurrence, pour le temps d'arrêt $H$,

$$\mathbb P(H>kL)\leq (1-\delta)^k.$$

D'où **$\mathbb P(H<\infty)=1$**. En revanche, sur le chemin $0,1,2$ avec $2$ pour cible, on peut faire autant d'allers-retours entre $0$ et $1$ que l'on veut avant d'aller en $2$. Il n'y a donc pas de borne générale dans le pire des cas. Le graphe à un sommet ne nécessite aucun tirage.

> [!METHODE]
> L'existence d'une chance de réussir ne suffit pas à elle seule à conclure. Ici la clé est une probabilité **minorée uniformément** sur des blocs de longueur **fixée**, même après conditionnement par les échecs passés.

### Q18
> [!INDICATION]
> Quelles cases de `suivant` doivent réellement être correctes ? Relire en particulier ce qu'impose la définition pour la case d'indice `fin`.

> [!INDICATION]
> Après un retour à un ancien sommet du chemin, essayer de lire le chemin depuis `debut` en changeant seulement son point d'arrêt et le départ du dernier pas.

#### Solution

À chaque pas on inscrit le tirage comme successeur de l'ancienne extrémité et on déplace `fin`. Le tableau d'adjacence permet de tirer un indice uniforme en temps constant.

```ocaml
type chemin = {debut : int; mutable fin : int; suivant : int array}

let marche_aleatoire adj parent s =
  let c = {debut = s; fin = s;
           suivant = Array.make (Array.length parent) (-1)} in
  while parent.(c.fin) = -2 do
    let v = c.fin in
    let voisins = adj.(v) in
    let u = voisins.(Random.int (Array.length voisins)) in
    c.suivant.(v) <- u;
    c.fin <- u
  done;
  c
```

**Invariant.** La lecture depuis `debut` jusqu'à `fin` décrit le chemin simple obtenu après effacement des boucles. Au départ, il n'y a aucun successeur à lire. Si $u$ est nouveau sur ce chemin, l'écriture à l'ancienne extrémité ajoute exactement le dernier pas. Si $u$ y figurait, tous les liens du préfixe qui conduit à $u$ sont restés inchangés ; la nouvelle valeur de `fin` fait précisément arrêter la lecture là. Le prochain départ depuis $u$, s'il a lieu, écrasera son ancien successeur.

> [!PIEGE]
> Sur un chemin provisoire $a,b,c,d$, un retour de $d$ vers $b$ peut laisser `suivant.(b)` égal à $c$. Ce n'est pas une erreur : quand `fin` vaut $b$, ce champ ne fait pas partie de la représentation du chemin actif. Il ne faut pas chercher une sentinelle de fin dans `suivant`.

### Q19
> [!INDICATION]
> Les successeurs du chemin ont-ils déjà le bon sens pour devenir des pères ? Identifier la seule case du chemin dont le père doit rester intact.

#### Solution

À partir du début, recopier chaque successeur comme père. L'extrémité finale appartient à l'ancien arbre : elle raccorde les deux structures, mais son propre père n'est pas à recopier.

```ocaml
let greffe parent c =
  let v = ref c.debut in
  while !v <> c.fin do
    let u = c.suivant.(!v) in
    parent.(!v) <- u;
    v := u
  done
```

Aucune case extérieure au chemin n'est inspectée. En particulier, les écritures résiduelles de Q18 ne peuvent pas être greffées par accident.

### Q20
> [!INDICATION]
> Initialiser les deux sortes de sentinelles. Une marche précédente peut-elle avoir déjà traité le prochain indice de la boucle ?

#### Solution

On convertit les listes une fois pour toutes. Lors du balayage des sommets, le test `parent.(s) = -2` évite de relancer une marche depuis un sommet déjà greffé, même s'il a été atteint avant son tour.

```ocaml
let wilson (g : graphe) r =
  let adj = adjacence g in
  let parent = Array.make (Array.length g) (-2) in
  parent.(r) <- -1;
  for s = 0 to Array.length g - 1 do
    if parent.(s) = -2 then
      greffe parent (marche_aleatoire adj parent s)
  done;
  parent
```

Avant une greffe, le chemin est simple et seul son dernier sommet appartient à l'arbre. Chaque nouveau sommet obtient donc une chaîne de pères menant à $r$, sans former de cycle. Après le tour d'indice $s$, ce sommet est définitivement dans l'arbre. Les marches, en nombre au plus $n-1$, terminent presque sûrement : le résultat est **un arbre couvrant aléatoire enraciné en $r$**.

## Partie IV — Arbres couvrants et pavages par des dominos

**IV.A — Exemples**

Il y a deux échelles : un pas sur l'échiquier relie une case colorée à une blanche ; un pas du quadrillage relie deux cases noires distantes de deux pas sur l'échiquier.

### Q21
> [!INDICATION]
> Distinguer les flèches données sur un noir et sur un gris. Pour une flèche grise, quel usage du blanc correspondant devient impossible ?

#### Solution

À partir d'un noir, prolonger le domino d'un pas donne l'arête à garder. À partir d'un gris, le blanc occupé ne peut pas servir à un noir : c'est l'arête passant par ce blanc qu'il faut **exclure**, et non la direction grise qu'il faut reporter sur le graphe primal.

| Case et direction | Lecture dans le quadrillage |
|---|---|
| $(2,4)$, sud | Le sommet $9$ pointe vers $5$. |
| $(4,2)$, ouest | Le sommet $6$ pointe vers $5$. |
| $(3,3)$, nord | Le blanc $(3,4)$ est occupé par un gris : pas d'arête $\{9,10\}$. |
| $(5,1)$, est | Le blanc $(6,1)$ est occupé par un gris : pas d'arête $\{3,7\}$. |

On peut aussi vérifier l'arête du coin $3$ par connexité. Ses deux voisins dans le quadrillage sont $2$ et $7$. L'arête vers $7$ étant exclue, celle vers $2$ est imposée. En lisant les onze dominos noirs de la figure 7, on obtient **l'arbre non enraciné suivant**.

```text
 8     9    10 -- 11
 |     |           |
 4 --  5 --  6 --  7
 |           |
 0     1 --  2 --  3
```

### Q22
> [!INDICATION]
> Avant de poser les dominos noirs, chercher pour chaque sommet dans quel sens se trouve le coin supprimé le long de l'arbre.

> [!INDICATION]
> Regarder les blancs encore libres comme des passages entre faces voisines, la face extérieure comprise.

#### Solution

Parcourir l'arbre de la figure 8 depuis $0$. Chaque sommet découvert a pour père son prédécesseur de parcours. On lit ainsi le tableau `[|-1; 0; 6; 2; 0; 1; 5; 3; 9; 10; 6; 10|]`. Mettre un domino entre chaque noir autre que $0$ et le blanc situé à mi-chemin de son père. Il y a $4\times 3-1=11$ placements de ce type.

Pour finir le dessin, prendre les arêtes **non** utilisées par l'arbre et les traverser dans le dual. Comme le justifie Q30, elles dessinent un arbre sur les faces. L'orienter vers l'extérieur. Chaque face bornée donne un domino allant de son gris au blanc de l'arête qui la relie à son père. Quand le père est l'extérieur, c'est le blanc du côté effectivement traversé qu'il faut prendre. Les six faces bornées fournissent les six dominos restants.

Les lettres `A` à `K` désignent les dominos des noirs $1$ à $11$. Les lettres `L` à `Q` désignent ceux des six gris, de gauche à droite en partant de la rangée du bas. Par exemple, le gris $(3,1)$ rejoint l'extérieur par le blanc $(3,0)$, ce qui donne le domino `M`. Voici **le pavage complet**, avec les lignes de haut en bas et un point pour le coin retiré.

```text
H H I I J K K
O O P P J Q Q
D L E F F N G
D L E M B N G
. A A M B C C
```

**IV.B — Calcul de l'arbre couvrant associé à un pavage**

### Q23
> [!INDICATION]
> Le blanc du domino est un milieu d'arête, pas un sommet de l'arbre. Où arrive-t-on en continuant d'un pas ?

#### Solution

Pour $s\neq 0$, prendre sa case noire, y lire la direction et avancer de **deux cases** dans cette direction sur l'échiquier. Le premier pas traverse le blanc ; le second aboutit au noir qui représente le père de $s$. En termes de sommets, le déplacement est de $-p$ vers le sud, $-1$ vers l'ouest, $+p$ vers le nord ou $+1$ vers l'est.

La direction est lue au départ de l'enfant. On ne cherche donc pas parmi les voisins celui dont le domino pointerait vers $s$ : ceux-là seraient ses enfants.

### Q24
> [!INDICATION]
> Convertir le numéro en colonne et ligne du quadrillage, puis changer d'échelle pour obtenir des coordonnées de cases.

#### Solution

La division par $p$ donne la ligne et le reste donne la colonne. Les noirs n'occupent qu'une coordonnée sur deux selon chaque axe.

```ocaml
let coord_noire s = (2 * (s mod p), 2 * (s / p))
```

Pour $s=6$ et $p=4$, la colonne vaut $2$ et la ligne $1$ ; d'où la case $(4,2)$.

### Q25
> [!INDICATION]
> Vérifier le bord dans la coordonnée qui change. Un simple test sur l'intervalle des numéros de sommets est-il suffisant pour un pas horizontal ?

#### Solution

Tester les coordonnées dans la grille des sommets, de dimensions $p$ par $q$. La direction `N` désigne bien les lignes de numéros **croissants**.

```ocaml
type direction = S | W | N | E

let sommet_direction s d =
  let x = s mod p and y = s / p in
  match d with
  | S when y > 0 -> s - p
  | W when x > 0 -> s - 1
  | N when y + 1 < q -> s + p
  | E when x + 1 < p -> s + 1
  | _ -> -1
```

> [!PIEGE]
> À l'extrémité droite d'une ligne autre que la dernière, `s + 1` est un indice valide, mais c'est le premier sommet de la ligne suivante. Il ne s'agit pas d'un voisin à l'est.

### Q26
> [!INDICATION]
> Les entrées à produire sont indexées par des sommets ; les directions à lire le sont par des couples de coordonnées. Traiter la racine avant d'interroger le pavage.

#### Solution

La racine doit porter `-1`. Pour tous les autres sommets, Q24 donne la bonne case et Q25 réalise le déplacement de Q23.

```ocaml
let phi pavage =
  Array.init (p * q) (fun s ->
    if s = 0 then -1
    else
      let x, y = coord_noire s in
      sommet_direction s pavage.(x).(y))
```

Le pavage est supposé valide : aucune direction lue sur un noir à recouvrir ne pointe hors de l'échiquier. Les `N` conventionnels des blancs et de la case supprimée n'interviennent jamais.

## Partie V — Utilisation du dual pour la construction d'un pavage

**V.A — Graphe dual de $G_{p,q}$**

Un blanc est au croisement de deux arêtes : une qui relie des noirs et une qui relie des faces. Elles ont **le même rang** mais pas les mêmes extrémités. Les variables globales `p`, `q`, `g` et les fonctions admises `numero`, `coord_grise` sont celles de l'énoncé.

### Q27
> [!INDICATION]
> Quelle énumération garantit que l'on ne perdra aucune occurrence d'une arête, même lorsque ses deux numéros de faces sont déjà apparus ?

> [!INDICATION]
> Se placer au milieu d'une arête primale et regarder les deux cases dans la direction perpendiculaire. Utiliser la convention de `numero` aux limites du plateau.

#### Solution

On énumère les **rangs**, donc on traite exactement une fois chaque blanc. La moyenne des coordonnées des deux cases noires donne ses coordonnées entières. Pour une arête verticale, ses faces sont à gauche et à droite ; pour une horizontale, au-dessous et au-dessus. Si l'une des deux cases ainsi calculées est hors du plateau, `numero` donne l'indice de la face extérieure.

```ocaml
let blanc_faces i =
  let s, t = sommets (p, q) i in
  let xs, ys = coord_noire s and xt, yt = coord_noire t in
  let x = (xs + xt) / 2 and y = (ys + yt) / 2 in
  if xs = xt then
    (x, y, numero (x - 1, y), numero (x + 1, y))
  else
    (x, y, numero (x, y - 1), numero (x, y + 1))

let dual () : graphe =
  let d = Array.make ((p - 1) * (q - 1) + 1) [] in
  let m = p * (q - 1) + q * (p - 1) in
  for i = 0 to m - 1 do
    let _, _, f, h = blanc_faces i in
    d.(f) <- h :: d.(f);
    d.(h) <- f :: d.(h)
  done;
  d
```

**Test sur le plus petit carré.** Pour $p=q=2$, il n'y a qu'une face bornée. Ses quatre côtés la séparent tous de l'extérieur : sa liste doit contenir **quatre occurrences** de $0$. Le code les garde et inscrit symétriquement quatre occurrences du sommet intérieur dans la liste de $0$.

**V.B — Dual d'un arbre couvrant**

### Q28
> [!INDICATION]
> Dessiner, dans une face, les segments du centre vers les milieux des côtés. À quoi correspond la région laissée autour de chaque coin quand on assemble les faces ?

#### Solution

Dans une face bornée, les arcs du sommet dual vers les milieux des côtés découpent la face en secteurs, chacun incident à un coin. On fait le même dessin dans la face extérieure en reliant son sommet dual aux milieux des côtés du bord, dans leur ordre cyclique. Ces arcs peuvent être tracés par des lignes polygonales.

Autour d'un sommet primal $s$, les secteurs incidents se raccordent à travers les demi-arêtes issues de $s$. Ils forment une seule région du complémentaire du dessin dual. On ne passe pas de ces secteurs à ceux d'un autre sommet primal sans franchir un arc dual. Ce découpage rend compte de toutes les régions : **une face du dual correspond à un sommet du primal**.

Enfin, le long de $a_i^*$, les deux régions sont celles des deux extrémités de $a_i$. L'arête de rang $i$ de la seconde dualisation joint donc les bons sommets. Ce n'est pas seulement le nombre de sommets que l'on retrouve, mais aussi toutes les incidences : le double dual est isomorphe à $G_{p,q}$.

### Q29
> [!INDICATION]
> La définition du cycle interdit de répéter une arête, pas forcément un sommet. En extraire un contour simple avant de parler d'intérieur.

> [!INDICATION]
> Quelle arête un chemin du dual peut-il emprunter pour franchir un côté de ce contour ?

#### Solution

Sur le cycle, choisir une portion fermée de longueur positive minimale entre deux occurrences d'un même sommet, en autorisant le départ et l'arrivée du cycle entier. Elle n'a pas de répétition intermédiaire. Dans le dessin du quadrillage, c'est un contour polygonal simple fait d'arêtes de $B$.

Pour justifier la séparation, on lance depuis un point une demi-droite de direction fixée, non parallèle aux côtés du contour, et on note la parité du nombre d'intersections. Si la demi-droite passe par un sommet, on la décale légèrement. Les deux décalages donnent la même parité, car deux intersections peuvent apparaître ou disparaître ensemble, ou l'intersection simplement passer d'un côté incident à l'autre. La parité est donc constante le long d'un trajet qui ne franchit pas le contour. Elle change quand le point de départ traverse un côté du contour loin de ses extrémités.

Les deux faces de part et d'autre d'une arête du contour ont ainsi des parités différentes. Or un arc dual ne coupe qu'une arête primale, celle qui lui correspond. Pour changer de parité, il faudrait utiliser une duale d'une arête du contour. La définition de $B^*$ a précisément retiré toutes ces duales. **Il n'y a pas de chemin dans $B^*$ entre les deux faces.**

> [!PIEGE]
> Avec la convention du sujet, $B^*$ n'est pas l'image directe de $B$. Il faut dualiser les arêtes du **complémentaire** de $B$. Sans ce complément, l'argument de séparation ne fonctionnerait pas.

### Q30
> [!INDICATION]
> L'absence de cycles et la connexité échangent leurs rôles par l'argument de séparation. Pour obtenir la condition manquante d'un arbre, compter les arêtes.

> [!INDICATION]
> Comparer $m$ avec la somme des nombres d'arêtes attendus pour un arbre sur les noirs et un arbre sur les faces.

#### Solution

En développant les expressions du sujet, on trouve

$$m=(n-1)+(n^*-1).$$

Supposons $B$ arbre couvrant. Puisque $B$ est connexe, $B^*$ ne peut avoir de cycle : en effet, la preuve de Q29 s'applique au dessin dual, dont les faces représentent par Q28 les sommets du primal. Même deux arêtes parallèles distinctes forment, si elles sont toutes deux prises, un contour fermé entre leurs deux sommets. Ensuite, le complément de $n-1$ arêtes a exactement $n^*-1$ arêtes. **Acyclique avec ce nombre d'arêtes, le graphe de $B^*$ est un arbre** par Q10 ; la preuve par insertions de Q10 vaut également pour les arêtes parallèles.

Réciproquement, si $B^*$ est un arbre, sa connexité et Q29 excluent un cycle primal. Il a $n^*-1$ arêtes, de sorte que $B$ en a $n-1$. Q10 donne à nouveau un arbre. Cela démontre l'équivalence, y compris la propriété de couvrir tous les sommets puisque les deux ensembles de sommets sont fixés dès le départ.

### Q31
> [!INDICATION]
> Combien d'entrées du tableau des pères décrivent des arêtes ? Que code l'unique autre entrée ?

#### Solution

Tout sommet non racine fournit l'arête vers son père et il la fournit une seule fois, puisqu'elle est orientée. La racine est identifiable par `-1`. La fonction `rang` exige des extrémités ordonnées, indépendamment du sens enfant-père.

```ocaml
let vers_couple parent =
  let m = p * (q - 1) + q * (p - 1) in
  let b = Array.make m false and r = ref (-1) in
  Array.iteri (fun s t ->
    if t = -1 then r := s
    else b.(rang (p, q) (min s t, max s t)) <- true) parent;
  (!r, b)
```

> [!PIEGE]
> La longueur de `b` est le nombre d'arêtes du **graphe**. Le nombre de cases vraies est le nombre d'arêtes de **l'arbre**. Ce n'est pas la même dimension.

### Q32
> [!INDICATION]
> Partir de la racine : lors de la première découverte d'un sommet, quelle information est immédiatement disponible ?

> [!INDICATION]
> Dans le dual du petit carré de Q27, le couple des numéros des extrémités permet-il de retrouver le côté du carré ?

#### Solution

Voici un parcours en profondeur du primal.

1. Marquer tous les sommets non découverts, sauf $r$, découvert avec père `-1`.
2. Depuis un sommet $s$ découvert, lire sa liste de voisins. Pour un voisin $t$ non découvert, calculer le rang de l'arête en présentant les deux numéros dans l'ordre croissant.
3. Si le booléen correspondant est vrai, inscrire $s$ comme père de $t$ et lancer le parcours depuis $t$. Reprendre ensuite la lecture des voisins de $s$.
4. Renvoyer le tableau : tous les sommets sont atteints par connexité de l'arbre. Le chemin de découverte est le chemin de la racine dans l'arbre, puisqu'il n'y en a qu'un.

**Transposition au dual.** Le principe du parcours fonctionne, mais l'étape « retrouver le rang avec $s,t$ » ne fonctionne pas telle quelle. Dans le dual de $G_{2,2}$, par exemple, le même couple $\{0,1\}$ correspond aux quatre côtés. Pour adapter l'algorithme, parcourir les rangs dont le booléen dual est vrai, obtenir les faces de chacun avec `blanc_faces` et fabriquer les listes de l'arbre seul. On peut alors y faire le parcours sans filtre. On peut aussi étiqueter chaque incidence du graphe entier par son rang.

> [!METHODE]
> Une représentation peut suffire à répondre à « quel est le père ? » sans suffire à répondre à « par quelle arête le rejoint-on ? ». La distinction devient visible dès qu'il y a des arêtes parallèles.

### Q33
> [!INDICATION]
> Faire jouer au tableau résultat le rôle de tableau des marques. Inscrire une marque au moment de la découverte, avant l'appel récursif.

#### Solution

La sentinelle `-2` signifie « non découvert » ; ainsi `-1`, réservé à la racine, compte bien comme une marque de découverte.

```ocaml
let vers_parent (r, b) =
  let parent = Array.make (p * q) (-2) in
  let rec visite s =
    List.iter (fun t ->
      if parent.(t) = -2 &&
         b.(rang (p, q) (min s t, max s t)) then begin
        parent.(t) <- s;
        visite t
      end) g.(s)
  in
  parent.(r) <- -1;
  visite r;
  parent
```

La condition combine deux filtres distincts : il faut que le sommet soit nouveau **et** que l'arête soit dans l'arbre choisi. Parcourir simplement `g` sans le second filtre produirait en général un autre arbre couvrant.

### Q34
> [!INDICATION]
> Séparer le coût de fabrication du tableau résultat du coût de son remplissage. Pour le parcours, additionner les longueurs des listes effectivement ouvertes.

#### Solution

Dans `vers_couple`, créer `b` coûte un temps proportionnel à $m$. Chacune des $n$ entrées de `parent` déclenche ensuite un traitement constant : la recherche du rang n'est qu'un calcul arithmétique.

Dans `vers_parent`, créer le tableau des marques coûte un temps proportionnel à $n$. Chaque sommet est découvert une fois et sa liste est lue une fois. Le nombre d'éléments de listes examinés est donc $2m$, même si seules $n-1$ arêtes provoquent une découverte.

**Les deux conversions prennent un temps $\mathcal{O}(n+m)$.** Sur un quadrillage, $m$ est lui-même d'ordre $n$ ; la forme en $n+m$ fait apparaître les deux parcours de données.

### Q35
> [!INDICATION]
> Les deux tableaux de booléens ont-ils les mêmes indices ? Distinguer la transformation des booléens du choix de la racine duale.

#### Solution

Le rang $i$ du primal correspond au rang $i$ du dual. Chaque fois que le premier est retenu, le second ne l'est pas, et inversement. La racine demandée dans le dual est toujours la face extérieure.

```ocaml
let arbre_dual parent =
  let _, b = vers_couple parent in
  vers_parent_etoile (0, Array.map not b)
```

Aucune recherche de nouveau numéro d'arête n'est nécessaire. C'est précisément l'intérêt de la conversion intermédiaire de Q31.

**V.C — Calcul du pavage associé à un arbre couvrant**

### Q36
> [!INDICATION]
> Pour recouvrir chaque case colorée une seule fois, utiliser une propriété des arêtes **sortantes** d'un arbre orienté vers sa racine.

> [!INDICATION]
> Si le père est la face extérieure, raisonner sur les côtés de la face enfant et sur les blancs déjà utilisés par le primal, non sur une position de l'extérieur.

#### Solution

Orientons chacun des deux arbres vers sa propre racine $0$ : un coin noir pour le primal, la face extérieure pour le dual. Tout sommet non racine a exactement une arête sortante.

- **Dominos noirs.** L'arête qui part de $s$ désigne le blanc à mi-chemin de $s$ et de son père. Placer le domino de la case noire de $s$ à ce blanc.
- **Dominos gris entre faces bornées.** L'arête qui part d'une face $f$ vers une autre face bornée traverse le blanc de leur côté commun. Placer le domino de la case grise de $f$ à ce blanc.
- **Dominos gris vers l'extérieur.** Énumérer les côtés de $f$ donnant sur l'extérieur. Pour chacun, son blanc porte le rang d'une arête du primal. Retenir le côté dont le rang **n'est pas pris par l'arbre primal** : le domino doit aller du gris vers ce blanc du bord. Un tel côté existe puisque le père de $f$ est $0$. S'il en existait deux, l'arbre dual contiendrait deux arêtes de $f$ à $0$ et donc un cycle, ce qui est impossible.

Chaque noir présent et chaque gris est utilisé une fois, comme enfant. Chaque blanc est utilisé une fois également : celui d'un rang retenu au primal par le premier procédé, tous les autres par le second arbre. Les placements relient dans chaque cas deux cases adjacentes. On a donc un pavage de tout l'échiquier privé du coin ; la lecture de ses dominos noirs restitue l'arbre de départ. **C'est bien l'image réciproque cherchée.**

> [!PIEGE]
> La donnée `parent_etoile.(f) = 0` n'indique pas une direction géométrique. Pour $G_{2,2}$, cette donnée est même identique pour les quatre choix possibles du côté de sortie. Il faut le rang de l'arête ou, ce qui revient au même ici, l'information sur les blancs laissés libres.

### Q37
> [!INDICATION]
> Quelle boucle permet de garantir, par sa seule indexation, que chaque blanc est utilisé exactement une fois ?

> [!INDICATION]
> Une fois l'arête choisie, tester lequel de ses deux sommets a l'autre pour père. On dispose alors des coordonnées d'une case colorée et de son blanc.

#### Solution

On tire l'arbre primal avec Wilson. On conserve à la fois ses booléens `b` et les pères de l'arbre dual construit comme en Q35. Pour chaque rang :

1. `blanc_faces` fournit le blanc et les deux faces, même au bord ;
2. `b.(i)` indique **dans quel arbre** travailler ;
3. le test du père identifie l'enfant dans cet arbre. La direction du domino est le vecteur unitaire de sa case colorée au blanc.

```ocaml
let direction_vers (u, v) (x, y) =
  match x - u, y - v with
  | 0, -1 -> S
  | -1, 0 -> W
  | 0, 1 -> N
  | 1, 0 -> E
  | _ -> invalid_arg "direction_vers"

let pavage_aleatoire () =
  let parent = wilson g 0 in
  let _, b = vers_couple parent in
  let pe = vers_parent_etoile (0, Array.map not b) in
  let pav = Array.make_matrix (2 * p - 1) (2 * q - 1) N in
  Array.iteri (fun i pris ->
    let x, y, f, h = blanc_faces i in
    let u, v =
      if pris then
        let s, t = sommets (p, q) i in
        coord_noire (if parent.(s) = t then s else t)
      else
        coord_grise (if pe.(f) = h then f else h)
    in
    pav.(u).(v) <- direction_vers (u, v) (x, y)) b;
  pav
```

Dans la branche duale, si $f=0$, le test `pe.(f) = h` est faux et l'enfant choisi est $h$. Si $h=0$, le père de $f$ sur cette arête est bien $0$ et l'enfant est $f$. On ne demande donc **jamais** les coordonnées grises de la face extérieure. De plus, la boucle fixe le blanc *avant* d'examiner les pères : il n'y a aucune ambiguïté de côté.

La matrice est indexée par colonne puis ligne. Son initialisation à `N` assure la convention demandée pour toutes les cases où aucune direction ne doit être écrite.

### Q38
> [!INDICATION]
> Distinguer deux objectifs : obtenir un pavage variable, ou permettre tous les pavages du rectangle. Un bord que l'on remplit toujours de la même manière a-t-il un effet sur le second objectif ?

> [!INDICATION]
> Pour le second objectif, essayer d'inclure le rectangle voulu dans un échiquier plus grand du type déjà traité. Chercher un complément qui, une fois isolé, se pave de façon unique.

#### Solution

**Méthode par rejet, qui permet tous les pavages.** On recommence avec un nouveau tirage lorsqu'un domino franchit la séparation entre le rectangle visé et son complément.

| Rectangle voulu | Domaine sur lequel lancer la méthode | Cases à écarter lors d'un tirage accepté |
|---|---|---|
| $2p$ colonnes, $2q-1$ lignes | $E'_{p+1,q}$ | La colonne $x=0$, privée du coin |
| $2p$ colonnes, $2q$ lignes | $E'_{p+1,q+1}$ | La colonne $x=0$ et la ligne $y=0$, sans le coin |

Dans le premier cas, la partie écartée a $2q-2$ cases en colonne : dès qu'elle est isolée, sa première case doit être appariée à la suivante, et ainsi de suite, sans aucun choix. Dans le second, le coin retiré sépare une bande verticale de $2q$ cases et une bande horizontale de $2p$ cases. Ces bandes ne partagent pas de côté entre elles et chacune a un seul pavage.

**Pourquoi le rejet convient.** Tout pavage du rectangle s'étend par ces bandes en un pavage accepté, et ce prolongement est unique. Chaque arbre prescrit peut être produit par Wilson avec une probabilité positive : il suffit de suivre sa chaîne de pères à chaque marche jusqu'au premier sommet déjà greffé. Le rectangle admet au moins le pavage tout horizontal ; la probabilité d'acceptation est donc positive et les répétitions indépendantes finissent presque sûrement. Si le tirage des pavages du grand domaine est uniforme, le tirage conditionnel puis la restriction le sont aussi : tous les résultats ont le même nombre d'antécédents acceptés, à savoir un.

**Variante sans rejet, avec bord imposé.** Partir d'un tirage sur $E'_{p,q}$, lui adjoindre une colonne à gauche et rétablir le coin manquant. Apparier ce coin à la case du bas de la nouvelle colonne ; les $2q-2$ cases restantes de la colonne se remplissent verticalement. On a le premier format. Ajouter en haut une ligne de $2p$ cases pavée par $p$ dominos horizontaux donne le second. C'est bien aléatoire à l'intérieur, mais des pavages possibles sont exclus par la prescription de bord.

## Bilan

Trois questions permettent de contrôler toute la construction :

1. **Qu'est-ce qui est représenté par un père ?** Dans la structure de partition, c'est un lien de recherche ; dans Wilson, c'est une arête effectivement greffée ; dans le dual, ce n'est qu'un numéro de face et pas nécessairement l'identité de l'arête.
2. **Où s'arrête la lecture ?** Le signe code la racine en Q11, `fin` borne le chemin en Q18, et `-2` marque l'absence ou la non-découverte dans les tableaux de pères. Confondre deux de ces conventions modifie l'algorithme.
3. **Qu'est-ce qui est compté une seule fois ?** Une fusion utile fait perdre une composante ; un enfant prend une arête vers son père ; un blanc possède un rang, affecté à un seul des deux arbres. Ces trois faits fournissent les vérifications de correction sans avoir à simuler de grands exemples.

Pour retravailler le sujet, le chemin à trois sommets suffit à tester la terminaison de Wilson, et le carré $G_{2,2}$ à tester toute la difficulté des arêtes duales parallèles.
