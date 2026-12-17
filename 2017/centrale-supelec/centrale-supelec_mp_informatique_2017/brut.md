# Centrale-Supélec MP — Informatique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve d'option informatique de 4 heures, calculatrices autorisées, porte sur les **mots synchronisants** : un même mot doit envoyer tous les états d'une machine déterministe complète sur un seul état. La partie I étudie leur langage, la partie II programme un parcours en largeur, la partie III traite la synchronisation en longueur bornée et la partie IV décide l'existence d'un mot sans contrainte de longueur.

On note $E\cdot u$ l'image de l'ensemble d'états $E$ par la lecture de $u$. Les programmes emploient le Caml Light du sujet : `make_vect` crée un vecteur, `vect_length` donne sa longueur et `do_list g l` applique `g` successivement aux éléments de `l`.

## Partie I — Considérations générales

### Q1
#### Solution

**I.A —** Si $Q=\{q\}$, toute transition aboutit à $q$, et le mot vide laisse $q$ inchangé. **Tous les mots de $\Sigma^*$, y compris $\varepsilon$, sont synchronisants.**

### Q2
#### Solution

**I.B —** La lettre $a$ échange les états $1$ et $2$. Tout mot est de la forme $a^k$ : il agit comme l'identité si $k$ est pair, comme l'échange si $k$ est impair. Les deux images sont toujours distinctes. **Il n'existe pas de mot synchronisant pour $M_1$.**

### Q3
#### Solution

**I.C —** Le mot **$ada$** convient. Les images successives dans la figure 3 sont :

$$\{1,2,3,4\}\xrightarrow{a}\{2,3\}\xrightarrow{d}\{1,2\}\xrightarrow{a}\{2\}.$$

### Q4
#### Solution

**I.D —** On consomme la première lettre en mettant à jour l'état courant.

```ocaml
let rec delta_etoile m q u =
  match u with
  | [] -> q
  | x :: v -> delta_etoile m (m.delta q x) v ;;
```

### Q5
#### Solution

**I.E —** L'image commune, si elle existe, est nécessairement celle de l'état $0$.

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

### Q6
#### Solution

**I.F —** Si chaque lettre agissait injectivement sur $Q$, tout mot agirait injectivement, par composition. Or une application constante sur un ensemble d'au moins deux états n'est pas injective. **Une lettre au moins doit donc avoir la même image sur deux états distincts.**

### Q7
#### Solution

**I.G.1)** Après lecture de $u$ à partir de $P$, l'état de la machine des parties est $P\cdot u$. En effet, c'est $P$ pour le mot vide, et lire une lettre supplémentaire revient à prendre l'image de tous les éléments de la partie courante par cette lettre.

Ainsi, **il existe un mot synchronisant si et seulement si un singleton est accessible depuis l'état $Q$** dans $\widehat M$.

### Q8
#### Solution

**I.G.2)** On munit $\widehat M$ de l'état initial $Q$ et de l'ensemble d'états finaux $\{\{q\}:q\in Q\}$. D'après I.G.1, cet automate fini accepte exactement les mots synchronisants. **$L_S(M)$ est reconnaissable.**

### Q9
#### Solution

**I.G.3)** En prenant les images par la fonction `f0` du sujet, on obtient toute la table de la machine des parties :

| Partie | Image par $0$ | Image par $1$ |
|---|---|---|
| $\varnothing$ | $\varnothing$ | $\varnothing$ |
| $\{0\}$ | $\{1\}$ | $\{1\}$ |
| $\{1\}$ | $\{0\}$ | $\{2\}$ |
| $\{2\}$ | $\{0\}$ | $\{2\}$ |
| $\{0,1\}$ | $\{0,1\}$ | $\{1,2\}$ |
| $\{0,2\}$ | $\{0,1\}$ | $\{1,2\}$ |
| $\{1,2\}$ | $\{0\}$ | $\{2\}$ |
| $\{0,1,2\}$ | $\{0,1\}$ | $\{1,2\}$ |

Depuis l'ensemble entier, aucun préfixe composé uniquement de zéros n'est synchronisant. Le premier $1$, précédé ou non de zéros, conduit en $\{1,2\}$. La lettre suivante, quelle qu'elle soit, donne un singleton, et toute continuation conserve un singleton. Une expression régulière de $L_S(M_0)$ est donc, avec $+$ pour l'union :

$$\boxed{0^*1(0+1)(0+1)^*}$$

### Q10
#### Solution

**I.H —** On construit $M'$ en remplaçant, pour chaque lettre, la transition issue de $q_0$ par une boucle en $q_0$, sans rien changer ailleurs. Un trajet coïncide dans les deux machines jusqu'à sa première visite en $q_0$. Dans $M'$, il y reste ensuite.

Ainsi, tous les trajets de lecture de $u$ dans $M$ passent par $q_0$ si et seulement si $u$ envoie tous les états sur $q_0$ dans $M'$. Comme $q_0$ est fixe dans $M'$, c'est la seule cible possible d'un mot synchronisant. **Il suffit de tester l'existence d'un mot synchronisant pour $M'$.**

## Partie II — Algorithmes classiques

### Q11
#### Solution

**II.A.1)** À capacité positive, la file est pleine exactement lorsque les indices coïncident et que `vide` est faux. On écrit à l'indice `fin` avant de l'avancer.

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

### Q12
#### Solution

**II.A.2)** Après un retrait réussi, la file est vide si et seulement si le nouvel indice `deb` vaut `fin`.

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

### Q13
#### Solution

**II.A.3)** Chaque fonction réalise un nombre borné d'accès au vecteur et d'opérations sur les indices, sans déplacement des autres éléments. **Chacune est en $O(1)$.**

### Q14
#### Solution

**II.B —** Chaque sommet de $E$ est inséré une fois à l'initialisation. Tout autre sommet n'est inséré que si sa distance vaut encore $\infty$, et reçoit dès cette insertion une valeur finie qui ne sera plus modifiée. Il y a donc au plus $|S|$ insertions, puis au plus $|S|$ extractions. Le traitement des arcs sortants à chaque extraction est fini : **l'algorithme termine.**

### Q15
#### Solution

**II.C —** L'initialisation coûte $O(|S|)$, y compris le parcours de $E$. Chaque sommet est extrait au plus une fois, en temps constant. Sa liste d'adjacence n'est alors parcourue qu'une fois ; le nombre total d'arcs examinés est au plus $|A|$. La complexité temporelle est donc :

$$\boxed{O(|S|+|A|)}$$

### Q16
#### Solution

**II.D —** Au départ, toutes les distances en file valent zéro. Supposons la propriété vraie au début d'un passage et notons $k$ la distance de la tête. Après son extraction, les distances restantes sont en ordre croissant au sens large et appartiennent à $\{k,k+1\}$. Tous les nouveaux sommets sont ajoutés en queue avec la valeur $k+1$. L'ordre est donc conservé et l'écart entre les extrêmes reste au plus égal à un si la file est non vide. La propriété suit par récurrence.

### Q17
#### Solution

**II.E.1)** Toute valeur finie $D[s]$ est la longueur d'un chemin de $E$ à $s$ : on part d'un chemin vide à l'initialisation et l'on prolonge un chemin connu d'un arc à chaque découverte. Inversement, tout sommet découvert est finalement extrait ; chacun de ses successeurs est alors déjà découvert ou le devient. Par récurrence le long d'un chemin issu de $E$, son extrémité est découverte.

Ainsi, $D[s]$ est finie exactement pour les sommets accessibles, et $d_s\le D[s]$. Comme $c$ diminue une fois par découverte, **$c$ compte les sommets inaccessibles depuis $E$.**

### Q18
#### Solution

**II.E.2)** Par II.D, les distances des sommets extraits sont croissantes au sens large. Considérons un arc de $s$ à $t$ d'origine accessible. Lors de son examen, si $t$ est inconnu, il reçoit $D[s]+1$. S'il est déjà connu, sa valeur est nulle ou provient d'une extraction, au plus tard celle de $s$, de distance au plus $D[s]$. Dans tous les cas :

$$D[t]\le D[s]+1.$$

En appliquant l'inégalité le long d'un plus court chemin partant de $E$, on obtient $D[t]\le d_t$. L'inégalité réciproque est acquise en II.E.1. Pour les sommets inaccessibles, les deux valeurs sont infinies. Ainsi **$D[s]=d_s$ pour tout $s$.**

- Pour $s\in E$, $P[s]$ vaut `rien`.
- Pour $s$ inaccessible, $P[s]$ vaut `vide`.
- Sinon, $P[s]=(t,y)$ décrit le dernier arc $t\xrightarrow{y}s$ d'un plus court chemin issu de $E$, avec $D[t]=D[s]-1$.

### Q19
#### Solution

**II.F —** Une file de capacité $|S|$ suffit. Le test de première découverte prévient aussi une double insertion si un sommet est répété dans la liste initiale.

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

### Q20
#### Solution

**II.G —** On remonte les prédécesseurs en plaçant chaque lettre en tête du mot déjà reconstruit.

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

À chaque passage à un prédécesseur, la distance diminue d'une unité. Le mot rendu à la racine est donc dans l'ordre du trajet et de longueur $d_s$.

## Partie III — Réduction SAT

### Q21
#### Solution

**III.A —** La machine a $16$ états : $f$ et trois lignes de cinq états. La table indique les **lettres conduisant à $f$** depuis $q_{i,j}$. Toute autre lettre conduit à $q_{i,j+1}$ ; en colonne $5$, les deux lettres conduisent à $f$.

| Ligne | $j=1$ | $j=2$ | $j=3$ | $j=4$ | $j=5$ |
|---|---|---|---|---|---|
| $i=1$ | $\{1\}$ | $\{0\}$ | $\{1\}$ | $\varnothing$ | $\{0,1\}$ |
| $i=2$ | $\{0\}$ | $\varnothing$ | $\varnothing$ | $\{0\}$ | $\{0,1\}$ |
| $i=3$ | $\varnothing$ | $\{1\}$ | $\{0\}$ | $\{1\}$ | $\{0,1\}$ |

Les deux transitions issues de $f$ sont des boucles en $f$.

### Q22
#### Solution

**III.B —** La distribution **$(0,0,0,0)$** satisfait les trois clauses, respectivement par $\neg x_2$, $\neg x_1$ et $\neg x_3$. En lisant $0000$ depuis la première colonne, les lignes $1$, $2$ et $3$ atteignent $f$ respectivement au deuxième, au premier et au troisième bit. Depuis toute colonne d'indice au moins $2$, quatre lettres suffisent pour atteindre $f$, même par simple avancement jusqu'à la sortie de la ligne. Enfin, $f$ est fixe. **Le mot $0000$ est synchronisant.**

### Q23
#### Solution

**III.C —** Tant qu'on n'entre pas dans $f$, chaque transition avance d'une colonne ; de la colonne $m+1$, toute lettre mène à $f$. Depuis $q_{i,j}$, on atteint donc $f$ en au plus $m+2-j$ lettres. **Tout mot de longueur $m+1$ synchronise la machine en $f$.**

Après $m$ lettres, tous les départs en colonne $j\ge 2$ ont déjà rejoint $f$. Comme le départ en $f$ impose la cible, la condition nécessaire et suffisante, pour $|u|=m$, est :

$$\boxed{\forall i\in\{1,\ldots,n\},\quad q_{i,1}\cdot u=f}$$

### Q24
#### Solution

**III.D —** Soit $v_1\ldots v_m$ l'écriture d'une distribution satisfaisante. Pour chaque clause $c_i$, choisissons un littéral vrai d'indice $j$. Depuis $q_{i,1}$, ou bien on est entré dans $f$ avant le bit $v_j$, ou bien on se trouve juste avant ce bit en $q_{i,j}$. Dans ce dernier cas, la transition sur $v_j$ conduit à $f$ par définition, que le littéral vrai soit positif ou négatif. La condition de III.C est remplie : **le mot est synchronisant et de longueur $m$.**

### Q25
#### Solution

**III.E —** Un mot synchronisant $u$ de longueur au plus $m$ envoie tous les états en $f$. On le prolonge à droite par des zéros pour obtenir un mot de longueur $m$ :

$$v_1\ldots v_m=u0^{m-|u|}.$$

Ce mot synchronise encore en $f$. Depuis $q_{i,1}$, il est impossible d'utiliser en seulement $m$ lettres la sortie de $q_{i,m+1}$ : il faut déjà $m$ lettres pour atteindre cette colonne sans avoir quitté la ligne. L'entrée en $f$ s'est donc faite sur un bit $v_j$ rendant vrai un littéral de $c_i$. Cela vaut pour chaque clause. **La distribution $x_j=v_j$ satisfait $F$.**

## Partie IV — Existence

### Q26
#### Solution

**IV.A.1)** On peut écrire $u_{i+1}=u_i v_i$. Alors $Q\cdot u_{i+1}$ est l'image de $Q\cdot u_i$ par l'application associée au mot $v_i$. Son cardinal ne peut pas augmenter. **La suite des cardinaux est décroissante au sens large, à valeurs positives, et se termine par $1$.**

### Q27
#### Solution

**IV.A.2)** Un mot synchronisant fusionne en particulier tout couple d'états.

Réciproquement, supposons chaque couple fusionnable. Partons de $E=Q$, image par le mot vide. Tant que $E$ contient deux états distincts, choisissons-les et lisons un mot qui les fusionne. L'image de $E$ par ce mot a au plus $|E|-1$ éléments. Elle reste l'image de $Q$ par la concaténation des mots lus. Après au plus $|Q|-1$ telles étapes, l'image est un singleton. **La concaténation est donc synchronisante.**

### Q28
#### Solution

**IV.B —** Il y a $n$ singletons et $\binom n2$ parties à deux éléments. Ainsi :

$$\boxed{\widetilde n=\frac{n(n+1)}{2}}$$

### Q29
#### Solution

**IV.C —** On décode la partie, on prend les images, puis on recode une liste sans doublon, dans l'ordre croissant.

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

### Q30
#### Solution

**IV.D —** Pour chaque arc direct $s\xrightarrow{x}t$, on inscrit le couple `(s, x)` dans la liste d'indice `t`.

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

### Q31
#### Solution

**IV.E —** Une paire est fusionnable si et seulement si elle peut atteindre un singleton dans le graphe direct de $\widetilde M$. En retournant les chemins, cela équivaut à dire que la paire est accessible **depuis** l'ensemble des singletons dans le graphe retourné. Les singletons eux-mêmes y sont accessibles par le chemin vide. D'après IV.A.2, **$M$ admet un mot synchronisant si et seulement si le compteur $c$ du parcours vaut zéro.**

### Q32
#### Solution

**IV.F —**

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

Le graphe a $\widetilde n$ sommets et $\widetilde n|\Sigma|$ arcs. Avec les conversions à coût constant, la construction suivie du parcours coûte **$O(n^2|\Sigma|)$** en temps.

## Bilan

La machine des parties reconnaît le langage synchronisant ; pour le seul test d'existence, les singletons et les paires suffisent. Un parcours en largeur dans leur graphe retourné donne ainsi une décision polynomiale. La **contrainte de longueur** change le problème : dans la construction de la partie III, un mot synchronisant d'au plus $m$ lettres existe exactement lorsque la formule est satisfiable, alors que $m+1$ lettres suffisent toujours.
