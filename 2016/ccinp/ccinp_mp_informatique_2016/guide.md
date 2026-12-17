# CCINP MP — Informatique 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière MP, session 2016 (MPIN007, jeudi 5 mai 2016, 14 h – 18 h, **calculatrices interdites**). Deux parties **indépendantes**, à traiter dans l'ordre de son choix, pour **30 questions** au total :

- **Partie I — Logique et calcul des propositions (I.1–I.11, notées Q1–Q11)** : logique propositionnelle **tri-valuée** (VRAI = J, FAUX = K, INDÉTERMINÉ = ?) ; tables de ¬, ∧, ∨ et de l'implication → ; définitions de conséquence et de tautologie ; un second opérateur d'implication Ñ ; puis programmation en CaML : type `FormuleLogique`, traduction d'une formule (Q10) et fonction récursive de « lecture » (Q11).
- **Partie II — Algorithmique et programmation (II.1–II.19, notées Q12–Q30)** : réseaux de transport, flots, bilan, s,t-coupes ; algorithme de Ford–Fulkerson et sa terminaison ; graphe des résidus et algorithme d'étiquetage (algorithme 2) ; théorème **flot max = coupe min** ; application au **couplage maximum** d'un graphe biparti, réduit à un problème de flot puis implémenté récursivement en CaML.

**Notions du programme mobilisées** : logique propositionnelle (tables de vérité, tautologie, conséquence) ; types sommes et récursivité en CaML (OCaml) ; graphes (parcours en profondeur, pile) ; algorithmique des flots (Ford–Fulkerson, résidus, coupes) ; complexité.

**Difficulté et gestion du temps** : 4 h pour 30 questions, soit ~8 min par question en moyenne. La Partie I est rapide si l'on a bien compris l'astuce numérique de Q3 (min/max) ; la Partie II enchaîne définitions et preuves courtes (Q12–Q13, Q23, Q27–Q28) et questions de programmation (Q14–Q16, Q21–Q22, Q30) qui rapportent des points sûrs. **Questions abordables à ne pas manquer** : Q1–Q3, Q7–Q8 (tables courtes), Q10–Q11 (CaML direct), Q12–Q13, Q18, Q23–Q24, Q27–Q28 (preuves courtes), Q29 (modélisation classique). Garder du temps pour Q30, qui réutilise tout le reste.

**Limite de la source** : extraction texte du sujet ; la figure du réseau G de II.3 (Q14) est illisible. Méthode et forme de la déclaration données, valeurs numériques non reproduites (rien d'inventé) ; limite signalée dans la revue.

## Partie I — Logique et calcul des propositions

**Rappel de cours.** Une tri-valuation $f : V \to \{J, K, ?\}$ s'étend aux formules ; $f$ **satisfait** $\varphi$ si $f(\varphi) = J$ (noté $f \models \varphi$). $\varphi$ est une **tautologie** si toute tri-valuation la satisfait ($\models \varphi$) ; $\varphi$ est une **conséquence** de $X$ si toute tri-valuation qui satisfait toutes les formules de $X$ satisfait $\varphi$ ($X \models \varphi$). Les tables données : $\land$, $\lor$, $\lnot$ fixent toutes $?$ ($?\land?=$, $?\lor?=$, $\lnot?=??$) ; l'implication (c) de Łukasiewicz, elle, envoie $(?,?)$ sur $J$. L'astuce de Q3 ($J=1$, $K=0$, $?=0{,}5$) ramène $\land,\lor,\lnot,\to$ à $\min,\max, 1-A, \min(1,1-A+B)$.

### Q1
> [!INDICATION]
> Pour montrer qu'une formule n'est pas une tautologie, il suffit d'exhiber une tri-valuation qui ne donne pas J.

> [!INDICATION]
> Que vaut $\lnot A$ quand $A = ?$ (table (d)), et que vaut $? \lor ?$ dans la table (b) ?

#### Solution
(I.1) Prenons $f(A) = ?$. Alors $\lnot A = ?$ (table (d)) et :

$$f(A \lor \lnot A) = ? \lor ? = ? \neq J$$

La formule n'est pas satisfaite par $f$ :

$$\boxed{\text{$A \lor \lnot A$ n'est pas une tautologie}}$$

### Q2
> [!INDICATION]
> Quelles formules simples à une seule variable valent J sur les trois valeurs J, K, ? de A ? Lire la colonne « A → A » de la table (c).

#### Solution
(I.2) Dans la table (c), $J \to J = J$, $K \to K = J$ et $? \to ? = J$ : la formule $A \to A$ vaut $J$ pour toute tri-valuation.

$$\boxed{\models A \to A}$$

(Autre exemple : $A \to (B \to A)$.)

> [!METHODE]
> En logique tri-valuée, « pas de tautologie » se montre par une seule valuation défavorable ; « tautologie » se montre en lisant la table entière (ici une seule colonne suffit).

### Q3
> [!INDICATION]
> Traduire J, K, ? en 1, 0, 0,5 et comparer chaque ligne des tables (a) et (b) à min(A,B) et max(A,B).

#### Solution
(I.3) Les neuf lignes coïncident :

$$\boxed{A \land B = \min(A,B)}$$

$$\boxed{A \lor B = \max(A,B)}$$

On en profite pour lire aussi $\lnot A = 1 - A$ et $A \to B = \min(1,\, 1 - A + B)$ (implication de Łukasiewicz).

> [!PIEGE]
> Ne pas confondre l'implication (c) et ¬A ∨ B : la première vaut J pour A = B = ?, la seconde vaut ?. C'est toute la question Q4.

### Q4
> [!INDICATION]
> En logique classique, ¬A ∨ B et A → B sont équivalentes ; en logique tri-valuée, comparer leurs tables.

> [!INDICATION]
> Exprimer ¬A ∨ B avec max et A → B avec min(1, 1−A+B) ; comparer sur les 9 cases, en particulier A = B = ?.

#### Solution
(I.4) On a $\lnot A \lor B = \max(1-A, B)$ et $A \to B = \min(1, 1-A+B)$. Pour $A = B = ?$ :

$$\lnot A \lor B = ? \lor ? = ?$$

$$A \to B = \min(1, 1) = J$$

Les deux tables diffèrent (uniquement sur cette case) :

$$\boxed{\lnot A \lor B \not\equiv A \to B \text{ dans la logique tri-valuée}}$$

### Q5
> [!INDICATION]
> Dresser la table de ¬B → ¬A et comparer case par case à celle de A → B ; on peut aussi calculer min(1, 1−¬B+¬A) en utilisant 1−¬A = A.

#### Solution
(I.5) Table comparée :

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

Les colonnes sont identiques, ce que confirme le calcul $\lnot B \to \lnot A = \min(1, 1-\lnot B + \lnot A) = \min(1, 1 - A + B) = A \to B$ :

$$\boxed{\lnot B \to \lnot A \equiv A \to B \text{ : oui, équivalentes}}$$

### Q6
> [!INDICATION]
> La proposition se lit ((A → B) ∧ ((¬A) → B)) → B : construire les colonnes intermédiaires avant la colonne finale.

> [!INDICATION]
> A → B, puis ¬A → B, puis leur conjonction (min), puis une dernière implication vers B. Conclure en lisant les cases finales.

#### Solution
(I.6) Table de $\varphi = ((A \to B) \land ((\lnot A) \to B)) \to B$ :

| $A$ | $B$ | $A \to B$ | $\lnot A \to B$ | conjonction | $\varphi$ |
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

$\varphi$ vaut $?$ pour $(A,B) = (?,K)$ et $(?,?)$ :

$$\boxed{\text{$\varphi$ n'est pas une tautologie}}$$

### Q7
> [!INDICATION]
> Lire la colonne A Ñ B de la table de Ñ lorsque A = B ; que vaut ? Ñ ? ?

#### Solution
(I.7) $J Ñ J = J$, $K Ñ K = J$, mais $? Ñ ? = ?$ :

$$\boxed{\text{$A Ñ A$ n'est pas une tautologie}}$$

### Q8
> [!INDICATION]
> Montrer par récurrence sur la structure de la formule que si toutes les variables valent ?, alors toute formule en Ñ uniquement vaut ? (utiliser ? Ñ ? = ?).

#### Solution
(I.8) Soit $\varphi$ une formule en Ñ uniquement et $f$ la tri-valuation constante égale à $?$. Par récurrence : une variable vaut $?$, et si $f(A) = f(B) = ?$ alors $f(A Ñ B) = ? Ñ ? = ?$. Donc :

$$f(\varphi) = ? \neq J$$

$$\boxed{\text{Aucune tautologie dans le langage réduit à } Ñ}$$

> [!METHODE]
> Argument du « point fixe » : si une valeur (ici ?) est fixe par tous les connecteurs d'un langage, aucune formule de ce langage n'est une tautologie. C'est ce qui distingue Ñ de → (pour lequel ? → ? = J).

### Q9
> [!INDICATION]
> D'après Q8, que vaut toujours ⊨ A Ñ B ? Trouver un exemple simple où {A} ⊨ B est vraie (penser à B = A).

#### Solution
(I.9) Par Q8, $\models A Ñ B$ est toujours fausse. Mais ${A} \models A$ est vraie : pour $B = A$, l'équivalence annoncée devient « vrai $\Leftrightarrow$ faux », fausse. Donc :

$$\boxed{\text{Non : } ({A} \models B) \not\Leftrightarrow (\models A Ñ B)}$$

Le théorème de déduction est faux pour Ñ.

### Q10
> [!INDICATION]
> Traduire connecteur par connecteur : ∧ → Et, → → Implique, ¬ → Non, variable → Var "..." ; respecter la parenthésation de l'énoncé ((A→B) ∧ ((¬A)→B)) → B.

#### Solution
(I.10) :

```ocaml
let phi =
  Implique (Et (Implique (Var "A", Var "B"),
                Implique (Non (Var "A"), Var "B")),
           Var "B")
```

### Q11
> [!INDICATION]
> Écrire un filtrage par motif récursif sur le type FormuleLogique ; « non » se lit en préfixe ; parentheser les opérandes composés pour éviter les ambiguïtés ; vérifier sur l'exemple φ = A ∧ ¬B, qui doit donner « A et non B ».

#### Solution
(I.11) :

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

(* version parenthésée des opérandes composés *)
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

Vérification : `lecture (Et (Var "A", Non (Var "B")))` renvoie `"A et non B"`, comme demandé.

> [!PIEGE]
> Sans parenthèses, `lecture (Implique (Var "A", Et (Var "B", Var "C")))` donnerait « A implique B et C », ambigu. D'où la version parenthésée.

#### Compléments de cours — Partie I (logique tri-valuée et CaML)

**Tables usuelles.** Avec $J=1$, $K=0$, $?=0{,}5$ : $\lnot A = 1-A$, $A \land B = \min(A,B)$, $A \lor B = \max(A,B)$. L'implication (c) est celle de **Łukasiewicz** : $A \to B = \min(1, 1-A+B)$ ; elle seule vérifie $? \to ? = J$, d'où l'existence de tautologies ($A \to A$) et la contraposition ($\lnot B \to \lnot A \equiv A \to B$). L'opérateur **Ñ** de l'énoncé est l'implication de **Kleene–Dienes** $\max(1-A, B) = \lnot A \lor B$ : elle fixe $?$, donc aucune tautologie en Ñ seul, et $\lnot A \lor B \not\equiv A \to B$ (Q4).

**Tautologie et conséquence.** $\models \varphi$ = « $f(\varphi) = J$ pour toute tri-valuation $f$ » ; $X \models \varphi$ = « toute tri-valuation qui satisfait toutes les formules de $X$ satisfait $\varphi$ ». Point fixe : si une valeur est fixée par tous les connecteurs, pas de tautologie dans ce langage (Q8).

**Types sommes et récursivité en CaML.** Le type `FormuleLogique` est un type somme ; toute fonction dessus s'écrit par filtrage récursif (`match ... with`), une branche par constructeur (Q10–Q11).

## Partie II — Algorithmique et programmation

**Rappel de cours.** Réseau de transport : graphe orienté symétrique $(V,E)$ avec source $s_G$, puits $t_G$, capacité $c : V\times V \to \mathbb{R}^+ \cup \{\infty\}$. Flot $x$ : valeur sur chaque arc ; bilan $B(y) = \sum_{u=y} x(u,v) - \sum_{v,u=y} x(v,u)$ ; $x$ est un flot de valeur $\nu$ si $B(s_G)=\nu$, $B(t_G)=-\nu$, $B(u)=0$ ailleurs, et $0 \le x(u,v) \le c(u,v)$ sur tout arc. s,t-coupe $(S,T)$ : $S \ni s_G$, $T = V\setminus S \ni t_G$, de capacité $c(S,T) = \sum_{u\in S, v\in T} c(u,v)$.

### Q12
> [!INDICATION]
> Relire l'introduction de la Partie II : que signifient « ni perte ni création de matière » et « capacité limitée » ?

#### Solution
(II.1) (1) = **conservation du flot** aux nœuds : la source émet $\nu$, le puits absorbe $\nu$, et en tout nœud intermédiaire le flux entrant égale le flux sortant ($B(u)=0$). (2) = **contrainte de capacité** : $0 \le x(u,v) \le c(u,v)$ sur chaque arc.

### Q13
> [!INDICATION]
> Suivre l'indication de l'énoncé : sommer les relations (1) pour tous les sommets de S.

> [!INDICATION]
> Partir de ν = B(s_G) = somme des B(y) sur S (les autres B(y) de S sont nuls). Faire apparaître les arcs internes à S (qui s'annulent), les arcs S → T et les arcs T → S ; conclure en majorant x par c.

#### Solution
(II.2) Pour tout $y$ :

$$B(y) = \sum_{\substack{(u,v)\in E\\ u=y}} x(u,v) - \sum_{\substack{(v,u)\in E\\ u=y}} x(v,u)$$

En sommant sur $S$ (où $B(s_G) = \nu$ et $B(y)=0$ sinon) :

$$\nu = \sum_{y \in S} B(y)$$

Les arcs internes à $S$ contribuent $+x$ et $-x$ : ils s'annulent. Il reste :

$$\nu = \sum_{\substack{u\in S\\ v\in T}} x(u,v) - \sum_{\substack{u\in T\\ v\in S}} x(u,v)$$

Comme $x \ge 0$ :

$$\nu \le \sum_{\substack{u\in S\\ v\in T}} x(u,v)$$

et comme $x(u,v) \le c(u,v)$ :

$$\boxed{\nu \le c(S,T)}$$

> [!METHODE]
> C'est l'inégalité fondamentale flot ≤ coupe : sommation des bilans sur un côté de la coupe, les arcs internes s'annulant toujours.

### Q14
> [!INDICATION]
> Sommets = indices 0..n-1 ; matrice d'adjacence des capacités a.(u).(v). Deux sommets non reliés : capacité 0 (graphe symétrique, arcs de capacité nulle non dessinés). Capacité infinie : infinity.

#### Solution
(II.3) Types :

```ocaml
type reseau_transport = {
  n : int;                (* nombre de sommets, indicés 0 .. n-1 *)
  s : int;                (* indice de la source *)
  t : int;                (* indice du puits *)
  a : float array array   (* a.(u).(v) = c(u,v) *)
}

type flot = float array array   (* x.(u).(v) = flot sur (u,v) *)
```

Conventions : pas d'arc entre $u$ et $v$ $\Leftrightarrow$ `a.(u).(v) = 0.` ; capacité infinie $\Leftrightarrow$ `infinity`. Déclaration de $G$ : matrice initialisée à 0, puis pour chaque arc $(u,v)$ de capacité $c$ lu sur la figure, `g.a.(u).(v) <- c` (et `g.a.(v).(u) <- c` par symétrie). **Limite** : la figure du réseau G est illisible dans l'extraction texte du sujet, les valeurs numériques de la matrice ne sont pas reproduites (voir revue).

### Q15
> [!INDICATION]
> Deux boucles sur (u,v) pour tester (2) ; une fonction bilan B(u) = somme des x sortants moins entrants pour tester (1) (B nul hors s,t, et B(t) = −B(s)).

#### Solution
(II.4) :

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
  for u = 0 to n - 1 do
    for v = 0 to n - 1 do
      if x.(u).(v) < 0. || x.(u).(v) > g.a.(u).(v) then ok := false
    done
  done;
  for u = 0 to n - 1 do
    if u <> g.s && u <> g.t && bilan u <> 0. then ok := false
  done;
  if bilan g.t <> -. bilan g.s then ok := false;
  !ok
```

### Q16
> [!INDICATION]
> Parcours en profondeur récursif de u vers v ; mémoriser les voisins restant à explorer dans une pile (type somme Vide | Cellule) ; tableau de booléens « visité » pour ne pas boucler.

#### Solution
(II.5) :

```ocaml
type 'a pile = Vide | Cellule of 'a * 'a pile

let empiler x p = Cellule (x, p)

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
  match dfs u with Some c -> c | None -> []
```

> [!METHODE]
> DFS récursif avec pile explicite : c'est le patron à retenir pour « trouver un chemin » dans un graphe représenté par matrice d'adjacence.

### Q17
> [!INDICATION]
> Écrire le bilan B(u) avant et après augmentation ; que deviennent les arcs de P incidents à un sommet intermédiaire ?

> [!INDICATION]
> En chaque sommet intermédiaire de P, les deux arcs incidents apportent +α et −α au bilan, qui se compensent. Observer B(s) et B(t).

#### Solution
(II.6) En un sommet intermédiaire $u_i$ de $P$, les variations du bilan apportées par les deux arcs incidents de $P$ se compensent dans tous les cas :

$$B_1(u_i) = B(u_i) = 0$$

Aux extrémités : $B_1(s) = \nu + \alpha$ et $B_1(t) = -(\nu+\alpha)$. Les contraintes (2) sont assurées par le choix de $\alpha$ (Q18). Donc $x_1$ est un flot, de valeur :

$$\boxed{\nu_1 = \nu + \alpha}$$

### Q18
> [!INDICATION]
> Sens direct : la contrainte est x(u,v) + α ≤ c(u,v). Sens contraire : x(u,v) − α ≥ 0. α(P) = minimum de ces quantités sur les arcs de P.

#### Solution
(II.7) Arc $(u,v)$ parcouru dans le sens direct : $\alpha \le c(u,v) - x(u,v)$ ; parcouru dans le sens contraire : $\alpha \le x(u,v)$. D'où :

$$\alpha(P) = \min_{(u,v)\in P,\ \text{direct}} \bigl(c(u,v) - x(u,v)\bigr)$$

$$\alpha(P) = \min_{(u,v)\in P,\ \text{contraire}} x(u,v)$$

soit $\alpha(P) = \min$ des **résidus** des arcs de $P$.

### Q19
> [!INDICATION]
> Capacités entières ⇒ α entier ≥ 1 à chaque tour ⇒ ν augmente strictement : compter le nombre maximal d'itérations.

> [!INDICATION]
> Montrer que ν est borné (Q13 + existence d'une coupe de capacité finie, garantie par l'hypothèse sur les arcs infinis).

#### Solution
(II.8) À chaque itération, $\alpha \ge 1$ (entier), donc $\nu$ croît strictement. Or $\nu \le c(S,T)$ pour toute coupe (Q13), et il existe une coupe finie : prendre $S$ = sommets atteignables depuis $s_G$ par des arcs infinis ; par hypothèse $t_G \notin S$, donc tout arc de $(S, V\setminus S)$ est de capacité finie. Le nombre d'itérations est fini :

$$\boxed{\text{Ford–Fulkerson termine avec des capacités entières}}$$

> [!PIEGE]
> Avec des capacités réelles, la terminaison n'est pas garantie (augmentations arbitrairement petites).

### Q20
> [!INDICATION]
> Nombre d'itérations ≤ ν_max ≤ C(|V|−1) (au plus |V|−1 arcs sortent de s, chacun ≤ C). Coût d'une itération : recherche du chemin O(|E|), mise à jour O(|V|).

#### Solution
(II.9) Nombre d'itérations $\le C\,(|V|-1)$ ; chaque itération coûte $O(|E|) + O(|V|)$. Complexité totale :

$$\boxed{O\bigl(C\,|V|\,|E|\bigr)}$$

Elle dépend linéairement de $C$ : d'où les variantes efficaces (graphe des résidus, étiquetage).

### Q21
> [!INDICATION]
> Le graphe des résidus a les mêmes sommets que G : une matrice de résidus r.(u).(v) suffit.

#### Solution
(II.10) :

```ocaml
type residu = {
  n : int;                (* mêmes sommets 0 .. n-1 *)
  r : float array array   (* r.(u).(v) = résidu r(u,v) *)
}
```

### Q22
> [!INDICATION]
> Double parcours récursif sur les couples (u,v) ; poser r.(u).(v) = c(u,v) − x(u,v) + x(v,u). Le graphe étant symétrique, la case (v,u) est remplie aussi.

#### Solution
(II.11) :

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

### Q23
> [!INDICATION]
> Partir de r(u,v) = c(u,v) − x(u,v) + x(v,u) et utiliser les contraintes (2) : x(u,v) ≤ c(u,v) et x(v,u) ≥ 0.

#### Solution
(II.12) Pour tout arc $(u,v)$ :

$$r(u,v) = c(u,v) - x(u,v) + x(v,u) \ge 0$$

car $x(u,v) \le c(u,v)$ et $x(v,u) \ge 0$. Donc :

$$\boxed{\forall (u,v) \in E,\ r(u,v) \ge 0}$$

### Q24
> [!INDICATION]
> Réseau à deux sommets s, t : prendre un flot de valeur ν > 0 (par ex. x(s,t) = ν, x(t,s) = 0) et calculer r(t,s) = c(t,s) − x(t,s) + x(s,t).

#### Solution
(II.13) Exemple : $c(s,t) = 5$, $c(t,s) = 3$, flot $x(s,t) = 2$, $x(t,s) = 0$ (valeur $\nu = 2$, admissible). Alors :

$$r(t,s) = 3 - 0 + 2 = 5$$

$$\boxed{r(t,s) = 5 > 3 = c(t,s)}$$

Le résidu cumule capacité restante et flot inverse annulable.

### Q25
> [!INDICATION]
> Le résidu r(u,v) autorise α jusqu'à c(u,v) − x(u,v) + x(v,u) : d'où vient le terme x(v,u) ?

> [!INDICATION]
> Si x(u,v) + α dépasse c(u,v), saturer (u,v) à c(u,v) et diminuer l'arc inverse x(v,u) du complément ; vérifier que ce complément ≤ x(v,u) grâce à α ≤ r(u,v).

#### Solution
(II.14) On pose $x_1(u,v) = c(u,v)$ et on diminue $x(v,u)$ de $\alpha - (c(u,v) - x(u,v))$, quantité $\le x(v,u)$ car $\alpha \le r(u,v) = c(u,v)-x(u,v)+x(v,u)$. Les contraintes (2) sont alors respectées pour les deux arcs et la valeur augmente de $\alpha$. **Interprétation** : pousser du flot sur un arc résiduel peut utiliser l'arc inverse pour annuler du flot ; dans l'algorithme 2, c'est la fonction `MiseAJour` de la **phase 2** qui réalise cette stratégie.

### Q26
> [!INDICATION]
> Marque[t] vrai signifie que t a été atteint dans G_r(x) pendant la phase 1 : il existe un chemin de s à t à résidus strictement positifs. P se reconstruit avec Pred ; α = min des résidus sur P.

#### Solution
(II.15) `Marque[t]` vrai $\Leftrightarrow$ il existe un **chemin améliorant** de $s_G$ à $t_G$ dans $G_r(x)$. $P$ est ce chemin (reconstruit de $t$ vers $s$ via `Pred`) et $\alpha = \min\{r(u,v) : (u,v) \in P\}$ est l'augmentation maximale ; la phase 2 met le flot à jour de $\alpha$ le long de $P$, ce qui augmente la valeur du flot de $\alpha$.

### Q27
> [!INDICATION]
> À l'arrêt de l'algorithme 2, que vaut Marque[t] ? S = sommets marqués contient s ; pourquoi t ∉ S ?

> [!INDICATION]
> Si u ∈ S, v ∈ T et r(u,v) > 0, alors v aurait été marqué en explorant u : donc r(u,v) = 0. En déduire x(u,v) = c(u,v) et x(v,u) = 0.

#### Solution
(II.16) $(S,T)$ est une s,t-coupe. Pour $u \in S$, $v \in T$, l'exploration de $u$ aurait marqué $v$ si $r(u,v) > 0$ ; comme $v$ n'est pas marqué :

$$r(u,v) = 0 \quad (u \in S,\ v \in T)$$

avec $r(u,v) = c(u,v) - x(u,v) + x(v,u)$, $0 \le x(u,v) \le c(u,v)$ et $x(v,u) \ge 0$, ce qui force :

$$\text{(i)}\quad x(u,v) = c(u,v) \ \text{pour } u \in S, v \in T$$

$$\text{(ii)}\quad x(v,u) = 0 \ \text{pour } u \in S, v \in T$$

(i) = arcs de la coupe saturés ; (ii) = arcs retour de la coupe de flot nul.

### Q28
> [!INDICATION]
> Reprendre la sommation de Q13 avec la coupe (S,T) de Q27, en y injectant (i) et (ii).

#### Solution
(II.17) D'après Q13 :

$$\nu = \sum_{\substack{u\in S\\ v\in T}} x(u,v) - \sum_{\substack{u\in T\\ v\in S}} x(u,v)$$

Par (i) et (ii) de Q27, le premier terme vaut $c(S,T)$ et le second $0$ :

$$\boxed{\nu = c(S,T)}$$

Le flot vaut la capacité d'une coupe : c'est un **flot maximal** et la coupe est **minimale** (théorème flot max = coupe min).

### Q29
> [!INDICATION]
> Un couplage de taille ν est un ensemble de ν arêtes deux à deux non adjacentes : faire entrer une source et un puits pour transformer chaque arête choisie en un chemin s → … → t.

> [!INDICATION]
> Arcs s→a et b→t de capacité 1 ; chaque arête {a,b} de G devient un arc a→b de capacité 1. Un flot entier de valeur ν correspond à ν chemins s→a→b→t disjoints, c'est-à-dire à un couplage de ν arêtes.

#### Solution
(II.18) Réseau associé : $s$ relié à chaque $a \in A$ (capacité 1), chaque arête $\{a,b\}$ donne un arc $a \to b$ (capacité 1), chaque $b \in B$ relié à $t$ (capacité 1). Flot associé à un couplage $E_1$ : $x(s,a) = x(a,b) = x(b,t) = 1$ pour $\{a,b\} \in E_1$, $0$ ailleurs. Réciproquement, un flot entier de valeur $\nu$ passe par $\nu$ arêtes deux à deux non adjacentes. Donc :

$$\boxed{\text{couplage maximum} \ \Leftrightarrow \text{flot maximum du réseau associé}}$$

### Q30
> [!INDICATION]
> Réutiliser les briques déjà écrites : quel type pour le graphe biparti, quelle fonction pour le réseau associé, pour le résidu, pour le chemin, pour la mise à jour ?

> [!INDICATION]
> Boucle récursive : chercher un chemin améliorant dans le graphe des résidus ; s'il existe, calculer α = min des résidus et mettre à jour, puis recommencer ; sinon renvoyer le flot. Extraire les arêtes de flot 1.

#### Solution
(II.19) Implémentation récursive complète :

```ocaml
type graphe = { n : int; na : int; adj : int list array }

let reseau_de_couplage (g : graphe) : reseau_transport =
  let m = g.n + 2 in
  let a = Array.make_matrix m m 0. in
  for u = 0 to g.n - 1 do
    List.iter (fun v -> a.(u).(v) <- 1.; a.(v).(u) <- 1.) g.adj.(u)
  done;
  for u = 0 to g.na - 1 do a.(g.n).(u) <- 1.; a.(u).(g.n) <- 1. done;
  for v = g.na to g.n - 1 do a.(v).(g.n + 1) <- 1.; a.(g.n + 1).(v) <- 1. done;
  { n = m; s = g.n; t = g.n + 1; a }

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

let maj_flot (x : flot) (p : int list) (alpha : float) : unit =
  let rec maj = function
    | u :: v :: reste ->
        let beta = min alpha x.(v).(u) in
        x.(v).(u) <- x.(v).(u) -. beta;
        x.(u).(v) <- x.(u).(v) +. (alpha -. beta);
        maj (v :: reste)
    | _ -> ()
  in
  maj p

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

let aretes_couplage (g : graphe) (x : flot) : (int * int) list =
  let res = ref [] in
  for u = 0 to g.n - 1 do
    List.iter (fun v -> if u < v && x.(u).(v) = 1. then res := (u, v) :: !res) g.adj.(u)
  done;
  !res
```

#### Compléments de cours — Partie II (flots et couplages)

**Flot, bilan, valeur.** $B(y) = \sum_{u=y} x(u,v) - \sum_{v,u=y} x(v,u)$ ; flot de valeur $\nu$ si $B(s_G)=\nu$, $B(t_G)=-\nu$, $B=0$ ailleurs, avec $0 \le x \le c$. **Inégalité flot ≤ coupe** (Q13) : sommation des bilans sur $S$, les arcs internes s'annulent.

**Ford–Fulkerson.** Tant qu'existe un chemin améliorant, augmenter de $\alpha(P)$ = min des résidus ; en capacités entières, terminaison en au plus $\nu_{\max} \le C(|V|-1)$ itérations, complexité $O(C|V||E|)$ (Q19–Q20).

**Graphe des résidus.** $r(u,v) = c(u,v) - x(u,v) + x(v,u) \ge 0$ ; il peut dépasser $c(u,v)$ (Q24) parce qu'il cumule capacité restante et flot annulable sur l'arc inverse — la mise à jour d'un arc résiduel sature l'arc direct et diminue l'arc inverse (Q25). À l'arrêt de l'étiquetage, la coupe des sommets marqués a tous ses résidus nuls, ses arcs directs saturés et ses arcs retour nuls (Q27), d'où $\nu = c(S,T)$ : **flot max = coupe min** (Q28).

**Couplage.** Un couplage maximum d'un graphe biparti $(A,B)$ s'obtient comme flot maximum du réseau à capacités 1 (Q29) ; en CaML, l'algorithme se programme récursivement en composant `graphe_residu`, une recherche récursive de chemin et une mise à jour récursive (Q30). Comme les capacités valent 1, chaque chemin améliorant augmente le couplage de exactement 1 arête.

## Bilan

**Méthodes à retenir** :

- Logique tri-valuée : lire les tables via $J=1$, $K=0$, $?=0{,}5$ → $\min$, $\max$, $\lnot A = 1-A$, implication de Łukasiewicz $\min(1,1-A+B)$ (Q3) ; une formule est une tautologie si elle vaut J partout — sinon exhiber la valuation qui échoue (Q1) ; point fixe de $?$ pour ¬, ∧, ∨, Ñ → aucune tautologie en Ñ seul (Q8) ; contraposition valide pour → (Q5) mais $\lnot A \lor B \not\equiv A \to B$ (Q4) ; théorème de déduction faux pour Ñ (Q9). En CaML : type somme + filtrage récursif (Q10–Q11).
- Flots : bilan et conservation (Q12) ; $\nu \le c(S,T)$ par sommation sur $S$ (Q13) ; modélisation matrice d'adjacence, 0 = pas d'arc, `infinity` = ∞ (Q14) ; admissibilité (Q15) ; DFS avec pile pour un chemin (Q16) ; chemin améliorant : valeur $\nu+\alpha$, $\alpha$ = min des résidus (Q17–Q18) ; terminaison en entiers et complexité $O(C|V||E|)$ (Q19–Q20) ; résidu $r(u,v) = c - x(u,v) + x(v,u) \ge 0$, mise à jour par saturation + annulation inverse (Q21–Q25) ; coupe des marqués à l'arrêt → flot max = coupe min (Q26–Q28) ; couplage = flot à capacités 1, implémentation récursive (Q29–Q30).

**Pré-requis à revoir** : tables de vérité et tautologies ; types sommes OCaml et récursivité ; parcours de graphe (DFS, pile) ; algorithmique des flots (Ford–Fulkerson, résidus, coupe min) ; complexité en $O(\cdot)$.

**Questions classiques transposables** : Q1/Q7/Q8 (valuation défavorable, point fixe), Q4/Q5 (équivalences en logique tri-valuée), Q11 (fonction récursive sur un type somme), Q13 (flot ≤ coupe), Q16 (chemin dans un graphe), Q18 (résidu d'un arc), Q24–Q25 (résidu > capacité), Q27–Q28 (flot max = coupe min), Q29–Q30 (couplage par flot, récursivité).

**Limites** : figure du réseau G de II.3 (Q14) illisible dans la source texte → déclaration numérique de G non reproduite, méthode donnée ; voir revue.
