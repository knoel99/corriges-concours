# CCINP MP — Informatique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Opus 5.5 | max · standard | 18/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fd1a482796ebbdbb602b895ffe51f31b72ffb63a#diff-4c694ddbd0ba30ebd5370a1aef2b108e78232efb7cc74cbf76d4d79dde7fa833) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2019 (épreuve spécifique MP, code MPIN007, jeudi 2 mai, 14 h – 18 h, durée 4 h, calculatrices interdites). Le sujet comporte **trois parties indépendantes et 37 questions** :

- **Partie I — Inversions de permutations (Informatique pour tous, Python)** (Q1 à Q10) : définition des inversions d'une permutation, lien avec le tri à bulles, table d'inversions et bijection entre permutations de taille $n$ et tables de $E_n$.
- **Partie II — Théorie des automates et des langages rationnels** (Q11 à Q18) : racine carrée d'un langage (exemples, clôture par racine carrée), modification d'automate, automate de Glushkov et déterminisation.
- **Partie III — Algorithmique des mots sans facteur carré (OCaml)** (Q19 à Q37) : définitions (carré, facteur, répétition), algorithme naïf, puis algorithme de Main-Lorentz (diviser pour régner, carrés centrés, tables de préfixes/suffixes communs lcp/lcs).

**Notations** : $\Sigma^*$ est l'ensemble des mots finis sur $\Sigma$, $\varepsilon$ le mot vide, $L \odot L = \{uu, u \in L\}$ le carré d'un langage (définition 6), $\lfloor x \rfloor$ la partie entière de $x$, $\mathrm{Card}(A)$ le cardinal de $A$.

**Erreur d'énoncé** : la condition de carré centré sur $v$, admise après Q30, doit se lire $\geq j$ et non $\geq |v| - j$ (remarque de Q30) ; Q36 utilise la condition corrigée.

## Partie I — Inversions de permutations (Informatique pour tous)

### Q1
#### Solution
$\sigma = 140253$ signifie $\sigma_0 = 1$, $\sigma_1 = 4$, $\sigma_2 = 0$, $\sigma_3 = 2$, $\sigma_4 = 5$, $\sigma_5 = 3$. On cherche les couples $(i, j)$ avec $i < j$ et $\sigma_i > \sigma_j$ :

- $i = 0$ ($\sigma_0 = 1$) : seul $j = 2$ convient ($\sigma_2 = 0$) ;
- $i = 1$ ($\sigma_1 = 4$) : $j = 2, 3, 5$ ($\sigma_2 = 0$, $\sigma_3 = 2$, $\sigma_5 = 3$) ;
- $i = 2$ ($\sigma_2 = 0$) : aucun ;
- $i = 3$ ($\sigma_3 = 2$) : aucun ($\sigma_4 = 5$, $\sigma_5 = 3$) ;
- $i = 4$ ($\sigma_4 = 5$) : $j = 5$ ($\sigma_5 = 3$).

$$\boxed{\mathrm{Inv}(\sigma) = \{(0,2),\ (1,2),\ (1,3),\ (1,5),\ (4,5)\}}$$

$$\boxed{\mathrm{inv}(\sigma) = 5}$$

### Q2
#### Solution
Traduction fidèle de l'algorithme 1 (bornes incluses, boucles décroissantes) :

```python
def tri_bulle(L):
    n = len(L)
    for i in range(n - 1, 0, -1):          # i de n-1 à 1
        for j in range(n - 1, n - i - 1, -1):  # j de n-1 à n-i
            if L[j] < L[j - 1]:
                L[j], L[j - 1] = L[j - 1], L[j]
    return L                                # la liste est triée en place
```

### Q3
#### Solution
Un échange porte sur deux positions adjacentes $j - 1$ et $j$, avec $L[j] < L[j-1]$. Avant l'échange, la paire $(j-1, j)$ est une inversion ($j-1 < j$ et $L[j-1] > L[j]$) ; après l'échange, elle ne l'est plus : cette paire contribue donc à **une inversion de moins**.

Soit $k \notin \{j-1, j\}$. Les deux valeurs échangées occupent les mêmes deux positions relativement à $k$ (toutes deux après $k$ si $k < j-1$, toutes deux avant $k$ si $k > j$) ; l'échange ne change donc que l'affectation des valeurs $L[j-1]$ et $L[j]$ aux positions $j-1$ et $j$. Le nombre d'inversions entre $k$ et ces deux positions vaut, avant comme après, $[L[k] > L[j-1]] + [L[k] > L[j]]$ si $k < j-1$, et $[L[j-1] > L[k]] + [L[j] > L[k]]$ si $k > j$ : ces expressions sont symétriques en les deux valeurs échangées. Aucune autre paire n'est affectée.

**Bilan** : la nouvelle liste a exactement une inversion de moins.

### Q4
#### Solution
On reprend le tri à bulles en comptant les échanges. D'après Q3, chaque échange fait diminuer le nombre d'inversions d'exactement 1 ; la liste triée obtenue en fin d'algorithme a 0 inversion. Le nombre d'échanges effectués est donc exactement $\mathrm{inv}(\sigma)$ :

```python
def nombre_inversions(L):
    L = L[:]                     # copie : on ne modifie pas la liste appelante
    n = len(L)
    c = 0
    for i in range(n - 1, 0, -1):
        for j in range(n - 1, n - i - 1, -1):
            if L[j] < L[j - 1]:
                L[j], L[j - 1] = L[j - 1], L[j]
                c = c + 1
    return c
```

### Q5
#### Solution
$\alpha_i = \mathrm{Card}\{j \in \{i+1, \dots, n-1\} : \sigma_j < \sigma_i\}$ avec $\sigma = 140253$ :

- $\alpha_0$ : les $\sigma_j < 1$ pour $j \geq 1$ : seulement $\sigma_2 = 0$, donc $\alpha_0 = 1$ ;
- $\alpha_1$ : $\sigma_j < 4$ : $\sigma_2 = 0$, $\sigma_3 = 2$, $\sigma_5 = 3$, donc $\alpha_1 = 3$ ;
- $\alpha_2 = 0$ ($\sigma_2 = 0$ est le minimum) ;
- $\alpha_3$ : $\sigma_j < 2$ pour $j \in \{4, 5\}$ : $\sigma_4 = 5$, $\sigma_5 = 3$, donc $\alpha_3 = 0$ ;
- $\alpha_4$ : $\sigma_5 = 3 < 5$, donc $\alpha_4 = 1$ ;
- $\alpha_5 = 0$.

$$\boxed{\mathrm{Tab}_{\sigma} = (1,\ 3,\ 0,\ 0,\ 1,\ 0)}$$

(Coïncidence attendue : la somme des $\alpha_i$ vaut $5 = \mathrm{inv}(\sigma)$, cf. Q1.)

### Q6
#### Solution
Pour tout $i$, $\alpha_i$ est le cardinal d'une partie de $\{i+1, \dots, n-1\}$, ensemble qui a $n - 1 - i$ éléments. Donc :

$$0 \leq \alpha_i \leq n - 1 - i$$

Or $E_n = \prod_{k=1}^{n} \{0, \dots, n-k\}$ : la composante d'indice $k$ (de 1 à $n$) varie dans $\{0, \dots, n-k\}$. Avec $k = i+1$, la composante d'indice $i$ (de 0 à $n-1$) varie dans $\{0, \dots, n-1-i\}$. Ainsi :

$$\boxed{\mathrm{Tab}_{\sigma} \in E_n}$$

### Q7
#### Solution
$\mathrm{Tab}_{\sigma}[0] = \alpha_0 = \mathrm{Card}\{j \in \{1, \dots, n-1\} : \sigma_j < \sigma_0\}$. Comme $\sigma$ est une permutation de $\{0, \dots, n-1\}$, les valeurs $\{\sigma_1, \dots, \sigma_{n-1}\}$ sont exactement $\{0, \dots, n-1\} \setminus \{\sigma_0\}$, et celles strictement inférieures à $\sigma_0$ sont exactement $\{0, 1, \dots, \sigma_0 - 1\}$ :

$$\boxed{\sigma_0 = \mathrm{Tab}_{\sigma}[0]}$$

### Q8
#### Solution
**Cardinaux.** $|S_n| = n!$ et le produit vaut $n \cdot (n-1) \cdots 1$ :

$$|E_n| = \prod_{k=1}^{n} (n - k + 1)$$

$$|E_n| = n!$$

**Injectivité de Tab.** Soient $\sigma, \tau \in S_n$ avec $\mathrm{Tab}_{\sigma} = \mathrm{Tab}_{\tau} = (\alpha_0, \dots, \alpha_{n-1})$. Montrons par récurrence que $\sigma_i = \tau_i$ pour tout $i$. Pour $i = 0$, c'est Q7 : $\sigma_0 = \alpha_0 = \tau_0$. Supposons $\sigma_j = \tau_j$ pour tout $j < i$, et soit $U = \{\sigma_0, \dots, \sigma_{i-1}\} = \{\tau_0, \dots, \tau_{i-1}\}$. Les valeurs occupant les positions $i$ à $n-1$ dans $\sigma$ (resp. $\tau$) sont exactement $\{0, \dots, n-1\} \setminus U$, le même ensemble. Or $\alpha_i$ est le nombre de ces valeurs strictement inférieures à $\sigma_i$ (resp. $\tau_i$) ; $\sigma_i$ et $\tau_i$ sont donc tous deux le $(\alpha_i + 1)$-ième plus petit élément de $\{0, \dots, n-1\} \setminus U$ (en comptant à partir de 0 : l'élément d'indice $\alpha_i$). D'où $\sigma_i = \tau_i$. Ainsi $\sigma = \tau$ : Tab est injective.

Une application injective entre deux ensembles finis de même cardinal est bijective :

$$\boxed{\mathrm{Tab} : S_n \to E_n \text{ est bijective}}$$

### Q9
#### Solution
```python
def permutation_vers_table(L):
    n = len(L)
    T = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if L[j] < L[i]:
                T[i] = T[i] + 1
    return T
```

Complexité : $O(n^2)$ comparaisons. Exemple : `permutation_vers_table([1,4,0,2,5,3])` renvoie `[1, 3, 0, 0, 1, 0]` (Q5).

### Q10
#### Solution
D'après la preuve de Q8, $\sigma_i$ s'obtient comme la valeur d'indice $\alpha_i$ dans la liste triée des valeurs non encore utilisées. On maintient cette liste triée et on en retire l'élément d'indice $\alpha_i$ :

```python
def table_vers_permutation(L):
    n = len(L)
    dispo = list(range(n))       # valeurs disponibles, toujours triées
    P = [0] * n
    for i in range(n):
        P[i] = dispo.pop(L[i])   # L[i]-ième plus petite valeur restante
    return P
```

Vérification : `table_vers_permutation([1, 3, 0, 0, 1, 0])` renvoie `[1, 4, 0, 2, 5, 3]`. Complexité : $O(n^2)$ (le `pop` décale les éléments restants).

## Partie II — Théorie des automates et des langages rationnels

### Q11
#### Solution
$L = a^*b^*$ sur $\Sigma = \{a, b\}$. Soit $u \in \Sigma^*$. Si $u$ contient le facteur $ba$, alors $uu$ contient $ba$, donc $uu \notin a^*b^*$ et $u \notin \sqrt{L}$. Sinon $u = a^p b^q$ avec $p, q \geq 0$, et :

$$uu = a^p b^q a^p b^q \in a^*b^* \iff q = 0 \text{ ou } p = 0$$

Autrement dit $u \in \sqrt{L}$ ssi $u \in a^*$ ou $u \in b^*$ :

$$\boxed{\sqrt{a^*b^*} = a^* \cup b^*}$$

### Q12
#### Solution
$L = b^*a^*b^*$. Un mot appartient à $b^*a^*b^*$ ssi ses lettres $a$ forment un seul bloc (aucun $b$ entre deux $a$) ; tout préfixe d'un mot de $L$ est donc encore dans $L$. Si $uu \in L$, son préfixe $u$ est dans $L$, donc $u = b^i a^j b^k$ et :

$$uu = b^i a^j b^{k+i} a^j b^k \in b^*a^*b^* \iff j = 0 \text{ ou } (i = 0 \text{ et } k = 0)$$

Donc $u \in \sqrt{L}$ ssi $u \in b^*$ ou $u \in a^*$ (réciproquement, $a^p a^p$ et $b^q b^q$ sont dans $L$) :

$$\boxed{\sqrt{b^*a^*b^*} = a^* \cup b^*}$$

### Q13
#### Solution
Par définition 8, $L_{3,\{1\}}$ est le langage reconnu par l'automate obtenu à partir de $A = (Q, \Sigma, q_0, F, \delta)$ en prenant $3$ comme état initial et $\{1\}$ comme ensemble d'états finaux, **sans changer les transitions** :

$$\boxed{A_{3,\{1\}} = (Q,\ \Sigma,\ 3,\ \{1\},\ \delta)}$$

Le graphe est celui de $A$, avec la flèche initiale déplacée sur l'état $3$, l'état $1$ marqué final et l'état $3$ qui ne l'est plus. Transitions de $A$, conservées :

| état | lu $a$ | lu $b$ |
|---|---|---|
| $0$ | $1$ | — |
| $1$ (seul final) | $1$ | $3$ |
| $2$ | $0$ | $3$ |
| $3$ (initial) | $3$ | $1$ |

Les états $0$ et $2$ ne sont pas accessibles depuis $3$ et peuvent être supprimés. Depuis $3$, la lettre $a$ ne change pas d'état et la lettre $b$ fait passer de $3$ à $1$ ou de $1$ à $3$ : $L_{3,\{1\}}$ est l'ensemble des mots de $\{a,b\}^*$ qui contiennent un nombre impair de $b$.

### Q14
#### Solution
L'expression est $a(a + ba^*b)^*ba^*$. Les occurrences de lettres, numérotées de gauche à droite, sont $a_1$, puis $a_2$, $b_1$, $a_3$, $b_2$ dans le groupe $(a + ba^*b)$, puis $b_3$, $a_4$ en suffixe.

**1. Linéarisé.**

$$L' = a_1\,(a_2 + b_1 a_3^* b_2)^*\, b_3\, a_4^*$$

**2. Premiers, derniers, facteurs de longueur 2.** Tout mot de $L'$ commence par $a_1$ et se termine par $b_3$ ou par $a_4$ (selon que $a_4^*$ est vide ou non) :

$$\boxed{\mathrm{Init}(L') = \{a_1\}}$$

$$\boxed{\mathrm{Der}(L') = \{b_3,\ a_4\}}$$

Les facteurs de longueur 2 possibles sont obtenus en parcourant l'expression : après $a_1$ vient $a_2$, $b_1$ ou $b_3$ ; après $a_2$ vient $a_2$, $b_1$ ou $b_3$ ; après $b_1$ vient $a_3$ ou $b_2$ (le bloc $a_3^*$ peut être vide) ; après $a_3$ vient $a_3$ ou $b_2$ ; après $b_2$ vient $a_2$, $b_1$ ou $b_3$ ; après $b_3$ vient $a_4$ ; après $a_4$ vient $a_4$ :

$$\boxed{\mathrm{Trans}(L') = \{(x, y) : xy \text{ est un facteur de longueur 2 d'un mot de } L'\}}$$

Ce qui donne les 15 couples : $(a_1,a_2)$, $(a_1,b_1)$, $(a_1,b_3)$, $(a_2,a_2)$, $(a_2,b_1)$, $(a_2,b_3)$, $(b_1,a_3)$, $(b_1,b_2)$, $(a_3,a_3)$, $(a_3,b_2)$, $(b_2,a_2)$, $(b_2,b_1)$, $(b_2,b_3)$, $(b_3,a_4)$, $(a_4,a_4)$.

**3. Automate de Glushkov $G$.** États : $q_0$ (initial) plus un état par lettre linéarisée $\{a_1, a_2, a_3, a_4, b_1, b_2, b_3\}$, soit 8 états. Transitions : $q_0 \xrightarrow{a} a_1$ (seul élément de $\mathrm{Init}(L')$), et, pour chaque $(x, y) \in \mathrm{Trans}(L')$, une transition de $x$ vers $y$ étiquetée par la lettre de $y$ sans son indice ; états finaux : $\mathrm{Der}(L') = \{b_3, a_4\}$ ($q_0$ n'est pas final car $\varepsilon \notin L$).

| état | lu $a$ | lu $b$ |
|---|---|---|
| $q_0$ (initial) | $a_1$ | — |
| $a_1$ | $a_2$ | $b_1$, $b_3$ |
| $a_2$ | $a_2$ | $b_1$, $b_3$ |
| $b_1$ | $a_3$ | $b_2$ |
| $a_3$ | $a_3$ | $b_2$ |
| $b_2$ | $a_2$ | $b_1$, $b_3$ |
| $b_3$ (final) | $a_4$ | — |
| $a_4$ (final) | $a_4$ | — |

### Q15
#### Solution
$G$ n'est pas déterministe : depuis $a_1$, $a_2$ et $b_2$, la lettre $b$ mène à la fois à $b_1$ et à $b_3$. On applique la construction par sous-ensembles à partir de $\{q_0\}$, en ne gardant que les parties accessibles ; une partie est finale si elle contient $b_3$ ou $a_4$ :

| état déterminisé | lu $a$ | lu $b$ |
|---|---|---|
| $\{q_0\}$ (initial) | $\{a_1\}$ | $\emptyset$ |
| $\{a_1\}$ | $\{a_2\}$ | $\{b_1, b_3\}$ |
| $\{a_2\}$ | $\{a_2\}$ | $\{b_1, b_3\}$ |
| $\{b_1, b_3\}$ (final) | $\{a_3, a_4\}$ | $\{b_2\}$ |
| $\{a_3, a_4\}$ (final) | $\{a_3, a_4\}$ | $\{b_2\}$ |
| $\{b_2\}$ | $\{a_2\}$ | $\{b_1, b_3\}$ |
| $\emptyset$ (puits) | $\emptyset$ | $\emptyset$ |

$$\boxed{\text{6 états accessibles non vides, plus le puits } \emptyset \text{ ; états finaux } \{b_1, b_3\} \text{ et } \{a_3, a_4\}}$$

### Q16
#### Solution
Soit $u \in \Sigma^*$. Par la propriété admise $\delta^*(q, vw) = \delta^*(\delta^*(q, v), w)$ appliquée avec $q = q_0$, $v = u$, $w = u$ :

$$\delta^*(q_0, uu) = \delta^*(\delta^*(q_0, u),\ u)$$

Posons $q = \delta^*(q_0, u)$. Alors $uu \in L$ ssi $\delta^*(q_0, uu) \in F$ ssi $\delta^*(q, u) \in F$ ssi $u \in L_{q, F}$. Et par définition $q = \delta^*(q_0, u)$ ssi $u \in L_{q_0, \{q\}}$. Donc :

$$\boxed{u \in \sqrt{L} \iff uu \in L}$$

$$\boxed{uu \in L \iff \exists q \in Q,\ u \in L_{q_0,\{q\}} \text{ et } u \in L_{q,F}}$$

### Q17
#### Solution
D'après Q16 :

$$\sqrt{L} = \bigcup_{q \in Q} \left( L_{q_0,\{q\}} \cap L_{q,F} \right)$$

Chaque $L_{q_0,\{q\}}$ et chaque $L_{q,F}$ est reconnu par un automate fini déterministe ($A_{q_0,\{q\}}$ et $A_{q,F}$), donc est un langage rationnel par le théorème 1. La définition 5 donne la stabilité des rationnels par intersection et par union finie (union sur les $q \in Q$, ensemble fini). Donc :

$$\boxed{\sqrt{L} \text{ est un langage rationnel}}$$

### Q18
#### Solution
Soit $w \in \sqrt{L} \odot \sqrt{L}$. Par définition 6, il existe $u \in \sqrt{L}$ tel que $w = uu$. Par définition 7, $u \in \sqrt{L}$ signifie $uu \in L$. Donc $w = uu \in L$ :

$$\boxed{\left(\sqrt{L} \odot \sqrt{L}\right) \subset L}$$

L'inclusion peut être stricte : pour $L = a^*b^*$, $\sqrt{L} \odot \sqrt{L} = \{a^{2p}, p \geq 0\} \cup \{b^{2q}, q \geq 0\}$ (Q11) ne contient pas $ab$, qui est dans $L$.

## Partie III — Algorithmique des mots sans facteur carré

### Q19
#### Solution
```ocaml
let rec longueur l =
  match l with
  | [] -> 0
  | _ :: q -> 1 + longueur q
```

### Q20
#### Solution
```ocaml
let rec sous_liste l k lg =
  match l with
  | [] -> []
  | t :: q ->
      if k > 0 then sous_liste q (k - 1) lg        (* sauter k éléments *)
      else if lg > 0 then t :: sous_liste q 0 (lg - 1)  (* prendre lg éléments *)
      else []
```

`sous_liste l k lg` renvoie la sous-liste de `l` commençant à l'indice `k` (indexation à partir de 0) et de longueur `lg` (tronquée si `l` est trop courte).

### Q21
#### Solution
Une répétition est un facteur carré non vide, c'est-à-dire un facteur de la forme $xx$ avec $x \neq \varepsilon$.

1. `aabfa` : contient le facteur $aa = a \cdot a$ → **oui** ;
2. `abfdanq` : un facteur carré $xx$ impose deux lettres égales à distance $|x|$ ; la seule lettre répétée, $a$ (positions 0 et 4), donnerait $|x| = 4$, donc un carré de longueur $8 > 7$ → **non** ;
3. `ababa` : contient le facteur $abab = (ab)(ab)$ → **oui** ;
4. `avba` : deux lettres consécutives sont toujours distinctes ($a \neq v$, $v \neq b$, $b \neq a$) ; seul facteur de longueur 4 : `avba` $= av \cdot ba$ avec $av \neq ba$ → **non**.

### Q22
#### Solution
Soit $w$ un mot de longueur $n \geq 4$ sur un alphabet à au plus deux lettres. Si $w$ n'utilise qu'une lettre, $w = aa\dots a$ contient $aa$. Sinon l'alphabet est $\{a, b\}$ et on regarde les quatre premières lettres $w_0 w_1 w_2 w_3$. Si $w_i = w_{i+1}$ pour un $i \in \{0,1,2\}$, alors $w_i w_{i+1} = x x$ avec $|x| = 1$ est un facteur carré. Sinon $w_0 \neq w_1$, $w_1 \neq w_2$, $w_2 \neq w_3$, ce qui force (avec deux lettres) $w_2 = w_0$ et $w_3 = w_1$ : le facteur $w_0 w_1 w_2 w_3 = (w_0 w_1)^2$ est un carré. Dans tous les cas :

$$\boxed{|w| \geq 4 \implies w \text{ contient une répétition}}$$

### Q23
#### Solution
```ocaml
let estCarre w =
  let n = longueur w in
  if n mod 2 <> 0 then false
  else
    let m = n / 2 in
    sous_liste w 0 m = sous_liste w m m
```

$w$ est un carré ssi sa longueur est paire et ses deux moitiés sont égales ($w = x \cdot x$ avec $|x| = n/2$).

### Q24
#### Solution
`longueur` et `sous_liste` ne font aucune comparaison de lettres (parcours structurel). La seule comparaison de lettres est l'égalité `sous_liste w 0 m = sous_liste w m m`, qui compare deux listes de longueur $m = n/2$ élément par élément : au plus $m$ comparaisons.

$$\boxed{\text{au plus } \lfloor n/2 \rfloor \text{ comparaisons de lettres, soit } O(n)}$$

### Q25
#### Solution
On fait glisser sur $w$ une fenêtre de longueur $2m$ et on teste si cette fenêtre est un carré :

```ocaml
let rec contientRepetitionAux w m =
  let n = longueur w in
  if m < 1 || n < 2 * m then false
  else
    estCarre (sous_liste w 0 (2 * m))
    || contientRepetitionAux (sous_liste w 1 (n - 1)) m
```

Chaque fenêtre de longueur $2m$ (positions de départ $0$ à $n - 2m$) est examinée ; la récursion s'arrête dès qu'une fenêtre est un carré. Pour $m < 1$, la fonction renvoie `false` : une répétition exige $x \neq \varepsilon$ (sans ce test, `estCarre []` vaudrait `true`).

### Q26
#### Solution
Si $w$ contient la répétition $xx$, alors $xx$ est un facteur de $w$, donc :

$$2|x| \leq n$$

D'où $|x| \leq n/2$, et comme $|x|$ est entier :

$$\boxed{|x| \leq \lfloor n/2 \rfloor}$$

### Q27
#### Solution
D'après Q26, il suffit de tester les longueurs de moitié $m$ de $1$ à $\lfloor n/2 \rfloor$ (on démarre à 1 car une répétition exige $x \neq \varepsilon$) :

```ocaml
let contientRepetition w =
  let n = longueur w in
  let rec aux m =
    if m > n / 2 then false        (* n/2 = partie entière *)
    else contientRepetitionAux w m || aux (m + 1)
  in
  aux 1
```

### Q28
#### Solution
Pour $m$ fixé, `contientRepetitionAux w m` examine $n - 2m + 1$ fenêtres de départ, et chaque test `estCarre` coûte au plus $m$ comparaisons de lettres (Q24). Le nombre total de comparaisons est donc au plus :

$$\sum_{m=1}^{\lfloor n/2 \rfloor} m\,(n - 2m + 1)$$

Avec $M = \lfloor n/2 \rfloor \sim n/2$, cette somme vaut $(n+1)\frac{M(M+1)}{2} - 2\frac{M(M+1)(2M+1)}{6} \sim \frac{n^3}{24}$ :

$$\boxed{\text{complexité } O(n^3) \text{ en nombre de comparaisons de caractères}}$$

### Q29
#### Solution
$u = abababaa$ et $v = ababaaa$. Comparaison lettre à lettre :

$$u = a\,b\,a\,b\,a\,\mathbf{b}\,a\,a$$

$$v = a\,b\,a\,b\,a\,\mathbf{a}\,a\,a$$

Les cinq premières lettres coïncident ($ababa$), la sixième diffère ($b$ vs $a$). Le plus grand préfixe commun est :

$$\boxed{\mathrm{lcp}(u, v) = ababa \ \text{(longueur } 5)}$$

### Q30
#### Solution
Dans les inégalités, $\mathrm{lcp}$ et $\mathrm{lcs}$ désignent les longueurs $|\mathrm{lcp}|$ et $|\mathrm{lcs}|$. Posons $m = |u| - i$. Par convention $u[0, -1] = \varepsilon$ (définition 9), donc pour $i = 0$ on a $\mathrm{lcs}(u[0,-1], u) = 0$.

**Sens direct.** Supposons que $uv$ contienne un carré centré sur $u$ : il existe $w \neq \varepsilon$ et des mots $u'$, $w'$, $w''$, $v''$ avec $u = u'ww'$, $v = w''v''$ et $w = w'w''$ (définition 13), de sorte que $uv = u'wwv''$. Choisissons $i = |u| - |w|$, qui est bien dans $\{0, \dots, |u|-1\}$ car $1 \leq |w| \leq |u|$. Alors $u[i, |u|-1]$ est le suffixe de longueur $|w|$ de $u = u'w'w''w'$, c'est-à-dire $w''w'$. On a donc $\mathrm{lcp}(u[i,|u|-1], v) = \mathrm{lcp}(w''w', w''v'') \geq |w''|$. D'autre part $u[0, i-1] = u'w'$ et $u$ se termine par $w'$, donc $\mathrm{lcs}(u[0,i-1], u) \geq |w'|$. Au total :

$$\mathrm{lcs}(u[0,i-1], u) + \mathrm{lcp}(u[i,|u|-1], v) \geq |u| - i$$

**Réciproque.** Soit $i \in \{0, \dots, |u|-1\}$ tel que $a + b \geq m$, avec $a = \mathrm{lcp}(u[i,|u|-1], v)$, $b = \mathrm{lcs}(u[0,i-1], u)$ et $m = |u| - i$. Notons $A = u[i,|u|-1]$.

- Si $b \geq m$ : le suffixe de $u$ de longueur $m$ est $A$, et par définition de lcs il égale aussi le suffixe de longueur $m$ de $u[0,i-1]$, donc $u[i-m, i-1] = A$. Le facteur $u[i-m, i+m-1] = AA$ de $u$ est un carré centré sur $u$.
- Si $b < m$ : posons $t = m - b$, donc $1 \leq t \leq a$ (car $a + b \geq m$). Le suffixe $C$ de $u$ de longueur $b$ vérifie $C = u[i-b, i-1] = u[|u|-b, |u|-1]$ ; écrivons $A = A' C$ avec $|A'| = t$. Comme $t \leq a = \mathrm{lcp}(A, v)$, le mot $v$ commence par $A'$. Alors $u = P\,C\,A'\,C$ (avec $P = u[0, i-b-1]$) et $v$ commence par $A'$, donc $uv$ contient le facteur $(CA')^2$ en position $i-b$, de demi-longueur $b + t = m$, centré en $|u| - b \leq |u|$ : c'est un carré centré sur $u$.

Dans les deux cas, la condition sur $i$ entraîne l'existence d'un carré centré sur $u$, ce qui achève la démonstration. (Le cas d'un carré centré sur $v$ se traite symétriquement.)

**Remarque (erreur d'énoncé).** Pour un carré centré sur $v$ ($u = u'w'$, $v = w''wv''$, $w = w'w''$), le même raisonnement mené avec $j = |w|$ donne $\mathrm{lcs}(v[0,j-1], u) \geq |w'|$ et $\mathrm{lcp}(v, v[j,|v|-1]) \geq |w''|$, d'où la condition

$$\mathrm{lcs}(v[0,j-1], u) + \mathrm{lcp}(v, v[j,|v|-1]) \geq j$$

et non $\geq |v| - j$ comme l'écrit l'énoncé (le cas $j = |v|$, exclu de l'énoncé, donne un carré déjà centré sur $u$). Contre-exemple à la version de l'énoncé : pour $u = a$ et $v = babca$, $uv = ababca$ contient le carré $abab$ centré sur $v$ ($w' = a$, $w'' = b$), mais aucun $j \in \{1, \dots, 4\}$ ne vérifie l'inégalité en $|v| - j$, alors que $j = 2$ vérifie la condition corrigée ($1 + 1 \geq 2$). Q36 utilise la condition corrigée.

### Q31
#### Solution
$u = aabbba$ (indices 0 à 5). $\mathrm{pref}_u[i] = \mathrm{lcp}(u[i,5], u)$ : comparer le suffixe de $u$ commençant en $i$ avec $u$ lui-même.

- $i=0$ : 6 ; $i=1$ : $u[1]=a=u[0]$ puis $u[2]=b \neq u[1]=a$ → 1 ; $i=2,3,4$ : 0 ; $i=5$ : $u[5]=a=u[0]$ → 1.

$\mathrm{pref}_{u,v}[i] = \mathrm{lcp}(u[i,5], v)$ avec $v = abbaab$ :

- $i=0$ : $a=a$, puis $u[1]=a \neq v[1]=b$ → 1 ; $i=1$ : $abb$ commun puis $u[4]=b \neq v[3]=a$ → 3 ; $i=2,3,4$ : 0 ; $i=5$ : $a=a$ → 1.

$$\boxed{\mathrm{pref}_u = [6,\ 1,\ 0,\ 0,\ 0,\ 1]}$$

$$\boxed{\mathrm{pref}_{u,v} = [1,\ 3,\ 0,\ 0,\ 0,\ 1]}$$

### Q32
#### Solution
Déroulons l'algorithme 2 sur $u = aaabaaabaaab$ (longueur 12, motif $aaab$ répété 3 fois). Initialisation : $i = 0$, $g = 0$, $\mathrm{pref}[0] = 12$. À chaque $i$, on mémorise $(f, g, \mathrm{pref}[i])$ à l'issue de la boucle interne :

| $i$ | $f$ | $g$ | $\mathrm{pref}[i]$ | branche |
|---|---|---|---|---|
| 0 | — | 0 | 12 | initialisation |
| 1 | 1 | 3 | 2 | sinon (boucle tant que : $u[1]=u[0]$, $u[2]=u[1]$, $u[3]\neq u[2]$) |
| 2 | 1 | 3 | 1 | $\mathrm{pref}[1] = 2 > g - i = 1$ |
| 3 | 3 | 3 | 0 | sinon ($u[3] \neq u[0]$) |
| 4 | 4 | 12 | 8 | sinon (boucle tant que jusqu'à $g = 12$) |
| 5 | 4 | 12 | 2 | $\mathrm{pref}[1] = 2 < g - i = 7$ |
| 6 | 4 | 12 | 1 | $\mathrm{pref}[2] = 1 < 6$ |
| 7 | 4 | 12 | 0 | $\mathrm{pref}[3] = 0 < 5$ |
| 8 | 4 | 12 | 4 | $\mathrm{pref}[4] = 8 > g - i = 4$ |
| 9 | 4 | 12 | 2 | $\mathrm{pref}[5] = 2 < 3$ |
| 10 | 4 | 12 | 1 | $\mathrm{pref}[6] = 1 < 2$ |
| 11 | 4 | 12 | 0 | $\mathrm{pref}[7] = 0 < 1$ |

$$\boxed{\mathrm{pref} = [12,\ 2,\ 1,\ 0,\ 8,\ 2,\ 1,\ 0,\ 4,\ 2,\ 1,\ 0]}$$

(Cohérent avec la périodicité 4 de $u$ : $\mathrm{pref}[4] = 8$, $\mathrm{pref}[8] = 4$.)

### Q33
#### Solution
On a $\mathrm{suff}_u[i] = \mathrm{lcs}(u[0,i], u)$. En renversant les mots, un suffixe commun devient un préfixe commun :

$$\boxed{\mathrm{suff}_u[i] = \mathrm{pref}_{\mathrm{rev}(u)}[\,|u| - 1 - i\,]}$$

Il suffit donc d'appliquer l'algorithme 2 au mot renversé $\mathrm{rev}(u)$, puis de retourner le tableau obtenu :

```ocaml
let suff u =
  let n = longueur u in
  let ru = renverse u in              (* renverse : 'a list -> 'a list *)
  let p = algorithme2 ru in           (* tableau pref de ru, algorithme 2 *)
  let s = Array.make n 0 in
  for i = 0 to n - 1 do
    s.(i) <- p.(n - 1 - i)
  done;
  s
```

### Q34
#### Solution
D'après Q30, $uv$ contient un carré centré sur $u$ ssi il existe $i \in \{0, \dots, |u|-1\}$ tel que $\mathrm{lcs}(u[0,i-1], u) + \mathrm{lcp}(u[i,|u|-1], v) \geq |u| - i$. Avec les tables, $\mathrm{lcp}(u[i,|u|-1], v) = \mathrm{pref}_{u,v}[i]$ et $\mathrm{lcs}(u[0,i-1], u) = \mathrm{suff}_u[i-1]$ (avec la convention $\mathrm{suff}_u[-1] = 0$) :

```ocaml
let carre_centre_sur_u u v =
  let n = longueur u in
  let puv = tabpref u v in            (* puv.(i) = lcp(u[i..], v), donné *)
  let su  = suff u in                 (* su.(i) = lcs(u[0..i], u), Q33 *)
  let rec test i =
    if i >= n then false
    else
      let b = if i = 0 then 0 else su.(i - 1) in
      b + puv.(i) >= n - i || test (i + 1)
  in
  test 0
```

### Q35
#### Solution
`tabpref u v` coûte $O(|u|)$ comparaisons (admis), `suff u` coûte $O(|u|)$ (Q33, même calcul sur le mot renversé), et la boucle `test` parcourt les $|u|$ indices en temps constant chacun. Au total :

$$\boxed{O(|u|) \text{ comparaisons de caractères}}$$

### Q36
#### Solution
Principe « diviser pour régner » : une répétition de $w$ est entièrement dans la première moitié $u$, entièrement dans la seconde moitié $v$, ou bien traverse la coupe du milieu — auquel cas c'est un carré centré sur $u$ ou sur $v$ dans $uv$.

Le test symétrique utilise la condition corrigée de la remarque de Q30 : il existe $j \in \{1, \dots, |v|-1\}$ tel que $\mathrm{lcs}(v[0,j-1], u) + \mathrm{lcp}(v, v[j,|v|-1]) \geq j$. On lit $\mathrm{lcp}(v, v[j,|v|-1]) = \mathrm{pref}_v[j]$ (algorithme 2) et, comme en Q33, $\mathrm{lcs}(v[0,j-1], u) = \mathrm{pref}_{\mathrm{rev}(v),\mathrm{rev}(u)}[\,|v|-j\,]$ :

```ocaml
let carre_centre_sur_v u v =
  let n = longueur v in
  let pv = algorithme2 v in                       (* pv.(j) = lcp(v[j..], v) *)
  let p = tabpref (renverse v) (renverse u) in    (* p.(n - j) = lcs(v[0..j-1], u) *)
  let rec test j =
    if j >= n then false
    else p.(n - j) + pv.(j) >= j || test (j + 1)
  in
  test 1

let rec main_lorentz w =
  let n = longueur w in
  if n < 2 then false
  else
    let m = n / 2 in
    let u = sous_liste w 0 m in
    let v = sous_liste w m (n - m) in
    main_lorentz u
    || main_lorentz v
    || carre_centre_sur_u u v        (* Q34 *)
    || carre_centre_sur_v u v        (* condition corrigée, remarque de Q30 *)
```

### Q37
#### Solution
Soit $T(n)$ le nombre de comparaisons pour un mot de longueur $n$. La découpe en deux moitiés et les tests de carrés centrés (tables `pref`/`suff` en $O(n)$ au total d'après Q35, et de même pour le test sur $v$ : `algorithme2 v` et `tabpref` en $O(|v|)$) donnent la récurrence :

$$T(n) = 2\,T(n/2) + O(n)$$

(par cas $n < 2$, $T(n) = O(1)$). Par le théorème maître (ou arbre de récursion : $\log_2 n$ niveaux, coût $O(n)$ par niveau) :

$$\boxed{T(n) = O(n \log n) \text{ comparaisons de caractères}}$$

## Bilan

- **Partie I** : une inversion est un couple $(i,j)$, $i<j$, $\sigma_i > \sigma_j$ ; un échange adjacent du tri à bulles en supprime exactement une (Q3), d'où le comptage par `nombre_inversions` (Q4). La table d'inversions $\mathrm{Tab}_\sigma$ compte, pour chaque $i$, les $\sigma_j < \sigma_i$ avec $j > i$ ; elle appartient à $E_n$ (Q6), détermine $\sigma_0$ (Q7), et $\mathrm{Tab} : S_n \to E_n$ est bijective (Q8) car $|E_n| = n! = |S_n|$ et Tab est injective (reconstruction : $\sigma_i$ = valeur d'indice $\alpha_i$ parmi les valeurs restantes, Q9–Q10).
- **Partie II** : $\sqrt{L} = \bigcup_{q \in Q} (L_{q_0,\{q\}} \cap L_{q,F})$ (Q16), donc les rationnels sont stables par racine carrée (Q17, théorème 1 + définition 5) ; $(\sqrt{L} \odot \sqrt{L}) \subset L$ (Q18). Exemples : $\sqrt{a^*b^*} = \sqrt{b^*a^*b^*} = a^* \cup b^*$ (Q11–Q12). $L_{q',F'}$ se lit sur le même graphe que $A$ (Q13) : $L_{3,\{1\}}$ est l'ensemble des mots à nombre impair de $b$. Automate de Glushkov : linéarisé $L'$, $\mathrm{Init}$, $\mathrm{Der}$, $\mathrm{Trans}$ (15 facteurs de longueur 2), un état par lettre (Q14) ; $G$ n'est pas déterministe ($b$ mène de $a_1$ à $b_1$ et à $b_3$) et sa déterminisation a 6 états accessibles, plus un puits (Q15).
- **Partie III** : algorithme naïf en $O(n^3)$ comparaisons (Q25–Q28) ; algorithme de Main-Lorentz en $O(n \log n)$ (Q36–Q37) : diviser pour régner + détection des carrés centrés sur la coupe grâce aux tables $\mathrm{pref}_{u,v}$ et $\mathrm{suff}_u$ (Q30–Q35, algorithme 2 en $O(|u|)$).
- **Programmation** : Python pour la partie I (tri à bulles modifié, conversions permutation/table), OCaml récursif pour la partie III (`longueur`, `sous_liste`, `estCarre`, `contientRepetitionAux`, `contientRepetition`, `main_lorentz`).
- **Erreur d'énoncé** : la condition de carré centré sur $v$ admise après Q30 doit se lire $\geq j$, et non $\geq |v| - j$ (contre-exemple $u = a$, $v = babca$, remarque de Q30) ; Q36 utilise la condition corrigée.
