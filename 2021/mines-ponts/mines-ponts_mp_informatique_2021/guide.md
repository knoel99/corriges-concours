# Mines-Ponts MP — Informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4f81c0e73ce7eff4f1ff76548d9ad68dd948277b#diff-add9d81122c4932f109e12b2c6cc5df55a35a164f995401748d3323f87b73e87) |

## Présentation du sujet

Le même jeu soulève deux questions différentes. Sur un **tablier fixé**, on veut minimiser le nombre de coups composés : il faut choisir les bons sommets et surtout les bons arcs d'un graphe. Sur une **bande de longueur variable**, on veut seulement décider si une suite de coups simples peut laisser un unique fichet : le résultat remarquable est qu'un automate de taille indépendante de la bande suffit.

- **Q1–Q17 : programmation OCaml et graphes.** Les petites fonctions s'assemblent : numéro d'encoche, masque de bits, déplacement d'un fichet, successeurs d'un motif, puis parcours par strates.
- **Q18–Q30 : langages et automates.** Un variant borne le nombre de changements dans une case. On peut alors décrire une partie par des colonnes de hauteur bornée. La difficulté est de prouver que des colonnes vérifiées deux à deux représentent bien une partie entière.

**Gestion possible des 3 heures :** environ 75 minutes pour le tablier européen, 40 minutes pour Q18–Q24, 55 minutes pour les traces et les automates, et 10 minutes de relecture. Les masques des Q5–Q9, le dictionnaire de Q14 et l'automate de Q19 sont des questions courtes à ne pas laisser de côté. En cas de blocage sur le recollement de Q27–Q28, on peut admettre l'automate des traces pour traiter Q29 et Q30.

## Partie 1 — Partie jouée sur le tablier européen en un minimum de coups

Un motif décrit la position de **tous** les fichets. Pendant la construction d'un coup composé, il faut en plus mémoriser **lequel** de ces fichets continue de sauter. Une fois le coup terminé, cette information n'est plus nécessaire pour chercher la distance au motif final.

### Q1
> [!INDICATION]
> Quand tous les arcs coûtent une unité, dans quel ordre faut-il explorer les distances pour que la première découverte de l'arrivée soit optimale ?

#### Solution

On utilise un **parcours en largeur**. Sa structure d'attente est une **file FIFO** : on insère en queue et on extrait en tête. Les voisins du sommet de départ sont donc traités avant que l'on développe les sommets de distance 2, et ainsi de suite.

> [!PIEGE]
> Un parcours en profondeur muni de simples marques de visite trouve un chemin si l'arrivée est accessible, mais son premier chemin n'est pas nécessairement le plus court.

### 1.1 — Numérotation du tablier

### Q2
> [!INDICATION]
> Inverser la formule du numéro par une division euclidienne. Il reste ensuite deux conditions géométriques à tester : le carré englobant et la découpe de ses angles.

#### Solution

Pour $z\ge 0$, le quotient par 8 est $y$ et le reste est $x$. Le reste peut valoir 7, alors que le carré ne va que de 0 à 6. À l'intérieur du carré, la somme des distances des deux coordonnées à 3 doit être au plus 4.

```ocaml
let numero_interieur (z:int) : bool =
  let x = z mod 8 and y = z / 8 in
  z >= 0 && x <= 6 && y <= 6 &&
  abs (x - 3) + abs (y - 3) <= 4
```

Tester seulement l'inégalité avec les valeurs absolues ne suffirait pas : par exemple, le couple $(7,3)$ la vérifie, mais ne se trouve pas dans le carré.

### Q3
> [!INDICATION]
> Examiner la dernière ligne du tablier avant de fixer la borne d'arrêt de l'énumération.

#### Solution

À $y=6$, on doit avoir $|x-3|\le 1$. Les trois numéros de cette ligne sont donc 50, 51 et **52**. Toutes les lignes précédentes ont des numéros plus petits. L'expression « inférieurs à 52 » ne doit pas conduire à omettre la dernière encoche : on parcourt de 0 à 52 **inclus**.

```ocaml
let numeros_europeens : int list =
  let rec aux z acc =
    if z < 0 then acc
    else if numero_interieur z then aux (z - 1) (z :: acc)
    else aux (z - 1) acc
  in
  aux 52 []
```

Ici, on examine les candidats dans l'ordre décroissant, mais on ajoute chaque numéro retenu en tête : la liste renvoyée est croissante. Un contrôle disponible sans exécuter le code est le nombre d'encoches par ligne : 3, 5, 7, 7, 7, 5 et 3, soit 37 en tout.

### Q4
> [!INDICATION]
> Modifier une seule coordonnée d'une unité dans la formule $8y+x$.

#### Solution

Une variation d'une unité de l'abscisse change le numéro d'une unité. Une variation d'une unité de l'ordonnée le change de huit unités.

Si le voisin existe, son numéro est donné par le déplacement correspondant.

- À gauche, $z-1$.
- À droite, $z+1$.
- En haut, $z+8$.
- En bas, $z-8$.

L'augmentation de $y$ va bien vers le **haut** dans le repère du sujet.

### 1.2 — Motifs

On reprend `type motif = int` et `type ponctuel = motif`. Un entier sert ici d'ensemble : le bit de rang $z$ indique l'appartenance de l'encoche $z$. Le plus grand rang utilisé est 52, qui tient dans les 62 bits disponibles.

### Q5
> [!INDICATION]
> Distinguer le numéro d'une encoche et l'entier dont ce numéro est le rang du seul bit allumé.

#### Solution

Le singleton $\{z\}$ est représenté par $2^z$. On part de l'entier 1, puis on décale son unique bit non nul.

```ocaml
let numero_vers_ponctuel (z:int) : ponctuel =
  1 lsl z
```

### Q6
> [!INDICATION]
> Chercher l'opération bit à bit correspondant à une union d'ensembles. Partir de l'ensemble vide.

#### Solution

Après lecture d'un préfixe de la liste, l'accumulateur doit avoir un 1 à chacun des rangs rencontrés qui désignent une encoche du tablier. On teste donc le numéro avec la fonction de Q2. Pour une encoche valide, le OU bit à bit conserve les bits déjà allumés et allume celui de cette encoche.

```ocaml
let numeros_vers_motif (l:int list) : motif =
  List.fold_left
    (fun m z -> if numero_interieur z then m lor (numero_vers_ponctuel z) else m)
    0 l
```

`List.fold_left` est le pli gauche appelé `fold` dans l'aide du sujet. Sur la liste vide, il renvoie sa valeur initiale 0. Si un numéro apparaît deux fois, son bit reste simplement à 1.

> [!PIEGE]
> Une somme de puissances de deux ne remplace le OU que si les numéros sont distincts : une répétition provoquerait une retenue.

### Q7
> [!INDICATION]
> La liste de Q3 et la fonction de Q6 ont précisément les types qu'il faut pour être combinées.

#### Solution

```ocaml
let motif_europeen : motif =
  numeros_vers_motif numeros_europeens
```

Ce masque contient les 37 bits utiles, pas tous les bits de rang compris entre 0 et 52. Il permettra de supprimer les résultats d'une translation qui tombe hors du tablier.

### Q8
> [!INDICATION]
> Pour un entier non nul, repérer le premier 1 rencontré en lisant l'écriture binaire depuis la droite. Jusqu'où se propage l'emprunt lorsqu'on soustrait 1 ?

#### Solution

Soit $r$ le rang du 1 de poids minimal de $m>0$. À droite de ce bit, $m$ ne contient que des zéros. La soustraction de 1 transforme ces zéros en uns et le bit $r$ en zéro ; elle ne change rien à gauche du bit $r$.

Dans le ET de $m$ et $m-1$, tous les bits de rang inférieur ou égal à $r$ valent donc 0. Les autres gardent leur valeur dans $m$. Ainsi `m land (m-1)` **efface exactement le 1 de poids minimal**. Le résultat est nul si et seulement si $m$ n'en contenait aucun autre.

Enfin, `m > 0` écarte le motif vide. La conjonction des deux tests caractérise bien un motif à une seule encoche.

> [!METHODE]
> Pour prouver une identité bit à bit liée à une soustraction, séparer les rangs situés avant l'emprunt, celui où il s'arrête et ceux qu'il n'atteint pas.

### Q9
> [!INDICATION]
> Former l'intersection des deux motifs. Que doit-il rester du singleton s'il est inclus ?

#### Solution

```ocaml
let inclus (m:motif) (p:ponctuel) : bool =
  (m land p) = p
```

Écrivons $p=2^z$. Le ET a un 0 à chaque rang différent de $z$, car $p$ y a un 0. Au rang $z$, son bit vaut $[m]_z$. Deux cas seulement sont possibles : le résultat vaut $p$ lorsque la case est occupée, et 0 lorsqu'elle est libre. L'égalité testée exprime donc l'inclusion.

Cette écriture a aussi un sens ensembliste pour `p = 0` : elle renvoie vrai, car l'ensemble vide est inclus dans tout motif. Il faudra distinguer ce cas d'une vraie case occupée en Q11.

### Q10
> [!INDICATION]
> Le déplacement physique vers la gauche diminue le **numéro**. Choisir le décalage de bits correspondant, puis vérifier ce qui arrive au bord d'une ligne.

#### Solution

Le bit de rang $z$ doit passer au rang $z-1$. C'est un décalage binaire vers la **droite**. On garde ensuite seulement les bits du tablier.

```ocaml
let voisin_g (p:ponctuel) : ponctuel =
  (p lsr 1) land motif_europeen
```

Si le voisin géométrique existe, son bit est conservé. Si le voisin manque dans un angle de l'octogone, le masque l'efface. Reste le cas où l'on quitte une ligne par $x=0$ : le numéro obtenu a pour reste 7 modulo 8, colonne inutilisée. Lui aussi est effacé. Il n'y a donc pas de passage artificiel d'une ligne à la précédente.

### 1.3 — Coups simples et composés

### Q11
> [!INDICATION]
> Dans une direction fixée, appliquer deux fois la même fonction de voisinage. Ne pas confondre une encoche libre avec une position qui n'existe pas.

> [!INDICATION]
> Une fois le saut autorisé, examiner les bits qui changent d'état plutôt que de reconstruire le motif entier.

#### Solution

Notons `p` le départ, `q` l'encoche sautée et `r` l'arrivée. Le départ est occupé par hypothèse. Pour `q`, on teste l'existence puis l'occupation ; pour `r`, l'existence puis la vacance. Sur ces trois cases distinctes, le changement est « occupé, occupé, libre » vers « libre, libre, occupé », dans l'ordre du saut.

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

Le masque du XOR contient les trois cases, et elles seules. Le second élément du couple retourné est `r` : c'est là que se trouve désormais le fichet que l'on suit.

### Q12
> [!INDICATION]
> Décomposer une suite de sauts en deux cas : elle est vide, ou elle possède un premier saut. Quel paramètre diminue strictement dans les appels récursifs ?

#### Solution

S'arrêter immédiatement donne le couple `(m, p)`. Sinon, chaque choix dans `coup_simple (m, p)` fournit à la fois le nouveau motif et la nouvelle position du **même** fichet. On peut donc rappeler la même fonction sur ce couple.

```ocaml
let rec coup_compose ((m, p) : motif * ponctuel)
    : (motif * ponctuel) list =
  let suites = List.map coup_compose (coup_simple (m, p)) in
  List.sort_uniq compare ((m, p) :: List.concat suites)
```

`List.concat` réunit les listes de réponses et `List.sort_uniq compare` n'en conserve qu'un exemplaire par couple distinct. La récursion ne s'appelle que sur des sauts simples effectivement joués : à chaque niveau, le nombre de fichets diminue de 1. Même si le fichet mobile revenait sur une encoche déjà visitée, le motif ne pourrait pas redevenir celui d'avant le saut.

> [!PIEGE]
> Si on retire `(m, p)` de la formule récursive, les appels sans saut possible renvoient la liste vide. Tous les autres appels concatènent alors des listes vides et renvoient eux aussi la liste vide.

### Q13
> [!INDICATION]
> Le choix du fichet est libre au début du coup, pas entre deux sauts de ce coup. À quel moment peut-on oublier sa position ?

#### Solution

Pour chaque encoche occupée, on fixe le fichet qui part, on génère son coup composé, puis on conserve les premières composantes des résultats. Deux choix peuvent donner le même motif, en particulier quand aucun saut n'est joué.

```ocaml
let mouvements (m:motif) : motif list =
  let depuis z =
    let p = numero_vers_ponctuel z in
    if inclus m p then List.map fst (coup_compose (m, p))
    else []
  in
  List.sort_uniq compare (List.concat (List.map depuis numeros_europeens))
```

Cette version prend l'union sur les fichets de départ : elle donne `[]` si le motif est vide. Si l'on compte le coup de zéro saut même en l'absence de tout fichet à choisir, le seul ajustement est de renvoyer `[0]` pour `m = 0`. Cela ne change aucune recherche de minimum : rester sur place n'améliore pas une distance.

### 1.4 — Partie de longueur minimale

### Q14
> [!INDICATION]
> Le booléen demandé décrit une modification, pas l'appartenance de la clé après l'appel.

#### Solution

```ocaml
let add_and_mem (d:dico) (s:int) (m:motif) : bool =
  if mem d m then false
  else (add d m s; true)
```

Une clé déjà présente conserve ainsi sa **première** valeur. Dans la seconde branche, le point-virgule séquence l'insertion, de type `unit`, puis le retour de `true`.

### Q15
> [!INDICATION]
> Il y a deux listes à parcourir : les motifs de départ, puis les successeurs de chacun. Utiliser le booléen de Q14 pour construire la liste de sortie au moment même de la découverte.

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

Le pli intérieur examine un à un les voisins du motif `t`. Le pli extérieur transmet l'accumulateur obtenu au motif de départ suivant. Un voisin déjà marqué avant l'appel est ignoré ; un voisin nouveau est marqué et ajouté à l'accumulateur. Il est donc déjà connu même s'il réapparaît lors du traitement d'un autre `t`.

> [!METHODE]
> Dans un parcours en largeur, marquer dès la **découverte** évite que deux sommets de la même couche ne mettent en attente deux fois le même successeur.

### Q16
> [!INDICATION]
> Préciser la distance de la liste courante avant d'appeler `strate`. Penser au cas où le départ est déjà l'arrivée.

#### Solution

La première liste contient seulement `mi`, associé à 0. Si la liste courante est à distance `s`, les nouveaux motifs ajoutés en la développant doivent recevoir `s + 1`.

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

Le test de présence précède la construction de la couche : si `mi = mf`, on retourne immédiatement 0. Sinon, la recherche finira par rencontrer `mf`, car le sujet suppose qu'une partie reliant les deux motifs existe. Sans cette hypothèse, il faudrait aussi arrêter la recherche lorsque la liste courante est vide et signaler l'inaccessibilité.

### Q17
> [!INDICATION]
> Identifier ce qu'il faut compter comme un arc. Prouver ensuite que la liste à l'étape `s` est exactement l'ensemble des sommets de distance `s`.

#### Solution

On prend pour sommets les motifs du tablier, et pour successeurs d'un motif les éléments de `mouvements m`. Un parcours de $s$ arcs correspond donc à une partie en $s$ **coups composés**. Les éventuelles boucles dues au coup nul ne raccourcissent aucun chemin.

L'invariant est double : à l'entrée de `parcours s l`, le dictionnaire connaît les distances de tous les sommets de distance au plus $s$ et d'eux seuls ; la liste `l` est la couche de distance exactement $s$. C'est vrai initialement. Pour passer à l'étape suivante :

- un sommet découvert depuis `l` est atteignable en $s+1$ arcs ; s'il est nouveau, il n'était atteignable en aucune longueur au plus $s$ ;
- tout sommet de distance $s+1$ a un prédécesseur de distance $s$ sur un plus court chemin. Ce prédécesseur figure dans `l`, donc le sommet sera découvert.

On traite ainsi une couche entière avant de développer la suivante. **C'est bien le parcours en largeur de Q1**, même si la file est ici représentée par des listes de couches et non par des opérations explicites d'enfilement et de défilement.

> [!PIEGE]
> La récursion de Q12 explore des suites de sauts pour calculer les voisins d'un seul sommet. Son ordre interne ne détermine pas l'ordre du parcours du graphe des motifs.

## Partie 2 — Reconnaissance des motifs résolubles sur le tablier unidimensionnel

Ici un mot représente le tablier de gauche à droite et chaque coup est simple. Il faut distinguer le **mot initial**, sur l'alphabet binaire, et la **trace**, sur un alphabet plus riche, qui servira de témoin de résolubilité.

### 2.1 — Mots de motifs ponctuels

### Q18
> [!INDICATION]
> Décrire séparément ce qui peut se trouver avant et après l'unique fichet.

#### Solution

$$\boxed{0^*\,1\,0^*}$$

Les deux suites de zéros peuvent être vides, indépendamment l'une de l'autre.

### Q19
> [!INDICATION]
> Quelle information sur le nombre de `1` déjà lus doit être gardée ? Au-delà d'un certain nombre, la valeur exacte est inutile.

#### Solution

On prend un état pour « aucun `1` », un pour « exactement un `1` », et un puits pour « au moins deux `1` ». L'état initial est `q0` et le seul état final est `q1`.

```text
→ q0 ──1──▶ ((q1)) ──1──▶ q2
  q0 ──0──▶ q0
  q1 ──0──▶ q1
  q2 ──0,1──▶ q2
```

Les zéros ne modifient le compteur dans aucun des trois états. Un dessin sans l'état puits convient aussi si l'on utilise un automate partiel : il n'y a alors pas de transition depuis `q1` sur `1`.

### Q20
> [!INDICATION]
> Un langage local teste la première lettre, la dernière et les facteurs de longueur 2. Chercher un mot incorrect dont chacun de ces tests serait imposé comme licite par un exemple correct.

#### Solution

La lettre 0 peut commencer un mot de $P$ (`01`) et en terminer un (`10`). Le couple `00` apparaît à l'intérieur d'un mot de $P$, par exemple `001`. Aucune description locale de $P$ ne peut donc interdire le début 0, la fin 0 ou le facteur `00`.

Or le mot `00` commence et finit par 0, et son seul facteur de longueur 2 est `00`. Il passerait tous les tests alors qu'il ne contient aucun fichet. **$P$ n'est pas local.**

> [!METHODE]
> Pour réfuter la localité, il suffit d'un mot extérieur au langage dont les deux bords et chaque paire de lettres consécutives sont attestés. Les attestations n'ont pas besoin de provenir du même mot.

### 2.2 — Bascules de l'état d'une encoche

### Q21
> [!INDICATION]
> Regrouper les termes du variant par distance à $k$, et non par numéro de case.

#### Solution

La case $k$ apporte au plus 1. Pour une distance $d\ge 1$, il n'existe que deux emplacements candidats, $k-d$ et $k+d$, dont certains peuvent même être hors du tablier. Chacun apporte au plus $\varphi^d$. Il vient

$$V_k(w)\le 1+2\sum_{d=1}^{+\infty}\varphi^d.$$

La série est majorée par 2 d'après le sujet. On peut donc prendre **$S=5$** pour tous les tabliers et toutes les cases. Le variant est également positif ou nul puisque chaque terme de sa définition l'est.

### Q22
> [!INDICATION]
> Écrire le bilan d'un seul saut : deux poids disparaissent et un apparaît. Prendre pour référence la distance de l'arrivée à $k$.

> [!INDICATION]
> La relation vérifiée par $\varphi$ permet de comparer le poids de l'arrivée à deux poids situés une et deux unités de distance plus loin.

#### Solution

Fixons $k$ et notons $g_j=\varphi^{|j-k|}$. Soient $a$ le départ du saut, $b$ la case sautée et $c$ l'arrivée. La variation du variant est $g_c-g_a-g_b$ ; aucune autre case n'intervient.

Posons $d=|c-k|$. Pour aller de $k$ à $a$ en passant par l'arrivée, il suffit de parcourir deux cases supplémentaires en sens inverse du saut.

Ainsi $|a-k|\le d+2$. De même, $|b-k|\le d+1$. La base $\varphi$ est strictement comprise entre 0 et 1, donc les puissances décroissent avec l'exposant. On obtient

$$g_a+g_b\ge \varphi^d(\varphi^2+\varphi).$$

La parenthèse vaut 1. Les poids supprimés compensent au moins le poids ajouté, quelle que soit la direction du saut. **La suite des variants est décroissante au sens large.**

> [!PIEGE]
> Une décroissance stricte serait fausse : si l'arrivée est précisément $k$, les poids supprimés valent $\varphi^2$ et $\varphi$, et leur somme vaut le poids ajouté.

### Q23
> [!INDICATION]
> Si la case $k$ se vide, quels rôles peut-elle jouer parmi les trois cases du saut ? Calculer la perte exacte pour chacun d'eux.

#### Solution

On reprend les noms $a,b,c$ de Q22. L'arrivée se remplit, elle ne peut donc pas être $k$. Il reste deux cas.

- Si $k=a$, les poids supprimés sont $1$ et $\varphi$. On ajoute le poids $\varphi^2$, d'où une perte de $1+\varphi-\varphi^2$.
- Si $k=b$, le poids $1$ disparaît. Les poids du départ et de l'arrivée valent tous deux $\varphi$ et se compensent. La perte est donc de $1$.

Dans le premier cas $\varphi^2<\varphi$, donc la perte y est même strictement supérieure à 1. Dans les deux cas on a

$$\boxed{V_k(w_{i+1})\le V_k(w_i)-1}$$

### Q24
> [!INDICATION]
> Additionner les pertes le long de la partie. Il suffit d'abord de borner les bascules dans un seul sens ; utiliser ensuite le fait que l'on observe un bit.

#### Solution

Notons $D$ le nombre de vidages de la case $k$, c'est-à-dire de bascules de 1 à 0. On perd au moins une unité de variant pour chacun de ces vidages (Q23), et on ne regagne rien lors des autres coups (Q22). Ainsi

$$D\le V_k(w_0)-V_k(w_m).$$

Le premier variant est au plus 5 et le dernier est au moins 0. Il ne peut donc y avoir plus de cinq vidages. Entre deux remplissages de la case, il y a nécessairement eu un vidage. Le nombre de remplissages est donc au plus $D+1$, le 1 supplémentaire couvrant un premier remplissage si la case était initialement vide.

Le nombre total de **changements** est au plus $2D+1$, donc **$\alpha=11$ convient**. On ne demande pas la plus petite constante possible.

> [!METHODE]
> Une quantité décroissante ne borne pas à elle seule le nombre d'étapes. Ce qui borne ici le nombre de vidages est la **perte minimale uniforme** à chacune des étapes que l'on compte.

### 2.3 — Trace d'une partie

### Q25
> [!INDICATION]
> La hauteur d'une entrée après tassement n'est plus son temps global. Quelles informations permettent encore de regrouper les trois entrées d'un même coup ?

> [!INDICATION]
> Chercher un coup que les trois colonnes concernées sont toutes prêtes à effectuer. Pour montrer qu'il en existe un, on a le droit d'utiliser le fait que la trace donnée provient d'une vraie partie.

#### Solution

La ligne 0 donne $w_0$. Pour retrouver les coups, on part de chaque entrée de rang $\mathrm{i}$. Son pointeur désigne l'entrée de rang $\mathrm{ii}$ dans la colonne suivante ; le pointeur de celle-ci désigne l'entrée de rang $\mathrm{iii}$ dans la troisième colonne. La flèche donne le sens du saut. Dans l'exemple du sujet, le second saut touche les colonnes 2, 3 et 4 : ses entrées se trouvent après tassement aux hauteurs 2, 2 et 1. Les chercher toutes à la même hauteur ne permettrait pas de le retrouver.

On marque d'abord toutes les entrées de coups comme non traitées. On répète la construction suivante :

1. repérer un triplet dont chaque entrée est la première non traitée de sa colonne, en lisant depuis la base ;
2. effectuer le saut correspondant sur le mot courant et inscrire le nouveau mot dans la partie reconstruite ;
3. marquer les trois entrées comme traitées. On conserve leurs anciens numéros de ligne pour interpréter les pointeurs.

**Pourquoi le procédé ne se bloque-t-il pas ?** Fixons, pour la preuve seulement, une partie témoin ayant cette trace. Tant qu'il reste des coups, le premier coup restant dans la chronologie témoin n'a aucun prédécesseur encore non traité dans ses trois colonnes. Le test de l'étape 1 réussit donc pour au moins un triplet, sans qu'on ait à connaître le témoin.

**Pourquoi le choix est-il libre parmi les triplets disponibles ?** Sur chaque case touchée, tous les changements précédents de la colonne ont déjà été faits dans leur ordre, et aucun suivant ne l'a été. La case a par conséquent la bonne valeur avant le saut. Celui-ci est légal, et son exécution prolonge d'une entrée le préfixe traité dans chacune des trois colonnes. Par récurrence, tous les coups sont exécutés. Les ordres verticaux et les associations en triplets restant les mêmes, la trace reconstruite est bien celle de départ.

> [!METHODE]
> Une trace peut perdre l'ordre entre deux opérations indépendantes tout en conservant assez d'information pour les rejouer. Il faut reconstruire **un** ordre compatible, pas deviner la chronologie d'origine.

### Q26
> [!INDICATION]
> Que compte la hauteur d'une colonne après abaissement ? Penser aussi à borner les entiers inscrits comme pointeurs.

#### Solution

Chaque colonne contient une entrée non marquée pour le symbole initial. Au-dessus, une entrée n'a survécu à l'effacement que si la case a basculé. Par Q24, il y en a au plus $\alpha$. Comme les entrées sont tassées, aucune colonne n'utilise de ligne au-dessus de la ligne $\alpha$ : **au plus 12 lignes sont non vides, ligne 0 comprise**.

Le bit, la flèche et le rang appartiennent à des ensembles finis. Un pointeur éventuel ne désigne pas un instant de la partie : il désigne une hauteur **après** abaissement, entre 1 et $\alpha$. Les entrées d'une colonne se choisissent donc dans un alphabet fini, et la suite de ces entrées a une longueur bornée. Il n'existe par conséquent qu'un nombre fini de valeurs de colonnes, même lorsque $n$ et la longueur de la partie ne sont pas fixés.

### Q27
> [!INDICATION]
> Imaginer une coupure entre deux colonnes. D'un côté comme de l'autre, extraire uniquement les entrées des coups qui traversent cette coupure. La marque de rang se lit de gauche à droite indépendamment du sens du saut.

> [!INDICATION]
> Pour la réciproque, une colonne de $\Delta$ a par définition une partie témoin. Essayer de juxtaposer la partie gauche d'un témoin et la partie droite de l'autre en synchronisant les coups qui touchent les deux morceaux.

#### Solution

Soient $C$ et $D$ deux colonnes de $\Delta$, dans cet ordre de gauche à droite. De chaque côté, on extrait les entrées des coups qui traversent la coupure, **dans l'ordre du bas vers le haut**.

- Dans $C$, on retient les entrées de rang $\mathrm{i}$ ou $\mathrm{ii}$. Leur pointeur indique la hauteur de l'entrée suivante du saut.
- Dans $D$, on retient les entrées de rang $\mathrm{ii}$ ou $\mathrm{iii}$. On relève la hauteur de chacune dans la colonne.

La paire est dite **compatible** si les listes ont même longueur et si, pour chaque paire d'entrées en vis-à-vis dans ces listes :

- les rangs forment le couple $(\mathrm{i},\mathrm{ii})$ ou $(\mathrm{ii},\mathrm{iii})$ ;
- la flèche est la même ;
- la hauteur pointée à gauche est exactement la hauteur effective à droite.

Les bits de sortie sont déjà prescrits par le rang et le sens : de gauche à droite, `001` pour un saut vers la droite, `100` pour un saut vers la gauche. Les colonnes étant prises dans $\Delta$, ces bits sont individuellement corrects.

**Nécessité.** Dans une vraie partie, les coups qui traversent la coupure forment une seule suite chronologique. Le tassement préserve son ordre de chaque côté ; les pointeurs ont justement été inscrits pour relier les entrées correspondantes. D'où les trois tests, sans entrée manquante ni surnuméraire.

**Suffisance.** Choisissons une partie où la colonne $C$ apparaît et gardons tout ce qui se trouve de son bord gauche jusqu'à $C$ inclus. Dans une partie témoin de $D$, gardons de $D$ inclus jusqu'au bord droit. Juxtaposons les deux portions de mots initiaux. Sur chaque morceau, la chronologie témoin contient maintenant des coups intérieurs entiers et des portions de coups à la coupure ; les coups ne touchant pas du tout le morceau sont écartés.

Les deux listes compatibles indiquent **quand synchroniser** les morceaux. On exécute les coups intérieurs de gauche précédant le premier coup partagé, puis ceux de droite précédant ce même coup. Ces actions sont indépendantes. Les deux portions du coup partagé constituent alors un saut entier : les rangs garantissent trois cases consécutives, les flèches garantissent le même sens, et les cases ont les valeurs de leurs témoins respectifs. On exécute ce saut. On recommence pour chaque coup partagé, puis on termine par les coups intérieurs restants. S'il n'y a aucun coup partagé, on exécute simplement les deux chronologies intérieures.

Chaque case a ainsi subi les changements de son témoin dans le même ordre. Les hauteurs sont conservées, et la condition sur les pointeurs garantit leur validité au raccord. La nouvelle partie contient donc effectivement $CD$ dans sa trace. **Les facteurs de longueur 2 sont exactement les paires compatibles.**

> [!PIEGE]
> Vérifier seulement que chaque pointeur aboutit à un symbole de bon rang ne suffit pas. Il faut aussi la réciproque (pas d'entrée orpheline à droite) et le même ordre des coups partagés. C'est ce qu'assure la comparaison des deux listes terme à terme.

### Q28
> [!INDICATION]
> Les paires ne testent pas ce qui se passerait au-delà de la première et de la dernière colonne. Traduire l'absence de voisin extérieur en une condition sur les rangs.

> [!INDICATION]
> Pour prouver que les tests sont suffisants, prolonger un préfixe déjà réalisé en utilisant le recollement de Q27.

#### Solution

Dans la première colonne, toute entrée marquée est la plus à gauche de son saut : seul le rang $\mathrm{i}$ est possible. Dans la dernière colonne, seul le rang $\mathrm{iii}$ est possible. Appelons $I$ et $F$ les ensembles de colonnes de $\Delta$ vérifiant respectivement ces deux conditions. Une colonne réduite à son bit initial fait partie des deux ensembles.

On obtient le critère suivant pour un mot non vide :

1. sa première lettre est dans $I$ ;
2. ses paires consécutives sont compatibles au sens de Q27 ;
3. sa dernière lettre est dans $F$.

Une trace passe nécessairement ces tests. Pour la réciproque, partons d'un témoin de la première lettre $C_1$. Un coup qui traverse la coupure juste avant cette colonne y laisserait une entrée de rang $\mathrm{ii}$ ou $\mathrm{iii}$, ce que la condition de bord exclut. On peut donc supprimer les colonnes précédentes et les coups qui s'y déroulent. Cela donne une trace commençant par la bonne lettre.

Supposons construit un témoin dont le début est $C_1\cdots C_j$. Conservons ce début et appliquons le recollement de Q27 avec le morceau commençant à une occurrence de $C_{j+1}$ dans son propre témoin. La compatibilité de $C_j,C_{j+1}$ donne une trace qui commence cette fois par $C_1\cdots C_{j+1}$.

Après la dernière étape, on supprime ce qui suit $C_n$. Aucun saut ne franchit ce bord puisque $C_n\in F$. Il reste bien une partie sur les $n$ cases voulues. Pour une seule colonne, les deux conditions de bord interdisent tout saut.

**Automate local.** On crée un état initial $s$ non final et un état par lettre de $\Delta$. Les transitions sont les suivantes.

- Depuis $s$, la transition $s\xrightarrow{C}C$ existe pour toute colonne $C\in I$.
- La transition $C\xrightarrow{D}D$ existe exactement si $CD$ passe le test de Q27.

Les états acceptants sont ceux de $F$. Toutes les transitions d'étiquette $D$ aboutissent au même état $D$. Cet automate fini partiel est donc **local** et reconnaît exactement $\mathcal T$.

> [!METHODE]
> L'état mémorise seulement la dernière colonne lue. Ce qui justifie cette économie de mémoire n'est pas la seule finitude de $\Delta$ : c'est la preuve que les tests de bords et de paires **suffisent**.

### Q29
> [!INDICATION]
> Dans une colonne tassée, où lire la case avant le premier coup ? Où lire sa valeur lorsque toute la partie est terminée ?

> [!INDICATION]
> Commencer par vérifier que la trace est gagnante tout en gardant les lettres de $\Delta$. Ensuite seulement, oublier sur chaque transition les informations qui ne figurent pas dans le mot initial.

#### Solution

Soit $b(C)$ le bit à la base d'une colonne et $t(C)$ le dernier bit, sans les annotations. Si la case n'a jamais changé, ces deux bits sont portés par la même entrée. Sur une trace entière, lire les bases donne donc le mot **initial** ; lire les sommets donne le mot **final**.

On forme d'abord un automate produit. La première composante suit l'automate de $\mathcal T$ sur les lettres $C$. La seconde suit l'automate de $P$ sur les bits $t(C)$. On part des deux états initiaux et on accepte si les deux composantes acceptent. Cet automate lit encore des **colonnes** et reconnaît précisément les traces de parties finissant avec un unique fichet.

On change ensuite chaque étiquette de transition $C$ en $b(C)$, sans changer les états initiaux ni finaux. Plusieurs choix de colonne peuvent maintenant correspondre au même bit lu : c'est permis dans un automate non déterministe.

- Si un mot $w$ est résoluble, une de ses parties gagnantes fournit une trace acceptée par le produit. Le même chemin après réétiquetage lit $w$.
- Si le nouvel automate accepte $w$, chaque transition de son chemin acceptant provient d'une transition étiquetée par une colonne. Ces colonnes forment une trace acceptée par le produit, de base $w$ et de sommet dans $P$. Elles attestent une partie gagnante depuis $w$.

On a ainsi construit un automate fini de langage

$$\boxed{R=b\bigl(\mathcal T\cap t^{-1}(P)\bigr)}$$

où $b$ et $t$ sont appliquées lettre à lettre.

> [!PIEGE]
> Les sommets doivent former un mot de $P$, pas les bases. Exiger un unique `1` dès la lecture des bases ne reconnaîtrait que les motifs déjà ponctuels.

### Q30
> [!INDICATION]
> L'automate dépend-il de la longueur de l'entrée ? Distinguer le coût de sa préparation et celui du traitement d'un mot.

> [!INDICATION]
> Pour la borne inférieure, chercher un mot dont la réponse change si l'on modifie un symbole à une position quelconque.

#### Solution

On déterminise l'automate de Q29, par exemple en prenant pour état l'ensemble des états encore possibles, et l'on prépare sa table de transitions. Le nombre d'états peut être grand, mais c'est une **constante indépendante de $n$**. Pour une entrée de longueur $n$, on part de l'état initial, on suit la table pour chacun des $n$ bits et on consulte le caractère final de l'état d'arrivée. Cela donne un temps $O(n)$ et un espace auxiliaire $O(1)$ pour la lecture, la table étant fixée.

Il reste à exclure un algorithme qui déciderait toujours la réponse en consultant beaucoup moins de positions. Considérons $0^n$. Il n'y a aucun fichet, donc aucune partie gagnante. Si l'algorithme ne consultait pas la position $j$ sur cette entrée, le mot identique sauf en $j$, où l'on met un 1, conduirait aux mêmes observations et à la même décision. Pourtant, ce deuxième mot est gagnant en zéro coup. La contradiction oblige à lire les $n$ positions sur l'entrée nulle, même si le modèle permet de choisir librement la prochaine position à consulter.

**La complexité en temps dans le pire des cas est donc optimale : $\Theta(n)$** pour une entrée donnée symbole par symbole.

## Bilan

Trois choix de représentation portent la solution :

- **Pour minimiser**, le sommet est un motif et l'arc est l'action dont on veut compter les occurrences. Le couple « motif, fichet suivi » ne sert qu'à fabriquer un tel arc.
- **Pour borner**, on se place en une case $k$. La somme pondérée ne croît jamais et perd au moins une unité chaque fois que cette case se vide. Une borne sur un réel donne ainsi une borne sur un nombre d'événements.
- **Pour reconnaître**, on conserve une trace plus riche que le mot à tester. Sa hauteur bornée donne un alphabet fini ; la compatibilité aux coupures permet la vérification locale ; le produit puis le réétiquetage expriment « il existe une partie gagnante ».

Pour retravailler les deux preuves les plus transposables, on peut refaire Q17 en donnant les deux inclusions qui caractérisent la couche suivante, puis Q27 en distinguant clairement **vérifier une trace existante** et **construire une partie à partir de colonnes compatibles**.
