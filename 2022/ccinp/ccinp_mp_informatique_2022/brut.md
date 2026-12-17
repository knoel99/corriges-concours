# CCINP MP — Informatique 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6be05f90fb0979057aaed98c19456395434be370#diff-82720e414f267aa671d5a3bf0cb7441dc92eb6e68dea2260be5f52ec9e700d73) |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2022 (épreuve mutualisée avec E3A-Polytech, MP7IN ; durée 4 h ; calculatrices interdites). Le sujet comporte **trois parties indépendantes et 41 questions** :

- **Partie I — Automates (Q1 à Q6)** : automates finis non déterministes « augmentés » d'un sous-ensemble d'états O ; calculs « réussis au seuil s » (toute fenêtre de s+1 états consécutifs rencontre O) ; langages $L_s(A_O)$ ; construction d'un automate fini à $(s+1)p$ états reconnaissant $L_s(A_O)$.
- **Partie II — Autour des tas (Q7 à Q19, Python — Informatique Pour Tous)** : arbres enracinés codés par `(racine, liste des fils)`, arbres binomiaux, tas binomiaux, insertion d'un élément (algorithme 1), signatures, complexités.
- **Partie III — Autour de l'énumération des fractions positives (Q20 à Q41, OCaml, fonctionnel uniquement)** : arbre de Calkin-Wilf, parcours en largeur, suite diatomique de Stern, position d'une fraction dans l'énumération et formule du successeur $f(x) = \frac{1}{1 + 2\lfloor x\rfloor - x}$.

**Automate de la figure 1** (utilisé en Q1–Q3) : $Q = \{q_0, q_1, q_2\}$, $\Sigma = \{a, b\}$, $I = \{q_0\}$, $F = \{q_2\}$. Les deux transitions entre états distincts portent la lettre `a`. Seuls $q_0$ et $q_2$ ont une boucle, étiquetée `b`.

$$
\begin{array}{c|cc}
\delta & a & b\\ \hline
q_0 & \{q_1\} & \{q_0\}\\
q_1 & \{q_2\} & \emptyset\\
q_2 & \emptyset & \{q_2\}
\end{array}
$$

Le langage reconnu est $L(A) = b^*\,aa\,b^*$. Dans cet automate, les mots reconnus et les calculs de $q_0$ à $q_2$ se correspondent bijectivement. On désigne donc chaque calcul par son mot en Q1–Q3.

**Notations** : $\llbracket 0, n \rrbracket = \{0, \dots, n\}$ ; $\lfloor x \rfloor$ partie entière inférieure ; $n \wedge d = \mathrm{pgcd}(n, d)$.

## Partie I — Automates

### Q1
#### Solution
$$\boxed{L_2(A_{\{q_0\}}) = \{b^i\,aa \mid i \in \mathbb{N}\}}$$

### Q2
#### Solution
Le mot $b^i\,aa\,b^j$ correspond au calcul $q_0^{i+1}\,q_1\,q_2^{j+1}$. Les deux blocs qui évitent $q_1$ ont pour longueurs $i+1$ et $j+1$.

Toute fenêtre de trois états contient donc $q_1$ si et seulement si chacun de ces blocs a au plus deux états, soit $i,j \in \{0,1\}$.

$$\boxed{L_2(A_{\{q_1\}}) = \{aa,\,baa,\,aab,\,baab\}}$$

### Q3
#### Solution
Pour $O = \emptyset$, un calcul de $q_0$ à $q_2$ est réussi si et seulement s'il ne contient aucune fenêtre de $s+1$ états. Sa longueur en transitions vérifie donc $n < s$.

Pour une longueur fixée $n \geq 2$, les mots $b^i\,aa\,b^j$ vérifient $i+j=n-2$.
Il y a $n-1$ choix pour $i$, chacun déterminant $j$.

Pour $s \geq 3$, on somme donc les entiers de $1$ à $s-2$.

$$
\boxed{|L_s(A_\emptyset)| =
\begin{cases}
0 & \text{si } s \leq 2,\\
\dfrac{(s-2)(s-1)}{2} & \text{si } s \geq 3.
\end{cases}}
$$

### Q4
#### Solution
Un calcul réussi évitant $O$ comporte au plus $s$ états, soit $\boxed{n \leq s-1}$ transitions. Il n'en existe aucun si $s=0$.

Le nombre de tels calculs, comptés comme suites d'états, est donc majoré par $\displaystyle\sum_{r=1}^{s}|Q\setminus O|^r$.

### Q5
#### Solution
Tout bloc d'états consécutifs hors de $O$ contient au plus $s$ états, y compris lorsque $l < s$.

i) Avant la première visite, le bloc a $i_0$ états, donc

$$\boxed{i_0 \leq s}$$

ii) Après la dernière visite, il reste $l-i_k$ états, donc

$$\boxed{l - s \leq i_k \leq l}$$

iii) Pour $j \in \llbracket 0,k-1\rrbracket$, il y a $i_{j+1}-i_j-1$ états entre deux visites successives, d'où

$$\boxed{i_{j+1} - i_j \leq s + 1}$$

### Q6
#### Solution
Soit $p = |Q|$. On construit l'automate fini $A_s = (Q_s, \Sigma, I_s, \delta_s, F_s)$ avec :

- $Q_s = Q \times \llbracket 0, s \rrbracket$, de cardinal $(s+1)p$ ;
- $I_s = \{(q, 0) : q \in I \cap O\} \cup \{(q, 1) : q \in I \setminus O,\ s \geq 1\}$ ;
- pour $(q, j) \in Q_s$ et $a \in \Sigma$ :

$$\delta_s((q,j), a) = \{(q', 0) : q' \in \delta(q,a) \cap O\} \cup \{(q', j+1) : q' \in \delta(q,a) \setminus O,\ j < s\}$$

- $F_s = F \times \llbracket 0, s \rrbracket$.

**Justification.** À chaque préfixe d'un calcul de $A$ partant de $I$, on associe le nombre $j$ d'états consécutifs hors de $O$ à la fin de ce préfixe.

Au départ, $j$ vaut 0 si l'état initial appartient à $O$ et 1 sinon. La définition de $I_s$ exclut la seconde possibilité lorsque $s=0$.

À chaque transition, une visite de $O$ remet le compteur à 0. Sinon, on augmente le compteur de 1, sauf s'il vaut déjà $s$, auquel cas on interdit la transition. Par récurrence, le calcul se prolonge dans $A_s$ avec ce compteur exact si et seulement si aucun de ses préfixes ne se termine par $s+1$ états hors de $O$.

Cette condition équivaut à iii), car chaque fenêtre est le suffixe d'un préfixe. La projection sur la première composante conserve les transitions et leurs étiquettes, et $F_s$ impose exactement la condition finale de $A$. On reconnaît donc les mots lus par les calculs réussis.

$$\boxed{L(A_s) = L_s(A_O)}$$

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
D'après la définition 6, $a_k = (r, [t_0, \dots, t_{n-1}])$ exige : $t_{n-1}$ arbre binomial d'ordre $k-1$, $(r, [t_0, \dots, t_{n-2}])$ arbre binomial d'ordre $k-1$, et $\mathrm{Racine}(t_{n-1}) \geq r$. On choisit donc pour racine le minimum des deux racines et l'on adjoint l'autre arbre comme dernier fils :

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
Montrons par récurrence sur $k$ que la racine d'un arbre binomial d'ordre $k$ a exactement $k$ fils. Pour $k = 0$, $a_0 = (r, [])$ a 0 fils.
Soit $a_k = (r, [t_0, \dots, t_{n-1}])$ un arbre binomial d'ordre $k \geq 1$ : par définition, $(r, [t_0, \dots, t_{n-2}])$ est un arbre binomial d'ordre $k-1$,
donc par hypothèse de récurrence il a $k-1$ fils, c'est-à-dire $n - 1 = k - 1$, d'où $n = k$. La racine de $a_k$ a donc exactement $k$ fils.

### Q10
#### Solution
D'après Q9, l'ordre $k$ de $a$ est le nombre de fils de sa racine :

```python
def Ordre(a):
    return len(Fils(a))
```

### Q11
#### Solution
Montrons par récurrence sur $k$ que $|a| = 2^k$ pour un arbre binomial $a$ d'ordre $k$. Pour $k = 0$ : $|a_0| = 1 = 2^0$.
Soit $a_k = (r, [t_0, \dots, t_{k-1}])$ d'ordre $k \geq 1$ : $(r, [t_0, \dots, t_{k-2}])$ est d'ordre $k-1$ et $t_{k-1}$ est d'ordre $k-1$.
Les nœuds de $a_k$ sont la racine $r$, les nœuds des $k-1$ premiers fils (qui, avec $r$, forment un arbre d'ordre $k-1$, soit $2^{k-1} - 1$ nœuds hors la racine)
et les nœuds de $t_{k-1}$ ($2^{k-1}$ nœuds par hypothèse de récurrence). Au total :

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

Pour un arbre à $n>0$ fils, on vérifie l'inégalité sur les racines, puis que le dernier fils est binomial d'ordre $n-1$. Le dernier appel vérifie que le reste est binomial. Son ordre est alors $n-1$ d'après Q9.

### Q13
#### Solution
Un tas $T = \{a_0, \dots, a_k\}$ est codé par une **liste Python de longueur $k+1$** : `T[i]` vaut `None` (arbre vide) ou un arbre binomial d'ordre $i$ ; en particulier `T[k]` est non vide.

### Q14
#### Solution
D'après Q11, chaque $a_i$ non vide contribue $2^i$ nœuds, donc avec la signature $(s_0, \dots, s_k)$ :

$$|T| = \sum_{i=0}^{k} s_i\,2^i$$

Comme $s_k = 1$ (le dernier arbre est non vide) et $s_i \leq 1$ :

$$
\begin{aligned}
2^k &\leq |T|\\
    &\leq \sum_{i=0}^{k} 2^i\\
    &= 2^{k+1}-1\\
    &< 2^{k+1}.
\end{aligned}
$$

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

**Complexité.** La boucle visite les $k+1$ cases, même vides, et effectue un travail constant par case. Comme $k = \lfloor \log_2 |T| \rfloor$ (Q14), son coût est en $O(\log_2 |T|)$.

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
La boucle parcourt au plus $k+1$ cases. Chaque itération coûte un temps constant sous l'hypothèse de l'énoncé sur l'étape `(***)`. L'éventuel `append` final coûte au pire $O(k+1)$ si la liste doit être recopiée.

Quand toutes les cases sont occupées, la boucle effectue exactement $k+1$ fusions. Avec $k = \lfloor \log_2 |T| \rfloor$ (Q14), on obtient dans le pire cas

$$\boxed{\Theta(k+1) = \Theta(\log_2 |T|)}$$

Avec la concaténation de listes de Q8, une fusion à l'indice $i$ copie $i+1$ références. Sans l'hypothèse de coût constant, une propagation complète coûte donc $\sum_{i=0}^{k}(i+1) = (k+1)(k+2)/2$ copies, soit un temps quadratique en $k+1$.

### Q18
#### Solution
L'insertion ajoute 1 à la « valeur binaire » $\sum_i s_i 2^i = |T|$ du tas : si $j$ est le plus petit indice tel que $s_j = 0$ (avec $j = k+1$ si tous les $s_i$ valent 1), la signature du tas résultant est :

$$
s'_i =
\begin{cases}
0 & \text{si } i < j,\\
1 & \text{si } i = j,\\
s_i & \text{si } j < i \leq k,
\end{cases}
\qquad 0 \leq i \leq \max(k,j),
$$

c'est-à-dire l'écriture binaire de $|T| + 1$ (bit de rang $i$ = $s'_i$), éventuellement sur $k+2$ bits (propagation de la retenue sur les 1 de poids faibles).

### Q19
#### Solution
**Invariant de boucle.** Avant chaque test, $0\leq i\leq k+1$ et les cases `T[i:]` sont inchangées. Deux situations sont possibles.

- Si `a` est non vide, c'est un arbre binomial d'ordre $i$ contenant $p$ et toutes les valeurs initiales de `T[:i]`, avec leurs multiplicités. Les cases de `T[:i]` sont vides.
- Si `a` est vide, la retenue a été déposée dans `T[i-1]` avec $i\geq 1$. Cette case contient un arbre d'ordre $i-1$ regroupant les mêmes valeurs, et les cases précédentes sont vides.

À la sortie de la boucle, si `a` est vide, `T` est déjà le tas attendu. Sinon $i=k+1$ et c'est `T.append(a)` qui place l'arbre d'ordre $k+1$ dans la nouvelle dernière case.

## Partie III — Autour de l'énumération des fractions positives

### Q20
#### Solution
Arbre de Calkin-Wilf jusqu'à la profondeur 3 (racine au niveau 0 ; fils gauche $n/(n+d)$, fils droit $(n+d)/d$) :

```
niveau 0 :                       1/1
                      /                       \
niveau 1 :           1/2                     2/1
                /           \           /           \
niveau 2 :     1/3         3/2         2/3         3/1
             /     \     /     \     /     \     /     \
niveau 3 :  1/4   4/3   3/5   5/2   2/5   5/3   3/4   4/1
```

### Q21
#### Solution

```ocaml
type fraction = { n : int; d : int }
type arbre = Noeud of fraction * (unit -> arbre) * (unit -> arbre)
```

Chaque fils est donné par une fonction que l'on appelle avec `()` pour obtenir le sous-arbre correspondant. Ainsi, on peut décrire l'arbre infini sans construire d'avance tous ses niveaux.

### Q22
#### Solution
Montrons par récurrence sur le niveau $k$ que tout nœud $n/d$ du niveau $k$ vérifie $n \wedge d = 1$. Au niveau 0, la racine est $1/1$ et $1 \wedge 1 = 1$.
Soit $n/d$ un nœud du niveau $k$ avec $n \wedge d = 1$ ; ses fils du niveau $k+1$ sont $n/(n+d)$ et $(n+d)/d$, et :

$$
\begin{aligned}
n \wedge (n+d) &= n \wedge d = 1,\\
(n+d) \wedge d &= n \wedge d = 1.
\end{aligned}
$$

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
let rec fraction n d =
  if n <= 0 || d <= 0 then
    failwith "fraction : n et d doivent etre strictement positifs"
  else
    let g = pgcd (n, d) in
    if g = 1 then { n = n; d = d }
    else fraction (n / g) (d / g)
```

L'unique appel récursif éventuel porte sur deux entiers strictement positifs et premiers entre eux, puisque l'on a divisé les deux arguments par leur PGCD.

### Q25
#### Solution
Si $k/l$ et $n/d$ ont le même fils gauche : $\frac{k}{k+l} = \frac{n}{n+d}$, donc $k(n+d) = n(k+l)$, soit $kn + kd = nk + nl$, d'où $kd = nl$,
c'est-à-dire $\frac{k}{l} = \frac{n}{d}$. Les deux fractions étant irréductibles (Q22), on en déduit $k = n$ et $l = d$.
Si elles ont le même fils droit : $\frac{k+l}{l} = \frac{n+d}{d}$ donne $d(k+l) = l(n+d)$, soit $dk + dl = ln + ld$, d'où à nouveau $dk = nl$ et la même conclusion.

### Q26
#### Solution
Pour $j=0$, la valeur de départ $N=n/d$ vaut bien $n/(d+0n)$. Si, après $j$ déplacements à gauche, on atteint $n/(d+jn)$, son fils gauche vaut

$$\frac{n}{n+(d+jn)}=\frac{n}{d+(j+1)n}.$$

Par récurrence, pour $j=k$, on obtient

$$\boxed{\text{suite de } k \text{ fils gauches de } N : \quad \frac{N}{1 + kN} = \frac{n}{d + kn}}$$

Par convention du sujet, sans démonstration : la suite de $k$ fils droits de $N$ vaut $N + k = \frac{n + kd}{d}$.

### Q27
#### Solution
Parcours en largeur de gauche à droite de l'arbre (Q20), avec $v_0 = 0$ :

$$\boxed{(v_0,\dots,v_7) = \left(0,\ 1,\ \tfrac{1}{2},\ 2,\ \tfrac{1}{3},\ \tfrac{3}{2},\ \tfrac{2}{3},\ 3\right)}$$

($v_8 = 1/4$.)

### Q28
#### Solution
Montrons par récurrence forte sur $n + d$ que toute fraction irréductible $n/d \in \mathbb{Q}_+^*$ apparaît dans l'arbre. Si $n + d = 2$, c'est $1/1$, racine de l'arbre.
Soit $n/d$ irréductible avec $n + d > 2$. Comme $n=d$ imposerait $n=d=1$, il reste deux cas.

Si $n < d$ : la fraction $n/(d-n)$ est irréductible ($n \wedge (d-n) = n \wedge d = 1$) et $n + (d-n) = d < n + d$, donc elle est dans l'arbre par hypothèse de récurrence ; or son fils gauche est $\frac{n}{n + (d-n)} = \frac{n}{d}$.

Si $n > d$ : la fraction $(n-d)/d$ est irréductible et $(n-d) + d = n < n + d$, donc elle est dans l'arbre ; son fils droit est $\frac{(n-d)+d}{d} = \frac{n}{d}$. Dans les deux cas $n/d$ est un fils d'un nœud de l'arbre.

### Q29
#### Solution
Un fils gauche a une valeur strictement inférieure à 1 et un fils droit une valeur strictement supérieure à 1. Seule la racine vaut 1.

Supposons qu'il existe deux nœuds distincts de même valeur et choisissons une telle paire dont la somme des profondeurs est minimale. Ces nœuds sont tous deux fils gauches ou tous deux fils droits. Leurs parents sont donc distincts, puisqu'un parent n'a qu'un fils de chaque côté.

D'après Q25, ces deux parents ont la même valeur. Or la somme de leurs profondeurs est inférieure de deux à celle de la paire choisie, ce qui contredit sa minimalité. Ainsi, aucune fraction n'apparaît deux fois.

### Q30
#### Solution
Le parcours en largeur visite chaque nœud une fois, chaque niveau étant fini. D'après Q28 et Q29, l'application $i\mapsto v_i$ est donc une bijection de $\mathbb{N}^*$ sur les rationnels strictement positifs $\mathbb{Q}_+^*$.

Aucun nœud ne vaut 0. En ajoutant $v_0=0$, on obtient bien **une bijection de $\mathbb{N}$ sur $\mathbb{Q}_+$**. Ainsi $\mathbb{Q}_+$ est dénombrable.

### Q31
#### Solution
Montrons par récurrence sur le niveau $k$ que les nœuds de profondeur $k$, de gauche à droite, sont exactement $v_{2^k}, \dots, v_{2^{k+1}-1}$. C'est vrai pour $k = 0$ ($v_1 = 1/1$).

Si c'est vrai au niveau $k$, le niveau suivant commence à l'indice $2^{k+1}$ et contient deux fois plus de nœuds, soit $2^{k+1}$ nœuds. Il s'achève donc à l'indice $2^{k+2}-1$.

Dans le parcours de gauche à droite, le nœud de rang $j$ du niveau $k$ est $v_{2^k + j}$ ($0 \leq j < 2^k$)
et ses fils sont les nœuds d'indices $2j$ et $2j+1$ du niveau $k+1$, soit $v_{2^{k+1} + 2j} = v_{2(2^k+j)}$ et $v_{2(2^k+j)+1}$. Ainsi, pour tout $i \geq 1$ :

$$
\boxed{\begin{aligned}
\text{fils gauche de } v_i &= v_{2i},\\
\text{fils droit de } v_i &= v_{2i+1}.
\end{aligned}}
$$

### Q32
#### Solution
$s_0 = 0$, $s_1 = 1$, $s_{2i} = s_i$, $s_{2i+1} = s_i + s_{i+1}$ donnent :

$$\boxed{(s_0,\dots,s_9) = (0,\ 1,\ 1,\ 2,\ 1,\ 3,\ 2,\ 3,\ 1,\ 4)}$$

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
Montrons par récurrence forte sur $m$ que $v_m = s_m / s_{m+1}$. Pour $m = 0$ : $v_0 = 0 = s_0/s_1$. Pour $m = 1$ : $v_1 = 1 = s_1/s_2$.
Soit $m \geq 2$ ; on écrit $m = 2i$ ou $m = 2i+1$ avec $i \geq 1$ et $i < m$. D'après Q31 et l'hypothèse de récurrence $v_i = s_i/s_{i+1}$ :

$$
\begin{aligned}
v_{2i} &= \frac{v_i}{1 + v_i}\\
     &= \frac{s_i/s_{i+1}}{1 + s_i/s_{i+1}}\\
     &= \frac{s_i}{s_i + s_{i+1}}\\
     &= \frac{s_{2i}}{s_{2i+1}}
\end{aligned}
$$

$$
\begin{aligned}
v_{2i+1} &= 1 + v_i\\
     &= \frac{s_i + s_{i+1}}{s_{i+1}}\\
     &= \frac{s_{2i+1}}{s_{2i+2}}
\end{aligned}
$$

Donc :

$$\boxed{\forall i \in \mathbb{N},\quad v_i = \frac{s_i}{s_{i+1}}}$$

### Q35
#### Solution
Premier cas : $v_i$ et $v_{i+1}$ sont les deux fils d'un même nœud $N = n/d$, $v_i$ étant le fils gauche (ordre du parcours en largeur). Alors $v_i = \frac{n}{n+d} < 1$, donc $\lfloor v_i \rfloor = 0$, et :

$$
\begin{aligned}
f(v_i) &= \frac{1}{1 + 2\lfloor v_i\rfloor - v_i}\\
     &= \frac{1}{1 - \frac{n}{n+d}}\\
     &= \frac{n+d}{d}
\end{aligned}
$$

qui est exactement le fils droit de $N$, c'est-à-dire $v_{i+1}$ :

$$\boxed{v_{i+1} = f(v_i)}$$

### Q36
#### Solution
Deuxième cas : $v_i$ est le nœud le plus à droite de la profondeur $k$. D'après Q26, c'est la suite de $k$ fils droits de la racine $1/1$, donc $v_i = 1 + k$, un entier, d'où $\lfloor v_i \rfloor = k+1$.
Le successeur $v_{i+1}$ est le nœud le plus à gauche de la profondeur $k+1$, soit la suite de $k+1$ fils gauches de la racine, d'où (Q26) $v_{i+1} = \frac{1}{1 + (k+1)}$. Alors :

$$
\begin{aligned}
f(v_i) &= \frac{1}{1 + 2(k+1) - (k+1)}\\
     &= \frac{1}{k+2}\\
     &= \frac{1}{1 + (k+1)}\\
     &= v_{i+1}
\end{aligned}
$$

$$\boxed{v_{i+1} = f(v_i)}$$

### Q37
#### Solution
À chaque nœud $n/d$ (non racine) : si $n < d$, c'est un fils gauche et son parent est $n/(d-n)$ ; si $n > d$, c'est un fils droit et son parent est $(n-d)/d$. On remonte ainsi jusqu'à la racine, puis on renverse :

```ocaml
type direction = G | D

let rec chemin_aux f =
  if f.n = 1 && f.d = 1 then []
  else if f.n < f.d then G :: chemin_aux (fraction f.n (f.d - f.n))
  else D :: chemin_aux (fraction (f.n - f.d) f.d)

let chemin f = rev (chemin_aux f)
```

### Q38
#### Solution
On part de la racine $1/1$ et on applique les déplacements : `G` transforme $n/d$ en $n/(n+d)$, `D` en $(n+d)/d$ :

```ocaml
let rec noeud_aux f dirs =
  match dirs with
  | [] -> f
  | G :: q -> noeud_aux (fraction f.n (f.n + f.d)) q
  | D :: q -> noeud_aux (fraction (f.n + f.d) f.d) q

let noeud dirs = noeud_aux (fraction 1 1) dirs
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
Soient $v_i$ et $v_{i+1}$ à la profondeur $k$, de premier ancêtre commun $v_p$ à $k'$ niveaux au-dessus.
Comme ils sont consécutifs dans le parcours en largeur et ne sont pas frères, $v_i$ est le nœud le plus à droite de la profondeur $k$ dans le sous-arbre gauche de $v_p$, et $v_{i+1}$ le nœud le plus à gauche de la profondeur $k$ dans le sous-arbre droit de $v_p$. Le chemin le plus à droite ne contient que des `D`, le plus à gauche que des `G` ; d'où :

$$
\boxed{\begin{aligned}
\text{chemin de } v_p \text{ à } v_i &= [G; \underbrace{D; \dots; D}_{k'-1}],\\
\text{chemin de } v_p \text{ à } v_{i+1} &= [D; \underbrace{G; \dots; G}_{k'-1}].
\end{aligned}}
$$

### Q41
#### Solution
Soit $v_p = n/d$ et $a = n+d$. D'après Q40, $v_i$ s'obtient depuis $v_p$ par `G` puis $k'-1$ fois `D` : le `G` donne $n/a$, et chaque `D` ajoute 1, donc :

$$v_i = \frac{n}{a} + (k'-1)$$

Comme $0 < n/a < 1$, on a $\lfloor v_i \rfloor = k'-1$, d'où :

$$
\begin{aligned}
f(v_i) &= \frac{1}{1 + 2(k'-1) - v_i}\\
     &= \frac{1}{k' - n/a}\\
     &= \frac{a}{k'a - n}
\end{aligned}
$$

D'un autre côté, $v_{i+1}$ s'obtient depuis $v_p$ par `D` puis $k'-1$ fois `G` : le `D` donne $a/d$, puis $k'-1$ fils gauches successifs (Q26) donnent :

$$v_{i+1} = \frac{a/d}{1 + (k'-1)\,a/d} = \frac{a}{d + (k'-1)a}$$

Or $k'a - n = k'(n+d) - n = (k'-1)n + k'd$ et $d + (k'-1)a = d + (k'-1)(n+d) = (k'-1)n + k'd$, donc les deux dénominateurs sont égaux :

$$\boxed{v_{i+1} = f(v_i)}$$

## Bilan

- **Partie I (automates augmentés)** : un calcul réussi au seuil $s$ est un calcul de $I$ vers $F$ dont toute fenêtre de $s+1$ états rencontre $O$ ;
  s'il évite $O$, il a au plus $s-1$ transitions (Q4) ; sinon, premier indice de $O$ $\leq s$, dernier $\geq n-s$, écarts $\leq s+1$ (Q5).
  Sur l'exemple, $L_2(A_{\{q_0\}}) = b^*aa$ et $L_2(A_{\{q_1\}}) = \{aa,baa,aab,baab\}$. Pour $O=\emptyset$, le cardinal est nul si $s\leq 2$ et vaut $(s-2)(s-1)/2$ sinon.
  Construction systématique : automate à $(s+1)p$ états $Q \times \llbracket 0,s\rrbracket$ où la seconde composante compte le suffixe d'états hors de $O$ (Q6).
- **Partie II (tas binomiaux, Python)** : codage `(r, fils)` / `None` ; `ArbreBinomial(a1,a2)` attache l'arbre de plus grande racine en dernier fils ; ordre = nombre de fils (Q9), taille $2^k$ (Q11) ; tas = liste indicée par l'ordre, $|T| = \sum s_i 2^i$, $k = \lfloor\log_2|T|\rfloor$ (Q14) ;
  minimum en $O(\log|T|)$ (Q15) ; insertion en $O(\log|T|)$ par propagation de retenue si chaque fusion coûte un temps constant (Q16–Q18), invariant de boucle : tant que la retenue se propage, `a` d'ordre $i$ contient $p$ plus les valeurs des cases déjà vidées (Q19).
- **Partie III (Calkin-Wilf, OCaml fonctionnel)** : arbre binaire infini, fils $n/(n+d)$ et $(n+d)/d$ ; irréductibilité (Q22), unicité (Q25, Q29), surjectivité (Q28) → bijection $i \mapsto v_i$ (Q30) ; numérotation du parcours en largeur : pour $i\geq 1$, fils de $v_i$ = $v_{2i}, v_{2i+1}$ (Q31) ;
  $v_i = s_i/s_{i+1}$ avec la suite de Stern (Q32–Q34) ; pour $i\geq 1$, successeur donné par $f(x) = \frac{1}{1+2\lfloor x\rfloor - x}$ dans les trois cas (Q35, Q36, Q41), via les chemins `[G;D;…;D]` et `[D;G;…;G]` depuis le premier ancêtre commun (Q37–Q40).
