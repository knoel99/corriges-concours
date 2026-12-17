# CCINP MP — Informatique 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve d'Informatique du concours CCINP, filière MP, session 2017 (jeudi 4 mai, 14 h – 18 h, calculatrices interdites). Le sujet comporte **trois parties indépendantes et 37 questions** :

- **Partie I — Logique et calcul des propositions (Q1 à Q7)** : comportement « manichéen » d'interlocuteurs (sur un même sujet, toutes les affirmations sont de même nature, vérité ou mensonge) ; traduction en formules propositionnelles, puis résolution par les propriétés des opérateurs booléens et les lois de De Morgan (sujet 1), et par table de vérité (sujet 2) ;
- **Partie II — Algorithmique et programmation, Informatique pour tous (Q8 à Q11, Python)** : étude de la fonction de recherche dichotomique `position` (trace d'exécution, invariant de boucle, terminaison, complexité dans le pire cas) ;
- **Partie III — Automates et langages (Q12 à Q37)** : mots et langages en CaML récursif (Q12–Q14) et en Python itératif (Q15–Q17) ; automates finis E1 et E2 (langages Q18, validité et reconnaissance en CaML Q19–Q22 et en Python Q23–Q25) ; synchronisation de mots sur un alphabet S (définition III.5, Q26–Q31), de langages (Q32) et produit synchronisé d'automates (définition III.7, Q33–Q37).

**Conventions** : le mot vide est noté $\varepsilon$ ; on note $\llbracket d, f \rrbracket = \{d, \dots, f\}$ et $s = \langle v_i \rangle_{i=d}^{f}$ les séquences. Les fonctions Python demandées sont non récursives (sauf Q31) ; les fonctions CaML sont récursives (ou appellent des auxiliaires récursives) et n'utilisent ni boucles `for`/`while`, ni références, ni exceptions.

**Figures** : les graphes des automates E1 et E2 sont illisibles dans l'extraction texte, mais les relations de transition $\gamma_1$ et $\gamma_2$ sont données explicitement (Exemples III.1 et III.2) ; tous les résultats sur les automates sont établis à partir de ces ensembles de transitions.

## Partie I — Logique et calcul des propositions

### Q1
#### Solution
Sur le premier sujet, X et Z ont des affirmations de même nature : ou toutes deux vraies, ou toutes deux fausses. La formule cherchée est donc :

$$\boxed{(X_1 \wedge Z_1) \vee (\neg X_1 \wedge \neg Z_1)}$$

c'est-à-dire l'équivalence $X_1 \Leftrightarrow Z_1$.

### Q2
#### Solution
X affirme que le village est dans la vallée, « ou alors dans les collines » (disjonction) ; Z affirme qu'il n'est pas dans la vallée :

$$\boxed{X_1 = V \vee C}$$

$$\boxed{Z_1 = \neg V}$$

### Q3
#### Solution
La contrainte manichéenne de Q1 laisse deux cas.

**Cas 1** : $X_1$ et $Z_1$ vraies, soit $(V \vee C) \wedge \neg V$. Par distributivité :

$$(V \wedge \neg V) \vee (C \wedge \neg V)$$

Le premier terme est faux, il reste $C \wedge \neg V$.

**Cas 2** : $X_1$ et $Z_1$ fausses, soit $\neg(V \vee C) \wedge \neg(\neg V)$. Par De Morgan, $\neg(V \vee C) = \neg V \wedge \neg C$, d'où :

$$(\neg V \wedge \neg C) \wedge V$$

qui vaut faux (contradiction $V \wedge \neg V$). Le cas 2 est impossible.

$$
\boxed{C = \text{vrai} \text{ et } V = \text{faux} \;:\; \textbf{le village se trouve dans les collines}}$$

### Q4
#### Solution
Sur le second sujet, les trois affirmations X2, Y2, Z2 sont de même nature :

$$\boxed{(X_2 \wedge Y_2 \wedge Z_2) \vee (\neg X_2 \wedge \neg Y_2 \wedge \neg Z_2)}$$

### Q5
#### Solution
X affirme que le chemin de gauche conduit au village et que celui de droite y conduit aussi ; Y affirme l'implication « si le milieu y conduit, alors la droite n'y conduit pas » ; Z reprend l'affirmation de X sur la gauche (« tu as raison », donc $G$) et affirme que le milieu n'y conduit pas :

$$\boxed{X_2 = G \wedge D}$$

$$\boxed{Y_2 = (M \Rightarrow \neg D) = \neg M \vee \neg D}$$

$$\boxed{Z_2 = G \wedge \neg M}$$

### Q6
#### Solution
Table de vérité des trois formules et de la contrainte manichéenne de Q4 (vraie ssi X2, Y2, Z2 sont toutes vraies ou toutes fausses) :

| $G$ | $M$ | $D$ | $X_2 = G \wedge D$ | $Y_2 = \neg M \vee \neg D$ | $Z_2 = G \wedge \neg M$ | manichéen |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 | 0 | 0 | **1** |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 1 | 1 | 1 | **1** |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

Deux modèles satisfont la contrainte : $(G,M,D) = (0,1,1)$ et $(G,M,D) = (1,0,1)$. Dans les deux, $D = 1$ :

$$
\boxed{\textbf{Le chemin de droite conduit au village} \; (D = \text{vrai dans tout modèle})}$$

### Q7
#### Solution
« Les trois participants ont menti » signifie $X_2 = Y_2 = Z_2 = \text{faux}$, ce qui correspond exactement au premier modèle de la table de Q6 : $G = 0$, $M = 1$, $D = 1$.

$$
\boxed{\text{Oui : on peut prendre le chemin du milieu et celui de droite (mais pas celui de gauche)}}$$

## Partie II — Algorithmique et programmation (Informatique pour tous)

### Q8
#### Solution
Exécution de `position(9, exemple)` avec `exemple = [1, 4, 7, 9, 12, 15]` :

- $d = 0$, $f = 5$ : $m = 0 + (5-0)//2 = 2$, affichage `9 0 2 5 1 7 15` ; comme $p[2] = 7 < 9$, on pose $d = m + 1 = 3$ ;
- $d = 3$, $f = 5$ : $m = 3 + (5-3)//2 = 4$, affichage `9 3 4 5 9 12 15` ; comme $9 < p[4] = 12$, on pose $f = m - 1 = 3$ ;
- $d = f = 3$ : la boucle s'arrête, la fonction renvoie `3`.

Affichages produits :

```
9 0 2 5 1 7 15
9 3 4 5 9 12 15
```

$$
\boxed{resultat = 3 \quad (\text{et } p_3 = 9)}$$

La liste `exemple` n'est jamais modifiée par la fonction :

$$
\boxed{exemple = [1,\, 4,\, 7,\, 9,\, 12,\, 15] \text{ (inchangée)}}$$

### Q9
#### Solution
Montrons que $P(d,f) :\ 0 \le d \le f \le n \wedge \exists i \in [d,f],\ p_i = v$ est un invariant de la boucle.

**Initialisation** : $d = 0$, $f = n$ ; l'hypothèse (iii) donne exactement $\exists i \in [0,n],\ p_i = v$. Donc $P(0,n)$ est vrai.

**Conservation** : en entrant dans le corps de boucle, $d < f$, et $m = d + \lfloor (f-d)/2 \rfloor$ vérifie $d \le m \le f - 1$ (car $f - d \ge 1$ entraîne $m \le (d+f)/2 \le f - 1/2$, donc $m \le f-1$ entier).

- Si $v < p_m$ : il existe $i \in [d,f]$ avec $p_i = v$ ; la stricte croissance de $p$ et $p_i = v < p_m$ donnent $i < m$, donc $i \in [d, m-1]$ ; en particulier $d \le m - 1$. Le nouvel intervalle est $[d, m-1]$, avec $m - 1 \le f - 1 \le n$ : l'invariant est conservé.
- Si $p_m < v$ : l'indice $i$ vérifie $p_i = v > p_m$, donc $i > m$, d'où $i \in [m+1, f]$ ; comme $m \le f-1$, on a $m+1 \le f$. Le nouvel intervalle $[m+1, f]$ convient : l'invariant est conservé.
- Sinon $p_m = v$ : on pose $d = f = m$ ; l'invariant tient avec $i = m$, et $0 \le m \le n$.

**Conclusion** : en sortie de boucle, la condition $d < f$ est fausse et l'invariant donne $d \le f$, donc $d = f = r$ avec $r = position(v,p)$. L'invariant fournit alors un indice $i \in [r,r]$ tel que $p_i = v$, c'est-à-dire $i = r$ :

$$
\boxed{v = p_r = p_{position(v,p)}}$$

### Q10
#### Solution
Montrons que $f - d$ est un variant strictement décroissant. Tant que la boucle tourne, $d < f$, donc $f - d \ge 1$, et $d \le m \le f - 1$ :

- si $v < p_m$, le nouveau $f - d$ vaut $m - 1 - d \le f - d - 2 < f - d$ ;
- si $p_m < v$, le nouveau $f - d$ vaut $f - m - 1 \le f - d - 1 < f - d$ ;
- sinon, $d = f = m$ et le nouveau $f - d$ vaut $0 < f - d$.

L'entier $f - d$, positif en entrant dans chaque itération, décroît strictement d'au moins 1 à chaque itération : il ne peut valoir indéfiniment $\ge 1$. La boucle termine donc toujours.

$$
\boxed{\text{La fonction } position \text{ termine quelles que soient } v \text{ et } p}$$

### Q11
#### Solution
**Exemples de pire cas** : toute valeur $v$ absente de $p$, par exemple $p = \langle 0, 1, \dots, n \rangle$ (strictement croissante) et $v = -1$ (ou $v = n + 1$, ou une valeur strictement entre deux $p_i$ consécutifs) : la boucle tourne alors jusqu'à $d = f$.

**Complexité** : à chaque itération avec $f - d \ge 2$, le nouvel écart vaut au plus $\lceil (f-d)/2 \rceil - 1 \le (f-d)/2$ (branche $p_m < v$) ou $\lfloor (f-d)/2 \rfloor - 1$ (branche $v < p_m$) ; l'intervalle $[d,f]$ est donc au moins réduit de moitié à chaque itération. Le nombre d'itérations est borné par $\lceil \log_2(n+1) \rceil + 1$. Chaque itération est en temps constant (quelques comparaisons et affectations). D'où :

$$
\boxed{\text{pire cas en temps : } O(\log n) \text{ pour une séquence de taille } n+1, \text{ soit } O(\log N),\ N = |p|}$$

## Partie III — Automates et langages

### Q12
#### Solution
En CaML, les symboles sont des `char`, les mots des listes de symboles, les alphabets des listes de symboles et les langages des listes de mots :

```ocaml
type alphabet = char list;;
type mot = char list;;
type langage = mot list;;
```

### Q13
#### Solution
```ocaml
let rec prefixer p l =
  match l with
  | [] -> []
  | m :: q -> (p @ m) :: prefixer p q;;
```

Un seul parcours du langage `l` (un appel récursif par mot).

### Q14
#### Solution
La récursion porte sur la liste `l` : elle effectue un appel récursif par mot du langage, soit exactement $|l|$ appels récursifs (en $O(|l|)$, hors coût de la concaténation `p @ m`) :

$$
\boxed{\text{nombre d'appels récursifs} = |l| = O(|l|)}$$

### Q15
#### Solution
En Python, on représente les symboles par des `str` de taille 1, les mots par des `str`, les alphabets par des `str` (ou listes de `str` de taille 1) et les langages par des listes (ou ensembles) de `str` :

```python
# alphabet : str, ex. "abc"  |  mot : str, ex. "ab"  |  langage : list[str], ex. ["ab", ""]
```

### Q16
#### Solution
```python
def prefixer(p, l):
    res = []
    for m in l:
        res.append(p + m)
    return res
```

Un seul parcours de `l` (itération unique par mot).

### Q17
#### Solution
La boucle `for` exécute exactement une itération par mot de `l` :

$$
\boxed{\text{nombre d'itérations} = |l| = O(|l|)}$$

### Q18
#### Solution
**E1.** D'après $\gamma_1$, l'état D n'a que des transitions vers lui-même et n'est pas terminal : c'est un puits inutile. Les états utiles sont A, B, C, avec les transitions $(A,a,B)$, $(A,b,C)$, $(B,a,C)$, $(B,b,B)$, $(C,b,B)$. Notons $L_A, L_B, L_C$ les langages menant de chaque état à B (terminal). Les équations :

$$L_B = \varepsilon \cup b\,L_B \cup a\,L_C$$

$$L_C = b\,L_B$$

$$L_A = a\,L_B \cup b\,L_C$$

donnent $L_B = (b \cup ab)^*$, $L_C = b(b \cup ab)^*$, d'où :

$$
\boxed{L(E_1) = (a \cup bb)\,(b \cup ab)^*}$$

**E2.** D'après $\gamma_2$, H est un puits non terminal. États utiles E, F, G, transitions $(E,a,F)$, $(E,c,G)$, $(F,b,G)$, $(G,a,G)$, $(G,c,F)$. Équations, avec G terminal :

$$L_G = \varepsilon \cup a\,L_G \cup c\,L_F$$

$$L_F = b\,L_G$$

$$L_E = c\,L_G \cup a\,L_F$$

d'où $L_G = (a \cup cb)^*$ et :

$$
\boxed{L(E_2) = (c \cup ab)\,(a \cup cb)^*}$$

### Q19
#### Solution
```ocaml
type etat = int;;
type transition = etat * char * etat;;
type automate = etat list * alphabet * etat list * etat list * transition list;;

let expl_III_1 = (
  [0; 1; 2; 3],          (* Q : A=0, B=1, C=2, D=3 *)
  ['a'; 'b'; 'c'],       (* X *)
  [0],                   (* I *)
  [1],                   (* T *)
  [(0,'a',1); (0,'b',2); (0,'c',3);
   (1,'a',2); (1,'b',1); (1,'c',3);
   (2,'a',3); (2,'b',1); (2,'c',3);
   (3,'a',3); (3,'b',3); (3,'c',3)]
);;
```

### Q20
#### Solution
Un automate est valide ssi $I \subseteq Q$, $T \subseteq Q$ et chaque transition $(o,e,d) \in \gamma$ vérifie $o \in Q$, $e \in X$, $d \in Q$. Un seul parcours de $\gamma$ :

```ocaml
let rec membre x l =
  match l with
  | [] -> false
  | t :: q -> (x = t) || membre x q;;

let rec sous_ensemble l1 l2 =
  match l1 with
  | [] -> true
  | x :: q -> membre x l2 && sous_ensemble q l2;;

let rec trans_ok q x gamma =
  match gamma with
  | [] -> true
  | (o, e, d) :: suite ->
      membre o q && membre e x && membre d q && trans_ok q x suite;;

let valider (q, x, i, t, gamma) =
  sous_ensemble i q && sous_ensemble t q && trans_ok q x gamma;;
```

### Q21
#### Solution
On fait évoluer l'ensemble des états courants en parcourant le mot une seule fois ; à chaque symbole, une seule passe sur $\gamma$ collecte les destinations :

```ocaml
let rec un_pas gamma ens e =
  match gamma with
  | [] -> []
  | (o, e', d) :: q ->
      let r = un_pas gamma ens e q in
      if e' = e && membre o ens then d :: r else r;;

let rec avance gamma ens m =
  match m with
  | [] -> ens
  | e :: q -> avance gamma (un_pas gamma ens e) q;;

let rec touche_terminal t ens =
  match ens with
  | [] -> false
  | d :: q -> membre d t || touche_terminal t q;;

let accepter m (_, _, i, t, gamma) =
  touche_terminal t (avance gamma i m);;
```

### Q22
#### Solution
La fonction `avance` effectue $|m| + 1$ appels récursifs (un par symbole du mot, plus l'appel sur le mot vide) ; à chaque symbole, `un_pas` effectue $|
\gamma| + 1$ appels récursifs (une passe sur les transitions). Nombre total d'appels récursifs :

$$
\boxed{(|m|+1)\,(|\gamma|+1) = O(|m| \cdot |\gamma|)}$$

### Q23
#### Solution
```python
# etat = int ; transition = (origine, etiquette, destination) : tuple (int, str, int)
# automate = (Q, X, I, T, gamma) avec
#   Q, I, T : list[int] ; X : list[str] de taille 1 ; gamma : list[tuple[int, str, int]]
expl_III_1 = (
    [0, 1, 2, 3],            # Q : A=0, B=1, C=2, D=3
    ['a', 'b', 'c'],         # X
    [0],                     # I
    [1],                     # T
    [(0, 'a', 1), (0, 'b', 2), (0, 'c', 3),
     (1, 'a', 2), (1, 'b', 1), (1, 'c', 3),
     (2, 'a', 3), (2, 'b', 1), (2, 'c', 3),
     (3, 'a', 3), (3, 'b', 3), (3, 'c', 3)]
)
```

### Q24
#### Solution
```python
def valider(a):
    q, x, i, t, gamma = a
    for e in i:
        if e not in q:
            return False
    for e in t:
        if e not in q:
            return False
    for (o, e, d) in gamma:        # un seul parcours de gamma
        if o not in q or e not in x or d not in q:
            return False
    return True
```

### Q25
#### Solution
```python
def accepter(m, a):
    q, x, i, t, gamma = a
    ens = list(i)                  # ensemble des etats courants
    for e in m:                    # un seul parcours du mot m
        suiv = []
        for (o, et, d) in gamma:
            if et == e and o in ens:
                suiv.append(d)
        ens = suiv
    for d in ens:
        if d in t:
            return True
    return False
```

### Q26
#### Solution
On applique la définition III.5 avec $X = \{a,b,c,d\}$, $S = \{b\}$, $m_1 = a.b.c$, $m_2 = a.b.d$. Les premiers symboles $a = a$ sont hors de $S$, d'où la règle $(x_1.m_1) \parallel_S (x_2.m_2) = x_1.(m_1 \parallel_S (x_2.m_2)) \cup x_2.((x_1.m_1) \parallel_S m_2)$ :

$$(a.b.c) \parallel_S (a.b.d) = a.\big((b.c) \parallel_S (a.b.d)\big) \cup a.\big((a.b.c) \parallel_S (b.d)\big)$$

**Première branche** : $(b.c) \parallel_S (a.b.d) = a.\big((b.c) \parallel_S (b.d)\big)$ (règle $s$ contre $x$), puis $(b.c) \parallel_S (b.d) = b.\big(c \parallel_S d\big)$ (symbole commun $b \in S$), et $c \parallel_S d = c.d \cup d.c$ (règle des deux $x \notin S$, avec $\varepsilon \parallel_S d = d$ et $c \parallel_S \varepsilon = c$). Donc :

$$a.\big((b.c) \parallel_S (a.b.d)\big) = \{a.a.b.c.d,\ a.a.b.d.c\}$$

**Seconde branche** : $(a.b.c) \parallel_S (b.d) = a.\big((b.d) \parallel_S (b.c)\big) = \{a.b.d.c,\ a.b.c.d\}$ (mêmes règles). D'où :

$$
\boxed{(a.b.c) \parallel_{\{b\}} (a.b.d) = \{\,a.a.b.c.d,\ a.a.b.d.c\,\} = \{aabcd,\ aabdc\}}$$

Vérification sémantique : les deux $b$ sont fusionnés (ils occupent la même position dans les deux mots) ; il reste à ordonner $c$ et $d$ après les deux $a$ : ce sont exactement $aabcd$ et $aabdc$.

### Q27
#### Solution
Récurrence sur $|m_1| + |m_2|$. Si $m_1 = m_2 = \varepsilon$ : $\varepsilon \parallel_S \varepsilon = \{\varepsilon\}$ contient $\varepsilon$. Si $m_1 = \varepsilon$ et $m_2 \neq \varepsilon$ : si $m_2 = s.m$ avec $s \in S$, la règle donne $\varepsilon \parallel_S m_2 = \varnothing$ ; si $m_2 = x.m$ avec $x \notin S$, $\varepsilon \parallel_S m_2 = x.(\varepsilon \parallel_S m) = \{x.m\}$ par hypothèse de récurrence, qui ne contient pas $\varepsilon$. Par commutativité, le cas $m_2 = \varepsilon$, $m_1 \neq \varepsilon$ est identique. Enfin, si $m_1$ et $m_2$ sont tous deux non vides, chaque règle de la définition III.5 produit soit $\varnothing$, soit des mots commençant par une lettre : aucun mot de $m_1 \parallel_S m_2$ n'est $\varepsilon$. D'où :

$$
\boxed{\varepsilon \in m_1 \parallel_S m_2 \;\Leftrightarrow\; (m_1 = \varepsilon \wedge m_2 = \varepsilon)}$$

### Q28
#### Solution
**Sens (⇐)** : si $m_1 = s.m'_1$, $m_2 = s.m'_2$ et $m \in m'_1 \parallel_S m'_2$, alors $s.m \in s.(m'_1 \parallel_S m'_2) = m_1 \parallel_S m_2$ par la règle du symbole commun.

**Sens (⇒)** : supposons $s.m \in m_1 \parallel_S m_2$. Si l'un des deux mots est vide, par commutativité et les règles $\varepsilon \parallel_S \varepsilon = \{\varepsilon\}$, $(s.m) \parallel_S \varepsilon = \varnothing$, $(x.m) \parallel_S \varepsilon = \{x.m\}$, le langage $m_1 \parallel_S m_2$ ne contient aucun mot commençant par $s \in S$ : contradiction. Donc $m_1 = a.m'_1$ et $m_2 = b.m'_2$ sont non vides. Or tout mot de $m_1 \parallel_S m_2$ commence par $a$ ou par $b$ (règle du symbole commun : $s'.\dots$ ; règle $s$ contre $x$ : $x.\dots$ ; règle $x_1$ contre $x_2$ : union de $x_1.\dots$ et $x_2.\dots$). Puisque $s.m$ commence par $s$, on a $a = b = s \in S$, et la règle $(s.m'_1) \parallel_S (s.m'_2) = s.(m'_1 \parallel_S m'_2)$ donne $m \in m'_1 \parallel_S m'_2$. D'où :

$$
\boxed{s.m \in m_1 \parallel_S m_2 \;\Leftrightarrow\; \exists m'_1, m'_2,\ m_1 = s.m'_1 \wedge m_2 = s.m'_2 \wedge m \in m'_1 \parallel_S m'_2}$$

### Q29
#### Solution
**Sens (⇐)** : si $m_1 = x.m'_1$ et $m \in m'_1 \parallel_S m_2$, alors $x.m \in (x.m'_1) \parallel_S m_2$ : si $m_2 = \varepsilon$, la règle $(x.m) \parallel_S \varepsilon = x.(m \parallel_S \varepsilon)$ conclut ; si $m_2$ commence par $s \in S$, par commutativité $(x.m'_1) \parallel_S (s.m'_2) = x.(m'_1 \parallel_S (s.m'_2))$ ; si $m_2$ commence par $y \notin S$, la première branche de la règle $(x_1.m_1) \parallel_S (x_2.m_2)$ donne $x.(m'_1 \parallel_S m_2)$. Symétriquement si $m_2 = x.m'_2$ et $m \in m_1 \parallel_S m'_2$.

**Sens (⇒)** : supposons $x.m \in m_1 \parallel_S m_2$ avec $x \notin S$. Le cas où l'un des mots est vide se traite comme en Q28 (il donne $m_1 \parallel_S m_2 = \{m_2\}$ ou $\{m_1\}$, et l'on conclut directement). Sinon $m_1 = a.m'_1$, $m_2 = b.m'_2$ ; tout mot du langage commence par $a$ ou $b$, donc $x \in \{a, b\}$. Si $x = a$ : si $b \in S$, la règle $s$ contre $x$ donne $(a.m'_1) \parallel_S m_2 = a.(m'_1 \parallel_S m_2)$, donc $m \in m'_1 \parallel_S m_2$ ; si $b \notin S$, la branche $x_1.(m_1 \parallel_S (x_2.m_2))$ de la règle $x_1$ contre $x_2$ donne encore $m \in m'_1 \parallel_S m_2$. Si $x = b$, le raisonnement symétrique donne $m \in m_1 \parallel_S m'_2$. D'où :

$$
\boxed{x.m \in m_1 \parallel_S m_2 \;\Leftrightarrow\; \big(\exists m'_1,\ m_1 = x.m'_1 \wedge m \in m'_1 \parallel_S m_2\big) \vee \big(\exists m'_2,\ m_2 = x.m'_2 \wedge m \in m_1 \parallel_S m'_2\big)}$$

### Q30
#### Solution
```ocaml
let rec appartient c s =
  match s with
  | [] -> false
  | t :: q -> (c = t) || appartient c q;;

let rec synchro_mot m1 m2 s =
  match m1, m2 with
  | [], [] -> [[]]
  | [], c :: q ->
      if appartient c s then []
      else List.map (fun m -> c :: m) (synchro_mot [] q s)
  | c :: q, [] ->
      if appartient c s then []
      else List.map (fun m -> c :: m) (synchro_mot q [] s)
  | c1 :: q1, c2 :: q2 ->
      if appartient c1 s then
        if appartient c2 s then
          if c1 = c2 then List.map (fun m -> c1 :: m) (synchro_mot q1 q2 s)
          else []
        else List.map (fun m -> c2 :: m) (synchro_mot (c1 :: q1) q2 s)
      else if appartient c2 s then
        List.map (fun m -> c1 :: m) (synchro_mot q1 (c2 :: q2) s)
      else
        (List.map (fun m -> c1 :: m) (synchro_mot q1 (c2 :: q2) s))
        @ (List.map (fun m -> c2 :: m) (synchro_mot (c1 :: q1) q2 s));;
```

Chaque appel récursif consomme au moins une lettre de $m_1$ ou de $m_2$ : les deux mots sont parcourus une seule fois.

### Q31
#### Solution
```python
def synchro_mot(m1, m2, s):
    if m1 == "" and m2 == "":
        return [""]
    if m1 == "":
        c = m2[0]
        if c in s:
            return []
        return [c + m for m in synchro_mot("", m2[1:], s)]
    if m2 == "":
        c = m1[0]
        if c in s:
            return []
        return [c + m for m in synchro_mot(m1[1:], "", s)]
    c1, q1 = m1[0], m1[1:]
    c2, q2 = m2[0], m2[1:]
    if c1 in s:
        if c2 in s:
            if c1 == c2:
                return [c1 + m for m in synchro_mot(q1, q2, s)]
            return []
        return [c2 + m for m in synchro_mot(m1, q2, s)]
    if c2 in s:
        return [c1 + m for m in synchro_mot(q1, m2, s)]
    return ([c1 + m for m in synchro_mot(q1, m2, s)]
            + [c2 + m for m in synchro_mot(m1, q2, s)])
```

### Q32
#### Solution
```ocaml
let rec synchro_lang l1 l2 s =
  match l1 with
  | [] -> []
  | m1 :: q1 ->
      let rec aux l2 =
        match l2 with
        | [] -> []
        | m2 :: q2 -> (synchro_mot m1 m2 s) @ (aux q2)
      in
      (aux l2) @ (synchro_lang q1 l2 s);;
```

### Q33
#### Solution
Produit synchronisé sur $S = \{b\}$. États utiles de E1 : A, B, C (D est un puits non terminal) ; états utiles de E2 : E, F, G (H est un puits non terminal). En appliquant la définition III.7 — sur $b \in S$ les deux automates doivent bouger ; sur $a$ ou $c$ (hors de $S$) un seul bouge et l'autre reste — puis en émondant (on écarte les états contenant D ou H, qui ne mènent jamais à un état terminal), il reste 8 états utiles, d'état initial $(A,E)$ et d'état terminal $(B,G)$ :

| état | $a$ | $b$ | $c$ |
|---|---|---|---|
| $(A,E)$ initial | $(B,E)$, $(A,F)$ | — | $(A,G)$ |
| $(B,E)$ | $(C,E)$, $(B,F)$ | — | $(B,G)$ |
| $(A,F)$ | $(B,F)$ | $(C,G)$ | — |
| $(A,G)$ | $(B,G)$, $(A,G)$ | — | $(A,F)$ |
| $(C,E)$ | $(C,F)$ | — | $(C,G)$ |
| $(B,F)$ | $(C,F)$ | $(B,G)$ | — |
| $(C,G)$ | $(C,G)$ | — | $(C,F)$ |
| $(C,F)$ | — | $(B,G)$ | — |

(Par exemple, depuis $(A,E)$ sur $b$ : $(A,b,C) \in \gamma_1$ et $(E,b,H) \in \gamma_2$ donnent $(C,H)$, puits non terminal, éliminé.)

### Q34
#### Solution
```ocaml
let rec successeurs gamma o e =
  match gamma with
  | [] -> []
  | (o', e', d) :: q ->
      if o = o' && e = e' then d :: successeurs gamma o e q
      else successeurs gamma o e q;;

let rec couples l1 l2 =
  match l1 with
  | [] -> []
  | a :: r -> (List.map (fun b -> (a, b)) l2) @ couples r l2;;

let rec synchro_auto a1 a2 s =
  let (q1, x, i1, t1, g1) = a1 in
  let (q2, _, i2, t2, g2) = a2 in
  let q = couples q1 q2 in
  let rec trans_par_etat etats =
    match etats with
    | [] -> []
    | (o1, o2) :: r ->
        let rec sur_alphabet alpha =
          match alpha with
          | [] -> []
          | e :: qx ->
              let s1 = successeurs g1 o1 e in
              let s2 = successeurs g2 o2 e in
              let tr =
                if appartient e s then
                  let rec deux_boucles l1 l2 =
                    match l1 with
                    | [] -> []
                    | d1 :: t1 ->
                        (List.map (fun d2 -> ((o1, o2), e, (d1, d2))) l2)
                        @ deux_boucles t1 l2
                  in deux_boucles s1 s2
                else
                  (List.map (fun d1 -> ((o1, o2), e, (d1, o2))) s1)
                  @ (List.map (fun d2 -> ((o1, o2), e, (o1, d2))) s2)
              in
              tr @ sur_alphabet qx
        in
        sur_alphabet x @ trans_par_etat r
  in
  (q, x, couples i1 i2, couples t1 t2, trans_par_etat q);;
```

### Q35
#### Solution
$Q_1 \times Q_2$ est fini, de cardinal $|Q_1| \times |Q_2|$. On a $I_1 \times I_2 \subseteq Q_1 \times Q_2$ et $T_1 \times T_2 \subseteq Q_1 \times Q_2$. Enfin, par construction, toute transition de $\gamma_A$ est de la forme $((o_1,o_2), e, (d_1,d_2))$ avec $(o_1,e,d_1) \in \gamma_1$ ou $o_1 = d_1$, et $(o_2,e,d_2) \in \gamma_2$ ou $o_2 = d_2$ ; comme $\gamma_1 \subseteq Q_1 \times X \times Q_1$ et $\gamma_2 \subseteq Q_2 \times X \times Q_2$, on a bien :

$$\gamma_A \subseteq (Q_1 \times Q_2) \times X \times (Q_1 \times Q_2)$$

Le quintuplet $A = (Q_1 \times Q_2,\, X,\, I_1 \times I_2,\, T_1 \times T_2,\, \gamma_A)$ satisfait donc la définition III.2 :

$$
\boxed{A_1 \parallel_S A_2 \text{ est un automate fini}}$$

### Q36
#### Solution
Récurrence sur $|m|$.

**Initialisation** ($m = \varepsilon$) : $((o_1,o_2), \varepsilon, (d_1,d_2)) \in \gamma_A^*$ ssi $(o_1,o_2) = (d_1,d_2)$, c'est-à-dire $o_1 = d_1$ et $o_2 = d_2$. Avec $m_1 = m_2 = \varepsilon$, on a $\varepsilon \in \varepsilon \parallel_S \varepsilon = \{\varepsilon\}$, $(o_1,\varepsilon,d_1) \in \gamma_1^*$ ssi $o_1 = d_1$, et de même pour l'automate 2 : l'équivalence est vraie.

**Hérédité** : soit $m = e.m'$.

(⇒) Si $((o_1,o_2), e.m', (d_1,d_2)) \in \gamma_A^*$, il existe $(p_1,p_2)$ avec $((o_1,o_2), e, (p_1,p_2)) \in \gamma_A$ et $((p_1,p_2), m', (d_1,d_2)) \in \gamma_A^*$. Par hypothèse de récurrence, il existe $m'_1, m'_2$ tels que $m' \in m'_1 \parallel_S m'_2$, $(p_1, m'_1, d_1) \in \gamma_1^*$ et $(p_2, m'_2, d_2) \in \gamma_2^*$. Si $e = s \in S$ : la définition III.7 donne $(o_1, s, p_1) \in \gamma_1$ et $(o_2, s, p_2) \in \gamma_2$ ; en posant $m_1 = s.m'_1$ et $m_2 = s.m'_2$, on a $(o_1, m_1, d_1) \in \gamma_1^*$, $(o_2, m_2, d_2) \in \gamma_2^*$, et $m = s.m' \in s.(m'_1 \parallel_S m'_2) = m_1 \parallel_S m_2$. Si $e = x \notin S$ : ou bien $(o_1, x, p_1) \in \gamma_1$ et $p_2 = o_2$, et l'on pose $m_1 = x.m'_1$, $m_2 = m'_2$ (alors $m \in m_1 \parallel_S m_2$ par la règle de $x$ contre le premier symbole de $m_2$, ou par $(x.m'_1) \parallel_S \varepsilon$) ; ou bien symétriquement $o_1 = p_1$, $(o_2, x, p_2) \in \gamma_2$, $m_1 = m'_1$, $m_2 = x.m'_2$.

(⇐) On raisonne par récurrence sur la dérivation de $m \in m_1 \parallel_S m_2$, en utilisant Q28 et Q29. Si $m = \varepsilon$, Q27 donne $m_1 = m_2 = \varepsilon$ ; de $(o_1, \varepsilon, d_1) \in \gamma_1^*$ on tire $o_1 = d_1$, de même $o_2 = d_2$, donc $((o_1,o_2), \varepsilon, (d_1,d_2)) \in \gamma_A^*$ par réflexivité. Si $m = s.m'$ avec $s \in S$, Q28 donne $m_1 = s.m'_1$, $m_2 = s.m'_2$ et $m' \in m'_1 \parallel_S m'_2$ ; de $(o_1, s.m'_1, d_1) \in \gamma_1^*$ on tire un état $p_1$ avec $(o_1, s, p_1) \in \gamma_1$ et $(p_1, m'_1, d_1) \in \gamma_1^*$, et de même $p_2$ ; alors $((o_1,o_2), s, (p_1,p_2)) \in \gamma_A$ et, par hypothèse de récurrence, $((p_1,p_2), m', (d_1,d_2)) \in \gamma_A^*$. Si $m = x.m'$ avec $x \notin S$, Q29 donne deux sous-cas : ou bien $m_1 = x.m'_1$ et $m' \in m'_1 \parallel_S m_2$, auquel cas $(o_1, x, p_1) \in \gamma_1$ pour un certain $p_1$ avec $(p_1, m'_1, d_1) \in \gamma_1^*$, donc $((o_1,o_2), x, (p_1,o_2)) \in \gamma_A$ (l'état $o_2$ reste fixe) et par récurrence $((p_1,o_2), m', (d_1,d_2)) \in \gamma_A^*$ ; ou bien le sous-cas symétrique avec $m_2 = x.m'_2$. ∎

### Q37
#### Solution
**Inclusion (⊆)** : si $m \in L(A_1 \parallel_S A_2)$, il existe $i_1 \in I_1$, $i_2 \in I_2$, $d_1 \in T_1$, $d_2 \in T_2$ avec $((i_1,i_2), m, (d_1,d_2)) \in \gamma_A^*$. Par Q36, il existe $m_1, m_2$ tels que $m \in m_1 \parallel_S m_2$, $(i_1, m_1, d_1) \in \gamma_1^*$ et $(i_2, m_2, d_2) \in \gamma_2^*$. Ainsi $m_1 \in L(A_1)$, $m_2 \in L(A_2)$, et $m \in L(A_1) \parallel_S L(A_2)$.

**Inclusion (⊇)** : si $m \in L(A_1) \parallel_S L(A_2)$, il existe $m_1 \in L(A_1)$ et $m_2 \in L(A_2)$ avec $m \in m_1 \parallel_S m_2$. Par définition de $L(A_1)$, il existe $i_1 \in I_1$, $d_1 \in T_1$ avec $(i_1, m_1, d_1) \in \gamma_1^*$, et $i_2 \in I_2$, $d_2 \in T_2$ avec $(i_2, m_2, d_2) \in \gamma_2^*$. Q36 appliquée à $(o_1,o_2) = (i_1,i_2)$ et $(d_1,d_2)$ donne $((i_1,i_2), m, (d_1,d_2)) \in \gamma_A^*$, donc $m \in L(A_1 \parallel_S A_2)$.

$$
\boxed{L(A_1 \parallel_S A_2) = L(A_1) \parallel_S L(A_2)}$$

## Bilan

- **Partie I (logique)** : le comportement manichéen se traduit par une équivalence entre formules ($X_1 \Leftrightarrow Z_1$) ; la résolution par cas (toutes vraies / toutes fausses) avec De Morgan et distributivité donne un seul modèle consistant (Q1–Q3) ; la table de vérité sur $G, M, D$ donne deux modèles, mais $D$ y est toujours vrai (Q6), ce qui répond à la question pratique ; si tous mentent, on retombe sur l'un des deux modèles (Q7).
- **Partie II (dichotomie)** : la trace de `position(9, [1,4,7,9,12,15])` affiche deux lignes et renvoie 3, sans modifier la liste (Q8) ; l'invariant $0 \le d \le f \le n \wedge \exists i \in [d,f],\ p_i = v$ se conserve grâce à la stricte croissance de $p$ et se conclut en sortie de boucle (Q9) ; $f-d$ est un variant strictement décroissant (Q10) ; le pire cas (valeur absente) demande $O(\log n)$ itérations, chacune en temps constant (Q11).
- **Partie III (automates et synchronisation)** : types CaML/Python des mots, langages et automates (Q12, Q15, Q19, Q23) ; `prefixer` en un seul parcours, complexité $O(|l|)$ (Q13–Q14, Q16–Q17) ; langages $L(E_1) = (a \cup bb)(b \cup ab)^*$ et $L(E_2) = (c \cup ab)(a \cup cb)^*$ obtenus par élimination sur les équations d'états (Q18) ; `valider` (un parcours de $\gamma$) et `accepter` (un parcours du mot, complexité $O(|m| \cdot |\gamma|)$ en appels récursifs) en CaML et en Python (Q20–Q22, Q24–Q25) ; synchronisation de mots par les 8 règles de la définition III.5 : $(a.b.c) \parallel_{\{b\}} (a.b.d) = \{aabcd, aabdc\}$ (Q26), caractérisations de $\varepsilon$, des mots commençant par $s \in S$ et par $x \notin S$ (Q27–Q29), implantations récursives `synchro_mot` (Q30–Q31) et `synchro_lang` (Q32) ; produit synchronisé émondé de E1 et E2 sur $\{b\}$ : 8 états (Q33), implantation `synchro_auto` (Q34), preuves que le produit est fini (Q35), que les calculs du produit correspondent aux synchronisations de chemins (Q36), et que $L(A_1 \parallel_S A_2) = L(A_1) \parallel_S L(A_2)$ (Q37).
- **Limites de la source** : les graphes des automates (Exemples III.1 à III.4) sont illisibles dans l'extraction texte ; les transitions étant données explicitement sous forme d'ensembles, tous les résultats sont établis depuis $\gamma_1$ et $\gamma_2$, sans rien inventer.
