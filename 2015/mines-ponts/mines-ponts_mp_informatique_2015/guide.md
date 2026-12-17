# Mines-Ponts MP — Informatique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure **3 heures pour 32 questions**, avec calculatrice autorisée. Le problème « Automates d’arbre » part de fonctions sur les listes pour aboutir à une question de pouvoir d’expression : que peut-on décider sur un arbre si chaque sous-arbre n’est représenté que par un état pris dans un ensemble fini ?

- **Q1–Q9 : représenter les objets.** Les listes servent d’ensembles ; les arbres se traitent par récursion sur leurs deux fils. Deux questions de dénombrement distinguent une condition locale, la complétude, d’une condition globale, l’impartialité.
- **Q10–Q16 : descendre dans l’arbre.** L’état du parent et son étiquette imposent les états des deux fils. Sur les arbres-chaînes, on retrouve les automates de mots, à condition de tenir compte des fils absents.
- **Q17–Q25 : remonter l’arbre.** On calcule tous les états possibles d’un parent. Une fois cette opération écrite en Caml, elle donne aussi bien l’évaluateur que la transition de l’automate déterminisé.
- **Q26–Q32 : construire des automates et en montrer la limite.** Les trois opérations ensemblistes se traduisent par trois constructions différentes. La dernière preuve demande au contraire de produire deux arbres qu’un automate confondrait.

**Gestion du temps possible :** 30 minutes sur Q1–Q9, 40 sur Q10–Q16, 55 sur Q17–Q25, 45 sur Q26–Q32, puis 10 minutes de relecture. Les fonctions courtes de Q5–Q6, Q12–Q13 et Q19–Q20 ne dépendent pas des preuves de non-reconnaissance. Si la construction de la grande table en Q25 bloque, le résultat théorique de Q23 suffit pour poursuivre.

Les programmes sont en Caml avec les types de l’énoncé : `vect_length` donne la longueur d’un vecteur et `make_vect n x` crée un vecteur de longueur `n` initialisé avec `x`. Les listes représentant des ensembles énumèrent leurs éléments sans doublon. On note $N_i(g,d)$ le nœud d’étiquette $\alpha_i$ muni des sous-arbres $g$ et $d$, et $f_i=N_i(\varepsilon,\varepsilon)$ la feuille de même étiquette.

## Partie I — Fonctions utilitaires

Pour une liste, le filtrage distingue le cas vide du cas « tête et reste ». Pour la complexité, il faut compter les cellules effectivement parcourues, y compris celles d’une éventuelle liste extérieure. On suppose ici les éléments comparables par `=` à coût constant ; sinon, les bornes sur le nombre de comparaisons restent valables.

### Q1
> [!INDICATION]
> Quel test sur la tête permet de s’arrêter avant la fin de la liste ?

#### Solution

La liste vide ne contient pas `x`. Pour une liste non vide, si la tête est distincte de `x`, la réponse est celle de la queue.

```ocaml
let rec contient li x =
  match li with
  | [] -> false
  | y :: ys -> if x = y then true else contient ys x;;
```

Sur une liste de longueur $n$ dont `x` est absent, la fonction compare `x` à chacun des $n$ éléments. **Le pire cas est linéaire**, de coût $O(1+n)$ en incluant le test de fin de liste.

### Q2
> [!INDICATION]
> Garder l’une des deux listes comme base du résultat. Quelles têtes de l’autre faut-il ajouter ?

> [!INDICATION]
> Exploiter le fait que chaque liste est déjà sans doublon : contre quelle liste suffit-il de tester chaque tête ?

#### Solution

Conservons `l2`. Si `x` appartient à `l1` mais pas à `l2`, on peut l’ajouter : il ne réapparaîtra pas dans la queue de `l1`. Les deux cas de liste vide évitent tout parcours inutile.

```ocaml
let rec union l1 l2 =
  match (l1, l2) with
  | ([], _) -> l2
  | (_, []) -> l1
  | (x :: xs, _) ->
      if contient l2 x then union xs l2
      else x :: union xs l2;;
```

Pour des longueurs positives $n$ et $p$, il y a au plus $n$ recherches dans une liste de longueur $p$. Des listes disjointes imposent toutes ces comparaisons. **Temps : $O(1+np)$**, cas vides compris.

> [!METHODE]
> Le choix de la liste dans laquelle on cherche compte pour la complexité : ici `l2` garde la même longueur d’un appel à l’autre.

### Q3
> [!INDICATION]
> Supposer déjà calculée l’union des listes situées après la première.

> [!INDICATION]
> Pour le coût, majorer la taille de cette union par la somme des longueurs du suffixe. Quelle partie de l’entrée cette somme ne mesure-t-elle pas ?

#### Solution

L’union d’une famille vide est vide. Dans le cas non vide, un appel à `union` réunit la première liste au résultat du suffixe.

```ocaml
let rec fusion = function
  | [] -> []
  | l :: suite -> union l (fusion suite);;
```

Posons $n_i=|l_i|$. Pour traiter $l_i$, le deuxième argument de `union` a pour longueur au plus $\sum_{j>i}n_j$. Le nombre total de comparaisons est donc au plus

$$
\sum_{i<j} n_i n_j \le \frac{L^2}{2}.
$$

Le parcours de la liste extérieure et les appels d’union ajoutent $O(1+k)$ opérations hors de ces comparaisons. **Borne générale : $O(1+k+L^2)$.** Si les listes sont non vides, on a $k\le L$, d’où la borne quadratique en $L$. Une famille de singletons tous distincts donne effectivement un nombre quadratique de comparaisons.

> [!PIEGE]
> L’énoncé n’interdit pas les listes intérieures vides. On peut en intercaler autant qu’on veut sans modifier $L$ ; leur parcours interdit alors de borner tout le temps de calcul par une fonction de $L$ seul.

### Q4
> [!INDICATION]
> Fixer un élément de la première liste. Comment produire tous les couples qui ont cet élément pour première composante, sans recopier les couples déjà construits ?

#### Solution

`ligne x ys acc` ajoute à l’accumulateur tous les couples dont la première composante est `x` et la seconde appartient à `ys`. La boucle récursive `lignes` répète cette opération pour chaque première composante. L’ordre inversé des ajouts est sans importance.

```ocaml
let produit l1 l2 =
  let rec ligne x ys acc =
    match ys with
    | [] -> acc
    | y :: r -> ligne x r ((x, y) :: acc)
  in
  let rec lignes xs acc =
    match xs with
    | [] -> acc
    | x :: r -> lignes r (ligne x l2 acc)
  in
  match l2 with
  | [] -> []
  | _ -> lignes l1 [];;
```

Lorsque les deux listes sont non vides, on construit un couple à coût constant pour chacun des $np$ choix. Si `l2` est vide, on ne parcourt pas `l1`. **Le temps est $O(1+np)$**, ce qui correspond aussi à la taille du résultat pour des listes non vides.

## Partie II — Arbres binaires étiquetés

Un arbre a deux formes, `Vide` et `Noeud u`. Dans la seconde, `u` est un enregistrement dont les champs `gauche` et `droit` sont eux-mêmes des arbres. Cette distinction entre l’enregistrement et le constructeur intervient dès Q5.

### Q5
> [!INDICATION]
> Regarder ce que le constructeur `Noeud` reçoit dans la définition de `t0` : quelles données faut-il rassembler ?

#### Solution

On remplit les trois champs avec les arguments, puis on applique le constructeur. Les deux sous-arbres existent déjà : il n’y a aucune raison de les parcourir.

```ocaml
let arbre x ag ad =
  Noeud { etiquette = x; gauche = ag; droit = ad };;
```

### Q6
> [!INDICATION]
> Décomposer les nœuds d’un arbre non vide en trois ensembles disjoints.

#### Solution

Le vide ne contient aucun nœud. Dans l’autre cas, on compte une fois la racine, puis les nœuds du sous-arbre gauche et ceux du sous-arbre droit.

```ocaml
let rec taille_arbre = function
  | Vide -> 0
  | Noeud u -> 1 + taille_arbre u.gauche + taille_arbre u.droit;;
```

> [!METHODE]
> C’est le schéma d’une récursion structurelle. On retrouvera la même décomposition en Q21 ; seule changera l’opération qui combine les deux résultats.

## Partie III — Langages d’arbres

Pour tester une définition, séparer **la forme** de l’arbre et **ses étiquettes**. Seul $L_0$ dépend des étiquettes ; les trois autres langages concernent les places de fils occupées.

### Q7
> [!INDICATION]
> Essayer d’abord des arbres à deux nœuds, puis une racine portant deux feuilles lorsque deux nœuds ne suffisent pas.

#### Solution

Notons $G_i$ la racine portant seulement une feuille à gauche, $D_i$ la racine portant seulement une feuille à droite, et $B_i$ la racine portant une feuille de chaque côté. On donne à tous leurs nœuds l’étiquette $\alpha_i$.

| Langage | Exemple dans le langage | Exemple hors du langage |
|---|---|---|
| $L_0$ | $G_0$ | $G_1$ |
| $L_{\mathrm{complet}}$ | $B_1$ | $G_1$ |
| $L_{\text{chaîne}}$ | $G_1$ | $D_1$ |
| $L_{\mathrm{impartial}}$ | $B_1$ | $D_1$ |

Ces exemples ont tous deux ou trois nœuds, comme demandé.

### Q8
> [!INDICATION]
> Compter les fils apportés par chaque parent complet, puis chercher si des déséquilibres locaux peuvent se compenser.

#### Solution

Un nœud d’un arbre complet contribue $(0,0)$ ou $(1,1)$ au couple des nombres de fils gauches et droits. En ajoutant toutes les contributions, les deux totaux sont égaux. Le vide donne également deux totaux nuls. **Tout arbre complet est impartial.**

Pour réfuter la réciproque, il faut une égalité globale sans égalité locale. Prenons un chemin de trois nœuds dont la première arête va vers la gauche et la seconde vers la droite. On compte un fils gauche et un fils droit ; pourtant la racine n’a qu’un fils. **L’inclusion est stricte.**

> [!PIEGE]
> « Complet » ne signifie pas ici que toutes les feuilles sont à la même profondeur. Seule compte la présence simultanée, ou l’absence simultanée, des deux fils de chaque nœud.

### Q9
> [!INDICATION]
> En comptant tous les fils d’un arbre non vide, quel nœud ne compte-t-on pas ?

#### Solution

Chaque nœud autre que la racine a exactement un parent et occupe exactement une place, gauche ou droite. Ainsi le nombre de nœuds est un de plus que le nombre total de fils. Si $h$ désigne le nombre de fils gauches, l’impartialité donne aussi $h$ fils droits :

$$
\boxed{|S|=1+2h}
$$

Le nombre de nœuds est donc **impair**. L’hypothèse « non vide » est nécessaire : le vide est impartial par convention.

## Partie IV — Automates d’arbres descendants déterministes

Dans ce modèle, un état reçu par un nœud non vide ne donne pas encore un verdict : il sert à choisir la transition. C’est **au moment où l’on rencontre un sous-arbre vide** que l’appartenance de l’état reçu à $F$ est testée.

### Q10
> [!INDICATION]
> Distinguer deux obligations : « la suite doit encore être une chaîne » et « il ne doit pas y avoir de nœud ici ».

> [!INDICATION]
> La transition doit être définie même si un nœud apparaît à un emplacement où il est interdit.

#### Solution

Utilisons les états $c$ (« chaîne attendue »), $v$ (« vide exigé ») et $p$ (« échec »). L’initial est $c$. Les états finals sont $c$ et $v$ : l’arbre vide satisfait chacune des deux premières obligations. Pour toute étiquette $\alpha$, on prend :

| État | États envoyés à gauche et à droite |
|---|---|
| $c$ | $(c,v)$ |
| $v$ | $(p,p)$ |
| $p$ | $(p,p)$ |

Depuis $p$, toute descente finit sur une place vide avec un état non final. Un nœud présent depuis $v$ échoue donc, tandis qu’un vide y réussit. Depuis $c$, la partie gauche peut continuer et la partie droite doit être vide. **Cet automate reconnaît exactement les chaînes, vide compris.**

### Q11
> [!INDICATION]
> Fixer l’étiquette de la racine. La transition à la racine peut-elle dépendre du côté où se trouve le $\alpha_0$ ?

> [!INDICATION]
> Construire deux arbres acceptés, l’un sans fils gauche et l’autre sans fils droit, et examiner ce que ces absences imposent aux états.

#### Solution

Supposons $L_0$ reconnu et fixons la transition $\delta(q_0,\alpha_1)=(g,d)$. L’arbre $N_1(f_0,\varepsilon)$ appartient à $L_0$. Pour qu’il soit accepté, son sous-arbre droit vide doit réussir le test depuis $d$, donc $d\in F$.

Échangeons maintenant les côtés : $N_1(\varepsilon,f_0)$ doit aussi être accepté. La transition à la racine n’a pas changé, et cette fois on en tire $g\in F$. Sur la feuille $f_1$, ces deux mêmes états sont envoyés sur deux vides. Les deux tests réussissent alors qu’aucun $\alpha_0$ n’est présent. **L’automate supposé n’existe pas.**

> [!METHODE]
> Pour mettre en défaut le déterminisme descendant, garder le même état et la même étiquette à la racine. Deux exemples acceptés imposent alors des contraintes sur *une même* paire d’états fils.

### Q12
> [!INDICATION]
> Traduire la définition en distinguant l’état reçu sur `Vide` des deux états transmis depuis `Noeud u`.

#### Solution

Le paramètre `q` est l’état de départ sur le sous-arbre courant. Sur le vide, on consulte directement le vecteur des finals. Sinon, il faut que les deux appels prescrits par la transition réussissent.

```ocaml
let rec applique_desc add q t =
  match t with
  | Vide -> add.finals_desc.(q)
  | Noeud u ->
      let (g, d) = add.transitions_desc.(q).(u.etiquette) in
      if applique_desc add g u.gauche
      then applique_desc add d u.droit
      else false;;
```

Le `if` calcule une conjonction avec arrêt anticipé : un échec à gauche suffit pour refuser, quel que soit le résultat à droite.

### Q13
> [!INDICATION]
> Quel entier représente l’état initial de l’automate donné, par opposition à l’état de départ arbitraire de Q12 ?

#### Solution

Les états sont numérotés à partir de zéro et l’état initial est $q_0$. On démarre donc le calcul précédent avec le code `0`.

```ocaml
let evalue_desc add t = applique_desc add 0 t;;
```

## Partie V — Automates descendants et langages rationnels de mots

Une chaîne se lit de la racine vers le bas, comme un mot de sa première à sa dernière lettre. Mais elle présente **une place droite vide à chaque lettre**, en plus de la place gauche vide qui marque la fin du mot. Les deux constructions suivantes doivent traiter ces tests.

### Q14
> [!INDICATION]
> Avant d’étudier une chaîne, déterminer quels arbres sont acceptés lorsqu’on démarre dans chacun des deux nouveaux états.

> [!INDICATION]
> Sur la branche gauche, comparer l’état reçu après un préfixe à l’état de l’automate de mots après ce même préfixe.

#### Solution

Notons $v$ le nouvel état final et $p$ le nouvel état non final. Ces deux états envoient $(p,p)$ sur toute lettre.

- **Depuis $p$**, le vide est refusé. Un arbre non vide est lui aussi refusé : le long d’une branche on ne transmet que $p$, jusqu’à une place vide où le test échoue.
- **Depuis $v$**, le vide est accepté, mais tout arbre non vide est refusé, puisque ses sous-arbres sont testés depuis $p$.

Partant de $q_0$, tant qu’on descend à gauche, on reste dans $Q$. Chaque état envoyé à droite est $v$ : l’acceptation impose donc l’absence de tout fils droit sur ce parcours. Tout arbre reconnu est ainsi une chaîne.

Sur la chaîne de $x=x_1\ldots x_\ell$, les tests à droite réussissent tous. Par la définition de la transition à gauche, après $i$ lettres on a exactement l’état de l’automate de mots après $x_1\ldots x_i$. Le test sur le dernier vide à gauche porte donc sur l’état atteint après le mot entier. Cet état étant dans $Q$, il est final dans le nouvel automate exactement s’il appartenait à $F$. Enfin, le vide est accepté dans les deux modèles exactement si $q_0\in F$. **Le langage d’arbres obtenu est $\text{chaîne}(L)$.**

### Q15
> [!INDICATION]
> Tenter la simulation inverse : que doit contrôler l’automate de mots à chaque lettre, en plus du choix du prochain état sur la gauche ?

> [!INDICATION]
> Si un test portant sur un sous-arbre déjà rencontré échoue, la lecture d’un suffixe peut-elle le réparer ?

#### Solution

Soit $(Q,q_0,F,\delta)$ l’automate d’arbres. Construisons un automate de mots de même état initial et de mêmes finals, en ajoutant un état non final $\bot$ à $Q$. Pour $q\in Q$, écrivons $\delta(q,\alpha)=(g,d)$. La transition de mots est

$$
\tau(q,\alpha)=
\begin{cases}
g & \text{si } d\in F,\\
\bot & \text{si } d\notin F.
\end{cases}
$$

Depuis $\bot$, on reste en $\bot$ sur toute lettre. Tant que le puits n’est pas atteint, chaque test du vide à droite a réussi et l’état courant est celui transmis à gauche par l’automate d’arbres. Si le puits est atteint, la chaîne ne peut plus être acceptée. À la fin du mot, le test d’appartenance à $F$ traite le vide restant ; il traite aussi le mot vide si aucune transition n’a été effectuée.

Ainsi un mot est accepté si et seulement si sa chaîne l’est. Or les étiquettes d’une chaîne restituent son mot dans l’ordre : l’hypothèse sur le langage d’arbres dit donc que **ce langage de mots est $L$**. L’automate construit étant fini, **$L$ est rationnel**.

> [!PIEGE]
> Garder systématiquement la première composante de $\delta$ oublierait les refus dus à la seconde composante. Le fait qu’un fils soit absent ne dispense pas de le tester.

### Q16
> [!INDICATION]
> Compter les états visités avant la première lettre $\alpha_1$, en incluant l’état initial.

> [!INDICATION]
> Si un même état apparaît deux fois, reprendre à la première occurrence le suffixe lu depuis la seconde.

#### Solution

Le mot $\alpha_0^k\alpha_1^k$ doit être accepté. Notons $s_i$ l’état après les $i$ premières lettres $\alpha_0$. Pour $i$ de $0$ à $k$, il y a $k+1$ positions et seulement $k$ états. Il existe donc $i<j$ tels que $s_i=s_j$.

Dans le calcul initial, le suffixe $\alpha_0^{k-j}\alpha_1^k$ conduit de $s_j$ à un état final. Par déterminisme, il mène au même état final depuis $s_i$. Le mot obtenu en lisant d’abord $i$ lettres $\alpha_0$ puis ce suffixe est donc accepté. Pourtant il contient $k-(j-i)$ lettres $\alpha_0$ contre $k$ lettres $\alpha_1$.

Cette contradiction établit la **non-rationalité de $L_{\mathrm{égal}}$**. Si son langage de chaînes était reconnu par un automate descendant déterministe, Q15 donnerait un automate de mots pour $L_{\mathrm{égal}}$. **Une telle reconnaissance descendante est donc impossible.**

## Partie VI — Automates d’arbres ascendants

Le sens du calcul s’inverse. Un sous-arbre vide fournit un choix parmi les états **initiaux** ; un nœud combine les résultats gauche et droit ; l’acceptation se décide à la racine avec les états **finals**. Si plusieurs calculs sont possibles, il suffit que l’un d’eux accepte.

### Q17
> [!INDICATION]
> Lire séparément les deux colonnes de la table. Quelle propriété du sous-arbre l’état $q_1$ pourrait-il mémoriser ?

#### Solution

Montrons par induction structurelle que **$q_1$ est calculé exactement sur les sous-arbres contenant un $\alpha_0$**. L’état du vide est $q_0$, ce qui initialise la propriété. Pour un nœud :

- si son étiquette est $\alpha_0$, la colonne correspondante donne $q_1$ dans les quatre lignes ;
- si son étiquette est $\alpha_1$, on obtient $q_0$ uniquement sur la ligne $(q_0,q_0)$. Par hypothèse d’induction, cela signifie qu’aucun des deux sous-arbres ne contient de $\alpha_0$.

L’induction s’applique à l’arbre entier. Comme seul $q_1$ est final, **$L(A^\uparrow_0)=L_0$**. Sur $t_0$, par exemple, les feuilles étiquetées $\alpha_1$ donnent $q_0$ ; le nœud étiqueté $\alpha_0$ donne $q_1$, puis la racine donne $q_1$.

### Q18
> [!INDICATION]
> Écrire une transition descendante comme une relation entre le parent, l’étiquette et les deux fils. Que devient la même relation si les états des fils sont connus ?

> [!INDICATION]
> Vérifier séparément les contraintes à la racine et sur les fils absents.

#### Solution

La contrainte locale imposée par l’automate descendant ne dépend pas du sens dans lequel on la lit. Pour chaque couple $(g,d)$ et chaque étiquette $\alpha$, définissons

$$
\Delta(g,d,\alpha)=\{q\in Q:\delta(q,\alpha)=(g,d)\}.
$$

Plusieurs parents peuvent convenir : c’est bien une transition ascendante, pas nécessairement déterministe. Pour qu’à la racine on retrouve $q_0$, le seul final ascendant est $q_0$. Pour qu’un fils absent puisse prendre exactement les états autorisés à la fin d’une descente, on choisit pour ensemble d’initiaux ascendants $I=F$, où $F$ désigne les finals descendants.

Sur un arbre non vide, une affectation des états vérifie alors la définition descendante si et seulement si elle vérifie la définition ascendante avec les mêmes valeurs pour les places vides. Sur l’arbre vide, le test ascendant demande si $F$ rencontre $\{q_0\}$, ce qui revient à $q_0\in F$. Il y a donc **égalité des langages**, et le langage descendant est rationnel.

> [!METHODE]
> Pour inverser le sens d’un calcul, conserver d’abord sa relation locale, puis replacer les conditions aux deux extrémités. Q11 et Q17 montrent que l’inclusion obtenue ici ne peut pas être renversée en général.

### Q19
> [!INDICATION]
> Chercher un champ qui possède une case pour chaque état, même non initial et non final.

#### Solution

`finals_asc` n’est pas la liste des seuls finals : c’est leur vecteur caractéristique, de longueur égale au nombre total d’états.

```ocaml
let nombre_etats_asc aa = vect_length aa.finals_asc;;
```

### Q20
> [!INDICATION]
> Suivre les trois indices du tableau de transitions : lequel correspond au symbole ?

#### Solution

Les deux premiers indices fixent les états gauche et droit. Ce qui reste est un vecteur indexé par les symboles. Comme l’ensemble des états n’est jamais vide, le couple d’indices $(0,0)$ est utilisable.

```ocaml
let nombre_symboles_asc aa =
  vect_length (aa.transitions_asc.(0).(0));;
```

### Q21
> [!INDICATION]
> Ne pas prendre de décision d’acceptation dans les appels récursifs : quel résultat intermédiaire le parent doit-il connaître ?

> [!INDICATION]
> Une fois connues les deux listes d’états possibles, distinguer les choix d’un couple de fils des choix d’un état parent pour ce couple.

#### Solution

Notons $E(t)$ l’ensemble cherché. Sur le vide, c’est $I$. Sur un nœud, tout choix d’état possible à gauche se combine avec tout choix possible à droite, car les deux calculs portent sur des sous-arbres disjoints. Pour chaque couple, la table fournit une liste de parents. Il faut réunir toutes ces listes, et non choisir leur premier élément.

```ocaml
let rec image f = function
  | [] -> []
  | x :: xs -> f x :: image f xs;;

let monte aa g d k =
  let transition (i, j) = aa.transitions_asc.(i).(j).(k) in
  fusion (image transition (produit g d));;

let rec applique_asc aa = function
  | Vide -> aa.initiaux_asc
  | Noeud u ->
      let g = applique_asc aa u.gauche in
      let d = applique_asc aa u.droit in
      monte aa g d u.etiquette;;
```

`produit` construit les couples de fils ; `image` transforme chaque couple en sa liste de parents ; `fusion` supprime notamment les répétitions lorsqu’un même parent s’obtient de plusieurs façons. Si aucun couple n’est possible, la fusion de la famille vide donne bien la liste vide.

> [!METHODE]
> Isoler `monte` évite d’attacher le calcul local à un arbre particulier. La même fonction pourra remplir une case de la table déterministe en Q25.

### Q22
> [!INDICATION]
> À la racine, faut-il que tous les états possibles soient finals, ou qu’un calcul acceptant existe ?

#### Solution

L’acceptation signifie que $E(t)$ rencontre $F$. On parcourt donc le résultat de Q21 jusqu’à un état dont la case dans `finals_asc` vaut `true`.

```ocaml
let rec existe pred = function
  | [] -> false
  | x :: xs -> if pred x then true else existe pred xs;;

let evalue_asc aa t =
  existe (fun q -> aa.finals_asc.(q)) (applique_asc aa t);;
```

Lorsque `t` vaut `Vide`, `applique_asc` renvoie les initiaux : le même programme teste alors $I\cap F\ne\varnothing$, comme l’exige la définition.

### Q23
> [!INDICATION]
> Dans Q21, le résultat du calcul sur un sous-arbre est unique, même si les calculs de l’automate d’origine ne le sont pas. Quel ensemble fini contient tous ces résultats ?

> [!INDICATION]
> Distinguer un état du nouvel automate et un ensemble d’états de ce nouvel automate, notamment pour écrire les initiaux.

#### Solution

Soit $A=(Q,I,F,\Delta)$ un automate ascendant. On veut que le nouvel automate calcule **un seul état**, et que cet état soit précisément $E(t)$. On prend donc comme ensemble d’états $\mathcal P(Q)$, fini puisque $Q$ est fini.

- Le vide représente tous les anciens choix initiaux. Le nouvel **état initial** est la partie $I$ ; le nouvel **ensemble des initiaux** est $\{I\}$.
- Une partie $P$ est finale si et seulement si $P\cap F\ne\varnothing$.
- Sur deux parties $P,R$ et une lettre $\alpha$, on calcule la partie
  $$
  U(P,R,\alpha)=\bigcup_{(g,d)\in P\times R}\Delta(g,d,\alpha).
  $$
  La transition du nouvel automate renvoie **le singleton $\{U(P,R,\alpha)\}$**.

Il y a toujours exactement un état initial et une seule sortie par transition. Par induction structurelle, l’état du nouvel automate est bien $E(t)$ : c’est vrai sur le vide par initialisation, et la formule de $U$ reproduit le calcul de Q21 sur un nœud. Le choix des finals réalise alors le test de Q22. On a construit un automate déterministe reconnaissant le même langage. Réciproquement, tout automate ascendant déterministe est un automate ascendant : **l’équivalence est démontrée**.

> [!PIEGE]
> La partie vide est un véritable état. Si aucune transition de l’ancien automate n’aboutit, le nouvel automate doit produire $\{\varnothing\}$, pas une transition sans sortie. C’est essentiel pour pouvoir ensuite complémenter le langage.

### Q24
> [!INDICATION]
> La présence d’un indice est une information à deux valeurs. Comment la lire dans une écriture binaire, puis passer à l’indice suivant ?

#### Solution

Plaçons au rang $i$ un bit valant 1 si et seulement si $i$ appartient à la partie. Son identifiant est donc $\sum_{i\in P}2^i$. Les indices étant sans doublon, additionner les puissances ne provoque aucune retenue. Au décodage, le reste modulo 2 lit le bit courant et le quotient par 2 le retire.

```ocaml
let rec identifiant_partie = function
  | [] -> 0
  | i :: r -> (1 lsl i) + identifiant_partie r;;

let partie_identifiant s =
  let rec lire i v =
    if v = 0 then []
    else if v mod 2 = 1 then i :: lire (i + 1) (v / 2)
    else lire (i + 1) (v / 2)
  in lire 0 s;;
```

L’unicité du développement binaire fait correspondre les parties des $n$ indices aux entiers de $0$ à $2^n-1$. Le code `0` représente la partie vide. La taille des entiers machine est supposée suffisante.

> [!PIEGE]
> Les fonctions sont réciproques **sur les parties**, pas sur toutes leurs écritures en liste. Par exemple, `[3; 0]` se code par `9` et se décode en `[0; 3]` : c’est le même ensemble.

### Q25
> [!INDICATION]
> Séparer les trois champs à construire. Pour chacun, partir de sa définition de Q23 avant de remplacer les parties par leurs identifiants.

> [!INDICATION]
> Pour remplir une case de transition, repérer le moment où il faut décoder les deux indices et celui où il faut recoder le résultat.

#### Solution

Si l’ancien automate a $n$ états, le nouveau en a $h=2^n$. On prépare le vecteur `parties` pour traduire chaque indice en liste. `tabule n f` construit un vecteur dont la case `i` contient `f i` ; `table3` applique ce principe aux trois dimensions. Toutes les dimensions employées sont strictement positives.

```ocaml
let tabule n f =
  let v = make_vect n (f 0) in
  for i = 1 to n - 1 do v.(i) <- f i done;
  v;;

let table3 n m f =
  tabule n (fun g ->
    tabule n (fun d ->
      tabule m (fun k -> f g d k)));;

let determinise_asc aa =
  let n = nombre_etats_asc aa in
  let m = nombre_symboles_asc aa in
  let h = 1 lsl n in
  let parties = tabule h partie_identifiant in
  let est_final s =
    existe (fun q -> aa.finals_asc.(q)) parties.(s) in
  let tr g d k =
    [identifiant_partie (monte aa parties.(g) parties.(d) k)] in
  { initiaux_asc = [identifiant_partie aa.initiaux_asc];
    finals_asc = tabule h est_final;
    transitions_asc = table3 h m tr };;
```

La liste initiale contient **un** identifiant, celui de l’ensemble des anciens initiaux. Pour une transition, `monte` donne la partie des parents possibles ; on l’encode, puis on place son code dans une liste à un élément. Ainsi une absence d’ancien parent produit `[0]`, et non `[]`.

> [!METHODE]
> Contrôle de dimension : la table doit avoir $h$ choix à gauche, $h$ à droite et $m$ lettres, soit $m4^n$ cases de transition. Cette construction explicite suppose que ces vecteurs soient allouables ; elle n’est pas destinée à de grands $n$.

### Q26
> [!INDICATION]
> Examiner d’abord la complémentation lorsque chaque arbre fournit exactement un état. Quel résultat précédent permet de se ramener à cette situation ?

#### Solution

Par Q23, il existe un automate ascendant déterministe pour $L$. Sa transition fournit toujours un état, même dans les cas où l’ancien automate non déterministe n’avait aucune sortie. Pour tout arbre $t$, notons $s(t)$ l’unique état obtenu ; sur le vide, c’est l’unique initial.

L’arbre appartient à $L$ si et seulement si $s(t)\in F$. Il appartient donc au complément si et seulement si $s(t)$ appartient à $Q\setminus F$. Il suffit de conserver tout l’automate déterministe sauf ses finals, remplacés par cet ensemble. **Le complémentaire relatif à $T^\Sigma$ est rationnel.**

> [!PIEGE]
> Avant déterminisation, un arbre peut avoir à la fois un calcul final et un calcul non final. Échanger directement finals et non-finals pourrait donc laisser ce même arbre accepté.

### Q27
> [!INDICATION]
> Dans quel automate, et sur combien de cases, faut-il inverser le vecteur caractéristique des finals ?

#### Solution

On déterminise **avant** de lire le vecteur à inverser. Les dimensions de l’automate de sortie sont celles de `ad`, pas celles de l’entrée `aa`.

```ocaml
let complementaire_asc aa =
  let ad = determinise_asc aa in
  { initiaux_asc = ad.initiaux_asc;
    finals_asc = tabule (nombre_etats_asc ad)
                   (fun q -> not (ad.finals_asc.(q)));
    transitions_asc = ad.transitions_asc };;
```

La table et les initiaux de `ad` ne sont pas modifiés. On crée un nouveau vecteur de finals, ce qui évite toute modification en place.

### Q28
> [!INDICATION]
> Pour accepter une union, un seul des deux automates doit réussir. Comment conserver ses calculs sans autoriser des calculs hybrides ?

> [!INDICATION]
> Examiner le cas d’une transition dont l’état gauche proviendrait du premier automate et l’état droit du second.

#### Solution

Marquons chaque état par le numéro de son automate. Cela donne deux ensembles disjoints, même si les automates de départ utilisent tous deux un état nommé $q_0$. On prend leur réunion comme ensemble d’états. On réunit de même les initiaux marqués et les finals marqués.

Si les deux états fils ont la même marque, on applique la transition de l’automate correspondant et on marque chaque parent renvoyé avec cette marque. Si les marques diffèrent, il n’y a pas de parent possible.

Tout calcul de l’un des deux automates se retrouve dans la réunion avec sa marque. Dans l’autre sens, dès qu’un calcul sur un arbre non vide a une marque à la racine, ses deux états fils doivent porter cette marque ; la propriété se propage à tous les nœuds et aux états choisis sur les places vides. Un calcul acceptant provient donc entièrement de l’un des deux automates. Pour le vide, une même marque doit aussi fournir un état initial et final. **Le langage reconnu est bien $L_1\cup L_2$.**

### Q29
> [!INDICATION]
> Représenter les deux marques de Q28 par deux intervalles d’indices consécutifs. Dans quel sens convertir les indices lors d’une consultation de la seconde table ?

#### Solution

Réservons les indices de $0$ à $n-1$ au premier automate. L’état `q` du second devient `n + q`. Lors d’une consultation du second automate, il faut soustraire `n` aux deux indices reçus, puis **ajouter** `n` à chacun des parents renvoyés.

```ocaml
let union_asc a b =
  let n = nombre_etats_asc a in
  let p = nombre_etats_asc b in
  let m = nombre_symboles_asc a in
  let decale q = n + q in
  let est_final q =
    if q < n then a.finals_asc.(q) else b.finals_asc.(q - n) in
  let tr g d k =
    if g < n then
      (if d < n then a.transitions_asc.(g).(d).(k) else [])
    else if d < n then []
    else image decale (b.transitions_asc.(g - n).(d - n).(k))
  in
  { initiaux_asc = a.initiaux_asc @ (image decale b.initiaux_asc);
    finals_asc = tabule (n + p) est_final;
    transitions_asc = table3 (n + p) m tr };;
```

Les deux listes d’initiaux sont disjointes après conversion, donc la concaténation ne crée pas de doublon. Les deux automates ont par hypothèse le même alphabet : l’indice `k`, contrairement aux indices d’états, ne change jamais.

### Q30
> [!INDICATION]
> Pour une intersection, il faut cette fois conserver les informations des deux calculs sur le même arbre. Que doit mémoriser chaque nœud ?

#### Solution

À chaque nœud, mémorisons le couple de ses états dans le premier et le second calcul. L’ensemble d’états est $Q_1\times Q_2$. Une place vide autorise un choix initial dans chaque composante : les initiaux sont les éléments de $I_1\times I_2$. À la racine, les deux composantes doivent être finales, d’où $F_1\times F_2$.

Si le fils gauche fournit $(g_1,g_2)$ et le fils droit $(d_1,d_2)$, les parents possibles sont donnés par

$$
\Delta((g_1,g_2),(d_1,d_2),\alpha)
=\Delta_1(g_1,d_1,\alpha)\times\Delta_2(g_2,d_2,\alpha).
$$

En effet, le premier automate travaille avec $g_1,d_1$ et le second avec $g_2,d_2$. Tout calcul du produit se projette sur un calcul de chacun. Inversement, si deux calculs acceptent le même arbre, on peut apparier leurs états à chaque nœud et leurs choix initiaux sur chaque fils absent ; la formule assure une transition valide partout. Sur le vide, un couple initial et final existe si et seulement si un tel état existe de chaque côté. **Le produit accepte exactement l’intersection.**

> [!METHODE]
> L’union de Q28 choisit une composante pour tout le calcul. Le produit de Q30 suit les deux composantes simultanément. On pourrait aussi prouver la clôture par les lois de De Morgan, mais le produit fournit un code sans déterminisation.

### Q31
> [!INDICATION]
> Numéroter les couples comme les cases d’un tableau rectangulaire. Comment retrouver la ligne et la colonne à partir du numéro ?

> [!INDICATION]
> Décoder les états des deux fils avant de consulter les tables ; apparier les résultats seulement après ces consultations.

#### Solution

Si le second automate a $p$ états, on code $(i,j)$ par $ip+j$. La division entière par $p$ restitue $i$ et le reste restitue $j$. Il y a donc $np$ états, où $n$ est le nombre d’états du premier automate.

```ocaml
let intersection_asc a b =
  let n = nombre_etats_asc a in
  let p = nombre_etats_asc b in
  let m = nombre_symboles_asc a in
  let code (i, j) = i * p + j in
  let est_final q =
    if a.finals_asc.(q / p) then b.finals_asc.(q mod p)
    else false in
  let tr g d k =
    let l1 = a.transitions_asc.(g / p).(d / p).(k) in
    let l2 = b.transitions_asc.(g mod p).(d mod p).(k) in
    image code (produit l1 l2)
  in
  { initiaux_asc = image code (produit a.initiaux_asc b.initiaux_asc);
    finals_asc = tabule (n * p) est_final;
    transitions_asc = table3 (n * p) m tr };;
```

Chaque liste de parents est un produit cartésien encodé. Si l’un des deux automates n’a aucun parent possible, ce produit est vide : un échec d’une composante suffit bien à empêcher le calcul commun.

### Q32
> [!INDICATION]
> Fabriquer des sous-arbres dont le déséquilibre gauche-droite peut être arbitrairement grand. Combien de valeurs différentes l’automate peut-il leur associer ?

> [!INDICATION]
> Si deux de ces sous-arbres sont confondus, chercher un même sous-arbre à placer de l’autre côté de la racine pour compenser un seul des deux déséquilibres.

#### Solution

Supposons le langage rationnel et prenons, par Q23, un automate ascendant déterministe qui le reconnaît. Pour $i\ge 1$, construisons $U_i$ avec $i$ nœuds en chemin uniquement vers la gauche. Construisons également $V_i$ avec $i$ nœuds en chemin uniquement vers la droite. Tous les nœuds sont étiquetés $\alpha_1$, y compris la nouvelle racine dans l’arbre

$$
T_{i,j}=N_1(U_i,V_j).
$$

Il y a $i-1$ fils gauches dans $U_i$, auxquels s’ajoute le fils gauche de la nouvelle racine. De même, on compte $j$ fils droits en tenant compte du rattachement de $V_j$. Par conséquent **$T_{i,j}$ est impartial exactement si $i=j$**.

À chaque $U_i$, l’automate associe un état unique. Deux de ces états sont égaux pour des indices $i<j$, par finitude. Comparons alors $T_{i,i}$ et $T_{j,i}$. À la racine, l’état gauche est le même par choix des indices ; l’état droit est le même parce qu’on a gardé $V_i$ ; l’étiquette est la même. La transition donne donc le même état et le même verdict. Pourtant seul $T_{i,i}$ est impartial. **La contradiction prouve la non-rationalité de $L_{\mathrm{impartial}}$**, sans employer de clôture.

> [!METHODE]
> Une preuve de non-reconnaissance peut se faire par remplacement : deux sous-arbres qui fournissent le même état sont interchangeables pour le calcul situé au-dessus d’eux. Il reste à construire un environnement commun dans lequel le langage exige deux verdicts différents.

## Bilan

| Question à se poser | Calcul descendant déterministe | Calcul ascendant |
|---|---|---|
| Que faire sur un vide ? | Tester si l’état reçu est final. | Fournir les états initiaux. |
| Que faire sur un nœud ? | Transmettre les deux états imposés et exiger les deux réussites. | Réunir les parents possibles de tous les couples de fils. |
| Où se décide l’acceptation ? | Toutes les places vides doivent réussir leurs tests depuis la racine initiale. | Il suffit qu’un état possible à la racine soit final. |

Trois méthodes se réutilisent au-delà de l’épreuve. **Formuler le résultat d’un appel sur un sous-arbre** donne à la fois la récursion et sa preuve par induction. **Changer ce que représente un état** permet de déterminiser avec des parties ou d’intersecter avec des couples. **Chercher deux objets confondus par finitude**, puis leur appliquer le même suffixe de mot ou le même environnement d’arbre, fournit les contradictions de Q16 et Q32.
