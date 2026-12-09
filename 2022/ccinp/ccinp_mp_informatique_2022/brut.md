# CCINP MP — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2022 (épreuve mutualisée avec E3A-Polytech, MP7IN ; durée 4 h ; calculatrices interdites). Le sujet comporte **trois parties indépendantes et 41 questions** :

- **Partie I — Automates (Q1 à Q6)** : automates finis non déterministes « augmentés » d'un sous-ensemble d'états O ; calculs « réussis au seuil s » (toute fenêtre de s+1 états consécutifs rencontre O) ; langages $L_s(AO)$ ; construction d'un automate fini à $(s+1)p$ états reconnaissant $L_s(AO)$.
- **Partie II — Autour des tas (Q7 à Q19, Python — Informatique Pour Tous)** : arbres enracinés codés par `(racine, liste des fils)`, arbres binomiaux, tas binomiaux, insertion d'un élément (algorithme 1), signatures, complexités.
- **Partie III — Autour de l'énumération des fractions positives (Q20 à Q41, OCaml, fonctionnel uniquement)** : arbre de Calkin-Wilf, parcours en largeur, suite diatomique de Stern, position d'une fraction dans l'énumération et formule du successeur $f(x) = \frac{1}{1 + 2\lfloor x\rfloor - x}$.

**Automate de la figure 1** (utilisé en Q1–Q3) : $Q = \{q_0, q_1, q_2\}$, $\Sigma = \{a, b\}$, $I = \{q_0\}$, $F = \{q_2\}$. D'après la figure (extraction texte) : boucle `a` sur chacun des trois états, transition `b` de $q_0$ vers $q_1$ et de $q_1$ vers $q_2$ :

| état | $a$ | $b$ |
|---|---|---|
| $q_0$ | $\{q_0\}$ | $\{q_1\}$ |
| $q_1$ | $\{q_1\}$ | $\{q_2\}$ |
| $q_2$ | $\{q_2\}$ | $\emptyset$ |

Le langage reconnu est $L(A) = a^*\,b\,a^*\,b\,a^*$.

**Notations** : $\llbracket 0, n \rrbracket = \{0, \dots, n\}$ ; $\lfloor x \rfloor$ partie entière inférieure ; $n \wedge d = \mathrm{pgcd}(n, d)$.

## Partie I — Automates

### Q1
#### Solution
Un calcul réussi au seuil 2 pour $O = \{q_0\}$ doit rencontrer $q_0$ dans toute fenêtre de 3 états consécutifs ; comme on ne revient jamais en $q_0$ après l'avoir quitté, le calcul doit s'achever au premier $q_2$ atteint :

$$\boxed{L_2(A_{\{q_0\}}) = \{a^i\,b^2 : i \in \mathbb{N}\} = a^*\,b\,b}$$

### Q2
#### Solution
Soit $a^i\,b\,a^j\,b\,a^k$ un mot de $L(A)$ (calcul $q_0^{i+1}\,q_1^{j+1}\,q_2^{k+1}$, de longueur $n = i+j+k+2$). Avec $O = \{q_1\}$ au seuil 2, les indices $q_1$ sont $i+1, \dots, i+j+1$. La fenêtre $\{q_0, q_1, q_2\}$ (indices $0$ à $2$) doit contenir un indice de $O$ :

$$i + 1 \leq 2 \quad\text{donc}\quad i \leq 1$$

La dernière fenêtre $\{q_{n-2}, q_{n-1}, q_n\}$ doit contenir un indice de $O$, le dernier étant $i+j+1$ :

$$i + j + 1 \geq n - 2 = i + j + k \quad\text{donc}\quad k \leq 1$$

Les écarts entre indices $q_1$ successifs valent 1, compatibles avec le seuil 2. Réciproquement, si $i \leq 1$ et $k \leq 1$, toute fenêtre de 3 états contient un $q_1$. Donc :

$$\boxed{L_2(A_{\{q_1\}}) = \{a^i\,b\,a^j\,b\,a^k : i \in \{0,1\},\ j \geq 0,\ k \in \{0,1\}\} = (\varepsilon \cup \{a\})\,b\,a^*\,b\,(\varepsilon \cup \{a\})}$$

### Q3
#### Solution
Pour $O = \emptyset$, la condition iii) ne peut être satisfaite par aucune fenêtre ; un calcul est donc réussi ssi il n'existe aucune fenêtre, c'est-à-dire $n \leq s - 1$, avec $q_0 \in I$ (automatique) et $q_n \in F = \{q_2\}$. Les mots de longueur $n$ menant de $q_0$ à $q_2$ sont exactement ceux qui comportent deux $b$ (les $a$ ailleurs), soit $\binom{n}{2}$ mots (valable pour $n \geq 2$). Ainsi :

$$|L_s(A_\emptyset)| = \sum_{n=2}^{s-1} \binom{n}{2} = \binom{s}{3}$$

(par formule du bâton de hockey ; la somme est nulle si $s \leq 2$). Donc :

$$\boxed{|L_s(A_\emptyset)| = \binom{s}{3} = \frac{s(s-1)(s-2)}{6}}$$

### Q4
#### Solution
Un calcul réussi au seuil $s$ ne passant par aucun état de $O$ n'admet aucune fenêtre de $s+1$ états (qui serait dépourvue de $O$), donc sa longueur vérifie $n \leq s-1$. Ce sont des mots de longueur au plus $s-1$ sur $\Sigma = \{a,b\}$, soit au plus :

$$\boxed{\sum_{n=0}^{s-1} 2^n = 2^s - 1 < 2^s \ \text{calculs}}$$

### Q5
#### Solution
i) La fenêtre $\{q_0, \dots, q_s\}$ doit rencontrer $O$, donc le premier indice de $O$ vérifie :

$$\boxed{i_0 \leq s}$$

ii) La fenêtre $\{q_{l-s}, \dots, q_l\}$ (qui existe dès que $l \geq s$) doit rencontrer $O$, donc le dernier indice de $O$ vérifie :

$$\boxed{l - s \leq i_k \leq l}$$

iii) Pour $j \in \llbracket 0, k-1 \rrbracket$, la fenêtre $\{q_{i_j+1}, \dots, q_{i_j+1+s}\}$ ne contient pas $q_{i_j}$ et doit rencontrer $O$ ; le prochain indice de $O$ est $i_{j+1}$, d'où :

$$\boxed{i_{j+1} - i_j \leq s + 1}$$

### Q6
#### Solution
Soit $p = |Q|$. On construit l'automate fini $A_s = (Q_s, \Sigma, I_s, \delta_s, F_s)$ avec :

- $Q_s = Q \times \llbracket 0, s \rrbracket$, de cardinal $(s+1)p$ ;
- $I_s = \{(q, 0) : q \in I \cap O\} \cup \{(q, 1) : q \in I \setminus O\}$ (le second ensemble est vide si $s = 0$) ;
- pour $(q, j) \in Q_s$ et $a \in \Sigma$ :

$$\delta_s((q,j), a) = \{(q', 0) : q' \in \delta(q,a) \cap O\} \cup \{(q', j+1) : q' \in \delta(q,a) \setminus O,\ j < s\}$$

- $F_s = F \times \llbracket 0, s \rrbracket$.

**Justification.** La seconde composante $j$ est la longueur du plus long suffixe du calcul courant formé d'états hors de $O$ (0 si l'état courant est dans $O$), tronquée à $s$. Par récurrence sur la longueur du préfixe lu, après un calcul menant à $q$, $A_s$ est dans un état $(q, j)$ avec $j$ égal à cette longueur de suffixe (si $\leq s$). Une transition n'est définie que si ce suffixe reste de longueur $\leq s$, c'est-à-dire exactement tant qu'aucune fenêtre de $s+1$ états consécutifs ne évite $O$ (condition iii) — toute fenêtre de $s+1$ états sans $O$ apparaît précisément comme un suffixe de $s+1$ états hors de $O$. Un calcul $q_0 \cdots q_n$ est accepté ssi $q_0 \in I$, $q_n \in F$ et toute fenêtre de $s+1$ états rencontre $O$ (si $n < s$, il n'y a pas de fenêtre et le calcul est accepté dès que $q_n \in F$, ce que permet $j \leq n+1 \leq s$). Donc :

$$\boxed{L(A_s) = L_s(AO)}$$

## Partie II — Autour des tas

Un arbre enraciné non vide est codé par le couple `(r, [t0, ..., tn-1])` (racine, liste des fils) ; l'arbre vide est `None`.

### Q7
#### Solution

```python
def Vide(a):
    return a is None

def Racine(a):
    return a[0]

def Fils(a):
    return a[1]
```

### Q8
#### Solution
D'après la définition 6, $a_k = (r, [t_0, \dots, t_{n-1}])$ exige : $t_{n-1}$ arbre binomial d'ordre $k-1$, $(r, [t_0, \dots, t_{n-2}])$ arbre binomial d'ordre $k-1$, et $\mathrm{Racine}(t_{n-1}) \geq r$. On choisit donc pour racine le minimum des deux racines et l'on adjoints l'autre arbre comme dernier fils :

```python
def ArbreBinomial(a1, a2):
    if Racine(a1) <= Racine(a2):
        return (Racine(a1), Fils(a1) + [a2])
    else:
        return (Racine(a2), Fils(a2) + [a1])
```

Les trois conditions de la définition 6 sont alors satisfaites (les deux arbres donnés sont d'ordre $k-1$).

### Q9
#### Solution
Montrons par récurrence sur $k$ que la racine d'un arbre binomial d'ordre $k$ a exactement $k$ fils. Pour $k = 0$, $a_0 = (r, [])$ a 0 fils. Soit $a_k = (r, [t_0, \dots, t_{n-1}])$ un arbre binomial d'ordre $k \geq 1$ : par définition, $(r, [t_0, \dots, t_{n-2}])$ est un arbre binomial d'ordre $k-1$, donc par hypothèse de récurrence il a $k-1$ fils, c'est-à-dire $n - 1 = k - 1$, d'où $n = k$. La racine de $a_k$ a donc exactement $k$ fils.

### Q10
#### Solution
D'après Q9, l'ordre $k$ de $a$ est le nombre de fils de sa racine :

```python
def Ordre(a):
    return len(Fils(a))
```

### Q11
#### Solution
Montrons par récurrence sur $k$ que $|a| = 2^k$ pour un arbre binomial $a$ d'ordre $k$. Pour $k = 0$ : $|a_0| = 1 = 2^0$. Soit $a_k = (r, [t_0, \dots, t_{k-1}])$ d'ordre $k \geq 1$ : $(r, [t_0, \dots, t_{k-2}])$ est d'ordre $k-1$ et $t_{k-1}$ est d'ordre $k-1$. Les nœuds de $a_k$ sont la racine $r$, les nœuds des $k-1$ premiers fils (qui, avec $r$, forment un arbre d'ordre $k-1$, soit $2^{k-1} - 1$ nœuds hors la racine) et les nœuds de $t_{k-1}$ ($2^{k-1}$ nœuds par hypothèse de récurrence). Au total :

$$|a_k| = 1 + (2^{k-1} - 1) + 2^{k-1} = 2^k$$

### Q12
#### Solution

```python
def EstUnArbreBinomial(a):
    if Vide(a):
        return False
    fils = Fils(a)
    n = len(fils)
    if n == 0:
        return True
    dernier = fils[-1]
    if Vide(dernier) or Racine(dernier) < Racine(a):
        return False
    if not EstUnArbreBinomial(dernier) or Ordre(dernier) != n - 1:
        return False
    return EstUnArbreBinomial((Racine(a), fils[:-1]))
```

Chaque appel récursif contrôle un fils comme « dernier fils » à un niveau de profondeur, et le test `Ordre(dernier) = n-1` garantit que les deux morceaux sont bien d'ordre $k-1$ lorsque $a$ a $k$ fils.

### Q13
#### Solution
Un tas $T = \{a_0, \dots, a_k\}$ est codé par une **liste Python de longueur $k+1$** : `T[i]` vaut `None` (arbre vide) ou un arbre binomial d'ordre $i$ ; en particulier `T[k]` est non vide.

### Q14
#### Solution
D'après Q11, chaque $a_i$ non vide contribue $2^i$ nœuds, donc avec la signature $(s_0, \dots, s_k)$ :

$$|T| = \sum_{i=0}^{k} s_i\,2^i$$

Comme $s_k = 1$ (le dernier arbre est non vide) et $s_i \leq 1$ :

$$2^k \leq |T| \leq \sum_{i=0}^{k} 2^i = 2^{k+1} - 1 < 2^{k+1}$$

Donc $2^k \leq |T| < 2^{k+1}$, ce qui donne :

$$\boxed{k = \lfloor \log_2 |T| \rfloor}$$

### Q15
#### Solution
Dans un arbre binomial construit par `ArbreBinomial`, la racine est le minimum de l'arbre (récurrence immédiate : la racine est le minimum des deux racines des sous-arbres, qui sont leurs minima). Le minimum du tas est donc le minimum des racines des arbres non vides :

```python
def MinimumTas(T):
    m = None
    for a in T:
        if not Vide(a):
            r = Racine(a)
            if m is None or r < m:
                m = r
    return m
```

**Complexité** : il y a au plus $k+1$ arbres non vides et $k = \lfloor \log_2 |T| \rfloor$ (Q14), donc la boucle est en $O(k+1) = O(\log_2 |T|)$.

### Q16
#### Solution

```python
def Insertion(p, T):
    k = len(T) - 1
    a = (p, [])                          # arbre binomial d'ordre 0 contenant p
    i = 0
    while i < k + 1 and not Vide(a):
        if Vide(T[i]):
            T[i] = a
            a = None
        else:
            a = ArbreBinomial(a, T[i])   # étape (***), supposée en temps constant
            T[i] = None
        i = i + 1
    if not Vide(a):
        T.append(a)
    return T
```

### Q17
#### Solution
À chaque itération, ou bien `a` est placé dans une case (et la boucle s'arrête), ou bien `a` fusionne avec `T[i]` et la case `T[i]` est vidée : la boucle s'exécute donc au plus $k+1$ fois. Chaque itération est en temps constant (l'étape (***) est supposée en $O(1)$, les affectations aussi), et le `append` final est en $O(1)$ amorti. Avec $k = \lfloor \log_2 |T| \rfloor$ (Q14) :

$$\boxed{\text{complexité de Insertion} = O(k+1) = O(\log_2 |T|)}$$

### Q18
#### Solution
L'insertion ajoute 1 à la « valeur binaire » $\sum_i s_i 2^i = |T|$ du tas : si $j$ est le plus petit indice tel que $s_j = 0$ (avec $j = k+1$ si tous les $s_i$ valent 1), la signature du tas résultant est :

$$s'_i = 0 \text{ pour } i < j, \qquad s'_j = 1, \qquad s'_i = s_i \text{ pour } i > j$$

c'est-à-dire l'écriture binaire de $|T| + 1$ (bit de rang $i$ = $s'_i$), éventuellement sur $k+2$ bits (propagation de la retenue sur les 1 de poids faibles).

### Q19
#### Solution
**Invariant de boucle** (au début de chaque itération d'indice $i$) : `a` est `None` ou un arbre binomial d'ordre $i$ ; les valeurs contenues dans `a` et dans `T[0..i-1]` sont exactement les valeurs initiales de `T[0..i-1]` plus la valeur $p$ ; chaque case `T[j]` contient `None` ou un arbre binomial d'ordre $j$ ; les cases `T[i..k]` n'ont pas été modifiées. En sortie de boucle ($i = k+1$ ou `a` vide), `T` est donc un tas binomial contenant les valeurs initiales plus $p$, ce qui prouve la correction.

## Partie III — Autour de l'énumération des fractions positives

### Q20
#### Solution
Arbre de Calkin-Wilf jusqu'à la profondeur 3 (racine au niveau 0 ; fils gauche $n/(n+d)$, fils droit $(n+d)/d$) :

```
niveau 0 :                     1/1
niveau 1 :            1/2               2/1
niveau 2 :       1/3     3/2       2/3       3/1
niveau 3 :    1/4  4/3  3/5  5/2  2/5  5/3  3/4  4/1
```

### Q21
#### Solution

```ocaml
type arbre = Vide | Noeud of fraction * arbre * arbre
```

### Q22
#### Solution
Montrons par récurrence sur le niveau $k$ que tout nœud $n/d$ du niveau $k$ vérifie $n \wedge d = 1$. Au niveau 0, la racine est $1/1$ et $1 \wedge 1 = 1$. Soit $n/d$ un nœud du niveau $k$ avec $n \wedge d = 1$ ; ses fils du niveau $k+1$ sont $n/(n+d)$ et $(n+d)/d$, et :

$$n \wedge (n+d) = n \wedge d = 1 \qquad (n+d) \wedge d = n \wedge d = 1$$

Donc tous les nœuds de l'arbre sont irréductibles.

### Q23
#### Solution

```ocaml
let rec pgcd (a, b) =
  if b = 0 then a
  else pgcd (b, a mod b)
```

### Q24
#### Solution

```ocaml
let fraction n d =
  if n <= 0 || d <= 0 then
    failwith "fraction : n et d doivent etre strictement positifs"
  else
    let g = pgcd (n, d) in
    { n = n / g; d = d / g }
```

### Q25
#### Solution
Si $k/l$ et $n/d$ ont le même fils gauche : $\frac{k}{k+l} = \frac{n}{n+d}$, donc $k(n+d) = n(k+l)$, soit $kn + kd = nk + nl$, d'où $kd = nl$, c'est-à-dire $\frac{k}{l} = \frac{n}{d}$. Les deux fractions étant irréductibles (Q22), on en déduit $k = n$ et $l = d$. Si elles ont le même fils droit : $\frac{k+l}{l} = \frac{n+d}{d}$ donne $d(k+l) = l(n+d)$, soit $dk + dl = ln + ld$, d'où à nouveau $dk = nl$ et la même conclusion.

### Q26
#### Solution
Par récurrence sur $k$ : après $j$ fils gauches successifs de $N = n/d$, le nœud vaut $n/(d + jn)$ (un fils gauche de $n/d$ est $n/(n+d)$, et l'hérédité est immédiate). Pour $j = k$ :

$$\boxed{\text{suite de } k \text{ fils gauches de } N : \quad \frac{N}{1 + kN} = \frac{n}{d + kn}}$$

Par convention du sujet, sans démonstration : la suite de $k$ fils droits de $N$ vaut $N + k = \frac{n + kd}{d}$.

### Q27
#### Solution
Parcours en largeur de gauche à droite de l'arbre (Q20), avec $v_0 = 0$ :

$$\boxed{v_0 = 0,\ v_1 = \tfrac{1}{1},\ v_2 = \tfrac{1}{2},\ v_3 = \tfrac{2}{1},\ v_4 = \tfrac{1}{3},\ v_5 = \tfrac{3}{2},\ v_6 = \tfrac{2}{3},\ v_7 = \tfrac{3}{1}}$$

($v_8 = 1/4$.)

### Q28
#### Solution
Montrons par récurrence sur $n + d$ que toute fraction irréductible $n/d \in \mathbb{Q}_+^*$ apparaît dans l'arbre. Si $n + d = 2$, c'est $1/1$, racine de l'arbre. Soit $n/d$ irréductible avec $n + d > 2$. Si $n < d$ : la fraction $n/(d-n)$ est irréductible ($n \wedge (d-n) = n \wedge d = 1$) et $n + (d-n) = d < n + d$, donc elle est dans l'arbre par hypothèse de récurrence ; or son fils gauche est $\frac{n}{n + (d-n)} = \frac{n}{d}$. Si $n > d$ : la fraction $(n-d)/d$ est irréductible et $(n-d) + d = n < n + d$, donc elle est dans l'arbre ; son fils droit est $\frac{(n-d)+d}{d} = \frac{n}{d}$. Dans les deux cas $n/d$ est un fils d'un nœud de l'arbre.

### Q29
#### Solution
Un fils gauche $n/(n+d)$ est toujours $< 1$ et un fils droit $(n+d)/d$ toujours $> 1$ ; la valeur 1 n'est atteinte que par la racine. Soient deux nœuds distincts $u \neq v$ de valeurs égales, choisis de profondeur minimale. Ils ne sont pas tous deux à la racine. S'ils sont tous deux fils gauches (ou tous deux fils droits) de leurs parents, ces parents ont le même fils gauche (ou droit), donc sont égaux par Q25, d'où $u = v$, contradiction. Sinon l'un est fils gauche ($< 1$) et l'autre fils droit ($> 1$), et leurs valeurs ne peuvent être égales. Donc aucune fraction n'apparaît deux fois.

### Q30
#### Solution
D'après Q28, tout élément de $\mathbb{Q}_+$ apparaît parmi les nœuds de l'arbre, c'est-à-dire parmi les $v_i$ ($i \geq 1$) ; d'après Q29, deux nœuds distincts ont des valeurs distinctes, donc les $v_i$ ($i \geq 1$) sont deux à deux distincts. L'application $i \mapsto v_i$ est donc une bijection de $\mathbb{N}^*$ sur $\mathbb{Q}_+$ ; avec la convention $v_0 = 0$, la suite $(v_i)_{i \in \mathbb{N}}$ énumère $\mathbb{Q}_+$ (bijection annoncée de $\mathbb{N}$ sur $\mathbb{Q}_+$, au terme initial $v_0 = 0$ près). $\mathbb{Q}_+$ est dénombrable.

### Q31
#### Solution
Montrons par récurrence sur le niveau $k$ que les nœuds de profondeur $k$, de gauche à droite, sont exactement $v_{2^k}, \dots, v_{2^{k+1}-1}$. C'est vrai pour $k = 0$ ($v_1 = 1/1$). Si c'est vrai au niveau $k$, le parcours en largeur place au niveau $k+1$ les fils des nœuds du niveau $k$ dans l'ordre : le $j$-ième nœud du niveau $k$ est $v_{2^k + j}$ ($0 \leq j < 2^k$) et ses fils sont les nœuds d'indices $2j$ et $2j+1$ du niveau $k+1$, soit $v_{2^{k+1} + 2j} = v_{2(2^k+j)}$ et $v_{2(2^k+j)+1}$. Ainsi, pour tout $i \geq 1$ :

$$\boxed{\text{fils gauche de } v_i = v_{2i} \qquad \text{fils droit de } v_i = v_{2i+1}}$$

### Q32
#### Solution
$s_0 = 0$, $s_1 = 1$, $s_{2i} = s_i$, $s_{2i+1} = s_i + s_{i+1}$ donnent :

$$\boxed{s_0, s_1, \dots, s_9 = 0,\ 1,\ 1,\ 2,\ 1,\ 3,\ 2,\ 3,\ 1,\ 4}$$

### Q33
#### Solution

```ocaml
let rec stern i =
  if i = 0 then 0
  else if i = 1 then 1
  else if i mod 2 = 0 then stern (i / 2)
  else stern (i / 2) + stern (i / 2 + 1)
```

### Q34
#### Solution
Montrons par récurrence forte sur $m$ que $v_m = s_m / s_{m+1}$. Pour $m = 0$ : $v_0 = 0 = s_0/s_1$. Pour $m = 1$ : $v_1 = 1 = s_1/s_2$. Soit $m \geq 2$ ; on écrit $m = 2i$ ou $m = 2i+1$ avec $i \geq 1$ et $i < m$. D'après Q31 et l'hypothèse de récurrence $v_i = s_i/s_{i+1}$ :

$$v_{2i} = \frac{v_i}{1 + v_i} = \frac{s_i/s_{i+1}}{1 + s_i/s_{i+1}} = \frac{s_i}{s_i + s_{i+1}} = \frac{s_{2i}}{s_{2i+1}}$$

$$v_{2i+1} = 1 + v_i = \frac{s_i + s_{i+1}}{s_{i+1}} = \frac{s_{2i+1}}{s_{2i+2}}$$

Donc :

$$\boxed{\forall i \in \mathbb{N},\quad v_i = \frac{s_i}{s_{i+1}}}$$

### Q35
#### Solution
Premier cas : $v_i$ et $v_{i+1}$ sont les deux fils d'un même nœud $N = n/d$, $v_i$ étant le fils gauche (ordre du parcours en largeur). Alors $v_i = \frac{n}{n+d} < 1$, donc $\lfloor v_i \rfloor = 0$, et :

$$f(v_i) = \frac{1}{1 + 2\lfloor v_i\rfloor - v_i} = \frac{1}{1 - \frac{n}{n+d}} = \frac{n+d}{d}$$

qui est exactement le fils droit de $N$, c'est-à-dire $v_{i+1}$ :

$$\boxed{v_{i+1} = f(v_i)}$$

### Q36
#### Solution
Deuxième cas : $v_i$ est le nœud le plus à droite de la profondeur $k$. D'après Q26, c'est la suite de $k$ fils droits de la racine $1/1$, donc $v_i = 1 + k$, un entier, d'où $\lfloor v_i \rfloor = k+1$. Le successeur $v_{i+1}$ est le nœud le plus à gauche de la profondeur $k+1$, soit la suite de $k+1$ fils gauches de la racine, d'où (Q26) $v_{i+1} = \frac{1}{1 + (k+1)}$. Alors :

$$f(v_i) = \frac{1}{1 + 2(k+1) - (k+1)} = \frac{1}{k+2} = \frac{1}{1 + (k+1)} = v_{i+1}$$

$$\boxed{v_{i+1} = f(v_i)}$$

### Q37
#### Solution
À chaque nœud $n/d$ (non racine) : si $n < d$, c'est un fils gauche et son parent est $n/(d-n)$ ; si $n > d$, c'est un fils droit et son parent est $(n-d)/d$. On remonte ainsi jusqu'à la racine, puis on renverse :

```ocaml
let rec chemin_aux f =
  if f.n = 1 && f.d = 1 then []
  else if f.n < f.d then G :: chemin_aux { n = f.n; d = f.d - f.n }
  else D :: chemin_aux { n = f.n - f.d; d = f.d }

let chemin f = rev (chemin_aux f)
```

### Q38
#### Solution
On part de la racine $1/1$ et on applique les déplacements : `G` transforme $n/d$ en $n/(n+d)$, `D` en $(n+d)/d$ :

```ocaml
let rec noeud_aux f dirs =
  match dirs with
  | [] -> f
  | G :: q -> noeud_aux { n = f.n; d = f.n + f.d } q
  | D :: q -> noeud_aux { n = f.n + f.d; d = f.d } q

let noeud dirs = noeud_aux { n = 1; d = 1 } dirs
```

(Vérification : `noeud [D;D;G;D]` vaut $7/4$.)

### Q39
#### Solution
Les ancêtres communs à deux nœuds sont les nœuds dont le chemin est un préfixe commun des deux chemins ; le premier ancêtre commun (profondeur maximale) correspond au plus long préfixe commun :

```ocaml
let rec prefixe_commun c1 c2 =
  match c1, c2 with
  | x :: q1, y :: q2 when x = y -> x :: prefixe_commun q1 q2
  | _ -> []

let ancetre f1 f2 = noeud (prefixe_commun (chemin f1) (chemin f2))
```

### Q40
#### Solution
Soient $v_i$ et $v_{i+1}$ à la profondeur $k$, de premier ancêtre commun $v_p$ à $k'$ niveaux au-dessus. Comme ils sont consécutifs dans le parcours en largeur et ne sont pas frères, $v_i$ est le nœud le plus à droite de la profondeur $k$ dans le sous-arbre gauche de $v_p$, et $v_{i+1}$ le nœud le plus à gauche de la profondeur $k$ dans le sous-arbre droit de $v_p$. Le chemin le plus à droite ne contient que des `D`, le plus à gauche que des `G` ; d'où :

$$\boxed{\text{chemin de } v_p \text{ à } v_i = [G; \underbrace{D; \dots; D}_{k'-1}] \qquad \text{chemin de } v_p \text{ à } v_{i+1} = [D; \underbrace{G; \dots; G}_{k'-1}]}$$

### Q41
#### Solution
Soit $v_p = n/d$ et $a = n+d$. D'après Q40, $v_i$ s'obtient depuis $v_p$ par `G` puis $k'-1$ fois `D` : le `G` donne $n/a$, et chaque `D` ajoute 1, donc :

$$v_i = \frac{n}{a} + (k'-1)$$

Comme $0 < n/a < 1$, on a $\lfloor v_i \rfloor = k'-1$, d'où :

$$f(v_i) = \frac{1}{1 + 2(k'-1) - v_i} = \frac{1}{k' - n/a} = \frac{a}{k'a - n}$$

D'un autre côté, $v_{i+1}$ s'obtient depuis $v_p$ par `D` puis $k'-1$ fois `G` : le `D` donne $a/d$, puis $k'-1$ fils gauches successifs (Q26) donnent :

$$v_{i+1} = \frac{a/d}{1 + (k'-1)\,a/d} = \frac{a}{d + (k'-1)a}$$

Or $k'a - n = k'(n+d) - n = (k'-1)n + k'd$ et $d + (k'-1)a = d + (k'-1)(n+d) = (k'-1)n + k'd$, donc les deux dénominateurs sont égaux :

$$\boxed{v_{i+1} = f(v_i)}$$

## Bilan

- **Partie I (automates augmentés)** : un calcul réussi au seuil $s$ est un calcul de $I$ vers $F$ dont toute fenêtre de $s+1$ états rencontre $O$ ; s'il évite $O$, il a au plus $s-1$ transitions (Q4) ; sinon, premier indice de $O$ $\leq s$, dernier $\geq n-s$, écarts $\leq s+1$ (Q5). Sur l'exemple : $L_2(A_{\{q_0\}}) = a^*bb$, $L_2(A_{\{q_1\}}) = (\varepsilon+a)\,b\,a^*\,b\,(\varepsilon+a)$, $|L_s(A_\emptyset)| = \binom{s}{3}$. Construction systématique : automate à $(s+1)p$ états $Q \times \llbracket 0,s\rrbracket$ où la seconde composante compte le suffixe d'états hors de $O$ (Q6).
- **Partie II (tas binomiaux, Python)** : codage `(r, fils)` / `None` ; `ArbreBinomial(a1,a2)` attache l'arbre de plus grande racine en dernier fils ; ordre = nombre de fils (Q9), taille $2^k$ (Q11) ; tas = liste indicée par l'ordre, $|T| = \sum s_i 2^i$, $k = \lfloor\log_2|T|\rfloor$ (Q14) ; minimum en $O(\log|T|)$ (Q15) ; insertion en $O(\log|T|)$ par propagation de retenue sur la signature (Q16–Q18), invariant de boucle : `a` d'ordre $i$ contient $p$ plus les valeurs des cases déjà vidées (Q19).
- **Partie III (Calkin-Wilf, OCaml fonctionnel)** : arbre binaire infini, fils $n/(n+d)$ et $(n+d)/d$ ; irréductibilité (Q22), unicité (Q25, Q29), surjectivité (Q28) → bijection $i \mapsto v_i$ (Q30) ; numérotation du parcours en largeur : fils de $v_i$ = $v_{2i}, v_{2i+1}$ (Q31) ; $v_i = s_i/s_{i+1}$ avec la suite de Stern (Q32–Q34) ; successeur toujours donné par $f(x) = \frac{1}{1+2\lfloor x\rfloor - x}$ dans les trois cas (Q35, Q36, Q41), via les chemins `[G;D;…;D]` et `[D;G;…;G]` depuis le premier ancêtre commun (Q37–Q40).
- **Limites de la source** : la figure 1 de la Partie I est partiellement illisible dans l'extraction texte ; la table de transitions retenue (boucles `a` sur les trois états, `b` : $q_0 \to q_1 \to q_2$) est la lecture cohérente avec les énoncés de Q1–Q3 et leurs réponses fermées ; la limite est signalée dans la revue. Les figures 2 et 3 sont décrites en texte.
