# CCINP MP — Informatique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MP, session 2018 (épreuve MPIN007, jeudi 3 mai, 14 h – 18 h, calculatrices interdites). Le sujet comporte **trois parties indépendantes et 38 questions** :

- **Partie I — Logique et calcul des propositions (Q1–Q10)** : trois énigmes de « boîtes à clés » traduites en formules du calcul propositionnel, simplifiées puis résolues (tables de vérité) ;
- **Partie II — Automates (Q11–Q19)** : résiduels et congruence de Nerode, automate minimal d'un langage régulier, algorithme de recherche des états équivalents (table de Moore) appliqué à un automate à 6 états, construction de l'automate minimal ;
- **Partie III — Algorithmique et programmation (Q20–Q38)** : compression de données en trois couches — transformation de Burrows-Wheeler (CAML), codage par plages RLE (Python), codage de Huffman (Python).

**Limite de la source** : le sujet a été extrait en texte brut ; les représentations graphiques demandées en Q17 et Q19 sont restituées en texte précis (table de transition, liste des flèches, schéma en bloc texte), aucune figure SVG n'étant produite dans ce lot. Aucune valeur non déductible du texte n'est inventée.

## Partie I — Logique et calcul des propositions

**I.1 — Première épreuve (Q1–Q4).** On note $P_i$ la proposition « la boîte $i$ contient une clé verte » (une clé rouge équivaut donc à $\neg P_i$).

### Q1
#### Solution
« Une au moins des deux boîtes contient une clé verte » se traduit par la disjonction :

$$\boxed{P_1 \lor P_2}$$

### Q2
#### Solution
« Il y a une clé rouge dans l'autre boîte » : l'autre boîte (que la boîte 2) est la boîte 1, et une clé rouge dans la boîte 1 s'écrit $\neg P_1$ :

$$\boxed{\neg P_1}$$

### Q3
#### Solution
Notons $A_1 = P_1 \lor P_2$ et $A_2 = \neg P_1$ les deux inscriptions. « Vraies toutes les deux ou fausses toutes les deux » est l'équivalence $A_1 \Leftrightarrow A_2$. En développant $(A \Leftrightarrow B) \equiv (A \land B) \lor (\neg A \land \neg B)$ :

$$A_1 \land A_2 \equiv (P_1 \lor P_2) \land \neg P_1$$

$$\equiv (P_1 \land \neg P_1) \lor (P_2 \land \neg P_1)$$

$$\equiv \neg P_1 \land P_2$$

et d'autre part :

$$\neg A_1 \land \neg A_2 \equiv \neg(P_1 \lor P_2) \land P_1$$

$$\equiv \neg P_1 \land \neg P_2 \land P_1 \equiv \bot$$

L'affirmation de l'animateur se simplifie donc en :

$$\boxed{\neg P_1 \land P_2}$$

(une seule occurrence de chaque $P_i$).

### Q4
#### Solution
La formule $\neg P_1 \land P_2$ signifie : la boîte 1 contient une clé **rouge** et la boîte 2 une clé **verte**. Pour continuer le jeu à coup sûr, il faut choisir :

$$\boxed{\text{la boîte 2}}$$

**I.2 — Deuxième épreuve (Q5–Q6).**

### Q5
#### Solution
- Boîte 1 : « Il y a une clé rouge dans cette boîte, ou bien il y a une clé verte dans la boîte 2 » :

$$\boxed{\neg P_1 \lor P_2}$$

- Boîte 2 : « Il y a une clé verte dans la boîte 1 » :

$$\boxed{P_1}$$

### Q6
#### Solution
Avec $B_1 = \neg P_1 \lor P_2$ et $B_2 = P_1$, l'affirmation de l'animateur s'écrit $B_1 \Leftrightarrow B_2$. En développant :

$$B_1 \land B_2 \equiv (\neg P_1 \lor P_2) \land P_1$$

$$\equiv (\neg P_1 \land P_1) \lor (P_2 \land P_1) \equiv P_1 \land P_2$$

et :

$$\neg B_1 \land \neg B_2 \equiv \neg(\neg P_1 \lor P_2) \land \neg P_1 \equiv (P_1 \land \neg P_2) \land \neg P_1 \equiv \bot$$

Donc :

$$\boxed{P_1 \land P_2}$$

**Les deux boîtes contiennent une clé verte** : on peut choisir indifféremment l'une ou l'autre (les deux font gagner la deuxième clé verte).

**I.3 — Troisième épreuve (Q7–Q10).** On note $V_i$ « la boîte $i$ contient la clé verte », $R_i$ « la boîte $i$ contient la clé rouge », $E_i$ « la boîte $i$ est vide ».

### Q7
#### Solution
- Boîte 1 : « La boîte 3 est vide » :

$$\boxed{I_1 = E_3}$$

- Boîte 2 : « La clé rouge est dans la boîte 1 » :

$$\boxed{I_2 = R_1}$$

- Boîte 3 : « Cette boîte est vide » :

$$\boxed{I_3 = E_3}$$

### Q8
#### Solution
L'animateur affirme : l'inscription de la boîte à la clé verte est vraie, celle de la boîte à la clé rouge est fausse, celle de la boîte vide est vraie. Avec les contraintes de structure (exactement une clé verte, une clé rouge, une boîte vide, en des boîtes distinctes), la formule synthétisant cette information est :

$$\bigwedge_{i=1}^{3}\Big( (V_i \Rightarrow I_i) \land (R_i \Rightarrow \neg I_i) \land (E_i \Rightarrow I_i) \Big)$$

accompagnée de « exactement un $V_i$, un $R_j$, un $E_k$ vrais, d'indices deux à deux distincts » :

$$\left(\bigvee_{i=1}^{3} V_i\right) \land \bigwedge_{i \neq j} \neg(V_i \land V_j) \land \left(\bigvee_{i=1}^{3} R_i\right) \land \bigwedge_{i \neq j} \neg(R_i \land R_j) \land \left(\bigvee_{i=1}^{3} E_i\right) \land \bigwedge_{i \neq j} \neg(E_i \land E_j)$$

### Q9
#### Solution
Supposons la clé verte dans la boîte 2, c'est-à-dire $V_2$ vraie. Alors l'inscription de la boîte 2 est vraie : $I_2 = R_1$ est vraie, donc la boîte 1 contient la clé rouge. L'inscription de la boîte 1 (boîte rouge) est alors fausse : $I_1 = E_3$ est fausse, soit $\neg E_3$. Mais la boîte 1 contient la clé rouge et la boîte 2 la clé verte : la boîte 3 est nécessairement vide, donc $E_3$ est vraie. On aboutit à $E_3$ et $\neg E_3$ :

$$\boxed{\text{contradiction : la clé verte ne peut pas être dans la boîte 2}}$$

### Q10
#### Solution
Testons $V_3$ : l'inscription de la boîte 3 serait vraie, soit $E_3$, ce qui contredit $V_3$ (une boîte ne peut être à la fois verte et vide). Reste $V_1$ : l'inscription de la boîte 1 est vraie, donc $E_3$ : la boîte 3 est vide ; alors $I_3 = E_3$ est vraie, conforme à la règle de la boîte vide. La boîte 2 contient donc la clé rouge, et son inscription $I_2 = R_1$ doit être fausse : $R_1$ est bien fausse puisque la boîte 1 contient la clé verte. Tout est cohérent :

$$\boxed{\text{boîte 1 : clé verte ; boîte 2 : clé rouge ; boîte 3 : vide}}$$

Il faut choisir la **boîte 1**.

## Partie II — Automates

### Q11
#### Solution
Par définition, $a^{-1}L = \{v \in \Sigma^* : av \in L\}$. On teste chaque mot de $L = \{ab, ba, aab\}$ :

- $a\,b \in L$ donne $v = b$ ;
- $a\,v = ba$ est impossible (le mot commencerait par $b$) ;
- $a\,v = aab$ donne $v = ab$.

$$\boxed{a^{-1}L = \{b,\, ab\}}$$

### Q12
#### Solution
**Équivalence.** Pour tout $u$, $u^{-1}L = u^{-1}L$ (réflexivité) ; si $u^{-1}L = v^{-1}L$ alors $v^{-1}L = u^{-1}L$ (symétrie) ; si $u^{-1}L = v^{-1}L$ et $v^{-1}L = w^{-1}L$ alors $u^{-1}L = w^{-1}L$ (transitivité). $\sim_L$ est donc une relation d'équivalence.

**Compatibilité à droite.** Soit $u \sim_L v$, c'est-à-dire $u^{-1}L = v^{-1}L$, et soit $w \in \Sigma^*$. Pour tout $x \in \Sigma^*$ :

$$uwx \in L \Leftrightarrow wx \in u^{-1}L$$

Donc $(uw)^{-1}L = \{x : wx \in u^{-1}L\}$. Comme $u^{-1}L = v^{-1}L$ :

$$(uw)^{-1}L = \{x : wx \in v^{-1}L\} = (vw)^{-1}L$$

Ainsi $uw \sim_L vw$.

### Q13
#### Solution
Pour $u \in \{a,b\}^*$ : $u^{-1}L = \{w : |uw|_a \equiv 0 \mod 3\} = \{w : |w|_a \equiv -|u|_a \mod 3\}$. Le résiduel ne dépend donc que de $|u|_a \mod 3$, d'où :

$$u \sim_L v \Leftrightarrow |u|_a \equiv |v|_a \pmod 3$$

- (i) $|b|_a = 0$ et $|ab|_a = 1$ : $0 \not\equiv 1 \mod 3$, donc $b \not\sim_L ab$ ;
- (ii) $|aba|_a = 2$ et $|bab|_a = 1$ : $2 \not\equiv 1 \mod 3$, donc $aba \not\sim_L bab$ ;
- (iii) $|abbaba|_a = 3$ et $|aaa|_a = 3$ : $3 \equiv 3 \equiv 0 \mod 3$, donc :

$$\boxed{abbaba \sim_L aaa}$$

### Q14
#### Solution
Soit $A = (Q, \Sigma, q_0, F, \delta)$ un automate déterministe fini reconnaissant $L$. Pour tout $u \in \Sigma^*$, en posant $q = \delta^*(q_0, u)$, on admet que $u^{-1}L = q^{-1}F$. L'application $u \mapsto u^{-1}L$ prend donc ses valeurs dans l'ensemble fini $\{q^{-1}F : q \in Q\}$ : 

$$Q_L = \{u^{-1}L : u \in \Sigma^*\} \subseteq \{q^{-1}F : q \in Q\}$$

$$\boxed{|Q_L| \leq |Q| < \infty}$$

L'automate minimal $A_L$ possède donc un nombre fini d'états.

### Q15
#### Solution
Si $p \in F$ et $q \in Q \setminus F$, le mot vide $\Lambda$ distingue la paire $(p,q)$ : en effet $\delta^*(p, \Lambda) = p \in F$ donc $\Lambda \in p^{-1}F$, tandis que $\delta^*(q, \Lambda) = q \notin F$ donc $\Lambda \notin q^{-1}F$. Ainsi $p^{-1}F \neq q^{-1}F$, et $(p,q)$ est distingué par un mot de longueur 0, d'où $(p,q) \in N_0$.

### Q16
#### Solution
Dans l'algorithme 1, l'ensemble $N_{k+1}$ n'est construit qu'à partir des paires de $N_k$ : une paire $(r,s)$ n'est ajoutée à $N_{k+1}$ que si $(\delta(r,a), \delta(s,a)) \in N_k$ pour un symbole $a$. Si $N_i = \emptyset$, la boucle « pour chaque paire $(p,q) \in N_i$ » ne produit donc rien et $N_{i+1} = \emptyset$ ; par récurrence immédiate, $N_j = \emptyset$ pour tout $j > i$.

### Q17
#### Solution
L'automate $A$ a pour table de transition ($q_0 = 4$, $F = \{2,5\}$) :

| $\delta$ | $a$ | $b$ |
|---|---|---|
| 1 | 2 | 1 |
| 2 | 4 | 3 |
| 3 | 6 | 2 |
| 4 | 5 | 1 |
| 5 | 1 | 6 |
| 6 | 6 | 2 |

Représentation graphique (conventions du sujet : états en cercles, flèche entrante sans étiquette sur l'état initial 4, double cercle sur les états finaux 2 et 5) :

```text
Flèches de l'automate A (état initial : 4 ; états finaux : 2 et 5, double cercle) :

  4 ──a──► 5        4 ──b──► 1        ──► 4   (flèche entrante sans étiquette)
  1 ──a──► 2        1 ──b──► 1   (boucle sur 1)
  2 ──a──► 4        2 ──b──► 3
  3 ──a──► 6        3 ──b──► 2
  5 ──a──► 1        5 ──b──► 6
  6 ──a──► 6   (boucle sur 6)     6 ──b──► 2
```

### Q18
#### Solution
**Initialisation** ($N_0$ : paires formées d'un état final et d'un état non final, distinguées par $\Lambda$, longueur 0) :

$$N_0 = \{(1,2), (2,3), (2,4), (2,6), (1,5), (3,5), (4,5), (5,6)\}$$

**Itération $k = 1$.** Pour chaque paire $(p,q) \in N_0$ et chaque symbole, on remonte aux antécédents : $(r,s)$ est ajouté à $N_1$ si $\delta(r,a) = p$ et $\delta(s,a) = q$ pour un $a$, et si $(r,s) \notin N_0$. On obtient :

$$N_1 = \{(1,3), (1,6), (3,4), (4,6)\}$$

(distinguées par un mot de longueur 1 : par exemple $b$ distingue $(1,3)$ car $\delta(3,b) = 2 \in F$ et $\delta(1,b) = 1 \notin F$).

**Itération $k = 2$.** En remontant depuis les paires de $N_1$, toutes les paires d'antécédents obtenues appartiennent déjà à $N_0 \cup N_1$ :

$$N_2 = \emptyset$$

L'algorithme s'arrête. La matrice de trace finale $T$ (symétrique, $T(i,j)$ = longueur du plus court mot distinguant $(i,j)$, vide sinon) est :

| $T$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | – | 0 | 1 | – | 0 | 1 |
| **2** | 0 | – | 0 | 0 | – | 0 |
| **3** | 1 | 0 | – | 1 | 0 | – |
| **4** | – | 0 | 1 | – | 0 | 1 |
| **5** | 0 | – | 0 | 0 | – | 0 |
| **6** | 1 | 0 | – | 1 | 0 | – |

Les couples non distingués (cases vides) sont $(1,4)$, $(2,5)$, $(3,6)$. Les classes d'équivalence de $\sim_A$ sont donc :

$$\boxed{[1]_A = [4]_A = \{1,4\}, \qquad [2]_A = [5]_A = \{2,5\}, \qquad [3]_A = [6]_A = \{3,6\}}$$

### Q19
#### Solution
L'automate minimal a pour états les trois classes $A = \{1,4\}$, $B = \{2,5\}$, $C = \{3,6\}$. L'état initial est $A$ (car $q_0 = 4 \in A$) et le seul état final est $B$ (car $F = \{2,5\} \subseteq B$). Les transitions se lisent sur un représentant : $\delta(1,a) = 2 \in B$, $\delta(1,b) = 1 \in A$, $\delta(2,a) = 4 \in A$, $\delta(2,b) = 3 \in C$, $\delta(3,a) = 6 \in C$, $\delta(3,b) = 2 \in B$ :

```text
Automate minimal (état initial A par flèche entrante ; B final, double cercle) :

        ┌──b──┐
        ▼     │           a
      ┌───┐   └────────► ┌─────┐
 ───► │ A │◄─────────── │((B))│◄────┐
      └───┘ ──a──►      └─────┘     │
                          │ b         │ b
                          ▼           │
                        ┌───┐         │
                        │ C │─────────┘
                        └─┬─┘
                      a ──┘ (boucle sur C)
```

 soit : $A \xrightarrow{a} B$, $A \xrightarrow{b} A$, $B \xrightarrow{a} A$, $B \xrightarrow{b} C$, $C \xrightarrow{a} C$, $C \xrightarrow{b} B$.

## Partie III — Algorithmique et programmation

**III.1 — Transformation de Burrows-Wheeler (Q20–Q33).** Le mot $\mu = \texttt{turlututu}$ a pour longueur $k = 9$ ; on lui adjoint le marqueur de fin : $\hat\mu = \texttt{turlututu|}$ (10 symboles), avec $|$ inférieur à tout symbole de $\Sigma$.

### Q20
#### Solution
Les lignes de $M$ sont les permutations circulaires successives (décalage à droite) de $\hat\mu$ :

```text
turlututu|
|turlututu
u|turlutut
tu|turlutu
utu|turlut
tutu|turlu
ututu|turl
lututu|tur
rlututu|tu
urlututu|t
```

### Q21
#### Solution
Une permutation à droite déplace le premier symbole en fin de liste ; on écrit une fonction récursive qui « pousse » la tête en queue :

```ocaml
let rec circulaire l =
  match l with
  | [] -> []
  | [x] -> [x]
  | x :: r ->
      let rec deplace x = function
        | [] -> [x]
        | y :: s -> y :: deplace x s
      in
      deplace x r
```

(`circulaire [1;2;3] = [2;3;1]`.)

### Q22
#### Solution
On itère `circulaire` autant de fois que le mot a de symboles (les rotations de $\hat\mu$ sont toutes distinctes grâce au marqueur) :

```ocaml
let rec matrice_mot m =
  let rec aux courant n =
    if n <= 0 then []
    else courant :: aux (circulaire courant) (n - 1)
  in
  aux m (List.length m)
```

(`matrice_mot (mu @ ['|'])` construit la matrice $M$ de la Q20.)

### Q23
#### Solution
On trie les lignes de $M$ par ordre lexicographique (avec $|$ inférieur à tout symbole). La matrice $M^* = P \cdot M$ et la permutation $P$ (ligne $i$ de $M^*$ = ligne $\sigma(i)$ de $M$) :

$$\sigma = \begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ 2 & 8 & 9 & 4 & 1 & 6 & 3 & 10 & 5 & 7 \end{pmatrix}$$

$$M^* = \begin{pmatrix}
\texttt{|turlututu} \\
\texttt{lututu|tur} \\
\texttt{rlututu|tu} \\
\texttt{tu|turlutu} \\
\texttt{turlututu|} \\
\texttt{tutu|turlu} \\
\texttt{u|turlutut} \\
\texttt{urlututu|t} \\
\texttt{utu|turlut} \\
\texttt{ututu|turl}
\end{pmatrix}$$

### Q24
#### Solution
Tri par insertion, récursif : pour trier $x :: r$, on trie $r$ puis on insère $x$ à sa place dans la liste triée :

```ocaml
let rec insere x = function
  | [] -> [x]
  | y :: r -> if compare x y <= 0 then x :: y :: r else y :: insere x r

let rec tri = function
  | [] -> []
  | x :: r -> insere x (tri r)
```

### Q25
#### Solution
```ocaml
let matrice_mot_triee m = tri (matrice_mot m)
```

(La comparaison de listes de caractères par `compare` est l'ordre lexicographique ; pour la BWT, l'ordre $\leq$ place `|` avant tous les symboles, on adapte donc la comparaison des caractères en conséquence, par exemple en donnant un poids négatif à `'|'` — voir Q28.)

### Q26
#### Solution
Deux permutations circulaires de $\hat\mu$ sont deux mots de longueur $k+1$. La comparaison lexicographique de deux tels mots parcourt les symboles jusqu'à la première différence, au plus après le dernier symbole :

$$\boxed{\text{au pire } k+1 \text{ comparaisons de symboles}}$$

### Q27
#### Solution
La matrice $M$ comporte $n = k+1$ lignes (les $k+1$ rotations de $\hat\mu$). Le tri par insertion compare au pire $\frac{n(n-1)}{2}$ paires de lignes, et chaque comparaison de lignes coûte au plus $n$ comparaisons de symboles (Q26). Au pire :

$$\frac{n(n-1)}{2} \times n = \frac{(k+1)k}{2} \times (k+1) = \frac{k(k+1)^2}{2}$$

$$\boxed{\text{complexité au pire : } \frac{k(k+1)^2}{2} = O(k^3) \text{ comparaisons de symboles}}$$

### Q28
#### Solution
On adjoint le marqueur, on construit $M^*$, et on récupère le dernier symbole de chaque ligne par une fonction récursive :

```ocaml
let rec dernier = function
  | [] -> failwith "dernier : liste vide"
  | [x] -> x
  | _ :: r -> dernier r

(* comparaison des symboles avec '|' inférieur à tout symbole *)
let poids c = if c = '|' then -1 else Char.code c
let compare_symbole c1 c2 = compare (poids c1) (poids c2)

let rec compare_mot m1 m2 =
  match m1, m2 with
  | [], [] -> 0
  | [], _ -> -1
  | _, [] -> 1
  | c1 :: r1, c2 :: r2 ->
      let c = compare_symbole c1 c2 in
      if c <> 0 then c else compare_mot r1 r2

let codageBWT mu =
  let m = mu @ ['|'] in
  List.map dernier (tri_cmp compare_mot (matrice_mot m))
```

où `tri_cmp compare_mot` est le tri par insertion de Q24 paramétré par la comparaison (avec `compare` pour Q24, `compare_mot` ici). La dernière colonne de $M^*$ donne :

$$\boxed{\mathrm{BWT}(\texttt{turlututu}) = \texttt{uruu|utttl}}$$

soit en CAML `['u';'r';'u';'u';'|';'u';'t';'t';'t';'l']`.

### Q29
#### Solution
Les lignes de $M^*$ étant triées par ordre lexicographique, leur première colonne est la liste triée des symboles de $\hat\mu$ (autant d'occurrences de chaque symbole que dans $\hat\mu$). Pour $\mathrm{BWT}(\mu) = \texttt{edngvnea|}$ (9 symboles : $e,d,n,g,v,n,e,a,|$, avec $|$ minimal) :

$$\boxed{\text{première colonne de } M^* = \texttt{|adeegnnv}}$$

### Q30
#### Solution
**Principe.** Notons $L$ la dernière colonne et $F$ la première. La $r$-ième occurrence d'un symbole $c$ dans $F$ correspond à la $r$-ième occurrence de $c$ dans $L$ (les rotations conservent l'ordre relatif des occurrences d'un même symbole). Si cette occurrence dans $L$ est à la ligne $j$, alors le deuxième symbole de la ligne $i$ est $F[j]$. Équivalent : on accole à chaque préfixe courant le symbole de $L$ de même rang, puis on trie.

Application : $L = \texttt{edngvnea|}$, $F = \texttt{|adeegnnv}$. La correspondance occurrence par occurrence donne la deuxième colonne :

$$\boxed{\text{deuxième colonne de } M^* = \texttt{vna|nedge}}$$

### Q31
#### Solution
**Principe.** À l'itération $n$, on dispose des $n-1$ premières colonnes (chaque ligne est un préfixe de longueur $n-1$, les lignes étant triées) et de la dernière colonne $L$. Le mot $L[i] :: \text{préfixe}_i$ est un sous-mot circulaire de longueur $n$ de $\hat\mu$ ; l'ensemble de ces mots, triés par ordre lexicographique, sont exactement les $n$ premières colonnes de $M^*$ dans l'ordre des lignes. La $n$-ième colonne est donc la dernière lettre des mots triés, et les nouveaux préfixes de longueur $n$ sont ces mots triés.

### Q32
#### Solution
**Algorithme itératif.** Partir des préfixes de longueur 1 : $F = \mathrm{tri}(L)$. Répéter, pour $n = 2$ à $|\hat\mu|$ : préfixes $\leftarrow$ tri lexicographique des mots $L[i] :: \text{préfixe}_i$ ; la colonne $n$ est la dernière lettre des préfixes triés. Après $|\hat\mu|$ itérations, on a reconstruit $M^*$ tout entière. Le mot original $\hat\mu$ est la ligne commençant par `|` (unique, donc première ligne) ; on enlève le `|` pour obtenir $\mu$.

### Q33
#### Solution
En appliquant l'algorithme de Q32 à $L = \texttt{edngvnea|}$, on reconstruit $M^*$ :

```text
|vendange
ange|vend
dange|ven
e|vendang
endange|v
ge|vendan
ndange|ve
nge|venda
vendange|
```

La ligne commençant par `|` est $\hat\mu = \texttt{|vendange}$, donc :

$$\boxed{\mu = \texttt{vendange}}$$

(vérification : la dernière colonne de $M^*$ est bien $\texttt{edngvnea|}$.)

**III.2 — Codage par plages RLE (Q34–Q36).**

### Q34
#### Solution
Le résultat `[(3,'a'),(1,'b'),(1,'a'),(2,'b')]` se représente naturellement par une **liste de couples (effectif, symbole)** :

$$\boxed{\texttt{list[tuple[int, str]]}}$$

### Q35
#### Solution
```python
def RLE(mot):
    code = []
    if mot == "":
        return code
    courant = mot[0]
    compte = 1
    for c in mot[1:]:
        if c == courant:
            compte += 1
        else:
            code.append((compte, courant))
            courant = c
            compte = 1
    code.append((compte, courant))
    return code
```

(`RLE("aaababb")` renvoie `[(3,'a'),(1,'b'),(1,'a'),(2,'b')]`, conforme à l'exemple de l'énoncé.)

### Q36
#### Solution
```python
def decodeRLE(codeRLE):
    mot = []
    for (n, c) in codeRLE:
        mot.append(n * c)
    return "".join(mot)
```

(`decodeRLE([(3,'a'),(1,'b'),(1,'a'),(2,'b')])` renvoie `"aaababb"`.)

**III.3 — Codage de Huffman (Q37–Q38).**

### Q37
#### Solution
Le mot $\mu = \texttt{turlututu}$ a pour effectifs : $u : 4$, $t : 3$, $r : 1$, $l : 1$. L'algorithme 2 construit :

```text
Étape 1 : plus petits poids r(1) et l(1) → nœud t1 de poids 2

        (2)
       0/ \1
     r(1) l(1)

Étape 2 : plus petits poids t1(2) et t(3) → nœud t2 de poids 5

          (5)
        0/  \1
      (2)   t(3)
     0/ \1
   r(1) l(1)

Étape 3 : plus petits poids u(4) et t2(5) → racine de poids 9

              (9)
            0/  \1
          u(4)  (5)
              0/ \1
             (2)  t(3)
            0/ \1
          r(1) l(1)
```

Les codes obtenus (branche gauche = 0, droite = 1) :

$$\boxed{u \mapsto 0, \qquad t \mapsto 11, \qquad r \mapsto 100, \qquad l \mapsto 101}$$

### Q38
#### Solution
Si tous les symboles ont le même nombre d'occurrences (soit $m$ symboles distincts), les fusions de l'algorithme 2 se font toujours entre nœuds de poids égaux ou croissants de façon régulière : l'arbre de Huffman est un **arbre binaire quasi complet** — chaque nœud interne a exactement deux fils, et les feuilles sont réparties sur les deux derniers niveaux, aux profondeurs $\lfloor \log_2 m \rfloor$ et $\lceil \log_2 m \rceil$. Les codes ont donc des longueurs ne différant pas de plus de 1.

## Bilan

- **Partie I (logique)** : traduire une phrase en formule propositionnelle ; « vraies toutes les deux ou fausses toutes les deux » = équivalence $A \Leftrightarrow B$, à développer en $(A \land B) \lor (\neg A \land \neg B)$ puis simplifier par l'algèbre de Boole (Q3, Q6) ; résoudre l'énigme en lisant la formule simplifiée (Q4, Q6, Q9, Q10).
- **Partie II (automates)** : résiduel $u^{-1}L = \{v : uv \in L\}$ ; $\sim_L$ est une congruence (compatible à droite) ; pour $L$ régulier, $u^{-1}L = q^{-1}F$ avec $q = \delta^*(q_0,u)$, donc l'automate minimal est fini (Q11–Q14). L'algorithme de réduction distingue d'abord final/non-final par $\Lambda$ ($N_0$), puis remonte les antécédents ; les paires jamais distinguées sont les classes de $\sim_A$ (Q15–Q18) ; l'automate minimal a pour états ces classes (Q19).
- **Partie III (compression)** : BWT = dernière colonne des rotations triées de $\hat\mu$ (CAML : `circulaire`, `matrice_mot`, `tri` par insertion, `codageBWT`) ; décodage par reconstruction colonne par colonne (propriété « occurrence à occurrence » entre première et dernière colonne) ; complexité du tri de $M$ : $O(k^3)$ comparaisons de symboles (Q20–Q33). RLE en Python : liste de couples `(effectif, symbole)`, fonctions itératives `RLE` et `decodeRLE` (Q34–Q36). Huffman : arbre construit par fusions des deux plus petits poids, branche gauche = 0 ; effectifs égaux → arbre quasi complet (Q37–Q38).
- **Limites** : les représentations graphiques de Q17 et Q19 sont données en texte (table de transition, listes de flèches, schémas en bloc texte), aucune figure SVG n'étant produite dans ce lot.
