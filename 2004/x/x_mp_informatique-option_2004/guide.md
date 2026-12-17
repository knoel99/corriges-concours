# X MP — Informatique (option) 2004 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

**Langage choisi — Caml, dans la syntaxe OCaml.** L'épreuve « Médians et Convexité » dure quatre heures, sans calculatrice. Les deux problèmes sont indépendants.

- **Q1 à Q10 — Sélection.** On cherche l'élément de rang donné dans une liste d'entiers distincts. Le premier pivot donne un algorithme facile à écrire mais de coût quadratique dans le pire cas. En choisissant le pivot par groupes de cinq, on obtient une garantie linéaire. Les points délicats sont le décompte des éléments éliminés et la manière d'utiliser les deux termes récursifs.
- **Q11 à Q17 — Géométrie algorithmique.** Le signe d'un déterminant permet de reconnaître une région du plan. Ces régions sont rangées dans un arbre de recherche dont les feuilles décrivent les secteurs extérieurs. L'enjeu est de réutiliser la même descente pour l'appartenance et pour la tangente.

Q1 à Q4 et Q11 permettent d'établir rapidement les outils de chaque problème. Pour Q9, dessinez un groupe de cinq dans l'ordre de ses valeurs. Pour Q12 à Q16, gardez une figure annotée avec les flèches de parcours et suivez une requête à la fois. Le code travaille dans le modèle usuel à coût unitaire, avec des entiers intermédiaires représentables.

## Premier problème — Sélection

La sélection utilise des rangs qui commencent à $1$. Une liste chaînée se décompose en tête et queue en temps constant. Son parcours se fait cellule par cellule. Pour l'analyse récursive, distinguez le coût payé par l'appel courant et le coût des appels qu'il déclenche.

**Rappel de cours.** Dans un arbre d'appels, chaque nœud représente un sous-problème. Si le traitement local est linéaire en sa taille, on peut additionner les tailles des sous-problèmes d'un même niveau. La profondeur à elle seule ne donne pas le coût total.

### Q1

> [!INDICATION]
> En parcourant la liste, demandez-vous quelle information conserver après avoir traité une cellule.

#### Solution

```ocaml
type ensemble = int list

let card (x : ensemble) =
  let rec compter total = function
    | [] -> total
    | _ :: suite -> compter (total + 1) suite
  in
  compter 0 x
```

Chaque cellule augmente le compteur d'une unité. **Le temps est en $\Theta(n)$ pour $n\ge 1$.**

L'invariant est que `total` compte les cellules de la partie déjà parcourue. À l'appel initial, cette partie est vide. À la fin du parcours, elle est égale à la liste entière.

### Q2

> [!INDICATION]
> Reprenez le compteur de Q1 et choisissez dans quel cas l'incrémenter.

#### Solution

```ocaml
let nPetits p (x : ensemble) =
  let rec compter total = function
    | [] -> total
    | e :: suite ->
        let ajout = if e < p then 1 else 0 in
        compter (total + ajout) suite
  in
  compter 0 x
```

Une comparaison est effectuée par cellule. **Le temps est en $\Theta(n)$ pour $n\ge 1$.**

L'invariant de Q1 porte ici sur les seules valeurs qui passent le test. Sur la liste $[4;7;2;4]$, prise comme simple exemple de parcours, avec $p=4$, seule la valeur $2$ augmente le compteur. Dans le problème de sélection, les valeurs sont distinctes.

### Q3

> [!INDICATION]
> Accumulez les éléments que vous voulez garder. Quel effet a l'ajout de chaque élément en tête de l'accumulateur ?

#### Solution

```ocaml
let filtrer garde (x : ensemble) =
  let rec parcourir retenus = function
    | [] -> List.rev retenus
    | e :: suite ->
        let retenus = if garde e then e :: retenus else retenus in
        parcourir retenus suite
  in
  parcourir [] x

let partitionP p x = filtrer (fun e -> e < p) x
let partitionG p x = filtrer (fun e -> e > p) x
```

Les tests sont stricts et l'ordre initial des éléments retenus est rétabli par le renversement final. **Chacune des deux fonctions prend un temps $\Theta(n)$ pour $n\ge 1$.**

> [!METHODE]
> Le préfixe parcouru donne un accumulateur en ordre inverse. Le renversement à la fin coûte au plus un second parcours de longueur $n$. Ce soin rend l'analyse de Q5 immédiate sur une liste croissante.

### Q4

> [!INDICATION]
> Situez le pivot par rapport au rang demandé en comptant les éléments plus petits.

> [!INDICATION]
> Si vous cherchez dans la grande partie, comptez les éléments retirés avant le nouvel élément de rang un.

#### Solution

Pour un pivot $p$, son rang $r$ vaut

$$
r=1+\texttt{nPetits}(p,X).
$$

Pour $k<r$, le rang cherché reste $k$ parmi les petits. Pour $k>r$, on retire les $r-1$ petits et le pivot, donc le rang parmi les grands est $k-r$. Chaque appel récursif a lieu sur un ensemble strictement plus petit.

```ocaml
let selonPivot chercher k p x =
  let r = 1 + nPetits p x in
  if k < r then chercher k (partitionP p x)
  else if k > r then chercher (k - r) (partitionG p x)
  else p

let rec elementDeRang k = function
  | [] -> invalid_arg "rang hors de l'ensemble"
  | p :: suite -> selonPivot elementDeRang k p suite
```

**Pour tout rang valide, la fonction renvoie l'élément demandé.** Le calcul du rang du pivot sur la queue est correct, puisque le pivot lui-même ne compte pas parmi les petits.

Par exemple, sur $[7;2;11;5;9]$, il y a deux éléments sous le pivot $7$, qui a donc le troisième rang. Pour trouver le quatrième élément, on cherche le premier dans $[11;9]$ et on obtient $9$.

> [!PIEGE]
> Le décalage est le nombre de petits **plus le pivot**. Décaler seulement de `nPetits p x` déplacerait d'une position toute réponse située au-dessus de $p$.

### Q5

> [!INDICATION]
> Imaginez une liste dont la tête est toujours un élément extrême après filtrage. Quel rang faut-il demander pour prolonger les appels ?

#### Solution

Pour une liste de taille $m$, l'appel fait un travail local en $\Theta(m)$ et poursuit sur au plus $m-1$ éléments. Une liste croissante et la recherche du maximum réalisent toutes les tailles de $n$ à $1$, car le filtre conserve l'ordre et chaque pivot est le minimum restant. Même pour un rang $k$ fixé, un ordre croissant donne $k$ appels et un ordre décroissant en donne $n-k+1$. Le plus long des deux parcours comporte au moins $(n+1)/2$ appels, en partant de la taille $n$. La somme des coûts donne

$$
\boxed{M(n)=\Theta(n^2)}.
$$

Avec la racine à profondeur zéro, la recherche du maximum sur la liste croissante atteint la profondeur $n-1$. Pour établir l'ordre quadratique, il faut également compter le travail au long de ce chemin. La suite des tailles décroît d'une unité à chaque appel, et la somme de ces tailles est $n(n+1)/2$.

### Q6

> [!INDICATION]
> Dans la somme donnée, comparez les deux tailles qui encadrent le pivot. Exprimez le maximum à l'aide du minimum.

> [!INDICATION]
> Une fois le coefficient de $cn$ obtenu, imposez que le terme local puisse y être ajouté.

#### Solution

La somme des termes $\max(i-1,n-i)$ est donnée par

$$
\sum_{i=1}^{n}\max(i-1,n-i)=n^2-\sum_{i=1}^{n}\min(i,n+1-i).
$$

Pour $n=2h$, la somme des minima vaut $h(h+1)$. Pour $n=2h+1$, elle vaut $(h+1)^2$. Dans les deux cas, elle est au moins $n^2/4$. Supposons par récurrence forte $T(j)\le cj$ pour tout $j<n$. Alors

$$
T(n)\le\ell n+\frac{3c}{4}n.
$$

Avec $c=4\ell$, le membre de droite vaut $cn$. L'initialisation est $T(0)=0$. Ainsi

$$
\boxed{T(n)\le 4\ell n}.
$$

Par exemple, quand $n=6$, les minima apparaissent dans l'ordre $1,2,3,3,2,1$. La symétrie permet de ramener leur somme à celle des premiers entiers. L'analyse utilise la moyenne des tailles possibles, parce que remplacer tous les termes par le seul maximum $n-1$ ramènerait à une majoration quadratique.

> [!METHODE]
> Justifiez que les indices des deux termes de la récurrence sont strictement inférieurs à $n$ avant d'appliquer l'hypothèse de récurrence forte.

### Q7

> [!INDICATION]
> Peut-on réutiliser la sélection dans un groupe de taille fixée ? Relisez le terme de la récurrence de Q9 pour interpréter le dernier groupe.

#### Solution

On prend les $\lfloor n/5\rfloor$ groupes **complets** de cinq éléments consécutifs. Les éventuels éléments restants ne participent pas à la formation de $Y$.

```ocaml
let medians (x : ensemble) =
  let rec grouper retenus = function
    | a :: b :: c :: d :: e :: suite ->
        let milieu = elementDeRang 3 [a; b; c; d; e] in
        grouper (milieu :: retenus) suite
    | _ -> List.rev retenus
  in
  grouper [] x
```

La sélection du troisième élément coûte un temps borné dans chaque groupe. **Le temps de `medians` est en $\Theta(n)$.**

Une sélection pouvant être coûteuse sur une grande liste reste ici de taille $5$. Pour une liste de $12$ éléments, on forme deux groupes et les deux derniers entiers resteront disponibles pour la partition de Q8. Les indices d'un groupe complet vérifient $5i+5\le n$.

### Q8

> [!INDICATION]
> Réutilisez la règle de changement de rang de Q4 avec un pivot obtenu par un appel sur la liste des médianes.

> [!INDICATION]
> Pour le terme exact de Q9, réfléchissez à une façon de raccourcir de quelques éléments la partie retenue tout en sachant où se trouve le rang cherché.

#### Solution

Pour une liste de taille inférieure à cinq, on utilise la sélection de Q4. Sinon on sélectionne récursivement le médian inférieur de $Y$. Le pivot obtenu appartient à $X$. La partition porte sur tout $X$, y compris le reste de la division en groupes.

Pour respecter exactement la borne de Q9, si la partie retenue dépasse $7\lfloor n/10\rfloor+4$, on extrait son minimum. Si le rang vaut un, c'est la réponse. Sinon on décrémente le rang et on réitère jusqu'à respecter la borne. Q9 montre qu'au plus deux extractions suffisent.

```ocaml
let rec limiter chercher limite taille k x =
  if taille <= limite then chercher k x
  else
    match x with
    | [] -> invalid_arg "rang hors de l'ensemble"
    | premier :: suite ->
        let minimum = List.fold_left min premier suite in
        if k = 1 then minimum
        else
          limiter chercher limite (taille - 1) (k - 1)
            (partitionG minimum x)

let rec elementDeRangBis k (x : ensemble) =
  match medians x with
  | [] -> elementDeRang k x
  | y ->
      let rangMedian = (card y + 1) / 2 in
      let p = elementDeRangBis rangMedian y in
      let limite = 7 * (card x / 10) + 4 in
      let poursuivre rang partie =
        limiter elementDeRangBis limite (card partie) rang partie
      in
      selonPivot poursuivre k p x
```

Les extractions préservent l'élément recherché et corrigent son rang. Les deux appels récursifs éventuels de `elementDeRangBis` portent sur des tailles strictement inférieures à celle de $X$. Une récurrence, avec Q4 pour la partition et les cas de base, établit que **la fonction renvoie l'élément de rang $k$**.

Avec quatre médianes, la division entière de $4+1$ par $2$ donne le rang $2$, qui est bien l'un des deux rangs médians. Les deux appels récursifs n'ont pas le même but. Celui sur $Y$ fabrique un pivot, tandis que celui sur la partie retenue porte la requête d'origine, avec son nouveau rang.

Si la partie retenue a $13$ éléments et que la limite est $11$, une demande de rang $9$ devient une demande de rang $7$ après deux extractions. Les rangs $1$ et $2$ se terminent pendant les extractions.

### Q9

> [!INDICATION]
> Dans combien de groupes la médiane est-elle du bon côté du pivot ? Dans un tel groupe, combien de valeurs sont garanties du même côté ?

> [!INDICATION]
> Séparez les cas selon le reste de la division par dix, puis additionnez les deux tailles qui alimentent les appels récursifs.

#### Solution

Posons $m=\lfloor n/5\rfloor$. Pour $n\ge 5$, au moins $\lceil m/2\rceil$ médianes sont inférieures ou égales à $p$, et au moins autant sont supérieures ou égales à $p$. Chacun des groupes de la première catégorie contient au moins trois éléments inférieurs ou égaux à $p$. Chacun des groupes de la seconde catégorie en contient au moins trois supérieurs ou égaux à $p$. La taille $s$ de la partie stricte explorée avant les extractions vérifie donc

$$
s\le n-3\lceil m/2\rceil.
$$

Écrivons $n=10q+r$, avec $0\le r\le 9$. Pour $0\le r\le 4$, on a $m=2q$, et $s$ est au plus $7q+4$. Pour $5\le r\le 9$, on a $m=2q+1$, et $s$ est au plus $7q+6$. Ainsi, au plus deux extractions suffisent pour atteindre la borne imprimée. Leur coût s'ajoute au travail local en $O(n)$.

Notons $M'(n)$ le pire coût sur les tailles au plus $n$, pour disposer d'une borne croissante. La formation de $Y$, la partition et les extractions prennent ensemble au plus $\ell'n$ opérations, quitte à augmenter $\ell'$ pour couvrir les cas de base. Le membre de droite ci-dessous croît avec $n$, ce qui permet de prendre le maximum sur toutes les tailles au plus $n$.

$$
\boxed{M'(n)\le \ell'n+M'\bigl(\lfloor n/5\rfloor\bigr)+M'\bigl(7\lfloor n/10\rfloor+4\bigr)}.
$$

Pour les tailles effectives des appels, la borne sur $s$ donne

$$
m+s\le n-\frac m2.
$$

Comme $\lfloor n/5\rfloor\ge n/10$ pour $n\ge 5$, on obtient

$$
m+s\le\frac{19n}{20}.
$$

Par récurrence forte sur la taille exacte, si les appels plus petits coûtent au plus $c'$ fois leur taille, le coût à la taille $n$ est au plus $\ell'n+c'(19n/20)$. Les cas $1\le n<5$ sont couverts par $\ell'n$. Il suffit donc de prendre $c'=20\ell'$. La borne sur les tailles exactes entraîne la même borne sur leur maximum, avec $M'(0)=0$.

$$
\boxed{M'(n)\le 20\ell'n}.
$$

Dans un groupe initial trié, les trois valeurs allant de la plus petite à la médiane sont garanties sous le pivot dès que la médiane elle-même est sous le pivot, au sens large. Le raisonnement symétrique s'applique à la recherche dans les petits. Les garanties des groupes s'ajoutent parce que les groupes sont disjoints. Le groupe qui contient le pivot peut contribuer à chacun des deux raisonnements, utilisés séparément.

> [!PIEGE]
> Le facteur $7$ est à l'extérieur du plancher. Avec $n=19$, on a trois groupes complets. En plaçant trois valeurs au plus égales au pivot dans chacun des deux groupes qui fournissent les deux plus petites médianes, on peut laisser $13$ valeurs au-dessus du pivot. La borne du sujet vaut $11$. Les extractions de Q8 absorbent cet écart.

**Autre façon de lire la récurrence.** Avec les tailles affichées, leur somme est majorée par $9n/10+4$. Dès $n=80$, cela fait au plus $19n/20$. Cette preuve aussi laisse $1/20$ de la borne pour le travail local, en faisant couvrir par le choix de $\ell'$ les coûts des tailles initiales.

### Q10

> [!INDICATION]
> Refaites le décompte de Q9 avec un groupe plus petit. Comparez la somme des deux tailles récursives au nombre d'éléments de départ.

> [!INDICATION]
> Bornez la durée du travail à chaque niveau puis comptez les niveaux jusqu'aux cas de base.

#### Solution

Avec des groupes complets de trois, posons $m=\lfloor n/3\rfloor$. Une médiane de groupe garantit deux éléments du côté considéré, d'où

$$
s\le n-2\lceil m/2\rceil.
$$

Ainsi $m+s\le n$. Les tailles autorisées par la majoration sont de l'ordre de $n/3$ et de $2n/3$. La somme des fractions vaut $1$, ce qui enlève la marge nécessaire pour absorber le coût local linéaire dans une récurrence avec une borne $cn$.

Pour $n\ge 3$, on a $m\ge n/5$, donc chacun des deux appels a une taille au plus $4n/5$. Dans l'arbre des appels, la somme des tailles à chaque niveau est au plus $n$, et il y a $O(\log n)$ niveaux. **Cette analyse garantit un pire coût en $O(n\log n)$ avec des groupes de trois.**

La récurrence majorante qui alloue systématiquement les tailles $m$ et $n-m$ a un coût en $\Theta(n\log n)$ si elle facture un travail proportionnel à la taille. Dans ses premiers $\Theta(\log n)$ niveaux, la somme des tailles reste $n$, puisque chaque fils reçoit au moins le quart de la taille de son père dès que celle-ci vaut au moins $12$. La différence d'ordre ainsi démontrée porte sur le majorant. Établir le même ordre pour le pire coût effectif demanderait une famille d'entrées qui réalise des tailles comparables à celles du majorant à suffisamment de niveaux.

Comparez les deux arbres d'appels. Pour les groupes de cinq, la somme des tailles se contracte d'un facteur uniforme à chaque niveau. La somme des coûts est alors majorée par une série géométrique. Pour les groupes de trois, la somme des tailles est seulement non croissante. Une majoration linéaire du coût à chaque niveau s'accumule donc sur une profondeur logarithmique.

> [!PIEGE]
> La récurrence majorante peut combiner des sous-problèmes de tailles extrêmes, même si la relation entre leurs données empêche de réaliser tous ces extrêmes sur une seule entrée. Pour prouver une minoration, il faut un argument sur les entrées.

## Second problème — Localisation dans un polygone convexe

Dans le plan cartésien direct, un produit vectoriel signé se calcule avec un déterminant à deux lignes. Le signe distingue les deux demi-plans ouverts, et la valeur nulle repère la droite support. Une permutation cyclique des trois points conserve le signe. L'échange de deux points le renverse.

**Rappel de cours.** Un polygone convexe parcouru dans le sens antihoraire est à gauche de chacun de ses côtés orientés. Les droites qui portent les deux côtés d'un sommet délimitent un cône contenant le polygone. Une combinaison de deux vecteurs de ce cône avec des coefficients positifs ou nuls reste dans ce cône.

### Q11

> [!INDICATION]
> Traduisez les trois points en deux vecteurs issus de $P$ et cherchez une expression qui change de signe si vous échangez les vecteurs.

#### Solution

```ocaml
type point = { x : int; y : int }

let orientation p q r =
  let d = (q.x - p.x) * (r.y - p.y)
        - (q.y - p.y) * (r.x - p.x) in
  if d > 0 then 1 else if d < 0 then -1 else 0
```

Pour des demi-droites définies, le déterminant est le produit des longueurs des vecteurs par $\sin\alpha$. **Son signe donne les trois valeurs demandées.** Si un vecteur est nul, le code retourne $0$ par convention.

Par exemple, avec $P=(0,0)$ et $Q=(2,0)$, la valeur du déterminant est le double de l'ordonnée de $R$. Elle est positive au-dessus de la droite et négative en dessous. Le test fonctionne de la même façon après une rotation directe du repère.

### Q12

> [!INDICATION]
> Tracez séparément le support du premier rayon et son sens de parcours. Placez ensuite la corde à l'horizontale.

> [!INDICATION]
> À l'altitude de $T$, recensez les pièces du zigzag qui coupent l'horizontale. Comment distinguer le cas où deux rayons la rencontrent ?

#### Solution

La demi-droite entrante est le prolongement de $Q_1Q_2$ au-delà de $Q_2$, parcouru vers $Q_2$. On prend la **région fermée** à droite du zigzag simple. Orientons les abscisses selon la corde $Q_2R_2$ et les ordonnées vers sa gauche. Le rayon entrant occupe le demi-plan opposé à $Q_1$ et le rayon sortant celui opposé à $R_1$. Un rayon collinéaire à la corde reste sur son axe.

Sur une horizontale qui coupe un seul rayon, la région est le demi-plan droit de la pièce correspondante, restreint à cette horizontale. Lorsque les deux rayons sont présents, l'entrant précède le sortant en abscisse près de la corde. Cet ordre persiste puisqu'ils ne se croisent pas. En dessous de la corde, la droite du parcours est entre eux, d'où la conjonction des deux tests. Au-dessus, c'est l'extérieur de cet intervalle, d'où la disjonction. Sans rayon sur l'horizontale, on est à droite en dessous de la corde. Pour une ordonnée nulle, la fermeture du côté inférieur donne le segment et la partie voulue de ses prolongements.

```ocaml
let aDroiteDe q1 q2 r1 r2 t =
  let cote = orientation q2 r2 t in
  let entree = orientation q2 r2 q1 in
  let sortie = orientation q2 r2 r1 in
  let adEntree = orientation q2 q1 t <= 0 in
  let adSortie = orientation r1 r2 t <= 0 in
  if cote <= 0 then
    (entree <= 0 || adEntree) && (sortie <= 0 || adSortie)
  else
    (entree < 0 && adEntree) || (sortie < 0 && adSortie)
```

Dans les zigzags du polygone, $Q_1$ est à gauche de la corde et $R_1$ est à droite, au sens large. **Le test prend un temps constant.**

Pour lire les signes dans le repère choisi, placez $Q_2$ à l'origine et $R_2$ à droite sur l'axe horizontal. Si $Q_1$ est au-dessus, son rayon se prolonge sous l'axe et se parcourt vers le haut. Sur une horizontale sous la corde, la droite de ce rayon est alors du côté des abscisses croissantes. Si le rayon sortant coupe lui aussi cette horizontale, il se parcourt vers le bas, avec sa droite du côté des abscisses décroissantes. C'est l'origine de la conjonction dans la branche inférieure.

> [!PIEGE]
> Le support $Q_1Q_2$ est orienté dans le sens $Q_2$ vers $Q_1$ pour tester sa droite. Employer `orientation q1 q2 t <= 0` à la place échangerait les côtés sur cette pièce.

### Q13

> [!INDICATION]
> Associez à un nœud l'intervalle des indices des secteurs sous ce nœud. Quelle opération sur l'intervalle contrôle les hauteurs ?

> [!INDICATION]
> Choisissez une représentation des sommets qui permette de lire chaque extrémité de l'intervalle en temps constant.

#### Solution

On traite les sommets dans l'ordre antihoraire, comme sur la figure. On considère les sommets au sens de coins du polygone, avec deux côtés adjacents de supports distincts. Si la liste est donnée dans le sens horaire, on inverse l'ordre après le premier sommet.

Le constructeur `batir i m` traite les $m$ secteurs consécutifs commençant à $s_i$. Avec $j=i+m$, il représente la région $\rho(P_{i-1}P_iP_{j-1}P_j)$. Pour $m=1$, on crée une feuille. Sinon on partage le nombre de secteurs en deux entiers qui diffèrent d'au plus un. Le milieu $k$ fournit le secteur initial $s_k$ du fils droit et le sommet $P_k$ du triangle $P_iP_kP_j$. À la racine, les deux arcs sont complémentaires et leurs zigzags parcourent en sens opposés la même séparation du plan.

```ocaml
type listePoints = point list

type arbre =
  | Racine of arbre * arbre
  | Noeud of point * point * point * point * arbre * arbre
  | Feuille of point * point * point

let construire (polygone : listePoints) =
  let sommets =
    match polygone with
    | a :: (b :: c :: _ as suite) ->
        if orientation a b c > 0 then polygone
        else a :: List.rev suite
    | _ -> invalid_arg "il faut au moins trois sommets"
  in
  let tab = Array.of_list sommets in
  let n = Array.length tab in
  let p i = tab.((i + n) mod n) in
  let rec batir i m =
    let j = i + m in
    if m = 1 then Feuille (p (i - 1), p i, p j)
    else
      let g = m / 2 in
      let k = i + g in
      Noeud (p (i - 1), p i, p (j - 1), p j,
             batir i g, batir k (m - g))
  in
  let g = n / 2 in
  Racine (batir 1 g, batir (1 + g) (n - g))
```

Avec une feuille de hauteur $0$, la hauteur d'un sous-arbre de $m$ feuilles vaut $\lceil\log_2 m\rceil$, par récurrence sur le partage en deux. Les hauteurs des deux fils diffèrent d'au plus $1$, y compris à la racine. L'arbre contient $n$ feuilles et $n-1$ nœuds à deux fils. Le tableau et la création des nœuds donnent **un temps de construction $\Theta(n)$**.

Pour les sept sommets du dessin, la racine commence au secteur $s_1$. Le fils gauche traite $s_1,s_2,s_3$ et le droit traite $s_4,s_5,s_6,s_0$. Le recours au modulo permet de passer de $s_6$ à $s_0$ sans introduire de cas supplémentaire dans la récursion.

> [!METHODE]
> L'équilibre est une propriété des hauteurs. Ici, diviser en deux le nombre de feuilles garantit cet équilibre, car la hauteur de la construction est explicitement connue en fonction du nombre de feuilles. La conversion en tableau garantit de son côté que l'accès aux sommets coûte le même temps à tout niveau.

### Q14

> [!INDICATION]
> Ramenez un nœud de région à un seul secteur. Quels indices coïncident parmi les quatre points du zigzag ?

#### Solution

On appelle **`aDroiteDe precedent sommet sommet suivant t`**, avec `precedent` valant $P_{i-1}$, `sommet` valant $P_i$ et `suivant` valant $P_{i+1}$. Le segment médian est $[P_i,P_{i+1}]$, suivi du prolongement du même côté. Avec les frontières incluses, le secteur vérifie les deux conditions

$$
\operatorname{orientation}(P_{i-1},P_i,T)\ge 0.
$$

$$
\operatorname{orientation}(P_i,P_{i+1},T)\le 0.
$$

Le quatrième argument géométrique est le sommet suivant. La longueur d'un intervalle de secteurs vaut un à la feuille, donc son sommet courant est aussi le troisième point du zigzag. Cela transforme les deux dernières pièces en un côté orienté prolongé par une demi-droite de même direction.

### Q15

> [!INDICATION]
> Conservez à chaque étape l'information que le point appartient à la région du nœud courant.

> [!INDICATION]
> Distinguez le côté physique du polygone, la diagonale intérieure et le prolongement extérieur d'un côté.

#### Solution

On compte le bord comme appartenant au polygone. À chaque nœud, on descend dans un fils dont la région fermée contient $T$, en donnant priorité au gauche si les deux tests réussissent. Quand aucun des deux tests ne réussit, $T$ appartient au triangle résiduel du nœud courant. Ce cas est exclu à la racine, dont les fils couvrent le plan. Dans une feuille $s_i$, la partie commune du secteur et du polygone est le côté $[P_i,P_{i+1}]$. Sur une frontière commune, les deux branches admissibles donnent donc le même verdict d'appartenance.

```ocaml
let dansRegion a t =
  match a with
  | Racine _ -> true
  | Noeud (q1, q2, r1, r2, _, _) -> aDroiteDe q1 q2 r1 r2 t
  | Feuille (a, b, c) -> aDroiteDe a b b c t

let localiser a t =
  let rec descendre = function
    | Feuille (a, b, c) -> Some (a, b, c)
    | Racine (g, d) | Noeud (_, _, _, _, g, d) ->
        if dansRegion g t then descendre g
        else if dansRegion d t then descendre d
        else None
  in
  descendre a

let surSegment a b t =
  orientation a b t = 0
  && min a.x b.x <= t.x && t.x <= max a.x b.x
  && min a.y b.y <= t.y && t.y <= max a.y b.y

let aLInterieurDe a t =
  match localiser a t with
  | None -> true
  | Some (_, b, c) -> surSegment b c t
```

**Le pire temps de recherche est en $\Theta(\log n)$** sur l'arbre construit. Il y a au plus deux tests de zigzag par niveau, et un point dans l'intérieur d'un secteur extérieur de profondeur maximale suit un chemin jusqu'à sa feuille.

Lorsque les deux tests réussissent, le point est sur une frontière commune. Choisir le fils gauche conserve l'invariant d'appartenance à la région courante. Quand le point finit sur le support d'un côté, les bornes de `surSegment` font la différence entre le côté du polygone et son prolongement. Par exemple, sur le support horizontal du côté de $(0,0)$ à $(4,0)$, le point $(6,0)$ satisfait le test d'alignement et échoue au test d'abscisse.

> [!PIEGE]
> À un nœud interne, « aucun des deux fils » signifie que le point est dans le triangle entre les fils. Il faut utiliser l'invariant de descente, qui garantit déjà l'appartenance à la région du père.

### Q16

> [!INDICATION]
> Demandez-vous où se termine la descente précédente lorsque le point est extérieur.

> [!INDICATION]
> Orientez la droite issue de $T$ vers le sommet à tester. Quelle condition sur ses deux voisins suffit, par convexité, pour obtenir un support ?

#### Solution

Un point $T$ extérieur atteint une feuille $s_i$, puisque les triangles résiduels sont dans le polygone. Les deux inégalités de Q14, par permutation des arguments du déterminant, donnent

$$
\operatorname{orientation}(T,P_i,P_{i-1})\le 0.
$$

$$
\operatorname{orientation}(T,P_i,P_{i+1})\le 0.
$$

Par convexité, les vecteurs de $P_i$ vers les autres sommets appartiennent au cône engendré par les deux vecteurs de $P_i$ vers ses voisins. Le déterminant étant linéaire, tous les sommets sont à droite de la droite orientée $TP_i$, au sens large. **Cette droite est la tangente gauche et $P_i$ est un point de contact.** Si le support contient un côté, une de ses extrémités convient.

```ocaml
let tangenteG a t =
  match localiser a t with
  | Some (_, b, c) when not (surSegment b c t) -> b
  | _ -> invalid_arg "le point doit etre exterieur"
```

**Le pire temps de recherche est en $\Theta(\log n)$.**

On peut interpréter les deux signes de Q14 comme le passage entre une arête dont $T$ est à gauche au sens large et une arête dont $T$ est à droite au sens large. C'est cette transition qui sélectionne le support gauche vu depuis $T$. Pour un carré à côtés parallèles aux axes et un observateur à droite à mi-hauteur, le contact gauche est le coin inférieur droit. En regardant vers l'ouest, l'observateur a bien le sud à sa gauche.

> [!METHODE]
> Pour étendre un test local à tous les sommets, écrivez chaque vecteur depuis $P_i$ comme combinaison à coefficients positifs ou nuls des deux directions incidentes. Les deux signes locaux suffisent alors par linéarité.

### Q17

> [!INDICATION]
> Cherchez une transformation qui échange gauche et droite. Surveillez son effet sur le sens de parcours du polygone.

#### Solution

On réfléchit le polygone par la transformation $(x,y)\mapsto(y,x)$, puis on inverse l'ordre des sommets pour le retraverser dans le sens antihoraire. On construit un second arbre. On applique `tangenteG` à l'image de $T$ et on réfléchit le sommet obtenu pour revenir au repère initial. La réflexion échange gauche et droite et préserve l'incidence et la convexité. **On obtient la tangente droite, avec un prétraitement supplémentaire en $\Theta(n)$ et une recherche en $\Theta(\log n)$.**

La transformation qui échange les coordonnées est sa propre inverse. Elle sert donc à la fois à préparer les sommets, à transformer la requête et à rendre le point de contact dans le repère initial.

## Bilan

- **Sélection.** Travaillez la mise à jour du rang après un filtre, puis reprenez Q5 et Q6 pour distinguer pire cas et cas moyen. En Q9 et Q10, la somme des tailles des deux appels récursifs détermine l'efficacité de la majoration.
- **Géométrie.** Refaites Q12 et Q14 avec des flèches. Gardez à part les trois types de frontière de Q15, côté physique, diagonale et prolongement. L'arbre des secteurs se construit en temps linéaire et une requête se traite par une seule descente logarithmique.
- **Méthodes transférables.** Le comptage par blocs disjoints sert à établir des garanties de taille. Le déterminant permet d'éviter le calcul d'angles. Un invariant de descente permet de réutiliser un même parcours pour décider l'appartenance et produire un sommet de contact.
