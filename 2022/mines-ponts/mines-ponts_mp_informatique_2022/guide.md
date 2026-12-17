# Mines-Ponts MP — Informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8ea023bd1cdd1724c054e0fd2b02eb2307b2aeea#diff-0638123f1ce3e413b627b9c24a5a4cd0043cec2ca1e1d12edb1a70c40c7683a7) |

## Présentation du sujet

Épreuve d'option informatique de la filière MP du concours Mines-Ponts 2022 : **3 heures**, calculatrice et tout dispositif électronique interdits, énoncé de 9 pages, **un problème unique de 27 questions** à traiter en **OCaml**. Le fil conducteur est la correction orthographique d'un mot « brouillé » : mesurer la distance d'édition entre le mot saisi et un mot proposé, stocker un corpus de propositions dans un trie, puis fouiller ce trie avec un automate acceptant les « voisins » du mot brouillé.

**Découpage et notions mobilisées** :

- **Section 1 — Une mesure des erreurs de saisie (Q1–Q10)** : récursivité terminale et preuve de terminaison (Q1–Q4), distance de Levenshtein, programmation dynamique avec mémoïsation matricielle (Q5–Q9), décomposition d'un alignement optimal (Q10).
- **Section 2 — Fouille dans un trie (Q11–Q22)** : structure persistante `trie = Node of trie char_map`, appartenance, insertion, élagage (Q11–Q18), dénombrement des voisins et coût du filtrage (Q19), filtrage d'un trie par un système de transitions déterministe (Q20–Q22).
- **Section 3 — Système de transitions des voisins (Q23–Q27)** : scripts de transformation (suppr, subs, h-ins-puis-id), équivalence avec la distance (Q23–Q25), automate non déterministe des voisins et adaptation de `trie_filter` (Q26–Q27).

**Difficulté et gestion du temps** : 3 h pour 27 questions, soit environ 6–7 minutes par question. Les questions de code courtes et sûres (Q7, Q8, Q13–Q16, Q18, Q21) rapportent vite des points : les faire sans attendre. Les questions de preuve (Q2, Q3, Q10, Q19, Q23) demandent un raisonnement propre mais guidé par l'énoncé. Q24–Q26 sont le cœur du sujet : bien lire les définitions de script avant de coder. **Questions abordables à ne pas laisser passer** : Q1–Q6 (récurrence classique), Q7–Q9 (mémoïsation standard), Q13–Q18 (manipulations de trie directes), Q20 (recherche de motif), Q26 (reprendre Q24–Q25).

## Section 1 — Une mesure des erreurs de saisie

**Rappel de cours.** En OCaml, une fonction récursive `let rec f z = match z with ...` termine si un paramètre décroît strictement (pour un ordre bien fondé) à chaque appel ; un appel en position terminale ne fait pas croître la pile. La complexité en espace compte la mémoire vivante : entrée + résultats intermédiaires + valeur de retour. Pour la distance d'édition de Levenshtein, on note $d_{i,j}$ la distance entre les préfixes de longueurs $i$ et $j$. Il faut déterminer les valeurs au bord de la matrice avant d'établir la récurrence.

### Q1
> [!INDICATION]
> Quelle branche force le type de la valeur de retour, et donc celui des éléments de la liste ?

> [!INDICATION]
> `max_int` est une constante bien connue : quel est son type ?

#### Solution
La branche `[] -> max_int` impose que la valeur de retour soit de type `int` (car `max_int : int`) ; la branche `[a] -> a` impose alors que les éléments de la liste soient des `int`. D'où :

$$\boxed{\texttt{mystere : int list -> int}}$$

### Q2
> [!INDICATION]
> Comparer la longueur de la liste passée à l'appel récursif à celle de `z` dans le cas `a::b::y`.

> [!INDICATION]
> La longueur décroît-elle d'au moins 1 à chaque appel ? Que se passe-t-il quand elle vaut 0 ou 1 ?

#### Solution
Dans le cas `a::b::y`, la liste passée à l'appel récursif est `((if a <= b then a else b)::y)`, de longueur $|z|-1$ : la longueur diminue d'exactement 1 à chaque appel. Tant qu'elle vaut au moins 2, on retombe dans le cas `a::b::y` ; dès qu'elle vaut 0 ou 1, un cas de base s'applique.

**Le calcul termine donc pour toute liste finie.** Pour $n=|z|\ge 1$, il y a exactement $n-1$ appels récursifs, soit $n$ appels en comptant l'appel initial. Pour la liste vide, il y a **un seul appel**, sans récursion.

En toute rigueur, le typage OCaml seul n'impose pas la finitude. Par exemple, `let rec z = 0 :: z;;` définit une liste cyclique de type `int list` sur laquelle `mystere` ne termine pas. Dans la suite, les listes sont supposées finies.

> [!METHODE]
> Pour prouver la terminaison d'une récursion sur liste : exhiber un entier positif (ici la longueur) qui décroît strictement à chaque appel et bloque sur les cas de base.

### Q3
> [!INDICATION]
> Que calcule `mystere` sur `[a]` ? Sur `a::b::y`, à quoi se ramène le calcul ?

> [!INDICATION]
> Quelle propriété de la liste est conservée quand on remplace ses deux premiers éléments par le plus petit des deux ? Raisonner ensuite par récurrence sur la longueur.

#### Solution
Commentaire : « La fonction `mystere` calcule le minimum des éléments de la liste `z` (et renvoie `max_int` si `z` est vide) ».

**Propriété** : pour toute liste non vide $z$, `mystere z` est le minimum de $z$ ; pour $z=[]$, la valeur de retour est `max_int` (élément neutre de `min`).

*Démonstration.* Le cas vide se lit dans la première branche. Pour les listes non vides, raisonnons par récurrence sur $n=|z|$. Si $n=1$, `mystere [a]` renvoie `a`.

Si $n\ge 2$, l'appel récursif remplace les deux premiers éléments `a` et `b` par $\min(a,b)$ et conserve la queue `y`. Cette opération préserve le minimum, même si `y` est vide. Par hypothèse de récurrence, l'appel sur cette liste de longueur $n-1$ renvoie son minimum, donc celui de $z$.

### Q4
> [!INDICATION]
> L'appel récursif est-il en position terminale ? Quelle place prend la pile ?

> [!INDICATION]
> À chaque étape, quelle mémoire vivante reste-t-il (entrée + liste courante) ? Peut-on faire moins que la taille de l'entrée ?

#### Solution
L'appel récursif est en position terminale, donc la pile reste de taille constante. Chaque étape alloue une seule cellule `::` et réutilise la queue `y` de la liste. En plus de l'entrée, il suffit de conserver un nombre constant de cellules intermédiaires et la valeur de retour.

Pour $n=|z|$, la complexité en espace, entrée comprise, est donc

$$\boxed{\Theta(n)}$$

C'est **optimal** car la liste d'entrée occupe à elle seule $n$ cellules.

> [!PIEGE]
> Distinguer le nombre total de cellules créées au cours de l'exécution et le nombre de cellules nécessaires à un instant donné. Le partage de `y` évite de recopier la queue.

### Q5
> [!INDICATION]
> Quelle suite d'opérations transforme $\mathrm{pref}_i(b)$ en le mot vide ? Et le mot vide en $\mathrm{pref}_j(c)$ ?

#### Solution
Une opération fait varier la longueur d'au plus une unité. Pour passer de $\mathrm{pref}_i(b)$ au mot vide, il faut donc au moins $i$ opérations et $i$ suppressions suffisent.

$$d_{i,0} = i$$

Dans l'autre sens, $j$ insertions sont nécessaires et suffisantes pour obtenir $\mathrm{pref}_j(c)$.

$$d_{0,j} = j$$

### Q6
> [!INDICATION]
> Examiner la dernière colonne d'un alignement optimal de $\mathrm{pref}_{i+1}(b)$ et $\mathrm{pref}_{j+1}(c)$. Quels préfixes reste-t-il quand on la retire ?

> [!INDICATION]
> Pour respecter les deux bornes d'indices imprimées, repérer la dernière colonne qui apparie deux lettres. Que peut-il rester après elle ?

#### Solution
Dans un alignement, on apparie des lettres des deux mots en respectant leur ordre. Une paire de lettres égales coûte 0, une paire de lettres différentes coûte 1 et chaque lettre isolée coûte 1 (suppression ou insertion).

Le coût minimal d'un alignement est la distance d'édition. En effet, tout alignement donne une suite d'éditions de même coût. Réciproquement, dans une suite d'éditions, les lettres d'origine qui subsistent restent dans l'ordre. En les appariant à leurs images, chaque paire différente exige au moins une substitution, chaque lettre d'origine disparue une suppression et chaque lettre finale sans origine une insertion. L'alignement obtenu ne coûte donc pas plus que la suite d'éditions.

Notons $\delta_{u,v}$ le coût d'appariement de $b_u$ et $c_v$. La dernière colonne apparie les deux dernières lettres, supprime $b_{i+1}$ ou insère $c_{j+1}$. Le reste doit être optimal pour les préfixes correspondants, et chacun de ces trois prolongements est possible. On obtient la récurrence locale utilisée en Q8.

$$d_{i+1,j+1} = \min\begin{cases} d_{i,j} + \delta_{i+1,j+1} \\ d_{i,j+1} + 1 \\ d_{i+1,j} + 1 \end{cases}$$

Les deux derniers termes sortent du rectangle d'indices imprimé en Q6. Pour rester dans ce rectangle, considérons la **dernière paire** de lettres de l'alignement. Il en existe une dans tout alignement optimal de ces deux préfixes non vides, car apparier deux lettres coûte moins que les laisser toutes deux isolées.

Si cette paire est $(b_{u+1},c_{v+1})$, il reste $i-u$ suppressions et $j-v$ insertions. Réciproquement, on peut prolonger ainsi tout alignement optimal des préfixes de longueurs $u$ et $v$. Ainsi,

$$\boxed{d_{i+1,j+1}=\min_{\substack{0\le u\le i\\0\le v\le j}}\bigl(d_{u,v}+\delta_{u+1,v+1}+(i-u)+(j-v)\bigr)}$$

> [!METHODE]
> Pour déterminer l'ordre des calculs, repérer les trois cases dont dépend chaque distance. La somme des indices décroît à chaque appel récursif de la Q8.

### Q7
> [!INDICATION]
> `Array.make n v` crée un tableau de longueur `n` initialisé avec `v` ; écrire une fonction auxiliaire récursive qui remplit les cases 0, 1, … dans l'ordre de la liste.

#### Solution
```ocaml
let array_of_mot (w:mot) : char array =
  let n = List.length w in
  let t = Array.make n ' ' in
  let rec aux i = function
    | [] -> ()
    | a::q -> t.(i) <- a; aux (i+1) q
  in
  aux 0 w;
  t;;
```

### Q8
> [!INDICATION]
> Construire la matrice `d` de taille $(m+1)\times(n+1)$ avec `Array.make_matrix`. Quel entier peut signaler une case dont la distance n'a pas encore été calculée ?

> [!INDICATION]
> Avant de lancer les appels récursifs de la Q6, consulter la case du sous-problème. Utiliser les tableaux de Q7 pour tester l'égalité des symboles en temps constant.

#### Solution
```ocaml
let distance (b:mot) (c:mot) : int =
  let m = List.length b and n = List.length c in
  let tb = array_of_mot b and tc = array_of_mot c in
  let d = Array.make_matrix (m+1) (n+1) (-1) in
  let rec calcul i j =
    if d.(i).(j) = -1 then begin
      let valeur =
        if i = 0 then j
        else if j = 0 then i
        else
          let cout = if tb.(i-1) = tc.(j-1) then 0 else 1 in
          min (calcul (i-1) (j-1) + cout)
              (min (calcul i (j-1) + 1) (calcul (i-1) j + 1))
      in
      d.(i).(j) <- valeur
    end;
    d.(i).(j)
  in
  calcul m n;;
```

> [!PIEGE]
> Les indices des tableaux de symboles commencent à 0 : le symbole $b_{i+1}$ est `tb.(i)`, pas `tb.(i+1)`.

### Q9
> [!INDICATION]
> Combien de cases la matrice contient-elle ? Combien de fois calcule-t-on la valeur d'une même case ?

> [!INDICATION]
> Chaque mot $c$ de $\ell_c$ a une longueur au plus $n_{\max}$. Sommer les coûts des appels à `distance` dans le `List.filter`, y compris pour les mots vides.

#### Solution
La matrice contient $(m+1)(n+1)$ cases. Son initialisation prend un temps proportionnel à sa taille. Chaque case est calculée au plus une fois, en temps constant hors appels récursifs, avec au plus trois appels. Le coût de conversion des mots en tableaux est linéaire en $m+n$. Ainsi, même si un mot est vide, `distance b c` coûte

$$\boxed{\Theta\bigl((m+1)(n+1)\bigr)}$$

Le filtre parcourt la liste et appelle `distance` une fois par mot. Son temps d'exécution est donc

$$\Theta\left(1+(m+1)\sum_{c\in\ell_c}(|c|+1)\right).$$

Comme chaque mot ciblé a au plus $n_{\max}$ lettres, on obtient la majoration

$$\boxed{O\bigl(1+|\ell_c|\,(m+1)(n_{\max}+1)\bigr)}$$

### Q10
> [!INDICATION]
> Dans un alignement optimal, isoler les opérations de coût 0 (identités) : quels symboles apparient-elles ?

> [!INDICATION]
> Entre deux identités, combien de lettres de chaque bloc une colonne peut-elle traiter ? Comparer avec un alignement qui apparie les premières lettres des deux blocs jusqu'à épuisement du plus court.

#### Solution
Soit un alignement optimal de coût $k = \mathrm{dist}(b,c)$. Les identités apparient des symboles égaux $x_0,\dots,x_{r-1}$ de $b$ et de $c$, qui découpent les deux mots en blocs :

$$b = b_0\,x_0\,b_1\,x_1\,\dots\,x_{r-1}\,b_r$$

$$c = c_0\,x_0\,c_1\,x_1\,\dots\,x_{r-1}\,c_r$$

Dans un bloc de longueurs $p$ et $q$ ainsi délimité, **toutes les colonnes de l'alignement choisi coûtent 1**, puisqu'on a isolé toutes les identités. Il y a au moins $\max(p,q)$ colonnes, chacune contenant au plus une lettre de chaque mot.

On peut aussi apparier les $\min(p,q)$ premières lettres deux à deux, puis insérer ou supprimer les $|p-q|$ lettres restantes. Le coût est alors au plus $\max(p,q)$. Si le bloc initial coûtait davantage, ce remplacement améliorerait l'alignement global. Chaque bloc coûte donc exactement ce maximum, y compris lorsqu'il n'y a aucune identité dans tout l'alignement ($r=0$). En sommant, on obtient

$$\boxed{k = \sum_{i=0}^{r} \max\bigl(|b_i|,\,|c_i|\bigr)}$$

> [!METHODE]
> La minoration par $\max(p,q)$ utilise l'absence d'identité dans le bloc choisi. Elle serait fausse pour deux mots quelconques, par exemple pour deux mots égaux non vides.

## Section 2 — Fouille dans un trie

**Rappel de cours.** Un trie (arbre préfixe) stocke un ensemble de mots sur les 26 lettres de $\Sigma$ et utilise le terminateur `$` : chaque arête porte un symbole, et l'arête `$` termine un mot et mène au trie vide. Ici le trie est **persistant** : `type trie = Node of trie char_map`, où `'a char_map` est un dictionnaire persistant clé `char` → valeur `'a` (`CharMap.empty`, `CharMap.add`, `CharMap.find` en temps constant, `CharMap.is_empty`, `CharMap.filter_map`). La persistance signifie que `add` renvoie une nouvelle structure sans modifier l'ancienne : les anciennes versions restent utilisables. Un système de transitions déterministe est un triplet $(Q,\hat q,\delta)$ avec $\delta : Q\times\Sigma \to Q$ partiellement définie ; un mot est accepté ssi le chemin existe (tous les états sont finals).

### Q11
> [!INDICATION]
> Relire la définition : un mot appartient au trie ssi son épellation suivie de `$` est un chemin d'arêtes depuis la racine. Comment lit-on les mots sur le dessin ?

#### Solution
Chaque arête `$` termine un chemin dont les lettres précédentes forment un mot. On lit ainsi les **neuf mots** de la figure 1, sans inclure le terminateur.

- Sous le préfixe `ca`, on trouve `cap`.
- Sous le préfixe `cop`, on trouve `copie`, `copier` et `copies`.
- Sous le préfixe `cor`, on trouve `cor`, `corde`, `corne`, `correct` et `correcte`.

### Q12
> [!INDICATION]
> Penser à deux façons d'organiser les clés, l'une en calculant un indice à partir de la clé, l'autre en comparant les clés entre elles.

#### Solution
- **table de hachage** : insertion en $O(1)$ en moyenne (au pire $O(n)$) ;
- **arbre binaire de recherche équilibré** (AVL, rouge-noir) : insertion en $O(\log n)$.

(La liste d'associations, insertion en $O(n)$, est aussi une réponse possible.)

### Q13
> [!INDICATION]
> Comparer le nombre d'arêtes du trie vide et celui du chemin qui représente le mot vide. Quelle étiquette indique la fin d'un mot ?

#### Solution
```ocaml
let trie_vide : trie = Node CharMap.empty;;
let trie_motvide : trie = Node (CharMap.add '$' trie_vide CharMap.empty);;
```

### Q14
> [!INDICATION]
> Une fois la lettre `x` lue, quel sous-trie de Q13 doit-on atteindre pour que le mot `[x]` soit présent ?

#### Solution
```ocaml
let trie_singleton (x:char) : trie =
  Node (CharMap.add x trie_motvide CharMap.empty);;
```

### Q15
> [!INDICATION]
> Suivre les arêtes $c_1,\dots,c_n$ avec `CharMap.find`. Au bout, comment distinguer un mot entier d'un simple préfixe ?

#### Solution
```ocaml
let rec trie_mem (c:mot) (Node tcm:trie) : bool =
  match c with
  | [] -> (match CharMap.find '$' tcm with Some _ -> true | None -> false)
  | x::q ->
      (match CharMap.find x tcm with
       | None -> false
       | Some t -> trie_mem q t);;
```

### Q16
> [!INDICATION]
> Raisonner par récursion sur le mot. Distinguer le cas où l'arête $x$ existe déjà de celui où il faut créer une branche. Quelle association ajouter au mot vide ?

#### Solution
```ocaml
let rec trie_add (c:mot) (Node tcm:trie) : trie =
  match c with
  | [] -> Node (CharMap.add '$' trie_vide tcm)
  | x::q ->
      (match CharMap.find x tcm with
       | None -> Node (CharMap.add x (trie_add q trie_vide) tcm)
       | Some t -> Node (CharMap.add x (trie_add q t) tcm));;
```

> [!PIEGE]
> Ne pas oublier le cas `c = []` : c'est lui qui pose le `$` terminal. `CharMap.add` remplace l'ancienne association si la clé existait : l'insertion du mot vide dans un trie contenant déjà `ε` ne change rien, comme attendu.

### Q17
> [!INDICATION]
> Que signifie « persistant » pour `char_map` ? `trie_add` modifie-t-il `trie_vide` ?

> [!INDICATION]
> Combien d'instances de la valeur `trie_vide` la construction partage-t-elle ?

#### Solution
Il coexiste **un seul exemplaire** de `trie_vide`. La constante est construite une fois en Q13. À chaque insertion, la branche `[]` de `trie_add` associe la clé `'$'` à cette même valeur. La persistance permet de construire les nouveaux nœuds sans modifier ceux qui existent déjà. Les neuf arêtes terminales pointent donc toutes vers le même nœud.

> [!METHODE]
> Pour compter les objets en mémoire, repérer les constructions de nœuds et les réutilisations de valeurs existantes. La persistance seule ne garantit pas le partage physique.

### Q18
> [!INDICATION]
> Que renvoyer pour une arête `$` ? Pour les autres arêtes, faut-il tester le sous-trie avant ou après l'appel récursif ?

> [!INDICATION]
> Pour une association `(x, t)`, `CharMap.filter_map f d` conserve `(x, t')` si `f x t = Some t'`. Utiliser `CharMap.is_empty` sur le sous-trie élagué.

#### Solution
```ocaml
let rec trie_trim (Node tcm:trie) : trie =
  let filtre (x:char) (y:trie) : trie option =
    if x = '$' then Some y
    else
      match trie_trim y with
      | Node tcm' -> if CharMap.is_empty tcm' then None else Some (Node tcm')
  in
  Node (CharMap.filter_map filtre tcm);;
```

Si le trie ne contient aucun mot, le résultat est le trie vide. On convient que sa racine isolée est admise, car aucune arête `$` ne peut la précéder et tout trie non vide élagué contiendrait au moins un mot.

### Q19
> [!INDICATION]
> Pour une opération, compter séparément le choix de son type, de sa position et, si nécessaire, du symbole. Quelle longueur maximale peut atteindre le mot en $k$ opérations ?

> [!INDICATION]
> Pour chaque mot de $\ell_b$, combien d'arêtes `trie_mem` examine-t-il au plus ? Sommer sur la liste.

#### Solution
Posons $m=|b|$. Tout mot de $\ell_b$ s'obtient en au plus $k$ opérations. À chaque étape, le mot a au plus $m+k$ lettres, donc il y a au plus $m+k+1$ positions possibles, intervalles d'insertion compris. Par position, on compte au plus une suppression, 27 insertions et 27 substitutions, en majorant avec tout l'alphabet $\Sigma$.

Chaque suite d'opérations produit au plus un mot. En comptant aussi la suite vide, on obtient

$$|\ell_b|\le\sum_{r=0}^{k}\bigl(55(m+k+1)\bigr)^r.$$

Pour $k$ fixé, on a donc $|\ell_b|=O((m+1)^k)$, soit $O(m^k)$ quand $m$ tend vers l'infini.

Pour un mot `bb` de cette liste, `trie_mem bb t` effectue au plus $m+k+1$ recherches de clé en temps constant, terminateur compris. Le filtre coûte donc $O(1+|\ell_b|(m+k+1))$, soit pour $k$ fixé

$$\boxed{O\bigl(m^{k+1}\bigr)}$$

### Q20
> [!INDICATION]
> Après lecture d'un préfixe, quel suffixe du texte déjà lu peut encore servir de début à une occurrence de `ccmp` ?

> [!INDICATION]
> Examiner en particulier les mots qui se terminent par `ccc` ou `ccm`. Tous les états sont finals. Comment bloquer la lecture dès qu'apparaît le facteur interdit ?

#### Solution
L'état initial est $0$ et **tous les états sont finals**. Voici le graphe des transitions, avec les retours à l'état $0$ représentés séparément.

```text
                              +-+
                              v | c
--> (0) ---c---> (1) ---c---> (2) ---m---> (3)
                  ^                         |
                  +------------c------------+

(0) --- tout sauf c -------> (0)
(1) --- tout sauf c -------> (0)
(2) --- tout sauf c, m ----> (0)
(3) --- tout sauf c, p ----> (0)
```

Il n'y a **aucune transition** depuis $3$ sur `p`.

### Q21
> [!INDICATION]
> Après avoir parcouru les lettres d'un mot, faut-il encore faire lire le terminateur du trie à l'automate pour savoir si le mot est accepté ?

#### Solution
Le terminateur `$` marque la présence du mot $c$ dans le trie. Seules les lettres de $c$ sont à lire par l'automate. Comme tous les états sont finals, on garde toute arête `$` que le parcours atteint.
```ocaml
let rec trie_filter (qchapeau:etat) (delta:syst_trans) (Node tcm:trie) : trie =
  let filtre (x:char) (y:trie) : trie option =
    if x = '$' then Some y
    else
      match delta qchapeau x with
      | None -> None
      | Some q' -> Some (trie_filter q' delta y)
  in
  Node (CharMap.filter_map filtre tcm);;
```

### Q22
> [!INDICATION]
> Quand une transition est indéfinie, que devient le sous-trie correspondant ? Combien de fois une arête peut-elle être examinée ?

#### Solution
Chaque arête est examinée **au plus une fois**. Une transition indéfinie dispense de parcourir tout le sous-trie correspondant. Chaque dictionnaire contient au plus 27 clés et chaque appel à `delta` prend un temps constant. En comptant la racine, le temps est donc

$$\boxed{O(1+|t|)}$$

Cette borne linéaire est atteinte si toutes les transitions sont définies.

## Section 3 — Système de transitions des voisins d'un mot brouillé

**Rappel de cours.** Un script de transformation d'un mot $c^0 = c^0_1\dots c^0_n$ vers $b^0$ est une suite de $n$ transformations élémentaires (`suppr`, `subs`, `h-ins-puis-id`). La factorisation de $b^0$ en $\beta_1\dots\beta_n$ est alors unique.

`suppr` produit $\varepsilon$, `subs` produit un symbole distinct de $c^0_j$, `h-ins-puis-id` produit $h+1$ symboles se terminant par $c^0_j$. Les coûts respectifs sont 1, 1 et $h$.

Un système de transitions non déterministe accepte un mot ssi un chemin existe (tous les états finals).

### Q23
> [!INDICATION]
> Appliquer la Q10 dans le sens de $c$ vers $b$. À quelle identité peut-on rattacher les insertions qui suivent le dernier symbole commun ?

> [!INDICATION]
> Pour la réciproque, décomposer les transformations du script en éditions ordinaires. Que devient chacune de ces éditions si l'on efface le symbole `$` partout ?

#### Solution
**Sens direct.** Supposons $\mathrm{dist}(b,c)\le k$. Appliquons la Q10 dans le sens de $c$ vers $b$ et ajoutons aux lettres communes le terminateur `$` après le dernier bloc.

Dans chaque bloc, notons $p=|c_i|$ et $q=|b_i|$. Apparions les $\min(p,q)$ premières lettres deux à deux par `subs` si elles diffèrent, par `0-ins-puis-id` sinon.

- Si $p>q$, on supprime les $p-q$ lettres restantes de $c_i$ par `suppr`, puis on recopie la lettre commune suivante par `0-ins-puis-id`.
- Si $p\le q$, on produit les $h=q-p$ lettres restantes de $b_i$ avec la lettre commune suivante par `h-ins-puis-id`. Dans le dernier bloc, cette lettre est `$`.

Le coût du bloc, lettre commune comprise, est au plus $\max(p,q)$. Par Q10, la somme de ces majorants vaut $\mathrm{dist}(b,c)\le k$. En particulier chaque $h$ est autorisé. On obtient bien un $k$-script de `c$` vers `b$`.

**Réciproque.** Un tel script donne une suite d'éditions de même coût en décomposant chaque `h-ins-puis-id` en $h$ insertions suivies d'une identité. Effaçons toutes les occurrences de `$` dans chaque mot intermédiaire. Chaque édition devient au plus une édition ordinaire, car une substitution faisant intervenir `$` devient une insertion ou une suppression. On passe ainsi de $c$ à $b$ en au plus $k$ éditions. Par symétrie, $\boxed{\mathrm{dist}(b,c)\le k}$.

### Q24
> [!INDICATION]
> On décompose `b$` en $p\,s$. Quelles formes peut prendre $\beta_{j+1}$ selon l'appellation de $\tau_{j+1}$ ? Quel budget reste-t-il ?

> [!INDICATION]
> Pour une substitution, examiner la première lettre de $s$. Pour une insertion suivie d'une identité, chercher toutes les occurrences de $c_{j+1}$ dans $s$.

#### Solution
On écrit le mot prolongé `b$` sous la forme $p\,s$. Pour $0 \le j < n$, les complétions possibles en lisant $c_{j+1}$ sont les suivantes.

- `suppr` : si $\kappa+1 \le k$ ; préfixe atteint $p$ ;
- `subs` : si $s$ commence par $y \ne c_{j+1}$ et $\kappa+1 \le k$ ; préfixe atteint $p\,y$ ;
- `h-ins-puis-id` : pour toute factorisation $s = u\,c_{j+1}\,v$ avec $|u|=h$ (toute occurrence de $c_{j+1}$ dans $s$), si $\kappa+h \le k$ ; préfixe atteint $p\,u\,c_{j+1}$.

En particulier, `subs` peut produire le terminateur si `$` est le seul symbole qui reste dans $s$.

### Q25
> [!INDICATION]
> Pour $j=n$, il reste à lire le `$` final de `c$`. La Q24 garantit-elle que le suffixe $s$ à produire est non vide ?

> [!INDICATION]
> Distinguer les deux cas selon que le terminateur de `b$` a déjà été produit ou reste à produire.

#### Solution
Pour $j=n$, on lit le dernier symbole `$` de `c$` et le facteur $\beta_{n+1}$ doit être exactement $s$.

- **Si $s=\varepsilon$**, seule `suppr` convient, à condition que $\kappa+1\le k$. Par exemple, pour $b=\varepsilon$ et $c=\mathtt{a}$ avec $k=2$, la substitution de `a` par `$` produit déjà tout `b$` au coût 1. On peut alors supprimer le terminateur de `c$`.
- **Si $s$ est non vide**, il s'écrit `u$`. Seule `h-ins-puis-id` convient avec $h=|u|$ et $\kappa+h\le k$. La suppression ne produirait rien et la substitution produirait un symbole différent de `$`. Si $s$ se réduit à `$`, on a $h=0$.

### Q26
> [!INDICATION]
> Enregistrer dans l'état le suffixe de `b$` qui reste à produire et le coût déjà engagé. Comment obtenir les suffixes suivants sans recopier la liste ?

> [!INDICATION]
> La construction de Q23 recopie toujours le terminateur en dernier. Quelles transitions peut-on donc écarter ? Vérifier aussi qu'aucun symbole ne peut être lu après `$`.

#### Solution
On représente un état par $(s,\kappa)$, où $s$ est un suffixe de `b$` restant à produire et $0\le\kappa\le k$ le coût déjà engagé. Initialement, le suffixe est `b$` tout entier et le coût est nul. **Tous les états sont finals.**

La construction de Q23 permet de réserver le terminateur pour la dernière identité, sans perdre aucun mot recherché. On applique donc la Q24 aux lettres en interdisant de produire `$` par substitution. À la lecture de `$`, seule la seconde possibilité de Q25 est utilisée. Le suffixe devient vide et aucune transition n'est ensuite permise.

```ocaml
let etat_initial (b:mot) (k:int) : etat = (b @ ['$'], 0);;

let delta (k:int) (q:etat) (x:char) : etat list =
  let s, cout = q in
  match s with
  | [] -> []
  | y::reste ->
      (* Chaque occurrence accessible de x donne une insertion
         de h lettres suivie d'une identité. *)
      let rec scan h = function
        | [] -> []
        | z::suite ->
            if h > k - cout then []
            else
              let autres = scan (h+1) suite in
              if z = x then (suite, cout+h) :: autres else autres
      in
      let identites = scan 0 s in
      if x = '$' || cout = k then identites
      else
        let avec_suppr = (s, cout+1) :: identites in
        if y <> '$' && y <> x then (reste, cout+1) :: avec_suppr
        else avec_suppr;;
```

Un chemin lisant `c$` produit nécessairement tout `b$` par un $k$-script. Réciproquement, si $\mathrm{dist}(b,c)\le k$, le script construit en Q23 fournit un tel chemin. Tous ses préfixes sont acceptés.

Enfin, tout chemin n'ayant pas encore lu `$` peut être prolongé en lisant le suffixe $s$ lui-même par des identités de coût nul. Il lit donc déjà le préfixe d'un mot prolongé admissible. Après `$`, le chemin s'arrête. Cela exclut tout autre mot.

> [!PIEGE]
> `delta` renvoie une **liste** d'états. Une occurrence de $x$ peut se trouver après plusieurs lettres différentes. Continuer le parcours tant que le budget le permet, même après une première correspondance.

### Q27
> [!INDICATION]
> Plusieurs chemins peuvent mener au même état. Quelle information conserver en chaque nœud pour éviter de parcourir le même sous-trie une fois par chemin ?

> [!INDICATION]
> Combien de suffixes de `b$` et de coûts sont possibles ? Comment marquer un couple déjà rencontré en temps constant ? Penser aussi à l'arête terminale du trie.

#### Solution
On associe à chaque nœud du trie l'**ensemble des états accessibles** après lecture de son préfixe. À la racine, la liste vaut `[etat_initial b k]`. Pour une arête d'étiquette $x$ issue d'un nœud portant $L$, on forme, sans doublons,

$$L'=\bigcup_{q\in L}\texttt{delta k q x}.$$

On conserve l'arête et on poursuit avec $L'$ si cet ensemble est non vide. **Cette fois, on traite aussi l'arête `$`**. La Q26 reconnaît les préfixes des mots prolongés, donc seule la lecture du terminateur permet de vérifier que le mot entier est à distance au plus $k$ de $b$.

**Complexité.** Il y a $m+2$ suffixes de `b$`, suffixe vide compris, et $k+1$ coûts possibles. On dédoublonne les successeurs dans un tableau booléen indexé par la longueur du suffixe et le coût. On conserve cette longueur avec chaque état lors du parcours. Une suppression la conserve, une substitution la diminue de 1 et `h-ins-puis-id` la diminue de $h+1$. On peut donc marquer chaque successeur en temps constant lors de sa production.

Le parcours `scan` examine au plus $\min(m+1,k+1)$ positions utiles par état, puis s'arrête au plus tard à la position suivante. En comptant l'initialisation du tableau par arête et celle de l'état initial, on obtient le majorant

$$\boxed{O\bigl(m+1+|t|\,(m+2)(k+1)\min(m+1,k+1)\bigr)}$$

Pour $b$ et $k$ fixés, on obtient donc un coût en $O(1+|t|)$.

**Intérêt de l'adaptation.** La construction générale par sous-ensembles donne $2^{|Q|}$ états potentiels. Préparer toute la table risque donc de coûter un temps et un espace exponentiels, même si le filtrage ultérieur est linéaire. Ici, seuls les ensembles rencontrés dans le trie sont calculés, avec un coût total polynomial.

> [!METHODE]
> La simulation construit les ensembles d'états au fil du parcours. Supprimer les doublons à chaque étape permet de borner le travail par le nombre d'états, même quand de nombreux chemins aboutissent au même état.

## Bilan

**Méthodes à retenir** :

- **Récursivité sur listes** : terminaison par décroissance d'un entier (longueur), récursion terminale pour l'espace, preuve par récurrence de la propriété calculée (Q1–Q4).
- **Programmation dynamique** : distance de Levenshtein, bords $d_{i,0}=i$, $d_{0,j}=j$, récurrence à trois termes, matrice $(m+1)\times(n+1)$, complexité $O((m+1)(n+1))$ (Q5–Q9) ; décomposition d'un alignement optimal en blocs entre identités, $k=\sum\max(|b_i|,|c_i|)$ (Q10).
- **Tries persistants** : `trie = Node of trie char_map`, `trie_mem`, `trie_add`, `trie_trim`, partage structurel (un seul `trie_vide`) (Q13–Q18) ; pour $k$ fixé, nombre de voisins en $O(m^k)$, filtrage d'une liste de voisins en $O(m^{k+1})$ (Q19).
- **Automates** — Un automate à quatre états exclut le facteur `ccmp` (Q20). Le filtrage déterministe porte sur les lettres du mot (Q21–Q22). Avec l'automate des voisins à états $(s,\kappa)$, on lit aussi le terminateur et on simule les états accessibles en $O(1+|t|)$ pour $b$ et $k$ fixés (Q23–Q27).

**Pré-requis à revoir** : récursivité terminale et complexité en espace en OCaml, mémoïsation matricielle, structures persistantes (`char_map`), automates déterministes et non déterministes, construction par sous-ensembles et son coût.

**Questions classiques transposables** : Q3 (min d'une liste par récursion), Q6/Q8 (Levenshtein par DP), Q10 (alignement optimal), Q16/Q18 (insertion et élagage dans un trie persistant), Q20 (automate d'exclusion d'un facteur), Q23 (équivalence scripts/distance), Q26–Q27 (simulation d'un automate non déterministe sur un trie).
