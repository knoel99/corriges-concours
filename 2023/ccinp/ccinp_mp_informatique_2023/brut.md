# CCINP MP — Informatique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7bbd8aa4fc0dd3aa57431a322f66d8adfae0e144#diff-1d5d8a28a3e3ba75fb5b8d0e4cdf08fd31fbeb1c681470b9ad6d83f2ac3f4089) |

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MP, session 2023 (épreuve mutualisée avec E3A-Polytech, durée 4 h, calculatrices interdites). Le sujet comporte **trois parties indépendantes et 22 questions** :

- **Partie I — Programmation en OCaml : sélection du (k+1)e plus petit élément** (Q1 à Q9) : fonctions récursives pures sur les listes (longueur, insertion, tri par insertion, paquets de cinq, médianes, partage), puis traduction en OCaml de l'Algorithme 1 rectifié (méthode de la médiane des médianes) et preuve que sa complexité en nombre de comparaisons est linéaire dans le pire cas sur les listes sans répétition ;
- **Partie II — Recherche d'une clique de célébrités** (Q10 à Q16) : graphes orientés (les boucles $(s,s)$ sont des arêtes possibles), cliques et cliques de célébrités, unicité, réduction au graphe privé d'un sommet, puis algorithme d'élimination sur listes d'adjacence en Python, avec preuve par récurrence ;
- **Partie III — Étude d'une famille d'automates** (Q17 à Q22) : automates déterministes $A_{k,p}$ sur $\Sigma = \{0,1\}$ qui tiennent à jour la position modulo $p$ et la parité du nombre de 1 lus aux positions congrues à $k$ modulo $p$ ; propriétés de la fonction indicatrice $L_{k,p}$ (reconnaissance par un autre automate, additivité pour le XOR, effet de l'ajout de zéros en tête ou en queue).

En Partie I, aucun trait impératif d'OCaml n'est autorisé (pas de références, de tableaux, ni d'exceptions). En Partie II, un graphe $G = (S,A)$ sur $S = \{0,\dots,n-1\}$ est représenté en Python par sa liste d'adjacence $L_G = [\,[j \mid (i,j) \in A]\,]_i$.

## Partie I — Programmation en OCaml : sélection du (k+1)e plus petit élément

La section I.1 (Q1 à Q7) écrit les fonctions auxiliaires ; la section I.2 (Q8 à Q9) rectifie l'Algorithme 1 et borne sa complexité. En OCaml, `/` désigne la division entière : `(n + 4) / 5` vaut $\lceil n/5 \rceil$.

### Q1
#### Solution

```ocaml
let rec longueur l =
  match l with
  | [] -> 0
  | _ :: q -> 1 + longueur q
```

La récursion termine car la longueur de la liste diminue strictement à chaque appel. Coût : $O(n)$ en temps et en espace de pile.

### Q2
#### Solution

```ocaml
let rec insertion l a =
  match l with
  | [] -> [a]
  | t :: q -> if a <= t then a :: l else t :: insertion q a
```

Si `l` est triée par ordre croissant, `insertion l a` renvoie la liste triée obtenue en ajoutant `a`.

### Q3
#### Solution

```ocaml
let rec tri_insertion l =
  match l with
  | [] -> []
  | t :: q -> insertion (tri_insertion q) t
```

On trie récursivement la queue, puis on insère la tête dans le résultat.

### Q4
#### Solution

On suppose $0 \le n < \text{longueur}(l)$. Sur une liste vide, on ne peut fournir de valeur d'un type arbitraire `'a`. La branche correspondante boucle sans lever d'exception et reste inaccessible pour tout rang valide.

```ocaml
let rec selection_n l n =
  match l with
  | [] -> selection_n l n  (* hors du domaine de définition *)
  | t :: q -> if n = 0 then t else selection_n q (n - 1)
```

`selection_n [4;2;6;4;1;15] 3` renvoie bien `4` (élément de rang 3, le rang 0 étant la tête de liste).

### Q5
#### Solution

```ocaml
let rec paquets_de_cinq l =
  let rec decoupe n l =
    match l, n with
    | [], _ -> ([], [])
    | _, 0 -> ([], l)
    | t :: q, n ->
        let (p, r) = decoupe (n - 1) q in
        (t :: p, r)
  in
  match l with
  | [] -> []
  | _ ->
      let (p, r) = decoupe 5 l in
      p :: paquets_de_cinq r
```

La fonction auxiliaire `decoupe n l` partage `l` entre ses `min n (longueur l)` premiers éléments et le reste. On vérifie `paquets_de_cinq [3;4;2;1;5;6;3] = [[3;4;2;1;5];[6;3]]`.

### Q6
#### Solution

La définition de Q6 donne le rang $\lfloor n/2 \rfloor$ pour une liste non vide de longueur $n$. C'est aussi le rang utilisé à la ligne 11 de l'Algorithme 1. On suit cette définition, qui choisit la **médiane supérieure** quand $n$ est pair. L'exemple imprimé choisit la médiane inférieure.

```ocaml
let rec medians ll =
  match ll with
  | [] -> []
  | lk :: q ->
      let m = tri_insertion lk in
      selection_n m (longueur m / 2) :: medians q
```

On obtient `medians [[3;1;5;3;2];[4;3;1];[1;3];[5;1;2;4]] = [3;3;3;4]`. Pour reproduire le résultat `[3;3;1;2]` de l'exemple, il suffit de remplacer `longueur m / 2` par `(longueur m - 1) / 2`.

### Q7
#### Solution

```ocaml
let rec partage p l =
  match l with
  | [] -> ([], [], 0, 0)
  | t :: q ->
      let (l1, l2, n1, n2) = partage p q in
      if t < p then (t :: l1, l2, n1 + 1, n2)
      else if t > p then (l1, t :: l2, n1, n2 + 1)
      else (l1, l2, n1, n2)
```

`partage p l` renvoie les éléments strictement inférieurs à `p` dans `l1` et les éléments strictement supérieurs dans `l2`, ainsi que leurs longueurs `n1` et `n2`. Les $n-n_1-n_2$ occurrences de `p` n'appartiennent à aucune des deux listes.

### Q8
#### Solution

**Rectification de l'Algorithme 1.** Pour $k=n_1$, la ligne 17 cherche le minimum de `l2`, qui est strictement supérieur au pivot si cette liste est non vide. Or le rang $n_1$ est celui de la première occurrence du pivot. On corrige donc les lignes 13 à 17 en distinguant trois cas.

```ocaml
let rec selection l k =
  let n = longueur l in
  if n <= 5 then selection_n (tri_insertion l) k
  else
    let m = medians (paquets_de_cinq l) in
    let pivot = selection m ((n + 4) / 5 / 2) in
    let (l1, l2, n1, n2) = partage pivot l in
    if k < n1 then selection l1 k
    else if k < n - n2 then pivot
    else selection l2 (k - (n - n2))
```

Pour $0 \le k < n$, le cas de base donne le résultat par tri. Si $n>5$, la liste des médianes a $\lceil n/5\rceil<n$ éléments. Le pivot sélectionné parmi elles appartient à `l`, donc chaque sous-liste stricte est plus courte que `l`. Tous les appels récursifs se font ainsi sur des tailles strictement décroissantes.

Dans la liste triée, les rangs inférieurs à $n_1$ sont ceux de `l1` triée. Du rang $n_1$ au rang $n-n_2-1$ inclus, on trouve toutes les occurrences du pivot. À partir du rang $n-n_2$, le rang relatif dans `l2` triée est $k-(n-n_2)$. Par récurrence sur la longueur, `selection l k` renvoie donc le $(k+1)$-ième plus petit élément, même en présence de répétitions.

### Q9
#### Solution

Comme dans l'énoncé, $T(n)$ compte au pire les comparaisons entre éléments d'une liste **sans répétition**. Posons $C = 200 + T(55)$. Montrons par récurrence forte que, pour tout entier $n\ge 2$,

$$
T(n) \le C\,n.
$$

**Initialisation** ($2 \le n \le 55$). D'après l'indication du sujet, $T$ est croissante, donc :

$$
T(n) \le T(55) \le C\,n
$$

(car $n \ge 1$ et $C \ge T(55)$).

**Hérédité** ($n \ge 56$). Posons $m_1 = \lfloor (n+4)/5 \rfloor = \lceil n/5 \rceil$ et $m_2 = \lfloor 8n/11 \rfloor$. On a $12 \le m_1 \le (n+4)/5 < n$ et $40 \le m_2 \le 8n/11 < n$. La relation (I) donne

$$
T(n) \le T(m_1) + T(m_2) + 4n
$$

Par hypothèse de récurrence appliquée aux entiers $m_1$ et $m_2$ (qui vérifient $2 \le m_i < n$) :

$$
T(n) \le C\,m_1 + C\,m_2 + 4n
$$

$$
\begin{aligned}
T(n) &\le C\,\frac{n+4}{5} + C\,\frac{8n}{11} + 4n \\
     &= C\,\frac{51n+44}{55} + 4n .
\end{aligned}
$$

Il suffit de vérifier que $C\,\frac{51n+44}{55} + 4n \le C\,n$, ce qui équivaut à :

$$
n\,(C - 55) \ge 11C
$$

Or $C = 200 + T(55) \ge 200$, et la fonction $x \mapsto \frac{11x}{x-55}$ est décroissante pour $x > 55$, donc :

$$
\begin{aligned}
\frac{11C}{C-55} &\le \frac{11 \times 200}{200 - 55} \\
                 &= \frac{2200}{145} \\
                 &< 16 \le n .
\end{aligned}
$$

L'hérédité est établie. Pour tout entier $n\ge 2$, on a donc

$$
\boxed{T(n) \le (200 + T(55))\,n}
$$

**La sélection a donc une complexité $O(n)$ en nombre de comparaisons dans le pire cas sur les listes sans répétition.**

## Partie II — Recherche d'une clique de célébrités

Rappels de définitions : $G = (S,A)$ avec $A \subseteq S \times S$ (les boucles $(s,s)$ sont autorisées) ; $S' \subseteq S$ est une **clique** si $\forall (s_1,s_2) \in S' \times S',\ (s_1,s_2) \in A$ ;
$C$ est une **clique de célébrités** si c'est une clique et si $\forall (c,s) \in C \times S,\ ((s,c) \in A) \wedge ((c,s) \in A \Rightarrow s \in C)$.

Interprétation : une arête $(s,c)$ signifie « $s$ connaît $c$ » ; une célébrité est connue de tous et ne connaît que des célébrités.

### Q10
#### Solution

**Graphe $G_1$.** Si $C \neq \emptyset$ est une clique de célébrités et $c \in C$, alors tout sommet $s \in S$ vérifie $(s,c) \in A_1$ (en particulier la boucle $(c,c)$).

Les prédécesseurs dans $G_1$ sont : $0 \leftarrow \emptyset$, $1 \leftarrow \emptyset$, $2 \leftarrow \{1\}$, $3 \leftarrow \{1\}$,
$4 \leftarrow \emptyset$, $5 \leftarrow \{1\}$, $6 \leftarrow \{2\}$.

Aucun sommet n'est connu des 7 sommets de $S$ :

$$
\boxed{C_{G_1} = \emptyset \text{ : pas de clique de célébrités non vide dans } G_1}
$$

**Graphe $G_2$.** Le sommet $3$ vérifie $(s,3) \in A_2$ pour tout $s \in \{0,\dots,6\}$ (les arêtes $(0,3),(1,3),(2,3),(3,3),(4,3),(5,3),(6,3)$ figurent dans $A_2$),
et la seule arête sortant de $3$ est $(3,3)$. Donc :

$$
\boxed{C_{G_2} = \{3\}}
$$

($\{3\}$ est une clique car $(3,3) \in A_2$, et c'est une clique de célébrités d'après les deux propriétés ci-dessus.)

### Q11
#### Solution

Soient $C_1$ et $C_2$ deux cliques de célébrités non vides de $G$. Soient $c_1 \in C_1$ et $c_2 \in C_2$.
Comme $c_1$ est une célébrité et $c_2 \in S$ :

$$
(c_2, c_1) \in A
$$

Comme $c_2 \in C_2$ est une célébrité, $(c_2,c_1) \in A$ implique $c_1 \in C_2$. Ainsi $C_1 \subseteq C_2$. Par symétrie des rôles, $C_2 \subseteq C_1$. Donc $C_1 = C_2$ :

$$
\boxed{\text{Si elle existe, la clique de célébrités non vide est unique.}}
$$

### Q12
#### Solution

On pose $S'=S\setminus\{p\}$, $A'=A\cap(S'\times S')$ et $G'=(S',A')$. On note $C_{G'}$ sa clique de célébrités (éventuellement vide).

**a)** Supposons $C_{G'} = \emptyset$ et montrons que $C_G \in \{\emptyset, \{p\}\}$. Supposons $C_G \neq \emptyset$.

Si $p \notin C_G$, alors $C_G \subseteq S \setminus \{p\}$, et $C_G$ est une clique de célébrités de $G'$ :
pour $(c,s) \in C_G \times (S\setminus\{p\})$, on a $(s,c) \in A$ (célébrité dans $G$) et, comme $s,c \neq p$, $(s,c) \in A'$ ;
de plus $(c,s) \in A' \Rightarrow (c,s) \in A \Rightarrow s \in C_G$ ; enfin $C_G \times C_G \subseteq A$ donne $C_G \times C_G \subseteq A'$. Contradiction avec $C_{G'} = \emptyset$.

Donc $p \in C_G$.
Si $C_G$ contenait un élément $c \neq p$, alors $C_G \setminus \{p\}$ serait une clique de célébrités non vide de $G'$ (même vérification, tous les couples étant dans $(S\setminus\{p\})^2$), contredisant $C_{G'} = \emptyset$.

Donc $C_G = \{p\}$, d'où :

$$
C_G \in \{\emptyset,\ \{p\}\}
$$

**b)** Supposons $C_G \setminus \{p\} \neq \emptyset$. Alors $C := C_G \setminus \{p\}$ est une clique de célébrités non vide de $G'$ (vérification identique à celle de a), avec $p \notin C$). Par unicité (Q11) appliquée à $G'$ :

$$
\boxed{C_{G'} = C_G \setminus \{p\}}
$$

**c)** On suppose $C_{G'} \neq \emptyset$ et on fixe $c' \in C_{G'}$.

**i)** Supposons que $(p, c') \notin A$. Supposons aussi que $C_G \neq \emptyset$.
Si $p \notin C_G$, alors par b) $C_{G'} = C_G$, donc $c' \in C_G$, et comme tout sommet connaît $c'$, $(p,c') \in A$ — contradiction.

Donc $p \in C_G$. Si $C_G \neq \{p\}$, alors $C_G \setminus \{p\} \neq \emptyset$ et par b) $c' \in C_{G'} = C_G \setminus \{p\} \subseteq C_G$, d'où $(p,c') \in A$ — contradiction. Donc $C_G = \{p\}$ :

$$
C_G \in \{\emptyset,\ \{p\}\}
$$

**ii)** Supposons que $(c', p) \notin A$. Supposons aussi que $C_G \neq \emptyset$. Si $p \in C_G$, alors tout sommet connaît $p$, en particulier $(c',p) \in A$ — contradiction. Donc $p \notin C_G$, et par b) :

$$
C_G = C_{G'} \in \{\emptyset,\ C_{G'}\}
$$

**iii)** Supposons que $(p,c') \in A$ et $(c',p) \in A$. Supposons aussi que $C_G \neq \emptyset$.
Si $p \notin C_G$, par b) $C_G = C_{G'} \ni c'$, et la célébrité $c'$ de $G$ ne connaît que des éléments de $C_G$ : $(c',p) \in A \Rightarrow p \in C_G$ — contradiction.
Donc $p \in C_G$.

Comme $(p,c')\in A$, la célébrité $p$ connaît $c'$, d'où $c'\in C_G$.
Puisque $c'\ne p$, l'ensemble $C_G\setminus\{p\}$ est non vide. Par b), il est égal à $C_{G'}$. On obtient bien

$$
C_G \in \{\emptyset,\ \{p\} \cup C_{G'}\}
$$

### Q13
#### Solution

```python
def est_clique(L, R):
    for s1 in R:
        for s2 in R:
            if s2 not in L[s1]:
                return False
    return True
```

La double boucle parcourt tous les couples $(s_1, s_2) \in R \times R$, y compris les diagonaux $(s,s)$ : la définition exige en effet la boucle $(s,s) \in A$, c'est-à-dire $s \in L[s]$. Le test d'arête $(s_1, s_2) \in A$ s'écrit `s2 in L[s1]`.

### Q14
#### Solution

Déroulons l'Algorithme 2 sur $L_G = [[1,3,5],[0,2],[4,6],[2,4,5,6],[2],[2,3,4],[2,4,6]]$ ($n = 7$).

Rappel : $(s,c)$ est une arête ssi $c \in L_G[s]$, et $(c,s)$ est une arête ssi $s \in L_G[c]$ ;
on part de $C=[]$. À partir de la deuxième étape, $c$ est le premier élément de $C$ avant les tests.

$$
\begin{array}{c|c|cc|c|l}
s & c & (s,c)\in A & (c,s)\in A & t & C\ \text{après le tour} \\
\hline
0 & - & - & - & - & [0] \\
1 & 0 & \text{oui} & \text{oui} & \text{faux} & [0,1] \\
2 & 0 & \text{non} & \text{non} & \text{vrai} & [2] \\
3 & 2 & \text{oui} & \text{non} & \text{vrai} & [2] \\
4 & 2 & \text{oui} & \text{oui} & \text{faux} & [2,4] \\
5 & 2 & \text{oui} & \text{non} & \text{vrai} & [2,4] \\
6 & 2 & \text{oui} & \text{oui} & \text{faux} & [2,4,6]
\end{array}
$$

$$
\boxed{C = [2, 4, 6] \text{ en fin d'algorithme}}
$$

Remarque : $[2,4,6]$ n'est pas une clique de $G$ (par exemple la boucle $(2,2)$ n'est pas dans $A$ car $2 \notin L_G[2]$).
C'est cohérent : on vérifie que $C_G = \emptyset$ ici (aucun sommet n'est connu des 7 sommets), et l'Algorithme 2 ne garantit de renvoyer $C_G$ que lorsque $C_G \neq \emptyset$ (Q16).

### Q15
#### Solution

```python
def Clique_possible_C(G):
    n = len(G)
    C = []
    for s in range(n):
        if len(C) == 0:
            C.append(s)
        else:
            c = C[0]
            t = False
            if c not in G[s]:      # (s, c) n'est pas une arête de G
                C = [s]
                t = True
            if s not in G[c]:      # on garde C tel quel, même si C vient de devenir [s]
                t = True
            if not t:
                C.append(s)
    return C
```

### Q16
#### Solution

On identifie chaque liste de candidats à l'ensemble de ses éléments. Ils sont distincts et rangés dans l'ordre croissant, car les sommets sont traités dans cet ordre.

**Initialisation** ($n = 2$, $S = \{0,1\}$). Après $s=0$ : $C = [0]$.
À l'étape $s=1$, avec $c=0$ : si $(1,0) \notin A$ alors $C=[1]$ ;
sinon, si $(0,1) \notin A$ alors $C=[0]$ ; sinon $C=[0,1]$.

Or $C_G = \{0\}$ exige $(1,0) \in A$ (1 connaît 0) et $(0,1) \notin A$ (0 ne connaît que des célébrités) ;
$C_G = \{1\}$ exige $(0,1) \in A$ et $(1,0) \notin A$ ;
$C_G = \{0,1\}$ exige $(0,1),(1,0) \in A$ (clique). Dans chaque cas, $C = C_G$.

**Hérédité.** Supposons la propriété vraie pour tout graphe à $n-1$ sommets ($n \ge 3$). Soit $G$ sur $S = \{0,\dots,n-1\}$ avec $C_G \neq \emptyset$.
Posons $p = n-1$ et $G' = G[S \setminus \{p\}]$.

Les $n-1$ premières itérations de la boucle sur $G$ coïncident avec l'algorithme appliqué à $G'$ (à l'étape $s \le n-2$, les tests ne portent que sur des arêtes entre sommets de $\{0,\dots,n-2\}$).
Donc après l'étape $n-2$, $C = C' := \texttt{Clique\_possible\_C}(G')$.

- **Si $C_{G'} \neq \emptyset$** : par hypothèse de récurrence, $C' = C_{G'}$. Soit $c$ le premier élément de $C'$.
  Appliquons Q12(c) au graphe $G$, au sommet $p$ et à $c' = c$ :
  - si $(p,c) \notin A$ : $C_G = \{p\}$ (car $C_G \neq \emptyset$) et l'étape $s=p$ donne $C \leftarrow [p]$ : on renvoie $[p] = C_G$ ;
  - si $(p,c) \in A$ et $(c,p) \notin A$ : $C_G = C_{G'}$ et l'étape $s=p$ laisse $C$ inchangé ($t$ = VRAI) :
    on renvoie $C' = C_{G'} = C_G$ ;
  - si $(p,c) \in A$ et $(c,p) \in A$ : $C_G = \{p\} \cup C_{G'}$ et l'étape $s=p$ ajoute $p$ ($t$ = FAUX) :
    on renvoie $C' \cup \{p\} = C_G$.
- **Si $C_{G'} = \emptyset$** : par Q12(a), $C_G \in \{\emptyset, \{p\}\}$, donc $C_G = \{p\}$.
  Si $C' = \emptyset$, l'étape $s=p$ donne $C = [p]$.
  Si $C' \neq \emptyset$ de premier élément $c$ : comme $p \in C_G$ est une célébrité, $(p,c) \in A$ entraînerait $c \in C_G = \{p\}$,
  c'est-à-dire $c = p$ — impossible car $c \le n-2$ ; donc $(p,c) \notin A$ et l'étape $s=p$ donne $C \leftarrow [p]$.
  Dans tous les cas, on renvoie $[p] = C_G$.

$$
\boxed{\text{Par récurrence, si } C_G \neq \emptyset \text{ alors } \texttt{Clique\_possible\_C}(G) = C_G \text{ (éléments en ordre croissant).}}
$$

## Partie III — Étude d'une famille d'automates

Rappel : $\Sigma = \{0,1\}$, $\Sigma^*$ est l'ensemble des mots sur $\Sigma$, $\varepsilon$ est le mot vide, $|w|$ est la longueur de $w$ (indexation à partir de 0).

L'automate $A_{k,p}$ a pour états $Q = \{0,\dots,p-1\} \times \{0,1\}$, pour état initial $q_0 = (0,0)$, pour états finaux $F = \{0,\dots,p-1\} \times \{1\}$, et pour transitions :

$$
\delta((c,e), 0) = ((c+1) \bmod p,\ e)
$$

$$
\delta((c,e), 1) = \begin{cases} ((c+1) \bmod p,\ 1-e) & \text{si } c \equiv k \pmod p \\ ((c+1) \bmod p,\ e) & \text{sinon} \end{cases}
$$

La composante $c$ compte la position de lecture modulo $p$ ; la composante $e$ est inversée à chaque 1 lu en position $\equiv k \pmod p$.
$L_{k,p}(u) = 1$ si $A_{k,p}$ reconnaît $u$, 0 sinon. On note $\hat\delta$ la transition étendue aux mots, notée $\delta^\star$ dans l'énoncé.

### Q17
#### Solution

Dans $A_{1,3}$ ($p=3$, $k=1$) : sur la lettre 0, $\delta((c,e),0) = ((c+1) \bmod 3, e)$ ; sur la lettre 1, $e$ n'est inversé que depuis $c = 1$ :

$$
\delta((c,e),1) = \begin{cases} (2,\ 1-e) & \text{si } c = 1 \\ ((c+1) \bmod 3,\ e) & \text{si } c \in \{0,2\} \end{cases}
$$

Les états finaux sont $(0,1),(1,1),(2,1)$. Après lecture d'un mot $w$, le compteur vaut $|w| \bmod 3$ et le bit vaut la parité du nombre de 1 lus aux positions $\equiv 1 \pmod 3$ :

$$
\boxed{\hat\delta(q_0, w) = \Bigl(|w| \bmod 3,\ \mathrm{Card}\{i \in \mathbb{N} : i \equiv 1 \pmod 3,\ i < |w|,\ w_i = 1\} \bmod 2\Bigr)}
$$

### Q18
#### Solution

Par généralisation directe de Q17 :

$$
\boxed{\hat\delta(q_0, w) = \Bigl(|w| \bmod p,\ \mathrm{Card}\{i \in \mathbb{N} : i \equiv k \pmod p,\ i < |w|,\ w_i = 1\} \bmod 2\Bigr)}
$$

On admet la conséquence : $L_{k,p}(u) = 1$ si et seulement si $\mathrm{Card}\{m \in \mathbb{N} : pm + k \le |u| - 1,\ u_{pm+k} = 1\}$ est impair. En notant $N_l(w) = \mathrm{Card}\{i \in \mathbb{N} : i \equiv l \pmod p,\ i \le |w|-1,\ w_i = 1\}$, on a donc :

$$
L_{k,p}(w) = N_k(w) \bmod 2
$$

### Q19
#### Solution

Soit $w$ reconnu par $A_{k,p}$ : $N_k(w)$ est impair.
Si un $l \neq k$ de $\{0,\dots,p-1\}$ vérifie $N_l(w)$ impair, alors $w$ est reconnu par $A_{l,p}$, qui est un autre automate que $A_{k,p}$.

Sinon, tous les $N_l(w)$ pour $l \neq k$ sont pairs, et comme tout indice $i < |w|$ est congru à un unique $l$ modulo $p$ :

$$
\sum_{l=0}^{p-1} N_l(w) \equiv N_k(w) \equiv 1 \pmod 2
$$

c'est-à-dire que le nombre total de 1 de $w$ est impair. Ce nombre total est aussi la somme du nombre de 1 placés aux positions paires et du nombre de 1 placés aux positions impaires ; il est impair, donc l'un de ces deux nombres est impair, ce qui signifie que $w$ est reconnu par $A_{0,2}$ (positions $\equiv 0 \pmod 2$) ou par $A_{1,2}$ (positions $\equiv 1 \pmod 2$).
Comme $p > 2$, ces automates sont bien « d'autres automates » que $A_{k,p}$. Conclusion :

$$
\boxed{w \text{ est aussi reconnu par au moins un des automates } A_{0,2},\ A_{1,2},\ (A_{l,p})_{l \neq k}.}
$$

### Q20
#### Solution

Soient $u, v \in \Sigma^n$. Pour $i \equiv k \pmod p$, on a $(u \oplus v)_i = 1$ si et seulement si $u_i \neq v_i$, c'est-à-dire si et seulement si $u_i + v_i$ est impair. Donc :

$$
N_k(u \oplus v) \equiv N_k(u) + N_k(v) \pmod 2
$$

$$
\begin{aligned}
L_{k,p}(u \oplus v) &= N_k(u \oplus v) \bmod 2 \\
                    &= (N_k(u) + N_k(v)) \bmod 2 \\
                    &= L_{k,p}(u) \oplus L_{k,p}(v).
\end{aligned}
$$

### Q21
#### Solution

**a)** Par hypothèse, $L_{0,2}(w) = 0$ et $L_{1,2}(w) = 0$ : le nombre de 1 de $w$ aux positions paires et le nombre de 1 aux positions impaires sont tous deux pairs, donc le nombre total de 1 de $w$ est pair.

Par ailleurs ce nombre total vaut $\sum_{l=0}^{p-1} N_l(w)$, et $N_l(w)$ est pair pour tout $l \in \{1,\dots,p-1\}$ (car $L_{l,p}(w) = 0$). Donc :

$$
N_0(w) \equiv \sum_{l=0}^{p-1} N_l(w) \equiv 0 \pmod 2
$$

$$
\boxed{L_{0,p}(w) = 0}
$$

**b)** Soit $w' = 0^j w$ ($j \ge 0$). Les 1 de $w'$ sont ceux de $w$, décalés de $j$ positions ; pour tout $l \in \{0,\dots,p-1\}$, on a

$$
L_{l,p}(w') = L_{(l-j) \bmod p,\ p}(w)
$$

Pour $k \in \{1,\dots,p-1\}$, posons $k'=(k-j) \bmod p$. Si $k'=0$, alors $L_{k',p}(w)=0$ par a). Sinon, la même égalité vaut par hypothèse. Ainsi $L_{k,p}(w')=0$ dans les deux cas. Pour les positions paires et impaires, on obtient de même

$$
L_{0,2}(w') = L_{j \bmod 2,\ 2}(w) = 0
$$

$$
L_{1,2}(w') = L_{1 - (j \bmod 2),\ 2}(w) = 0
$$

$$
\boxed{\begin{aligned}
L_{0,2}(w') &= L_{1,2}(w') = 0,\\
L_{k,p}(w') &= 0 \quad \text{pour tout } k \in \{1,\dots,p-1\}.
\end{aligned}}
$$

### Q22
#### Solution

Soit $w' = w\,0^j$. Les lettres ajoutées sont des 0, donc l'ensemble des positions $i$ telles que $w'_i = 1$ est exactement $\{i < |w| : w_i = 1\}$. Par conséquent $N_k(w') = N_k(w)$ pour tout $k$, puis :

$$
\boxed{\forall w \in \Sigma^*,\ \forall w' \in w \cdot 0^*,\quad L_{k,p}(w') = L_{k,p}(w)}
$$

## Bilan

- **Partie I (OCaml, sélection linéaire)** : fonctions récursives pures sur les listes (`longueur`, `insertion`, `tri_insertion`, `selection_n`, `paquets_de_cinq`, `medians`, `partage`) ; `selection` traduit l'Algorithme 1 rectifié (médiane des médianes) ; la récurrence forte avec $C = 200 + T(55)$ donne $T(n) \le C\,n$ pour tout $n \ge 2$, d'où une complexité $O(n)$ dans le pire cas sur les listes sans répétition. La définition de Q6 donne le rang $\lfloor n/2 \rfloor$. Le partage strict de Q7 impose de traiter à part les occurrences du pivot en Q8.
- **Partie II (clique de célébrités)** : une célébrité est connue de tous (boucle comprise) et ne connaît que des célébrités ; la clique de célébrités non vide est unique (Q11) ; la Q12 étudie l'effet de la suppression de $p$ ; l'algorithme d'élimination (Algorithme 2) parcourt les sommets une fois, teste deux arêtes par sommet après le premier, et renvoie exactement $C_G$ quand $C_G \neq \emptyset$ (Q16, récurrence sur le nombre de sommets). Représentation Python : liste d'adjacence, test d'arête $(s,c)$ par `c in G[s]`.
- **Partie III (automates $A_{k,p}$)** : $\hat\delta(q_0,w) = (|w| \bmod p,\ N_k(w) \bmod 2)$ ; $L_{k,p}(w) = 1$ si et seulement si le nombre de 1 de $w$ aux positions $\equiv k \pmod p$ est impair ; tout mot reconnu par $A_{k,p}$ l'est par un autre automate de la famille élargie (Q19) ;
  $L_{k,p}$ est additive pour le XOR sur les mots de même longueur (Q20) ; les hypothèses de Q21 se conservent par ajout de zéros en tête (Q21b) et $L_{k,p}$ est invariant par ajout de zéros en queue (Q22).
