# CCINP MP — Informatique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique du concours CCINP, filière MP, session 2023 (épreuve mutualisée avec E3A-Polytech, durée 4 h, **calculatrices interdites**). Le sujet comporte **trois parties indépendantes et 22 questions**, assez courtes individuellement.

**Découpage et notions mobilisées** :

- **Partie I — Programmation en OCaml : sélection du (k+1)e plus petit élément (Q1–Q9)** : programmation fonctionnelle pure sur les listes (aucun trait impératif autorisé : pas de références, tableaux, boucles ou exceptions) ; récursivité, filtrage par motif ; algorithme « diviser pour régner » de la médiane des médianes ; preuve de complexité par récurrence forte (Q9).
- **Partie II — Recherche d'une clique de célébrités (Q10–Q16)** : graphes orientés avec boucles autorisées, cliques, cliques de célébrités (unicité, Q11 ; réduction au graphe privé d'un sommet, Q12) ; représentation par listes d'adjacence en Python ; algorithme d'élimination linéaire (Algorithme 2) et preuve par récurrence sur le nombre de sommets (Q16).
- **Partie III — Étude d'une famille d'automates (Q17–Q22)** : automates déterministes $A_{k,p}$ sur $\Sigma = \{0,1\}$ ; transition étendue aux mots $\hat\delta$ ; fonction indicatrice $L_{k,p}$ ; propriétés de parité (Q19–Q22), manipulations d'indices modulo $p$ et de décalage de positions.

**Difficulté et gestion du temps** : 4 h pour 22 questions, soit environ 10 minutes par question. Les questions de code « mécaniques » (Q1–Q8, Q13, Q15) et les exemples (Q10, Q14, Q17, Q18) rapportent vite des points : les faire en priorité. Les preuves (Q9, Q11, Q12, Q16, Q19–Q22) demandent de la précision mais suivent des schémas classiques (récurrence forte, double inclusion, parité mod 2, bijection de décalage). **Questions abordables à ne pas manquer** : Q1–Q5 (récursions de liste), Q8 (traduction d'algorithme), Q10, Q13, Q14, Q15, Q17, Q18, Q22.

**Mode d'emploi de ce corrigé guidé** : pour chaque question, lire d'abord les indications (repliées), essayer seul, puis déplier la solution. Les indications orientent (structure de la fonction, théorème, invariant) sans donner le résultat.

## Partie I — Programmation en OCaml : sélection du (k+1)e plus petit élément

La section I.1 (Q1–Q7) écrit les fonctions auxiliaires ; la section I.2 (Q8–Q9) traduit l'Algorithme 1 et prouve que sa complexité est linéaire. **Rappels de cours** : en OCaml, une liste se parcourt par filtrage de motif `match l with [] -> ... | t :: q -> ...` où `t` est la tête et `q` la queue ; `::` est la construction (cons) ; une fonction récursive s'écrit `let rec f l = ...` ; `/` est la **division entière** (positifs : `7 / 2 = 3`) ; il n'y a aucun trait impératif dans cette partie. **Principe de l'algorithme** : choisir un bon pivot (la médiane des médianes) garantit que les deux sous-listes de la partition ont au plus environ $\frac{8n}{11}$ éléments, d'où une récurrence $T(n) \le T(\frac{n+4}{5}) + T(\frac{8n}{11}) + 4n$ résolue en $O(n)$.

### Q1
> [!INDICATION]
> Filtrage par motif sur la liste : un cas pour la liste vide, un cas pour une liste non vide (tête + queue).
>
> [!INDICATION]
> Dans le cas non vide, la longueur vaut 1 plus la longueur de la queue.

#### Solution

```ocaml
let rec longueur l =
  match l with
  | [] -> 0
  | _ :: q -> 1 + longueur q
```

La récursion termine car la longueur de la liste diminue strictement à chaque appel (la queue est strictement plus courte que la liste). Coût : $O(n)$ en temps et en espace de pile (l'appel récursif n'est pas terminal).

> [!METHODE]
> Toute fonction récursive sur les listes OCaml suit ce schéma : `match l with [] -> cas de base | t :: q -> ... f q ...`.

### Q2
> [!INDICATION]
> Deux cas : liste vide (le résultat est la liste singleton contenant `a`) et liste non vide.
>
> [!INDICATION]
> Dans le cas non vide, comparer `a` à la tête `t` : si `a` est inférieur ou égal à `t`, il se place devant toute la liste ; sinon on insère `a` dans la queue et l'on conserve `t` devant.

#### Solution

```ocaml
let rec insertion l a =
  match l with
  | [] -> [a]
  | t :: q -> if a <= t then a :: l else t :: insertion q a
```

Si `l` est triée par ordre croissant, `insertion l a` renvoie la liste triée obtenue en ajoutant `a` : l'insertion s'arrête dès que la tête dépasse `a`.

### Q3
> [!INDICATION]
> Trier récursivement la queue de la liste, puis insérer la tête dans le résultat trié (on réutilise Q2).

#### Solution

```ocaml
let rec tri_insertion l =
  match l with
  | [] -> []
  | t :: q -> insertion (tri_insertion q) t
```

C'est le tri par insertion : complexité $O(n^2)$ dans le pire cas, ce qui est acceptable ici car il n'est utilisé que sur des listes de taille au plus 5 (et sur la liste des médianes).

### Q4
> [!INDICATION]
> Cas de base : si le rang cherché est 0, la tête convient. Sinon, chercher dans la queue au rang diminué de 1.

#### Solution

```ocaml
let rec selection_n l n =
  match l with
  | [] -> failwith "selection_n : liste vide"
  | t :: q -> if n = 0 then t else selection_n q (n - 1)
```

`selection_n [4;2;6;4;1;15] 3` renvoie bien `4` : les rangs sont comptés à partir de 0 (rang 0 = 4, rang 1 = 2, rang 2 = 6, rang 3 = 4).

> [!PIEGE]
> Ne pas confondre « élément de rang n » (indexé à partir de 0, comme l'indique l'exemple) et « n-ième élément » (indexé à partir de 1).

### Q5
> [!INDICATION]
> Écrire une fonction auxiliaire qui extrait les `n` premiers éléments d'une liste et renvoie aussi le reste, puis l'appeler avec `n = 5` et recommencer sur le reste.
>
> [!INDICATION]
> Penser au cas de base : liste vide (plus de paquet) et au cas où il reste moins de cinq éléments (dernier paquet plus court).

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

`decoupe n l` partage `l` entre ses `n` premiers éléments et le reste. On vérifie les exemples de l'énoncé : `paquets_de_cinq [] = []`, `paquets_de_cinq [2;1;2;1;3] = [[2;1;2;1;3]]`, `paquets_de_cinq [3;4;2;1;5;6;3] = [[3;4;2;1;5];[6;3]]`.

### Q6
> [!INDICATION]
> Pour chaque sous-liste : la trier (Q3), puis prendre son élément médian avec `selection_n` (Q4).
>
> [!INDICATION]
> L'exemple `medians [[3;1;5;3;2];[4;3;1];[1;3];[5;1;2;4]] = [3;3;1;2]` fixe la convention : pour `[1;3]` (n = 2) la médiane est 1, donc l'indice médian d'une liste triée de longueur n est `(n-1)/2` (médiane inférieure), et non `n/2`.

#### Solution

```ocaml
let rec medians ll =
  match ll with
  | [] -> []
  | lk :: q ->
      let m = tri_insertion lk in
      selection_n m ((longueur m - 1) / 2) :: medians q
```

En OCaml, `(n - 1) / 2` vaut $\lfloor (n-1)/2 \rfloor$ pour $n \ge 1$ (division entière). Vérification : `[3;1;5;3;2]` triée `[1;2;3;3;5]` → indice 2 → 3 ; `[4;3;1]` triée `[1;3;4]` → indice 1 → 3 ; `[1;3]` → indice 0 → 1 ; `[5;1;2;4]` triée `[1;2;4;5]` → indice 1 → 2. On obtient bien `[3;3;1;2]`.

> [!PIEGE]
> La médiane d'une liste de longueur paire est ici la médiane **inférieure** (l'exemple `[1;3] → 1` l'impose) ; avec la médiane supérieure `n/2` on aurait trouvé 3, contradictoire avec l'énoncé.

### Q7
> [!INDICATION]
> Parcourir la liste en accumulant deux listes (les éléments « petits » et les « grands »), et renvoyer aussi leurs longueurs.
>
> [!INDICATION]
> Convention cruciale pour la suite : les éléments strictement inférieurs au pivot vont dans `l1`, les autres (le pivot lui-même compris, unique dans une liste sans répétition) vont dans `l2`. C'est ce qui rend l'Algorithme 1 correct (les rangs se conservent) et terminant.

#### Solution

```ocaml
let rec partage p l =
  match l with
  | [] -> ([], [], 0, 0)
  | t :: q ->
      let (l1, l2, n1, n2) = partage p q in
      if t < p then (t :: l1, l2, n1 + 1, n2)
      else (l1, t :: l2, n1, n2 + 1)
```

`partage p l` renvoie `(l1, l2, n1, n2)` avec `l1` = éléments de `l` strictement inférieurs à `p`, `l2` = éléments supérieurs ou égaux à `p`, `n1 = longueur l1`, `n2 = longueur l2`. Justification de la convention : dans `L` triée, les éléments de `l1` occupent les rangs $0,\dots,n_1-1$ et ceux de `l2` les rangs $n_1,\dots,n-1$, donc le test `k < n1` de l'Algorithme 1 oriente correctement ; de plus le pivot ne peut pas être le minimum de `L` (c'est un élément de rang $\ge 1$ de la liste des médianes), donc $n_1 \ge 1$ et chaque appel récursif porte sur une liste strictement plus petite.

> [!METHODE]
> Pour partitionner une liste autour d'un pivot en renvoyant les tailles : accumuler deux listes dans la récursion, compter au passage.

### Q8
> [!INDICATION]
> Traduire l'Algorithme 1 ligne à ligne en réutilisant Q1, Q3, Q4, Q5, Q6, Q7. Attention : en OCaml, `(n + 4) / 5` est la division entière et vaut $\lceil n/5 \rceil$ (nombre de paquets), puis `((n+4)/5)/2` est le rang du pivot dans la liste des médianes.
>
> [!INDICATION]
> Cas de base `n <= 5` : trier et prendre l'élément de rang `k`. Sinon : calculer le pivot, partager, et relancer la sélection sur la bonne sous-liste avec le bon rang.

#### Solution

```ocaml
let rec selection l k =
  let n = longueur l in
  if n <= 5 then selection_n (tri_insertion l) k
  else
    let m = medians (paquets_de_cinq l) in
    let pivot = selection m ((n + 4) / 5 / 2) in
    let (l1, l2, n1, _) = partage pivot l in
    if k < n1 then selection l1 k
    else selection l2 (k - n1)
```

`selection l k` renvoie le $(k+1)$-e plus petit élément de `l` (rang $k$ en partant de 0). Correction : si $k < n_1$, l'élément cherché est dans `l1` au rang $k$ ; sinon il est dans `l2` au rang $k - n_1$ (les éléments de `l2` commencent au rang $n_1$). Terminaison : d'après Q7, `l1` et `l2` sont strictement plus petites que `l` dans le cas `n > 5`.

> [!METHODE]
> Traduire un algorithme impératif en OCaml fonctionnel : la boucle « si … alors retourner … sinon retourner … » devient un `if ... then ... else ...` récursif.

### Q9
> [!INDICATION]
> Récurrence forte sur $n$ avec la constante $C = 200 + T(55)$ : montrer $\forall n \ge 2,\ T(n) \le C\,n$.
>
> [!INDICATION]
> Initialisation ($n \le 55$) : utiliser que $T$ est croissante, donc $T(n) \le T(55) \le C\,n$.
>
> [!INDICATION]
> Hérédité ($n \ge 56$) : appliquer (I) à $m_1 = \lceil n/5 \rceil$ et $m_2 = \lfloor 8n/11 \rfloor$ (tous deux dans $[2, n[$), puis l'hypothèse de récurrence ; majorer $\frac{n+4}{5} + \frac{8n}{11} = \frac{51n+44}{55}$ et conclure grâce à $C \ge 200$ et $n \ge 56$.

#### Solution

Posons $C = 200 + T(55)$. Montrons par récurrence forte que :

$$
\forall n \ge 2,\quad T(n) \le C\,n
$$

**Initialisation** ($2 \le n \le 55$). $T$ est croissante, donc :

$$
T(n) \le T(55) \le T(55)\,n \le C\,n
$$

(car $n \ge 1$ et $C \ge T(55)$).

**Hérédité** ($n \ge 56$). Posons $m_1 = (n+4)//5 = \lceil n/5 \rceil$ et $m_2 = \lfloor 8n/11 \rfloor$. On a $2 \le m_1 < n$ (car $m_1 \le (n+4)/5 < n$ puisque $n > 1$, et $m_1 \ge 12$) et $2 \le m_2 < n$ (car $m_2 \le 8n/11 < n$ et $m_2 \ge 40$). La récurrence (I), où les arguments sont pris au sens de l'algorithme (division entière), donne :

$$
T(n) \le T(m_1) + T(m_2) + 4n
$$

Par hypothèse de récurrence appliquée aux entiers $m_1$ et $m_2$ (qui vérifient $2 \le m_i < n$) :

$$
T(n) \le C\,m_1 + C\,m_2 + 4n
$$

$$
T(n) \le C\,\frac{n+4}{5} + C\,\frac{8n}{11} + 4n = C\,\frac{51n+44}{55} + 4n
$$

Il suffit de vérifier que $C\,\frac{51n+44}{55} + 4n \le C\,n$, ce qui équivaut à :

$$
n\,(C - 55) \ge 11C
$$

Or $C = 200 + T(55) \ge 200$, et la fonction $x \mapsto \frac{11x}{x-55}$ est décroissante pour $x > 55$, donc :

$$
\frac{11C}{C-55} \le \frac{11 \times 200}{200 - 55} = \frac{2200}{145} < 16 \le 56 \le n
$$

L'hérédité est établie. Conclusion :

$$
\boxed{\forall n \ge 2,\quad T(n) \le (200 + T(55))\,n}
$$

**La sélection a donc une complexité $O(n)$ en nombre de comparaisons dans le pire cas** : le choix de la médiane des médianes comme pivot garantit que les deux sous-problèmes ont une taille au plus fraction de $n$ (ici $\frac{8}{11}n$ au pire), ce qui évite le $O(n^2)$ du pivot mal choisi.

> [!METHODE]
> Pour résoudre une récurrence du type $T(n) \le T(an) + T(bn) + cn$ avec $a + b < 1$ : poser $T(n) \le Cn$, vérifier l'initialisation sur un intervalle borné (grâce à la croissance de $T$), puis choisir $C$ assez grande pour que l'hérédité fonctionne ($C$ dépend de $1 - a - b$ et de la constante additive).

## Partie II — Recherche d'une clique de célébrités

**Rappels de cours** : un graphe est un couple $G = (S,A)$ avec $A \subseteq S \times S$ (boucles autorisées) ; une arête $(s,c)$ se lit « $s$ connaît $c$ ». $S' \subseteq S$ est une **clique** si toutes les arêtes entre éléments de $S'$ sont présentes, boucles comprises : $\forall (s_1,s_2) \in S' \times S',\ (s_1,s_2) \in A$. Une **clique de célébrités** $C$ est une clique telle que $\forall (c,s) \in C \times S,\ ((s,c) \in A) \wedge ((c,s) \in A \Rightarrow s \in C)$ : chaque célébrité est connue de **tous** les sommets (boucle comprise) et ne connaît que des célébrités. En Python, $G$ sur $\{0,\dots,n-1\}$ est représenté par sa liste d'adjacence `L` de longueur `n` ; le test « $(s,c)$ est une arête » s'écrit `c in L[s]`.

### Q10
> [!INDICATION]
> Condition nécessaire pour qu'un sommet $c$ appartienne à une clique de célébrités : être connu de tous les sommets de $S$, c'est-à-dire $(s,c) \in A$ pour tout $s \in S$ (boucle $(c,c)$ comprise). Dresser la liste des prédécesseurs de chaque sommet.
>
> [!INDICATION]
> Pour $G_2$, une fois un candidat trouvé, vérifier aussi qu'il ne connaît que des éléments de la clique proposée.

#### Solution

**Graphe $G_1$.** Si $C \neq \emptyset$ est une clique de célébrités et $c \in C$, alors tout sommet $s \in S$ vérifie $(s,c) \in A_1$. Les prédécesseurs dans $G_1$ sont : $0 \leftarrow \emptyset$, $1 \leftarrow \emptyset$, $2 \leftarrow \{1\}$, $3 \leftarrow \{1\}$, $4 \leftarrow \emptyset$, $5 \leftarrow \{1\}$, $6 \leftarrow \{2\}$. Aucun sommet n'est connu des 7 sommets de $S$ :

$$
\boxed{C_{G_1} = \emptyset \text{ : pas de clique de célébrités non vide dans } G_1}
$$

**Graphe $G_2$.** Le sommet $3$ vérifie $(s,3) \in A_2$ pour tout $s \in \{0,\dots,6\}$ (les arêtes $(0,3),(1,3),(2,3),(3,3),(4,3),(5,3),(6,3)$ figurent dans $A_2$), et la seule arête sortant de $3$ est $(3,3)$. Donc :

$$
\boxed{C_{G_2} = \{3\}}
$$

($\{3\}$ est une clique car $(3,3) \in A_2$, et c'est une clique de célébrités d'après les deux propriétés ci-dessus.)

> [!PIEGE]
> Ne pas oublier la boucle $(c,c)$ dans « connu de tous » : une célébrité doit se connaître elle-même, ce qui exige $(c,c) \in A$.

### Q11
> [!INDICATION]
> Prendre $c_1 \in C_1$ et $c_2 \in C_2$ ; utiliser la définition de la clique de célébrités deux fois pour montrer que $c_1 \in C_2$ et $c_2 \in C_1$.

#### Solution

Soient $C_1$ et $C_2$ deux cliques de célébrités non vides de $G$. Soient $c_1 \in C_1$ et $c_2 \in C_2$. Comme $c_1$ est une célébrité et $c_2 \in S$ :

$$
(c_2, c_1) \in A
$$

Comme $c_2 \in C_2$ est une célébrité, $(c_2,c_1) \in A$ implique $c_1 \in C_2$. Ainsi $C_1 \subseteq C_2$. Par symétrie des rôles, $C_2 \subseteq C_1$. Donc $C_1 = C_2$ :

$$
\boxed{\text{Si elle existe, la clique de célébrités non vide est unique.}}
$$

> [!METHODE]
> Pour montrer l'unicité d'un objet défini par une propriété « pour tout », prendre deux candidats et leur appliquer la propriété croisée.

### Q12
> [!INDICATION]
> Traduire la définition dans $G'$ : les arêtes de $G'$ sont exactement les arêtes de $G$ entre sommets différents de $p$. Montrer que si $C_G$ ne contient pas $p$ (resp. contient un élément autre que $p$), alors $C_G$ (resp. $C_G \setminus \{p\}$) est une clique de célébrités de $G'$ — utiliser l'unicité (Q11) pour conclure en b).
>
> [!INDICATION]
> En c), raisonner par l'absurde à partir de b) : selon que $(p,c')$ et $(c',p)$ sont des arêtes, éliminer les possibilités pour $C_G$.

#### Solution

Rappel : $G' = (S \setminus \{p\},\ A \cap (S\setminus\{p\} \times S\setminus\{p\}))$.

**a)** Supposons $C_{G'} = \emptyset$ et montrons que $C_G \in \{\emptyset, \{p\}\}$. Supposons $C_G \neq \emptyset$. Si $p \notin C_G$, alors $C_G \subseteq S \setminus \{p\}$ et $C_G$ est une clique de célébrités de $G'$ : pour $(c,s) \in C_G \times (S\setminus\{p\})$, on a $(s,c) \in A$ (célébrité dans $G$) et, comme $s,c \neq p$, $(s,c) \in A'$ ; de plus $(c,s) \in A' \Rightarrow (c,s) \in A \Rightarrow s \in C_G$ ; enfin $C_G \times C_G \subseteq A$ donne $C_G \times C_G \subseteq A'$. Contradiction avec $C_{G'} = \emptyset$. Donc $p \in C_G$. Si $C_G$ contenait un élément $c \neq p$, alors $C_G \setminus \{p\}$ serait une clique de célébrités non vide de $G'$ (même vérification), contredisant $C_{G'} = \emptyset$. Donc $C_G = \{p\}$ :

$$
C_G \in \{\emptyset,\ \{p\}\}
$$

**b)** Supposons $C_G \setminus \{p\} \neq \emptyset$. Alors $C := C_G \setminus \{p\}$ est une clique de célébrités non vide de $G'$ (même vérification qu'en a), avec $p \notin C$). Par unicité (Q11) appliquée à $G'$ :

$$
\boxed{C_{G'} = C_G \setminus \{p\}}
$$

**c)** On suppose $C_{G'} \neq \emptyset$ et on fixe $c' \in C_{G'}$.

**i)** Si $(p, c') \notin A$. Supposons $C_G \neq \emptyset$. Si $p \notin C_G$, alors par b) $C_{G'} = C_G$, donc $c' \in C_G$, et comme tout sommet connaît une célébrité, $(p,c') \in A$ — contradiction. Donc $p \in C_G$. Si $C_G \neq \{p\}$, alors $C_G \setminus \{p\} \neq \emptyset$ et par b) $c' \in C_{G'} = C_G \setminus \{p\} \subseteq C_G$, d'où $(p,c') \in A$ — contradiction. Donc $C_G = \{p\}$ :

$$
C_G \in \{\emptyset,\ \{p\}\}
$$

**ii)** Si $(c', p) \notin A$. Supposons $C_G \neq \emptyset$. Si $p \in C_G$, alors tout sommet connaît $p$, en particulier $(c',p) \in A$ — contradiction. Donc $p \notin C_G$, et par b) :

$$
C_G = C_{G'} \in \{\emptyset,\ C_{G'}\}
$$

**iii)** Si $(p,c') \in A$ et $(c',p) \in A$. Supposons $C_G \neq \emptyset$. Si $p \notin C_G$, par b) $C_G = C_{G'} \ni c'$, et la célébrité $c'$ de $G$ ne connaît que des éléments de $C_G$ : $(c',p) \in A \Rightarrow p \in C_G$ — contradiction. Donc $p \in C_G$. Si $C_G \neq \{p\}$, par b) $C_{G'} = C_G \setminus \{p\}$, donc $C_G = \{p\} \cup C_{G'}$ :

$$
C_G \in \{\emptyset,\ \{p\} \cup C_{G'}\}
$$

> [!METHODE]
> Q12 est la brique de récurrence de Q16 : elle dit exactement comment la clique de célébrités évolue quand on ajoute un sommet $p$ au graphe.

### Q13
> [!INDICATION]
> Deux boucles imbriquées sur `R` parcourent tous les couples $(s_1, s_2) \in R \times R$ ; le test d'arête $(s_1,s_2) \in A$ s'écrit `s2 in L[s1]`.
>
> [!INDICATION]
> Ne pas exclure le cas $s_1 = s_2$ : la définition exige aussi les boucles $(s,s) \in A$.

#### Solution

```python
def est_clique(L, R):
    for s1 in R:
        for s2 in R:
            if s2 not in L[s1]:
                return False
    return True
```

La fonction renvoie `True` si et seulement si chaque couple $(s_1,s_2) \in R \times R$ (diagonale comprise) vérifie $(s_1,s_2) \in A$, c'est-à-dire `s2 in L[s1]`.

### Q14
> [!INDICATION]
> Dérouler la boucle `pour chaque s de 0 à 6` : à chaque étape, `c` est le premier élément de `C` ; tester `(s,c)` par `c in L[s]` et `(c,s)` par `s in L[c]` ; selon les réponses, `C` devient `[s]`, reste inchangé, ou se voit ajouter `s`.

#### Solution

Avec $L_G = [[1,3,5],[0,2],[4,6],[2,4,5,6],[2],[2,3,4],[2,4,6]]$ ($n = 7$) :

| $s$ | $c$ | $(s,c) \in A$ ? | $(c,s) \in A$ ? | $t$ | $C$ après l'étape |
|---|---|---|---|---|---|
| 0 | — | — | — | — | `[0]` |
| 1 | 0 | oui ($0 \in L_G[1]$) | oui ($1 \in L_G[0]$) | FAUX | `[0, 1]` |
| 2 | 0 | non | non | VRAI | `[2]` |
| 3 | 2 | oui | non ($3 \notin L_G[2]$) | VRAI | `[2]` |
| 4 | 2 | oui | oui ($4 \in L_G[2]$) | FAUX | `[2, 4]` |
| 5 | 2 | oui | non | VRAI | `[2, 4]` |
| 6 | 2 | oui | oui ($6 \in L_G[2]$) | FAUX | `[2, 4, 6]` |

$$
\boxed{C = [2, 4, 6] \text{ en fin d'algorithme}}
$$

Remarque : $[2,4,6]$ n'est pas une clique de $G$ (la boucle $(2,2)$ n'est pas dans $A$ car $2 \notin L_G[2]$). C'est cohérent : $C_G = \emptyset$ ici (aucun sommet n'est connu des 7 sommets), et l'Algorithme 2 ne garantit de renvoyer $C_G$ que lorsque $C_G \neq \emptyset$ (Q16). La fonction renvoie donc une clique de célébrités **possible**, à vérifier ensuite avec `est_clique` (Q13).

### Q15
> [!INDICATION]
> Traduire l'Algorithme 2 en Python : `n = len(G)`, `C = []`, boucle `for s in range(n)` ; le test « $(s,c)$ est une arête » s'écrit `c in G[s]` et « $(c,s)$ est une arête » s'écrit `s in G[c]`.
>
> [!INDICATION]
> Ligne 17 de l'algorithme (`C ← C`) signifie que `C` est inchangé : l'indicateur `t = True` empêche de toute façon l'ajout de `s` à la ligne 21.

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
            if s not in G[c]:      # (c, s) n'est pas une arête : C inchangé, s écarté
                t = True
            if not t:
                C.append(s)
    return C
```

Complexité : $O(n)$ itérations, chaque itération ne teste que deux arêtes (appartenance à une liste) — $O(n^2)$ au pire en temps de test d'appartenance, $O(n)$ en nombre d'opérations de base sur la structure.

### Q16
> [!INDICATION]
> Récurrence sur le nombre de sommets $n$ : initialisation $n = 2$ (expliciter les trois cliques possibles). Pour l'hérédité, détacher le **dernier** sommet $p = n-1$, poser $G' = G$ privé de $p$, et remarquer que les $n-1$ premières itérations de la boucle coïncident avec l'algorithme sur $G'$.
>
> [!INDICATION]
> Appliquer alors la trichotomie de Q12(c) au sommet $p$ et au premier élément $c$ de $C'$, et vérifier que l'étape $s = p$ de l'algorithme produit exactement le résultat annoncé dans chaque cas. Traiter à part le cas $C_{G'} = \emptyset$ (Q12(a)).

#### Solution

**Initialisation** ($n = 2$, $S = \{0,1\}$). Après $s=0$ : $C = [0]$. À l'étape $s=1$, avec $c=0$ : si $(1,0) \notin A$ alors $C=[1]$ ; sinon, si $(0,1) \notin A$ alors $C=[0]$ ; sinon $C=[0,1]$. Or $C_G = \{0\}$ exige $(1,0) \in A$ et $(0,1) \notin A$ ; $C_G = \{1\}$ exige $(0,1) \in A$ et $(1,0) \notin A$ ; $C_G = \{0,1\}$ exige $(0,1),(1,0) \in A$ (clique). Dans chaque cas, $C = C_G$.

**Hérédité.** Supposons la propriété vraie pour tout graphe à $n-1$ sommets ($n \ge 3$). Soit $G$ sur $S = \{0,\dots,n-1\}$ avec $C_G \neq \emptyset$. Posons $p = n-1$ et $G' = G[S \setminus \{p\}]$. Les $n-1$ premières itérations de la boucle sur $G$ coïncident avec l'algorithme appliqué à $G'$ (à l'étape $s \le n-2$, les tests ne portent que sur des arêtes entre sommets de $\{0,\dots,n-2\}$). Donc après l'étape $n-2$, $C = C' := \texttt{Clique\_possible\_C}(G')$.

- **Si $C_{G'} \neq \emptyset$** : par hypothèse de récurrence, $C' = C_{G'}$. Soit $c$ le premier élément de $C'$. Appliquons Q12(c) à $G$, $p$ et $c' = c$ :
  - si $(p,c) \notin A$ : $C_G = \{p\}$ (car $C_G \neq \emptyset$) et l'étape $s=p$ donne $C \leftarrow [p]$ : on renvoie $[p] = C_G$ ;
  - si $(p,c) \in A$ et $(c,p) \notin A$ : $C_G = C_{G'}$ et l'étape $s=p$ laisse $C$ inchangé ($t$ = VRAI) : on renvoie $C' = C_{G'} = C_G$ ;
  - si $(p,c) \in A$ et $(c,p) \in A$ : $C_G = \{p\} \cup C_{G'}$ et l'étape $s=p$ ajoute $p$ ($t$ = FAUX) : on renvoie $C' \cup \{p\} = C_G$.
- **Si $C_{G'} = \emptyset$** : par Q12(a), $C_G \in \{\emptyset, \{p\}\}$, donc $C_G = \{p\}$. Si $C' = \emptyset$, l'étape $s=p$ donne $C = [p]$. Si $C' \neq \emptyset$ de premier élément $c$ : comme $p \in C_G$ est une célébrité, $(p,c) \in A$ entraînerait $c \in C_G = \{p\}$, c'est-à-dire $c = p$ — impossible car $c \le n-2$ ; donc $(p,c) \notin A$ et l'étape $s=p$ donne $C \leftarrow [p]$. Dans tous les cas, on renvoie $[p] = C_G$.

$$
\boxed{\text{Par récurrence, si } C_G \neq \emptyset \text{ alors } \texttt{Clique\_possible\_C}(G) = C_G \text{ (éléments en ordre croissant).}}
$$

> [!METHODE]
> L'algorithme d'élimination repose sur l'invariant : à chaque étape, tout sommet écarté ne peut pas être une célébrité (s'il ne connaît pas le candidat courant, ou si le candidat ne le connaît pas). D'où la linéarité et la correction.

## Partie III — Étude d'une famille d'automates

**Rappels de cours** : $\Sigma = \{0,1\}$ ; $\Sigma^*$ est l'ensemble des mots sur $\Sigma$ ; $\varepsilon$ est le mot vide ; $|w|$ est la longueur de $w$, indexée à partir de 0 ($w_0$ est la première lettre). Un automate déterministe est un quintuplet $A = (Q,\Sigma,\delta,q_0,F)$ ; l'application de transition étendue aux mots, $\hat\delta : Q \times \Sigma^* \to Q$, est définie par $\hat\delta(q,\varepsilon) = q$ et $\hat\delta(q, aw) = \hat\delta(\delta(q,a), w)$. Un mot $w$ est reconnu si $\hat\delta(q_0,w) \in F$. L'automate $A_{k,p}$ a pour états $\{0,\dots,p-1\} \times \{0,1\}$ : la première composante compte la position de lecture modulo $p$, la seconde est un bit inversé à chaque 1 lu en position $\equiv k \pmod p$.

$$
\delta((c,e), 0) = ((c+1) \bmod p,\ e)
$$

$$
\delta((c,e), 1) = \begin{cases} ((c+1) \bmod p,\ 1-e) & \text{si } c \equiv k \pmod p \\ ((c+1) \bmod p,\ e) & \text{sinon} \end{cases}
$$

$q_0 = (0,0)$, $F = \{0,\dots,p-1\} \times \{1\}$.

### Q17
> [!INDICATION]
> Lire la définition de $\delta$ dans $A_{1,3}$ : sur 0, le compteur $c$ avance et $e$ est conservé ; sur 1, $e$ est inversé seulement si $c = 1$ (car $k = 1$ et $p = 3$).
>
> [!INDICATION]
> En déduire que, après lecture de $w$, $c = |w| \bmod 3$ et $e$ est la parité du nombre de 1 lus aux positions $\equiv 1 \pmod 3$. (On peut dresser le graphe à 6 états pour s'aider.)

#### Solution

Dans $A_{1,3}$ : sur la lettre 0, $\delta((c,e),0) = ((c+1) \bmod 3, e)$ ; sur la lettre 1 :

$$
\delta((c,e),1) = \begin{cases} (2,\ 1-e) & \text{si } c = 1 \\ ((c+1) \bmod 3,\ e) & \text{si } c \in \{0,2\} \end{cases}
$$

Les états finaux sont $(0,1),(1,1),(2,1)$. Après lecture de $w$, le compteur vaut $|w| \bmod 3$ et le bit vaut la parité du nombre de 1 lus aux positions $\equiv 1 \pmod 3$ :

$$
\boxed{\hat\delta(q_0, w) = \Bigl(|w| \bmod 3,\ \mathrm{Card}\{i \in \mathbb{N} : i \equiv 1 \pmod 3,\ i \le |w|-1,\ w_i = 1\} \bmod 2\Bigr)}
$$

### Q18
> [!INDICATION]
> Généraliser Q17 : la première composante vaut $|w| \bmod p$ ; la seconde vaut la parité du nombre de 1 de $w$ aux positions $\equiv k \pmod p$. Penser à introduire $N_l(w)$, le nombre de 1 de $w$ aux positions $\equiv l \pmod p$.

#### Solution

$$
\boxed{\hat\delta(q_0, w) = \Bigl(|w| \bmod p,\ \mathrm{Card}\{i \in \mathbb{N} : i \equiv k \pmod p,\ i \le |w|-1,\ w_i = 1\} \bmod 2\Bigr)}
$$

En notant $N_l(w) = \mathrm{Card}\{i \in \mathbb{N} : i \equiv l \pmod p,\ i \le |w|-1,\ w_i = 1\}$, on a :

$$
\hat\delta(q_0, w) = (|w| \bmod p,\ N_k(w) \bmod 2)
$$

et l'on admet la conséquence : $L_{k,p}(u) = 1$ si et seulement si $\mathrm{Card}\{m \in \mathbb{N} : pm + k \le |u| - 1,\ u_{pm+k} = 1\}$ est impair, c'est-à-dire :

$$
L_{k,p}(w) = N_k(w) \bmod 2
$$

### Q19
> [!INDICATION]
> Poser $N_l(w)$ = nombre de 1 de $w$ aux positions $\equiv l \pmod p$. « $w$ reconnu par $A_{k,p}$ » signifie $N_k(w)$ impair.
>
> [!INDICATION]
> Si un $N_l(w)$ avec $l \neq k$ est impair, c'est gagné ($A_{l,p}$). Sinon, tous les $N_l(w)$ pour $l \neq k$ sont pairs : que vaut alors le nombre total de 1 de $w$ modulo 2 ? Penser que ce total est aussi la somme du nombre de 1 en positions paires et du nombre de 1 en positions impaires, ce qui fait apparaître $A_{0,2}$ ou $A_{1,2}$.

#### Solution

Soit $w$ reconnu par $A_{k,p}$ : $N_k(w)$ est impair. Si un $l \neq k$ de $\{0,\dots,p-1\}$ vérifie $N_l(w)$ impair, alors $w$ est reconnu par $A_{l,p}$, qui est un autre automate que $A_{k,p}$. Sinon, tous les $N_l(w)$ pour $l \neq k$ sont pairs, et comme tout indice $i < |w|$ est congru à un unique $l$ modulo $p$ :

$$
\sum_{l=0}^{p-1} N_l(w) \equiv N_k(w) \equiv 1 \pmod 2
$$

c'est-à-dire que le nombre total de 1 de $w$ est impair. Ce nombre total est aussi la somme du nombre de 1 placés aux positions paires et du nombre de 1 placés aux positions impaires ; il est impair, donc l'un de ces deux nombres est impair, ce qui signifie que $w$ est reconnu par $A_{0,2}$ (positions $\equiv 0 \pmod 2$) ou par $A_{1,2}$ (positions $\equiv 1 \pmod 2$). Comme $p > 2$, ces automates sont bien « d'autres automates » que $A_{k,p}$. Conclusion :

$$
\boxed{\text{Tout mot reconnu par } A_{k,p} \text{ est reconnu par au moins un autre automate parmi } A_{0,2},\ A_{1,2},\ (A_{l,p})_{l \neq k}.}
$$

### Q20
> [!INDICATION]
> Exprimer $N_k(u \oplus v)$ : pour $i \equiv k \pmod p$, $(u \oplus v)_i = 1$ exactement quand $u_i \neq v_i$, c'est-à-dire quand $u_i + v_i$ est impair.
>
> [!INDICATION]
> En déduire $N_k(u \oplus v) \equiv N_k(u) + N_k(v) \pmod 2$, puis conclure avec $L_{k,p}(w) = N_k(w) \bmod 2$.

#### Solution

Soient $u, v \in \Sigma^n$. Pour $i \equiv k \pmod p$, on a $(u \oplus v)_i = 1$ si et seulement si $u_i \neq v_i$, c'est-à-dire si et seulement si $u_i + v_i$ est impair. Donc :

$$
N_k(u \oplus v) \equiv N_k(u) + N_k(v) \pmod 2
$$

$$
\boxed{L_{k,p}(u \oplus v) = N_k(u \oplus v) \bmod 2 = (N_k(u) + N_k(v)) \bmod 2 = L_{k,p}(u) \oplus L_{k,p}(v)}
$$

> [!METHODE]
> $L_{k,p}$ est un **morphisme** de $(\Sigma^n, \oplus)$ vers $(\{0,1\}, \oplus)$ : c'est le caractère de parité associé au sous-groupe des positions $\equiv k \pmod p$.

### Q21
> [!INDICATION]
> a) Exprimer le nombre total de 1 de $w$ de deux façons : somme des $N_l(w)$ modulo 2, et somme « positions paires + positions impaires » (qui fait intervenir $L_{0,2}(w)$ et $L_{1,2}(w)$).
>
> [!INDICATION]
> b) Un ajout de $j$ zéros en tête de $w$ décale toutes les positions de $j$ : montrer $L_{l,p}(0^j w) = L_{(l-j) \bmod p,\ p}(w)$, puis utiliser a) et l'hypothèse. Pour $A_{0,2}$ et $A_{1,2}$, le décalage échange éventuellement les deux parités.

#### Solution

**a)** Par hypothèse, $L_{0,2}(w) = 0$ et $L_{1,2}(w) = 0$ : le nombre de 1 de $w$ aux positions paires et le nombre de 1 aux positions impaires sont tous deux pairs, donc le nombre total de 1 de $w$ est pair. Par ailleurs ce nombre total vaut $\sum_{l=0}^{p-1} N_l(w)$, et $N_l(w)$ est pair pour tout $l \in \{1,\dots,p-1\}$ (car $L_{l,p}(w) = 0$). Donc :

$$
N_0(w) \equiv \sum_{l=0}^{p-1} N_l(w) \equiv 0 \pmod 2
$$

$$
\boxed{L_{0,p}(w) = 0}
$$

**b)** Soit $w' = 0^j w$ ($j \ge 0$). Les 1 de $w'$ sont ceux de $w$, décalés de $j$ positions ; pour tout $l$ :

$$
L_{l,p}(w') = L_{(l-j) \bmod p,\ p}(w)
$$

Pour $k \in \{1,\dots,p-1\}$ : $(k-j) \bmod p$ vaut 0, auquel cas $L_{0,p}(w) = 0$ par a), ou un élément de $\{1,\dots,p-1\}$, auquel cas $L_{k',p}(w) = 0$ par hypothèse. Donc $\forall k \in \{1,\dots,p-1\},\ L_{k,p}(w') = 0$. De même :

$$
L_{0,2}(w') = L_{j \bmod 2,\ 2}(w) = 0
$$

$$
L_{1,2}(w') = L_{1 - (j \bmod 2),\ 2}(w) = 0
$$

$$
\boxed{L_{0,2}(w') = L_{1,2}(w') = 0 \text{ et } \forall k \in \{1,\dots,p-1\},\ L_{k,p}(w') = 0}
$$

### Q22
> [!INDICATION]
> Ajouter des 0 en queue ne déplace pas les 1 existants et n'en ajoute pas : l'ensemble des positions où $w'$ vaut 1 est le même que celui de $w$. Conclure sur $N_k(w') = N_k(w)$.

#### Solution

Soit $w' = w\,0^j$. Les lettres ajoutées sont des 0, donc l'ensemble des positions $i$ telles que $w'_i = 1$ est exactement $\{i < |w| : w_i = 1\}$. Par conséquent $N_k(w') = N_k(w)$ pour tout $k$, puis :

$$
\boxed{\forall w \in \Sigma^*,\ \forall w' \in w \cdot 0^*,\quad L_{k,p}(w') = L_{k,p}(w)}
$$

> [!METHODE]
> Q21b et Q22 disent que la famille $\{L_{k,p}\}$ ne distingue pas deux mots qui se déduisent par ajout de zéros en tête (à condition d'être « annulé » aussi par $A_{0,2}$ et $A_{1,2}$) ou en queue — c'est le point de départ de la relation d'équivalence évoquée en remarque du sujet (séparation de mots de longueur $N$ par un automate à $O(N \ln N)$ états).

## Bilan

**Méthodes à retenir** :

- **Programmation fonctionnelle sur les listes (OCaml)** : toute fonction récursive sur une liste suit le schéma `match l with [] -> ... | t :: q -> ... f q ...` ; le cons `::` construit en tête en $O(1)$ ; la division `/` est entière. Fonctions usuelles à connaître : `longueur`, `insertion` (dans une liste triée), `tri_insertion`, `selection_n` (élément de rang $n$), `paquets_de_cinq`, `medians`, `partage` (Q1–Q7).
- **Sélection linéaire (médiane des médianes)** : `selection` traduit l'Algorithme 1 (Q8) ; la récurrence $T(n) \le T(\lceil n/5 \rceil) + T(\lfloor 8n/11 \rfloor) + 4n$ se résout par récurrence forte avec $C = 200 + T(55)$, en utilisant que $T$ est croissante pour l'initialisation (Q9) : $T(n) \le C\,n$, donc $O(n)$ dans le pire cas. Vigilance : médiane inférieure $a_{\lfloor (n-1)/2 \rfloor}$ (exemple de Q6) ; dans `partage`, le pivot va dans la seconde liste (correction des rangs + terminaison).
- **Clique de célébrités** : une célébrité est connue de tous (boucle comprise) et ne connaît que des célébrités ; unicité (Q11, double inclusion croisée) ; réduction au graphe privé d'un sommet (Q12, trichotomie) ; l'algorithme d'élimination (Q15) parcourt les sommets en testant deux arêtes par sommet et renvoie exactement $C_G$ quand $C_G \neq \emptyset$ (Q16, récurrence sur le nombre de sommets avec Q12). En Python : liste d'adjacence, test d'arête `(s,c)` par `c in G[s]`.
- **Automates $A_{k,p}$** : $\hat\delta(q_0,w) = (|w| \bmod p,\ N_k(w) \bmod 2)$ (Q17–Q18), donc $L_{k,p}(w) = 1$ ssi le nombre de 1 de $w$ aux positions $\equiv k \pmod p$ est impair. Conséquences : tout mot reconnu par $A_{k,p}$ l'est par un autre automate de la famille élargie (Q19, argument de parité) ; $L_{k,p}$ est additive pour le XOR (Q20) ; les hypothèses de Q21 se conservent par ajout de zéros en tête (Q21b, décalage d'indices) et $L_{k,p}$ est invariant par ajout de zéros en queue (Q22).

**Pré-requis à revoir** : récursivité et filtrage de motif en OCaml, complexité et récurrences (récurrence forte), graphes orientés et listes d'adjacence en Python, automates déterministes et transition étendue aux mots, arithmétique modulaire et parité.

**Questions classiques transposables** : Q1–Q7 (fonctions de base sur les listes en OCaml), Q8–Q9 (traduction d'algorithme + preuve de complexité $O(n)$), Q11–Q12 (unicité et réduction, double inclusion), Q13/Q15 (traduction Python sur listes d'adjacence), Q16 (récurrence sur le nombre de sommets), Q18 (état atteint par $\hat\delta$), Q19–Q22 (parité, décalage d'indices, invariance par ajout de 0).
