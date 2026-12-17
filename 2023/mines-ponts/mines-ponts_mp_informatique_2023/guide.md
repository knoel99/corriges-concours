# Mines-Ponts MP — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/708b07fb3326794d1b5020097fe347b363737981#diff-129e520745bde709ddf23e2c9260507c04d2e89955b117d0d8273da069cfc844) |

## Présentation du sujet

Comment retrouver les cases noires d'une image si l'on ne connaît que les longueurs des blocs noirs dans chaque ligne et chaque colonne ? Dans ce problème de 3 heures, sans calculatrice, une même distinction intervient à trois niveaux : une couleur peut être **possible**, **imposée** ou **exclue**.

- **Q1 à Q6 — Logique.** Traduire des indices en clauses, prouver une conséquence par déduction naturelle, réfuter une autre conséquence par une valuation.
- **Q7 à Q15 — Programmation OCaml.** Représenter des grilles partielles, préserver les versions anciennes, puis chercher une solution par retour sur trace. Les questions courtes Q7 à Q11 permettent d'installer les conventions d'indices.
- **Q16 à Q27 — Langages et graphes.** Construire un automate pour une indication, le déployer le long d'une rangée et distinguer les chemins possibles des chemins **acceptants**. La difficulté principale n'est pas le code des boucles, mais la justification de ce que permettent de conclure les deux parcours en sens opposés.

Une répartition possible des 180 minutes est de garder 10 minutes pour lire les définitions, 30 pour la logique, 55 pour le premier solveur, 75 pour les automates et 10 pour la relecture. Si un arbre de preuve bloque, les fonctions de la deuxième partie restent accessibles. De même, on peut aborder Q21 à partir de la définition du déploiement sans avoir terminé le dessin de Q20.

## Partie I — Hanjie et calcul de vérité

Une indication décrit des **blocs maximaux**, et non seulement un nombre total de noirs. En logique, chaque case noire vaut V et chaque case blanche vaut F. Un séquent $\Gamma\vdash A$ demande une preuve de $A$ sous les seules hypothèses de $\Gamma$.

### Q1
> [!INDICATION]
> Commencer par une rangée dans laquelle les blocs et leurs séparateurs occupent déjà toute la place.

> [!INDICATION]
> Pour placer le bloc du haut, utiliser l'indication de la colonne de gauche ; vérifier ensuite les indications qui n'ont pas servi.

#### Solution

Dans la seconde ligne, les deux blocs d'une case noire doivent être séparés. Avec seulement trois places, il n'y a aucune liberté : noir à gauche, blanc au milieu, noir à droite.

La colonne de gauche, de hauteur deux, demande deux noirs consécutifs. Sa case du haut est donc noire. Dans la première ligne, le bloc de deux noirs doit contenir cette case de gauche : la case centrale est noire et celle de droite est blanche. On obtient :

$$
\begin{pmatrix}
N&N&B\\
N&B&N
\end{pmatrix}.
$$

La colonne centrale se lit noir-blanc et celle de droite blanc-noir : elles ont bien la trace $[1]$. Les déductions imposent chaque case, et la grille obtenue satisfait toutes les indications. **Cela établit l'existence et l'unicité.**

> [!METHODE]
> Une suite de choix forcés prouve qu'il y a **au plus** une solution. Pour établir qu'il y en a exactement une, vérifier les contraintes non utilisées, ou invoquer une solution déjà donnée.

### Q2
> [!INDICATION]
> Énumérer les huit valuations. Deux noirs ne suffisent pas : ils doivent être voisins et former tout le bloc.

> [!INDICATION]
> Sur les lignes vraies de la table, examiner séparément le milieu et le couple des extrémités. Traduire « au moins une » et « pas les deux » par des clauses.

#### Solution

$$
\begin{array}{ccc|c}
x_0 & x_1 & x_2 & L_0 \\
\hline
\mathrm F & \mathrm F & \mathrm F & \mathrm F \\
\mathrm F & \mathrm F & \mathrm V & \mathrm F \\
\mathrm F & \mathrm V & \mathrm F & \mathrm F \\
\mathrm F & \mathrm V & \mathrm V & \mathrm V \\
\mathrm V & \mathrm F & \mathrm F & \mathrm F \\
\mathrm V & \mathrm F & \mathrm V & \mathrm F \\
\mathrm V & \mathrm V & \mathrm F & \mathrm V \\
\mathrm V & \mathrm V & \mathrm V & \mathrm F
\end{array}
$$

La rangée V-F-V a deux blocs ; la rangée V-V-V a un seul bloc, mais de longueur trois. Les deux seules rangées acceptées sont F-V-V et V-V-F.

Le milieu est vrai dans les deux. Il faut encore que l'une au moins des extrémités soit vraie, ce qui donne $x_0\lor x_2$, et qu'une au moins soit fausse, ce qui donne $\neg x_0\lor\neg x_2$. Réciproquement, ces trois exigences sélectionnent exactement les deux bonnes lignes de la table. Ainsi :

$$\boxed{\varphi=x_1\land\bigl((x_0\lor x_2)\land(\neg x_0\lor\neg x_2)\bigr).}$$

> [!METHODE]
> Une forme normale conjonctive est une conjonction de clauses ; une clause peut n'avoir **qu'un seul littéral**. La forme demandée n'est pas nécessairement la forme canonique obtenue en écrivant une clause par valuation fausse.

### Q3
> [!INDICATION]
> L'indication concerne deux cases. Chercher les deux façons de la violer et interdire chacune par une clause.

#### Solution

$$
\begin{array}{cc|c}
x_1 & x_4 & C_1 \\
\hline
\mathrm F & \mathrm F & \mathrm F \\
\mathrm F & \mathrm V & \mathrm V \\
\mathrm V & \mathrm F & \mathrm V \\
\mathrm V & \mathrm V & \mathrm F
\end{array}
$$

Le couple F-F est exclu par $x_1\lor x_4$. Le couple V-V est exclu par $\neg x_1\lor\neg x_4$. En imposant simultanément les deux clauses, on décrit le « ou exclusif » en forme normale conjonctive :

$$\boxed{\psi=(x_1\lor x_4)\land(\neg x_1\lor\neg x_4).}$$

### Q4
> [!INDICATION]
> Prendre la formule réellement choisie en Q2. Quelle règle permet de ne conserver qu'une composante de son connecteur principal ?

#### Solution

L'hypothèse entière $\varphi$ est disponible par axiome. Son parenthésage en Q2 est de la forme $x_1\land D$ ; on applique la première élimination de la conjonction :

$$
\frac{\overline{\varphi\vdash\varphi}\;(\mathrm{ax})}
     {\varphi\vdash x_1}\;(\land e).
$$

La table de Q2 justifie le choix de $\varphi$. L'arbre, lui, est une preuve **syntaxique** : il n'a besoin d'aucune autre indication du hanjie.

### Q5
> [!INDICATION]
> Extraire de $\psi$ la clause qui interdit que les deux cases soient noires.

> [!INDICATION]
> Faire une élimination de la disjonction. Dans chaque branche, garder $x_1$ parmi les hypothèses et viser la même conclusion.

#### Solution

Posons $\Gamma=\{\psi,x_1\}$, $u=\neg x_1$ et $v=\neg x_4$. La racine à construire est $\Gamma\vdash v$. Voici l'arbre donné par sous-arbres, les traits au-dessus des feuilles indiquant les axiomes.

D'abord, le second membre de la conjonction $\psi$ fournit la disjonction à éliminer :

$$
D=\frac{\overline{\Gamma\vdash\psi}}{\Gamma\vdash u\lor v}\;(\land e).
$$

Si l'on ajoute $u$ au contexte, $x_1$ et sa négation sont tous deux disponibles. La règle d'élimination de la négation de l'annexe permet d'en déduire n'importe quelle formule, donc la cible $v$ :

$$
E=\frac{\overline{\Gamma,u\vdash x_1}\qquad\overline{\Gamma,u\vdash u}}
       {\Gamma,u\vdash v}\;(\neg e).
$$

Si l'on ajoute $v$ au contexte, la cible est déjà une hypothèse. En greffant les deux sous-arbres, on termine :

$$
\frac{D\qquad E\qquad\overline{\Gamma,v\vdash v}}
     {\Gamma\vdash v}\;(\lor e).
$$

> [!PIEGE]
> De $u\lor v$ seul, on ne peut pas extraire $v$. C'est l'hypothèse supplémentaire $x_1$ qui permet de traiter la branche $u$.

### Q6
> [!INDICATION]
> Pour exclure toute preuve, chercher un contre-modèle plutôt que de passer les règles d'inférence en revue.

> [!INDICATION]
> Rendre la conclusion fausse, puis vérifier si l'on peut encore choisir les autres variables pour rendre chacune des deux prémisses vraie.

#### Solution

Pour falsifier $\neg x_2$, choisissons $x_2=\mathrm V$. La première ligne F-V-V satisfait alors $\varphi$.

Pour satisfaire $\psi'$, qui demande exactement une case vraie parmi $x_2$ et $x_5$, prenons $x_5=\mathrm F$. Les valeurs de $x_3$ et $x_4$ ne jouent aucun rôle.

Cette valuation rend l'antécédent $\varphi\land\psi'$ vrai et la conclusion fausse. L'implication n'est donc pas une tautologie. Or les règles de la déduction naturelle sont correctes : une formule prouvable sans hypothèse est vraie sous toute valuation. **Aucune preuve de l'implication n'existe.**

> [!PIEGE]
> Le contre-modèle n'a pas à résoudre $h_0$. Certaines indications de $h_0$, notamment celle de la colonne de gauche, sont absentes de l'implication. Les réintroduire reviendrait à changer la question.

## Partie II — Cadre de résolution systématique du hanjie

On passe d'une grille particulière à un solveur pour $m$ lignes et $n$ colonnes. Deux conventions structurent le code : les cases sont numérotées ligne après ligne, et une présolution déjà construite ne sera pas modifiée par les opérations publiques.

### 2.1. Le hanjie

### Q7
> [!INDICATION]
> Parmi les trois constructeurs du type `couleur`, repérer celui qui ne désigne pas une couleur fixée.

#### Solution

Le filtrage distingue la case inconnue des deux couleurs fixées.

```ocaml
let est_connu (c:couleur) : bool =
  match c with
  | N -> true
  | B -> true
  | I -> false
```

Le résultat est vrai pour `B` aussi bien que pour `N` : il porte sur l'information disponible, pas sur la noirceur de la case.

### Q8
> [!INDICATION]
> Inverser le calcul du numéro de case par une division euclidienne. Le diviseur est le nombre de cases d'une ligne.

#### Solution

Chaque ligne complète occupe $n$ numéros consécutifs. Dans la division euclidienne de `z` par `n`, le quotient compte les lignes précédentes et le reste donne la colonne dans la ligne courante :

```ocaml
let get (p:presolution) (z:int) : couleur =
  p.(z / n).(z mod n)
```

Par exemple, le numéro `n` est celui de la case de ligne 1 et de colonne 0, pas celui d'une dernière case de la ligne 0.

### Q9
> [!INDICATION]
> Un tableau de tableaux possède deux niveaux mutables. Que contient encore la copie si l'on ne copie que le tableau extérieur ?

> [!INDICATION]
> Construire une nouvelle ligne pour **chaque** ligne initiale, puis écrire dans la structure obtenue.

#### Solution

```ocaml
let set (p:presolution) (z:int) (c:couleur) : presolution =
  let p' = Array.map Array.copy p in
  p'.(z / n).(z mod n) <- c;
  p'
```

`Array.map` alloue ici le tableau extérieur de `p'`. Pour chacune de ses cases, la valeur stockée est le résultat d'un appel distinct à `Array.copy` sur une ligne. L'affectation ne peut donc atteindre aucune ligne de `p`. Les éléments des lignes sont de simples constructeurs de couleur : il n'y a pas de troisième niveau mutable à copier.

> [!PIEGE]
> Copier seulement la ligne modifiée suffirait à préserver momentanément l'ancienne couleur en `z`, mais pas à fournir la **copie profonde** exigée : les autres lignes resteraient partagées.

### Q10
> [!INDICATION]
> Distinguer le nom introduit par `let` et le contenu de l'objet qu'il désigne. Penser à ce qu'il faut conserver quand une tentative de résolution échoue.

#### Solution

Une valeur **immuable** a un contenu qui ne change plus après sa construction. Un tableau OCaml n'est pas immuable par nature : même si un nom reste lié au même tableau, on peut en modifier une case. Ici, c'est la restriction à `presolution_init`, `get` et `set`, avec la copie de Q9, qui donne à l'utilisateur une interface immuable.

L'avantage pour le solveur est concret. À partir de `p`, on peut construire une grille où la case est noire. Si cette tentative échoue, `p` représente toujours exactement le point de départ pour tenter le blanc. Il n'y a **aucune restauration de cases** à programmer.

### Q11
> [!INDICATION]
> Parcourir les numéros d'une seule ligne ; prévoir un arrêt dès la première inconnue et un arrêt avant tout accès hors de la ligne.

#### Solution

La case de colonne `y` de la ligne `x` a pour numéro `x * n + y`. La fonction auxiliaire teste le suffixe de la ligne commençant en `y`.

```ocaml
let est_complete_lig (p:presolution) (x:int) : bool =
  let rec verifie y =
    y = n ||
    (est_connu (get p (x * n + y)) && verifie (y + 1))
  in
  verifie 0
```

Quand `y = n`, le suffixe est vide et le test est vrai. Grâce à `||`, il n'y a pas de lecture de la case de colonne `n`. Grâce à `&&`, une inconnue interrompt immédiatement le parcours.

### Q12
> [!INDICATION]
> Séparer les blocs déjà terminés du bloc noir qui touche la position courante du parcours.

> [!INDICATION]
> Essayer le code sur une ligne toute blanche, puis sur une ligne qui se termine par du noir. À quel moment le dernier bloc est-il enregistré ?

#### Solution

Au début du traitement de la colonne `y`, `k` compte les noirs consécutifs à la fin du préfixe déjà lu. Les longueurs des blocs clos sont dans `acc`, en ordre inverse, pour pouvoir les ajouter en temps constant avec `::`. La fonction `ferme` enregistre un bloc non vide et ignore une longueur nulle.

```ocaml
let trace_lig (p:presolution) (x:int) : int list =
  let ferme k acc = if k = 0 then acc else k :: acc in
  let rec renverse reste acc =
    match reste with
    | [] -> acc
    | longueur :: suite -> renverse suite (longueur :: acc)
  in
  let rec parcours y k acc =
    if y = n then renverse (ferme k acc) []
    else
      match get p (x * n + y) with
      | N -> parcours (y + 1) (k + 1) acc
      | B -> parcours (y + 1) 0 (ferme k acc)
      | I -> failwith "trace_lig : ligne incomplete"
  in
  parcours 0 0 []
```

Un blanc ferme le bloc et remet le compteur à zéro. La fin de la ligne ferme également le bloc, même s'il n'y a pas de blanc terminal. Par exemple, sur `B N N B N`, le second blanc enregistre 2, la fin enregistre 1, et la liste renversée donne `[2; 1]`. Une ligne toute blanche donne `[]`, jamais `[0]`.

### Q13
> [!INDICATION]
> Traduire « si la rangée est complète, alors sa trace est correcte ». Dans quel ordre évaluer les deux tests pour ne jamais demander la trace d'une rangée incomplète ?

#### Solution

Une rangée satisfait le test demandé si elle est incomplète **ou bien** si sa trace coïncide avec son indication. Il faut quantifier sur toutes les lignes, puis sur toutes les colonnes. `tous k borne test` vérifie le prédicat `test` des indices `k` inclus à `borne` exclu.

```ocaml
let est_admissible (h:hanjie) (p:presolution) : bool =
  let rec memes_longueurs (a:int list) (b:int list) : bool =
    match a, b with
    | [], [] -> true
    | k :: suite_a, l :: suite_b -> k = l && memes_longueurs suite_a suite_b
    | _ -> false
  in
  let rec tous k borne test =
    k = borne || (test k && tous (k + 1) borne test)
  in
  tous 0 m (fun x ->
    not (est_complete_lig p x) || memes_longueurs (trace_lig p x) h.ind_lig.(x))
  &&
  tous 0 n (fun y ->
    not (est_complete_col p y) || memes_longueurs (trace_col p y) h.ind_col.(y))
```

Le `||` est à court-circuit. L'auxiliaire `memes_longueurs` compare les longueurs deux à deux et vérifie que les deux listes se terminent ensemble. Il accepte ainsi une trace vide lorsque l'indication est vide.

> [!PIEGE]
> **Admissible** ne veut pas dire **complétable**. Par exemple, pour l'indication $[1]$, une rangée partielle `N N I` est déjà impossible à compléter, mais le test de Q13, appliqué à cette seule rangée, ne la rejette pas.

### 2.2. Recherche de solutions

### Q14
> [!INDICATION]
> Il y a deux motifs de refus différents : l'un se lit sur l'ancienne case, l'autre sur la présolution obtenue.

#### Solution

Une extension doit conserver toute couleur déjà connue. Comme `set` ne change qu'une seule case, il suffit de vérifier cette propriété en `z` **avant** de construire la copie. On vérifie ensuite l'admissibilité **après** la fixation, car une rangée a pu devenir complète.

```ocaml
let meme_couleur (a:couleur) (b:couleur) : bool =
  match a, b with
  | N, N -> true
  | B, B -> true
  | I, I -> true
  | _ -> false

let etend_trivial (h:hanjie) (p:presolution) (z:int) (c:couleur)
    : presolution option =
  let ancien = get p z in
  if est_connu ancien && not (meme_couleur ancien c) then None
  else
    let p' = set p z c in
    if est_admissible h p' then Some p' else None
```

Si une rangée complète a une mauvaise trace, aucune extension ne pourra la réparer : toutes ses cases sont désormais connues. Inversement, `Some p'` ne promet pas que la recherche aboutira ; il signifie ici que ces tests de rejet n'ont pas échoué.

### Q15
> [!INDICATION]
> Considérer l'arbre des décisions. Après avoir fixé une couleur, il faut encore résoudre le problème des numéros suivants.

> [!INDICATION]
> Pour une case inconnue, distinguer l'échec immédiat de l'extenseur et l'échec plus profond d'une branche. Dans les deux cas, quelle grille faut-il utiliser pour essayer l'autre couleur ?

#### Solution

Le paramètre `z` désigne **le prochain numéro à traiter**. L'invariant des appels issus de `resout` est que les numéros de 0 à `z - 1` sont tous fixés, c'est-à-dire `z` cases connues en préfixe. Des cases plus loin peuvent déjà être fixées par l'extenseur. On n'impose pas qu'elles soient encore inconnues.

On lit donc « les $z$ premières cases » dans la précondition de l'énoncé. Avec seulement $z-1$ cases fixées, la case `z - 1` pourrait encore être inconnue. L'extenseur de Q14 ne la fixera jamais en traitant les numéros à partir de `z`.

```ocaml
let resout (h:hanjie) (ext:extenseur) : presolution option =
  let p0 = presolution_init () in
  let rec explore (p:presolution) (z:int) : presolution option =
    if z = m * n then
      (if est_admissible h p then Some p else None)
    else
      let essayer c =
        match ext h p z c with
        | None -> None
        | Some p' -> explore p' (z + 1)
      in
      match get p z with
      | I ->
          (match essayer N with
           | Some sol -> Some sol
           | None -> essayer B)
      | c -> essayer c
  in
  explore p0 0
```

Au départ le préfixe est vide. Si `ext` renvoie `Some p'`, l'ancien préfixe est préservé et `p'` connaît aussi la case `z` : on peut avancer d'un numéro. À `m * n`, toute la grille est connue et l'admissibilité est le critère de solution. Le dernier test d'admissibilité est même redondant dans les appels issus d'une extension réussie.

Pourquoi la recherche est-elle exhaustive ? Une solution de `p` qui fixe `z` à `c` interdit à l'extenseur de répondre `None` pour ce choix. De plus, elle étend nécessairement la `p'` qu'il renvoie : elle reste donc candidate à l'appel récursif. Si la case était inconnue, les deux choix couvrent toutes les solutions possibles. La récursion termine puisque `z` augmente strictement jusqu'au nombre de cases.

> [!PIEGE]
> Revenir au blanc uniquement lorsque `ext h p z N` renvoie `None` ne suffit pas. Le noir peut donner `Some p'` immédiatement et ne conduire à une contradiction que plusieurs étages plus loin. C'est le résultat de `essayer N` qu'il faut examiner.

## Partie III — Résolution autonome de lignes et extenseur

Au lieu d'attendre qu'une rangée soit complète, on se demande quelles couleurs sont les mêmes dans **toutes** ses complétions compatibles. Les mots complets utilisent l'alphabet $\{N,B\}$ ; le symbole $I$ du mot partiel autorise les deux couleurs mais n'est jamais une étiquette de transition.

### Q16
> [!INDICATION]
> Réserver d'abord les noirs et la quantité minimale de blanc qui empêche deux blocs de se rejoindre.

> [!INDICATION]
> On peut soit répartir les blancs restants dans des intervalles, soit supprimer un séparateur obligatoire et chercher à rendre cette opération réversible pour chaque paire de blocs successifs.

#### Solution

Chaque mot est décrit par les longueurs de ses $s+1$ plages de blanc, extrémités comprises. Les deux plages extrêmes peuvent être vides ; chacune des $s-1$ plages intérieures contient au moins un blanc.

Après avoir réservé les $s$ noirs et ces $s-1$ blancs obligatoires, il reste $s$ blancs libres. Les répartir entre les plages revient à écrire une somme de $s+1$ entiers positifs ou nuls de total $s$.

On peut voir le coefficient binomial sans formule de cours : dans le mot initial, enlevons le blanc qui suit immédiatement chacun des $s-1$ premiers noirs. Il reste un mot de longueur $2s$ qui contient $s$ noirs. N'importe quel choix des $s$ positions noires convient dans ce mot raccourci : pour revenir en arrière, on réinsère un blanc juste après chaque noir sauf le dernier. C'est une bijection, d'où :

$$\boxed{\lvert[w]_\tau\rvert=\binom{2s}{s}.}$$

Ce n'est donc pas le placement des noirs dans le mot initial qui est sans contrainte, mais leur placement **après suppression** des séparateurs réservés.

### Q17
> [!INDICATION]
> Distinguer les plages blanches de bord et les plages blanches entre deux blocs. Quel opérateur permet une longueur nulle, et comment l'interdire à l'intérieur ?

#### Solution

En notant un produit pour une concaténation dans l'ordre des indices, on peut prendre :

$$\boxed{e=B^*N^{t_1}\left(\prod_{j=2}^{s}BB^*N^{t_j}\right)B^*.}$$

Aux deux extrémités, `B*` autorise zéro blanc. Entre deux blocs, le premier `B` de `BB*` est obligatoire et les blancs suivants facultatifs. Enfin $N^{t_j}$ signifie ici $t_j$ lettres $N$ concaténées, pas un nombre variable de répétitions. Ces conventions d'écriture serviront au comptage des positions en Q19.

### Q18
> [!INDICATION]
> Sur un chemin principal, faire avancer d'un état chaque lettre obligatoire du mot le plus court. Repérer ensuite les endroits où l'on peut attendre en lisant des blancs.

> [!INDICATION]
> Vérifier séparément la sortie d'un bloc intérieur et la sortie du dernier bloc. L'automate peut rester incomplet : inutile de représenter les lectures interdites par un état puits.

#### Solution

Pour le bloc $j$, appelons $u_j$ l'état où le bloc peut commencer, et $v_j$ l'état où ses $t_j$ noirs viennent d'être lus. Le schéma suivant décrit tous les états et toutes les transitions :

```text
→ u1 --N^t1--> v1 --B--> u2 --N^t2--> v2 ... --B--> us --N^ts--> ((vs))

Sur chaque uj : boucle B.
Sur vs         : boucle B.
```

Chaque flèche longue `N^tj` représente **$t_j$ flèches unitaires** portant $N$, donc $t_j-1$ états intermédiaires. En $u_1$, on lit autant de blancs initiaux que souhaité.

Pour $j<s$, l'arc de $v_j$ vers $u_{j+1}$ consomme un premier blanc. La boucle sur $u_{j+1}$ permet de lire d'autres blancs. En $v_s$, l'unique état final, seuls les blancs de fin sont encore permis.

Si $T=\sum_{j=1}^{s}t_j$, la chaîne principale comporte $T$ flèches noires et $s-1$ flèches blanches. Un chemin de cette longueur a **$T+s$ états**, que l'on peut numéroter à la suite depuis 0. Les boucles ne créent pas d'état. Depuis chaque état, il y a au plus un départ de chaque couleur : l'automate est déterministe.

> [!PIEGE]
> Une boucle blanche entre deux blocs ne dispense pas du blanc obligatoire. Si l'on pouvait atteindre directement le bloc suivant sans consommer ce blanc, les deux blocs noirs pourraient fusionner.

### Q19
> [!INDICATION]
> Rappeler ce que représente un état non initial de l'automate de Glushkov. Développer les abréviations de Q17 avant de compter.

#### Solution

La construction de Glushkov distingue les **positions** des lettres dans l'expression régulière. Deux lettres $B$ écrites à deux endroits différents donnent deux positions différentes ; une lettre sous une étoile n'est écrite qu'une seule fois.

Avec l'écriture de Q17 :

- les chaînes $N^{t_j}$ représentent $T$ positions ;
- les deux `B*` de bord représentent deux positions ;
- chacun des $s-1$ séparateurs `BB*` représente deux positions.

Il faut ajouter l'état initial propre à la construction. Le total est donc :

$$\boxed{r_{\mathrm{Glushkov}}=T+2s+1.}$$

L'automate de Q18 a $T+s$ états : **les deux automates reconnaissent le même langage mais ne coïncident pas**. Le comptage de Glushkov porte sur l'expression choisie, pas seulement sur le langage qu'elle dénote.

### Q20
> [!INDICATION]
> Disposer une copie des trois états à chaque longueur de préfixe, y compris la longueur zéro. Une transition relie toujours deux couches consécutives.

> [!INDICATION]
> Tracer tous les arcs autorisés par la lettre de la couche avant de colorier les sommets. Pour le second marquage, partir du final et remonter les arcs.

#### Solution

Le mot est `I N B I`. Il y a cinq couches de trois états ; dans la couche $i$, l'état de base $q$ porte le numéro $3i+q$. Au premier et au dernier passage, on conserve les deux couleurs. Au deuxième on ne recopie que les flèches $N$, et au troisième que les flèches $B$.

Dans l'automate de départ, $0\xrightarrow{N}1\xrightarrow{B}2$, avec une boucle blanche sur 0 et une boucle noire sur 2. On obtient le déploiement suivant.

```text
    couche 0        couche 1        couche 2        couche 3        couche 4
--> 0  -+--B------->3  -+           6  ----B------->9  -+--B------->12
         \----N-----\    \----N-----\                    \----N-----\
                    v               v                               v
    1  -+           4               7  -+           10 -+           13
         \----B-----\                    \----B-----\    \----B-----\
                    v                               v               v
    2  ----N------->5  ----N------->8               11 ----N------->14 -->
```

Par exemple, la boucle blanche de 0 devient l'arc $0\to3$ au premier passage. Elle **ne reste pas une boucle** dans le déploiement : une lettre du mot est consommée.

Le premier marquage part du seul état initial 0. On atteint 3 et 4 ; la lecture imposée de $N$ ne permet de poursuivre que depuis 3. Pour le second marquage, on part du seul état final 14 : à la couche précédente, **10 et 11** peuvent tous deux y mener, même si l'un d'eux n'est pas accessible.

$$
\begin{array}{c|c|c}
\text{Couche} & \text{Accessibles depuis 0} & \text{Co-accessibles vers 14} \\
\hline
0 & 0 & 0 \\
1 & 3,4 & 3 \\
2 & 7 & 7 \\
3 & 11 & 10,11 \\
4 & 14 & 14
\end{array}
$$

Le chemin qui possède les deux marquages de bout en bout passe par 0, 3, 7, 11 et 14. Il lit `B N B N`. L'état 4 illustre ce qui manque à la seule accessibilité : un préfixe peut y mener sans qu'aucun suffixe accepté ne soit possible.

### Q21
> [!INDICATION]
> Une fois les états accessibles d'une couche connus, de quelles informations a-t-on besoin pour marquer la suivante ? L'ordre des couches fournit déjà un ordre de parcours du graphe.

> [!INDICATION]
> Ne pas allouer le tableau de toutes les arêtes. Consulter les transitions de l'automate de base en tenant compte de la lettre de `w`.

#### Solution

Le préfixe vide atteint seulement l'état 0 en couche 0. Depuis un état marqué en couche `i`, on marque chaque destination compatible en couche `i + 1`. Tous les prédécesseurs d'un état de cette nouvelle couche sont examinés avant que l'on passe à son propre traitement.

Pour réutiliser le filtrage, `iter_succ a lettre q f` applique `f` à chaque couple (couleur, destination) autorisé. Une transition absente ne fait rien ; une inconnue dans le mot autorise l'essai des deux couleurs.

```ocaml
let iter_succ (a:automate) (lettre:couleur) (q:int) f =
  let tester c =
    if not (est_connu lettre) || meme_couleur lettre c then
      match Hashtbl.find_opt a.transitions.(q) c with
      | None -> ()
      | Some dest -> f c dest
  in
  tester B;
  tester N

let accessible (a:automate) (w:couleur array) : bool array =
  let l = Array.length w in
  let r = a.r in
  let b = Array.make ((l + 1) * r) false in
  b.(0) <- true;
  for i = 0 to l - 1 do
    for q = 0 to r - 1 do
      if b.(i * r + q) then
        iter_succ a w.(i) q (fun _ dest ->
          b.((i + 1) * r + dest) <- true)
    done
  done;
  b
```

Le tableau est indexé par les numéros **du déploiement**, mais les dictionnaires le sont par les numéros **de l'automate de base**. Ainsi, `dest` est compris entre 0 et `r - 1` ; c'est à l'écriture dans `b` qu'il faut lui ajouter le décalage de couche.

> [!METHODE]
> Dans un graphe en couches, on peut souvent remplacer une file ou une pile par une boucle sur les couches. L'argument de correction est alors une récurrence sur la longueur du préfixe lu.

### Q22
> [!INDICATION]
> Compter d'abord les cases du résultat, puis les couples visités et le nombre maximal de consultations de dictionnaire pour chacun.

#### Solution

Le résultat contient $(n+1)r$ booléens que `Array.make` initialise tous. Les deux boucles parcourent $n$ couches de départ et $r$ états par couche : même lorsqu'un état n'est pas marqué, il est visité par la boucle interne.

Un état de l'automate déterministe a au plus une transition sur $N$ et une sur $B$. Le dictionnaire correspondant n'a donc que deux clés possibles ; le test des deux transitions est de coût borné. Le temps total, initialisation incluse, est :

$$\boxed{\Theta((n+1)r).}$$

Pour un mot non vide, on écrit aussi $\Theta(nr)$. La forme avec $n+1$ rend compte du fait que, même pour le mot vide, il reste une couche entière de résultat à initialiser. L'espace du tableau renvoyé est du même ordre.

### Q23
> [!INDICATION]
> Pour chaque état, se demander s'il existe un suffixe lisible qui mène à l'unique final. Dans quel ordre le statut de ses successeurs sera-t-il déjà connu ?

#### Solution

Dans la dernière couche, seul l'état de base `r - 1` est co-accessible, par le chemin vide. Son numéro déployé est `(l + 1) * r - 1`. Dans une couche antérieure, un état est co-accessible **dès qu'une** transition compatible aboutit à un état co-accessible de la couche suivante.

```ocaml
let coaccessible (a:automate) (w:couleur array) : bool array =
  let l = Array.length w in
  let r = a.r in
  let b = Array.make ((l + 1) * r) false in
  b.((l + 1) * r - 1) <- true;
  for k = 0 to l - 1 do
    let i = l - 1 - k in
    for q = 0 to r - 1 do
      iter_succ a w.(i) q (fun _ dest ->
        if b.((i + 1) * r + dest) then
          b.(i * r + q) <- true)
    done
  done;
  b
```

On inverse l'ordre de traitement des couches, **pas** les dictionnaires de transitions. Ceux-ci donnent toujours les successeurs : cette fois, on les consulte pour calculer la valeur de leur source.

> [!PIEGE]
> Une destination défavorable n'efface pas une destination favorable. Écrire une affectation qui remplace systématiquement le booléen de la source par celui du dernier successeur visité transformerait à tort un test d'existence en un test dépendant de l'ordre des transitions.

### Q24
> [!INDICATION]
> Relier d'abord une complétion de la rangée à un chemin acceptant. Pour justifier l'émondage, découper un tel chemin autour de la lettre de position $i$.

> [!INDICATION]
> Prouver les deux inclusions entre l'ensemble des couleurs réellement réalisables en $i$ et celui des étiquettes qui survivent au passage de la couche $i$ à la suivante.

#### Solution

Un mot $z$ de $[w]_\tau$ respecte les couleurs déjà connues de $w$ et possède la trace $\tau$. La seconde propriété lui donne un chemin acceptant dans l'automate de Q18. La première permet de recopier chaque transition de ce chemin dans la couche correspondante du déploiement. Réciproquement, tout chemin initial-final du déploiement lit un mot compatible avec $w$ et accepté par l'automate de base, donc un élément de $[w]_\tau$.

Fixons une position $i$.

- Si $c\in E_i$, une complétion porte $c$ en $i$. Sur son chemin acceptant, l'arête correspondante et ses deux extrémités appartiennent au chemin : les extrémités sont donc accessibles et co-accessibles. L'arête est conservée, d'où $c\in H_i$.
- Si $c\in H_i$, il existe une arête conservée étiquetée $c$ à ce passage. Sa source est accessible et son but est co-accessible. En concaténant le préfixe qui atteint la source, l'arête, puis le suffixe qui part du but vers le final, on obtient un chemin acceptant. Son mot témoigne que $c\in E_i$.

Ainsi $H_i=E_i$ pour toute position. Ces ensembles sont non vides par hypothèse. Un singleton impose sa couleur ; deux couleurs laissent la position inconnue. **Les deux mots définis par ces règles sont identiques.**

> [!METHODE]
> Pour savoir si une arête intervient dans au moins un chemin initial-final, tester la **source en avant** et la **destination en arrière**. Il n'est pas nécessaire de retrouver ou de mémoriser le chemin complet.

### Q25
> [!INDICATION]
> Utiliser Q24 pour tester directement chaque arête sans construire une copie émondée de l'automate.

> [!INDICATION]
> Pour une position, mémoriser séparément si l'on a rencontré chacun des deux types d'étiquette. Le résultat doit être indépendant de l'ordre de rencontre.

#### Solution

On calcule une seule fois les marquages `ac` et `co`. Pour chaque couche `i`, on énumère les transitions compatibles dont la source est marquée dans `ac`. Celles qui arrivent sur une destination marquée dans `co` apportent exactement les étiquettes de $H_i$.

```ocaml
let projete (a:automate) (w:couleur array) : couleur array =
  let r = a.r in
  let l = Array.length w in
  let ac = accessible a w in
  let co = coaccessible a w in
  if not co.(0) then failwith "projete : aucun chemin acceptant"
  else
    Array.init l (fun i ->
      let noir = ref false in
      let blanc = ref false in
      for q = 0 to r - 1 do
        if ac.(i * r + q) then
          iter_succ a w.(i) q (fun c dest ->
            if co.((i + 1) * r + dest) then
              if meme_couleur c N then noir := true else blanc := true)
      done;
      match !noir, !blanc with
      | true, false -> N
      | false, true -> B
      | true, true -> I
      | false, false -> failwith "projete : aucune couleur possible")
```

Le test `co.(0)` exprime l'existence d'un chemin vers le final depuis l'initial. Sous l'hypothèse de la question, il est vrai et chaque position rencontre au moins une couleur. Le symbole `I` renvoyé dans le cas `true, true` signifie **deux possibilités attestées**, et non « absence de chemin ».

> [!PIEGE]
> Même si une arête est compatible avec `w.(i)`, sa source peut être inaccessible ou sa destination peut être incapable d'atteindre le final. Omettre l'un des deux marquages peut faire apparaître une fausse ambiguïté.

### Q26
> [!INDICATION]
> Évaluer le coût des balayages en fonction de la longueur et du nombre d'états. Dans la famille de Q16, remplacer ensuite ces deux paramètres par leurs expressions en $s$.

> [!INDICATION]
> Pour l'autre méthode, il suffit d'abord de minorer le temps par le nombre de mots à visiter. Appliquer Stirling au coefficient binomial obtenu.

#### Solution

Le parcours avant, le parcours arrière et le passage de collecte ont chacun un coût au plus proportionnel à $(n+1)r$. L'initialisation des tableaux de marquage donne déjà une borne inférieure du même ordre. Le coût de `projete` est donc **$\Theta((n+1)r)$**.

Pour l'automate de Q18, le plus court mot accepté suit la chaîne principale sans utiliser les boucles. Sa longueur est $r-1$. Si une complétion existe, on a donc $r\leq n+1$, ce qui donne une borne quadratique en la longueur de la rangée.

Considérons maintenant exactement la famille de Q16 : il y a $s$ blocs de longueur un. L'automate a $2s$ états et le mot a pour longueur $3s-1$. Le déploiement a donc $6s^2$ états ; la projection coûte $\Theta(s^2)$. Pourtant, le nombre de mots complets à prendre en compte dans une énumération est le coefficient binomial central. Par Stirling :

$$
\begin{aligned}
\binom{2s}{s}
&=\frac{(2s)!}{(s!)^2}\\
&\sim\frac{\sqrt{4\pi s}\,(2s/e)^{2s}}{2\pi s\,(s/e)^{2s}}\\
&=\frac{4^s}{\sqrt{\pi s}}.
\end{aligned}
$$

Même à coût constant par mot, l'énumération intégrale a donc un coût exponentiel en $s$, et aussi en $n$ puisque ces paramètres sont liés linéairement. Si l'on compare toutes les lettres de tous les mots explicites, le coût de cette seule lecture est $\Theta\bigl(n\binom{2s}{s}\bigr)$.

> [!METHODE]
> Un graphe de taille polynomiale peut avoir un nombre exponentiel de chemins. Ici tous les préfixes qui arrivent au même état d'une même couche partagent le même test sur les suffixes : on traite l'état une fois au lieu de traiter les chemins un par un.

### Q27
> [!INDICATION]
> Après une déduction dans une ligne, quelles contraintes peuvent devenir plus fortes ? Un seul passage lignes-colonnes ne suffit pas nécessairement : raisonner sur un balayage complet des deux familles de rangées.

> [!INDICATION]
> Pour justifier la stratégie, chercher une quantité entière qui décroît à chaque progrès et une propriété que chaque projection préserve pour toutes les solutions complètes.

#### Solution

**Stratégie avant le code.** On vérifie d'abord que poser `c` en `z` ne contredit pas la couleur initiale. On effectue ensuite les opérations suivantes sur la copie portant cette fixation :

1. Projeter toutes les lignes, chaque fois sur la grille issue du traitement précédent.
2. Projeter toutes les colonnes de la même façon. Si une projection de ligne ou de colonne est indéfinie, renvoyer immédiatement `None`.
3. Comparer la grille finale à celle du début du balayage lignes-colonnes. Si une couleur a été découverte, recommencer ; sinon, renvoyer la grille.

Cette stratégie n'exige pas que la grille reçue ait déjà été stabilisée. Examiner toutes les rangées au premier balayage évite d'oublier une contradiction sans rapport direct avec `z`.

```ocaml
let etend_nontrivial (h:hanjie) (p:presolution) (z:int) (c:couleur)
    : presolution option =
  let ancien = get p z in
  if est_connu ancien && not (meme_couleur ancien c) then None
  else
    let rec passe f borne k g =
      if k = borne then Some g
      else
        match f h g k with
        | None -> None
        | Some u -> passe f borne (k + 1) u
    in
    let identiques g u =
      let rec verifie k =
        k = m * n || (meme_couleur (get g k) (get u k) && verifie (k + 1))
      in
      verifie 0
    in
    let rec stabilise g =
      match passe pgec_lig m 0 g with
      | None -> None
      | Some u ->
          match passe pgec_col n 0 u with
          | None -> None
          | Some v -> if identiques g v then Some v else stabilise v
    in
    stabilise (set p z c)
```

**Terminaison.** Les projections préservent les couleurs connues. Une différence entre deux grilles successives au terme du balayage signifie donc qu'au moins un `I` a disparu. Il y a au plus $mn$ progrès stricts avant l'arrêt. On compare les **couleurs** avec `get`, pas les adresses : deux copies distinctes peuvent représenter le même point fixe.

**Contrat de l'extenseur.** Considérons une solution complète qui étend `p` et possède `c` en `z`. Sa restriction à chaque rangée est un témoin de complétion. Elle est donc compatible avec toutes les couleurs imposées par la projection de cette rangée. Par récurrence, cette solution survit à tous les balayages. Cela établit à la fois que `None` exclut toute solution du choix imposé et que toute telle solution étend le résultat en cas de succès.

Enfin, si un balayage entier ne change rien, aucune de ses opérations n'a changé de case : une couleur acquise ne peut pas être perdue ensuite. Chaque rangée possède alors une complétion compatible avec la **même grille finale**. En particulier, toute rangée déjà complète est conforme à son indication. Le résultat est donc bien une extension admissible avec la couleur `c` au numéro `z`.

> [!PIEGE]
> Être au point fixe ne signifie pas que la grille est résolue, ni même qu'elle possède une solution globale. Les complétions témoins de deux rangées peuvent être incompatibles entre elles. C'est pourquoi cet extenseur s'utilise à l'intérieur du retour sur trace de Q15.

## Bilan

Trois distinctions permettent de reconstruire la solution du sujet :

- **Preuve et contre-modèle.** Une conséquence se démontre dans le contexte exact des hypothèses. Pour une non-dérivabilité, une seule valuation qui rend l'implication fausse suffit.
- **Admissibilité et existence.** Une présolution peut passer les tests sans être complétable. L'extenseur n'a pas à décider seul de l'existence d'une solution : il doit surtout ne jamais en perdre une.
- **Préfixe et chemin acceptant.** Le parcours avant décrit ce qui a pu être lu ; le parcours arrière décrit ce qui peut encore mener au final. Leur combinaison donne, position par position, les couleurs réellement possibles.

Pour s'entraîner, on peut refaire Q21, Q23 et Q25 à partir du seul invariant de couche, puis justifier Q27 sans relire le code : **le nombre d'inconnues assure la terminaison, la conservation des solutions assure la correction des déductions**.
