# Centrale-Supélec MP — Informatique 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/3c2b78c639d265f164d2328528a3555944abeb1b#diff-a0ca6ee25b241bce7e2215a643c0aafcfa40701a6a87fd64d31baf6ed2bd5009) |

## Présentation du sujet

**Quatre heures, 36 questions, calculatrice autorisée, programmation en OCaml.** Dans un arbre couvrant, l'ensemble des sommets est imposé. Dans un arbre de Steiner, seuls les terminaux sont imposés : le choix des autres sommets fait partie de l'optimisation. Cette différence explique le passage d'un algorithme exact efficace à une réduction de satisfaisabilité, puis à un algorithme approché.

| Partie | Travail demandé | Outil à reconnaître |
|---|---|---|
| I, Q1–Q8 | Caractériser les arbres, prouver l'unicité d'un minimum, trier des listes | Comptage de composantes, échange d'arêtes, division équilibrée |
| II, Q9–Q16 | Effacer en priorité les arêtes lourdes | Parcours en profondeur, ponts, invariant d'optimalité |
| III, Q17–Q24 | Traduire une valuation en un choix de sommets | Cliques de clauses, stable, complémentaire d'un stable |
| IV, Q25–Q36 | Calculer les distances, reconstruire des chemins, approcher Steiner | Programmation dynamique, prédécesseurs, arbre métrique |

**Gestion possible du temps :** 35 minutes pour I, 50 pour II, 50 pour III, 90 pour IV et 15 de relecture. Les fonctions sur listes, la matrice d'adjacence et la renumérotation sont abordables indépendamment des preuves longues. Mieux vaut avancer jusqu'à ces questions que rester bloqué sur une figure. Les preuves qui demandent le plus de soin sont celles qui relient deux objets différents : le graphe initial et le graphe courant en Q13, un stable et une couverture des arêtes en Q22–Q23, les poids directs et les distances en Q33.

Dans les explications de complexité, $n$ désigne le nombre de sommets et $m$ le nombre d'arêtes. En partie III.A, comme dans le sujet, $m$ désigne le nombre de clauses.

## Partie I — Généralités

Une arête reliant deux composantes les réunit. À l'inverse, supprimer une arête sur un cycle laisse un détour entre ses extrémités. Ces deux faits suffisent pour la plupart des preuves de la partie.

### Q1
> [!INDICATION]
> Si les traits de la figure 3 sont peu lisibles, retrouver les voisins et les poids dans le tableau OCaml `g2` donné avant Q11. Examiner les poids croissants sans fermer de cycle.

#### Solution

```text
s3 --6-- s0 --7-- s2 --5-- s1
         |
         7
         |
         s4
```

Les poids 5 et 6 réunissent d'abord deux paires disjointes. Parmi les arêtes de poids 7, l'une joint ces deux paires et l'autre rattache $s_4$. Les cinq sommets sont alors reliés par quatre arêtes. Le poids total est **25**. Seul le dessin était demandé.

### Q2
> [!INDICATION]
> Commencer avec tous les sommets, mais sans aucune arête. Suivre le nombre de composantes lors d'un ajout.

> [!INDICATION]
> Dans un graphe sans cycle, que se passerait-il si les deux extrémités de l'arête ajoutée étaient déjà reliées ?

#### Solution

Initialement, le nombre de composantes est $n$. Ajouter une arête entre deux composantes distinctes diminue ce nombre de un ; ajouter une arête interne à une composante ne le change pas. Après $m$ ajouts il reste donc au moins $n-m$ composantes. Pour un graphe connexe non vide, il n'en reste qu'une. On a bien **$m\geq n-1$**.

Si le graphe final est sans cycle, tous les graphes intermédiaires le sont aussi. Une arête interne à une composante, ajoutée à une chaîne préexistante entre ses extrémités, créerait un cycle. Les $m$ ajouts ont donc chacun diminué le nombre de composantes. En notant $c$ leur nombre final, on a :

$$\boxed{m=n-c\quad\text{pour une forêt}.}$$

Pour $n\geq 1$, ceci donne **$m\leq n-1$**. Si l'on autorisait $S$ vide, cette dernière borne s'écrirait à tort $0\leq -1$ : la caractérisation du sujet se lit pour des graphes non vides.

> [!METHODE]
> Retenir le décompte avec $c$ plutôt que les deux seules inégalités. Il s'applique même lorsqu'une forêt contient des sommets isolés.

### Q3
> [!INDICATION]
> Pour forcer l'absence de cycle, essayer de supprimer une arête. Pour forcer la connexité d'une forêt, utiliser le décompte exact de Q2.

#### Solution

On travaille avec au moins un sommet.

1. Si $G$ est un arbre, la connexité donne la borne inférieure de Q2 et l'absence de cycle donne la borne supérieure. Il a exactement $n-1$ arêtes.
2. Supposons $G$ connexe avec $n-1$ arêtes. S'il contenait un cycle, une arête du cycle pourrait être effacée : les deux extrémités resteraient reliées par le reste du cycle, donc le graphe resterait connexe. Avec seulement $n-2$ arêtes, c'est impossible par Q2. Ainsi $G$ est un arbre.
3. Supposons $G$ sans cycle avec $n-1$ arêtes. La formule de la forêt donne une seule composante. Ainsi $G$ est encore un arbre.

Ces implications prouvent **l'équivalence**, sans supposer à l'avance que tout graphe à $n-1$ arêtes est un arbre.

### Q4
> [!INDICATION]
> Séparer existence et unicité. Vérifier d'abord qu'un arbre couvrant peut exister.

> [!INDICATION]
> Si deux solutions optimales diffèrent, examiner la plus légère des arêtes qui n'appartiennent qu'à l'une des deux. Sa suppression dans l'un des arbres définit une coupure.

#### Solution

L'énoncé omet la **connexité**. Deux sommets sans arête n'ont pas d'arbre couvrant, bien que la pondération soit injective. Supposons donc $G$ connexe. On obtient un arbre couvrant en enlevant des arêtes de cycles sans déconnecter le graphe. La famille finie des arbres couvrants n'est alors pas vide : le minimum est atteint.

Pour l'unicité, soient $T$ et $U$ deux arbres optimaux distincts. Prenons l'arête $a$ de poids minimal parmi toutes celles qui sont présentes dans un seul des deux arbres.

On peut nommer les arbres de sorte que $a$ soit dans $T$. Les extrémités de $a$ appartiennent aux deux composantes distinctes de $T-a$.

Dans $U$, une chaîne entre ces mêmes extrémités possède une arête $b$ qui franchit la coupure. Cette arête ne peut être dans $T$, car la seule arête de $T$ entre ces deux composantes est $a$. Ainsi $b$ faisait aussi partie des arêtes parmi lesquelles on a minimisé le poids.

Par injectivité, $b$ est **strictement plus lourde** que $a$. Dans $U+a$, enlever $b$ casse le cycle créé par $a$ sans déconnecter le graphe. L'arbre obtenu est moins lourd que $U$, contradiction.

> [!PIEGE]
> Des poids d'arêtes distincts ne garantissent pas que toutes les sommes de poids soient distinctes. C'est l'échange d'une arête contre une autre qui donne la contradiction stricte.

### Q5
> [!INDICATION]
> Supposer l'arête maximale présente dans l'arbre optimal. Chercher dans le cycle de l'énoncé de quoi reconnecter les deux morceaux de l'arbre privé de cette arête.

#### Solution

Si $a$ appartient à $T^*$, alors $T^*-a$ a deux composantes. Partant d'une extrémité de $a$ et allant à l'autre par le reste du cycle, on change au moins une fois de composante. Soit $b$ une arête où ce changement se produit.

Ajouter $b$ à $T^*-a$ reconnecte les composantes sans cycle. Or $a$ est l'unique maximum du cycle puisque les poids sont distincts. On a $f(b)<f(a)$, donc le nouvel arbre est plus léger que l'optimum. C'est impossible : **$a$ n'est pas dans $T^*$.**

### Q6
> [!INDICATION]
> Traiter deux éléments à la fois. Nul besoin de calculer la longueur de la liste.

#### Solution

```ocaml
let rec separation = function
  | [] -> ([], [])
  | [x] -> ([x], [])
  | x :: y :: suite ->
      let a, b = separation suite in
      (x :: a, y :: b)
```

Dans le cas général, on distribue `x` et `y` dans des listes différentes. Ajouter une tête de chaque côté ne change pas l'écart de taille calculé sur `suite`. Cet écart ne provient donc que des cas de base : zéro pour la liste vide, un pour le singleton. La séparation conserve toutes les **occurrences**, même si plusieurs éléments sont égaux.

### Q7
> [!INDICATION]
> Dans chacune des listes, où se trouve le plus petit élément restant ? Après un choix, une seule liste doit perdre sa tête.

#### Solution

```ocaml
let rec fusion a b =
  match a, b with
  | [], l | l, [] -> l
  | x :: xs, y :: ys ->
      if x <= y then x :: fusion xs b
      else y :: fusion a ys
```

Si les deux listes sont non vides, le premier élément du résultat est nécessairement un minimum de `x` et `y`. Le sous-problème conserve la seconde tête si on a choisi la première, et inversement. Lorsqu'une liste est épuisée, l'autre est déjà triée : on la rend telle quelle. Cela justifie à la fois l'ordre du résultat et la conservation des multiplicités.

> [!PIEGE]
> En cas d'égalité, ne pas consommer les deux têtes en ne produisant qu'un élément : ce serait une union d'ensembles, pas une fusion de listes.

### Q8
> [!INDICATION]
> Identifier les listes qui sont déjà triées et sur lesquelles il serait inutile, voire incorrect pour la terminaison, de relancer la séparation.

#### Solution

```ocaml
let rec tri_fusion = function
  | [] -> []
  | [x] -> [x]
  | l ->
      let a, b = separation l in
      fusion (tri_fusion a) (tri_fusion b)
```

Pour une taille au moins égale à deux, les deux sous-listes sont strictement plus petites. Après leur tri récursif, Q7 s'applique bien à deux entrées **triées**. En supposant les comparaisons de coût constant, le temps dans le pire cas est **$\Theta(N\log N)$** pour $N$ éléments : il y a un nombre logarithmique de niveaux et un travail total linéaire par niveau.

## Partie II — Algorithme de Kruskal inversé

Kruskal ordinaire refuse un ajout qui fermerait un cycle. La version inversée refuse une suppression qui ferait disparaître la connexité. Le résultat visé est le même, mais les opérations nécessaires au cours du calcul sont différentes.

### Q9
> [!INDICATION]
> Décrire l'état initial de la forêt, l'ordre de visite des arêtes et la structure qui permet de savoir rapidement si deux sommets sont dans la même composante.

#### Solution

Initialement, chaque sommet est seul. On trie les arêtes par poids croissant. Pour chaque arête, on compare les représentants des deux composantes de ses extrémités. S'ils sont distincts, on retient l'arête et on réunit ces composantes. S'ils sont identiques, une chaîne existe déjà dans la forêt : l'ajout formerait un cycle, on le refuse. Sur une entrée connexe, $n-1$ succès suffisent.

Avec des ensembles disjoints représentés par des arbres et l'union par taille, les recherches sont en $O(\log n)$ : chaque augmentation de profondeur d'un élément correspond au rattachement de son arbre à un arbre au moins aussi grand. Le tri coûte $O(m\log(m+1))$ et le traitement après tri coûte $O(n+m\log n)$. Comme un graphe simple connexe non trivial a entre $n-1$ et $n(n-1)/2$ arêtes, on obtient **$O(m\log n)$**.

### Q10
> [!INDICATION]
> Sur la figure 4, partir de l'arête de poids 14. Avant de barrer une arête, chercher un détour dans le graphe restant entre ses deux extrémités.

#### Solution

```text
s0 --3-- s1 --7-- s4 --12-- s5 --4-- s6 --9-- s8 --2-- s7
                  |         |
                  5         1
                  |         |
                  s2        s3
```

Les arêtes supprimées ont pour poids 14, 13, 11, 10, 8 et 6, dans cet ordre. Les huit arêtes restantes ont un **poids total de 43**. Seul le dessin était demandé.

### Q11
> [!INDICATION]
> Une arête non orientée est rencontrée deux fois. Utiliser les numéros de sommets pour décider à quelle rencontre la retenir.

> [!INDICATION]
> Placer la clé de tri dans le premier champ du triplet pour réutiliser le tri polymorphe de Q8.

#### Solution

```ocaml
type graphe = (int * float) list array

let tri_aretes (g : graphe) =
  let l = ref [] in
  Array.iteri (fun s voisins ->
    List.iter (fun (t, p) ->
      if s < t then l := (p, s, t) :: !l
    ) voisins
  ) g;
  List.rev (tri_fusion !l)
```

Dans la liste de $s$, le couple de voisinage fournit directement $t$ et le poids. La condition stricte sélectionne l'orientation où le petit numéro vient en premier. Le tri compare les triplets lexicographiquement : un départage sur les numéros en cas d'égalité des poids est permis. La dernière inversion est nécessaire car `tri_fusion` trie par ordre croissant.

### Q12
> [!INDICATION]
> Penser au graphe obtenu en effaçant toutes les arêtes interdites. Peut-on parcourir ce graphe sans en construire une copie ?

#### Solution

```ocaml
let connectes (g : graphe) s t poids_max =
  let vu = Array.make (Array.length g) false in
  (* visite : int -> unit ; explore depuis un sommet non encore marque. *)
  let rec visite u =
    vu.(u) <- true;
    List.iter (fun (v, p) ->
      if p < poids_max && not vu.(v) then visite v
    ) g.(u)
  in
  visite s;
  vu.(t)
```

Le parcours ne franchit que des arêtes autorisées. Inversement, si une chaîne autorisée part de $s$, son premier sommet est marqué et le traitement de chaque sommet marqué examine l'arête menant au suivant. Tous les sommets de la chaîne finissent donc marqués. Le test final est exact, y compris si $s=t$, car la chaîne réduite à un sommet ne franchit aucune arête.

L'initialisation de `vu` est en $O(n)$. Le marquage **avant** la visite des voisins empêche une seconde exploration du même sommet. La somme des longueurs des listes parcourues est au plus $2m$. Le temps est **$O(n+m)$**.

### Q13
> [!INDICATION]
> Lorsqu'arrive le tour d'une arête, distinguer les plus légères, pas encore examinées, et les plus lourdes qui ont survécu.

> [!INDICATION]
> Un pont peut-il devenir membre d'un cycle si la seule opération ultérieure est la suppression d'arêtes ?

#### Solution

Pour une arête $st$ de poids $p$, le critère de suppression est l'existence d'une chaîne alternative dans le graphe courant. Avec l'arête, cette chaîne forme un cycle.

- Un chemin constitué d'arêtes strictement plus légères dans le graphe initial est encore présent : aucune de ces arêtes n'a été examinée.
- Réciproquement, un cycle courant ne contient pas d'arête plus lourde précédemment conservée. Lors de son examen, une telle arête était un pont et n'était sur aucun cycle. Des suppressions ne peuvent créer un cycle.

L'injectivité permet de conclure que toute la chaîne alternative est de poids **strictement** inférieur à $p$, arête par arête. On peut ainsi effectuer le test dans `g` sans même construire les graphes courants successifs :

```ocaml
let kruskal_inverse (g : graphe) =
  let arbre = Array.make (Array.length g) [] in
  List.iter (fun (p, s, t) ->
    if not (connectes g s t p) then begin
      arbre.(s) <- (t, p) :: arbre.(s);
      arbre.(t) <- (s, p) :: arbre.(t)
    end
  ) (tri_aretes g);
  arbre
```

> [!PIEGE]
> Ce raccourci n'est pas le pseudo-code général en présence d'ex æquo. Sur un triangle dont les trois poids valent 1, aucun chemin n'utilise d'arête de poids strictement inférieur à 1 entre deux sommets distincts. Le raccourci garderait les trois arêtes.

### Q14
> [!INDICATION]
> Prouver séparément « couvrant », « connexe » et « sans cycle ». Pour le dernier point, imaginer un cycle encore présent au retour de la fonction.

#### Solution

Aucun sommet n'est retiré. Le graphe de départ est connexe et chaque suppression est subordonnée à la conservation de la connexité. Le résultat est donc couvrant et connexe.

Supposons qu'un cycle subsiste. Lors de l'examen d'une de ses arêtes, toutes les autres étaient présentes, car elles le sont encore à la fin. On pouvait alors contourner l'arête par le reste du cycle, donc sa suppression ne déconnectait pas le graphe. L'algorithme l'aurait supprimée. C'est contraire à sa présence dans le résultat. Celui-ci est donc **un arbre couvrant**. Cette preuve porte sur le pseudo-code et n'exige pas des poids distincts.

### Q15
> [!INDICATION]
> Avec des poids distincts, rapprocher la suppression d'une arête de Q5. En cas d'égalité, il n'est plus nécessaire de conserver un optimum fixé d'avance.

> [!INDICATION]
> Formuler un invariant d'existence et, si la suppression touche l'arbre qui le justifie, chercher un autre arbre de même poids.

#### Solution

L'invariant est : **le graphe courant contient au moins un arbre couvrant optimal du graphe de départ**. Au début, tous les arbres sont disponibles. Quand on garde une arête, on ne touche pas au graphe, donc l'invariant persiste.

Étudions une suppression de $a$. Il y a un cycle courant $C$ contenant $a$. Les arêtes déjà examinées qui sont encore présentes étaient des ponts à leur tour de passage. Elles ne peuvent être dans $C$. Toutes les autres arêtes de $C$ ont donc un poids inférieur ou égal à celui de $a$, d'après l'ordre de visite.

Prenons un arbre optimal $U$ fourni par l'invariant. S'il n'utilise pas $a$, on peut garder le même témoin. S'il l'utilise, sa suppression coupe $U$ en deux. Le détour offert par $C-a$ contient une arête $b$ entre les deux morceaux. Cette arête ne peut appartenir à $U-a$. L'échange donne un nouvel arbre couvrant, de poids

$$f(U-a+b)=f(U)-f(a)+f(b).$$

Ce poids est au plus $f(U)$ et ne peut être strictement inférieur à l'optimum. Il y a donc égalité : le nouvel arbre est le témoin de l'invariant après suppression. À la fin, Q14 assure que le graphe courant est lui-même un arbre. Il ne peut contenir strictement un autre arbre couvrant, car tous deux ont $n-1$ arêtes. **Il est optimal.**

> [!METHODE]
> Avec des ex æquo, préserver « il reste une solution optimale » est souvent possible alors que « aucune solution optimale n'a été détruite » est faux.

### Q16
> [!INDICATION]
> Compter les appels au parcours, et non seulement les arêtes finalement conservées.

#### Solution

Il y a une extraction d'arêtes, un tri, puis **un test pour chacune des $m$ arêtes**, même si l'arbre de sortie n'en contient que $n-1$. Le coût du tri est $O(m\log(m+1))$, celui de chaque test est $O(n+m)$.

Pour $n\geq 2$ et $G$ connexe, le parcours répété domine et donne **$O(m(n+m))$**. La connexité permet d'écrire cette borne sous la forme **$O(m^2)$**.

Cette estimation ne traduit pas seulement une addition pessimiste. Prenons un graphe dense et donnons les poids les plus légers aux arêtes d'un arbre couvrant. Pour chacune des nombreuses arêtes plus lourdes, la composante accessible sous le seuil contient tous les sommets ; le code de Q12 inspecte toutes leurs listes. On peut ainsi atteindre l'ordre quadratique en $m$. Kruskal ordinaire, qui ne refait pas ces parcours, se contente de $O(m\log n)$.

## Partie III — Difficulté du calcul de l'arbre optimal

Cette fois, l'objectif n'est pas de couvrir tout $S$. Il faut choisir un ensemble supplémentaire de sommets, et l'on paie son **cardinal**. Dans la réduction, il importe de distinguer un sommet du graphe de départ d'un sommet qui représente une arête de ce graphe.

### Q17
> [!INDICATION]
> Partir des terminaux difficiles à raccorder. Écrire la liste des voisins de chacun à partir de la définition explicite de $G_1$, avant de tenter un dessin.

#### Solution

La figure 3 omet $s_5$ et l'arête $s_2s_5$. On utilise la définition écrite de $G_1$.

Le seul voisin de $s_5$ est $s_2$. Comme il y a d'autres terminaux à atteindre, $s_2$ est imposé.

Pour sortir de $s_4$, il faut passer soit par $s_0$, soit par $s_3$. Aucun de ces sommets n'est $s_2$ et aucun n'est terminal. Il y a donc **au moins deux sommets de Steiner**.

Ce minimum est atteint :

```text
s5 -- s2 -- s1 -- s3 -- s4
```

Les quatre arêtes de la chaîne sont toutes dans $G_1$. Les seuls ajouts aux terminaux sont $s_2$ et $s_3$. La demande « moins de 2 » est **impossible** avec les arêtes données. En particulier « moins de 1 », c'est-à-dire aucun sommet de Steiner, est également impossible.

### III.A — De la satisfaisabilité au stable

### Q18
> [!INDICATION]
> Donner d'abord un candidat stable, puis chercher une borne supérieure indépendante de ce candidat, par exemple en groupant les sommets en paires adjacentes.

#### Solution

Pour le graphe défini par la liste d'arêtes de l'énoncé, le triplet **$\{s_1,s_4,s_5\}$** convient : aucune des trois paires qu'il contient n'est dans cette liste. Pour exclure tous les stables de taille quatre ou plus, répartissons les sommets en trois groupes :

- $s_0$ et $s_4$ ;
- $s_1$ et $s_3$ ;
- $s_2$ et $s_5$.

Dans chaque groupe, les deux sommets sont adjacents. Tout stable rencontre donc chacun des groupes en au plus un sommet. Le cardinal est au plus trois, valeur déjà atteinte.

> [!PIEGE]
> Montrer qu'on ne peut rien ajouter à son candidat ne prouve que la maximalité pour l'inclusion. La question demande un **maximum de cardinal**, donc une borne qui porte sur tous les stables.

### Q19
> [!INDICATION]
> Dessiner d'abord une clique pour chaque clause en distinguant les occurrences. Pour les traits entre cliques, traiter une variable à la fois et séparer ses deux signes.

#### Solution

On donne un nom court à chacune des dix occurrences, sans fusionner deux occurrences d'un même littéral :

| Clause | Sommets dans l'ordre de la clause |
|---|---|
| 1 | $a:\neg v_0$, $b:v_2$ |
| 2 | $c:v_0$, $d:\neg v_1$, $e:\neg v_2$ |
| 3 | $f:v_1$, $g:\neg v_2$ |
| 4 | $h:\neg v_0$, $i:\neg v_1$, $j:v_2$ |

Le graphe suivant est dessiné en deux couches pour éviter les croisements. **Les deux couches ont les mêmes sommets** : deux lettres identiques sont à superposer.

```text
a──b      c       f──g      h
         ╱ ╲               ╱ ╲
        d───e             i───j

a──c──h     d──f──i     b──e
                        │  │
                        g──j
```

Les deux triangles et les deux segments du haut interdisent de prendre deux sommets d'une même clause.

En bas, l'occurrence positive de $v_0$ est le sommet $c$. Ses deux opposés sont $a$ et $h$.

Pour $v_1$, le sommet positif est $f$. Ses deux opposés sont $d$ et $i$.

Pour $v_2$, chacun de $b,j$ s'oppose à chacun de $e,g$, d'où les quatre côtés du rectangle. Cela donne huit arêtes de clauses et huit arêtes entre clauses.

### Q20
> [!INDICATION]
> Comparer le nombre de cliques au nombre de sommets sélectionnés. Que signifie, pour une variable, l'absence d'arête de contradiction dans la sélection ?

#### Solution

Un stable ne rencontre une clique $S_j$ qu'en un sommet au plus. Les $S_j$ sont disjointes, même si leurs clauses mentionnent les mêmes variables, car les sommets portent le numéro de clause. Avec $m$ sommets répartis dans $m$ cliques, il y a donc un élu dans **chacune**.

Construisons la valuation variable par variable. Une occurrence positive sélectionnée impose la valeur vrai ; une occurrence négative sélectionnée impose faux. Si les deux obligations existaient pour la même variable, les sommets choisis seraient adjacents. Elles sont donc compatibles. On peut fixer, par exemple à faux, les variables qui n'ont reçu aucune obligation. Dans chaque clause, le littéral du sommet élu est vrai : **toute la conjonction est satisfaite**.

### Q21
> [!INDICATION]
> Sous une valuation satisfaisante, utiliser chaque clause pour fournir un témoin. Vérifier séparément qu'aucun des deux types d'arêtes ne relie deux témoins.

#### Solution

Dans chacune des $m$ clauses, choisissons **une** occurrence vraie sous le modèle donné. Cela donne $m$ sommets distincts. Aucun couple choisi ne se trouve dans une même clause. Aucun couple ne correspond non plus à des littéraux complémentaires, car ils ne pourraient pas être vrais simultanément. Les deux seules raisons d'être voisins sont donc exclues. L'ensemble choisi est un **stable de taille $m$**.

> [!METHODE]
> La preuve de réduction est constructive dans les deux sens : d'une sélection on lit des contraintes de vérité ; d'une valuation on extrait seulement les témoins nécessaires. Il n'est pas demandé de retrouver la même sélection après un aller-retour.

### III.B — Du stable à l'arbre de Steiner

### Q22
> [!INDICATION]
> Que peut-on dire des extrémités d'une arête par rapport au complémentaire d'un stable ? Distinguer ensuite la construction de la partie centrale de l'arbre et le rattachement des terminaux.

#### Solution

Soit $I$ un stable de cardinal $k$. Son complémentaire $D$ **couvre les arêtes** : toute arête a au moins une extrémité dans $D$. Dans le cas contraire, elle relierait deux sommets de $I$.

Dans $G'$, les anciens sommets sont tous adjacents entre eux. En particulier, si $D$ n'est pas vide, on peut prendre une étoile sur $D$, ou le sommet seul si $D$ est un singleton.

Pour chaque arête $a$ du graphe initial, choisissons une de ses extrémités dans $D$. Le nouveau sommet $s_a$ est adjacent à cette extrémité. L'ajouter par cette **seule** arête en fait une feuille et préserve la structure d'arbre.

Tous les $s_a$ sont présents. Les sommets non terminaux sont précisément les éléments de $D$, au nombre de **$|S|-k$**. Si $D$ est vide, $A$ et $X$ le sont aussi. Le graphe vide convient d'après les définitions du sujet, puisqu'il est connexe par vacuité et sans cycle.

### Q23
> [!INDICATION]
> Regarder, dans un arbre non réduit à un sommet, le premier pas d'un chemin partant du terminal $s_a$. Revenir ensuite à la signification de $a$ dans le graphe d'origine.

#### Solution

Soit $D$ l'ensemble des $k$ anciens sommets présents dans l'arbre de Steiner. Si cet arbre a au moins deux sommets, chacun de ses terminaux est incident à une arête de l'arbre. Or $s_a$ n'a dans $G'$ que deux voisins possibles : les extrémités de l'ancienne arête $a$. Au moins l'une d'elles est donc dans $D$.

En conséquence, aucune ancienne arête n'a ses deux extrémités dans $S\setminus D$. Ce dernier ensemble est le **stable demandé, de cardinal $|S|-k$**. Remarquons que le terminal $s_a$ n'était pas nécessairement une feuille ; un seul de ses voisins suffit pour la preuve.

**Cas limite de l'énoncé.** Avec au moins deux arêtes initiales, il y a au moins deux terminaux et l'argument s'applique toujours. Avec zéro arête, toute partie est stable. En revanche, si $G$ possède une seule arête $a$, l'arbre formé du seul terminal $s_a$ est permis. Il ne contient aucun sommet de Steiner, alors que les deux extrémités de $a$ ne peuvent appartenir à un même stable. C'est une exception réelle à la réciproque.

### Q24
> [!INDICATION]
> Écrire la valeur que devrait prendre le minimum cherché en fonction du **maximum** d'un autre problème. Contrôler à la fois le seuil du test et la taille des objets construits.

#### Solution

Notons $N$ le nombre de sommets de $G_\varphi$ et $\alpha$ le cardinal de son plus grand stable. On a $\alpha\leq m$ par les cliques de clauses. Q20 et Q21 disent que **l'égalité équivaut à la satisfaisabilité**.

Pour au moins deux arêtes dans $G_\varphi$, un stable maximal en cardinal fournit par Q22 un arbre à $N-\alpha$ sommets de Steiner. Réciproquement, par Q23, tout arbre à $k$ sommets de Steiner fournit un stable à $N-k$ sommets ; ce nombre ne peut dépasser $\alpha$. D'où la valeur exacte :

$$\boxed{k_{\min}=N-\alpha.}$$

Appelons l'algorithme polynomial hypothétique sur le graphe transformé et comptons les sommets non terminaux de sa sortie. Répondre « satisfaisable » si ce nombre vaut $N-m$ est le test voulu. Si l'on écrit un test de décision avec **strictement moins** de sommets, c'est donc $N-m+1$ qui sert de seuil. Pour ne pas invoquer la réciproque en dehors de son domaine, traitons à part zéro ou une arête : on connaît alors directement $\alpha$, respectivement $N$ ou $N-1$.

Il reste à vérifier le coût de la réduction. Une clause fournit au plus trois sommets, donc $N\leq 3m$. On peut tester toutes les paires d'occurrences en temps polynomial pour constituer les arêtes. Le graphe suivant a un nouveau sommet par arête, et ses nouvelles listes d'arêtes décrivent une clique sur les $N$ anciens sommets et deux rattachements par terminal. Sa taille est encore polynomiale. **Construction, optimisation supposée polynomiale et test final composent donc un algorithme polynomial pour 3-SAT.**

## Partie IV — Approximation du problème

Les distances servent à construire un nouveau graphe, complet, sur les seuls terminaux. On ne doit pas confondre ses arêtes avec celles du réseau initial : une liaison du graphe complet peut représenter une chaîne de plusieurs arêtes de $G$.

### IV.A — Algorithme de Floyd-Warshall

### Q25
> [!INDICATION]
> Distinguer la matrice des **arêtes présentes** d'une matrice de distances. Initialiser d'abord toutes les cases à la valeur d'absence.

#### Solution

```ocaml
let matrice_adjacence (g : graphe) =
  let n = Array.length g in
  let mat = Array.make_matrix n n infinity in
  Array.iteri (fun s voisins ->
    List.iter (fun (t, p) -> mat.(s).(t) <- p) voisins
  ) g;
  mat
```

Les listes contiennent déjà les deux orientations : remplir la ligne de chaque sommet suffit pour obtenir la symétrie. Un sommet ne figure pas dans sa propre liste, donc la diagonale est **infinie** à cette question. Le coût est $O(n^2+m)$.

> [!PIEGE]
> `Array.make n (Array.make n infinity)` partagerait un même tableau entre toutes les lignes. Une écriture dans une ligne modifierait les autres. `Array.make_matrix` convient ici.

### Q26
> [!INDICATION]
> Énumérer les chaînes possibles si aucun sommet n'est autorisé entre les deux extrémités ; inclure le cas d'extrémités confondues.

#### Solution

Avec deux extrémités distinctes, seule une arête directe est possible. Si elle n'existe pas, la distance sous cette contrainte est infinie. Avec deux extrémités identiques, la chaîne réduite à ce sommet est autorisée et ne coûte rien. Ainsi **$M^{(0)}$ coïncide avec la matrice d'adjacence hors diagonale et a une diagonale nulle**. Ce n'est pas la matrice qui ne contiendrait que les chemins de poids nul : l'indice zéro porte sur les intermédiaires autorisés.

### Q27
> [!INDICATION]
> Qu'est-ce qui devient autorisé pour la première fois au passage de l'étape $k$ à l'étape $k+1$ ?

> [!INDICATION]
> Dans le sens de la construction, deux chaînes concaténées peuvent avoir des sommets communs. Utiliser le signe des poids.

#### Solution

À l'étape $k$, les intermédiaires ont des numéros strictement inférieurs à $k$. À l'étape suivante, le seul nouveau numéro admissible est $k$.

Prenons une chaîne autorisée à la nouvelle étape. Si $k$ n'y est pas intermédiaire, elle était déjà autorisée. Sinon, comme la chaîne ne répète aucun sommet, coupons-la à son passage en $k$. Chaque morceau n'a que des intermédiaires strictement inférieurs à $k$. Selon le cas, le poids de la chaîne est donc au moins l'ancienne distance directe sous contrainte, ou au moins la somme des deux anciennes distances via $k$. Il est toujours au moins le minimum des deux propositions.

Dans l'autre sens, la première proposition, si elle est finie, est réalisée par une ancienne chaîne admissible. Pour la seconde, concaténons des chaînes réalisant les deux distances finies. Si un sommet apparaît deux fois, supprimons la portion de marche entre ces deux occurrences. Le poids n'augmente pas et l'on finit avec une chaîne admissible. Si les deux propositions sont infinies, la décomposition précédente exclut toute chaîne. On a bien :

$$\boxed{M^{(k+1)}_{st}=\min\bigl(M^{(k)}_{st},\,M^{(k)}_{sk}+M^{(k)}_{kt}\bigr).}$$

### Q28
> [!INDICATION]
> Initialiser les prédécesseurs sur les arêtes directes. Lorsqu'un passage par $k$ améliore la distance, chercher d'où vient le **dernier pas** de ce nouveau chemin.

> [!INDICATION]
> Mettre la boucle de changement d'étape à l'extérieur. Vérifier pourquoi les distances utilisées sur la ligne et la colonne du pivot restent valables pendant toute l'étape.

#### Solution

```ocaml
let floyd_warshall mat =
  let n = Array.length mat in
  let dist = Array.map Array.copy mat in
  let pred = Array.make_matrix n n (-1) in
  for s = 0 to n - 1 do
    dist.(s).(s) <- 0.;
    for t = 0 to n - 1 do
      if s <> t && dist.(s).(t) < infinity then pred.(s).(t) <- s
    done
  done;
  for k = 0 to n - 1 do
    for s = 0 to n - 1 do
      for t = 0 to n - 1 do
        let via = dist.(s).(k) +. dist.(k).(t) in
        if via < dist.(s).(t) then begin
          dist.(s).(t) <- via;
          pred.(s).(t) <- pred.(k).(t)
        end
      done
    done
  done;
  (dist, pred)
```

Au départ, si l'on peut aller de $s$ à $t$ distincts, c'est en une arête. Le prédécesseur de $t$ est alors $s$. Une case inaccessible reste à $-1$. Sur la diagonale, on choisit la même sentinelle et Q30 reconnaîtra la chaîne triviale par l'égalité des extrémités.

À pivot $k$ fixé, la mise à jour de la distance de $s$ à $k$ la comparerait à elle-même plus zéro. De même pour la distance de $k$ à $t$. Ces deux sources d'information ne bougent donc pas, ce qui justifie le calcul en place. La ligne $k$ des prédécesseurs reste elle aussi inchangée, car seules les améliorations strictes remplacent un prédécesseur.

Supposons que les prédécesseurs reconstruisent des chaînes minimales avant l'étape $k$. Si une chaîne minimale de $s$ à $t$ existait et que la distance ne diminue pas, aucun préfixe de cette chaîne ne peut être amélioré. Un préfixe plus court, raccordé à l'ancien suffixe, donnerait une chaîne plus courte jusqu'à $t$ après suppression des répétitions comme en Q27.

Si la distance diminue via $k$, suivons l'ancienne chaîne du pivot à $t$. Tout sommet situé après $k$ sur cette chaîne voit aussi sa distance depuis $s$ diminuer.

Si l'un de ces sommets gardait son ancienne distance, on pourrait l'atteindre sans le nouveau pivot, puis emprunter le suffixe vers $t$. On obtiendrait ainsi, après suppression des répétitions, une ancienne chaîne admissible dont le poids serait au plus la nouvelle distance jusqu'à $t$, ce qui est impossible.

Les prédécesseurs copiés depuis la ligne $k$ font donc remonter cette chaîne jusqu'à $k$. Les prédécesseurs de l'ancienne chaîne de $s$ à $k$, dont la distance n'a pas baissé, complètent la reconstruction.

À la fin, tous les intermédiaires ont été autorisés. `dist` contient les distances sans contrainte et `pred` permet de reconstruire les chaînes minimales correspondantes. La matrice d'entrée reste disponible car on en a copié **chaque ligne**.

> [!PIEGE]
> Affecter systématiquement `k` comme prédécesseur serait faux : entre `k` et `t`, il peut y avoir plusieurs arêtes. Éviter aussi un test `<=` qui écraserait des prédécesseurs corrects à distance inchangée, notamment pour `k = t`.

### Q29
> [!INDICATION]
> Compter les triplets d'indices examinés, que l'amélioration ait lieu ou non.

#### Solution

La copie et l'initialisation prennent un temps quadratique. Chacun des $n$ pivots donne lieu à l'essai des $n^2$ couples source-destination, à coût constant par couple. Ainsi le temps est **$\Theta(n^3)$**, même sur un graphe peu dense. Les deux matrices de résultats occupent un espace $\Theta(n^2)$ ; il n'y a pas besoin d'empiler les matrices de toutes les étapes.

### Q30
> [!INDICATION]
> Fixer la ligne du sommet de départ. Partir de la destination et mettre en tête d'un accumulateur chaque sommet qu'on quitte en remontant les prédécesseurs.

#### Solution

```ocaml
let chaine_min pred s t =
  (* remonte : int -> int list -> int list ;
     ajoute au suffixe les sommets qui le precedent. *)
  let rec remonte u suffixe =
    if u = s then s :: suffixe
    else
      let v = pred.(s).(u) in
      if v = -1 then [] else remonte v (u :: suffixe)
  in
  remonte t []
```

Après avoir quitté $t$, le suffixe contient déjà $t$. Au pas suivant, on lui préfixe son prédécesseur, et ainsi de suite jusqu'à $s$. Le suffixe est donc dans le bon ordre, même si les lectures se font en sens inverse. Avec les prédécesseurs cohérents produits par Q28, le coût est linéaire en la taille de la chaîne rendue pour un couple accessible.

Le test `u = s` passe **avant** la lecture de la sentinelle. Il garantit `[s]` pour la chaîne triviale, qu'il ne faut pas confondre avec `[]` pour une destination inaccessible. La cohérence des prédécesseurs démontrée en Q28 est importante : si deux sommets sont reliés à $s$ par des arêtes de poids 1 et entre eux par une arête de poids 0, chacun peut être le prédécesseur de l'autre sur une chaîne minimale distincte. Les choisir simultanément ferait boucler la remontée.

### IV.B — Solution approchée

### Q31
> [!INDICATION]
> Suivre la connexité des anciens sommets puis celle des sommets nouvellement introduits. Ne pas chercher à prouver que l'union des chaînes est déjà sans cycle.

#### Solution

Si $X=\varnothing$, la construction donne le graphe vide, connexe par vacuité et sans cycle. Sinon, les terminaux étaient reliés par $T_1$. Chaque liaison conservée est une arête de $G$ ; chaque liaison remplacée devient une chaîne de $G$ entre les **mêmes extrémités**. Les terminaux restent donc reliés dans $H_2$. Tout sommet ajouté appartient à l'une de ces chaînes et est relié à ses extrémités. Par conséquent, $H_2$ est connexe.

Prendre un arbre couvrant de $H_2$ ne fait perdre aucun sommet de $Y$. Le résultat est un arbre, sous-graphe de $G$, et contient $X$ : c'est exactement un **arbre de Steiner de terminaux $X$**. Cette conclusion ne dit encore rien sur son poids.

### Q32
> [!INDICATION]
> Une feuille peut-elle servir d'intermédiaire sur la chaîne entre deux autres sommets ? Identifier exactement le poids soustrait.

#### Solution

Soit $u$ une feuille non terminale, et $v$ son unique voisin. Supprimer $u$ et $uv$ conserve tous les sommets imposés. Une chaîne entre sommets restants ne pouvait entrer dans $u$ et en ressortir sans reprendre la même arête : elle n'avait donc pas besoin de $u$. La connexité persiste, et aucun cycle n'est créé par suppression. Le résultat est encore un arbre de Steiner.

Son poids vaut **$f(T)-f(uv)$**. La baisse est stricte pour une arête strictement positive ; si zéro est admis, on garantit seulement que le poids n'augmente pas. On peut répéter l'opération sur toute nouvelle feuille non terminale, mais il ne faut pas élaguer une feuille terminale.

### Q33
> [!INDICATION]
> Avant d'additionner les longueurs, comparer le prix d'une liaison dans $H_1$ avec ce que la construction paie effectivement dans $G$. Tester le cas de deux terminaux reliés à la fois directement et par un détour.

> [!INDICATION]
> Pour comparer l'arbre métrique à l'optimum, chercher une marche dans l'arbre optimal qui visite tous les terminaux et dont le coût est facile à compter.

#### Solution

**Vérification de la règle donnée.** Dans $H_1$, une arête $uv$ coûte la distance dans $G$, même s'il existe une arête directe de poids différent. Or le texte ne développe que les arêtes absentes de $A$. Considérons le contre-exemple suivant, avec $u,v$ comme seuls terminaux :

```text
u --------10-------- v
 ╲                  ╱
  1                1
   ╲              ╱
           z
```

La distance de $u$ à $v$ vaut 2, donc $g(T_1)=2$. L'arête de poids 10 étant présente, la règle littérale la conserve et n'ajoute pas $z$. Le dernier arbre couvrant n'a alors aucun choix : **$f(T)=10$**. L'optimum de Steiner utilise le détour et vaut 2. Les deux inégalités demandées échouent, et rendre l'arête directe encore plus chère montrerait qu'on ne dispose même pas d'un facteur constant pour cette règle.

**Correction de la construction.** Développons toute arête de $T_1$ en une chaîne minimale de $G$. Une arête directe peut rester telle quelle si elle réalise la distance. La somme des poids de toutes les chaînes, avant identification des arêtes communes, vaut exactement $g(T_1)$. Leur union $H_2$ ne compte chaque arête qu'une fois ; comme les poids sont non négatifs, elle ne coûte pas plus. En passant à $T$, on ne conserve qu'une partie des arêtes de l'union. Cela prouve **$f(T)\leq g(T_1)$** pour cette construction.

**Comparaison à l'optimum.** Si $X=\varnothing$, l'arbre renvoyé a un poids nul et la borne est immédiate. Sinon, partons d'un terminal dans $T^*$ et faisons un parcours en profondeur avec retour le long de chaque arête. Son coût est exactement $2f(T^*)$ car chaque arête est suivie une fois à l'aller et une fois au retour. Notons les terminaux dans l'ordre de leur première rencontre. Entre deux rencontres successives de nouveaux terminaux, le poids de la marche est au moins la distance dans $G$ entre ces deux terminaux. Ces tronçons ne se recouvrent pas dans la suite des pas de la marche.

Joindre les terminaux dans cet ordre donne donc dans $H_1$ une chaîne couvrante de poids au plus $2f(T^*)$. Cette chaîne est elle-même un arbre couvrant, donc $T_1$, minimal parmi de tels arbres, ne coûte pas davantage. En réunissant les deux comparaisons, on obtient pour l'algorithme corrigé :

$$\boxed{f(T)\leq 2f(T^*).}$$

> [!METHODE]
> Les deux moitiés de la preuve ne comparent pas les mêmes objets. La première réalise physiquement les liaisons métriques dans $G$ ; la seconde utilise une marche de l'optimum pour proposer un concurrent à $T_1$ dans $H_1$.

### Q34
> [!INDICATION]
> Parcourir les anciennes étiquettes avec un compteur du nombre de sommets retenus déjà rencontrés.

#### Solution

```ocaml
let renumeroter tab_x =
  let n = Array.length tab_x in
  let num = Array.make n (-1) in
  let k = ref 0 in
  for s = 0 to n - 1 do
    if tab_x.(s) then begin
      num.(s) <- !k;
      incr k
    end
  done;
  num
```

Au début de l'itération d'indice `s`, le compteur est le nombre de cases vraies strictement avant `s`. C'est donc le premier numéro libre. Une case fausse conserve $-1$ ; une case vraie reçoit ce numéro puis le fait avancer. Les valeurs attribuées sont ainsi toutes distinctes et vont sans trou de 0 à $|X|-1$. Ce sens de conversion est **ancien numéro vers nouveau numéro**.

### Q35
> [!INDICATION]
> Préparer les deux sens de conversion pour les terminaux : indice dans le graphe complet, puis indice dans le graphe d'origine pour interroger `pred`.

> [!INDICATION]
> Pour l'union des chaînes, marquer les paires de sommets réellement utilisées. Pour les arbres couvrants, vérifier si les hypothèses de la fonction de Q13 sont encore satisfaites.

#### Solution

Deux choix d'implémentation évitent des hypothèses injustifiées.

1. Les distances entre terminaux peuvent être égales, même si les poids initiaux étaient distincts. On applique le **pseudo-code général** de Kruskal inversé : retrait des deux entrées de l'arête, test de connexité de ses extrémités, restauration si nécessaire.
2. On conserve le tableau des anciens numéros pour interroger Floyd-Warshall. On ne compacte les sommets du réseau développé qu'après avoir identifié toutes ses arêtes.

Voici les auxiliaires ; les poids des arêtes présentes sont des réels finis, donc le seuil `infinity` autorise toutes les arêtes restantes.

```ocaml
(* ajoute : graphe -> int -> int -> float -> unit ;
   insere une arete non orientee, supposee absente. *)
let ajoute (g : graphe) s t p =
  g.(s) <- (t, p) :: g.(s);
  g.(t) <- (s, p) :: g.(t)

(* acpm : graphe -> graphe ;
   calcule un arbre couvrant minimal d'un graphe connexe. *)
let acpm (g : graphe) =
  let h = Array.copy g in
  List.iter (fun (_, s, t) ->
    let ls = h.(s) and lt = h.(t) in
    h.(s) <- List.filter (fun (v, _) -> v <> t) ls;
    h.(t) <- List.filter (fun (v, _) -> v <> s) lt;
    if not (connectes h s t infinity) then begin
      h.(s) <- ls;
      h.(t) <- lt
    end
  ) (tri_aretes g);
  h
```

Une copie du tableau extérieur convient ici : les listes OCaml sont immuables et on remplace seulement des cases de `h`. Les listes sauvegardées avant l'essai peuvent servir telles quelles en cas de restauration.

```ocaml
let steiner_approche (g : graphe) tab_x =
  let n = Array.length g in
  let mat = matrice_adjacence g in
  let dist, pred = floyd_warshall mat in

  (* nx : anciens numeros vers indices dans X ; orig : inverse. *)
  let nx = renumeroter tab_x in
  let q = 1 + Array.fold_left max (-1) nx in
  let orig = Array.make q 0 in
  Array.iteri (fun s i -> if i >= 0 then orig.(i) <- s) nx;
  let h1 = Array.make q [] in
  for i = 0 to q - 1 do
    for j = i + 1 to q - 1 do
      ajoute h1 i j dist.(orig.(i)).(orig.(j))
    done
  done;
  let t1 = acpm h1 in

  (* L'union des chaines utilise les numeros de G. *)
  let y = Array.copy tab_x in
  let utilise = Array.make_matrix n n false in
  (* marque : int list -> unit ; memorise les pas de la chaine. *)
  let rec marque = function
    | u :: ((v :: _) as suite) ->
        y.(u) <- true;
        y.(v) <- true;
        utilise.(u).(v) <- true;
        utilise.(v).(u) <- true;
        marque suite
    | _ -> ()
  in
  Array.iteri (fun i voisins ->
    List.iter (fun (j, _) ->
      if i < j then begin
        let u = orig.(i) and v = orig.(j) in
        if mat.(u).(v) < infinity then marque [u; v]
        else marque (chaine_min pred u v)
      end
    ) voisins
  ) t1;

  (* Compacter Y, puis reprendre les poids des aretes de G. *)
  let ny = renumeroter y in
  let h2 = Array.make (1 + Array.fold_left max (-1) ny) [] in
  Array.iteri (fun u voisins ->
    List.iter (fun (v, p) ->
      if u < v && utilise.(u).(v) then ajoute h2 ny.(u) ny.(v) p
    ) voisins
  ) g;
  acpm h2
```

Le test sur `mat` donne **la version littérale demandée** : une arête directe présente est conservée. Pour obtenir **la version à facteur deux démontrée en Q33**, le corps après la définition de `u` et `v` se réduit à :

```ocaml
marque (chaine_min pred u v)
```

Dans les deux versions, `utilise` empêche de payer deux fois un tronçon commun. Le graphe final est sur $Y$ renuméroté suivant `ny`, non sur tout $S$ avec des sommets isolés ; si l'on devait restituer les étiquettes d'origine à un appelant, il faudrait lui fournir aussi la correspondance, ce que la signature ne demande pas. Un terminal unique est bien conservé grâce à l'initialisation de `y`. En l'absence de terminaux, la fonction renvoie l'arbre vide de Q31.

> [!PIEGE]
> $H_2$ n'est pas nécessairement le sous-graphe **induit** par $Y$. Une arête de $G$ peut joindre deux sommets utilisés sans figurer sur aucune chaîne développée. On ne l'insère pas lors de la relecture de `g`.

### Q36
> [!INDICATION]
> Faire un tableau de coûts séparant les graphes $G$, $H_1$ et $H_2$. Ils n'ont ni le même nombre de sommets ni la même densité.

#### Solution

Notons $q=|X|$, $y=|Y|$ et $e_2=|A_2|$.

Analysons `acpm` sur un graphe à $v$ sommets et $e$ arêtes. À chaque essai, les deux filtrages coûtent au plus $O(e)$ et le test de parcours au plus $O(v+e)$. On essaie les $e$ arêtes. En incluant le tri initial et les initialisations, cela fait **$O(v+e(v+e))$** sur un graphe connexe.

| Phase | Justification | Temps |
|---|---|---|
| Matrice et Floyd-Warshall | Une matrice pleine, puis un essai par triplet | $O(n^2+m+n^3)$ |
| Construction de $H_1$ | Une insertion pour chaque paire de terminaux | $O(n+q^2)$ |
| Arbre couvrant de $H_1$ | Graphe complet, donc $q(q-1)/2$ arêtes | $O(1+q^4)$ |
| Développement et construction de $H_2$ | Matrice de marques, au plus $q-1$ chaînes si $q\geq1$, relecture des listes initiales | $O(n^2+qn+m)$ |
| Arbre couvrant de $H_2$ | Kruskal inversé sur le seul réseau développé | $O(y+e_2(y+e_2))$ |

Une chaîne minimale reconstruite utilise au plus $n$ sommets. De plus, $H_2$ est un sous-graphe de $G$. On a donc $y\leq n$ et $e_2\leq m$. En majorant avec les seuls paramètres demandés, on obtient :

$$\boxed{O\bigl(n^3+q^4+m(n+m)\bigr).}$$

Comme $G$ est connexe, cela se simplifie en **$O(n^3+q^4+m^2)$** pour $n\geq2$. La correction de la règle de développement ne change pas cette borne. Celle-ci analyse le **code proposé**, non une limite intrinsèque de l'approche : en prenant Kruskal ordinaire avec ensembles disjoints pour les deux arbres couvrants, leurs tris sur au plus $O(n^2)$ arêtes seraient dominés par le calcul cubique des distances.

## Bilan

- **Pour une preuve sur les arbres**, repérer si l'opération utile est de retirer une arête d'un cycle ou de reconnecter les deux composantes d'un arbre coupé. La seconde opération permet les preuves d'optimalité par échange.
- **Pour une réduction**, établir deux implications et contrôler le paramètre numérique. Ici, un témoin de vérité par clause donne un stable ; son complémentaire fournit les points d'attache des terminaux. Ne pas confondre le nombre de terminaux et le nombre minimal de sommets supplémentaires.
- **Pour une programmation dynamique avec reconstruction**, définir précisément l'étape initiale, ce que conserve chaque case, puis le sens de parcours des pointeurs. Le pivot d'une amélioration n'est pas nécessairement le prédécesseur de la destination.
- **Pour une approximation**, vérifier la correspondance entre coût théorique et coût rendu par le programme. L'exemple à deux terminaux de Q33 suffit à détecter l'écart entre « l'arête existe » et « l'arête réalise la distance ».
- **Pour la relecture du code**, vérifier les deux orientations de chaque arête, le sens des bijections de numérotation, l'absence de doublons lors de l'union de chaînes et la validité des hypothèses de chaque fonction réutilisée.
