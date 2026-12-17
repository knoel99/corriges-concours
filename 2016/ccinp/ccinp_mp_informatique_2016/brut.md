# CCINP MP — Informatique 2016 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière MP, session 2016 (MPIN007, jeudi 5 mai 2016, 14 h – 18 h, calculatrices interdites). Les deux parties sont indépendantes ; le sujet compte **30 questions** :

- **Partie I — Logique et calcul des propositions** (questions I.1 à I.11 du sujet, notées Q1 à Q11 ci-dessous) : logique propositionnelle tri-valuée (VRAI = J, FAUX = K, INDÉTERMINÉ = ?) ; tables de ¬, ∧, ∨ et de l'implication → ; tautologies ; un second opérateur d'implication Ñ ; représentation des formules en CaML (`FormuleLogique`) et lecture d'une formule à voix haute.
- **Partie II — Algorithmique et programmation** (questions II.1 à II.19, notées Q12 à Q30) : réseaux de transport, flots, s,t-coupes ; algorithme de Ford–Fulkerson ; graphe des résidus et algorithme d'étiquetage ; égalité flot maximal = coupe minimale ; application au couplage maximum d'un graphe biparti, avec implémentation récursive en CaML.

**Limite de la source** : le sujet a été extrait en texte brut ; la figure du réseau G de la question II.3 (Q14 ci-dessous) est illisible dans cette extraction. La méthode et la forme de la déclaration de G sont données, mais les valeurs numériques de sa matrice d'adjacence ne sont pas reproduites (aucune valeur inventée) ; cette limite est signalée dans la revue.

## Partie I — Logique et calcul des propositions

### Q1
#### Solution
(I.1) Soit $f$ la tri-valuation définie par $f(A) = ?$. D'après la table (d), $\lnot A$ vaut $?$, et d'après la table (b) :

$$f(A \lor \lnot A) = ? \lor ? = ? \neq J$$

La formule $A \lor \lnot A$ n'est pas satisfaite par $f$ :

$$\boxed{\text{$A \lor \lnot A$ n'est pas une tautologie}}$$

### Q2
#### Solution
(I.2) La colonne $A \to A$ de la table (c) donne $J \to J = J$, $K \to K = J$ et $? \to ? = J$ : la formule $A \to A$ vaut $J$ pour toute tri-valuation.

$$\boxed{\models A \to A}$$

(On peut aussi citer $A \to (B \to A)$, ou $\lnot(A \land \lnot A) \to (A \to A)$, etc.)

### Q3
#### Solution
(I.3) Avec $J = 1$, $K = 0$ et $? = 0{,}5$, les neuf lignes des tables (a) et (b) coïncident avec $\min$ et $\max$ :

$$\boxed{A \land B = \min(A,B)}$$

$$\boxed{A \lor B = \max(A,B)}$$

On lit de plus $\lnot A = 1 - A$ et $A \to B = \min(1,\, 1 - A + B)$.

### Q4
#### Solution
(I.4) En logique classique, $\lnot A \lor B \equiv A \to B$. Ici :

$$\lnot A \lor B = \max(1 - A,\, B)$$

$$A \to B = \min(1,\, 1 - A + B)$$

Ces deux tables diffèrent : pour $A = B = ?$, on a $\lnot A \lor B = ? \lor ? = ?$ tandis que $A \to B = \min(1,1) = J$. Les deux propositions **ne sont pas équivalentes** dans la logique tri-valuée (seule la case $A = B = ?$ diffère).

$$\boxed{\lnot A \lor B \not\equiv A \to B \text{ (contre-exemple } A = B = ?\text{)}}$$

### Q5
#### Solution
(I.5) Dressons les deux tables de vérité :

| $A$ | $B$ | $A \to B$ | $\lnot B \to \lnot A$ |
|---|---|---|---|
| J | J | J | J |
| J | K | K | K |
| J | ? | ? | ? |
| K | J | J | J |
| K | K | J | J |
| K | ? | J | J |
| ? | J | J | J |
| ? | K | ? | ? |
| ? | ? | J | J |

Les deux colonnes sont identiques (cela vient de $\lnot B \to \lnot A = \min(1, 1 - \lnot B + \lnot A) = \min(1, 1 - A + B) = A \to B$) :

$$\boxed{\lnot B \to \lnot A \equiv A \to B \text{ : oui, équivalentes (contraposition valide)}}$$

### Q6
#### Solution
(I.6) Table de $\varphi = ((A \to B) \land ((\lnot A) \to B)) \to B$ :

| $A$ | $B$ | $A \to B$ | $\lnot A \to B$ | $(A\to B)\land(\lnot A\to B)$ | $\varphi$ |
|---|---|---|---|---|---|
| J | J | J | J | J | J |
| J | K | K | J | K | J |
| J | ? | ? | J | ? | J |
| K | J | J | J | J | J |
| K | K | J | K | K | J |
| K | ? | J | ? | ? | J |
| ? | J | J | J | J | J |
| ? | K | ? | ? | ? | ? |
| ? | ? | J | J | J | ? |

La formule vaut $?$ pour $(A,B) = (?,K)$ et $(A,B) = (?,?)$ :

$$\boxed{\text{$\varphi$ n'est pas une tautologie}}$$

### Q7
#### Solution
(I.7) Colonne $A Ñ B$ de la table de Ñ pour $A = B$ : $J Ñ J = J$, $K Ñ K = J$, mais $? Ñ ? = ?$. Donc :

$$\boxed{\text{$A Ñ A$ n'est pas une tautologie (elle vaut $?$ pour $A = ?$)}}$$

### Q8
#### Solution
(I.8) Soit $\varphi$ une formule quelconque construite **uniquement** avec l'opérateur Ñ, et soit $f$ la tri-valuation qui donne $?$ à toutes les variables. Montrons par récurrence sur la structure de $\varphi$ que $f(\varphi) = ?$ : c'est vrai pour une variable, et si $f(A) = f(B) = ?$ alors $f(A Ñ B) = ? Ñ ? = ?$. Ainsi :

$$f(\varphi) = ? \neq J$$

aucune formule en Ñ uniquement n'est une tautologie.

$$\boxed{\text{Il n'existe aucune tautologie dans le langage réduit à } Ñ}$$

### Q9
#### Solution
(I.9) D'après Q8, $\models A Ñ B$ est **toujours fausse**. Or ${A} \models B$ peut être vraie : par exemple $B = A$, car toute tri-valuation qui satisfait $A$ satisfait $A$. Pour $B = A$, l'équivalence annoncée s'écrit « vrai $\Leftrightarrow$ faux », qui est fausse. La proposition n'est donc pas une tautologie :

$$\boxed{\text{Non : } ({A} \models B) \not\Leftrightarrow (\models A Ñ B) \text{ en général (théorème de déduction faux pour } Ñ\text{)}}$$

### Q10
#### Solution
(I.10) La formule $((A \to B) \land ((\lnot A) \to B)) \to B$ s'écrit en CaML :

```ocaml
let phi =
  Implique (Et (Implique (Var "A", Var "B"),
                Implique (Non (Var "A"), Var "B")),
           Var "B")
```

### Q11
#### Solution
(I.11) Fonction récursive, avec parenthésage des sous-formules composées (pour que la lecture soit non ambiguë) :

```ocaml
let rec lectureFormule f =
  match f with
  | Vrai -> "vrai"
  | Faux -> "faux"
  | Indétermine -> "indéterminé"
  | Var s -> s
  | Non a -> "non " ^ lectureFormule a
  | Et (a, b) -> lectureFormule a ^ " et " ^ lectureFormule b
  | Ou (a, b) -> lectureFormule a ^ " ou " ^ lectureFormule b
  | Implique (a, b) -> lectureFormule a ^ " implique " ^ lectureFormule b

(* avec parenthèses autour des opérandes composés *)
let rec lecture f =
  let lit g = match g with
    | Et _ | Ou _ | Implique _ -> "(" ^ lectureFormule g ^ ")"
    | _ -> lectureFormule g
  in
  match f with
  | Non a -> "non " ^ lit a
  | Et (a, b) -> lit a ^ " et " ^ lit b
  | Ou (a, b) -> lit a ^ " ou " ^ lit b
  | Implique (a, b) -> lit a ^ " implique " ^ lit b
  | _ -> lectureFormule f
```

Vérification sur l'exemple de l'énoncé : `lecture (Et (Var "A", Non (Var "B")))` renvoie bien `"A et non B"`.

## Partie II — Algorithmique et programmation

### Q12
#### Solution
(II.1) L'équation (1) exprime la **conservation du flot** (loi des nœuds) : la source $s_G$ émet la valeur $\nu$ ($B(s_G) = \nu$), le puits $t_G$ absorbe $\nu$ ($B(t_G) = -\nu$), et en tout nœud intermédiaire $u$ le flux entrant égale le flux sortant ($B(u) = 0$, ni perte ni création de matière). L'équation (2) exprime la **contrainte de capacité** : sur chaque arc $(u,v)$, le flot est positif et ne dépasse pas la capacité $0 \le x(u,v) \le c(u,v)$.

### Q13
#### Solution
(II.2) Pour tout $y$, le bilan s'écrit :

$$B(y) = \sum_{\substack{(u,v) \in E\\ u = y}} x(u,v) - \sum_{\substack{(v,u) \in E\\ u = y}} x(v,u)$$

Sommons ces égalités pour tous les $y \in S$. Comme $B(s_G) = \nu$ et $B(y) = 0$ pour $y \in S \setminus \{s_G\}$ :

$$\nu = \sum_{y \in S} B(y)$$

Un arc interne à $S$ contribue une fois $+x(u,v)$ et une fois $-x(u,v)$ : ces termes s'annulent. Il reste :

$$\nu = \sum_{\substack{u \in S\\ v \in T}} x(u,v) - \sum_{\substack{u \in T\\ v \in S}} x(u,v)$$

Le second terme est $\le 0$ car $x \ge 0$, donc :

$$\nu \le \sum_{\substack{u \in S\\ v \in T}} x(u,v)$$

Enfin $x(u,v) \le c(u,v)$ sur chaque arc, d'où :

$$\boxed{\nu \le \sum_{\substack{u \in S\\ v \in T}} c(u,v) = c(S,T)}$$

### Q14
#### Solution
(II.3) On représente le graphe par sa matrice d'adjacence des capacités ; les sommets sont numérotés de $0$ à $n-1$ :

```ocaml
type reseau_transport = {
  n : int;                (* nombre de sommets, indicés 0 .. n-1 *)
  s : int;                (* indice de la source s_G *)
  t : int;                (* indice du puits t_G *)
  a : float array array   (* a.(u).(v) = capacité c(u,v) de l'arc (u,v) *)
}

type flot = float array array   (* x.(u).(v) = flot sur l'arc (u,v) *)
```

- **Deux sommets non reliés** : par convention $a.(u).(v) = 0$. (Le graphe est symétrique et les arcs de capacité nulle sont autorisés mais non représentés.)
- **Capacité infinie** : on utilise la valeur flottante `infinity` (élément absorbant, inversible en $0$.).

Déclaration de $G$ : on crée la matrice par `Array.make_matrix n n 0.` puis on remplit, pour chaque arc $(u,v)$ de capacité $c$ lu sur la figure, `g.a.(u).(v) <- c` (et `g.a.(v).(u) <- c` par symétrie), les capacités infinies étant mises à `infinity`. **Limite** : la figure du réseau $G$ est illisible dans l'extraction texte du sujet ; les valeurs numériques de la matrice ne sont donc pas reproduites ici (voir revue) — la méthode de déclaration est celle ci-dessus.

### Q15
#### Solution
(II.4) On teste (2) sur tous les couples $(u,v)$, puis (1) via le bilan $B(u) = \sum_v x(u,v) - \sum_v x(v,u)$ :

```ocaml
let flot_admissible (g : reseau_transport) (x : flot) : bool =
  let n = g.n in
  let bilan u =
    let b = ref 0. in
    for v = 0 to n - 1 do
      b := !b +. x.(u).(v) -. x.(v).(u)
    done;
    !b
  in
  let ok = ref true in
  (* contrainte (2) : 0 <= x(u,v) <= c(u,v) pour tout arc *)
  for u = 0 to n - 1 do
    for v = 0 to n - 1 do
      if x.(u).(v) < 0. || x.(u).(v) > g.a.(u).(v) then ok := false
    done
  done;
  (* contrainte (1) : bilan nul hors s et t, et B(t) = -B(s) *)
  for u = 0 to n - 1 do
    if u <> g.s && u <> g.t && bilan u <> 0. then ok := false
  done;
  if bilan g.t <> -. bilan g.s then ok := false;
  !ok
```

### Q16
#### Solution
(II.5) Parcours en profondeur récursif, la pile mémorisant les voisins restant à explorer :

```ocaml
type 'a pile = Vide | Cellule of 'a * 'a pile

let empiler x p = Cellule (x, p)

(* chemin g u v : liste des sommets d'un chemin de u à v dans g ([] si aucun) *)
let chemin (g : reseau_transport) (u : int) (v : int) : int list =
  let n = g.n in
  let visite = Array.make n false in
  let rec dfs w =
    if w = v then Some [v]
    else begin
      visite.(w) <- true;
      let p = ref Vide in
      for y = n - 1 downto 0 do
        if g.a.(w).(y) > 0. && not visite.(y) then p := empiler y !p
      done;
      let rec explorer p =
        match p with
        | Vide -> None
        | Cellule (y, reste) ->
            if visite.(y) then explorer reste
            else
              match dfs y with
              | Some c -> Some (w :: c)
              | None -> explorer reste
      in
      explorer !p
    end
  in
  match dfs u with
  | Some c -> c
  | None -> []
```

### Q17
#### Solution
(II.6) Notons $P = (s = u_0, u_1, \dots, u_k = t)$ et $x_1$ le flot obtenu en augmentant de $\alpha$ les arcs de $P$ pris dans le sens direct et en diminuant de $\alpha$ les arcs pris dans le sens contraire. En un sommet intermédiaire $u_i$ ($0 < i < k$), exactement deux arcs de $P$ sont incidents ; dans les quatre cas (direct/direct, direct/contraire, contraire/direct, contraire/contraire), les variations $+\alpha$ et $-\alpha$ du bilan $B(u_i)$ se compensent :

$$B_1(u_i) = B(u_i) = 0$$

Aux extrémités, un seul arc de $P$ est incident, donc $B_1(s) = B(s) + \alpha = \nu + \alpha$ et $B_1(t) = B(t) - \alpha = -(\nu + \alpha)$. Les contraintes (2) sont respectées par définition de $\alpha$ (question Q18). Ainsi $x_1$ est un flot de $G$, de valeur :

$$\boxed{\nu_1 = \nu + \alpha}$$

### Q18
#### Solution
(II.7) Soit $(u,v) \in P$ :

- si $P$ emprunte $(u,v)$ **dans le sens direct**, il faut $x_1(u,v) = x(u,v) + \alpha \le c(u,v)$, donc la contribution est $\alpha \le c(u,v) - x(u,v)$ ;
- si $P$ emprunte $(u,v)$ **dans le sens contraire** (de $v$ vers $u$), il faut $x_1(u,v) = x(u,v) - \alpha \ge 0$, donc la contribution est $\alpha \le x(u,v)$.

L'augmentation maximale de $P$ est le minimum de ces quantités sur tous les arcs de $P$ :

$$\boxed{\alpha(P) = \min_{(u,v) \in P} \bigl(c(u,v) - x(u,v)\bigr) \ \text{(sens direct)}, \quad \alpha(P) = \min_{(u,v) \in P} x(u,v) \ \text{(sens contraire)}}$$

c'est-à-dire $\alpha(P) = \min$ des résidus des arcs de $P$.

### Q19
#### Solution
(II.8) Les capacités sont entières, donc à chaque itération $\alpha$ est un entier $\ge 1$ (minimum de quantités entières strictement positives sur le chemin améliorant), et la valeur $\nu$ augmente d'au moins $1$ à chaque tour. Or $\nu$ est bornée supérieurement : d'après Q13, $\nu \le c(S,T)$ pour toute coupe, et il existe une coupe de capacité finie (prendre $S$ = ensemble des sommets atteignables depuis $s_G$ par des arcs de capacité infinie ; par hypothèse $t_G \notin S$, donc tout arc de la coupe $(S, V\setminus S)$ a une capacité finie). Le nombre d'itérations est donc fini :

$$\boxed{\text{L'algorithme de Ford et Fulkerson termine (capacités entières)}}$$

### Q20
#### Solution
(II.9) Notons $C$ la borne des capacités entières. Le nombre d'itérations est au plus $\nu_{\max} \le \sum_v c(s_G, v) \le C\,(|V|-1)$. Chaque itération coûte une recherche de chemin améliorant en $O(|E|)$ et une mise à jour du flot en $O(|V|)$ (longueur du chemin $< |V|$). La complexité totale est donc :

$$\boxed{O\bigl(C\,|V|\,|E|\bigr)}$$

qui croît linéairement avec $C$ : prohibitif quand $C$ est grand, d'où les variantes (graphe des résidus, algorithme d'étiquetage).

### Q21
#### Solution
(II.10) Le graphe des résidus a les mêmes sommets que $G$ ; on le représente par la matrice de ses résidus :

```ocaml
type residu = {
  n : int;                (* mêmes sommets que le réseau : 0 .. n-1 *)
  r : float array array   (* r.(u).(v) = résidu r(u,v) *)
}
```

### Q22
#### Solution
(II.11) Par définition, $r(u,v) = c(u,v) - x(u,v) + x(v,u)$. On remplit la matrice par un double parcours récursif :

```ocaml
let graphe_residu (g : reseau_transport) (x : flot) : residu =
  let n = g.n in
  let r = Array.make_matrix n n 0. in
  let rec remplir u v =
    if u < n then
      if v < n then begin
        r.(u).(v) <- g.a.(u).(v) -. x.(u).(v) +. x.(v).(u);
        remplir u (v + 1)
      end
      else remplir (u + 1) 0
  in
  remplir 0 0;
  { n; r }
```

(le graphe étant symétrique, le cas $(v,u)$ est aussi traité quand la boucle atteint la case $(v,u)$, ce qui donne bien $r(v,u) = c(v,u) - x(v,u) + x(u,v)$).

### Q23
#### Solution
(II.12) Pour tout arc $(u,v)$ :

$$r(u,v) = c(u,v) - x(u,v) + x(v,u) \ge 0 + 0 = 0$$

car $x(u,v) \le c(u,v)$ et $x(v,u) \ge 0$ d'après les contraintes (2). Donc :

$$\boxed{\forall (u,v) \in E,\quad r(u,v) \ge 0}$$

### Q24
#### Solution
(II.13) Prenons un réseau à deux sommets $s, t$ avec $c(s,t) = 5$, $c(t,s) = 3$, et le flot $x(s,t) = 2$, $x(t,s) = 0$ (flot de valeur $\nu = 2$, admissible). Alors :

$$r(t,s) = c(t,s) - x(t,s) + x(s,t) = 3 - 0 + 2 = 5$$

$$\boxed{r(t,s) = 5 > 3 = c(t,s)}$$

Le résidu peut dépasser la capacité de l'arc : il cumule la capacité restante de l'arc et le flot annulable de l'arc inverse.

### Q25
#### Solution
(II.14) Stratégie : augmenter $x(u,v)$ seulement jusqu'à $c(u,v)$ (soit de $c(u,v) - x(u,v)$), et diminuer simultanément le flot de l'arc inverse $x(v,u)$ du complément $\alpha - (c(u,v) - x(u,v))$. Ce complément est $\le x(v,u)$ car $\alpha \le r(u,v) = c(u,v) - x(u,v) + x(v,u)$. On pose donc $x_1(u,v) = c(u,v)$ et $x_1(v,u) = x(v,u) - \alpha + c(u,v) - x(u,v) \ge 0$ : les contraintes (2) sont conservées pour les deux arcs, et la valeur du flot augmente bien de $\alpha$. **Interprétation du résidu** : $r(u,v) = c(u,v) - x(u,v) + x(v,u)$ mesure l'augmentation *nette* maximale de $u$ vers $v$, en combinant la capacité restante de $(u,v)$ et le flot annulable sur $(v,u)$. Dans l'algorithme 2, cette stratégie est réalisée par la fonction `MiseAJour` de la **phase 2**.

### Q26
#### Solution
(II.15) Si `Marque[t]` est vrai à la fin de la phase 1, c'est que $t$ a été atteint en explorant le graphe des résidus $G_r(x)$ depuis $s$ : il existe donc un **chemin améliorant** de $s_G$ à $t_G$ dans $G_r(x)$. $P$ est ce chemin, reconstruit de $t$ vers $s$ grâce au tableau `Pred`, et $\alpha = \min\{r(u,v) : (u,v) \in P\}$ est l'augmentation maximale possible le long de $P$ ; la phase 2 met alors à jour le flot de $\alpha$ le long de $P$, ce qui augmente la valeur du flot de $\alpha$.

### Q27
#### Solution
(II.16) À l'arrêt de l'algorithme 2, `Marque[t]` est faux et $S$ est l'ensemble des sommets marqués : $s_G \in S$ (toujours marqué) et $t_G \in T = V \setminus S$, donc $(S,T)$ est bien une s,t-coupe. Soit $u \in S$ et $v \in T$ : lors de la phase 1, $u$ a été exploré et tous les arcs $(u,v)$ de $G_r(x)$ de résidu $> 0$ auraient conduit à marquer $v$ ; comme $v$ n'est pas marqué :

$$r(u,v) = 0 \quad \text{pour tout } u \in S,\ v \in T$$

Or $r(u,v) = c(u,v) - x(u,v) + x(v,u) = 0$, avec $0 \le x(u,v) \le c(u,v)$ et $x(v,u) \ge 0$, force $x(v,u) = 0$ et $x(u,v) = c(u,v)$. On en déduit :

$$\text{(i)} \quad \forall (u,v) \in S \times T,\ x(u,v) = c(u,v) \quad \text{(arcs directs saturés)}$$

$$\text{(ii)} \quad \forall (u,v) \in T \times S,\ x(u,v) = 0 \quad \text{(arcs retour nuls)}$$

### Q28
#### Solution
(II.17) Reprenons le calcul de Q13 avec la coupe $(S,T)$ de Q27 :

$$\nu = \sum_{\substack{u \in S\\ v \in T}} x(u,v) - \sum_{\substack{u \in T\\ v \in S}} x(u,v)$$

D'après (i) et (ii) de Q27, le premier terme vaut $c(S,T)$ et le second vaut $0$ :

$$\boxed{\nu = c(S,T)}$$

La valeur du flot égale la capacité de la coupe $(S,T)$ : d'après la définition 9, **le flot est maximal et la coupe est minimale** (théorème flot max = coupe min).

### Q29
#### Solution
(II.18) Soit $G = (V,E)$ non orienté avec la partition $(A,B)$ de $V$. On construit le réseau de transport suivant : on ajoute une source $s$ et un puits $t$ ; pour tout $a \in A$ un arc $s \to a$ de capacité $1$ ; pour toute arête $\{a,b\} \in E$ (avec $a \in A$, $b \in B$) un arc $a \to b$ de capacité $1$ ; pour tout $b \in B$ un arc $b \to t$ de capacité $1$. Alors tout flot entier de valeur $\nu$ vaut $1$ sur exactement $\nu$ chemins $s \to a \to b \to t$, c'est-à-dire sur $\nu$ arêtes deux à deux non adjacentes de $G$ : c'est un **couplage de taille $\nu$**, et réciproquement. Le flot associé au couplage $E_1$ est $x(s,a) = x(a,b) = x(b,t) = 1$ pour chaque arête $\{a,b\} \in E_1$, et $0$ ailleurs. Ainsi :

$$\boxed{\text{couplage maximum de } G \ \Leftrightarrow \text{ flot maximum du réseau associé}}$$

### Q30
#### Solution
(II.19) On assemble les questions précédentes en une implémentation récursive : construction du réseau de couplage (Q29), graphe des résidus (Q22), recherche récursive d'un chemin améliorant dans $G_r(x)$, mise à jour récursive du flot le long du chemin (stratégie de Q25), et boucle récursive jusqu'à disparition du chemin améliorant :

```ocaml
(* Graphe biparti : sommets 0..n-1, A = {0..na-1}, B = {na..n-1}.
   adj.(u) = liste des voisins v de u. *)
type graphe = { n : int; na : int; adj : int list array }

(* Réseau de transport associé (Q29) : source n, puits n+1, capacités 1. *)
let reseau_de_couplage (g : graphe) : reseau_transport =
  let m = g.n + 2 in
  let a = Array.make_matrix m m 0. in
  for u = 0 to g.n - 1 do
    List.iter (fun v -> a.(u).(v) <- 1.; a.(v).(u) <- 1.) g.adj.(u)
  done;
  for u = 0 to g.na - 1 do a.(g.n).(u) <- 1.; a.(u).(g.n) <- 1. done;
  for v = g.na to g.n - 1 do a.(v).(g.n + 1) <- 1.; a.(g.n + 1).(v) <- 1. done;
  { n = m; s = g.n; t = g.n + 1; a }

(* Recherche récursive d'un chemin de s à t dans le graphe des résidus *)
let rec chemin_residu (r : residu) (vu : bool array) (u : int) (t : int) : int list option =
  if u = t then Some [t]
  else begin
    vu.(u) <- true;
    let rec voisin v =
      if v >= r.n then None
      else if r.r.(u).(v) > 0. && not vu.(v) then
        match chemin_residu r vu v t with
        | Some c -> Some (u :: c)
        | None -> voisin (v + 1)
      else voisin (v + 1)
    in
    voisin 0
  end

(* Mise à jour du flot le long du chemin p (stratégie de Q25) *)
let maj_flot (x : flot) (p : int list) (alpha : float) : unit =
  let rec maj = function
    | u :: v :: reste ->
        let beta = min alpha x.(v).(u) in   (* partie annulée sur l'arc inverse *)
        x.(v).(u) <- x.(v).(u) -. beta;
        x.(u).(v) <- x.(u).(v) +. (alpha -. beta);
        maj (v :: reste)
    | _ -> ()
  in
  maj p

(* Flot maximum = couplage maximum (Ford-Fulkerson récursif) *)
let couplage_maximum (g : graphe) : flot =
  let rt = reseau_de_couplage g in
  let x = Array.make_matrix rt.n rt.n 0. in
  let rec boucle () =
    let r = graphe_residu rt x in
    let vu = Array.make r.n false in
    match chemin_residu r vu rt.s rt.t with
    | None -> x
    | Some p ->
        let alpha =
          let rec min_res = function
            | u :: v :: reste -> min r.r.(u).(v) (min_res (v :: reste))
            | _ -> infinity
          in
          min_res p
        in
        maj_flot x p alpha;
        boucle ()
  in
  boucle ()

(* Arêtes du couplage : arêtes {u,v} de G telles que x.(u).(v) = 1 *)
let aretes_couplage (g : graphe) (x : flot) : (int * int) list =
  let res = ref [] in
  for u = 0 to g.n - 1 do
    List.iter (fun v -> if u < v && x.(u).(v) = 1. then res := (u, v) :: !res) g.adj.(u)
  done;
  !res
```

## Bilan

- **Partie I (logique tri-valuée)** : $\land = \min$, $\lor = \max$, $\lnot A = 1-A$ (avec $J=1$, $K=0$, $?=0{,}5$) ; l'implication (c) est celle de Łukasiewicz $\min(1, 1-A+B)$, pour laquelle $A \to A$ est une tautologie et la contraposition est valide, mais $\lnot A \lor B \not\equiv A \to B$ (cas $A=B=?$). L'opérateur Ñ (table de Kleene) fixe $?$, donc aucune tautologie en Ñ seul (Q8), ce qui invalide le théorème de déduction pour Ñ (Q9). En CaML : type somme `FormuleLogique`, traduction directe (Q10) et fonction récursive de lecture avec parenthésage (Q11).
- **Partie II (flots)** : bilan et conservation (Q12), inégalité fondamentale $\nu \le c(S,T)$ par sommation sur $S$ (Q13) ; modélisation par matrice d'adjacence, $0$ = pas d'arc, `infinity` = capacité infinie (Q14) ; test d'admissibilité (Q15) ; chemin améliorant = parcours en profondeur avec pile (Q16), augmentation de valeur $\nu + \alpha$ (Q17), $\alpha(P)$ = min des résidus (Q18) ; terminaison en capacités entières (Q19), complexité $O(C|V||E|)$ (Q20) ; graphe des résidus $r(u,v) = c(u,v) - x(u,v) + x(v,u) \ge 0$ (Q21–Q23), pouvant dépasser $c(u,v)$ par annulation du flot inverse (Q24, Q25 = `MiseAJour` phase 2) ; à l'arrêt, la coupe des sommets marqués sature les arcs directs et annule les arcs retour (Q27), d'où $\nu = c(S,T)$ : flot max = coupe min (Q28) ; couplage maximum réduit à un flot max avec source/puits et capacités 1 (Q29), implémentation récursive complète en CaML (Q30).
- **Limites** : la figure du réseau G de II.3 est illisible dans la source texte ; la déclaration numérique de G n'est pas reproduite (méthode donnée), voir revue.
