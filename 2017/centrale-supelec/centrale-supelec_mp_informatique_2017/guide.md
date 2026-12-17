# Centrale-Supélec MP — Informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

On connaît les ordres envoyés à une machine, mais on ignore son état de départ. Peut-on, après une suite d'ordres bien choisie, garantir son **état d'arrivée** ? Le mot « synchronisant » traduit cette exigence : toutes les exécutions lisent le **même mot**, à partir d'états éventuellement différents.

Les 32 questions de cette épreuve d'option informatique se répartissent en quatre parties :

- **I — Considérations générales (Q1 à Q10).** Lire un automate, programmer l'action d'un mot et reconnaître un langage en suivant des ensembles d'états.
- **II — Algorithmes classiques (Q11 à Q20).** Passer d'une file circulaire à un parcours en largeur à plusieurs sources. La preuve des distances minimales est le point délicat.
- **III — Réduction SAT (Q21 à Q25).** Lire la même suite de bits de deux manières : comme mot d'automate et comme distribution de vérité. Il faut expliquer le rôle de la borne de longueur.
- **IV — Existence (Q26 à Q32).** Remplacer une recherche parmi toutes les parties par une recherche sur les paires. On réutilise alors le parcours de II.

**Gestion des 4 heures.** Une répartition possible est de réserver 50 minutes à I, 75 à II, 45 à III, 55 à IV et 15 à la relecture. Les premières fonctions Caml, la manipulation de la file et le dénombrement de IV.B sont des questions courtes à ne pas sacrifier. Les parties I, II et III peuvent être cherchées indépendamment. Pour IV, il est utile d'avoir écrit en marge le sens du compteur et l'ordre des composantes des listes d'adjacence de II.

Dans les programmes, les types sont ceux de l'énoncé. `make_vect`, `vect_length` et `do_list` sont les primitives de Caml Light correspondant respectivement à `Array.make`, `Array.length` et `List.iter` en OCaml actuel.

## Partie I — Considérations générales

**Rappel de cours.** Un mot agit comme une composition d'applications : lire $uv$, c'est lire $u$, puis $v$. Pour suivre simultanément plusieurs états de départ, on peut donc remplacer les trajectoires individuelles par l'ensemble de leurs positions courantes.

### Q1
> [!INDICATION]
> Reprendre la définition avec son quantificateur « pour tout état ». Tester aussi le mot qui ne fait exécuter aucune transition.

#### Solution

**I.A —** Notons $q$ l'unique état. Pour toute lettre, le résultat de la transition doit appartenir à $\{q\}$ ; il ne peut donc être que $q$. C'est également l'état d'arrivée pour le mot vide. **Le langage des mots synchronisants est $\Sigma^*$.**

Dans la suite, le sujet suppose au contraire qu'il y a au moins deux états : le mot vide, qui laisse chaque état à sa place, ne sera plus synchronisant.

### Q2
> [!INDICATION]
> L'alphabet de la figure 2 est unaire. Comparer les positions des deux états après une lecture, puis après deux lectures.

#### Solution

**I.B —** Les deux arcs marqués $a$ entre les états se parcourent en sens opposés : chacun des deux états doit avoir exactement une transition sur $a$. Une lecture échange donc $1$ et $2$, et deux lectures les ramènent à leurs positions de départ. Selon la parité de $k$, le couple des images par $a^k$ est $(1,2)$ ou $(2,1)$. Il n'est jamais de la forme $(t,t)$. **Il n'y a pas de mot synchronisant.**

> [!PIEGE]
> Le fait que chaque état puisse atteindre l'autre ne suffit pas. Il faut comparer deux trajets qui lisent la même suite de lettres, et non choisir un trajet indépendant pour chaque départ.

### Q3
> [!INDICATION]
> Partir de l'ensemble des quatre états. Chercher une première lettre dont plusieurs flèches ont la même destination.

> [!INDICATION]
> Après avoir essayé $a$ en première position, ne suivre que les images restantes. Peut-on les placer en deux étapes sur une même destination ?

#### Solution

**I.C —** Pour la lettre $a$, les boucles en $2$ et $3$ et les liaisons horizontales de la figure 3 donnent deux groupes : $1,2$ vont en $2$ et $3,4$ vont en $3$. Il suffit dès lors de suivre les états $2$ et $3$. Sous $d$, le premier va en $1$ et le second en $2$. Une nouvelle lecture de $a$ envoie ces deux états en $2$ :

$$\{1,2,3,4\}\xrightarrow{a}\{2,3\}\xrightarrow{d}\{1,2\}\xrightarrow{a}\{2\}.$$

**Réponse : $ada$.** Cette lecture n'exige pas de reconstituer toutes les transitions de la figure.

### Q4
> [!INDICATION]
> La tête de la liste représente la première lettre à lire. Quel état faut-il transmettre à l'appel qui traitera la queue de la liste ?

#### Solution

**I.D —** Dans l'appel `delta_etoile m q u`, `q` est la position **avant** la lecture de ce qui reste du mot. Il n'y a donc rien à calculer si le mot est vide. Sinon, `m.delta q x` est la position correcte au début de la lecture du suffixe `v`.

```ocaml
let rec delta_etoile m q u =
  match u with
  | [] -> q
  | x :: v -> delta_etoile m (m.delta q x) v ;;
```

La longueur de la liste décroît à chaque appel ; chaque lettre donne lieu à une seule transition. La récursion est terminale.

### Q5
> [!INDICATION]
> Faut-il comparer tous les couples de résultats ? Fixer un état de référence et chercher ce qui suffirait à contredire la synchronisation.

#### Solution

**I.E —** Puisque la machine est non vide et ses états numérotés à partir de zéro, on peut calculer l'image de $0$. Elle fixe l'unique cible à tester. La fonction auxiliaire examine les autres états et s'arrête à la première différence.

```ocaml
let est_synchronisant m u =
  let cible = delta_etoile m 0 u in
  let rec teste q =
    if q = m.n_etats then true
    else if delta_etoile m q u <> cible then false
    else teste (q + 1)
  in
  teste 1 ;;
```

À l'entrée de `teste q`, les états d'indice strictement inférieur à `q` ont tous l'image `cible`. Arriver à l'indice `m.n_etats` prouve ainsi le résultat sans accéder à un état hors de la machine. Avec $n$ états, le coût temporel est au plus $O(n(1+|u|))$.

### Q6
> [!INDICATION]
> Suivre deux trajectoires qui partent d'états différents et qui terminent ensemble. Que se passe-t-il juste avant leur première rencontre ?

#### Solution

**I.F —** Prenons deux états distincts et faisons-leur lire un mot synchronisant. Au départ les positions diffèrent, et à la fin elles sont égales. Il existe donc une première lettre du mot après laquelle elles sont égales. Si $q$ et $q'$ sont les positions immédiatement avant cette lecture, elles sont distinctes et la même lettre $x$ vérifie :

$$q\cdot x=q'\cdot x.$$

Ce sont ces **positions juste avant la rencontre** qui fournissent les deux états demandés ; elles ne sont pas nécessairement les états de départ.

> [!PIEGE]
> Il s'agit d'une condition nécessaire, pas suffisante. Par exemple, avec une seule lettre qui fixe $0$ et $2$ et envoie $1$ en $0$, il y a bien une fusion, mais aucun mot ne fusionne les deux états fixes.

### Q7
> [!INDICATION]
> Donner un sens concret à l'état $P$ de la machine des parties : quelles positions considère-t-on encore possibles ?

> [!INDICATION]
> Déterminer l'ensemble des positions possibles avant toute lecture, puis traduire « connaître l'état d'arrivée » par une condition sur la partie atteinte.

#### Solution

**I.G.1)** Si les départs possibles constituent $P$, la définition de $\widehat\delta$ donne exactement l'ensemble de leurs images après une lettre. Par récurrence sur la longueur du mot, on a :

$$\widehat\delta^{\,*}(P,u)=\{q\cdot u:q\in P\}.$$

Pour le mot vide, l'ensemble ne change pas. Pour ajouter une lettre, on prend l'image de chaque élément de l'ensemble déjà calculé, ce qui justifie l'étape de récurrence.

L'ignorance totale du départ correspond à l'état $Q$ de $\widehat M$. Une fois le mot lu, l'état réel est déterminé indépendamment du départ exactement quand l'ensemble des images ne contient qu'un élément. **On cherche donc un chemin de $Q$ vers l'un quelconque des singletons.**

### Q8
> [!INDICATION]
> Pour transformer la machine de la question précédente en automate reconnaissant un langage, quelles données manque-t-il à son graphe de transitions ?

#### Solution

**I.G.2)** On conserve les transitions de la machine des parties et on choisit :

- comme état initial, la partie $Q$ ;
- comme états finaux, tous les singletons.

Un mot est accepté si et seulement si son trajet depuis $Q$ finit dans un singleton. C'est précisément la propriété de synchronisation établie en I.G.1. L'automate a un ensemble fini d'états, de cardinal $2^{|Q|}$ : **le langage est reconnaissable.**

> [!METHODE]
> Une question d'existence de chemin devient une question de langage si l'on conserve les étiquettes : désigner le départ et les arrivées acceptables permet de reconnaître *tous* les mots témoins, pas seulement d'en trouver un.

### Q9
> [!INDICATION]
> Utiliser `f0`, qui donne les transitions sans avoir à interpréter le dessin. Calculer d'abord les images des singletons, puis prendre leurs unions.

> [!INDICATION]
> Pour lire le langage dans la table, distinguer le préfixe de zéros, la lecture du premier $1$ et ce qu'il reste alors à obtenir.

#### Solution

**I.G.3)** Par exemple, sur $1$, l'état $0$ va en $1$ et l'état $2$ va en $2$. La ligne de $\{0,2\}$ contient donc $\{1,2\}$ dans la colonne $1$. Sur la même lettre, les deux éléments de $\{1,2\}$ vont en $2$ : leur image est le singleton $\{2\}$. On obtient ainsi la table :

| Partie courante | Après $0$ | Après $1$ |
|---|---|---|
| $\varnothing$ | $\varnothing$ | $\varnothing$ |
| $\{0\}$ | $\{1\}$ | $\{1\}$ |
| $\{1\}$ | $\{0\}$ | $\{2\}$ |
| $\{2\}$ | $\{0\}$ | $\{2\}$ |
| $\{0,1\}$ | $\{0,1\}$ | $\{1,2\}$ |
| $\{0,2\}$ | $\{0,1\}$ | $\{1,2\}$ |
| $\{1,2\}$ | $\{0\}$ | $\{2\}$ |
| $\{0,1,2\}$ | $\{0,1\}$ | $\{1,2\}$ |

La machine demandée comporte bien les huit parties, y compris celles que l'on ne visite pas depuis l'état initial. Pour déterminer le langage, en revanche, seul le comportement **depuis $\{0,1,2\}$** importe.

1. Si on ne lit que des zéros, on reste dans l'ensemble entier pour le mot vide, ou dans $\{0,1\}$ après au moins un zéro.
2. Le premier $1$ envoie chacune de ces deux parties en $\{1,2\}$. Cette partie n'est pas finale.
3. Une lettre de plus, $0$ ou $1$, suffit. Une fois un singleton atteint, sa valeur peut changer, mais son cardinal ne change plus.

Le langage est celui des mots ayant un $1$ **ailleurs qu'en dernière position**, autrement dit, avec $+$ pour l'union :

$$\boxed{0^*1(0+1)(0+1)^*}$$

Les mots $10$ et $11$ en sont les deux exemples de longueur deux ; $01$, en revanche, s'arrête un pas trop tôt.

### Q10
> [!INDICATION]
> Les divers trajets peuvent visiter $q_0$ à des instants différents. Comment faire en sorte qu'une visite, une fois accomplie, reste détectable à la fin du mot ?

> [!INDICATION]
> Chercher une modification des seules transitions *issues* de $q_0$, de façon à ne pas perturber un trajet qui ne l'a pas encore visité.

#### Solution

**I.H —** On fabrique $M'$ avec les mêmes états et le même alphabet, en rendant $q_0$ absorbant : toute lettre l'envoie sur lui-même. Pour un départ $q$, comparons les deux lectures du même mot $u$. Avant la première visite à $q_0$, les transitions sont identiques. Si une telle visite a lieu, le trajet modifié reste ensuite en $q_0$. Si elle n'a pas lieu, les deux trajets coïncident jusqu'au bout. Ainsi :

$$q\cdot_{M'}u=q_0\quad\Longleftrightarrow\quad \text{un préfixe de }u\text{ mène de }q\text{ à }q_0\text{ dans }M.$$

Le préfixe peut être vide, notamment pour le départ en $q_0$. Exiger cette propriété pour tous les départs revient à exiger que $u$ synchronise $M'$ en $q_0$. Il n'est même pas nécessaire d'imposer la cible lors du test : en partant de $q_0$ dans $M'$, on ne peut pas terminer ailleurs. **Un appel au test d'existence sur $M'$ résout le problème.**

## Partie II — Algorithmes classiques

La file est de type **premier entré, premier sorti**. Le parcours l'utilise avec plusieurs sommets initiaux : les niveaux mesurent des distances à l'ensemble de ces sommets et non à un sommet distingué. Les étiquettes ne servent pas à calculer la distance, mais il faudra les conserver pour reconstruire un mot.

### Q11
> [!INDICATION]
> Dans la figure 5, `fin` désigne-t-il la dernière case occupée ou la prochaine case d'insertion ? Examiner ensuite les deux significations possibles de l'égalité des indices.

#### Solution

**II.A.1)** Les cases extérieures à la file peuvent encore contenir d'anciennes valeurs : on ne doit pas les lire pour décider s'il y a de la place. À capacité positive, quand `deb = fin`, soit il n'y a aucun élément, soit la file occupe tout le vecteur. Le champ `vide` distingue ces cas.

```ocaml
let ajoute f x =
  let k = vect_length f.tab in
  let pleine = if f.vide then k = 0 else f.deb = f.fin in
  if pleine then failwith "File pleine"
  else begin
    f.tab.(f.fin) <- x;
    f.fin <- (f.fin + 1) mod k;
    f.vide <- false
  end ;;
```

Le cas d'une capacité nulle est aussi refusé, avant tout calcul modulo `k`. Dans l'exemple de la figure 5, une insertion remplace la vieille valeur de la case $2$ par le nouvel élément ; `fin` prend la valeur $3$.

> [!PIEGE]
> Ne pas déclarer la file pleine lorsque l'avancement de `fin` *va* le rendre égal à `deb`. Cette convention sacrifierait une case ; le booléen du sujet permet justement d'utiliser toutes les cases.

### Q12
> [!INDICATION]
> Sauvegarder la valeur à rendre. À quel moment faut-il comparer les indices pour savoir si le retrait a vidé la file ?

#### Solution

**II.A.2)** La tête est à l'indice `deb`, même si cet indice est supérieur à `fin`. Il faut donc lire cette case, avancer d'une position circulaire, puis examiner les **nouveaux** indices. Si l'on vient de retirer l'unique élément, ils sont égaux.

```ocaml
let retire f =
  if f.vide then failwith "File vide"
  else begin
    let x = f.tab.(f.deb) in
    f.deb <- (f.deb + 1) mod (vect_length f.tab);
    f.vide <- (f.deb = f.fin);
    x
  end ;;
```

Dans la file donnée en exemple, on retire $4$ et `deb` passe de $9$ à $10$. Il n'y a pas à effacer la case $9$ : elle n'appartient plus à la portion logique du vecteur.

### Q13
> [!INDICATION]
> Compter les accès au vecteur et les opérations sur les indices. Ce nombre dépend-il du nombre d'éléments présents ?

#### Solution

**II.A.3)** Une insertion écrit une case et un retrait en lit une. Les accès aux champs, la lecture de la longueur du vecteur et le calcul du nouvel indice ont un coût constant. Aucune opération ne recopie le contenu de la file. Les deux complexités temporelles sont **$O(1)$**, y compris lorsque l'on repasse de la dernière case à la première.

### Q14
> [!INDICATION]
> Identifier la marque qui interdit une seconde insertion. Est-elle posée à l'insertion ou seulement à l'extraction ?

#### Solution

**II.B —** La valeur $\infty$ signifie « pas encore découvert ». Les sommets initiaux reçoivent une valeur finie lors de l'initialisation ; pour les autres, la valeur devient finie dès qu'on les met dans la file. Elle ne redevient jamais infinie. Même un sommet atteint par plusieurs arcs ne peut donc être inséré deux fois.

La boucle extérieure effectue une extraction par passage. Le nombre total d'éléments disponibles pour ces extractions, en comptant ceux ajoutés en cours de route, est au plus $|S|$. Les listes d'arcs que traite la boucle intérieure sont finies. **Les deux boucles terminent.**

> [!PIEGE]
> La longueur de la file n'est pas un variant décroissant : une extraction peut provoquer plusieurs insertions. C'est le nombre total d'insertions possibles qui donne la borne.

### Q15
> [!INDICATION]
> Ne pas multiplier le nombre de sommets par le nombre total d'arcs. Quelle portion de la représentation est parcourue lors du traitement d'un sommet ?

#### Solution

**II.C —** Créer les tableaux et la file prend un temps en $O(|S|)$. Parcourir l'ensemble des sources ne dépasse pas ce coût. La question précédente borne le nombre d'insertions et de retraits par un multiple de $|S|$, chaque opération prenant un temps constant.

Lorsqu'on retire $s$, on parcourt uniquement sa liste d'adjacence, y compris les arcs dont la destination est déjà marquée. En sommant ces longueurs sur les sommets retirés, on obtient au plus la somme des degrés sortants du graphe, soit $|A|$. D'où :

$$\boxed{O(|S|+|A|)}$$

Cette justification utilise la **représentation par listes d'adjacence** : il ne s'agit pas de rechercher les arcs d'origine $s$ dans une liste globale à chaque retrait.

### Q16
> [!INDICATION]
> Écrire la forme possible de la file quand la tête a la valeur $k$ et que l'invariant est vrai. Traiter séparément ce qui reste après le retrait et ce qui est inséré en queue.

#### Solution

**II.D —** Au début, la file ne contient que des sources, toutes de valeur $0$. Supposons que les valeurs soient rangées dans l'ordre croissant au sens large, avec un écart d'au plus un. En notant $k$ la valeur de la tête, la file contient un bloc de valeurs $k$, suivi éventuellement d'un bloc de valeurs $k+1$.

On retire un élément du premier bloc. On ne change la valeur d'aucun élément restant. Chaque voisin nouvellement découvert prend la valeur $k+1$ et rejoint la **fin** de la file. L'ordre reste donc correct. Si le premier bloc a disparu, toutes les valeurs restantes valent $k+1$ ; sinon l'écart est toujours au plus un. Cela prouve l'invariant à chaque début de passage.

**Conséquence utile pour II.E.2 :** la prochaine tête, s'il y en a une, n'a jamais une valeur inférieure à celle que l'on vient d'extraire.

### Q17
> [!INDICATION]
> Justifier d'abord qu'une valeur finie est accompagnée d'un chemin témoin. Pour la réciproque, suivre un chemin depuis sa source et examiner comment son accessibilité se propage.

#### Solution

**II.E.1)** Pour une source, $D[s]=0$ est justifiée par le chemin vide. Toute découverte ultérieure part d'un sommet déjà justifié et ajoute un arc au chemin correspondant. Par récurrence sur les découvertes, **chaque distance finie est la longueur d'un chemin réel**. Elle est donc supérieure ou égale à la longueur minimale $d_s$.

Réciproquement, considérons un chemin partant d'une source. Son premier sommet est marqué. Si un sommet du chemin est marqué, il est inséré puis extrait avant la fin du parcours. Lors de l'examen de l'arc suivant, la destination est marquée si elle ne l'était pas déjà. De proche en proche, l'extrémité du chemin reçoit une valeur finie. On a bien l'équivalence entre accessibilité et finitude de la valeur.

Enfin, le compteur part de $|S|$ et perd une unité exactement une fois par sommet marqué. **Sa valeur finale est le nombre de sommets non accessibles depuis $E$.** En particulier, si $E$ est vide, il vaut encore $|S|$.

### Q18
> [!INDICATION]
> Il reste à prouver l'autre inégalité. Pour majorer une valeur le long d'un chemin, commencer par comparer les valeurs aux extrémités d'un seul arc.

> [!INDICATION]
> Si la destination a déjà été découverte, distinguer le cas d'une source et celui d'une découverte par une extraction antérieure. Utiliser l'ordre des extractions de II.D.

#### Solution

**II.E.2)** Prenons un arc $s\xrightarrow{y}t$ avec $s$ accessible. Lorsque cet arc est examiné :

- si $t$ est encore inconnu, il reçoit la valeur $D[s]+1$ ;
- si $t$ est une source, sa valeur est déjà $0$ ;
- sinon, s'il était déjà connu, sa valeur lui a été donnée à partir d'un sommet $r$ retiré au plus tard lors de l'extraction actuelle. Les valeurs extraites ne décroissent pas, donc $D[r]\le D[s]$. La valeur attribuée à $t$ était $D[r]+1$.

Dans tous les cas, $D[t]\le D[s]+1$. Or, le long d'un plus court chemin issu de $E$, on part de la valeur $0$. L'application de cette inégalité à chaque arc montre que la valeur à l'arrivée est au plus la longueur de ce chemin. Avec II.E.1, cela donne :

$$\boxed{D[t]=d_t}$$

L'égalité vaut aussi pour un sommet inaccessible par la convention sur l'infini. Pour la reconstruction, on dispose de trois cas :

| Situation de $t$ | Valeur de $P[t]$ |
|---|---|
| Source | `rien` : aucun arc à remonter |
| Inaccessible | `vide` : aucun chemin |
| Accessible et non source | Un couple $(s,y)$ où $s\xrightarrow{y}t$ et $d_s=d_t-1$ |

Dans le dernier cas, il peut exister plusieurs prédécesseurs convenables. Celui retenu est celui de la découverte : **il termine un plus court chemin**, sans être nécessairement unique.

### Q19
> [!INDICATION]
> Mettre en commun les opérations effectuées lors d'une première découverte : elles servent à l'initialisation comme à l'examen des voisins.

> [!INDICATION]
> Dans `v.(s)`, relire l'ordre des composantes d'une entrée. Dans `p.(t)`, il faut mémoriser l'origine de l'arc de découverte, et non sa destination.

#### Solution

**II.F —** La capacité $n=|S|$ suffit, puisque chaque sommet est inséré au plus une fois. On réserve `-1` à la distance inconnue, `(-2, -1)` au prédécesseur d'un sommet inaccessible et `(-1, -1)` à la marque de racine. Ces couples sont distincts de tout véritable arc, les indices étant positifs ou nuls.

```ocaml
let accessibles v e =
  let n = vect_length v in
  let d = make_vect n (-1) in
  let p = make_vect n (-2, -1) in
  let f = {tab = make_vect n 0; deb = 0; fin = 0; vide = true} in
  let c = ref n in
  let decouvre t distance pred =
    if d.(t) = -1 then begin
      d.(t) <- distance;
      p.(t) <- pred;
      ajoute f t;
      c := !c - 1
    end
  in
  do_list (fun s -> decouvre s 0 (-1, -1)) e;
  while not f.vide do
    let s = retire f in
    do_list (fun (t, y) -> decouvre t (d.(s) + 1) (s, y)) v.(s)
  done;
  (!c, d, p) ;;
```

L'appel `decouvre t ...` ne change rien si `t` est déjà marqué. En particulier, deux arcs de même origine et de même destination mais de lettres différentes ne provoquent qu'une découverte. Le choix de la lettre retenue peut dépendre de l'ordre de la liste d'adjacence ; la distance calculée, elle, n'en dépend pas.

### Q20
> [!INDICATION]
> En partant du sommet d'arrivée, quelle lettre du mot rencontre-t-on en premier ? Choisir une manière de construire la liste qui rétablisse l'ordre de lecture.

#### Solution

**II.G —** On maintient un accumulateur `acc`. À l'entrée de `remonte t acc`, il décrit le trajet déjà reconstruit de `t` jusqu'à la destination initialement demandée. Si $r\xrightarrow{y}t$ est l'arc mémorisé, le trajet de `r` jusqu'à cette destination porte donc le mot `y :: acc`.

```ocaml
let chemin s p =
  let rec remonte t acc =
    let (r, y) = p.(t) in
    if r = -2 then failwith "Sommet inaccessible"
    else if r = -1 then acc
    else remonte r (y :: acc)
  in
  remonte s [] ;;
```

On s'arrête à la marque de racine, sans ajouter sa lettre fictive. Chaque arc réel fait baisser la distance d'une unité ; il y a exactement $d_s$ lettres dans le résultat lorsque $s$ est accessible. Pour une source, le résultat est bien `[]`.

**Vérification sur les données du sujet.** Dans $G_0$, avec l'unique source $0$, le sommet $5$ est découvert depuis $4$, lui-même découvert depuis $2$, découvert depuis $0$. Les trois arcs portent $b$ : le chemin restitué a pour étiquette $bbb$, de longueur trois. La reconstruction n'a besoin ni de relancer le parcours ni de consulter le graphe.

## Partie III — Réduction SAT

Une formule en forme normale conjonctive exige que **chaque** clause ait **au moins un** littéral vrai. La construction associe une ligne d'états à chaque clause. Pour comprendre la réduction, il faut distinguer le saut vers $f$ provoqué par un littéral vrai et la sortie imposée après la dernière colonne.

### Q21
> [!INDICATION]
> Représenter d'abord une seule ligne. Pour une occurrence de $x_j$, puis de $\neg x_j$, déterminer lequel des deux bits fait quitter cette ligne à la colonne $j$.

#### Solution

**III.A —** Il y a quatre variables, donc cinq colonnes ; il y a trois clauses, donc trois lignes. Avec le puits $f$, cela donne bien $16$ états. Voici une représentation complète par table. Chaque case contient le **couple des destinations sur $0$ et sur $1$, dans cet ordre**. Dans les quatre premières colonnes, $s$ abrège le successeur $q_{i,j+1}$ de la case considérée.

| État de la ligne | $j=1$ | $j=2$ | $j=3$ | $j=4$ | $j=5$ |
|---|---|---|---|---|---|
| $q_{1,j}$ | $(s,f)$ | $(f,s)$ | $(s,f)$ | $(s,s)$ | $(f,f)$ |
| $q_{2,j}$ | $(f,s)$ | $(s,s)$ | $(s,s)$ | $(f,s)$ | $(f,f)$ |
| $q_{3,j}$ | $(s,s)$ | $(s,f)$ | $(f,s)$ | $(s,f)$ | $(f,f)$ |

Il faut ajouter la ligne du puits : sur les deux bits, la destination depuis $f$ est $f$. Pour contrôler, la deuxième clause est $\neg x_1\lor\neg x_4$. C'est donc le bit $0$ qui mène au puits aux colonnes $1$ et $4$ de la deuxième ligne ; aux colonnes $2$ et $3$, aucun des deux bits n'exprime un littéral de cette clause.

### Q22
> [!INDICATION]
> Essayer d'abord une distribution constante. Pour vérifier le mot obtenu, examiner aussi les départs qui ne sont pas en première colonne.

#### Solution

**III.B —** Prenons **$(0,0,0,0)$**. La première clause est vraie grâce à $\neg x_2$, la deuxième grâce à $\neg x_1$ et la troisième grâce à $\neg x_3$. Vérifions le mot $0000$ :

- Partant de $q_{1,1}$, on avance une fois, puis le deuxième zéro conduit en $f$.
- Partant de $q_{2,1}$, le premier zéro conduit en $f$.
- Partant de $q_{3,1}$, les deux premiers zéros font avancer, puis le troisième conduit en $f$.

Une fois le puits atteint, les zéros restants n'en font pas sortir. Pour un départ en colonne $2$ ou plus loin, même le trajet qui reste le plus longtemps dans la ligne rejoint le puits en au plus quatre pas : il va jusqu'à la colonne $5$, puis en sort. Le départ en $f$ est déjà traité. **Tous les départs donnent donc $f$ : le mot est synchronisant.**

### Q23
> [!INDICATION]
> Compter le nombre maximal de transitions avant l'entrée dans $f$ en partant de la colonne $j$. Ne pas confondre « atteindre la dernière colonne » et « en sortir ».

#### Solution

**III.C —** Chaque lecture qui ne fait pas entrer dans $f$ avance d'exactement une colonne. Depuis $q_{i,j}$, il faut au plus $m+1-j$ lettres pour atteindre la dernière colonne ou être déjà entré dans $f$. Si on est dans la dernière colonne, **une lettre supplémentaire** est nécessaire et suffisante pour en sortir. Une borne au nombre de pas avant absorption est donc :

$$m+2-j.$$

Le maximum, obtenu pour un départ en première colonne, vaut $m+1$. **Tout mot de longueur $m+1$ est synchronisant**, sans hypothèse sur les clauses ni sur les bits.

Si l'on n'a que $m$ lettres, la borne suffit encore pour les colonnes d'indice au moins $2$. Les seuls départs à vérifier sont donc $q_{1,1},\ldots,q_{n,1}$. Comme $f$ lui-même est un départ possible, aucune autre cible commune n'est envisageable. Pour un mot $u$ de longueur $m$, le critère est :

$$\boxed{\forall i\in\{1,\ldots,n\},\quad q_{i,1}\cdot u=f}$$

### Q24
> [!INDICATION]
> En commençant en $q_{i,1}$, où se trouve-t-on juste avant de tester le bit $v_j$ si l'on n'a pas quitté la ligne ? Relier la réponse à un littéral vrai de la clause.

#### Solution

**III.D —** Fixons une clause $c_i$ et lisons la distribution dans l'ordre $v_1,\ldots,v_m$. Tant qu'aucun des bits lus n'a validé de littéral de cette clause, le trajet avance d'une colonne à chaque fois. Ainsi, juste avant la lecture de $v_j$, il se trouve en $q_{i,j}$ s'il n'a pas déjà atteint $f$.

La clause étant satisfaite, il existe un indice $j$ tel que $x_j$ apparaisse et que $v_j=1$, ou tel que $\neg x_j$ apparaisse et que $v_j=0$. Dans le premier cas, la transition sur $1$ conduit à $f$ ; dans le second, c'est celle sur $0$. Dans les deux cas, à la fin du mot on est en $f$.

L'argument vaut pour chacune des lignes, **avec les mêmes bits**. Le critère de III.C conclut que $v_1\ldots v_m$ est un mot synchronisant de longueur $m$.

> [!METHODE]
> Dans une réduction, identifier le témoin et pas seulement la réponse « oui ». Ici, la distribution satisfaisante fournit directement les lettres du mot ; l'indice de la colonne garantit qu'un bit joue le même rôle dans toutes les clauses.

### Q25
> [!INDICATION]
> Si le mot témoin est plus court que le nombre de variables, comment obtenir une suite d'exactement $m$ bits sans compromettre la synchronisation ?

> [!INDICATION]
> Depuis la première colonne, examiner lequel des deux mécanismes d'entrée dans le puits est compatible avec la longueur disponible.

#### Solution

**III.E —** Soit $u$ un mot synchronisant de longueur au plus $m$. Le puits étant fixe, il est la cible. Une fois tous les états en $f$, un suffixe quelconque les laisse en $f$. Posons par exemple :

$$w=u0^{m-|u|}.$$

Écrivons $w=v_1\ldots v_m$ et attribuons la valeur $v_j$ à $x_j$. Pour vérifier $c_i$, suivons le trajet depuis $q_{i,1}$. Il termine en $f$. Or la sortie automatique de $q_{i,m+1}$ serait au plus tôt **la $(m+1)$-ième transition** : elle n'a pas pu servir. Le trajet a donc rencontré, dans l'une des $m$ premières colonnes, une transition vers $f$ déterminée par un littéral. À la colonne $j$, ce saut signifie exactement que le bit $v_j$ rend ce littéral vrai. Chaque clause a donc son littéral vrai.

**La distribution $x_j=v_j$ satisfait $F$.** À longueur exactement $m$, on a ainsi identifié les mots synchronisants : ce sont précisément les distributions satisfaisantes écrites dans l'ordre des variables.

> [!PIEGE]
> L'existence sans limite de longueur ne renseigne pas sur la satisfiabilité : même une formule insatisfiable donne ici une machine synchronisable. C'est l'économie de la dernière lettre, par rapport à la longueur $m+1$, qui porte l'information logique.

## Partie IV — Existence

On cherche maintenant une décision sans borne de longueur. L'idée est de ne garder que les problèmes de fusion de deux états, puis de les résoudre tous par **un unique parcours**. Dans cette partie, $n$ désigne le nombre d'états de la machine d'origine.

### Q26
> [!INDICATION]
> Factoriser le plus long de deux préfixes successifs par le plus court. Comparer l'effectif d'un ensemble fini à celui de son image par une fonction.

#### Solution

**IV.A.1)** Deux préfixes du même mot sont emboîtés en tant que mots : on a $u_{i+1}=u_i v_i$ pour un suffixe convenable $v_i$. Les positions obtenues après le préfixe long sont donc les images des positions après le préfixe court :

$$Q\cdot u_{i+1}=(Q\cdot u_i)\cdot v_i.$$

Une fonction ne peut donner davantage de valeurs distinctes qu'elle n'a d'arguments. La suite des cardinaux est donc **décroissante au sens large**. Elle reste positive puisque $Q$ est non vide. Son dernier terme vaut $1$ car $u_r$ synchronise. Le premier terme vaut $n$ si le préfixe initial est vide, ce qui n'est pas exigé ici.

> [!PIEGE]
> Les *cardinaux* décroissent ; on n'a pas affirmé que les ensembles d'états successifs sont inclus les uns dans les autres. Une lettre peut aussi déplacer tous les états d'un ensemble sans en changer le cardinal.

### Q27
> [!INDICATION]
> Un des deux sens de l'équivalence revient à particulariser une propriété vraie pour tous les états. Pour l'autre, chercher une quantité entière à faire décroître.

> [!INDICATION]
> Après une première fusion, dans quel ensemble faut-il choisir le prochain couple pour que sa fusion réduise le nombre de positions encore possibles ?

#### Solution

**IV.A.2)** Si un mot synchronisant existe, on peut utiliser ce même mot pour chaque couple : les deux états aboutissent à la cible commune.

Pour la réciproque, l'hypothèse est plus faible en apparence : à chaque couple peut correspondre un mot différent. Construisons tout de même un mot global. Initialement, le préfixe utilisé est $\varepsilon$ et l'ensemble de ses images est $E=Q$. Supposons avoir construit un préfixe $v$ d'image $E$. Si $E$ n'est pas un singleton, on peut y choisir deux éléments distincts $a,b$. Par hypothèse, il existe un mot $w$ qui les fusionne. Les autres éléments de $E$ ont chacun une seule image par $w$, d'où :

$$|Q\cdot(vw)|\le |E|-1.$$

On prend alors $vw$ pour nouveau préfixe. Le cardinal, entier positif, peut ainsi diminuer au plus $n-1$ fois. À l'arrêt, le mot construit a une seule image sur $Q$ : **il est synchronisant.**

> [!PIEGE]
> On a borné le nombre de **mots de fusion concaténés**, pas le nombre de lettres du mot final. Il faut aussi fusionner deux positions *courantes* : une liste arbitraire des couples d'états de départ ne tient pas compte des déplacements déjà effectués.

### Q28
> [!INDICATION]
> Séparer les parties à un élément et celles à deux éléments. L'ordre d'écriture des deux éléments définit-il une nouvelle partie ?

#### Solution

**IV.B —** On compte d'abord $n$ singletons. Pour les doubletons, il y a $n(n-1)$ choix ordonnés de deux éléments distincts. Chaque partie a été comptée dans les deux ordres, d'où $n(n-1)/2$ doubletons. En ajoutant les deux contributions :

$$\boxed{\widetilde n=\frac{n(n+1)}2}$$

Ce nombre est quadratique en $n$, alors que la machine de toutes les parties en I.G possédait $2^n$ états. C'est ce changement de taille qui rend la suite utile algorithmiquement.

### Q29
> [!INDICATION]
> Faire le calcul dans le bon espace : décoder l'état avant d'utiliser `m.delta`. Quelles sont les seules listes autorisées en entrée du recodage ?

#### Solution

**IV.C —** Le nombre `s` n'est pas un état auquel on pourrait appliquer directement la transition de $M$ : c'est le code d'une partie. Après décodage, on envoie chaque élément par la lettre `x`. Sur un doubleton, il reste deux précautions : les images peuvent être égales et, même si elles sont différentes, elles peuvent apparaître dans l'ordre inverse.

```ocaml
let delta2 m s x =
  let n = m.n_etats in
  match nb_to_set n s with
  | [i] -> set_to_nb n [m.delta i x]
  | [i; j] ->
      let a = m.delta i x and b = m.delta j x in
      if a = b then set_to_nb n [a]
      else if a < b then set_to_nb n [a; b]
      else set_to_nb n [b; a]
  | _ -> failwith "Code d'etat invalide" ;;
```

Le dernier cas est exclu pour les entrées spécifiées. Les fonctions de conversion reçoivent bien `n`, nombre d'états **de $M$**. Puisqu'elles sont supposées à coût constant, `delta2` fait également son calcul en temps constant.

### Q30
> [!INDICATION]
> Écrire un arc du graphe direct sur le brouillon, le retourner sans changer son étiquette, puis décider à quel indice du vecteur doit être rangée l'entrée correspondante.

#### Solution

**IV.D —** Pour chaque code `s` et chaque lettre `x`, `delta2 m s x` donne un code `t`. Le graphe direct contient $s\xrightarrow{x}t$. Dans le graphe retourné, `t` est donc l'origine, `s` la destination, et `x` reste l'étiquette. Avec la convention de la partie II, on insère `(s, x)` dans `v.(t)`.

```ocaml
let retourne_machine m =
  let n = m.n_etats in
  let k = n * (n + 1) / 2 in
  let v = make_vect k [] in
  for s = 0 to k - 1 do
    for x = 0 to m.n_lettres - 1 do
      let t = delta2 m s x in
      v.(t) <- (s, x) :: v.(t)
    done
  done;
  v ;;
```

L'insertion en tête coûte un temps constant ; l'ordre des voisins n'est pas imposé. Il n'est pas nécessaire de matérialiser d'abord le graphe direct. La double boucle engendre exactement un arc pour chaque couple formé d'un état de $\widetilde M$ et d'une lettre.

### Q31
> [!INDICATION]
> Traduire « ce couple est fusionnable » par l'existence d'un chemin dans le graphe direct. Quel sera le point de départ de ce chemin quand on retourne tous les arcs ?

#### Solution

**IV.E —** Partir de $\{i,j\}$ dans $\widetilde M$ et arriver dans un singleton signifie que le mot lu a donné la même image à $i$ et à $j$. Le singleton cible n'est pas imposé et peut varier d'un couple à l'autre.

Dans le graphe retourné, le chemin se lit en sens inverse. La propriété devient donc : **le sommet codant la paire est accessible depuis au moins un des singletons**. En prenant tous les singletons comme sources de `accessibles`, on examine cette propriété pour toutes les paires en même temps. Les sources elles-mêmes sont accessibles à distance zéro. Il n'y a pas d'autres types de sommets.

Ainsi, le compteur des sommets inaccessibles vaut zéro exactement quand toutes les paires sont fusionnables. Par IV.A.2, c'est exactement le critère d'existence cherché.

> [!METHODE]
> Retourner un graphe transforme la question « quels sommets peuvent atteindre une cible ? » en un parcours *depuis* la cible. Ici il y a plusieurs cibles acceptables, d'où l'initialisation multisource. Les lettres d'un chemin seraient rencontrées dans l'ordre inverse, ce qui est sans conséquence pour le seul test d'accessibilité.

### Q32
> [!INDICATION]
> La bijection de codage est fournie, mais sa formule n'est pas précisée. Comment construire la liste des sources sans supposer de numérotation particulière des singletons ?

#### Solution

**IV.F —** On forme explicitement les codes des $n$ singletons. On transmet cette liste et le graphe retourné à la fonction de II.F. Des trois résultats, seul le compteur sert à la décision.

```ocaml
let existe_synchronisant m =
  let n = m.n_etats in
  let e = ref [] in
  for i = 0 to n - 1 do
    e := (set_to_nb n [i]) :: !e
  done;
  let (c, _, _) = accessibles (retourne_machine m) !e in
  c = 0 ;;
```

Les entiers de $0$ à $n-1$ ne sont pas nécessairement eux-mêmes les codes des singletons ; d'où l'appel à `set_to_nb`. L'ordre de ces sources dans `e` n'a pas d'importance.

Pour le coût, posons $p=|\Sigma|$. Le graphe comporte $\widetilde n$ sommets et $p\widetilde n$ arcs. Sa construction demande un temps constant par arc, et le parcours est linéaire en la somme des deux effectifs. Comme $p\ge 1$, le test complet prend **$O(pn^2)$ en temps**.

## Bilan

- **Choisir l'espace d'états adapté.** Pour reconnaître précisément les mots synchronisants, on suit toute l'image de $Q$. Pour décider seulement si l'un de ces mots existe, il suffit de tester la fusion de chaque paire, à condition de prouver que les fusions peuvent être enchaînées.
- **Prouver un parcours en largeur en deux temps.** Les prédécesseurs donnent d'abord des chemins réels, donc une borne sur la distance minimale. L'ordre des niveaux dans la file donne l'inégalité opposée et justifie la minimalité. Ce raisonnement reste valable avec plusieurs sources.
- **Vérifier les deux sens d'une réduction.** Une valuation satisfaisante fournit un mot. Dans l'autre sens, la borne de longueur est ce qui permet d'interpréter une entrée dans le puits comme la preuve d'un littéral vrai.
- **Ne pas confondre existence et longueur.** La partie IV donne une décision polynomiale sans chercher le plus court mot. Elle ne résout ni le problème en longueur bornée de la partie III, ni la conjecture de Černý citée en fin d'énoncé.
