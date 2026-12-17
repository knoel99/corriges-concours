# Mines-Ponts MP — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/708b07fb3326794d1b5020097fe347b363737981#diff-6b479630b85577feaa740aea66c212609e5cf87cf871c8dbbbbff7fa3504c786) |

## Présentation du sujet

Le problème porte sur la résolution du hanjie. Les 27 questions passent de la logique propositionnelle (Q1 à Q6) à une recherche par retour sur trace en OCaml (Q7 à Q15), puis au calcul des couleurs forcées dans une rangée par parcours d'automate (Q16 à Q27). On note $N$ le noir, $B$ le blanc et $I$ une couleur inconnue.

## Partie I — Hanjie et calcul de vérité

### Q1
#### Solution

La seconde ligne doit contenir deux cases noires isolées sur trois cases : ses deux extrémités sont donc noires et son milieu blanc. La première colonne est entièrement noire, d'après son indication $[2]$. Le bloc de deux cases noires de la première ligne commence donc à gauche : le milieu est noir et la dernière case blanche.

Toutes les cases sont imposées. Les deux dernières colonnes contiennent bien une case noire chacune. **Il y a donc exactement une solution**, donnée ligne par ligne par :

$$
\begin{pmatrix}
N&N&B\\
N&B&N
\end{pmatrix}.
$$

### Q2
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

Dans les deux cas vrais, $x_1$ est vrai et exactement une des extrémités est vraie. Une forme normale conjonctive est donc :

$$\boxed{\varphi=x_1\land\bigl((x_0\lor x_2)\land(\neg x_0\lor\neg x_2)\bigr).}$$

### Q3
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

L'indication $[1]$ impose au moins une case noire et interdit qu'elles soient toutes deux noires :

$$\boxed{\psi=(x_1\lor x_4)\land(\neg x_1\lor\neg x_4).}$$

### Q4
#### Solution

Avec le parenthésage de Q2, $x_1$ est le premier opérande de la conjonction principale. L'arbre est :

$$
\frac{\overline{\varphi\vdash\varphi}\;(\mathrm{ax})}
     {\varphi\vdash x_1}\;(\land e).
$$

### Q5
#### Solution

Notons $\Gamma=\{\psi,x_1\}$, $u=\neg x_1$ et $v=\neg x_4$. Les traits au-dessus des feuilles signalent les axiomes. L'élimination de la disjonction donne l'arbre :

$$
\frac{
 \dfrac{\overline{\Gamma\vdash\psi}}{\Gamma\vdash u\lor v}\;(\land e)
 \qquad
 \dfrac{\overline{\Gamma,u\vdash x_1}\qquad\overline{\Gamma,u\vdash u}}
       {\Gamma,u\vdash v}\;(\neg e)
 \qquad
 \overline{\Gamma,v\vdash v}
}{\Gamma\vdash v}\;(\lor e).
$$

Dans la branche d'hypothèse $u$, la contradiction porte sur $x_1$ ; la règle $(\neg e)$ de l'annexe permet alors de conclure $v$.

### Q6
#### Solution

Prenons $x_0=\mathrm F$, $x_1=\mathrm V$, $x_2=\mathrm V$ et $x_5=\mathrm F$. La première ligne vérifie $\varphi$.

Le couple $(x_2,x_5)$ vérifie $\psi'$, tandis que $\neg x_2$ est faux. Les autres variables sont indifférentes.

Ainsi $(\varphi\land\psi')\to\neg x_2$ n'est pas valide. Par correction de la déduction naturelle, **il n'existe pas d'arbre de preuve de cette formule sans hypothèse**.

## Partie II — Cadre de résolution systématique du hanjie

### 2.1. Le hanjie

### Q7
#### Solution

```ocaml
let est_connu (c:couleur) : bool =
  match c with
  | N -> true
  | B -> true
  | I -> false
```

### Q8
#### Solution

```ocaml
let get (p:presolution) (z:int) : couleur =
  p.(z / n).(z mod n)
```

### Q9
#### Solution

```ocaml
let set (p:presolution) (z:int) (c:couleur) : presolution =
  let p' = Array.map Array.copy p in
  p'.(z / n).(z mod n) <- c;
  p'
```

`Array.map` crée le tableau extérieur et `Array.copy` crée un nouveau tableau pour chaque ligne. Les couleurs ne contiennent pas de donnée mutable.

### Q10
#### Solution

Une valeur est **immuable** si son contenu ne peut pas être modifié après sa création. Ici, par l'interface imposée, une affectation de couleur produit une nouvelle présolution sans changer l'ancienne. On peut donc essayer deux branches de recherche issues de la même présolution **sans devoir annuler les modifications** de la première.

### Q11
#### Solution

```ocaml
let est_complete_lig (p:presolution) (x:int) : bool =
  let rec verifie y =
    y = n ||
    (est_connu (get p (x * n + y)) && verifie (y + 1))
  in
  verifie 0
```

### Q12
#### Solution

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

`k` est la longueur du bloc noir en cours ; `acc` contient les blocs terminés dans l'ordre inverse. La fin de ligne ferme aussi le dernier bloc.

### Q13
#### Solution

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

Le court-circuit de `||` réserve le calcul de la trace aux rangées complètes.

### 2.2. Recherche de solutions

### Q14
#### Solution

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

### Q15
#### Solution

Comme `z` est le prochain numéro traité et que les numéros commencent à 0, on lit « les $z$ premières cases » dans la précondition. Avec seulement $z-1$ cases déjà connues, la case `z - 1` pourrait rester inconnue jusqu'à la fin du parcours.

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

L'invariant des appels depuis `explore p0 0` est que **toutes les cases de numéro strictement inférieur à `z` sont connues**, soit les `z` premières cases. Une extension réussie conserve ce préfixe et fixe la case `z`. À `z = m * n`, la grille est donc complète. Pour chaque couleur, le contrat de `ext` garantit qu'un échec ne supprime pas de solution et qu'une extension renvoyée conserve toutes les solutions de ce choix. On essaie l'autre couleur si **la branche entière** échoue.

## Partie III — Résolution autonome de lignes et extenseur

### Q16
#### Solution

Retirons le premier blanc après chacun des $s-1$ premiers noirs. Il reste $2s$ cases, dont $s$ noires.

Réciproquement, tout choix de $s$ places noires parmi ces $2s$ cases redonne un mot de $[w]_\tau$ en réinsérant un blanc après chaque noir sauf le dernier. Les deux opérations étant inverses, on obtient :

$$\boxed{\lvert[w]_\tau\rvert=\binom{2s}{s}.}$$

### Q17
#### Solution

Le produit désigne une concaténation par indices croissants ; $N^{t_j}$ abrège $t_j$ occurrences de $N$.

$$\boxed{e=B^*N^{t_1}\left(\prod_{j=2}^{s}BB^*N^{t_j}\right)B^*.}$$

### Q18
#### Solution

Voici le schéma de l'automate, chaque segment `N^tj` étant une chaîne de $t_j$ flèches étiquetées $N$ :

```text
→ u1 --N^t1--> v1 --B--> u2 --N^t2--> v2 ... --B--> us --N^ts--> ((vs))

Boucles étiquetées B : sur chacun des uj et sur vs.
```

L'état initial est $u_1$, l'unique état final est $v_s$. Il n'y a pas d'autre transition. En numérotant les états de gauche à droite, la chaîne principale compte $\sum_j t_j+s-1$ flèches, donc **$r=s+\sum_j t_j$ états**.

### Q19
#### Solution

L'automate de Glushkov possède un état initial supplémentaire et un état par occurrence de lettre de l'expression. Dans l'écriture de Q17, il y a $\sum_j t_j$ occurrences de $N$, deux occurrences de $B$ aux extrémités et deux par séparateur `BB*`. D'où :

$$\boxed{r_{\mathrm{Glushkov}}=1+\sum_{j=1}^s t_j+2s.}$$

**Les automates ne coïncident pas** : celui de Glushkov a $s+1$ états de plus que celui de Q18.

### Q20
#### Solution

Les cinq couches sont les intervalles d'états de $3i$ à $3i+2$, pour $i$ de 0 à 4. L'état initial est 0, le final 14. Les filtres successifs sont : les deux couleurs, $N$ seul, $B$ seul, les deux couleurs.

L'automate de départ est $0\xrightarrow{N}1\xrightarrow{B}2$, avec boucle $B$ en 0 et boucle $N$ en 2. Son déploiement est le graphe suivant.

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

Le marquage direct depuis 0 et le marquage inverse depuis 14 donnent :

$$
\begin{array}{c|c|c}
\text{Couche} & \text{Accessibles} & \text{Co-accessibles} \\
\hline
0 & 0 & 0 \\
1 & 3,4 & 3 \\
2 & 7 & 7 \\
3 & 11 & 10,11 \\
4 & 14 & 14
\end{array}
$$

### Q21
#### Solution

On emploie aussi en Q23 et Q25 l'itérateur `iter_succ`, qui appelle `f c dest` pour chaque transition issue de `q` compatible avec la case `lettre`.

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

### Q22
#### Solution

L'initialisation coûte $\Theta((n+1)r)$. Les boucles visitent $nr$ couples et effectuent au plus deux recherches de transition par couple. Un dictionnaire de transitions représente au plus une destination par couleur, sur un alphabet de taille deux : ces recherches coûtent $O(1)$. Le temps total est donc :

$$\boxed{\Theta((n+1)r).}$$

Pour $n\geq 1$, c'est $\Theta(nr)$.

### Q23
#### Solution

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

### Q24
#### Solution

Les étiquettes des chemins de l'état initial à l'état final du déploiement sont exactement les mots de $[w]_\tau$ : les filtres imposent la compatibilité avec $w$ et l'automate de Q18 impose la trace $\tau$.

Une arête du déploiement appartient à un tel chemin si et seulement si sa source est accessible et son but co-accessible. En effet, on peut alors concaténer un chemin d'accès, l'arête et un chemin vers le final ; réciproquement, tout chemin acceptant fournit ces deux chemins. Cela équivaut à la conservation de l'arête par émondage.

Ainsi, pour chaque position $i$, les couleurs $H_i$ des arêtes conservées sont exactement les couleurs $E_i$ réalisées par les complétions. **Comme $H_i=E_i$, le mot projeté est la plus grande extension commune.**

### Q25
#### Solution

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

Sous l'hypothèse d'existence d'un chemin acceptant, celui-ci traverse toutes les couches ; le dernier cas du filtrage est donc impossible.

### Q26
#### Solution

Les deux marquages et la collecte des couleurs prennent au total $\Theta((n+1)r)$ opérations. Pour l'automate de Q18, toute rangée réalisable a au moins $r-1$ lettres, longueur de la chaîne principale. La projection est donc au plus quadratique en $n$ sur ces rangées.

Dans la famille de Q16, $r=2s$ et $n=3s-1$ : **la projection coûte $\Theta(s^2)$**. En revanche, toute énumération intégrale visite au moins une fois chacun des $\binom{2s}{s}$ mots. La formule de Stirling donne :

$$\boxed{\binom{2s}{s}\underset{s\to\infty}{\sim}\frac{4^s}{\sqrt{\pi s}}.}$$

L'énumération est donc **exponentielle** sur cette famille ; lire intégralement chaque mot explicite coûte même $\Theta\bigl(n\binom{2s}{s}\bigr)$.

### Q27
#### Solution

**Stratégie.** Refuser d'écraser une couleur connue différente de `c`. Après la fixation de `z`, traiter toutes les lignes puis toutes les colonnes en transmettant chaque nouvelle grille au traitement suivant. Un `None` arrête le calcul. Recommencer un balayage complet tant que des cases ont changé.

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

Tout balayage qui progresse diminue le nombre de $I$, d'où la terminaison. Une solution complète compatible avec la fixation de `z` est préservée par chaque projection, car ses couleurs appartiennent aux possibilités de chaque rangée traitée. Un échec exclut donc toute telle solution. À la stabilisation, toutes les rangées ont une complétion locale, donc toute rangée complète a la trace demandée. **La présolution renvoyée est une extension admissible, étendue par toute solution du choix effectué**, comme l'exige le contrat.

## Bilan

L'extenseur trivial ne teste les traces qu'une fois les rangées complètes. Le déploiement de l'automate permet au contraire de déterminer toutes les couleurs imposées par une rangée partielle en temps $\Theta((n+1)r)$. La propagation alterne ces déductions locales ; le retour sur trace traite les choix qui subsistent.
