# Mines-Ponts MP — Informatique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4f81c0e73ce7eff4f1ff76548d9ad68dd948277b#diff-5e4818ca58e9ba1a09afc48723b50424bbe919af3790481245c559ff6063656e) |

## Présentation du sujet

L'épreuve de 3 heures comporte 30 questions en deux parties indépendantes. Sur le tablier européen, on code les motifs par des entiers et on cherche un plus court chemin dans un graphe de motifs. Sur le tablier en bande, on montre que les motifs résolubles forment un langage rationnel en construisant un automate qui vérifie les traces de parties.

## Partie 1 — Partie jouée sur le tablier européen en un minimum de coups

### Q1
#### Solution

On effectue un **parcours en largeur**, avec une **file FIFO** : le premier sommet mis en attente est le premier retiré. Les sommets sont ainsi découverts par nombre minimal d'arcs croissant depuis le départ.

### 1.1 — Numérotation du tablier

### Q2
#### Solution

```ocaml
let numero_interieur (z:int) : bool =
  let x = z mod 8 and y = z / 8 in
  z >= 0 && x <= 6 && y <= 6 &&
  abs (x - 3) + abs (y - 3) <= 4
```

### Q3
#### Solution

Il faut **inclure 52** : c'est le numéro de l'encoche $(4,6)$. Il est maximal, car sur la ligne $y=6$ l'abscisse ne dépasse pas 4. On complète donc l'énumération des entiers strictement inférieurs à 52 par le test de 52.

```ocaml
let numeros_europeens : int list =
  let rec aux z acc =
    if z < 0 then acc
    else if numero_interieur z then aux (z - 1) (z :: acc)
    else aux (z - 1) acc
  in
  aux 52 []
```

### Q4
#### Solution

Lorsque les voisins existent, leurs numéros sont **$z-1$ à gauche et $z+1$ à droite**. Verticalement, on obtient **$z+8$ en haut et $z-8$ en bas**.

### 1.2 — Motifs

On utilise les types `type motif = int` et `type ponctuel = motif` du sujet.

### Q5
#### Solution

```ocaml
let numero_vers_ponctuel (z:int) : ponctuel =
  1 lsl z
```

### Q6
#### Solution

```ocaml
let numeros_vers_motif (l:int list) : motif =
  List.fold_left
    (fun m z -> if numero_interieur z then m lor (numero_vers_ponctuel z) else m)
    0 l
```

### Q7
#### Solution

```ocaml
let motif_europeen : motif =
  numeros_vers_motif numeros_europeens
```

### Q8
#### Solution

Pour $m>0$, soit $r$ le rang du bit à 1 de plus faible poids. Dans $m-1$, les bits de rang strictement supérieur à $r$ sont inchangés, le bit $r$ vaut 0 et les bits de rang inférieur valent 1.

Ainsi `m land (m-1)` est $m$ privé de son seul bit de rang $r$. Le résultat est nul exactement quand ce bit était l'unique bit à 1. Le test `m > 0` exclut le motif vide. **La fonction caractérise donc les motifs ponctuels.**

### Q9
#### Solution

```ocaml
let inclus (m:motif) (p:ponctuel) : bool =
  (m land p) = p
```

Pour $p=2^z$, tous les bits de `m land p` sont nuls sauf éventuellement celui de rang $z$, qui vaut $[m]_z$. **L'égalité à $p$ équivaut à $[m]_z=1$**, c'est-à-dire à l'appartenance de l'encoche au motif.

### Q10
#### Solution

```ocaml
let voisin_g (p:ponctuel) : ponctuel =
  (p lsr 1) land motif_europeen
```

Le décalage passe du rang $z$ au rang $z-1$ ; le masque élimine les positions interdites. En particulier, depuis $x=0$, le rang précédent a pour reste 7 modulo 8 et ne peut pas désigner une encoche de la ligne précédente.

### 1.3 — Coups simples et composés

### Q11
#### Solution

```ocaml
let coup_simple ((m, p) : motif * ponctuel) : (motif * ponctuel) list =
  let essayer acc v =
    let q = v p in
    if q = 0 || not (inclus m q) then acc
    else
      let r = v q in
      if r = 0 || inclus m r then acc
      else ((m lxor (p lor q lor r)), r) :: acc
  in
  List.fold_left essayer [] voisins
```

Dans la direction `v`, `q` doit être occupé et `r` libre sur le tablier. Le XOR bascule exactement les trois bits du saut.

### Q12
#### Solution

```ocaml
let rec coup_compose ((m, p) : motif * ponctuel)
    : (motif * ponctuel) list =
  let suites = List.map coup_compose (coup_simple (m, p)) in
  List.sort_uniq compare ((m, p) :: List.concat suites)
```

Le couple initial représente zéro saut. Sinon, on choisit le premier saut puis on poursuit avec le fichet à sa nouvelle position. La récursion termine puisque chaque saut simple enlève un fichet. `List.sort_uniq compare` élimine les répétitions.

### Q13
#### Solution

```ocaml
let mouvements (m:motif) : motif list =
  let depuis z =
    let p = numero_vers_ponctuel z in
    if inclus m p then List.map fst (coup_compose (m, p))
    else []
  in
  List.sort_uniq compare (List.concat (List.map depuis numeros_europeens))
```

On prend l'union sur les fichets que l'on peut désigner au départ. Pour tout motif non vide, `m` figure donc lui-même dans la liste. Pour le motif vide, cette union est vide ; si l'on autorise un coup nul même sans fichet à désigner, on renvoie `[0]` dans ce seul cas, sans effet sur les distances.

### 1.4 — Partie de longueur minimale

### Q14
#### Solution

```ocaml
let add_and_mem (d:dico) (s:int) (m:motif) : bool =
  if mem d m then false
  else (add d m s; true)
```

### Q15
#### Solution

```ocaml
let strate (d:dico) (s:int) (l:motif list) : motif list =
  let ajouter acc m =
    if add_and_mem d s m then m :: acc else acc
  in
  List.fold_left
    (fun acc t -> List.fold_left ajouter acc (mouvements t))
    [] l
```

Une première insertion modifie immédiatement `d` : une seconde occurrence du même motif ne peut donc pas être renvoyée.

### Q16
#### Solution

```ocaml
let partie_minimale (mi:motif) (mf:motif) : int =
  let d = create () in
  add d mi 0;
  let rec parcours s l =
    if mem d mf then find d mf
    else
      let suivante = strate d (s + 1) l in
      parcours (s + 1) suivante
  in
  parcours 0 [mi]
```

La strate initiale est à distance 0, ce qui traite aussi `mi = mf`. L'accessibilité supposée de `mf` garantit qu'il sera découvert.

### Q17
#### Solution

**Oui.** Les sommets du graphe orienté sont les motifs. Il y a un arc de $m$ à $m'$ si un coup composé permet ce passage. Chaque arc compte pour un coup.

Supposons qu'à l'entrée de `parcours s l`, `l` soit la liste des sommets de distance $s$ et que `d` contienne exactement ceux de distance au plus $s$, avec leurs distances. Tout voisin nouvellement inséré est à distance au plus $s+1$ et n'est pas à distance au plus $s$. Réciproquement, tout sommet à distance $s+1$ a sur un plus court chemin un prédécesseur à distance $s$. `strate` construit donc exactement la couche suivante. L'invariant étant vrai pour la couche de `mi`, il s'agit d'un **parcours en largeur par strates**.

## Partie 2 — Reconnaissance des motifs résolubles sur le tablier unidimensionnel

### 2.1 — Mots de motifs ponctuels

### Q18
#### Solution

$$\boxed{0^*\,1\,0^*}$$

### Q19
#### Solution

La flèche entrante désigne l'état initial, les doubles parenthèses l'unique état final.

```text
→ q0 ──1──▶ ((q1)) ──1──▶ q2
  q0 ──0──▶ q0
  q1 ──0──▶ q1
  q2 ──0,1──▶ q2
```

### Q20
#### Solution

**Non.** Dans $P$, la lettre 0 est initiale possible (mot `01`) et finale possible (mot `10`), et `00` est facteur possible (mot `001`). Si $P$ était local, le mot `00` satisferait donc les conditions sur ses extrémités et sur ses facteurs de longueur 2 et serait accepté. Or il ne contient aucun `1`.

### 2.2 — Bascules de l'état d'une encoche

### Q21
#### Solution

À distance $d\ge 1$ de $k$, il y a au plus deux encoches ; à distance 0, il n'y en a qu'une. Chaque symbole étant au plus égal à 1,

$$V_k(w)\le 1+2\sum_{d=1}^{+\infty}\varphi^d.$$

La majoration fournie donne **$S=5$**, indépendamment de $n$ et $k$.

### Q22
#### Solution

Posons $g_j=\varphi^{|j-k|}$. Un saut supprime les poids du départ $a$ et de la case sautée $b$, puis ajoute celui de l'arrivée $c$.

Posons $d=|c-k|$. Par l'inégalité triangulaire, $|a-k|\le d+2$ et $|b-k|\le d+1$. Comme $0<\varphi<1$,

$$g_a+g_b\ge \varphi^d(\varphi^2+\varphi).$$

Le membre de droite vaut $g_c$ car $\varphi^2+\varphi=1$. **Le variant est décroissant au sens large.**

### Q23
#### Solution

Si l'encoche $k$ passe de 1 à 0, elle est soit le départ $a$, soit le milieu $b$ du saut.

- Si $k=a$, la perte de variant est $1+\varphi-\varphi^2\ge 1$.
- Si $k=b$, le départ et l'arrivée sont à la même distance 1 de $k$ ; leurs poids se compensent et la perte est 1.

Ainsi,

$$\boxed{V_k(w_{i+1})\le V_k(w_i)-1}$$

### Q24
#### Solution

Soit $D$ le nombre de passages de 1 à 0 en $k$. Par Q22 et Q23, $D$ est au plus égal à la perte totale de variant. Celui-ci part d'une valeur au plus 5 et reste positif ou nul, donc $D\le 5$. Les bascules alternent : le nombre de passages de 0 à 1 est au plus $D+1$. On a donc au plus $2D+1$ bascules et la constante

$$\boxed{\alpha=11}$$

convient.

### 2.3 — Trace d'une partie

### Q25
#### Solution

On lit le mot initial sur la ligne 0. Chaque entrée de rang $\mathrm{i}$, suivie de ses deux liens successifs vers la droite, identifie un triplet de rangs $\mathrm{i},\mathrm{ii},\mathrm{iii}$, donc un coup avec son sens. Ces triplets partitionnent les entrées autres que celles de la ligne 0.

On exécute un coup dont les trois entrées sont les **premières non traitées** de leurs colonnes respectives, puis on les marque traitées, sans renuméroter les lignes. Tant qu'il reste un coup, un tel choix existe : le premier des coups restants dans la chronologie d'une partie témoin vérifie ce critère. Le coup choisi est légal, car, dans chacune des trois colonnes, la valeur courante est celle qui précédait l'entrée dans la partie témoin.

En répétant l'opération, on obtient une partie qui respecte tous les ordres verticaux et tous les triplets. Sa compression redonne donc **exactement $T$**, sans qu'il soit nécessaire de retrouver l'ordre d'origine de coups disjoints.

### Q26
#### Solution

Après abaissement, une colonne contient le symbole initial, puis un symbole par bascule. Par Q24, le nombre de lignes non vides est au plus

$$\boxed{1+\alpha=12}$$

car toutes les colonnes sont tassées à partir de la ligne 0. Un symbole marqué porte un bit, un sens, un rang et, éventuellement, un numéro de ligne compris entre 1 et $\alpha$. L'alphabet de ces entrées est fini, et la hauteur des colonnes est bornée : **l'ensemble $\Delta$ des colonnes possibles est fini.**

### Q27
#### Solution

Pour $C,D\in\Delta$, on forme, en lisant du bas vers le haut et sans la ligne 0 :

- dans $C$, la liste des entrées de rang $\mathrm{i}$ ou $\mathrm{ii}$ ;
- dans $D$, la liste des entrées de rang $\mathrm{ii}$ ou $\mathrm{iii}$.

**Le mot $CD$ est un facteur possible si et seulement si ces listes ont la même longueur et si, terme à terme :**

1. les sens des deux entrées sont les mêmes ;
2. leurs rangs sont respectivement $\mathrm{i},\mathrm{ii}$ ou $\mathrm{ii},\mathrm{iii}$ ;
3. le pointeur de l'entrée de $C$ est le numéro de ligne de l'entrée correspondante de $D$.

En effet, dans une trace ces listes décrivent les mêmes coups franchissant la coupure entre les deux colonnes, dans le même ordre chronologique. Cela prouve la nécessité.

Réciproquement, dans une partie témoin de $C$, gardons le tablier jusqu'à $C$ inclus. Dans une partie témoin de $D$, gardons le tablier à partir de $D$ inclus. Juxtaposons ces deux morceaux. Dans chaque chronologie, écartons les coups entièrement extérieurs au morceau gardé. Les coups traversant la coupure se correspondent dans l'ordre : on réunit leurs deux portions en un seul saut, de même sens sur trois cases consécutives. Entre deux tels sauts, ainsi qu'avant le premier et après le dernier, on exécute les coups internes de chaque morceau dans leur ordre. Ils n'agissent pas sur l'autre morceau. Chaque moitié conserve donc ses états successifs aux coups qui la touchent, et les sauts réunis sont légaux. Les ordres en colonne sont conservés ; les pointeurs à la coupure sont corrects par la condition 3. **La partie ainsi recollée a les colonnes consécutives $C,D$.**

### Q28
#### Solution

Notons $I$ l'ensemble des colonnes de $\Delta$ dont toutes les entrées marquées sont de rang $\mathrm{i}$. Notons $F$ celui des colonnes dont toutes les entrées marquées sont de rang $\mathrm{iii}$. Ce sont les conditions pour qu'aucun coup ne dépasse, respectivement, le bord gauche et le bord droit. Une colonne sans entrée marquée satisfait les deux conditions.

Un mot non vide $C_1\cdots C_n$ est une trace **si et seulement si** $C_1\in I$, $C_n\in F$ et chaque paire consécutive satisfait Q27. La nécessité résulte de la construction des traces.

Pour la réciproque, on tronque à gauche un témoin de $C_1$, puisqu'aucun coup ne franchit la coupure. À partir d'une trace commençant par $C_1\cdots C_j$, le recollement de Q27 après $C_j$ et avant une occurrence témoin de $C_{j+1}$ prolonge ce préfixe d'une colonne.

Enfin, on tronque après $C_n$ sans couper de coup, car $C_n\in F$.

L'automate a un état initial non final $s$ et un état par colonne de $\Delta$. On met :

- $s\xrightarrow{C}C$ pour $C\in I$ ;
- $C\xrightarrow{D}D$ pour chaque paire compatible de Q27 ;
- pour états finaux, les colonnes de $F$.

**Cet automate reconnaît exactement $\mathcal T$ et est local** : toutes les transitions portant une même lettre aboutissent au même état.

### Q29
#### Solution

Pour une colonne $C$, notons $b(C)$ son bit initial, et $t(C)$ son dernier bit, lu au sommet, éventuellement sur la ligne 0. Étendons ces deux applications lettre à lettre aux mots. Une trace est gagnante si et seulement si son mot de sommet est dans $P$. Ainsi,

$$\boxed{R=b\bigl(\mathcal T\cap t^{-1}(P)\bigr)}$$

On prend le produit de l'automate de Q28 avec celui de Q19 : à la lecture de $C$, le premier lit $C$ et le second lit $t(C)$. On exige que les deux états soient finaux. On remplace ensuite sur chaque transition son étiquette $C$ par $b(C)$. L'automate fini obtenu, éventuellement non déterministe, accepte un mot exactement lorsqu'il est la base d'une trace gagnante. **Il reconnaît $R$.**

### Q30
#### Solution

On déterminise une fois pour toutes l'automate de Q29 et on le complète au besoin. Une lecture de gauche à droite effectue une transition par symbole, puis teste si l'état atteint est final. L'automate étant indépendant de $n$, cela prend **$O(n)$ en temps**.

Sur l'entrée $0^n$, la réponse est négative. Si une position n'était pas examinée, remplacer son 0 par un 1 ne modifierait pas les observations de l'algorithme, alors que ce nouveau motif est ponctuel et résoluble sans coup. Il faut donc examiner $n$ symboles dans le pire cas. Dans le modèle de lecture par symboles, la complexité optimale est

$$\boxed{\Theta(n)}$$

## Bilan

Sur le tablier européen, un arc doit représenter un coup **composé** pour que la distance en largeur donne le minimum demandé. Sur la bande, la borne uniforme sur les bascules rend l'alphabet des colonnes fini ; le recollement de colonnes compatibles rend les traces reconnaissables localement. La projection des traces gagnantes donne alors une décision en temps linéaire optimal.
