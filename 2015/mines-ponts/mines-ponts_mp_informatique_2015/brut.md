# Mines-Ponts MP — Informatique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le problème « Automates d’arbre » comporte 32 questions en 3 heures. Il compare les automates qui distribuent des états de la racine vers les fils et ceux qui calculent les états possibles de la racine à partir des sous-arbres. Il aboutit à la déterminisation des automates ascendants, aux propriétés de clôture des langages rationnels d’arbres et à un exemple de langage non rationnel.

Les fonctions utilisent les types du sujet et les primitives Caml sur les vecteurs, `vect_length` et `make_vect`. Une liste représentant un ensemble est sans doublon. Pour les complexités, un test d’égalité entre éléments est compté à coût constant. On note $N_i(g,d)$ un arbre de racine étiquetée $\alpha_i$, de sous-arbres gauche $g$ et droit $d$, et $f_i=N_i(\varepsilon,\varepsilon)$ une feuille.

## Partie I — Fonctions utilitaires

### Q1
#### Solution

```ocaml
let rec contient li x =
  match li with
  | [] -> false
  | y :: ys -> if x = y then true else contient ys x;;
```

Pour une liste de longueur $n$, il y a au plus $n$ comparaisons. **Temps dans le pire cas : $O(1+n)$.**

### Q2
#### Solution

```ocaml
let rec union l1 l2 =
  match (l1, l2) with
  | ([], _) -> l2
  | (_, []) -> l1
  | (x :: xs, _) ->
      if contient l2 x then union xs l2
      else x :: union xs l2;;
```

On ajoute à `l2` exactement les éléments de `l1` qui n’y figurent pas. Pour des longueurs $n$ et $p$, **le temps est $O(1+np)$** : si l’une des listes est vide, le retour est immédiat.

### Q3
#### Solution

```ocaml
let rec fusion = function
  | [] -> []
  | l :: suite -> union l (fusion suite);;
```

L’union du suffixe situé après $l_i$ contient au plus $\sum_{j>i}|l_j|$ éléments. Le coût des comparaisons est donc majoré, à un facteur constant près, par $\sum_{i<j}|l_i||l_j|$, qui est au plus $L^2$. Avec le parcours des $k$ listes, **le temps est $O(1+k+L^2)$**, donc **$O(1+L^2)$ si les listes intérieures sont non vides**. Sans borne sur le nombre de listes vides, il n’y a pas de majoration du temps en fonction de $L$ seul.

### Q4
#### Solution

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

Pour des longueurs $n$ et $p$, la fonction construit exactement $np$ couples. **Temps : $O(1+np)$.**

## Partie II — Arbres binaires étiquetés

### Q5
#### Solution

```ocaml
let arbre x ag ad =
  Noeud { etiquette = x; gauche = ag; droit = ad };;
```

### Q6
#### Solution

```ocaml
let rec taille_arbre = function
  | Vide -> 0
  | Noeud u -> 1 + taille_arbre u.gauche + taille_arbre u.droit;;
```

## Partie III — Langages d’arbres

### Q7
#### Solution

Notons $G_i$ un arbre à deux nœuds dont l’unique arête va vers la gauche, $D_i$ son analogue à droite, et $B_i$ une racine avec deux feuilles. Dans chacun de ces arbres, toutes les étiquettes valent $\alpha_i$.

| Langage | Appartient au langage | N’appartient pas au langage |
|---|---|---|
| $L_0$ | $G_0$ | $G_1$ |
| $L_{\mathrm{complet}}$ | $B_1$ | $G_1$ |
| $L_{\text{chaîne}}$ | $G_1$ | $D_1$ |
| $L_{\mathrm{impartial}}$ | $B_1$ | $D_1$ |

### Q8
#### Solution

Dans un arbre complet, chaque nœud contribue soit un fils de chaque côté, soit aucun fils. En sommant, on obtient autant de fils gauches que de fils droits. L’arbre vide est également impartial.

Inversement, prenons une racine qui a pour seul fils un fils gauche, lequel a pour seul fils un fils droit. Cet arbre a un fils de chaque côté au total, mais sa racine a exactement un fils. Ainsi **$L_{\mathrm{complet}}\subsetneq L_{\mathrm{impartial}}$**.

### Q9
#### Solution

Tout nœud autre que la racine est compté exactement une fois comme fils. Si un arbre non vide est impartial et a $h$ fils gauches, il a donc **$1+2h$ nœuds**, nombre impair.

## Partie IV — Automates d’arbres descendants déterministes

### Q10
#### Solution

Prenons **$Q=\{c,v,p\}$, état initial $c$, états finals $F=\{c,v\}$**, avec les transitions suivantes pour toute lettre $\alpha$ :

| État $q$ | $\delta(q,\alpha)$ |
|---|---|
| $c$ | $(c,v)$ |
| $v$ | $(p,p)$ |
| $p$ | $(p,p)$ |

### Q11
#### Solution

Supposons qu’un tel automate reconnaisse $L_0$. Écrivons $\delta(q_0,\alpha_1)=(g,d)$. L’arbre $N_1(f_0,\varepsilon)$ est reconnu, donc $d\in F$. L’arbre $N_1(\varepsilon,f_0)$ est également reconnu, donc $g\in F$. La même transition accepte alors $f_1$, dont les deux sous-arbres sont vides. Or $f_1$ ne contient aucun $\alpha_0$. **Aucun automate descendant déterministe ne reconnaît $L_0$.**

### Q12
#### Solution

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

### Q13
#### Solution

```ocaml
let evalue_desc add t = applique_desc add 0 t;;
```

## Partie V — Automates descendants et langages rationnels de mots

### Q14
#### Solution

Notons $v$ le nouvel état final et $p$ le nouvel état non final de la construction. Depuis $p$, aucun arbre n’est accepté : l’arbre vide échoue et toute descente dans un arbre fini non vide finit par transmettre $p$ à un sous-arbre vide. Depuis $v$, seul l’arbre vide est accepté, puisque tout nœud transmettrait $p$ aux deux fils.

Depuis un état de $Q$, le fils gauche reçoit un état de $Q$ et le fils droit reçoit $v$. Par conséquent tout arbre accepté est une chaîne. Sur la chaîne d’un mot $x$, les sous-arbres droits vides sont tous acceptés depuis $v$. Le dernier sous-arbre gauche vide reçoit l’état atteint dans l’automate de mots après lecture de $x$ ; le test final réussit exactement si $x\in L$. Pour le mot vide, le test dans les deux automates est $q_0\in F$. **Le langage reconnu est $\text{chaîne}(L)$.**

### Q15
#### Solution

Soit $(Q,q_0,F,\delta)$ un automate descendant déterministe reconnaissant $\text{chaîne}(L)$. Construisons un automate de mots d’états $Q\cup\{\bot\}$, d’état initial $q_0$ et de finals $F$, où $\bot$ est un nouveau puits non final. Depuis $q\in Q$, pour $\delta(q,\alpha)=(g,d)$, posons

$$
\tau(q,\alpha)=
\begin{cases}
g & \text{si } d\in F,\\
\bot & \text{sinon}.
\end{cases}
$$

Depuis $\bot$, toute lettre ramène en $\bot$. Sur un mot, cette simulation suit la descente à gauche et vérifie à chaque lettre le test du sous-arbre droit vide. Le test final du mot vérifie celui du dernier sous-arbre gauche vide ; pour le mot vide, il teste directement $q_0$. Ainsi le mot est accepté exactement si sa chaîne l’est. Comme la chaîne détermine son mot, **l’automate de mots reconnaît $L$, qui est rationnel.**

### Q16
#### Solution

Les $k+1$ préfixes $\alpha_0^i$, pour $0\le i\le k$, conduisent à deux états égaux pour des indices $i<j$. Dans le calcul acceptant sur $\alpha_0^k\alpha_1^k$, on peut donc supprimer les $j-i$ lettres comprises entre ces deux positions sans changer l’état final. L’automate accepte alors $\alpha_0^{k-(j-i)}\alpha_1^k$, qui a strictement moins de $\alpha_0$ que de $\alpha_1$. C’est contradictoire.

**$L_{\mathrm{égal}}$ n’est pas rationnel ; par Q15, $\text{chaîne}(L_{\mathrm{égal}})$ n’est reconnu par aucun automate descendant déterministe.**

## Partie VI — Automates d’arbres ascendants

### Q17
#### Solution

L’état calculé sur un sous-arbre est $q_1$ exactement si ce sous-arbre contient un $\alpha_0$. En effet, le vide fournit $q_0$. Sur un nœud étiqueté $\alpha_0$, la table donne toujours $q_1$ ; sur $\alpha_1$, elle donne $q_1$ exactement si l’un des fils fournit $q_1$. L’assertion suit par induction structurelle. Comme seul $q_1$ est final, **$L(A^\uparrow_0)=L_0$.**

### Q18
#### Solution

Pour $A^\downarrow=(Q,q_0,F,\delta)$, prenons l’automate ascendant d’états $Q$, d’initiaux $F$, de finals $\{q_0\}$, avec

$$
\Delta(g,d,\alpha)=\{q\in Q:\delta(q,\alpha)=(g,d)\}.
$$

Sur un arbre non vide, les deux définitions imposent les mêmes contraintes aux états des nœuds : même relation entre un parent et ses fils, même état $q_0$ à la racine, mêmes états autorisés $F$ pour les sous-arbres absents. Sur le vide, le test ascendant est $F\cap\{q_0\}\ne\varnothing$, soit le test descendant. Les langages coïncident ; **le langage de $A^\downarrow$ est rationnel.**

### Q19
#### Solution

```ocaml
let nombre_etats_asc aa = vect_length aa.finals_asc;;
```

### Q20
#### Solution

```ocaml
let nombre_symboles_asc aa =
  vect_length (aa.transitions_asc.(0).(0));;
```

Le couple d’indices $(0,0)$ existe puisque $Q$ est non vide.

### Q21
#### Solution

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

Les choix d’états dans les deux sous-arbres sont indépendants ; `monte` réunit sans doublon les sorties de tous les couples possibles.

### Q22
#### Solution

```ocaml
let rec existe pred = function
  | [] -> false
  | x :: xs -> if pred x then true else existe pred xs;;

let evalue_asc aa t =
  existe (fun q -> aa.finals_asc.(q)) (applique_asc aa t);;
```

### Q23
#### Solution

Un automate ascendant déterministe est en particulier ascendant, donc son langage est rationnel. Réciproquement, soit $A=(Q,I,F,\Delta)$ un automate ascendant. Prenons pour états les éléments de $\mathcal P(Q)$, **pour ensemble d’initiaux $\{I\}$**, et pour finals les parties rencontrant $F$. Posons

$$
U(P,R,\alpha)=\bigcup_{(g,d)\in P\times R}\Delta(g,d,\alpha).
$$

La nouvelle transition est **$\Delta_D(P,R,\alpha)=\{U(P,R,\alpha)\}$**. Cette sortie est un singleton, même si son élément est la partie vide. L’automate fini ainsi construit est déterministe.

Par induction structurelle, son unique état calculé sur un arbre est l’ensemble des états possibles de l’ancien automate : c’est $I$ sur le vide, et la formule de $U$ réalise le pas d’induction. Cet état est final exactement si l’ancien automate peut accepter. **Les deux automates reconnaissent le même langage.**

### Q24
#### Solution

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

Le code de $P$ est $\sum_{i\in P}2^i$. L’unicité du développement binaire donne la bijection demandée ; le décodage restitue la partie en ordre croissant. On suppose les entiers nécessaires représentables.

### Q25
#### Solution

Pour les dimensions strictement positives utilisées ici, définissons deux constructeurs de vecteurs.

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

La table a $2^n$ indices possibles dans chacune de ses deux premières dimensions. Chaque case contient le singleton prescrit en Q23.

### Q26
#### Solution

Par Q23, on peut partir d’un automate ascendant déterministe. Tout arbre, y compris le vide, y fournit un unique état. En remplaçant les finals $F$ par $Q\setminus F$, sans changer l’initial ni les transitions, on accepte exactement les arbres auparavant refusés. **$T^\Sigma\setminus L$ est rationnel.**

### Q27
#### Solution

```ocaml
let complementaire_asc aa =
  let ad = determinise_asc aa in
  { initiaux_asc = ad.initiaux_asc;
    finals_asc = tabule (nombre_etats_asc ad)
                   (fun q -> not (ad.finals_asc.(q)));
    transitions_asc = ad.transitions_asc };;
```

### Q28
#### Solution

Prenons deux automates ascendants sur $\Sigma$ et rendons disjoints leurs ensembles d’états en marquant chaque état par son automate d’origine. Réunissons les ensembles d’initiaux, puis les ensembles de finals. Pour deux états fils d’une même composante, utilisons sa transition avec des sorties dans cette composante ; pour un couple mixte, la sortie est vide.

Tout calcul acceptant non vide utilise une seule composante : l’état de la racine impose la composante des deux états fils, et ainsi de suite. Réciproquement, tout calcul acceptant dans une composante subsiste. Le vide est accepté si et seulement si un état est à la fois initial et final dans l’une des composantes. **Cet automate reconnaît $L_1\cup L_2$, qui est donc rationnel.**

### Q29
#### Solution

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

### Q30
#### Solution

Pour deux automates ascendants $A_i=(Q_i,I_i,F_i,\Delta_i)$, utilisons les états $Q_1\times Q_2$, les initiaux $I_1\times I_2$ et les finals $F_1\times F_2$. La transition est

$$
\Delta((g_1,g_2),(d_1,d_2),\alpha)
=\Delta_1(g_1,d_1,\alpha)\times\Delta_2(g_2,d_2,\alpha).
$$

Un calcul acceptant se projette en deux calculs acceptants. Réciproquement, deux calculs acceptants sur le même arbre se combinent nœud par nœud, en appariant aussi les états choisis pour les fils absents. Sur le vide, un couple à la fois initial et final existe exactement si chacune des deux composantes possède un état initial et final. **Le produit reconnaît $L_1\cap L_2$, qui est rationnel.**

### Q31
#### Solution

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

### Q32
#### Solution

Supposons $L_{\mathrm{impartial}}$ reconnu par un automate ascendant déterministe, ce que Q23 permettrait s’il était rationnel. Pour $i\ge 1$, soient $U_i$ une chaîne de $i$ nœuds vers la gauche et $V_i$ une chaîne de $i$ nœuds vers la droite, toutes les étiquettes valant $\alpha_1$. L’arbre $N_1(U_i,V_j)$ a exactement $i$ fils gauches et $j$ fils droits, en comptant les deux fils de sa racine.

Comme il y a un nombre fini d’états, $U_i$ et $U_j$ fournissent le même état pour deux indices $i<j$. Alors $N_1(U_i,V_i)$ et $N_1(U_j,V_i)$ fournissent le même état à la racine. Or le premier est impartial et le second ne l’est pas. Cette contradiction prouve que **$L_{\mathrm{impartial}}$ n’est pas rationnel**, sans utiliser de propriété de clôture.

## Bilan

Sur les chaînes, la reconnaissance descendante déterministe correspond exactement à la rationalité du langage de mots. Sur les arbres quelconques, elle est strictement moins expressive que la reconnaissance ascendante, comme le montre $L_0$. Les langages rationnels d’arbres sont stables par complémentation, union et intersection ; l’égalité de deux nombres non bornés de fils, à gauche et à droite, échappe en revanche aux automates finis.
