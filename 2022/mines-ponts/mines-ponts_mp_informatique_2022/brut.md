# Mines-Ponts MP — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8ea023bd1cdd1724c054e0fd2b02eb2307b2aeea#diff-3a71e0c106b29a874b8c1f55ed6934a62a5d98b42a4e0284c36869bc13e09f57) |

## Présentation du sujet

Épreuve d'option informatique de la filière MP du concours Mines-Ponts 2022 (durée 3 h, calculatrice et tout dispositif électronique interdits, énoncé de 9 pages). Un **problème unique de 27 questions**, à traiter en **OCaml**, autour de la correction orthographique : on mesure les erreurs de saisie d'un mot « brouillé » $b$ (par ex. `corekte`) par la **distance d'édition de Levenshtein** jusqu'à un mot « ciblé » $c$ (par ex. `correct`), puis on fouille un corpus de mots ciblés stocké dans un **trie** à l'aide d'un **système de transitions** inspiré de la théorie des automates.

- **Section 1 — Une mesure des erreurs de saisie (Q1–Q10)** : étude de la fonction récursive `mystere` (Q1–Q4), définition et récurrence de la distance de Levenshtein (Q5–Q6), calcul par mémoïsation dans une matrice (Q7–Q9), décomposition d'un alignement optimal (Q10).
- **Section 2 — Fouille dans un trie (Q11–Q22)** : représentation persistante d'un trie (`trie = Node of trie char_map`), appartenance, insertion, élagage (Q11–Q18), filtrage des voisins (Q19), filtrage d'un trie par un système de transitions déterministe (Q20–Q22).
- **Section 3 — Système de transitions des voisins d'un mot brouillé (Q23–Q27)** : scripts de transformation et caractérisation de $\mathrm{dist}(b,c) \le k$ (Q23–Q25), construction de l'automate non déterministe des voisins (Q26), adaptation de `trie_filter` (Q27).

## Section 1 — Une mesure des erreurs de saisie

### Q1
#### Solution
La branche `[] -> max_int` impose que la valeur de retour soit de type `int` (car `max_int : int`) ; la branche `[a] -> a` impose alors que les éléments de la liste soient eux aussi des `int`. La signature est donc :

$$\boxed{\texttt{mystere : int list -> int}}$$

### Q2
#### Solution
Pour toute liste finie `z`, le calcul termine. En effet, dans le cas `a::b::y`, la liste passée à l'appel récursif est `((if a <= b then a else b)::y)`, de longueur $|z|-1$. Dès que la longueur vaut 0 ou 1, un cas de base s'applique.

Pour $n=|z|\ge 1$, il y a exactement $n-1$ appels récursifs, soit $n$ appels en comptant l'appel initial. Pour la liste vide, il y a **un seul appel**, sans récursion.

En toute rigueur, le typage OCaml seul n'impose pas la finitude. Par exemple, `let rec z = 0 :: z;;` définit une liste cyclique de type `int list` sur laquelle `mystere` ne termine pas. Dans la suite, les listes sont supposées finies.

### Q3
#### Solution
Commentaire : « La fonction `mystere` calcule le minimum des éléments de la liste `z` (et renvoie `max_int` si `z` est vide) ».

**Propriété caractérisant la valeur de retour** : pour toute liste non vide $z$, `mystere z` est le plus petit élément de $z$ ; pour $z = []$, la valeur de retour est `max_int` (élément neutre de `min`).

*Démonstration.* Le cas vide se lit dans la première branche. Pour les listes non vides, raisonnons par récurrence sur $n=|z|$. Si $n=1$, `mystere [a]` renvoie `a`.

Si $n\ge 2$, l'appel récursif remplace les deux premiers éléments `a` et `b` par $\min(a,b)$ et conserve la queue `y`. Cette opération préserve le minimum, même si `y` est vide. Par hypothèse de récurrence, l'appel sur cette liste de longueur $n-1$ renvoie son minimum, donc celui de $z$.

### Q4
#### Solution
L'appel récursif est en position terminale, donc la pile reste de taille constante. Chaque étape alloue une seule cellule `::` et réutilise la queue `y` de la liste. En plus de l'entrée, il suffit de conserver un nombre constant de cellules intermédiaires et la valeur de retour.

Pour $n=|z|$, la complexité en espace, entrée comprise, est donc

$$\boxed{\Theta(n)}$$

C'est **optimal** car la liste d'entrée occupe à elle seule $n$ cellules.

### Q5
#### Solution
Transformer $\mathrm{pref}_i(b)$ en le mot vide $\varepsilon$ exige $i$ suppressions, et $i$ suffisent :

$$d_{i,0} = i$$

De même, transformer $\varepsilon$ en $\mathrm{pref}_j(c)$ exige $j$ insertions :

$$d_{0,j} = j$$

### Q6
#### Solution
Dans un alignement, on apparie des lettres des deux mots en respectant leur ordre. Une paire de lettres égales coûte 0, une paire de lettres différentes coûte 1 et chaque lettre isolée coûte 1 (suppression ou insertion).

Le coût minimal d'un alignement est la distance d'édition. En effet, tout alignement donne une suite d'éditions de même coût. Réciproquement, dans une suite d'éditions, les lettres d'origine qui subsistent restent dans l'ordre. En les appariant à leurs images, chaque paire différente exige au moins une substitution, chaque lettre d'origine disparue une suppression et chaque lettre finale sans origine une insertion. L'alignement obtenu ne coûte donc pas plus que la suite d'éditions.

Notons $\delta_{u,v}$ le coût d'appariement de $b_u$ et $c_v$. La dernière colonne apparie les deux dernières lettres, supprime $b_{i+1}$ ou insère $c_{j+1}$. Le reste doit être optimal pour les préfixes correspondants, et chacun de ces trois prolongements est possible. On obtient la récurrence locale utilisée en Q8.

$$d_{i+1,j+1} = \min\begin{cases} d_{i,j} + \delta_{i+1,j+1} \\ d_{i,j+1} + 1 \\ d_{i+1,j} + 1 \end{cases}$$

Les deux derniers termes sortent du rectangle d'indices imprimé en Q6. Pour rester dans ce rectangle, considérons la **dernière paire** de lettres de l'alignement. Il en existe une dans tout alignement optimal de ces deux préfixes non vides, car apparier deux lettres coûte moins que les laisser toutes deux isolées.

Si cette paire est $(b_{u+1},c_{v+1})$, il reste $i-u$ suppressions et $j-v$ insertions. Réciproquement, on peut prolonger ainsi tout alignement optimal des préfixes de longueurs $u$ et $v$. Ainsi,

$$\boxed{d_{i+1,j+1}=\min_{\substack{0\le u\le i\\0\le v\le j}}\bigl(d_{u,v}+\delta_{u+1,v+1}+(i-u)+(j-v)\bigr)}$$

### Q7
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
#### Solution
On mémorise les distances dans une matrice de taille $(m+1)\times(n+1)$. La valeur $-1$ indique que la case reste à calculer.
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

### Q9
#### Solution
La matrice contient $(m+1)(n+1)$ cases. Son initialisation prend un temps proportionnel à sa taille. Chaque case est calculée au plus une fois, en temps constant hors appels récursifs, avec au plus trois appels. Le coût de conversion des mots en tableaux est linéaire en $m+n$. Ainsi, même si un mot est vide, `distance b c` coûte

$$\boxed{\Theta\bigl((m+1)(n+1)\bigr)}$$

Le filtre parcourt la liste et appelle `distance` une fois par mot. Son temps d'exécution est donc

$$\Theta\left(1+(m+1)\sum_{c\in\ell_c}(|c|+1)\right).$$

Comme chaque mot ciblé a au plus $n_{\max}$ lettres, on obtient la majoration

$$\boxed{O\bigl(1+|\ell_c|\,(m+1)(n_{\max}+1)\bigr)}$$

### Q10
#### Solution
Prenons un alignement optimal entre $b$ et $c$, de coût $k = \mathrm{dist}(b,c)$. Parmi ses opérations, les identités (coût 0) apparient des symboles égaux des deux mots. Notons $x_0, x_1, \dots, x_{r-1}$ ces symboles, dans l'ordre. Ils découpent les deux mots en blocs.

$$b = b_0\,x_0\,b_1\,x_1\,\dots\,x_{r-1}\,b_r$$

$$c = c_0\,x_0\,c_1\,x_1\,\dots\,x_{r-1}\,c_r$$

Dans un bloc de longueurs $p$ et $q$ ainsi délimité, **toutes les colonnes de l'alignement choisi coûtent 1**, puisqu'on a isolé toutes les identités. Il y a au moins $\max(p,q)$ colonnes, chacune contenant au plus une lettre de chaque mot.

On peut aussi apparier les $\min(p,q)$ premières lettres deux à deux, puis insérer ou supprimer les $|p-q|$ lettres restantes. Le coût est alors au plus $\max(p,q)$. Si le bloc initial coûtait davantage, ce remplacement améliorerait l'alignement global. Chaque bloc coûte donc exactement ce maximum, y compris lorsqu'il n'y a aucune identité dans tout l'alignement ($r=0$). En sommant, on obtient

$$\boxed{k = \sum_{i=0}^{r} \max\bigl(|b_i|,\,|c_i|\bigr)}$$

## Section 2 — Fouille dans un trie

### Q11
#### Solution
Chaque arête `$` termine un chemin dont les lettres précédentes forment un mot. On lit ainsi les **neuf mots** de la figure 1, sans inclure le terminateur.

- Sous le préfixe `ca`, on trouve `cap`.
- Sous le préfixe `cop`, on trouve `copie`, `copier` et `copies`.
- Sous le préfixe `cor`, on trouve `cor`, `corde`, `corne`, `correct` et `correcte`.

### Q12
#### Solution
Deux structures concrètes réalisant le type abstrait dictionnaire :

- la **table de hachage** : insertion en $O(1)$ en moyenne (au pire $O(n)$ en cas de collisions) ;
- l'**arbre binaire de recherche équilibré** (AVL, arbre rouge-noir) : insertion en $O(\log n)$.

(La liste d'associations, insertion en $O(n)$, est aussi une réponse possible.)

### Q13
#### Solution
```ocaml
let trie_vide : trie = Node CharMap.empty;;
let trie_motvide : trie = Node (CharMap.add '$' trie_vide CharMap.empty);;
```

### Q14
#### Solution
```ocaml
let trie_singleton (x:char) : trie =
  Node (CharMap.add x trie_motvide CharMap.empty);;
```

### Q15
#### Solution
Le mot $c = c_1\dots c_n$ appartient au trie ssi le chemin formé des arêtes $c_1,\dots,c_n$ puis `$` existe, c'est-à-dire si l'on peut suivre les arêtes $c_1,\dots,c_n$ puis trouver une arête `$` :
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

### Q17
#### Solution
Il coexiste **un seul exemplaire** de `trie_vide`. La constante est construite une fois en Q13. À chaque insertion, la branche `[]` de `trie_add` associe la clé `'$'` à cette même valeur. La persistance permet de construire les nouveaux nœuds sans modifier ceux qui existent déjà. Les neuf arêtes terminales pointent donc toutes vers le même nœud.

### Q18
#### Solution
On garde une arête $x$ si c'est une terminaison `$`, ou si le sous-trie élagué correspondant contient encore au moins un mot (dictionnaire non vide) :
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
#### Solution
Posons $m=|b|$. Tout mot de $\ell_b$ s'obtient en au plus $k$ opérations. À chaque étape, le mot a au plus $m+k$ lettres, donc il y a au plus $m+k+1$ positions possibles, intervalles d'insertion compris. Par position, on compte au plus une suppression, 27 insertions et 27 substitutions, en majorant avec tout l'alphabet $\Sigma$.

Chaque suite d'opérations produit au plus un mot. En comptant aussi la suite vide, on obtient

$$|\ell_b|\le\sum_{r=0}^{k}\bigl(55(m+k+1)\bigr)^r.$$

Pour $k$ fixé, on a donc $|\ell_b|=O((m+1)^k)$, soit $O(m^k)$ quand $m$ tend vers l'infini.

Pour un mot `bb` de cette liste, `trie_mem bb t` effectue au plus $m+k+1$ recherches de clé en temps constant, terminateur compris. Le filtre coûte donc $O(1+|\ell_b|(m+k+1))$, soit pour $k$ fixé

$$\boxed{O\bigl(m^{k+1}\bigr)}$$

### Q20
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
#### Solution
On garde une arête de lettre si la transition depuis l'état courant est définie, et l'on poursuit dans le sous-trie avec l'état image. Le terminateur `$` ne fait pas partie du mot $c$. Dès que le chemin de $c$ a été suivi, tous les états étant finals, on conserve son éventuelle arête `$` sans consulter `delta`.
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
#### Solution
Chaque arête est examinée **au plus une fois**. Une transition indéfinie dispense de parcourir tout le sous-trie correspondant. Chaque dictionnaire contient au plus 27 clés et chaque appel à `delta` prend un temps constant. En comptant la racine, le temps est donc

$$\boxed{O(1+|t|)}$$

Cette borne linéaire est atteinte si toutes les transitions sont définies.

## Section 3 — Système de transitions des voisins d'un mot brouillé

### Q23
#### Solution
**Sens direct.** Supposons $\mathrm{dist}(b,c)\le k$. Appliquons la Q10 dans le sens de $c$ vers $b$ et ajoutons aux lettres communes le terminateur `$` après le dernier bloc.

Dans chaque bloc, notons $p=|c_i|$ et $q=|b_i|$. Apparions les $\min(p,q)$ premières lettres deux à deux par `subs` si elles diffèrent, par `0-ins-puis-id` sinon.

- Si $p>q$, on supprime les $p-q$ lettres restantes de $c_i$ par `suppr`, puis on recopie la lettre commune suivante par `0-ins-puis-id`.
- Si $p\le q$, on produit les $h=q-p$ lettres restantes de $b_i$ avec la lettre commune suivante par `h-ins-puis-id`. Dans le dernier bloc, cette lettre est `$`.

Le coût du bloc, lettre commune comprise, est au plus $\max(p,q)$. Par Q10, la somme de ces majorants vaut $\mathrm{dist}(b,c)\le k$. En particulier chaque $h$ est autorisé. On obtient bien un $k$-script de `c$` vers `b$`.

**Réciproque.** Un tel script donne une suite d'éditions de même coût en décomposant chaque `h-ins-puis-id` en $h$ insertions suivies d'une identité. Effaçons toutes les occurrences de `$` dans chaque mot intermédiaire. Chaque édition devient au plus une édition ordinaire, car une substitution faisant intervenir `$` devient une insertion ou une suppression. On passe ainsi de $c$ à $b$ en au plus $k$ éditions. Par symétrie, $\boxed{\mathrm{dist}(b,c)\le k}$.

### Q24
#### Solution
On écrit le mot prolongé `b$` sous la forme $p\,s$. Pour $0 \le j < n$, les complétions possibles de $\tau$ en lisant le symbole $c_{j+1}$ sont les suivantes.

- `suppr` : toujours possible si $\kappa + 1 \le k$ ; le préfixe atteint reste $p$ ;
- `subs` : si $s$ commence par un symbole $y \ne c_{j+1}$, possible si $\kappa + 1 \le k$ ; le préfixe atteint est $p\,y$ ;
- `h-ins-puis-id` : pour toute factorisation $s = u\,c_{j+1}\,v$ avec $|u| = h$ (c'est-à-dire pour toute occurrence de $c_{j+1}$ dans $s$), possible si $\kappa + h \le k$ ; le préfixe atteint est $p\,u\,c_{j+1}$.

Chacune de ces complétions donne bien un $k$-script depuis $\mathrm{pref}_{j+1}(c)$ vers un préfixe de `b$`. En particulier, `subs` peut produire le terminateur si `$` est le seul symbole qui reste dans $s$.

### Q25
#### Solution
Pour $j=n$, on lit le dernier symbole `$` de `c$` et le facteur $\beta_{n+1}$ doit être exactement $s$.

- **Si $s=\varepsilon$**, seule `suppr` convient, à condition que $\kappa+1\le k$. Par exemple, pour $b=\varepsilon$ et $c=\mathtt{a}$ avec $k=2$, la substitution de `a` par `$` produit déjà tout `b$` au coût 1. On peut alors supprimer le terminateur de `c$`.
- **Si $s$ est non vide**, il s'écrit `u$`. Seule `h-ins-puis-id` convient avec $h=|u|$ et $\kappa+h\le k$. La suppression ne produirait rien et la substitution produirait un symbole différent de `$`. Si $s$ se réduit à `$`, on a $h=0$.

### Q26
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

### Q27
#### Solution
On associe à chaque nœud du trie l'**ensemble des états accessibles** après lecture de son préfixe. À la racine, la liste vaut `[etat_initial b k]`. Pour une arête d'étiquette $x$ issue d'un nœud portant $L$, on forme, sans doublons,

$$L'=\bigcup_{q\in L}\texttt{delta k q x}.$$

On conserve l'arête et on poursuit avec $L'$ si cet ensemble est non vide. **Cette fois, on traite aussi l'arête `$`**. La Q26 reconnaît les préfixes des mots prolongés, donc seule la lecture du terminateur permet de vérifier que le mot entier est à distance au plus $k$ de $b$.

**Complexité.** Il y a $m+2$ suffixes de `b$`, suffixe vide compris, et $k+1$ coûts possibles. On dédoublonne les successeurs dans un tableau booléen indexé par la longueur du suffixe et le coût. On conserve cette longueur avec chaque état lors du parcours. Une suppression la conserve, une substitution la diminue de 1 et `h-ins-puis-id` la diminue de $h+1$. On peut donc marquer chaque successeur en temps constant lors de sa production.

Le parcours `scan` examine au plus $\min(m+1,k+1)$ positions utiles par état, puis s'arrête au plus tard à la position suivante. En comptant l'initialisation du tableau par arête et celle de l'état initial, on obtient le majorant

$$\boxed{O\bigl(m+1+|t|\,(m+2)(k+1)\min(m+1,k+1)\bigr)}$$

Pour $b$ et $k$ fixés, on obtient donc un coût en $O(1+|t|)$.

**Intérêt de l'adaptation.** La construction générale par sous-ensembles donne $2^{|Q|}$ états potentiels. Préparer toute la table risque donc de coûter un temps et un espace exponentiels, même si le filtrage ultérieur est linéaire. Ici, seuls les ensembles rencontrés dans le trie sont calculés, avec un coût total polynomial.

## Bilan

- **Section 1** : `mystere` calcule le minimum d'une liste d'entiers en $\max(0,n-1)$ appels récursifs terminaux (Q1–Q3), espace $O(n)$ optimal (Q4). Distance de Levenshtein : $d_{i,0}=i$, $d_{0,j}=j$, récurrence à trois termes (Q5–Q6), calcul par mémoïsation en $O((m+1)(n+1))$ (Q7–Q9). Tout alignement optimal se décompose en blocs entre symboles identiques appariés, avec $k = \sum_i \max(|b_i|,|c_i|)$ (Q10).
- **Section 2** : trie persistant `Node of trie char_map` ; `trie_mem`, `trie_add`, `trie_trim` (élagage) ; un seul exemplaire de `trie_vide` partagé par toutes les arêtes terminales (Q17). Filtrage par automate déterministe en $O(1+|t|)$ (Q21–Q22). Pour $k$ fixé, la liste des voisins à distance $\le k$ compte $O(m^k)$ mots et se filtre en $O(m^{k+1})$ (Q19).
- **Section 3** — La condition $\mathrm{dist}(b,c)\le k$ équivaut à l'existence d'un $k$-script de `c$` vers `b$` (Q23). Les transitions se lisent sur le suffixe de `b$` restant à produire (Q24–Q25). L'automate à états $(s,\kappa)$ (Q26) permet un filtrage en $O(1+|t|)$ à mot brouillé et seuil fixés, sans déterminisation préalable (Q27).
