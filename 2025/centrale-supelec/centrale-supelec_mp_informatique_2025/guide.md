# Centrale-Supélec MP — Informatique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment choisir entre deux trains si l'un est plus rapide et l'autre moins cher ? L'épreuve ne fixe pas de conversion entre argent et temps. Elle demande de conserver **tous les compromis que l'on ne peut améliorer sur un critère sans perdre sur un autre**. La difficulté algorithmique est de repérer le plus tôt possible les solutions qu'il est inutile de prolonger.

- **I, Q1–Q8.** Construire une file de priorité persistante en OCaml : filtrage, partage des listes, récursion sur les enfants d'un arbre. Bien distinguer coût d'une suppression et coût d'une séquence d'opérations.
- **II, Q9–Q21.** Passer de l'ordre total à l'ordre produit. Deux algorithmes de calcul des minimaux sont à justifier : un balayage après tri dans le plan, une mise à jour d'antichaîne en dimension quelconque.
- **III, Q22–Q34.** Comparer des mots de longueurs différentes. Les outils décisifs sont les chemins d'automate, les états d'un automate déterministe et les opérations de clôture des langages réguliers.
- **IV, Q35–Q42.** Adapter Dijkstra. L'unité de travail n'est plus le sommet seul, mais un sommet **avec un poids**. La preuve porte sur les préfixes de chemins optimaux.

Sur les 4 heures, une répartition possible est de garder 35 minutes pour I, 50 pour II, 75 pour III, 65 pour IV et 15 pour la relecture. Les premières fonctions, la lecture de la figure 3 et Q35 sont des points d'entrée rapides. Q18, Q25 et Q40 méritent un raisonnement écrit au brouillon. III et IV sont indépendantes : un blocage sur les automates ne doit pas empêcher d'aborder le graphe.

Les solutions ci-dessous utilisent les données du texte extrait. Lorsque les flèches d'un dessin ne sont pas conservées, on sépare les conséquences certaines de celles qui exigeraient une lecture du dessin original.

## Partie I — Une file de priorité

**I.1 — Tas d'appariement.** L'invariant est local : le père est inférieur ou égal à chacun de ses enfants. La structure est persistante : construire une nouvelle racine n'oblige pas à recopier les sous-arbres qui n'ont pas changé.

### Q1
> [!INDICATION]
> Sur un chemin de la racine à une feuille, dans quel sens varient les étiquettes ?

#### Solution

Les inégalités parent-enfant se composent le long de tout chemin. La racine est donc un minimum global, même si la liste des enfants n'est pas triée.

```ocaml
type 'a arbre = Vide | Noeud of 'a * 'a arbre list

let min_valeur = function
  | Vide -> invalid_arg "min_valeur"
  | Noeud (x, _) -> x
```

Le filtrage n'inspecte que le constructeur extérieur et lit un champ : **$\Theta(1)$ dans le pire cas**. La branche d'erreur rend la fonction explicite hors de sa précondition.

### Q2
> [!INDICATION]
> Choisir la racine qui peut devenir parent de l'autre. Quelle opération sur une liste permet d'ajouter un enfant sans parcourir ses frères ?

#### Solution

Si l'un des tas est vide, on rend l'autre, ce qui couvre aussi le cas de deux tas vides. Sinon, la racine la plus petite peut recevoir **tout** l'autre tas comme enfant, puisque ce tas est déjà bien ordonné intérieurement.

```ocaml
let fusion a b =
  match a, b with
  | Vide, h | h, Vide -> h
  | Noeud (x, f), Noeud (y, g) ->
      if x <= y then Noeud (x, b :: f)
      else Noeud (y, a :: g)
```

En cas d'égalité on a choisi le premier parent ; les deux choix auraient été licites. La comparaison est comptée à coût constant dans le modèle de l'épreuve.

> [!PIEGE]
> `f @ [b]` ne convient pas : il placerait le nouvel enfant à droite et recopierait la liste `f`. Avec `b :: f`, les anciens enfants restent partagés.

### Q3
> [!INDICATION]
> Représenter l'élément à insérer par le plus petit tas non vide possible avant d'utiliser Q2.

#### Solution

```ocaml
let insere x h = fusion (Noeud (x, [])) h
```

`[]` est ici une **liste** d'enfants, tandis que `Vide` est un **arbre** sans racine. La construction de la feuille coûte un temps constant ; la fusion n'inspecte pas ses descendants ni ceux de `h`. **Pire cas : $\Theta(1)$.**

### Q4
> [!INDICATION]
> Après les insertions, écrire la liste des enfants dans son ordre réel, pas dans leur ordre d'arrivée.

> [!INDICATION]
> À chaque suppression, écrire sur une ligne les résultats des fusions par couples. Sur la ligne suivante seulement, les réunir en partant de la droite.

#### Solution

Écrivons $x(f,g)$ lorsque $f$ et $g$ sont, dans cet ordre, les enfants de $x$. Les insertions gardent 0 à la racine et placent chaque nouvel enfant **en tête**, ce qui donne $0(6,5,4,3,2,1)$.

| Opération | Tas à réunir après appariement | Résultat de la réunion de droite à gauche |
|---|---|---|
| Supprimer 0 | $5(6)$, $3(4)$, $1(2)$ | $1(5(6),3(4),2)$ |
| Supprimer 1 | $3(5(6),4)$, $2$ | $2(3(5(6),4))$ |

À la première ligne, $3(4)$ devient d'abord enfant de 1, puis $5(6)$ est placé devant lui. À la seconde ligne, la feuille 2, sans partenaire dans le premier passage, participe bien au second. Le tas demandé est :

```text
2
└─ 3
   ├─ 5
   │  └─ 6
   └─ 4
```

### Q5
> [!INDICATION]
> Traiter à part les listes où aucun couple ne peut être formé.

> [!INDICATION]
> Après avoir formé la première paire, que doit avoir calculé l'appel sur le reste pour qu'une seule fusion suffise au retour ?

#### Solution

```ocaml
let rec fusion_par_paires = function
  | [] -> Vide
  | [a] -> a
  | a :: b :: r ->
      let p = fusion a b in
      let h = fusion_par_paires r in
      fusion p h
```

L'appel récursif renvoie **un tas**, et non la liste des paires restantes. Sur six arbres donnant les paires $P_1,P_2,P_3$, le calcul final est la fusion de $P_1$ avec la fusion de $P_2$ et $P_3$. Le regroupement à droite résulte ainsi de la remontée des appels. Le cas `[a]` conserve l'éventuel dernier arbre.

### Q6
> [!INDICATION]
> Quelle partie de l'arbre intervient dans le calcul du nouveau tas ? Combien de sous-arbres peut-elle contenir ?

#### Solution

```ocaml
let suppression_min = function
  | Vide -> Vide
  | Noeud (_, enfants) -> fusion_par_paires enfants
```

Éliminer la racine retire une occurrence du minimum ; tous les autres nœuds se retrouvent dans les tas que l'on fusionne. Si la racine a $k$ enfants, Q5 fait un travail constant par paire, donc le coût est $\Theta(1+k)$. Une racine peut avoir pour enfants les $n-1$ autres nœuds : il suffit d'insérer les éléments en ordre strictement croissant. **Le coût maximal pour un tas de taille $n$ est $\Theta(n)$.**

> [!PIEGE]
> La borne admise pour une séquence depuis le tas vide ne dit pas que chaque suppression, prise isolément, coûte $O(\log n)$.

**I.2 — Tri par tas.** Pour trier, on peut oublier la forme des arbres ; il suffit de connaître les effets des trois opérations sur le multiensemble des étiquettes.

### Q7
> [!INDICATION]
> Séparer la construction de la file et sa vidange. Dans quel ordre sortent les éléments d'une file à priorité minimale ?

#### Solution

```ocaml
let tri l =
  let h = List.fold_left (fun t x -> insere x t) Vide l in
  (* extraire : 'a arbre -> 'a list ; renvoie le contenu trie. *)
  let rec extraire t =
    match t with
    | Vide -> []
    | Noeud _ -> min_valeur t :: extraire (suppression_min t)
  in
  extraire h
```

Le pli gauche insère les éléments dans l'ordre de lecture de `l`. À la vidange, le premier élément produit est inférieur ou égal à tous ceux qui restent. La suppression enlève un seul nœud, donc même les répétitions sont correctement rendues. Il y a $n$ insertions, $n$ lectures du minimum et $n$ suppressions. La borne admise pour cette séquence de $3n$ opérations donne **$O(n\log n)$** au total ; les constructions de cellules de la liste résultat coûtent $O(n)$.

### Q8
> [!INDICATION]
> Chercher des insertions qui ne laissent jamais plusieurs enfants à réunir lors de la vidange. Tenir compte du sens du pli de Q7.

#### Solution

Si l'entrée est strictement décroissante, la nouvelle feuille est chaque fois plus petite que la racine en place. Elle devient racine avec **un seul enfant**, l'ancien tas. À la fin de la construction on a une chaîne. Chaque suppression dévoile le maillon suivant et coûte un temps constant : ce cas coûte $O(n)$. Aucune exécution sur $n$ éléments ne peut coûter moins que la production des $n$ cellules de sortie, d'où **$\Theta(n)$ dans le meilleur cas**.

> [!METHODE]
> Pour un meilleur cas exact, fournir à la fois une famille d'entrées réalisant la borne supérieure et une borne inférieure indépendante des entrées.

## Partie II — Optimums de Pareto

Un **minimum** est inférieur ou égal à tout élément de l'ensemble ; un **minimal** n'a aucun élément strictement en dessous de lui dans l'ensemble. Pour un ordre partiel, l'absence de minimum n'empêche pas l'existence de plusieurs minimaux.

### Q9
> [!INDICATION]
> Pour disqualifier un trajet, chercher un seul témoin. Il peut y avoir égalité sur certains attributs.

#### Solution

Le trajet **(d)** a pour triplet $(5,1,40)$. Face à **(b)** il donne la même durée et le même nombre de changements pour 40 euros au lieu de 50. Face à **(f)** il donne la même durée, un changement au lieu de deux et 40 euros au lieu de 100. Dans chacun des cas, il n'aggrave rien et améliore au moins un critère. Ni (b) ni (f) n'est donc minimal.

**II.1 — Notion d'optimum de Pareto et ordre partiel**

### Q10
> [!INDICATION]
> Supposer un instant que le minimum lexicographique soit strictement dominé. Examiner le premier indice différent entre lui et son dominateur.

#### Solution

Soit $m$ le minimum lexicographique. Si $y\prec m$ pour l'ordre produit, toutes les coordonnées de $y$ sont inférieures ou égales à celles de $m$ et au moins une diffère. Au premier indice différent, la coordonnée de $y$ est donc strictement inférieure. C'est précisément la condition pour que $y$ **précède strictement $m$ dans l'ordre lexicographique**, impossible pour $y\in X$. Ainsi $m$ est un optimum de Pareto.

> [!PIEGE]
> L'implication inverse entre les deux comparaisons est fausse : $(1,10)$ précède $(2,3)$ lexicographiquement, mais ne le domine pas. Cette distinction interviendra dans Dijkstra.

**II.2 — Cas de la dimension 1**

### Q11
> [!INDICATION]
> Amorcer la recherche du minimum avec une valeur réellement présente dans la liste.

#### Solution

```ocaml
let element_minimal = function
  | [] -> invalid_arg "element_minimal"
  | x :: r -> List.fold_left min x r
```

Après la lecture de chaque nouvel entier, `min` met à jour le minimum courant. L'initialisation par `x` évite toute hypothèse sur le signe des entiers. En dimension 1 l'ordre est total : ce minimum est bien l'unique minimal.

**II.3 — Cas de la dimension 2**

### Q12
> [!INDICATION]
> Sur un dessin des couples, chercher pour chaque point s'il en existe un autre à la fois à sa gauche et en dessous de lui, égalité autorisée sur un axe.

#### Solution

$$\boxed{\min(\mathrm{ex1})=\{(1,3),(2,2),(4,1)\}}$$

### Q13
> [!INDICATION]
> Traduire séparément les contraintes sur les deux axes. Le test demandé porte sur l'ordre large.

#### Solution

```ocaml
type tuple = int * int

let inferieur ((a, b) : tuple) ((c, d) : tuple) =
  a <= c && b <= d
```

Le « et » impose que la seconde inégalité reste nécessaire même si la première est stricte. Écrire simplement `x <= y` pour les couples utiliserait au contraire le premier attribut pour départager à lui seul deux couples de premières coordonnées différentes.

### Q14
> [!INDICATION]
> Chercher deux configurations extrêmes de points : dans la première toutes les comparaisons sont possibles, dans la seconde aucune comparaison entre points distincts ne l'est.

#### Solution

Puisque $X$ est fini non vide, son minimum lexicographique existe et Q10 fournit au moins un minimal. À l'autre extrême, il ne peut bien sûr y avoir plus de minimaux que de points :

$$\boxed{1\leq |\min(X)|\leq n}$$

Pour atteindre 1, prendre les $(i,i)$ avec $1\leq i\leq n$ : $(1,1)$ est inférieur ou égal à tous les points. Pour atteindre $n$, prendre les $(i,-i)$ : si la première coordonnée d'un point est plus petite que celle d'un autre, sa seconde est plus grande. **Chaque point est alors minimal.**

### Q15
> [!INDICATION]
> Faire le tri avant le premier appel à `w`. Pour écrire les retours, repérer quelles branches ont laissé un `x ::` en attente.

#### Solution

Codons les **positions dans l'ordre trié** :

| Lettre | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|
| Couple | $(1,3)$ | $(1,4)$ | $(2,2)$ | $(2,9)$ | $(3,3)$ | $(4,1)$ | $(5,7)$ |

Dans la branche vraie, `y` disparaît et `x` reste en compétition. Dans la branche fausse, `x` sort du calcul récursif, mais sera placé dans le résultat. Cela donne la trace complète :

```text
-> w [A;B;C;D;E;F;G]
  -> w [A;C;D;E;F;G]
    -> w [C;D;E;F;G]
      -> w [C;E;F;G]
        -> w [C;F;G]
          -> w [F;G]
            -> w [F]
            <- [F]
          <- [F]
        <- [C;F]
      <- [C;F]
    <- [C;F]
  <- [A;C;F]
<- [A;C;F]
```

Les deux ajouts différés sont celui de $C$, lorsque son successeur est $F$, et celui de $A$, lorsque son successeur est $C$.

### Q16
> [!INDICATION]
> Il n'est pas nécessaire que l'argument récursif soit littéralement la queue de la liste. Chercher une mesure entière commune aux deux branches.

#### Solution

Le tri termine d'après l'hypothèse du sujet. Pour `w`, prenons comme variant $m$ le nombre d'éléments de l'argument. S'il existe une paire de tête, l'appel sur `x :: z` comme celui sur `y :: z` a pour variant $m-1$. Une seule branche est exécutée. Une suite d'entiers naturels ne peut décroître strictement à l'infini, et pour $m\leq 1$ le résultat est rendu directement. La remontée ne comporte que des retours ou des constructions de cellules : **`elements_minimaux` termine**.

### Q17
> [!INDICATION]
> Chiffrer séparément le tri et le travail supplémentaire. `::` n'a pas le coût d'une concaténation.

#### Solution

Pour $n\geq 1$, il y a $n-1$ étapes traitant une paire et une étape de base. À chacune, le test `inferieur` sur des entiers et les opérations de tête de liste sont en temps constant. Même `x :: z` ne recopie pas `z`. Le coût après le tri est donc **$\Theta(n)$**, auquel s'ajoute le coût du tri : au total **$O(n\log n)$**. Pour l'entrée vide, le balayage est immédiat.

### Q18
> [!INDICATION]
> Prouver par récurrence la spécification de `w` sur les listes déjà triées. Supprimer un point ne doit pas faire apparaître de « faux » minimal.

> [!INDICATION]
> Dans la branche qui restitue `x`, comparer les secondes coordonnées de `x` et `y`, puis se demander qui pourra encore dominer un point de `z` que `x` dominait.

#### Solution

La propriété à établir est : **pour toute liste lexicographiquement triée, sans doublons, `w` renvoie exactement ses minimaux**. Elle est vraie pour la liste vide et pour un singleton. Dans `x :: y :: z`, le premier terme $x$ est minimal par Q10.

1. **Si `inferieur x y` est vrai**, $y$ est strictement dominé par $x$, les deux couples étant distincts. En retirant $y$, on ne perd pas de minimal ; on n'en crée pas non plus, puisque tout point que dominait $y$ est encore dominé par $x$. La liste `x :: z` représente donc le bon sous-problème.
2. **Si le test est faux**, écrivons $x=(a,b)$, $y=(c,d)$. Les premières coordonnées étant triées, $a\leq c$. L'échec du test impose donc $b>d$. Prenons un point de `z` que $x$ domine. Sa première coordonnée est au moins $c$ par le tri, et sa seconde est au moins $b$, donc strictement plus grande que $d$. **$y$ le domine aussi.** Ainsi, dans `y :: z`, aucun point ne devient minimal du seul fait qu'on a mis $x$ de côté. Il faut et il suffit d'ajouter $x$ aux minimaux de cette queue.

Dans chaque branche la liste passée à `w` est plus courte et toujours triée sans doublons ; l'hypothèse de récurrence s'applique. Enfin `tri_lexico` ne modifie pas l'ensemble représenté.

> [!METHODE]
> « La tête est minimale » explique pourquoi on peut la rendre. Cela n'explique pas encore pourquoi on peut l'oublier dans l'appel récursif. La deuxième moitié de la preuve identifie le point qui prend le relais pour écarter les éléments dominés.

**II.4 — Cas général.** Sans coordonnées accessibles, on ne peut plus exploiter les records décroissants d'une seconde coordonnée. On maintient explicitement l'ensemble des minimaux déjà rencontrés.

### Q19
> [!INDICATION]
> Traduire « il existe » par un parcours de liste. Attention à l'ordre des arguments du prédicat.

#### Solution

```ocaml
let existe_plus_petit u liste =
  List.exists (fun v -> inferieur v u) liste
```

On utilise ici `inferieur` du type abstrait `element`. Un témoin est un **élément de la liste** inférieur ou égal à l'argument, pas l'inverse. Sans témoin, notamment pour la liste vide, `List.exists` renvoie `false`.

### Q20
> [!INDICATION]
> Décrire les anciens éléments qui doivent rester, et non ceux qui doivent disparaître : c'est la condition attendue par `List.filter`.

#### Solution

```ocaml
let ajoute_plus_petit u liste =
  u :: List.filter (fun v -> not (inferieur u v)) liste
```

Cette fois le test de suppression est dans l'autre sens : on supprime $v$ si $u\preceq v$. Un élément incomparable à $u$ doit rester. La fonction ajoute toujours $u$ ; c'est en Q21 que l'on décidera de l'appeler ou non.

### Q21
> [!INDICATION]
> Maintenir les minimaux du préfixe lu. Pourquoi suffit-il de chercher parmi eux pour savoir si une nouvelle valeur est dominée ?

> [!INDICATION]
> Pour la complexité, majorer la taille de l'accumulateur plutôt que la taille du préfixe entier.

#### Solution

```ocaml
let elements_minimaux liste =
  List.fold_left
    (fun m u ->
       if existe_plus_petit u m then m
       else ajoute_plus_petit u m)
    [] liste
```

L'invariant du pli est que `m` représente exactement les minimaux des éléments déjà lus. Il est vrai pour le préfixe vide. Dans un ensemble fini, en descendant strictement à partir d'un élément non minimal on finit sur un minimal. Ainsi, si un ancien élément est inférieur ou égal à $u$, un ancien **minimal** l'est également.

- Si Q19 réussit, $u$ n'apporte pas de nouveau minimal. Les données n'ayant pas de doublons, le témoin lui est strictement inférieur.
- Sinon aucun ancien élément ne domine $u$. Il faut conserver $u$ et retirer exactement ceux des anciens minimaux qu'il domine. Un ancien non-minimal ne devient pas minimal lorsqu'on ajoute un point.

L'invariant est donc préservé. Les points de `m` sont simultanément deux à deux incomparables et appartiennent à $X$ ; la largeur $k$ borne leur nombre, même si certains ne seront pas minimaux à la fin. Chaque étape fait au plus deux parcours de `m`, donc **au plus $2nk$ appels à `inferieur`**.

> [!PIEGE]
> La taille de la frontière finale ne borne pas en général toutes les tailles intermédiaires. C'est la largeur de l'ensemble d'entrée qui donne la borne uniforme.

## Partie III — Éléments minimaux d'un langage régulier

**III.1 — Éléments minimaux d'un langage.** Pour tester $v\preceq u$, on aligne les mots **sur le début**. Il faut que $v$ ne soit pas plus long, et comparer les lettres de même position jusqu'à la fin de $v$. On ne cherche pas une sous-suite de lettres à des positions arbitraires.

### Q22
> [!INDICATION]
> Examiner ce que devient la condition sur les lettres quand le mot de gauche a longueur zéro. Pour la réciproque, revenir à la définition de $\min(L)$.

#### Solution

Pour tout $u$, la longueur de $\varepsilon$ est au plus celle de $u$ et il n'y a aucune inégalité de lettres à vérifier. Si $\varepsilon\in L$, il est donc inférieur à tous les autres mots du langage et c'est le seul minimal. En sens inverse, si $\min(L)=\{\varepsilon\}$, le mot vide appartient à $\min(L)$ et donc à $L$. Cela établit bien l'**équivalence**, y compris lorsque l'on envisage le langage vide, pour lequel les deux assertions sont fausses.

### Q23
> [!INDICATION]
> Le langage peut être infini, mais pas son ensemble de mots d'une longueur fixée. Faire un premier choix sur la longueur, puis un second choix à longueur égale.

#### Solution

L'ensemble non vide des longueurs possède un plus petit entier $\ell$. Parmi les mots de longueur $\ell$ appartenant à $L$, choisissons le premier $u$ pour l'ordre lexicographique : ils sont en nombre fini puisque l'alphabet est fini. Si $v\prec u$ avec $v\in L$, sa longueur ne peut être inférieure à $\ell$, donc elle vaut $\ell$. À cette longueur les mots sont des tuples, et la domination stricte impose de précéder strictement $u$ lexicographiquement. Cela contredit le choix de $u$. **Il existe au moins un minimal, même si le langage est infini.**

### Q24
> [!INDICATION]
> Dans un mot à deux blocs, examiner d'abord les lettres que l'on peut enlever à la fin sans sortir du langage. Traduire ensuite chaque bloc par une expression régulière.

#### Solution

$$\boxed{\min(L_1)=\{a^i b\mid i\geq 1\}}$$

Les expressions $aa^*bb^*$ pour $L_1$ et $aa^*b$ pour ses minimaux suffisent à prouver la régularité demandée. Pour retrouver le résultat : tout $b$ après le premier $b$ peut être enlevé par troncature. En revanche, pour dominer $a^i b$, un mot de $L_1$ ne peut placer son premier $b$ plus tôt, car il serait alors comparé à un $a$. La contrainte de longueur empêche aussi de le placer plus tard. Il ne reste que le mot lui-même.

### Q25
> [!INDICATION]
> Chercher deux opérations qui abaissent un mot : raccourcir son dernier bloc, ou déplacer la frontière entre les deux premiers blocs à longueur totale constante.

> [!INDICATION]
> Pour prouver qu'un candidat est minimal, suivre les positions du premier $b$ et du premier $c$ d'un éventuel dominateur. Pour la non-régularité, chercher un suffixe qui distingue deux nombres différents de $a$ initiaux.

#### Solution

**(a) Élimination des mots non minimaux.** Si $j>i$, alors $j\geq 2$ et $k\geq i+1$. On peut prendre un $b$ au début du deuxième bloc et le changer en $a$. Le nouveau mot $a^{i+1}b^{j-1}c^k$ est valide, a la même longueur et est strictement meilleur à cette position. Si $j\leq i$ mais $k>i$, c'est le dernier $c$ qui est superflu : le mot raccourci vérifie encore les deux contraintes.

**Vérification des candidats.** Considérons $u=a^i b^j c^i$ avec $1\leq j\leq i$, et supposons que $v=a^h b^\ell c^m$ soit un mot de $L_2$ inférieur ou égal à $u$. Le premier $b$ de $v$ ne peut pas être comparé à un $a$ de $u$, ce qui impose $h\geq i$. Son premier $c$ ne peut pas être comparé à un $a$ ni à un $b$, donc $h+\ell\geq i+j$. Enfin $m\geq h$ par appartenance à $L_2$. Les deux quantités $h+\ell$ et $m$ sont ainsi au moins égales aux quantités correspondantes $i+j$ et $i$ pour $u$. Pourtant leur somme, la longueur de $v$, ne doit pas dépasser la longueur de $u$. Les deux bornes sont donc des égalités ; on obtient $m=h=i$, puis $\ell=j$. Il n'y a pas de domination stricte :

$$\boxed{\min(L_2)=\{a^i b^j c^i\mid 1\leq j\leq i\}}$$

**(b) Non-régularité.** Supposons $L_2$ régulier et choisissons un automate fini déterministe complet qui le reconnaît. Il existe deux exposants $1\leq r<s$ pour lesquels la lecture des préfixes $a^r$ et $a^s$ depuis l'état initial aboutit au même état. Toute continuation devrait donner le même verdict. Or avec la continuation $bc^r$, le premier mot est admis, le second ne l'est pas : le bloc final de $c$ est trop court pour $s$. C'est une contradiction. Pour $\min(L_2)$, la même continuation fonctionne : $a^rbc^r$ a exactement la forme voulue, $a^sbc^r$ ne l'a pas.

> [!METHODE]
> Pour réfuter l'existence d'un automate fini déterministe, il suffit de disposer d'une infinité de préfixes deux à deux distinguables. Le suffixe qui les distingue peut dépendre du couple de préfixes choisi.

### Q26
> [!INDICATION]
> Partir d'un langage non régulier connu. Peut-on ajouter un seul mot qui masque sa complexité lorsqu'on ne regarde que les minimaux ?

#### Solution

Prenons $L=L_2\cup\{a\}$. Tous les anciens mots commencent par $a$ et sont plus longs : **$\min(L)=\{a\}$**. Ce singleton est régulier. En revanche si $L$ était régulier, la différence $L\setminus\{a\}$ le serait, car les langages réguliers sont stables par complémentaire et intersection. Cette différence est précisément $L_2$, en contradiction avec Q25. On a donc l'exemple voulu **sans introduire le mot vide**.

**III.2 — Automates finis non déterministes.** Éliminer un état ne consiste pas à oublier les chemins qui l'empruntaient. Il faut représenter tous les passages possibles par cet état dans les étiquettes des arcs restants.

### Q27
> [!INDICATION]
> Ajouter une entrée unique et une sortie unique pour pouvoir éliminer même les anciens états initiaux et terminaux.

> [!INDICATION]
> Pour un passage via l'état éliminé, distinguer l'arc entrant, les éventuels tours de boucle, puis l'arc sortant. Conserver aussi le passage direct.

#### Solution

Écrivons $R_{ij}$ pour l'union des lettres des transitions orientées de $i$ vers $j$, avec $R_{ij}=\varnothing$ s'il n'y en a pas. On note $+$ l'union. La nouvelle entrée $e$ mène par $\varepsilon$ à **chacun** des deux initiaux 0 et 1. Le seul arc vers la nouvelle sortie $f$ provient de 2 et porte $\varepsilon$.

**Supprimer 0.** Pour $i,j\in\{1,2\}$, qui peuvent être égaux, les nouvelles étiquettes sont

$$S_{ij}=R_{ij}+R_{i0}R_{00}^*R_{0j}.$$

Il reste aussi à actualiser les accès depuis $e$. L'accès direct à 1 existe déjà, contrairement à l'accès direct à 2 :

$$\begin{aligned}
U_1&=\varepsilon+R_{00}^*R_{01},\\
U_2&=R_{00}^*R_{02}.
\end{aligned}$$

**Supprimer 1.** Pour atteindre 2 depuis l'entrée, on peut y aller sans 1 ou passer par 1. De même, une boucle en 2 peut être obtenue en faisant un détour par 1 :

$$\begin{aligned}
V&=U_2+U_1S_{11}^*S_{12},\\
B&=S_{22}+S_{21}S_{11}^*S_{12}.
\end{aligned}$$

**Supprimer 2.** On arrive par $V$, on boucle zéro ou plusieurs fois selon $B$, puis on sort par $\varepsilon$. L'expression obtenue est donc

$$\boxed{VB^*}$$

Les seuls symboles à substituer dans cette réponse sont les $R_{ij}$ du dessin initial. Le texte extrait conserve $a,c,c$ mais non les flèches. La légende fixe les initialisations et la terminaison, pas le sens de ces trois transitions ; donner une expression développée en $a,c$ imposerait cette information supplémentaire.

> [!PIEGE]
> Une transition absente se note $\varnothing$, pas $\varepsilon$. L'absence de boucle autorise tout de même zéro tour, car $\varnothing^*=\{\varepsilon\}$.

**III.3 — Automates marqués.** Une marque est portée par une transition. Pour s'en souvenir avec des états ordinaires, il suffit d'un bit de mémoire indiquant si une marque a déjà été franchie.

### Q28
> [!INDICATION]
> Écrire deux lignes pour chaque état d'origine. Dans la copie de départ, séparer les transitions suivant qu'elles portent ou non la lettre marquée.

#### Solution

Dans l'automate de la figure 5, les étiquettes $a,b$ sont groupées entre 0 et 1 puis entre 1 et 2. Le sens se retrouve grâce au langage donné : il faut pouvoir commencer en 0 sur $a$ **et** sur $b$, puis sortir de 1 sur l'une ou l'autre de ces lettres. Le groupe central autorise le séjour en 1 sur $a,b,c$ ; en particulier les $c$ intérieurs successifs doivent se lire sans quitter cet état. Cela représente le choix non déterministe de la dernière lettre, sur laquelle on va en 2. Toutes les transitions sur $a$, et elles seules, sont marquées.

Dans la table ci-dessous, $\widehat q$ signifie « en $q$, sans marque rencontrée », et $q$ « en $q$, marque déjà rencontrée ». **Le seul initial est $\widehat 0$ ; les terminaux sont $0$ et $2$, sans chapeau.**

| Départ | Destinations sur $a$ | Destinations sur $b$ | Destinations sur $c$ |
|---|---|---|---|
| $\widehat 0$ | $1$ | $\widehat 1$ | $\varnothing$ |
| $\widehat 1$ | $1,2$ | $\widehat 1,\widehat 2$ | $\widehat 1$ |
| $\widehat 2$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |
| $0$ | $1$ | $1$ | $\varnothing$ |
| $1$ | $1,2$ | $1,2$ | $1$ |
| $2$ | $\varnothing$ | $\varnothing$ | $\varnothing$ |

Par exemple, depuis $\widehat 1$ sur $a$, on peut rejoindre **1 ou 2 sans chapeau**, selon qu'on poursuit le mot ou qu'on décide qu'il s'agit de la dernière lettre. Sur $b$, les deux possibilités géométriques sont les mêmes mais restent dans la première copie. Le mot `bb` peut aboutir à $\widehat 2$, qui n'est pas terminal ; `ba` peut aboutir à 2, qui l'est.

### Q29
> [!INDICATION]
> Pour un sens de l'égalité, repérer la première transition marquée du chemin. Pour l'autre sens, repérer le changement de copie.

#### Solution

Soit un chemin acceptant de l'automate marqué. Il part d'un initial, arrive en un terminal et possède une première transition marquée. Les transitions qui la précèdent peuvent être suivies entre états à chapeau. Cette marque fait passer à l'état sans chapeau correspondant à son arrivée. Ensuite la seconde copie contient **toutes** les transitions d'origine, même celles qui étaient marquées : on peut finir le même chemin et atteindre le terminal sans chapeau.

En sens inverse, tout chemin acceptant de l'automate ordinaire commence avec un chapeau et finit sans chapeau. Le passage d'une copie à l'autre est nécessaire et provient d'une transition marquée. En oubliant les chapeaux, toutes les transitions se projettent sur des transitions d'origine, avec les bonnes lettres. On obtient donc un chemin acceptant de l'automate marqué. Les deux inclusions prouvent **$L(A^M)=L(\ddot A)$**.

**III.4 — Automate des minimaux.** Plutôt que de certifier qu'aucun mot ne domine l'entrée, on commence par reconnaître l'existence d'un témoin de domination stricte.

### Q30
> [!INDICATION]
> Les mots de $\breve L$ appartiennent-ils nécessairement à $L$ ? Chercher l'opération ensembliste qui ne garde que des mots de $L$.

#### Solution

Un mot de $L$ est non minimal exactement lorsqu'il appartient à $\breve L$. On a donc

$$\boxed{\min(L)=L\setminus\breve L}$$

Si $\breve L$ est régulier, on peut en prendre le complémentaire dans $\Sigma^*$ puis intersecter avec le langage régulier $L$. On obtient un langage régulier. C'est pourquoi il suffit de construire un automate pour les mots **strictement plus grands**.

### Q31
> [!INDICATION]
> Commencer par le cas du terminal, indépendamment du sens des arcs effacés. Pour les autres états, traiter les lettres dans l'ordre $a<b<c$.

> [!INDICATION]
> Une transition d'une lettre plus grande peut déjà exister avec les mêmes extrémités : décider dans quelle catégorie elle doit alors apparaître.

#### Solution

Les initiaux de $\breve A_1^M$ sont toujours **0 et 1**, et **2** est terminal. On décrit l'automate par les lettres de ses arcs pour chaque couple d'états. Comme en Q27, $R_{ij}$ est l'ensemble des lettres allant de $i$ vers $j$ avant transformation.

- **Depuis 2**, effacer les anciennes sorties. Mettre exactement trois boucles, sur $a,b,c$, toutes marquées.
- **Depuis 0 ou 1**, une ancienne transition sur $c$ ne crée aucune transition, car $c$ est maximale. Une ancienne transition sur $a$ crée ou marque, aux mêmes extrémités, les transitions sur $b$ et sur $c$. Elle conserve la transition sur $a$ non marquée.

Plus précisément, pour $i\in\{0,1\}$ et $j\in\{0,1,2\}$, posons $B_{ij}=\{b,c\}$ si $a\in R_{ij}$ et $B_{ij}=\varnothing$ sinon : les seules lettres initialement visibles sont $a$ et $c$.

| De | Vers | Non marqué | Marqué |
|---|---|---|---|
| $i=0,1$ | $j=0,1,2$ | $R_{ij}\setminus B_{ij}$ | $B_{ij}$ |
| $2$ | $0,1$ | rien | rien |
| $2$ | $2$ | rien | $a,b,c$ |

Cette représentation donne toute la transformation, en laissant le sens des anciennes flèches comme donnée de la figure 4 non lisible. Si un ancien $c$ est parallèle à un $a$ de même sens depuis un non-terminal, il figure dans la colonne **marqué** : sa présence avant la transformation ne l'empêche pas de témoigner d'une augmentation.

### Q32
> [!INDICATION]
> Partir d'un témoin $v\prec u$ et d'un chemin reconnaissant $v$. Quel événement rend impossible la poursuite à l'identique de ce chemin dans l'automate modifié ?

> [!INDICATION]
> Distinguer une différence de longueur d'une différence de lettre pour garantir le passage par une marque.

#### Solution

Soit $u\in\breve L$ et choisissons $v\in L$ avec $v\prec u$. Fixons un chemin reconnaissant $v$ dans $A$. Notons $r$ la position de la **première arrivée à un terminal**. Elle est définie puisque le chemin est acceptant ; le chemin peut fort bien avoir visité un terminal avant de finir de lire $v$.

Les $r$ premières transitions partent toutes d'un non-terminal et ont été conservées dans $\Delta'$. Pour chacune, on suit les mêmes extrémités avec la lettre de $u$ : si elle est identique c'est possible, et si elle est plus grande c'est possible par une transition marquée. Une fois au terminal, on peut lire n'importe quelle suite sur ses boucles. On lit donc tout $u$ et on finit dans un terminal.

Reste la condition de marque. Si $r<|u|$, la suite non vide emprunte une boucle marquée. Si $r=|u|$, alors $r\leq |v|\leq |u|$ impose l'égalité des trois longueurs. Comme $v\ne u$, une lettre du préfixe lu a été augmentée strictement. Là encore il y a une marque. **$u$ est accepté par $\breve A^M$.**

> [!PIEGE]
> Suivre le chemin d'origine jusqu'à sa dernière transition sans surveiller les terminaux serait injustifié : les anciennes sorties des terminaux ont été effacées.

### Q33
> [!INDICATION]
> Cette fois, le chemin de départ est dans l'automate marqué. Construire un témoin dans $L$ en remontant à l'origine de chaque transition.

#### Solution

Prenons un chemin marqué acceptant d'étiquette $u$. Arrêtons-le dès sa première arrivée à un terminal. Avant cet arrêt, chaque transition non marquée provient de $\Delta'$ ; on la reprend avec sa lettre. Pour une transition marquée de cette partie du chemin, l'état de départ n'est pas terminal, donc la transition appartient à $M'$. Par définition, il existe une transition d'origine **de mêmes extrémités mais de lettre plus petite**. On choisit ce témoin, même si la transition marquée existait aussi sous sa lettre actuelle dans l'automate d'origine.

On a reconstruit un chemin initial-terminal de $A$, d'étiquette $v\in L$. Sa longueur ne dépasse pas celle de $u$, et chaque lettre est inférieure ou égale à la lettre correspondante de $u$. Si la lecture de $u$ avait continué au terminal, la longueur est strictement moindre. Sinon la marque du chemin acceptant faisait partie des transitions reconstruites et l'une des lettres est strictement moindre. On obtient bien $v\prec u$, donc **$u\in\breve L$**.

### Q34
> [!INDICATION]
> Identifier le rôle distinct de trois résultats : égalité de langages, élimination des marques, opération de clôture.

#### Solution

La construction de Q31, dans sa version générale, part d'un automate fini de $L$. Q32 et Q33 montrent que le langage de l'automate marqué obtenu est **exactement $\breve L$**. Q29 permet de remplacer cet automate marqué par un automate fini ordinaire, donc $\breve L$ est régulier. Enfin Q30 exprime $\min(L)$ comme différence de deux langages réguliers. **Si $L$ est régulier, ses minimaux forment un langage régulier.** Q26 montre que l'on ne peut pas renverser cette implication.

## Partie IV — Meilleurs chemins dans un graphe

Pour un chemin de $m$ arcs, la composante « correspondances » vaut $m-1$. Le poids du chemin vide est donc $(0,-1,0)$ ; chaque prolongement ajoute 1 à la composante centrale. Il y a deux comparaisons dans l'algorithme : « qui traiter d'abord ? » dans la file et « qui est dominé ? » dans le tableau.

### Q35
> [!INDICATION]
> Examiner la comparaison OCaml d'un couple dont la première composante est elle-même un triplet. À quel moment la seconde composante peut-elle intervenir ?

#### Solution

On insère `((temps, correspondances, prix), v)`. Comme l'ordre prédéfini est lexicographique, le tas départage d'abord les triplets. Le sommet $v$ n'intervient que si les deux poids sont identiques, cas où l'algorithme ne prescrit aucun départage. En lisant la racine du tas on récupère donc **un sommet et son poids de priorité minimale**. On peut même y conserver plusieurs entrées identiques : leur traitement ultérieur fera le tri.

### Q36
> [!INDICATION]
> Tenir deux colonnes : les entrées en attente dans la file et les poids déjà acceptés dans `d`. Une entrée enfilée n'est pas encore un poids accepté.

> [!INDICATION]
> Utiliser les trajets à deux ou trois arcs de la figure 3 pour vérifier les sens utiles de la figure 6. Pour départager deux priorités de même durée, regarder la composante centrale avant le prix.

#### Solution

Notons $v:(T,C,P)$ une entrée. À la fin du tour 4, les poids à un arc pour aller en 2 et en 4 sont encore en file. Les arcs utiles aux premières extractions se vérifient malgré la disparition des flèches :

- Le trajet (g) de poids $(4,1,120)$ utilise deux arcs. Il ne passe pas par 1 ni par 3, qui ont déjà été développés sans produire ce poids ; par 4, son premier arc consommerait déjà les 4 heures. Il passe donc par 2 puis emprunte $(1,32)$ vers 5.
- De même (e), de poids $(5,1,90)$, ne peut passer par 2 : le complément à $(3,0,88)$ serait un arc de 2 heures à 2 euros, absent des étiquettes. Il passe donc par 4 puis emprunte $(1,6)$ vers 5.
- Pour (f), de poids $(5,2,100)$, le premier arc vers 4 laisserait une seule heure pour deux arcs. Les développements des trajets par 1 et par 3 ne fournissent pas non plus ce trajet : notamment, par 1 puis 3, on obtient $(4,2,110)$ à l'arrivée. Par 2, il reste 2 heures et 12 euros pour deux arcs, soit les deux étiquettes $(1,6)$. Le trajet est donc $0\to2\to4\to5$.

Une autre étiquette, **3 heures, 5 euros**, n'a pas d'extrémités lisibles. Elle ne peut partir de 0, 1 ou 3 : son prolongement aurait déjà été produit et n'apparaît pas dans l'état donné. On isole sa contribution sans l'inventer.

**Tour 5.** On retire $2:(3,0,88)$. La case de 2 est vide : `d.(2)` devient `[(3,0,88)]`. On ajoute $4:(4,1,94)$ et $5:(4,1,120)$. Si l'arc $(3,5)$ part de 2 vers $x$, on ajoute aussi $x:(6,1,93)$.

**Tour 6.** Parmi les entrées de durée 4, $4:(4,0,84)$ a zéro correspondance et passe la première. Elle est acceptée : `d.(4)` devient `[(4,0,84)]`. On ajoute $5:(5,1,90)$. Si l'arc $(3,5)$ part de 4 vers $x$, on ajoute aussi $x:(7,1,89)$.

**Tour 7.** À durée 4, les priorités à une correspondance passent avant $(4,2,110)$ ; entre $(4,1,94)$ et $(4,1,120)$, la première passe d'abord. On retire donc $4:(4,1,94)$. En 4 on dispose déjà de $(4,0,84)$, qui ne coûte ni plus de temps, ni plus de correspondances, ni plus d'argent. **Rejet : aucun ajout et aucune modification de `d`.**

Pour contrôler le calcul, la partie certaine de la file après ces trois tours est :

| Sommet | Priorités encore en file |
|---|---|
| 5 | $(4,1,120)$ ; $(4,2,110)$ ; $(5,1,40)$ ; $(5,1,50)$ ; $(5,1,90)$ ; $(6,0,60)$ |
| 4 | $(6,1,120)$ |

Il s'y ajoute uniquement l'éventuelle entrée isolée au tour 5 ou 6. L'ambiguïté sur l'arc $(3,5)$ ne change ni le tableau `d` ni les trois décisions d'acceptation ou de rejet.

### Q37
> [!INDICATION]
> Utiliser le tas persistant derrière une référence. Le défiler signifie à la fois lire la racine et remplacer le tas courant.

> [!INDICATION]
> Écrire deux opérations distinctes sur les poids : le test composante par composante et le prolongement par un arc.

#### Solution

On reprend `poids`, `arc` et `reseau_ferroviaire` du sujet. `le_poids : poids -> poids -> bool` teste la domination large. `prolonge : poids -> arc -> poids` ajoute le temps, une unité de changement et le prix de l'arc.

```ocaml
let le_poids ((t,c,p) : poids) ((u,k,q) : poids) =
  t <= u && c <= k && p <= q

let prolonge ((t,c,p) : poids) (e : arc) : poids =
  (t + e.temps, c + 1, p + e.prix)

let dijkstra_pareto (g : reseau_ferroviaire) s =
  let d = Array.make (Array.length g) [] in
  let file = ref (insere ((0,-1,0), s) Vide) in
  while !file <> Vide do
    let p, v = min_valeur !file in
    file := suppression_min !file;
    if not (List.exists (fun q -> le_poids q p) d.(v)) then begin
      d.(v) <- p :: List.filter (fun q -> not (le_poids p q)) d.(v);
      List.iter
        (fun e -> file := insere (prolonge p e, e.dest) !file)
        g.(v)
    end
  done;
  d
```

Le chemin vide commence avec $-1$ au centre : après le premier train on obtient bien zéro correspondance. Le test `List.exists` porte uniquement sur les poids **au même sommet**. Le filtre transpose Q20 à ces poids. Lors d'un rejet il faut quand même avoir retiré l'entrée de la file, ce qui explique la place de `suppression_min`.

> [!PIEGE]
> Ne pas remplacer `le_poids q p` par `q <= p` : un train plus rapide peut être plus cher. Ne pas non plus se contenter de tester la domination stricte : un poids identique déjà développé doit être rejeté.

### Q38
> [!INDICATION]
> Découper le chemin aux deux passages par le même sommet. Comparer les poids avant et après retrait de la portion intermédiaire, en comptant ses arcs.

#### Solution

Entre deux passages par le même sommet on trouve un sous-chemin fermé d'au moins un arc. On le retire ; la partie qui précède se raccorde bien à celle qui suit, donc le nouveau chemin a les mêmes extrémités. Le temps et le prix baissent ou restent égaux car les coûts sont positifs ou nuls. S'il y avait $r\geq 1$ arcs dans la partie enlevée, le nombre total d'arcs diminue de $r$, et le nombre de correspondances aussi. Il y a donc **domination stricte**, même sans utiliser de stricte positivité du prix. Si le chemin fait uniquement un circuit, le chemin qui le domine est le chemin vide au même sommet.

### Q39
> [!INDICATION]
> Raisonner par contradiction : remplacer le préfixe supposé améliorable et garder la fin du trajet. Quelle quantité ajoute cette même fin à chacun des deux poids ?

#### Solution

Soit $S$ le suffixe qui reste après l'arrivée en $u$. Son **incrément** est

$$D(S)=\left(\sum_{e\in S}t(e),\ |S|,\ \sum_{e\in S}p(e)\right),$$

où chaque passage sur un arc est compté. Si le préfixe a poids $\pi$, le chemin entier a poids $\pi\oplus D(S)$. Si un autre chemin arrivait en $u$ avec $\rho\prec\pi$, on pourrait lui adjoindre exactement $S$. Les inégalités larges sur toutes les composantes et l'inégalité stricte sur au moins une seraient conservées par l'addition du même triplet. Cela produirait un chemin vers $t$ de poids strictement meilleur que l'optimum annoncé. **Le préfixe a donc un poids optimal en $u$.**

> [!PIEGE]
> Pour un suffixe de $r$ arcs, l'incrément central est $r$, pas $r-1$. Additionner les poids de deux chemins pris isolément oublierait le changement lors de leur raccordement.

### Q40
> [!INDICATION]
> Un poids strictement meilleur pour l'ordre produit doit passer avant le poids courant dans l'ordre de la file. Mais comment montrer qu'il a effectivement été *découvert* avant l'extraction courante ?

> [!INDICATION]
> Choisir un chemin optimal qui servirait de témoin contre le poids courant, puis suivre ses préfixes successifs. Que signifie un refus de la ligne 6 pour un poids déjà connu comme optimal ?

#### Solution

Deux faits d'ordre sont utiles.

1. **Les extractions ont des priorités lexicographiquement non décroissantes.** Lorsqu'on retire une entrée de priorité minimale, les entrées restées en file ne sont pas plus petites. Chaque nouvelle entrée prolonge le poids retiré par un arc : aucune coordonnée ne baisse et la composante centrale augmente. La nouvelle priorité est donc strictement plus grande lexicographiquement.
2. **Un poids accepté reste en `d`.** Pour le supprimer par domination stricte, il faudrait extraire ultérieurement au même sommet un poids strictement inférieur dans l'ordre produit, donc aussi dans l'ordre lexicographique : le premier fait l'interdit. Un poids égal ne passe pas le test de la ligne 6.

Considérons maintenant l'instant où une entrée $(\pi,v)$ est défilée. Supposons $\pi$ non optimal. Parmi les poids de chemins vers $v$ qui sont inférieurs ou égaux à $\pi$, choisissons leur minimum lexicographique $\rho$. Le choix est possible : ce sont des triplets entiers dans une boîte finie, les composantes étant minorées par $(0,-1,0)$. Comme $\pi$ est strictement dominé, le minimum choisi diffère de $\pi$. Il vérifie $\rho\prec\pi$ et est **globalement optimal** : tout poids qui le dominerait strictement serait dans la même boîte et le précéderait lexicographiquement.

Prenons un chemin de poids $\rho$. Tous ses préfixes ont un poids optimal à leur sommet par Q39. Leurs poids ne dépassent pas $\rho$ lexicographiquement, donc ils précèdent **strictement** $\pi$. Montrons que chacun a déjà été accepté au moment considéré.

- Le préfixe vide correspond à l'entrée initiale, nécessairement traitée en premier.
- Si le poids du préfixe précédent a déjà été accepté, son développement a enfilé le poids du préfixe suivant. Comme ce dernier précède $\pi$, il ne peut être encore en attente à l'extraction de $\pi$. Lors de sa propre extraction, il a été accepté, ou refusé parce qu'un poids inférieur ou égal était déjà présent. Tous les poids présents sont réalisables, puisqu'ils sont construits par prolongements depuis $s$. L'optimalité du préfixe exclut une domination stricte : en cas de refus c'est **le même poids** qui avait déjà été accepté.

Cette récurrence place $\rho$ dans `d.(v)` avant le test de $\pi$, et ce témoin y est resté. Le test doit donc échouer. Par contraposée, **tout poids accepté est un optimum de Pareto**.

La ligne 7 est inutile : après le test on peut simplement ajouter la priorité en tête, sans filtrage. L'optimisation n'autorise pas à figer le **sommet** : d'autres priorités incomparables pourront y être acceptées.

### Q41
> [!INDICATION]
> Pour la terminaison, compter les développements réussis, pas les chemins quelconques du graphe. Pour l'exhaustivité, suivre un chemin optimal jusqu'à sa dernière étiquette.

#### Solution

**Pourquoi la file finit-elle par se vider ?** Un graphe avec circuit peut avoir une infinité de chemins. Cependant, par Q38, les chemins de poids optimaux sont élémentaires ; dans un graphe fini, il n'y a qu'un nombre fini de telles suites d'arcs. Le nombre de couples (sommet, poids optimal) est donc fini. Par Q40, les seuls développements effectués correspondent à ces couples. Chacun est développé au plus une fois : il reste ensuite dans la case de son sommet et le test rejette l'égalité. Chaque développement produit autant d'insertions qu'il y a d'arcs sortants, nombre fini. Avec l'insertion initiale, on a donc un nombre total fini d'insertions. Or chaque tour retire une entrée, même en cas de rejet. **La boucle termine.**

**Pourquoi le tableau est-il exact ?** L'absence de poids indésirable est Q40. Pour l'autre inclusion, fixons un chemin optimal. Le poids initial est accepté. À partir de tout poids de préfixe accepté, l'algorithme a enfilé son prolongement par l'arc suivant du chemin. La terminaison avec file vide garantit que cette entrée a été examinée. Par Q39 son poids est optimal ; seul un poids identique peut en empêcher l'ajout, auquel cas il figure déjà dans la case. Par récurrence, le poids à l'arrivée est enregistré. Les entrées acceptées étant définitives, **tous les poids optimaux, et seulement eux, figurent dans le tableau final**. Un sommet inaccessible garde sa liste vide.

> [!METHODE]
> L'optimalité des préfixes sert deux fois : avant un instant fixé pour justifier une acceptation (Q40), puis sur toute l'exécution pour prouver qu'aucun optimum ne manque (Q41). La preuve de terminaison, elle, repose sur la finitude des chemins élémentaires.

### Q42
> [!INDICATION]
> Séparer deux problèmes : décider quels poids sont optimaux, puis énumérer les suites d'arcs qui les réalisent. Garder un seul parent par poids suffirait-il ?

> [!INDICATION]
> Pendant une exploration depuis $s$, utiliser le tableau de Q37 pour tester un prolongement avant de descendre récursivement.

#### Solution

On propose `chemins_pareto : reseau_ferroviaire -> int -> int -> arc list list`. Un résultat est une **liste de chemins**, chacun décrit par ses arcs à partir de $s$. On calcule d'abord les listes de poids. On explore ensuite les arcs en conservant le chemin courant à l'envers, ce qui permet d'ajouter chaque arc par `::`. Un accumulateur rassemble les solutions sans recopier les listes de résultats partiels.

```ocaml
let chemins_pareto (g : reseau_ferroviaire) s t =
  let d = dijkstra_pareto g s in
  (* visite : int -> poids -> arc list -> arc list list -> arc list list
     v : sommet courant ; p : poids ; r : chemin courant a l'envers.
     Ajoute a acc les solutions obtenues en prolongeant ce chemin. *)
  let rec visite v p r acc =
    if v = t then List.rev r :: acc
    else
      List.fold_left
        (fun sol e ->
           let q = prolonge p e in
           if List.mem q d.(e.dest) then visite e.dest q (e :: r) sol
           else sol)
        acc g.(v)
  in
  visite s (0,-1,0) [] []
```

Le test `List.mem` est ici une **égalité de poids** avec un optimum enregistré ; il ne s'agit plus de calculer un ordre. La recherche n'atteint que des chemins de poids optimal à leur sommet. Réciproquement, chacun des préfixes d'une solution passe ce test par Q39, donc la branche correspondante sera explorée. Aucune branche ne peut boucler, car son préfixe se terminant à la deuxième occurrence d'un sommet serait non élémentaire et rejeté par Q38. On peut arrêter la branche en $t$ pour la même raison. Si $s=t$, on rend `[[]]`, qui représente le seul chemin vide, et non `[]`, qui signifierait qu'il n'y a pas de solution.

> [!PIEGE]
> Deux chemins différents peuvent arriver au même sommet avec le même poids. Leurs prolongements ont les mêmes possibilités de poids, mais ce ne sont pas les mêmes **chemins**. Un marquage global « sommet et poids déjà visités » dans cette énumération ferait perdre des réponses.

## Bilan

Trois mécanismes sont à distinguer. **Choisir** avec un ordre total fournit une prochaine opération bien définie ; cela ne tranche pas toutes les décisions d'optimalité. **Éliminer** avec l'ordre produit demande un témoin qui n'aggrave aucune composante. **Prolonger** n'est sûr que si l'on sait ce qu'il advient de cette comparaison : dans le graphe, ajouter le même suffixe conserve une domination stricte.

Pour retravailler le sujet, on peut refaire Q18 sans le code sous les yeux, en expliquant pourquoi un point rendu n'a plus à être comparé aux suivants ; refaire Q32–Q33 en localisant exactement la marque qui garantit la stricte inégalité ; enfin distinguer, en Q40–Q42, trois objets différents : une entrée en file, un poids définitivement accepté et un chemin qui réalise ce poids.
