# CCINP MP — Informatique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique d'informatique du concours CCINP, filière MP, session 2015 (MPIN007, durée 4 h, calculatrices interdites). Le sujet comporte **trois parties indépendantes et 48 questions** :

- **Partie I — Logique et calcul des propositions** (Q1–Q5, questions I.1–I.5) : règle « pour chaque question, une seule des trois affirmations est correcte », traduction en formules du calcul des propositions, résolution avec les formules de De Morgan puis avec les tables de vérité ;
- **Partie II — Automates et langages** (Q6–Q15, questions II.1–II.10) : automate fini complet déterministe E de l'exemple II.1, langage L(E), opérateur racine carrée √ sur les langages puis sur les automates (déf. II.7), preuve que L(√A) = √L(A) ;
- **Partie III — Algorithmique et programmation** (Q16–Q48, questions III.1–III.33) : tri à bulles en Python (listing 1), invariants de boucle et complexité ; arbres binaires d'entiers en CaML (hauteur, arbres complets et parfaits, numérotation hiérarchique, fonction `construire`) ; arbres en tas et tri par tas (Python par tableau, CaML par arbre).

La numérotation Q1–Q48 ci-dessous reprend exactement celle du sujet : Q1–Q5 = I.1–I.5, Q6–Q15 = II.1–II.10, Q16–Q48 = III.1–III.33.

**Limite de la source** : l'extraction texte rend illisibles les figures (schéma de l'automate E de l'exemple II.1, dessins des quatre arbres de l'exemple III.1). Les données textuelles suffisent ici : les transitions δ de E sont données explicitement dans le texte, et les quatre arbres sont entièrement déterminés par l'expression CaML de l'exemple III.2, le tableau des profondeurs (ex. III.4) et les tableaux de numérotation hiérarchique (ex. III.10). Deux autres pertes du texte source sont signalées dans la revue : l'affirmation A3 du second cas de la partie I est tronquée (« activités . . . ») et les exposants de la question II.4 sont illisibles.

## Partie I — Logique et calcul des propositions

### Q1 (I.1)
#### Solution
« Une seule des trois affirmations est correcte » s'exprime par la disjonction des trois cas possibles :

$$(A_1 \land \lnot A_2 \land \lnot A_3) \lor (\lnot A_1 \land A_2 \land \lnot A_3) \lor (\lnot A_1 \land \lnot A_2 \land A_3)$$

Forme équivalente (au moins une vraie, et pas deux vraies à la fois) :

$$(A_1 \lor A_2 \lor A_3) \land \lnot(A_1 \land A_2) \land \lnot(A_1 \land A_3) \land \lnot(A_2 \land A_3)$$

### Q2 (I.2)
#### Solution
Avec G = « consommer des aliments contenant des glucides » et L = « consommer des aliments contenant des lipides » :

$$A_1 \equiv G \land \lnot L$$

$$A_2 \equiv G \to \lnot L \equiv \lnot G \lor \lnot L$$

$$A_3 \equiv \lnot L$$

### Q3 (I.3)
#### Solution
La contrainte « exactement une affirmation vraie » fournit les clauses (A1 ∨ A2 ∨ A3), (¬A1 ∨ ¬A2), (¬A1 ∨ ¬A3), (¬A2 ∨ ¬A3). On observe que A3 ⇒ A2 (car ¬L ⇒ ¬G ∨ ¬L) et que A1 ⇒ A2 et A1 ⇒ A3.

Résolution : de la clause (¬A2 ∨ ¬A3) et de A3 ⇒ A2, A3 est impossible, donc ¬A3, c'est-à-dire L (De Morgan). De la clause (¬A1 ∨ ¬A3), on déduit ¬A1, soit ¬(G ∧ ¬L), soit ¬G ∨ L ; avec L vraie, il reste ¬G. Alors A2 = ¬G ∨ ¬L est vraie, tandis que A1 = G ∧ ¬L et A3 = ¬L sont fausses : exactement une affirmation est vraie.

Vérification par table de vérité sur (G, L) : seule la ligne (G = faux, L = vrai) donne exactement une affirmation vraie.

$$\boxed{G = \text{faux}}$$

$$\boxed{L = \text{vrai}}$$

**Conclusion** : les aliments à consommer doivent contenir des lipides et ne pas contenir de glucides.

### Q4 (I.4)
#### Solution
Avec S = « faire des activités sportives », I = « faire des activités intellectuelles », R = « prendre du repos » :

$$A_1 \equiv S \to R \equiv \lnot S \lor R$$

$$A_2 \equiv \lnot I \to \lnot R \equiv I \lor \lnot R$$

$$A_3 \equiv R \lor I$$

(dernier membre de A3 tronqué dans la source : « Prenez du repos ou faites des activités . . . » ; la complétion R ∨ I est la seule compatible de la règle, voir Q5).

### Q5 (I.5)
#### Solution
Table de vérité avec A3 = R ∨ I (0 = faux, 1 = vrai) :

| S | I | R | A1 = ¬S∨R | A2 = I∨¬R | A3 = R∨I | nombre de vraies |
|---|---|---|-----------|-----------|----------|------------------|
| 0 | 0 | 0 | 1 | 1 | 0 | 2 |
| 0 | 0 | 1 | 1 | 0 | 1 | 2 |
| 0 | 1 | 0 | 1 | 1 | 1 | 3 |
| 0 | 1 | 1 | 1 | 1 | 1 | 3 |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 | 1 | 2 |
| 1 | 1 | 0 | 0 | 1 | 1 | 2 |
| 1 | 1 | 1 | 1 | 1 | 1 | 3 |

Une seule ligne satisfait « exactement une vraie » :

$$\boxed{S = \text{vrai}}$$

$$\boxed{I = \text{faux}}$$

$$\boxed{R = \text{faux}}$$

**Conclusion** : il faut pratiquer des activités sportives, sans activité intellectuelle et sans repos. (Si la fin tronquée de A3 avait été « sportives » (A3 = R ∨ S), aucune des huit lignes n'aurait exactement une affirmation vraie : la règle du test ne serait alors satisfiable qu'avec A3 = R ∨ I.)

## Partie II — Automates et langages

Rappel de l'exemple II.1 : E = (Q, X, i, T, δ) avec Q = {A, B, C, D, E}, X = {a, b}, i = A, T = {C, E} et δ(A,a)=D, δ(A,b)=B, δ(B,a)=C, δ(B,b)=E, δ(C,a)=D, δ(C,b)=B, δ(D,a)=D, δ(D,b)=D, δ(E,a)=E, δ(E,b)=D. L'état D est un puits non terminal.

### Q6 (II.1)
#### Solution
En partant de A, la lettre a mène au puits D : tout mot accepté commence par b. Ensuite, depuis B, on atteint C par a ou E par b (deux états terminaux) ; depuis C, seul b ramène en B ; depuis E, seule la boucle a reste sur E. D'où :

$$\boxed{L(E) = b\,(ab)^*\,(a \cup b\,a^*)}$$

soit, ensembliste :

$$L(E) = \{\, b(ab)^k a \mid k \geq 0 \,\} \cup \{\, b(ab)^k b\,a^j \mid k \geq 0,\ j \geq 0 \,\}$$

### Q7 (II.2)
#### Solution
Lemme (composition par une lettre) : pour tout o ∈ Q, m ∈ X*, e ∈ X,

$$\delta^*(o,\, m \cdot e) = \delta\bigl(\delta^*(o, m),\, e\bigr)$$

Preuve par récurrence sur |m|. Si m = Λ : δ*(o, e) = δ(δ*(o, Λ), e) = δ(o, e) (définition de δ*, avec q = δ(o,e)). Si m = e′·m′ : δ*(o, e′·m′·e) = δ*(δ(o,e′), m′·e) = δ(δ*(δ(o,e′), m′), e) par hypothèse de récurrence, = δ(δ*(o, e′·m′), e) par définition de δ*.

Montrons maintenant, par récurrence sur |n|, que δ*(o, m·n) = δ*(δ*(o,m), n). Si n = Λ : δ*(o, m) des deux côtés. Si n = e·n′ : d'une part δ*(o, m·e·n′) = δ*(δ*(o, m·e), n′) par hypothèse de récurrence appliquée à n′ (avec le mot m·e), et δ*(o, m·e) = δ(δ*(o,m), e) par le lemme, donc δ*(o, m·n) = δ*(δ(δ*(o,m), e), n′). D'autre part, si q = δ*(o,m) et d = δ*(q, e·n′), alors d = δ*(δ(q,e), n′) = δ*(δ(δ*(o,m), e), n′) : les deux membres coïncident.

$$\boxed{\bigl(q = \delta^*(o,m)\bigr) \land \bigl(d = \delta^*(q,n)\bigr) \iff d = \delta^*(o,\, m \cdot n)}$$

### Q8 (II.3)
#### Solution
m ∈ √L(E) signifie m·m ∈ L(E). Le mot m·m commence par b, donc m est non vide et commence par b. En écrivant m = b·u, on obtient u·b·u ∈ (ab)*(a ∪ b a*). L'étude des deux formes montre que c'est le cas si et seulement si m = b ou m = (ba)^n avec n ≥ 1 (vérifié exhaustivement sur les petits mots, et les formes b(ab)^k a et b(ab)^k b a^j ne peuvent être des carrés que dans ces cas) :

$$\boxed{\sqrt{L(E)} = \{b\} \cup \{\, (ba)^n \mid n \geq 1 \,\}}$$

soit encore l'expression régulière :

$$b\,(\varepsilon \cup a\,(ba)^*)$$

### Q9 (II.4)
#### Solution
**Comparaison de L et √(L²)** : si m ∈ L, alors m·m = m·m ∈ L², donc m ∈ √(L²) :

$$L \subseteq \sqrt{L^2}$$

L'inclusion est stricte en général : pour L = {a, bab}, on a "ab"·"ab" = "a"·"bab" ∈ L², donc "ab" ∈ √(L²), mais "ab" ∉ L.

**Comparaison de L et (√L)²** : en général ni inclusion ni égalité. Si L = {a}, alors √L = ∅ (car « aa » ∉ L), donc (√L)² = ∅ et L ⊄ (√L)². Si L = {aa, bb}, alors √L = {a, b} et (√L)² = {aa, ab, ba, bb}, qui contient « ab » ∉ L : (√L)² ⊄ L.

$$\boxed{L \subseteq \sqrt{L^2}}$$

(inclusion stricte en général) et, de plus, $L$ et $(\sqrt{L})^2$ sont non comparables en général.

(Les exposants de l'énoncé étant illisibles dans la source, on a lu « √(L²) » et « (√L)² ».)

### Q10 (II.5)
#### Solution
D'après la déf. II.7, avec Q_E = {q_0=A, q_1=B, q_2=C, q_3=D, q_4=E} (n = 4) :

$$Q_{\sqrt{E}} = Q_E^{\,5}$$

(soit 5^5 = 3125 tuples) et :

$$i_{\sqrt{E}} = (A, B, C, D, E)$$

$$T_{\sqrt{E}} = \{\, (t_0,\dots,t_4) \in Q_E^5 \mid \exists j \in [0,4],\ t_0 = q_j \land t_j \in T_E \,\}$$

et δ_√E(o, a) = (δ_E(o_i, a))_{i=0..4} (composante par composante).

Après lecture d'un mot m, le tuple vaut (δ*(q_i, m))_i. Les 12 tuples accessibles depuis (A,B,C,D,E) sont :

| tuple | mot | terminal ? |
|---|---|---|
| (A,B,C,D,E) | Λ | non |
| (D,C,D,D,E) | a | non |
| (B,E,B,D,D) | b | **oui** (t_0 = B = q_1, t_1 = E ∈ T) |
| (D,D,D,D,E) | aa | non |
| (D,B,D,D,D) | ab | non |
| (C,E,C,D,D) | ba | **oui** (t_0 = C = q_2, t_2 = C ∈ T) |
| (E,D,E,D,D) | bb | non (t_0 = E = q_4, t_4 = D ∉ T) |
| (D,D,D,D,D) | aab | non |
| (D,C,D,D,D) | aba | non |
| (D,E,D,D,D) | abb | non |
| (B,D,B,D,D) | bab | non |
| (C,D,C,D,D) | baba | **oui** (t_0 = C = q_2, t_2 = C ∈ T) |

Seuls sont co-accessibles (capables d'atteindre un tuple terminal) : (A,B,C,D,E), (B,E,B,D,D), (C,E,C,D,D), (B,D,B,D,D), (C,D,C,D,D). En posant e0=(A,B,C,D,E), e1=(B,E,B,D,D), e2=(C,E,C,D,D), e3=(B,D,B,D,D), e4=(C,D,C,D,D), l'automate émondé √E est :

- états {e0, e1, e2, e3, e4}, initial e0, terminaux {e1, e2, e4} ;
- transitions utiles : e0 —b→ e1, e1 —a→ e2, e2 —b→ e3, e3 —a→ e4, e4 —b→ e3 (toutes les autres mènent à des états non co-accessibles).

| état | a | b |
|---|---|---|
| e0 | – | e1 |
| e1 | e2 | – |
| e2 | – | e3 |
| e3 | e4 | – |
| e4 | – | e3 |

### Q11 (II.6)
#### Solution
D'après Q10, les mots acceptés sont b, ba, baba, bababa, … :

$$\boxed{L(\sqrt{E}) = \{b\} \cup \{\, (ba)^n \mid n \geq 1 \,\}}$$

soit encore l'expression régulière :

$$b\,(\varepsilon \cup a\,(ba)^*)$$

### Q12 (II.7)
#### Solution
√A = (Q_√A, X, i_√A, T_√A, δ_√A) avec Q_√A = Q_A^{n+1} : produit cartésien d'un nombre fini d'ensembles finis, donc **fini**. i_√A = (q_0,…,q_n) ∈ Q_√A. T_√A ⊆ Q_√A par définition. Enfin δ_√A est **totale et déterministe** : pour tout tuple o ∈ Q_√A et toute lettre a ∈ X, chaque composante δ_A(o_i, a) existe et est unique (δ_A est totale déterministe), donc d = (δ_A(o_i, a))_i est un unique élément de Q_√A. Ainsi √A est un automate fini complet déterministe.

### Q13 (II.8)
#### Solution
Par récurrence sur |m|. Initialisation m = Λ : δ*_√A(o, Λ) = o = (o_i)_i et δ*_A(o_i, Λ) = o_i. Hérédité m = e·m′ : par définition de δ*_√A,

$$\delta^*_{\sqrt{A}}(o, e \cdot m') = \delta^*_{\sqrt{A}}\bigl(\delta_{\sqrt{A}}(o,e), m'\bigr)$$

et l'hypothèse de récurrence, appliquée au tuple δ_√A(o,e), donne :

$$\delta^*_{\sqrt{A}}\bigl(\delta_{\sqrt{A}}(o,e), m'\bigr) = \bigl(\delta^*_A(\delta_A(o_i,e), m')\bigr)_i$$

enfin, par définition de δ*_A composante par composante :

$$\bigl(\delta^*_A(\delta_A(o_i,e), m')\bigr)_i = \bigl(\delta^*_A(o_i, e \cdot m')\bigr)_i$$

D'où :

$$\boxed{\delta^*_{\sqrt{A}}(o, m) = \bigl(\delta^*_A(o_i, m)\bigr)_{i=0}^{n}}$$

### Q14 (II.9)
#### Solution
m ∈ L(√A) ⇔ δ*_√A(i_√A, m) ∈ T_√A. Posons (t_i)_i = δ*_√A((q_0,…,q_n), m) = (δ*_A(q_i, m))_i d'après Q13. Alors t_0 = δ*_A(q_0, m) = q_j pour un unique j ∈ [0,n]. Par définition de T_√A, (t_i) ∈ T_√A ⇔ t_j ∈ T_A. Or t_j = δ*_A(q_j, m), et d'après Q7 :

$$\delta^*_A(q_j, m) = \delta^*_A\bigl(\delta^*_A(q_0, m), m\bigr)$$

$$\delta^*_A\bigl(\delta^*_A(q_0, m), m\bigr) = \delta^*_A(q_0,\, m \cdot m)$$

Donc m ∈ L(√A) ⇔ δ*_A(i_A, m·m) ∈ T_A ⇔ m·m ∈ L(A) :

$$\boxed{m \in L(\sqrt{A}) \iff m \cdot m \in L(A)}$$

### Q15 (II.10)
#### Solution
D'après Q14, le langage reconnu par l'automate racine carrée est exactement la racine carrée du langage reconnu par A :

$$\boxed{L(\sqrt{A}) = \sqrt{L(A)}}$$

## Partie III — Algorithmique et programmation

### Q16 (III.1)
#### Solution
```ocaml
let rec lire i l =
  match (i, l) with
  | (1, v :: _) -> v
  | (k, _ :: q) -> lire (k - 1) q
  | _ -> 0;;   (* cas impossible si 1 <= i <= List.length l *)
```

La récursion porte sur la queue de la liste : chaque élément est parcouru au plus une fois, en O(i) ≤ O(n).

### Q17 (III.2)
#### Solution
Exécution de `trier([3, 1, 4, 2])` (t = copie de p = [3,1,4,2]) ; affichages de `print(i, j, t)` :

```text
0 0 [1, 3, 4, 2]
0 1 [1, 3, 4, 2]
0 2 [1, 3, 2, 4]
1 0 [1, 3, 2, 4]
1 1 [1, 2, 3, 4]
2 0 [1, 2, 3, 4]
```

Après exécution : `resultat = [1, 2, 3, 4]` (liste triée) et `exemple = [3, 1, 4, 2]` (inchangée, car `t = copy(p)` est une copie indépendante : les permutations de t ne touchent pas p).

Si l'on remplace `t = copy(p)` par `t = p`, les deux noms désignent la même liste : les échanges modifient `p` en place, donc à la fin `exemple = [1, 2, 3, 4]` (égal à `resultat`) ; les affichages intermédiaires seraient identiques.

### Q18 (III.3)
#### Solution
On utilise les invariants donnés (indices 1–n) : boucle externe, ∀k ∈ [n−i, n[, t_k ≤ t_{k+1} ∧ dom(t) = dom(p) ∧ codom(t) = codom(p) ; boucle interne, ∀k ∈ [1, j], t_k ≤ t_{j+1} ∧ dom(t) = dom(p) ∧ codom(t) = codom(p).

Initialisation : avant la boucle externe (i = 0), [n, n[ est vide et t = copy(p) donne dom(t) = dom(p), codom(t) = codom(p). Conservation de la boucle interne : si t_{j+1} < t_j, l'échange place en t_j l'ancien t_{j+1} et l'invariant ∀k ∈ [1,j−1], t_k ≤ t_j (ancien) assure t_k ≤ nouveau t_j pour k ≤ j−1, et t_j (nouveau) = ancien t_{j+1} ≤ t_{j+1} (nouveau) = ancien t_j ; les échanges conservent dom et codom. À la fin de la boucle interne (j = n−i−1), le plus grand élément de la tranche [1, n−i] est placé en t_{n−i}, d'où l'invariant externe au rang i+1.

À la fin de la boucle externe, l'invariant externe donne ∀k ∈ [1, n[, t_k ≤ t_{k+1}, et dom/codom sont conservés. Comme r = t :

(i) dom(r) = dom(p) = dom(s), donc n = m ;

$$\boxed{\mathrm{dom}(r) = \mathrm{dom}(s)}$$

(ii) les échanges ne changent que l'ordre, pas les valeurs :

$$\boxed{\mathrm{codom}(r) = \mathrm{codom}(s)}$$

(iii) d'après l'invariant externe final :

$$\boxed{\forall i \in [1, n[,\ r_i \leq r_{i+1}}$$

### Q19 (III.4)
#### Solution
La boucle externe exécute exactement n = len(p) itérations (range(len(t))) et la boucle interne j ∈ [0, n−i−1[ au plus n itérations ; chaque itération ne fait qu'une comparaison et éventuellement un échange, en temps constant. Les variantes (n − i) pour la boucle externe et (n − i − 1 − j) pour la boucle interne décroissent strictement vers 0 : le calcul se termine toujours, quelles que soient les valeurs de p.

### Q20 (III.5)
#### Solution
Le nombre de comparaisons vaut toujours Σ_{i=0}^{n−1} (n−i−1) = n(n−1)/2, quelles que soient les valeurs de p ; le nombre d'échanges est maximal quand chaque comparaison déclenche un échange, c'est-à-dire quand p est triée en ordre décroissant (exemples de pire cas : p = [n, n−1, …, 1], ou toute permutation décroissante).

Chaque itération est en O(1), donc le temps d'exécution au pire cas est :

$$\boxed{T(n) = \frac{n(n-1)}{2}}$$

donc :

$$\boxed{T(n) = O(n^2)}$$

### Q21 (III.6)
#### Solution
Même algorithme (tri à bulles), récursif, sans affichage :

```ocaml
let trier l =
  let n = List.length l in
  let rec interne i j t =
    if j >= n - i - 1 then t
    else
      match t with
      | a :: b :: q when b < a -> b :: interne i (j + 1) (a :: q)
      | a :: b :: q -> a :: interne i (j + 1) (b :: q)
      | _ -> t
  in
  let rec externe i t =
    if i >= n then t
    else externe (i + 1) (interne i 0 t)
  in
  externe 0 l;;
```

`interne i j t` traite la paire (t_j, t_{j+1}) et descend d'un cran ; `externe i` enchaîne les passes. Complexité O(n²), comme le tri à bulles itératif. Le résultat r vérifie (i), (ii), (iii) de Q18.

### Q22 (III.7)
#### Solution
Le quatrième arbre de l'exemple III.1 (racine 4, fils 3 et 2, fils gauche de 3 = 1 ; numérotation hiérarchique [4, 3, 2, 1]) s'écrit :

```ocaml
Noeud (Noeud (Noeud (Vide, 1, Vide), 3, Vide), 4, Noeud (Vide, 2, Vide));;
```

### Q23 (III.8)
#### Solution
$$\eta(\varnothing) = 0$$

Pour $a \neq \varnothing$ :

$$\eta(a) = 1 + \max\bigl(\eta(G(a)),\ \eta(D(a))\bigr)$$

### Q24 (III.9)
#### Solution
**Hauteur maximale** : l'arbre « peigne » (chaîne), où chaque nœud a au plus un fils non vide, a une hauteur égale au nombre n d'étiquettes : η = n. C'est le maximum car un chemin simple compte au plus n nœuds.

**Hauteur minimale** : l'arbre parfait rempli niveau par niveau (dernier niveau rempli de gauche à droite). Un arbre de hauteur h a au plus 2^k nœuds au niveau k (Q27), donc au plus 2^h − 1 nœuds au total ; ainsi n ≤ 2^h − 1, d'où h ≥ log₂(n+1), et la borne est atteinte (à l'arrondi supérieur) par l'arbre parfait :

$$\boxed{\eta_{\max} = n}$$

$$\boxed{\eta_{\min} = \lceil \log_2(n+1) \rceil}$$

### Q25 (III.10)
#### Solution
Dans la numérotation hiérarchique, la racine est N_1, puis viennent les nœuds de G(a) (indices 2 à 1+|G(a)|), puis ceux de D(a). D'où :

```ocaml
let rec taille a =
  match a with
  | Vide -> 0
  | Noeud (g, _, d) -> 1 + taille g + taille d;;

let rec lire i a =
  match a with
  | Noeud (g, v, d) ->
      if i = 1 then v
      else
        let tg = taille g in
        if i - 1 <= tg then lire (i - 1) g
        else lire (i - 1 - tg) d
  | Vide -> 0;;   (* cas impossible si 1 <= i <= |a| *)
```

La recherche descend d'un seul chemin racine → nœud visé ; chaque appel ne parcourt que la branche suivie (plus le calcul des tailles des sous-arbres gauches rencontrés).

### Q26 (III.11)
#### Solution
On calcule en une seule passe, pour chaque sous-arbre, un couple (O(a), maximum des étiquettes) :

```ocaml
let rec aux a =
  match a with
  | Vide -> (true, min_int)
  | Noeud (g, v, d) ->
      let (og, mg) = aux g in
      let (od, md) = aux d in
      (og && od && mg <= v && md <= v, max v (max mg md));;

let verifier a = fst (aux a);;
```

Chaque nœud n'est parcouru qu'une fois. `verifier a` renvoie `true` ssi O(a) : les fils vides sont traités avec la valeur min_int (élément neutre du max), et la condition E(G(a)) ≤ E(a) ∧ E(D(a)) ≤ E(a) est exactement mg ≤ v ∧ md ≤ v.

### Q27 (III.12)
#### Solution
Par récurrence sur p. Initialisation p = 0 : le niveau 0 contient la racine, soit 2^0 = 1 nœud. Hérédité : dans un arbre complet non vide, tout nœud d'un niveau p < η(a)−1 a deux fils non vides ; si le niveau p contient 2^p nœuds, le niveau p+1 en contient donc 2·2^p :

$$\boxed{\text{niveau } p \text{ contient } 2^p \text{ nœuds}}$$

### Q28 (III.13)
#### Solution
Un arbre complet non vide de hauteur p = η(a) a ses niveaux 0 à p−1 complets, donc son nombre de nœuds est :

$$\boxed{n = \sum_{k=0}^{p-1} 2^k}$$

$$\boxed{n = 2^p - 1}$$

### Q29 (III.14)
#### Solution
D'après Q28, n = 2^p − 1 avec p = η(a), donc :

$$\boxed{\eta(a) = \log_2(n+1)}$$


### Q30 (III.15)
#### Solution
Une seule passe renvoie, pour chaque sous-arbre, sa hauteur et deux booléens (complet à sa hauteur, parfait à sa hauteur) ; on applique la déf. III.7 :

```ocaml
type categorieArbre = Complet | Parfait | Quelconque;;

let analyser a =
  let rec aux a =
    match a with
    | Vide -> (0, true, true)   (* C_0 et P_0 *)
    | Noeud (g, v, d) ->
        let (hg, cg, pg) = aux g in
        let (hd, cd, pd) = aux d in
        let h = 1 + max hg hd in
        let c = (hg = h - 1) && (hd = h - 1) && cg && cd in
        let p =
          c
          || (hg = h - 1 && pg && hd = h - 2 && cd)
          || (hg = h - 1 && cg && hd = h - 2 && cd)
          || (hg = h - 1 && cg && hd = h - 1 && pd)
        in
        (h, c, p)
  in
  let (h, c, p) = aux a in
  if c then (h, Complet)
  else if p then (h, Parfait)
  else (h, Quelconque);;
```

Chaque nœud est visité une fois. (Les gardes « n ≠ 1 » de la déf. III.7 sont automatiques : h − 2 = −1 n'est jamais une hauteur.) Vérification sur l'exemple III.1 : arbre 1 → (4, Quelconque), arbre 2 → (3, Complet), arbres 3 et 4 → (3, Parfait).

### Q31 (III.16)
#### Solution
Les niveaux 0 à p−1 contiennent 2^p − 1 nœuds, donc le niveau p commence au numéro 2^p. Le nœud de numéro n ∈ [2^p, 2^{p+1}−1] a, à sa gauche dans le niveau p, tous les nœuds de numéros 2^p à n−1 :

$$\boxed{n - 2^p \text{ nœuds à sa gauche}}$$

### Q32 (III.17)
#### Solution
Les fils du nœud n (niveau p) sont les nœuds 2n et 2n+1, qui appartiennent au niveau p+1 ; le niveau p+1 commence au numéro 2^{p+1}. Le nombre de nœuds du niveau p+1 situés à gauche des fils de n est donc celui qui précède le nœud 2n :

$$\boxed{2n - 2^{p+1} = 2\,(n - 2^p)}$$

### Q33 (III.18)
#### Solution
Le nœud n est le (n − 2^p + 1)-ième nœud de son niveau p ; ses fils sont le (2(n − 2^p) + 1)-ième et le (2(n − 2^p) + 2)-ième nœuds du niveau p+1, qui commence au numéro 2^{p+1} :

$$\boxed{\text{fils gauche de } n = N_{2n}}$$

$$\boxed{\text{fils droit de } n = N_{2n+1}}$$

### Q34 (III.19)
#### Solution
D'après Q33, le père du nœud n (n ≥ 2) est le nœud de numéro ⌊n/2⌋ :

$$\boxed{\left\lfloor \frac{n}{2} \right\rfloor}$$

### Q35 (III.20)
#### Solution
D'après Q33/Q34, le chemin de la racine au nœud i est i, ⌊i/2⌋, …, 1 ; à chaque étape, la parité de i dit si l'on descend à gauche (i pair, fils 2·(i/2) = i) ou à droite (i impair) :

```ocaml
let rec lire i a =
  match a with
  | Noeud (g, v, d) ->
      if i = 1 then v
      else if i mod 2 = 0 then lire (i / 2) g
      else lire (i / 2) d
  | Vide -> 0;;   (* cas impossible si 1 <= i <= |a| *)
```

On ne parcourt que la branche menant de la racine au nœud i (un nœud par niveau), en O(η(a)) = O(log |a|).

### Q36 (III.21)
#### Solution
`construire l = aux2 l Vide`. Détail des appels pour `exemple = [1; 2; 3; 4; 5; 6]` (on note A1 = Noeud(Noeud(Vide,2,Vide),1,Noeud(Vide,3,Vide)), A2 = Noeud(Noeud(Vide,4,Vide),2,Noeud(Vide,5,Vide)), A3 = Noeud(A2,1,Noeud(Noeud(Vide,6,Vide),3,Vide))) :

1. `aux1 [1;2;3;4;5;6] Vide` → `(Noeud(Vide,1,Vide), [2;3;4;5;6])`
2. `aux2 [2;3;4;5;6] (Noeud(Vide,1,Vide))` appelle `aux1 [2;3;4;5;6] (Noeud(Vide,1,Vide))`
3. `aux1 [2;3;4;5;6] Vide` → `(Noeud(Vide,2,Vide), [3;4;5;6])`
4. `aux1 [3;4;5;6] Vide` → `(Noeud(Vide,3,Vide), [4;5;6])`
5. `aux1 [2;3;4;5;6] (Noeud(Vide,1,Vide))` → `(A1, [4;5;6])`
6. `aux2 [4;5;6] A1` appelle `aux1 [4;5;6] A1`
7. `aux1 [4;5;6] (Noeud(Vide,2,Vide))` appelle `aux1 [4;5;6] Vide`
8. `aux1 [4;5;6] Vide` → `(Noeud(Vide,4,Vide), [5;6])`
9. `aux1 [5;6] Vide` → `(Noeud(Vide,5,Vide), [6])`
10. `aux1 [4;5;6] (Noeud(Vide,2,Vide))` → `(A2, [6])`
11. `aux1 [6] (Noeud(Vide,3,Vide))` appelle `aux1 [6] Vide`
12. `aux1 [6] Vide` → `(Noeud(Vide,6,Vide), [])`
13. `aux1 [6] (Noeud(Vide,3,Vide))` → `(Noeud(Noeud(Vide,6,Vide),3,Vide), [])`
14. `aux1 [4;5;6] A1` → `(A3, [])`
15. `aux2 [] A3` appelle `aux1 [] A3`
16. `aux1 [] A3` → `(A3, [])`
17. `aux2 [] A3` → `A3`

Résultat final de `(construire exemple)` :

```ocaml
Noeud (Noeud (Noeud (Vide, 4, Vide), 2, Noeud (Vide, 5, Vide)),
       1,
       Noeud (Noeud (Vide, 6, Vide), 3, Vide));;
```

C'est l'arbre parfait à 6 nœuds dont la numérotation hiérarchique donne les étiquettes 1, 2, 3, 4, 5, 6 dans l'ordre.

### Q37 (III.22)
#### Solution
Lemme (remplissage en largeur) : par récurrence sur la structure de a, `aux1 s a` renvoie (b, r) où b s'obtient à partir de a en remplissant les fils vides des nœuds de a, parcourus niveau par niveau de gauche à droite, avec les éléments de s dans l'ordre ; r est le suffixe non consommé. (Cas a = Vide : création d'une feuille. Cas a = Noeud(g,v,d) : on remplit d'abord g, puis d avec le reste — c'est exactement l'ordre en largeur, et les étiquettes existantes v sont conservées.)

Si C_p(a), a a 2^p − 1 nœuds (niveaux 0 à p−1 complets, Q28) et exactement 2^p fils vides (les 2^{p−1} feuilles du niveau p−1 ont deux fils chacune). Les nouveaux nœuds sont donc créés aux numéros 2^p, 2^p+1, …, de gauche à droite.

(i) Les 2^p − 1 nœuds existants (numéros 1 à 2^p − 1) conservent leur étiquette :

$$\forall i,\ 1 \leq i < 2^p \implies E(N_i(b)) = E(N_i(a))$$

(ii) Si m = 0, `aux1 [] a = (a, [])`, donc b = a avec C_p(b) et r = [] (n = 0).

(iii) Si 1 ≤ m < 2^p, les m éléments de s remplissent les m premiers vides du niveau p (numéros 2^p à 2^p + m − 1), alignés à gauche, et r = [] (n = 0) ; les niveaux 0 à p−1 étant complets, b est parfait de hauteur p+1 (P_{p+1}(b)), et :

$$\forall i \in \mathrm{dom}(s),\ E\bigl(N_{i + 2^p - 1}(b)\bigr) = s_i$$

(iv) Si m ≥ 2^p, les 2^p premiers éléments remplissent tout le niveau p : b est complet de hauteur p+1 (C_{p+1}(b)), il reste n = m − 2^p éléments, et pour i ∈ [1, n], r_i = s_{i + 2^p − 1}.

### Q38 (III.23)
#### Solution
`construire s = aux2 s Vide`, et aux2 enchaîne les appels à aux1 jusqu'à épuisement de la liste. Par récurrence sur les appels à aux2, en appliquant Q37 : si à un appel `aux2 l a` on a C_p(a) avec 2^p − 1 nœuds déjà remplis, alors ou bien |l| < 2^p et le résultat est parfait de hauteur p+1 avec r = [] (arrêt), ou bien |l| ≥ 2^p et l'appel suivant repart d'un arbre complet C_{p+1} avec le suffixe r. Chaque tour consomme au moins un élément, donc on s'arrête (Q39). Le résultat a = construire s vérifie :

(i) a est parfait de hauteur p (dernier niveau rempli de gauche à droite) : P_p(a) ;

(ii) chaque élément de s crée exactement un nœud :

$$\boxed{|a| = m}$$

(iii) les niveaux 0 à p−2 sont complets et le niveau p−1 contient au moins un nœud :

$$\boxed{2^{p-1} \leq m < 2^p}$$

(iv) par l'ordre de remplissage en largeur (Q37), le i-ème élément de s occupe le nœud de numéro i :

$$\boxed{\forall i \in \mathrm{dom}(s),\ E(N_i(a)) = s_i}$$

### Q39 (III.24)
#### Solution
- **aux1** : récurrence structurelle sur a. Chaque appel récursif porte sur un sous-arbre strict (g ou d), donc la taille de l'arbre décroît strictement : terminaison.
- **aux2** : si l = [], retour immédiat. Sinon, `aux1 l a` consomme au moins un élément de l (récurrence sur a : si a = Vide et l = t::q, on consomme t ; si a = Noeud(g,v,d), l'appel à `aux1 l g` consomme au moins un élément par hypothèse de récurrence). Le suffixe rl est donc strictement plus court que l : la variante |l| décroît strictement, aux2 termine.
- **construire** l = aux2 l Vide termine donc pour toute liste l.

### Q40 (III.25)
#### Solution
Pire cas en nombre d'appels récursifs : n'importe quelle séquence de taille n, par exemple s = [1; 2; …; n] (ou une taille n = 2^k, où la dernière passe parcourt un arbre de 2^k − 1 nœuds pour n'y ajouter qu'un élément). Majoration : chaque appel de aux2 à aux1 consomme au moins un élément de la liste, donc il y a au plus n passes ; chaque passe appelle aux1 sur un arbre d'au plus n nœuds, et aux1 effectue au plus un appel récursif par nœud visité (récurrence sur un seul sous-arbre à chaque nœud), soit O(n) appels par passe. Au total :

$$\boxed{\text{nombre d'appels récursifs} \leq n \times O(n) = O(n^2)}$$

### Q41 (III.26)
#### Solution
Le résultat doit être un tas contenant les étiquettes de g, de d et v : sa racine est le maximum de {v, E(g), E(d)}. Si v est ce maximum, Noeud(g, v, d) convient (g et d sont des tas, donc toutes leurs étiquettes sont ≤ leurs racines ≤ v). Sinon, le maximum est la racine de g (resp. d) : on la met à la racine du résultat et on « place » v récursivement dans ce sous-arbre, ce qui ne parcourt qu'une branche :

```ocaml
let rec placer g v d =
  match (g, d) with
  | (Vide, Vide) -> Noeud (Vide, v, Vide)
  | (Noeud (gg, vg, gd), _) ->
      let ed = match d with Vide -> min_int | Noeud (_, vd, _) -> vd in
      if v >= vg && v >= ed then Noeud (g, v, d)
      else if vg >= ed then Noeud (placer gg v gd, vg, d)
      else (match d with
            | Noeud (dg, vd, dd) -> Noeud (g, vd, placer dg v dd)
            | Vide -> Noeud (g, v, d))   (* cas inatteignable *)
  | (Vide, Noeud (dg, vd, dd)) ->
      if v >= vd then Noeud (g, v, d)
      else Noeud (g, vd, placer dg v dd);;
```

Le résultat est un tas : la racine est le max de toutes les étiquettes, et les sous-arbres restent des tas par hypothèse de récurrence. La hauteur vaut 1 + max(η(g), η(d)) (perfect, puisque η(g) = η(d) ou η(g) = η(d)+1 et les appels récursifs préservent cette propriété). On parcourt au plus une branche de g ou de d.

### Q42 (III.27)
#### Solution
Modification la plus simple : dans `aux1`, remplacer la reconstruction `Noeud(rga, v, d)` (resp. `Noeud(rga, v, rda)`) par `placer rga v d` (resp. `placer rga v rda`), qui réorganise en tas le nœud de valeur v et de fils rga et rda (déjà tas par hypothèse de récurrence) :

```ocaml
let construire l =
  let rec aux1 l a =
    match l, a with
    | ([], _) -> (a, l)
    | (t :: q, Vide) -> (Noeud (Vide, t, Vide), q)
    | (_, Noeud (g, v, d)) ->
        (match aux1 l g with
         | (rga, []) -> (placer rga v d, [])
         | (rga, rgl) ->
             (match aux1 rgl d with
              | (rda, rdl) -> (placer rga v rda, rdl)))
  in
  let rec aux2 l a =
    match aux1 l a with
    | (ra, []) -> ra
    | (ra, rl) -> aux2 rl ra
  in
  aux2 l Vide;;
```

L'arbre résultat reste parfait (même structure que `construire`) et devient un tas (T(a) = P(a) ∧ O(a)).

### Q43 (III.28)
#### Solution
Convention : le tableau a est indicé à partir de 0 et a[i−1] contient l'étiquette du nœud i ; f est le numéro du dernier nœud. `placer(r, a, f)` fait descendre la valeur de la case r le long d'une branche tant qu'un fils est plus grand (percolation descendante) :

```python
def placer(r, a, f):
    i = r
    while 2*i <= f:                      # le noeud i a au moins un fils
        j = 2*i                          # fils gauche
        if 2*i + 1 <= f and a[2*i] > a[2*i - 1]:
            j = 2*i + 1                  # le fils droit est le plus grand
        if a[i-1] >= a[j-1]:
            break                        # propriete de tas satisfaite en i
        a[i-1], a[j-1] = a[j-1], a[i-1]  # echange
        i = j                            # on continue sous le fils
```

Seules des cases d'indices ≥ r sont modifiées (les fils de r), la boucle suit une seule branche (O(log f)), et à la fin N_r(a′) est un tas : les sous-arbres fils étaient des tas et la percolation rétablit la propriété à la racine. La fonction n'est pas récursive.

### Q44 (III.29)
#### Solution
On applique `placer` à tous les nœuds internes, du dernier niveau vers la racine (les feuilles sont déjà des tas) :

```python
def entasser(a):
    n = len(a)                # dernier noeud : f = n
    for r in range(n//2, 0, -1):
        placer(r, a, n)
```

Après l'appel, a′ est un arbre parfait (structure inchangée) et un tas : par récurrence descendante, quand on traite le nœud r, ses deux sous-arbres sont déjà des tas, donc `placer(r, a, n)` fait de N_r(a′) un tas. codom(a′) = codom(a) (seules des permutations de cases). Non récursif.

### Q45 (III.30)
#### Solution
Quatrième arbre de l'exemple III.1 : tas initial, tableau [4, 3, 2, 1] (numérotation hiérarchique) :

```text
étape 0 :        4            tableau du tas : [4, 3, 2, 1]
               3   2         séquence triée : [_, _, _, _]
              1
```

Étape 1 : la racine 4 (max) est placée en dernière position de la séquence triée ; le dernier nœud (4, étiquette 1) est supprimé et son étiquette 1 remplace la racine → arbre parfait [1, 3, 2] ; les sous-arbres de la racine (3 et 2) sont des tas ; `placer(1, a, 3)` échange 1 et 3 → tas [3, 1, 2] :

```text
étape 1 :        3            tas : [3, 1, 2]      triée : [_, _, _, 4]
               1   2
```

Étape 2 : racine 3 → position 3 ; dernier nœud (3, étiquette 2) supprimé, 2 à la racine → [2, 1] ; `placer(1, a, 2)` : fils gauche 1 ≤ 2, rien à faire → tas [2, 1] :

```text
étape 2 :        2            tas : [2, 1]         triée : [_, _, 3, 4]
               1
```

Étape 3 : racine 2 → position 2 ; dernier nœud (2, étiquette 1) supprimé, 1 à la racine → [1] ; tas [1] :

```text
étape 3 :        1            tas : [1]            triée : [_, 2, 3, 4]
```

Étape 4 : racine 1 → position 1 ; tas vide, fin :

```text
résultat :                    triée : [1, 2, 3, 4]
```

### Q46 (III.31)
#### Solution
```python
def trier(s):
    n = len(s)
    entasser(s)                 # s devient un tas (max en racine)
    for k in range(n-1, 0, -1):
        s[0], s[k] = s[k], s[0]  # le max (racine) est placé en position k
        placer(1, s, k)         # on retasse le tas sur les noeuds 1..k
```

Après `entasser(s)`, s est un tas. À chaque tour, on échange la racine (le maximum courant) avec le dernier nœud du tas, ce qui place le max à sa position définitive en fin de tableau, puis `placer(1, s, k)` rétablit le tas sur les k premiers nœuds (les fils de la racine sont des tas). À la fin, codom(s′) = codom(s) et le tableau est trié par ordre croissant. Non récursif, en O(n log n).

### Q47 (III.32)
#### Solution
On supprime le dernier nœud N_i (i = |a|) en suivant sa branche (Q33/Q34), on récupère son étiquette v, et on replace v à la racine avec `placer` (Q41) — les sous-arbres de la racine sont des tas :

```ocaml
let rec taille a =
  match a with
  | Vide -> 0
  | Noeud (g, _, d) -> 1 + taille g + taille d;;

(* supprime le dernier noeud N_i de l'arbre parfait a (i = |a|)
   et renvoie (arbre restant, etiquette de N_i) *)
let rec sans_dernier i a =
  match a with
  | Noeud (g, v, d) when i = 1 -> (Vide, v)
  | Noeud (g, v, d) ->
      if i mod 2 = 0 then
        let (g', v') = sans_dernier (i / 2) g in
        (Noeud (g', v, d), v')
      else
        let (d', v') = sans_dernier (i / 2) d in
        (Noeud (g, v, d'), v')
  | Vide -> (Vide, 0);;

let remonter i a =
  let (a', v) = sans_dernier i a in
  match a' with
  | Vide -> Vide
  | Noeud (g, _, d) -> placer g v d;;
```

`sans_dernier` descend d'un seul chemin (racine → dernier nœud) : si i est pair, N_i(a) = N_{i/2}(G(a)) et i/2 = |G(a)| ; si i est impair, N_i(a) = N_{i/2}(D(a)) et i/2 = |D(a)|. Le résultat est un tas de taille |a| − 1, contenant toutes les étiquettes de a sauf E(a). On parcourt au plus la branche de la racine au dernier nœud, puis une branche dans `placer`.

### Q48 (III.33)
#### Solution
On construit un tas parfait à partir de la liste (variante de `construire`, Q42), puis on extrait le maximum à chaque tour avec `remonter` (Q47) :

```ocaml
let construire_tas l =          (* construire modifiee, question III.27 *)
  let rec aux1 l a =
    match l, a with
    | ([], _) -> (a, l)
    | (t :: q, Vide) -> (Noeud (Vide, t, Vide), q)
    | (_, Noeud (g, v, d)) ->
        (match aux1 l g with
         | (rga, []) -> (placer rga v d, [])
         | (rga, rgl) ->
             (match aux1 rgl d with
              | (rda, rdl) -> (placer rga v rda, rdl)))
  in
  let rec aux2 l a =
    match aux1 l a with
    | (ra, []) -> ra
    | (ra, rl) -> aux2 rl ra
  in
  aux2 l Vide;;

let rec trier l =
  let a = construire_tas l in
  let rec extrait a acc =
    match a with
    | Vide -> List.rev acc
    | Noeud (_, v, _) -> extrait (remonter (taille a) a) (v :: acc)
  in
  extrait a [];;
```

`construire_tas l` est un tas parfait contenant les valeurs de l ; à chaque tour, la racine est le maximum restant, `remonter` le retire (l'arbre restant est un tas de taille un de moins) ; la liste acc contient les maxima dans l'ordre décroissant, renversée à la fin. `trier l` renvoie une liste triée contenant les mêmes valeurs que l. Toutes les fonctions sont récursives (ou appellent des auxiliaires récursives), sans boucle ni référence ni exception.

## Bilan

- **Partie I (logique)** : « exactement une vraie parmi trois » se traduit par une disjonction de trois conjonctions (ou clauses (¬Ai ∨ ¬Aj)) ; on exploite les implications entre affirmations (A3 ⇒ A2, A1 ⇒ A2, A1 ⇒ A3) pour résoudre (De Morgan) ou lire la table de vérité. Q1 : formule exacte-un ; Q3 : (G, L) = (faux, vrai) ; Q5 : (S, I, R) = (vrai, faux, faux), avec A3 = R ∨ I seule complétion compatible.
- **Partie II (automates)** : L(E) = b(ab)*(a ∪ ba*) ; √L(E) = {b} ∪ (ba)^+ ; construction de √A par tuples (Q_A^{n+1}), preuve par récurrence de δ*_√A(o,m) = (δ*_A(o_i,m))_i, d'où L(√A) = √L(A) ; sur l'exemple, √E émondé a 5 états. Q9 : L ⊆ √(L²) (stricte en général), L et (√L)² non comparables.
- **Partie III (algorithmique)** : tri à bulles — invariants de boucle, terminaison, pire cas = entrée décroissante, complexité Θ(n²) en comparaisons ; CaML récursif sans boucle. Arbres : η(∅)=0, η(a)=1+max(η(G),η(D)) ; complet de hauteur p → 2^p−1 nœuds, η = log₂(n+1) ; parfait → niveaux remplis de gauche à droite ; numérotation hiérarchique : fils de n = 2n, 2n+1, père = ⌊n/2⌋, niveau p commence en 2^p ; `construire` remplit en largeur (O(n²) en appels récursifs au pire cas majore). Tas : `placer` (percolation d'une branche), `entasser` (Python, bottom-up), tri par tas O(n log n) dans les deux implantations.
- **Limites de la source** : figures illisibles (automate E, arbres de l'exemple III.1) mais données textuelles suffisantes ; A3 de I.5 tronquée (complétion déduite : R ∨ I) ; exposants de II.4 lus comme √(L²) et (√L)². Ces limites sont détaillées dans la revue.
