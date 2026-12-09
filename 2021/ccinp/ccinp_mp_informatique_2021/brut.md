# CCINP MP — Informatique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique mutualisée CCINP / E3A-Polyttech, filière MP, session 2021 : 4 heures, calculatrices interdites, sujet de 11 pages composé de **trois parties indépendantes** et de **35 questions**.

- **Partie I (Q1–Q9, Python)** : partitions non croisées d'un sous-ensemble fini de $\mathbb{N}$, représentées par des listes de listes croissantes triées ; nombre $C_n$ de ces partitions (nombres de Catalan), obtenu par deux bijections (Q7, Q8) puis calculé en Python (Q9) ;
- **Partie II (Q10–Q18)** : calcul propositionnel, clauses disjonctives, clauses et formules de Horn, propagation unitaire ; critère de satisfiabilité du problème Horn-Sat (Q18) ;
- **Partie III (Q19–Q35, OCaml)** : arbres binaires de recherche (ABR), insertion d'une lettre et d'un mot, lecture préfixe, relation de S-équivalence sur les mots, classes sylvestres et produit de mélange (shuffle).

Langages imposés : Python en partie I, OCaml en partie III. **Limite de la source** : les figures 1 à 4 du sujet sont des images dans le PDF ; l'extraction texte n'en donne qu'un rendu ASCII partiel (figures 3 et 4 lisibles, utilisées pour Q22) ; aucune valeur non déductible du texte n'est inventée.

## Partie I — Étude des partitions non croisées

Une partition $P$ d'un ensemble $A$ est représentée par une liste de listes croissantes d'entiers, triée dans l'ordre lexicographique. **I.1 — Exemples et fonctions élémentaires (Q1–Q6).**

### Q1
#### Solution
$P = \{\{1,7\},\{2\},\{3,4,5\},\{6\}\}$ vérifie les trois conditions de la définition 1 : blocs non vides, deux à deux d'intersection vide, réunion égale à $\llbracket 7 \rrbracket$. C'est donc une partition de $\llbracket 7 \rrbracket$.

Soit $(a,b,c,d) \in \llbracket 7 \rrbracket^4$ avec $a<b<c<d$, $\mathrm{Cl}(a)=\mathrm{Cl}(c)$ et $\mathrm{Cl}(b)=\mathrm{Cl}(d)$. Les seules paires d'éléments distincts d'une même classe sont $(1,7)$ et les paires d'éléments de $\{3,4,5\}$. Si $(a,c)=(1,7)$, la condition $1<b<7<d$ est impossible dans $\llbracket 7\rrbracket$. Si $a,c\in\{3,4,5\}$, alors $b$, strictement compris entre $a$ et $c$, appartient à $\{3,4,5\}$ (seul $b=4$ convient, pour $(a,c)=(3,5)$) ; on a donc $\mathrm{Cl}(b)=\mathrm{Cl}(a)=\mathrm{Cl}(c)$, et $d>c$ avec $\mathrm{Cl}(d)=\mathrm{Cl}(b)$ force $d$ dans la même classe. Les quatre classes sont égales : **P est non croisée**.

$Q = \{\{1,6\},\{2\},\{3,4,5,7\}\}$ est une partition de $\llbracket 7\rrbracket$, mais le quadruplet $(a,b,c,d)=(1,3,6,7)$ vérifie $a<b<c<d$, $\mathrm{Cl}(a)=\mathrm{Cl}(c)=\{1,6\}$ et $\mathrm{Cl}(b)=\mathrm{Cl}(d)=\{3,4,5,7\}$, avec $\mathrm{Cl}(a)\neq\mathrm{Cl}(b)$ : **Q n'est pas non croisée**.

### Q2
#### Solution
1. $P_1=\{\{1,3\},\{2,4,5\}\}$ : blocs non vides, disjoints, de réunion $\llbracket 5\rrbracket$ → **partition de $\llbracket 5\rrbracket$**. Mais $(1,2,3,4)$ vérifie $\mathrm{Cl}(1)=\mathrm{Cl}(3)$ et $\mathrm{Cl}(2)=\mathrm{Cl}(4)$ avec des classes distinctes → **croisée** (donc pas non croisée).
2. $P_2=\{\{1,3\},\{1,2\},\{4,5\}\}$ : $1$ appartient à deux blocs → **pas une partition**.
3. $P_3=\{\{1,3\}\,\{2,4\}\}$ : écriture invalide (blocs non séparés) et réunion $\{1,2,3,4\}\neq\llbracket 5\rrbracket$ → **pas une partition**.
4. $P_4=\{\{1,4,5\},\{2,3\}\}$ : **partition de $\llbracket 5\rrbracket$**. Si $a<b<c<d$ avec $\mathrm{Cl}(a)=\mathrm{Cl}(c)$ et $\mathrm{Cl}(b)=\mathrm{Cl}(d)$ : la classe $\{2,3\}$ ne peut fournir que $(b,d)=(2,3)$, ce qui exige $a=1$ et $c>3$ avec $\mathrm{Cl}(c)=\mathrm{Cl}(1)=\{1,4,5\}$, puis $d>c\geq 4$ avec $\mathrm{Cl}(d)=\{2,3\}$, impossible ; si $(a,c)\subset\{1,4,5\}$, les cas $(1,4)$, $(1,5)$, $(4,5)$ sont exclus de même (pas de $d$ convenable). → **non croisée**.

**Réponse** : $P_1$ et $P_4$ sont des partitions de $\llbracket 5\rrbracket$ ; seule $P_4$ est non croisée.

### Q3
#### Solution
Il y a $B_4=15$ partitions de $\llbracket 4\rrbracket$ (nombre de Bell) ; une seule est croisée, à savoir $\{\{1,3\},\{2,4\}\}$ (quadruplet $(1,2,3,4)$). Les autres sont non croisées (un croisement exige deux classes distinctes dont les éléments s'intercalent, ce qui est exclu ici). Les 14 partitions non croisées de $\llbracket 4\rrbracket$ sont donc :

- un seul bloc : $\{\{1,2,3,4\}\}$ ;
- un bloc de 3 et un singleton : $\{\{1,2,3\},\{4\}\}$, $\{\{1,2,4\},\{3\}\}$, $\{\{1,3,4\},\{2\}\}$, $\{\{2,3,4\},\{1\}\}$ ;
- deux blocs de 2 : $\{\{1,2\},\{3,4\}\}$, $\{\{1,4\},\{2,3\}\}$ ;
- un bloc de 2 et deux singletons : $\{\{1,2\},\{3\},\{4\}\}$, $\{\{1,3\},\{2\},\{4\}\}$, $\{\{1,4\},\{2\},\{3\}\}$, $\{\{2,3\},\{1\},\{4\}\}$, $\{\{2,4\},\{1\},\{3\}\}$, $\{\{3,4\},\{1\},\{2\}\}$ ;
- quatre singletons : $\{\{1\},\{2\},\{3\},\{4\}\}$.

On retrouve $C_4=14$.

### Q4
#### Solution
`mystere(P)` renvoie `True` si et seulement si $P$ est une partition de $A$ : blocs non vides, éléments dans $A$, chaque élément apparaissant au plus une fois (tableau de booléens `L`), et tous les éléments de $A$ couverts (`not (False in L)`).

1. `mystere([[1,3],[1,5],[2,4]])` = `False` (l'élément 1 apparaît deux fois) ;
2. `mystere([[1,3,4],[2]])` = `False` (l'élément 5 n'apparaît pas) ;
3. `mystere([[1,3,5],[2,4]])` = `True` ;
4. `mystere([[],[1,2,3,4,5]])` = `False` (premier bloc vide).

### Q5
#### Solution
```python
def classe(P, i):
    for bloc in P:
        if i in bloc:
            return bloc
    return []
```

($i\in A$ et $P$ partition de $A$ garantissent que la classe est trouvée ; le `return []` final est une sécurité.)

### Q6
#### Solution
La définition 3 se teste par contraposée : si $\mathrm{Cl}(a)=\mathrm{Cl}(c)$ et $\mathrm{Cl}(b)=\mathrm{Cl}(d)$ sans que les quatre classes soient égales, la partition est croisée. Comme $A$ est triée, $a<b<c<d$ équivaut à $i<j<k<l$ sur les indices :

```python
def est_nc(P):
    # On rappelle que A est une liste triée dans l'ordre croissant
    N = len(A)
    for i in range(N):
        for j in range(i+1, N):
            for k in range(j+1, N):
                for l in range(k+1, N):
                    if classe(P, A[i]) == classe(P, A[k]) \
                       and classe(P, A[j]) == classe(P, A[l]) \
                       and classe(P, A[i]) != classe(P, A[j]):
                        return False
    return True
```

**I.2 — Nombre de partitions non croisées (Q7–Q9).** Pour $|A|=n$, on note $C_n=|NC(A)|$ et $D_n=|NCE(A)|$ (partitions non croisées emboîtées : minimum et maximum dans la même classe).

### Q7
#### Solution
Soit $A$ fini de cardinal $n$ et posons $A' = A \cup \{x\}$ avec $x > \max A$, de cardinal $n+1$. Définissons $\Phi : NC(A) \to NCE(A')$ en ajoutant $x$ à la classe du minimum $m$ de $A$.

- $\Phi(P)$ est une partition de $A'$ et est **emboîtée** car $\mathrm{Cl}'(m) = \mathrm{Cl}'(x)$.
- **Non croisement** : supposons $a<b<c<d$ dans $A'$ avec $\mathrm{Cl}'(a)=\mathrm{Cl}'(c)$, $\mathrm{Cl}'(b)=\mathrm{Cl}'(d)$ et classes non toutes égales. Si $x\notin\{a,b,c,d\}$, les classes sont celles de $P$, contradiction. Sinon $d=x$ (x est le maximum) : $\mathrm{Cl}'(b)=\mathrm{Cl}'(x)$, donc $b\in\mathrm{Cl}_P(m)$. Si $a=m$, alors $\mathrm{Cl}'(c)=\mathrm{Cl}'(a)=\mathrm{Cl}'(x)$ donne $c\in\mathrm{Cl}_P(m)$, et les quatre éléments sont dans $\mathrm{Cl}'(m)=\mathrm{Cl}'(x)$ : contradiction. Si $a\neq m$, alors $a>m$, $c>m$, donc $\mathrm{Cl}'(a)=\mathrm{Cl}_P(a)$ et $\mathrm{Cl}'(c)=\mathrm{Cl}_P(c)$ ; le quadruplet $(m,a,b,c)$ de $A$ vérifie $m<a<b<c$, $\mathrm{Cl}_P(m)=\mathrm{Cl}_P(b)$ et $\mathrm{Cl}_P(a)=\mathrm{Cl}_P(c)$, donc $P$ non croisée force $\mathrm{Cl}_P(m)=\mathrm{Cl}_P(a)$ : les quatre classes de $a,b,c,d$ sont égales dans $\Phi(P)$, contradiction.
- $\Phi$ est **bijective** : son inverse retire $x$ de sa classe (possible car $x\in\mathrm{Cl}'(m)$ par emboîtement) ; le résultat est une partition de $A$, non croisée (un croisement persisterait dans $A'$).

Ainsi $|NC(A)| = |NCE(A')|$, c'est-à-dire :

$$\boxed{C_n = D_{n+1}}$$

### Q8
#### Solution
$\Phi_n$ est bijective de la réunion disjointe $\bigcup_{i=1}^{n+1} NCE(\llbracket i\rrbracket) \times NC(\llbracket i+1, n+1\rrbracket)$ sur $NC(\llbracket n+1\rrbracket)$. Le cardinal du domaine vaut :

$$\sum_{i=1}^{n+1} |NCE(\llbracket i\rrbracket)| \times |NC(\llbracket i+1, n+1\rrbracket)| = \sum_{i=1}^{n+1} D_i \, C_{n+1-i}$$

car $\llbracket i+1, n+1\rrbracket$ a $n+1-i$ éléments. Avec $D_i = C_{i-1}$ (Q7) et le changement $k=i-1$ :

$$\boxed{C_{n+1} = \sum_{k=0}^{n} C_k \, C_{n-k}}$$

### Q9
#### Solution
On applique la récurrence de Q8 avec $C_0=1$, en mémorisant les valeurs :

```python
def calcul_C(n):
    C = [1]                        # C[0] = 1
    for m in range(1, n + 1):
        s = 0
        for k in range(m):
            s = s + C[k] * C[m - 1 - k]
        C.append(s)                # C[m] = somme_{k=0}^{m-1} C[k] * C[m-1-k]
    return C[n]
```

Complexité : $O(n^2)$ multiplications/additions. Valeurs : $C_0=1$, $C_1=1$, $C_2=2$, $C_3=5$, $C_4=14$ (les $C_n$ sont les nombres de Catalan).

## Partie II — Logique et étude du problème Horn-Sat

### Q10
#### Solution
1. $P_1=(x\vee y)\wedge(\neg x\vee\neg y)\wedge(x\vee\neg y)$ : l'interprétation $I(x)=V$, $I(y)=F$ convient → **satisfiable**.
2. $P_2=(x)\wedge(\neg x\vee\neg y)\wedge(\neg y\vee z)\wedge(z)$ : $I(x)=V$, $I(z)=V$, $I(y)=F$ convient → **satisfiable**.
3. $P_3=()$ : par convention $[()]_I=F$ pour toute $I$ → **non satisfiable**.
4. $P_4=(x\vee\neg y\vee\neg t)\wedge(z\vee\neg t\vee\neg x\vee\neg y)$ : $I(x)=I(y)=I(z)=I(t)=V$ convient (première clause : $V\vee F\vee F=V$) → **satisfiable**.

### Q11
#### Solution
Une clause de Horn a **au plus un littéral positif** : $P_1$ contient $(x\vee y)$ à deux positifs → pas de Horn. $P_2$, $P_3=()$ (zéro positif) et $P_4$ (chaque clause a au plus un positif) sont des formules de Horn. **Réponse : $P_2$, $P_3$, $P_4$.**

### Q12
#### Solution
Propagation unitaire à partir de $(x_1)$ (donc $x_1=V$) : on supprime $(x_1)$ et $(x_1\vee x_2\vee x_3)$, et on retire $\neg x_1$ ailleurs, d'où $(x_3\vee x_4)\wedge(\neg x_2)\wedge(\neg x_2\vee x_3)\wedge(x_3\vee\neg x_4\vee x_5)\wedge(x_2\vee x_5)$. La clause unitaire $(\neg x_2)$ ($x_2=F$) supprime $(\neg x_2)$ et $(\neg x_2\vee x_3)$ et transforme $(x_2\vee x_5)$ en $(x_5)$. Il reste $(x_3\vee x_4)\wedge(x_3\vee\neg x_4\vee x_5)\wedge(x_5)$. La clause unitaire $(x_5)$ supprime $(x_3\vee\neg x_4\vee x_5)$ et $(x_5)$. Il reste :

$$\boxed{\Pi(P) = (x_3 \vee x_4)}$$

### Q13
#### Solution
Une étape de propagation unitaire sur la clause unitaire $(x)$ supprime des clauses de $P$ et, dans les clauses restantes, ne retire que des littéraux $\neg x$. Toute clause de $P'$ est donc une sous-clause d'une clause de $P$ : comme $P$ est de Horn (au plus un littéral positif par clause), il en est de même de $P'$. Le nombre total de littéraux diminuant strictement à chaque étape, l'itération termine ; par récurrence sur le nombre d'étapes, **$\Pi(P)$ est une formule de Horn**.

### Q14
#### Solution
($\Rightarrow$) Soit $I$ avec $[P]_I=V$. Si $P$ contient la clause unitaire $(x)$, alors $I(x)=V$. Soit $P'$ le résultat d'une étape de propagation sur $(x)$ : les clauses de $P$ contenant $x$ sont vraies sous $I$ ; dans les autres, retirer $\neg x$ (faux sous $I$) ne change pas la valeur. Donc $[P']_I=V$. En itérant, $[\Pi(P)]_I=V$.

($\Leftarrow$) Par récurrence remontante : si $P'$ vient de $P$ par propagation sur $(x)$ et si $[P']_J=V$, posons $I=J$ sauf $I(x)=V$. Les clauses de $P$ contenant $x$ sont vraies sous $I$ ; pour une clause $C=D\vee\neg x$ de $P$, $[D]_J=V$ et $[D]_I=V$, donc $[C]_I=V$. Ainsi $[P]_I=V$.

$$\boxed{P \text{ satisfiable} \iff \Pi(P) \text{ satisfiable}}$$

### Q15
#### Solution
Si $()\in\Pi(P)$, alors $[\Pi(P)]_I=F$ pour toute interprétation $I$ (la clause vide vaut $F$). Si $P$ était satisfiable, $\Pi(P)$ le serait aussi (Q14), contradiction. **Donc P n'est pas satisfiable.**

### Q16
#### Solution
Soit $C$ une clause de Horn, $C\neq()$ et $C$ non unitaire positive. $C$ a au plus un littéral positif.

- Si $C$ a exactement un littéral positif $x$ : comme $C\neq(x)$, elle contient au moins un littéral négatif, disons $\neg y$. L'interprétation $I(x)=V$, $I(y)=F$ (et $F$ ailleurs) satisfait $C$.
- Si $C$ n'a aucun littéral positif : $C=\neg x_1\vee\dots\vee\neg x_k$ avec $k\geq 1$ (car $C\neq()$) ; l'interprétation « toutes les variables à $F$ » satisfait $C$.

**Dans les deux cas, C est satisfiable.**

### Q17
#### Solution
Soit $P=C_1\wedge\dots\wedge C_n$ une formule de Horn sans clause vide ni clause unitaire positive. Prenons l'interprétation $I_0$ qui envoie **toute variable sur $F$**. Pour chaque clause $C_i$ : elle n'est pas vide ; si elle n'a pas de littéral positif, tous ses littéraux sont négatifs, donc vrais sous $I_0$ ; si elle a un seul littéral positif $x$, comme ce n'est pas la clause $(x)$, elle contient au moins un littéral négatif, vrai sous $I_0$. Donc $[C_i]_{I_0}=V$ pour tout $i$, d'où $[P]_{I_0}=V$ : **P est satisfiable**.

### Q18
#### Solution
($\Leftarrow$) Si $()\in\Pi(P)$, alors $P$ n'est pas satisfiable (Q15).

($\Rightarrow$) Si $P$ n'est pas satisfiable et si $()\notin\Pi(P)$ : d'après les propriétés admises, $\Pi(P)$ est unique et sans clause vide ; c'est une formule de Horn (Q13) sans clause unitaire, donc a fortiori sans clause unitaire positive ; par Q17, $\Pi(P)$ est satisfiable ; par Q14, $P$ le serait aussi, contradiction. Donc $()\in\Pi(P)$.

$$\boxed{P \text{ non satisfiable} \iff () \in \Pi(P)}$$

## Partie III — Étude des classes sylvestres

**III.1 — Algorithme d'insertion dans un arbre binaire (Q19–Q24).** Rappel : dans un ABR, toute valeur du sous-arbre gauche est strictement inférieure à la racine $r$, toute valeur du sous-arbre droit est supérieure ou égale à $r$ ; l'insertion envoie à droite si $r\leq a$, à gauche si $r>a$.

### Q19
#### Solution
Insertions successives de f, a, n, t, a, s, t, i, q, u, e (les égalités vont à droite) :

```text
f
├── gauche : a
│            └── droit : a
│                         └── droit : i
│                                      └── gauche : e
└── droit : n
             └── droit : t
                          ├── gauche : s
                          │            └── gauche : q
                          └── droit : t
                                       └── droit : u
```

### Q20
#### Solution
```ocaml
let rec insertion_lettre a t =
  match t with
  | Vide -> Noeud (Vide, a, Vide)
  | Noeud (g, r, d) ->
      if r <= a then Noeud (g, r, insertion_lettre a d)
      else Noeud (insertion_lettre a g, r, d)
```

### Q21
#### Solution
```ocaml
let rec insertion_mot w t =
  match w with
  | [] -> t
  | a :: v -> insertion_mot v (insertion_lettre a t)
```

### Q22
#### Solution
D'après la figure 4, l'arbre est :

```text
s
├── gauche : y
│            ├── gauche : l
│            └── droit  : v
└── droit : e
             ├── gauche : s
             │            └── gauche : t
             └── droit : r
                          └── droit : e
```

La lecture préfixe (racine, puis sous-arbre gauche, puis sous-arbre droit) donne $s$, puis $y,l,v$, puis $e$, puis $s,t$, puis $r,e$ :

$$\boxed{w_T = \texttt{sylvestre}}$$

### Q23
#### Solution
```ocaml
let rec prefixe t =
  match t with
  | Vide -> []
  | Noeud (g, r, d) -> r :: (prefixe g) @ (prefixe d)
```

### Q24
#### Solution
Lemme : si toutes les lettres de $w$ sont $<r$, alors $(T_g, r, T_d) \leftarrow w = (T_g \leftarrow w,\, r,\, T_d)$ ; si elles sont toutes $\geq r$, alors $(T_g, r, T_d) \leftarrow w = (T_g,\, r,\, T_d \leftarrow w)$. (Récurrence sur $w$ : chaque insertion compare à $r$ et se poursuit dans le sous-arbre concerné.)

Montrons par récurrence structurelle sur l'ABR $T$ que $\circ \leftarrow w_T = T$. Si $T=\circ$, $w_T=\varepsilon$ et $\circ\leftarrow\varepsilon=\circ$. Si $T=(T_g, r, T_d)$, alors $w_T = r\, w_g\, w_d$. On a $\circ\leftarrow r = (\circ, r, \circ)$. Les lettres de $w_g$ sont toutes $<r$ (propriété ABR), donc par le lemme $(\circ, r, \circ)\leftarrow w_g = (\circ\leftarrow w_g,\, r,\, \circ) = (T_g, r, \circ)$ (hypothèse de récurrence sur $T_g$). Les lettres de $w_d$ sont toutes $\geq r$, donc $(T_g, r, \circ)\leftarrow w_d = (T_g, r, \circ\leftarrow w_d) = (T_g, r, T_d)=T$ (hypothèse de récurrence sur $T_d$). **Conclusion : $T$ est l'ABR associé à $w_T$.**

**III.2 — Une relation d'équivalence sur les mots (Q25–Q30).**

### Q25
#### Solution
- **Réflexivité** : $n=0$, $w_0=u=v$.
- **Symétrie** : la S-adjacence est symétrique (définition avec « ou »), donc la chaîne $w_0,\dots,w_n$ de $u$ à $v$ se lit en sens inverse de $v$ à $u$.
- **Transitivité** : si $u=w_0\sim\dots\sim w_n=v$ et $v=w'_0\sim\dots\sim w'_m=w$, la concaténation des deux chaînes est une chaîne de $u$ à $w$.

**La relation « être S-équivalent à » est une relation d'équivalence sur $\Sigma^*$.**

### Q26
#### Solution
Récurrence sur le nombre de nœuds de $T$, qui contient $b$.

*Initialisation* : $T=(\circ, b, \circ)$. Alors $T\leftarrow a = ((\circ,a,\circ), b, \circ)$ (car $a<b$), puis $\leftarrow c$ (car $c\geq b$, à droite) : $T\leftarrow ac = ((\circ,a,\circ), b, (\circ,c,\circ))$. Dans l'autre sens, $T\leftarrow c = (\circ, b, (\circ,c,\circ))$ puis $\leftarrow a$ (à gauche) : $T\leftarrow ca = ((\circ,a,\circ), b, (\circ,c,\circ))$. Égaux.

*Hérédité* : $T=(T_g, r, T_d)$ avec $b\in T$.

- Si $r=b$ : $a<b=r$ donc $a$ s'insère à gauche, et $c\geq b=r$ donc $c$ s'insère à droite : $T\leftarrow ac = (T_g\leftarrow a,\, b,\, T_d\leftarrow c) = T\leftarrow ca$.
- Si $r>b$ : alors $b\in T_g$. Si $c<r$, $a$ et $c$ s'insèrent tous deux à gauche : $T\leftarrow ac = (T_g\leftarrow ac, r, T_d)$ et $T\leftarrow ca = (T_g\leftarrow ca, r, T_d)$, égaux par hypothèse de récurrence appliquée à $T_g$ (qui contient $b$ et a moins de nœuds). Si $c\geq r$, $a$ s'insère à gauche et $c$ à droite : $T\leftarrow ac = (T_g\leftarrow a, r, T_d\leftarrow c) = T\leftarrow ca$.
- Si $r<b$ : alors $b\in T_d$. Si $a\geq r$, $a$ et $c$ ($c\geq b>r$) s'insèrent tous deux à droite : $T\leftarrow ac = (T_g, r, T_d\leftarrow ac) = (T_g, r, T_d\leftarrow ca) = T\leftarrow ca$ par récurrence sur $T_d$. Si $a<r$, $a$ s'insère à gauche et $c$ à droite : $T\leftarrow ac = (T_g\leftarrow a, r, T_d\leftarrow c) = T\leftarrow ca$.

Dans tous les cas :

$$\boxed{T \leftarrow ac = T \leftarrow ca}$$

### Q27
#### Solution
Il suffit de montrer que la S-adjacence préserve l'ABR. Si $u=f_1 b f_2\, a c\, f_3$ et $v=f_1 b f_2\, c a\, f_3$ avec $a<b\leq c$, posons $T_0=\circ\leftarrow(f_1 b f_2)$, qui contient $b$. Alors $\circ\leftarrow u = (T_0\leftarrow ac)\leftarrow f_3$ et $\circ\leftarrow v = (T_0\leftarrow ca)\leftarrow f_3$. Par Q26, $T_0\leftarrow ac = T_0\leftarrow ca$, donc $\circ\leftarrow u = \circ\leftarrow v$. Par récurrence le long de la chaîne d'adjacences, si $u$ et $v$ sont S-équivalents, alors $\circ\leftarrow u = \circ\leftarrow v$.

### Q28
#### Solution
**(a)** La S-adjacence échange deux lettres (celles de $a$ et $c$) en conservant la longueur et le multiset des lettres : toute la classe $A$ de $w$ est contenue dans $\Sigma^n$, ensemble fini car $\Sigma$ est fini. **A est fini.**

**(b)** Dans une S-adjacence $u=f_1 b f_2\, a c\, f_3 \leftrightarrow v=f_1 b f_2\, c a\, f_3$, l'échange porte sur $a$ et $c$, situés après $b$ : la première lettre (premier caractère de $f_1$ si $f_1\neq\varepsilon$, sinon $b$) est la même pour $u$ et $v$. La première lettre est donc invariante le long des chaînes : **tout mot de $A$ commence par $r$**.

**(c)** Supposons $N(a)\neq\varnothing$. Soit $i_0$ le plus grand indice $i\in\llbracket 1, n-1\rrbracket$ tel qu'il existe $j>i$ avec $a_j<r\leq a_i$. Pour un tel $j$, si $j>i_0+1$, alors $a_{i_0+1}<r$ (sinon $(i_0+1, j)\in N(a)$, contredisant la maximalité de $i_0$) ; donc $(i_0, i_0+1)\in N(a)$. Comme $j\leq n-1$, on a $i_0\leq n-2$ : **il existe $k=i_0\in\llbracket 1, n-2\rrbracket$ tel que $(k,k+1)\in N(a)$**.

**(d)** Supposons $N(a)=\varnothing$. Alors il n'existe pas $i<j$ avec $a_j<r\leq a_i$ : dès qu'un indice $i\geq 1$ vérifie $a_i\geq r$, tous les indices $j>i$ vérifient $a_j\geq r$. Soit $p$ le premier indice $\geq 1$ tel que $a_p\geq r$ (ou $p=n$ s'il n'existe pas). Alors $a = r\,u\,v$ avec $u=a_1\dots a_{p-1}$ (lettres toutes $<r$) et $v=a_p\dots a_{n-1}$ (lettres toutes $\geq r$).

**(e)** $A$ étant fini (a), choisissons $a\in A$ tel que $|N(a)|$ soit minimal. Si $N(a)\neq\varnothing$, par (c) il existe $k$ avec $a_{k+1}<r\leq a_k$. Soit $a'$ le mot obtenu à partir de $a$ en échangeant $a_k$ et $a_{k+1}$. Comme $a_{k+1}<r\leq a_k$, le couple $(a, a')$ est une S-adjacence (forme $f_1 b f_2\, a c\, f_3$ avec $f_1=\varepsilon$, $b=r=a_0$, $f_2=a_1\dots a_{k-1}$, $a=a_{k+1}$, $c=a_k$) : $a'\in A$. Comparons $N(a')$ et $N(a)$ : les paires $(i,j)$ ne faisant intervenir ni $k$ ni $k+1$ ont même appartenance ; les paires $(i,k)$ de $N(a')$ ($i<k$, $a_i\geq r$) correspondent bijectivement aux paires $(i,k+1)$ de $N(a)$ ; les paires $(k+1,j)$ de $N(a')$ ($j>k+1$, $a_j<r$) correspondent bijectivement aux paires $(k,j)$ de $N(a)$ ; enfin $(k,k+1)\in N(a)$ mais $(k,k+1)\notin N(a')$. Donc $|N(a')| = |N(a)|-1$, ce qui contredit la minimalité de $a$. **Donc $N(a)=\varnothing$**, et par (d) $a = r\,u\,v$ avec les lettres de $u$ strictement inférieures à $r$ et celles de $v$ supérieures ou égales à $r$ ; comme $a\in A$, $a$ est S-équivalent à $w$.

### Q29
#### Solution
Récurrence sur la longueur $n$ de $w$. Si $n=0$, $w=\varepsilon$, $T=\circ$, $w_T=\varepsilon$ et $\varepsilon$ est S-équivalent à lui-même. Si $n\geq 1$, écrivons $w=r\,s$. Par Q28(e), il existe $w'=r\,u\,v$ S-équivalent à $w$, avec les lettres de $u$ toutes $<r$ et celles de $v$ toutes $\geq r$. Par Q27, $\circ\leftarrow w = \circ\leftarrow w'$. Or $\circ\leftarrow(r\,u) = (\circ\leftarrow u,\, r,\, \circ)$ (lettres de $u$ toutes $<r$, lemme de Q24), puis l'insertion de $v$ (lettres $\geq r$) se fait à droite : $T = \circ\leftarrow w' = (\circ\leftarrow u,\, r,\, \circ\leftarrow v)$. Donc $T_g = \circ\leftarrow u$, $T_d = \circ\leftarrow v$ et $w_T = r\, w_{T_g}\, w_{T_d}$. Par hypothèse de récurrence ($u$ et $v$ sont plus courts que $w$) : $u$ est S-équivalent à $w_{T_g}$ et $v$ à $w_{T_d}$. Les S-adjacences se transportent par ajout d'un même préfixe et d'un même suffixe (ils s'absorbent dans $f_1$ et $f_3$), donc $r\,u\,v$ est S-équivalent à $r\,w_{T_g}\,w_{T_d} = w_T$. Par transitivité avec $w \sim_S w'$, on conclut :

$$\boxed{w \sim_S w_T}$$

### Q30
#### Solution
($\Rightarrow$) Si $u\sim_S v$, alors par Q27 $\circ\leftarrow u = \circ\leftarrow v =: T$, donc $u$ et $v$ appartiennent à la même classe sylvestre $Syl(T)=\{w \mid \circ\leftarrow w = T\}$.

($\Leftarrow$) Si $u, v\in Syl(T)$, alors $\circ\leftarrow u = \circ\leftarrow v = T$. Par Q29, $u\sim_S w_T$ et $v\sim_S w_T$ ; par symétrie et transitivité (Q25), $u\sim_S v$.

**Deux mots sont S-équivalents si et seulement si ils appartiennent à une même classe sylvestre.**

**III.3 — Construction de classes sylvestres (Q31–Q35).**

### Q31
#### Solution
Le mélange de `abba` et `ba` est l'ensemble des entrelacements des deux mots (les 15 choix de positions donnent 6 mots distincts) :

$$\boxed{\texttt{abba} \mathbin{\Vert} \texttt{ba} = \{\texttt{ababba},\ \texttt{abbaba},\ \texttt{abbbaa},\ \texttt{bababa},\ \texttt{babbaa},\ \texttt{baabba}\}}$$

### Q32
#### Solution
```ocaml
let rec ajout_lettre a liste =
  match liste with
  | [] -> []
  | w :: suite -> (a :: w) :: ajout_lettre a suite
```

### Q33
#### Solution
```ocaml
let rec shuffle u v =
  match u, v with
  | [], _ -> [v]
  | _, [] -> [u]
  | a :: u', b :: v' ->
      ajout_lettre a (shuffle u' v) @ ajout_lettre b (shuffle u v')
```

### Q34
#### Solution
$L \mathbin{\Vert} M = \bigcup_{u\in L,\, v\in M} (u \mathbin{\Vert} v)$, et $L \mathbin{\Vert} M = \varnothing$ si l'un des deux langages est vide :

```ocaml
let rec shuffle_l l m =
  match l, m with
  | [], _ -> []
  | _, [] -> []
  | u :: suite_l, v :: suite_m ->
      shuffle u v @ shuffle_l [u] suite_m @ shuffle_l suite_l m
```

(chaque appel récursif diminue strictement le nombre total de mots des deux listes, donc la récursion termine).

### Q35
#### Solution
D'après la formule admise $Syl(T) = r \cdot (Syl(T_g) \mathbin{\Vert} Syl(T_d))$ pour $T=(T_g, r, T_d)$, et $Syl(\circ)=\{\varepsilon\}$ :

```ocaml
let rec sylvestre_T t =
  match t with
  | Vide -> [[]]
  | Noeud (g, r, d) ->
      ajout_lettre r (shuffle_l (sylvestre_T g) (sylvestre_T d))
```

## Bilan

- **Partie I (Python)** : `mystere` teste qu'une liste de listes est une partition de $A$ (Q4) ; `classe` (Q5) et `est_nc` (Q6, quatre boucles sur les indices, contraposée de la définition 3). Dénombrement : bijection $NC(A) \to NCE(A\cup\{x\})$ par ajout du nouvel élément maximal à la classe du minimum (Q7 : $C_n=D_{n+1}$), puis décomposition $\Phi_n$ (Q8 : $C_{n+1}=\sum_{k=0}^n C_k C_{n-k}$, nombres de Catalan), calculés par `calcul_C` en $O(n^2)$ (Q9).
- **Partie II (logique)** : satisfiabilité de exemples (Q10), clauses de Horn = au plus un littéral positif (Q11) ; propagation unitaire (Q12 : $\Pi(P)=(x_3\vee x_4)$) ; elle préserve le caractère Horn (Q13) et la satisfiabilité (Q14) ; critère final (Q18) : une formule de Horn $P$ est non satisfiable si et seulement si la clause vide $()$ apparaît dans $\Pi(P)$ — le problème Horn-Sat est décidable.
- **Partie III (OCaml)** : insertion lettre/mot (Q20–Q21), lecture préfixe (Q22–Q23 : $w_T=\texttt{sylvestre}$ pour la figure 4), et $T$ est l'ABR associé à $w_T$ (Q24, lemme d'insertion à gauche/droite de la racine + récurrence) ; la S-équivalence est une relation d'équivalence (Q25) qui commute à l'ABR (Q26–Q27 : $T\leftarrow ac = T\leftarrow ca$ si $T$ contient $b$, $a<b\leq c$) ; Q28–Q30 : $w\sim_S w_T$, et les classes de S-équivalence sont exactement les classes sylvestres ; construction par mélange (Q31–Q35 : `ajout_lettre`, `shuffle`, `shuffle_l`, `sylvestre_T` avec $Syl(T)=r\cdot(Syl(T_g)\mathbin{\Vert}Syl(T_d))$).
- **Limites** : figures 1–4 du sujet extraites en images ; la figure 4 a été lue sur le rendu ASCII du texte (réponse `sylvestre`) ; aucune donnée inventée.
