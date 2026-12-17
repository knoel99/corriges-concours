# CCINP MP — Informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/26fb12481a044a4300e04e6bb9ca42a8baf76576#diff-9123e55c02b0bfc198969e65b65e09c036bec34d5eaf9d65def2341e00298276) |

## Présentation du sujet

Épreuve d'informatique mutualisée CCINP / e3a-Polytech, filière MP, session 2021 : **4 heures**, calculatrices interdites, sujet de 11 pages, **trois parties indépendantes** et **35 questions** au total. Deux langages sont imposés : **Python** en partie I, **OCaml** en partie III.

**Découpage et notions mobilisées**

- **Partie I — Partitions non croisées (Q1–Q9, Python)** : combinatoire élémentaire. Après des exemples (Q1–Q3) et des fonctions de test sur les représentations par listes (Q4–Q6), on compte les partitions non croisées : $C_n$ (Q7–Q8) vaut le nombre de Catalan, et on écrit `calcul_C` (Q9). Notions : listes Python, boucles imbriquées, bijections et dénombrement.
- **Partie II — Logique et Horn-Sat (Q10–Q18)** : calcul propositionnel (formules, CNF, interprétations, évaluation), clauses de Horn, propagation unitaire. La partie aboutit au critère de satisfiabilité (Q18) : le problème Horn-Sat est décidable. Notions : tables de vérité, satisfiabilité, preuve par récurrence.
- **Partie III — Classes sylvestres (Q19–Q35, OCaml)** : arbres binaires de recherche, insertion (Q19–Q21), lecture préfixe (Q22–Q24), relation de S-équivalence sur les mots (Q25–Q30), puis produit de mélange et construction des classes sylvestres (Q31–Q35). Notions : type récursif `arbre`, listes chaînées `char list`, fonctions récursives, récurrence structurelle.

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 7 minutes par question en moyenne. Les parties étant indépendantes, on peut commencer par celle que l'on préfère. La partie II est la plus rapide et la plus sûre (Q10–Q12 sont immédiates, Q13–Q18 sont des enchaînements de définitions) ; les questions de code (Q5–Q6, Q9, Q20–Q21, Q23, Q32–Q35) se rédigent directement au brouillon. Les preuves à soigner sont Q7–Q8 (bijections), Q14 (double implication), Q24, Q26 et surtout Q28 (cinq sous-questions en chaîne). **Questions abordables à ne pas manquer** : Q1–Q5, Q9–Q12, Q15–Q17, Q19–Q23, Q25, Q31–Q35.

## Partie I — Étude des partitions non croisées

Cette partie introduit les partitions non croisées (définition 3 : deux classes distinctes ne peuvent pas « s'entrecroiser » sur un quadruplet $a<b<c<d$), les représente en Python par des listes de listes croissantes triées, puis compte ces partitions. **Rappel de cours** : une partition de $A$ est un ensemble de parties non vides, deux à deux disjointes, de réunion $A$ ; la classe $\mathrm{Cl}(i)$ est l'unique bloc contenant $i$. En Python, `x in liste` teste l'appartenance, et `A.index(a)` renvoie l'indice de `a` dans `A`.

**I.1 — Exemples et fonctions élémentaires (Q1–Q6).**

### Q1
> [!INDICATION]
> Commencer par vérifier les trois axiomes de la définition 1 pour P et Q, puis appliquer la définition 3 : quelles sont les classes à plus d'un élément ?

> [!INDICATION]
> Pour P, un quadruplet croisant devrait utiliser les paires (1,7) ou une paire de {3,4,5} : écrire les inégalités a<b<c<d dans chaque cas. Pour Q, chercher un quadruplet formé de deux paires de classes distinctes.

#### Solution
$P = \{\{1,7\},\{2\},\{3,4,5\},\{6\}\}$ vérifie les trois conditions de la définition 1 (blocs non vides, deux à deux disjoints, réunion $\llbracket 7\rrbracket$) : c'est une partition de $\llbracket 7 \rrbracket$. Soit $(a,b,c,d)$ avec $a<b<c<d$, $\mathrm{Cl}(a)=\mathrm{Cl}(c)$ et $\mathrm{Cl}(b)=\mathrm{Cl}(d)$. Si $(a,c)=(1,7)$, alors $1<b<7<d$ est impossible. Si $a,c\in\{3,4,5\}$, alors $b$ (strictement entre $a$ et $c$) est dans $\{3,4,5\}$, donc $\mathrm{Cl}(b)=\mathrm{Cl}(a)=\mathrm{Cl}(c)$, et $d>c$ avec $\mathrm{Cl}(d)=\mathrm{Cl}(b)$ force $d$ dans la même classe : les quatre classes sont égales. **P est non croisée.**

$Q = \{\{1,6\},\{2\},\{3,4,5,7\}\}$ est une partition de $\llbracket 7\rrbracket$, mais $(a,b,c,d)=(1,3,6,7)$ vérifie $a<b<c<d$, $\mathrm{Cl}(a)=\mathrm{Cl}(c)=\{1,6\}$, $\mathrm{Cl}(b)=\mathrm{Cl}(d)=\{3,4,5,7\}$ avec $\mathrm{Cl}(a)\neq\mathrm{Cl}(b)$ : **Q n'est pas non croisée.**

### Q2
> [!INDICATION]
> Vérifier que les blocs sont non vides et que chaque entier de $\llbracket 5\rrbracket$ appartient à un et un seul bloc.

> [!INDICATION]
> Pour chaque partition, chercher un quadruplet $a<b<c<d$ dont les éléments alternent entre deux classes distinctes.

#### Solution
**Réponse** : $P_1$ et $P_4$ sont des partitions de $\llbracket 5\rrbracket$ ; seule $P_4$ est non croisée.

### Q3
> [!INDICATION]
> Lister toutes les partitions de $\llbracket 4\rrbracket$ par type (un bloc, 3+1, 2+2, 2+1+1, 1+1+1+1), puis éliminer celles qui contiennent un croisement.

> [!INDICATION]
> Sur 4 éléments, le seul quadruplet a<b<c<d est (1,2,3,4) : un croisement exige Cl(1)=Cl(3) et Cl(2)=Cl(4) dans deux classes distinctes.

#### Solution
Il y a $B_4=15$ partitions de $\llbracket 4\rrbracket$ ; une seule est croisée, $\{\{1,3\},\{2,4\}\}$. Les 14 partitions non croisées de $\llbracket 4\rrbracket$ sont :

- $\{\{1,2,3,4\}\}$ ;
- $\{\{1,2,3\},\{4\}\}$, $\{\{1,2,4\},\{3\}\}$, $\{\{1,3,4\},\{2\}\}$, $\{\{2,3,4\},\{1\}\}$ ;
- $\{\{1,2\},\{3,4\}\}$, $\{\{1,4\},\{2,3\}\}$ ;
- $\{\{1,2\},\{3\},\{4\}\}$, $\{\{1,3\},\{2\},\{4\}\}$, $\{\{1,4\},\{2\},\{3\}\}$, $\{\{2,3\},\{1\},\{4\}\}$, $\{\{2,4\},\{1\},\{3\}\}$, $\{\{3,4\},\{1\},\{2\}\}$ ;
- $\{\{1\},\{2\},\{3\},\{4\}\}$.

On retrouve $C_4=14$.

> [!METHODE]
> Pour décider si une partition est non croisée, on cherche un contre-exemple à la définition 3 : deux classes distinctes telles que $a<c$ dans l'une et $b<d$ dans l'autre avec $a<b<c<d$. Sur un petit ensemble, on énumère les quadruplets possibles.

### Q4
> [!INDICATION]
> Lire le code de `mystere` ligne à ligne : que provoque chaque `return False`, et que teste le `return` final ?

#### Solution
1. `mystere([[1,3],[1,5],[2,4]])` = `False` ;
2. `mystere([[1,3,4],[2]])` = `False` ;
3. `mystere([[1,3,5],[2,4]])` = `True` ;
4. `mystere([[],[1,2,3,4,5]])` = `False`.

### Q5
> [!INDICATION]
> Parcourir les blocs de P et renvoyer le premier qui contient i ; l'unicité du bloc vient de la définition 1.

#### Solution
```python
def classe(P, i):
    for bloc in P:
        if i in bloc:
            return bloc
    return []
```

### Q6
> [!INDICATION]
> Chercher un contre-exemple à la définition 3 en appelant `classe` (Q5) sur les éléments `A[i]`, `A[j]`, `A[k]`, `A[l]`. L'ordre des indices est celui des éléments.

> [!INDICATION]
> Un seul contre-exemple suffit pour renvoyer `False`. À quel moment peut-on être sûr de pouvoir renvoyer `True` ?

#### Solution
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

> [!METHODE]
> Tester une propriété universelle sur les quadruplets se fait par boucles imbriquées sur les indices (la liste A étant triée, l'ordre des indices est l'ordre des valeurs) et un `return False` dès qu'un contre-exemple est trouvé.

**I.2 — Nombre de partitions non croisées (Q7–Q9).** On note $C_n=|NC(A)|$ pour $|A|=n$, et $D_n=|NCE(A)|$ pour les partitions non croisées **emboîtées** (minimum et maximum dans la même classe).

### Q7
> [!INDICATION]
> Traiter d'abord l'ensemble vide. Pour $n\geq 1$, construire une bijection entre les partitions non croisées d'un ensemble A à n éléments et les partitions non croisées emboîtées d'un ensemble A' à n+1 éléments : poser A' = A ∪ {x} avec x supérieur à tous les éléments de A, et placer x dans une classe bien choisie de P.

> [!INDICATION]
> Pour que la partition image soit emboîtée, il faut que x soit dans la classe du minimum de A. Vérifier ensuite que le non-croisement est conservé (distinguer selon que le quadruplet contient x ou non) et que l'application est bijective (l'inverse retire x de sa classe).

#### Solution
Pour $n=0$, on a $C_0=1$ par convention et $D_1=1$ car l'unique partition d'un singleton est emboîtée.

Supposons désormais $n\geq 1$. Soit $A$ fini de cardinal $n$, $m=\min A$, et $A'=A\cup\{x\}$ avec $x>\max A$. Pour $P\in NC(A)$, définissons $\Phi(P)$ en ajoutant $x$ à la classe de $m$.

- $\Phi(P)$ est une partition de $A'$, **emboîtée** car $\mathrm{Cl}'(m)=\mathrm{Cl}'(x)$.
- **Non-croisement.** Deux éléments de $A$ sont dans le même bloc de $\Phi(P)$ si et seulement s'ils étaient dans le même bloc de $P$. Un croisement $a<b<c<d$ entre deux blocs distincts devrait donc faire intervenir $x$, nécessairement en position $d$.

  Alors $b$ appartient au bloc de $m$, tandis que $a$ et $c$ sont dans un autre bloc. En particulier, $a\neq m$. Le quadruplet $m<a<b<c$ formerait donc un croisement dans $P$, ce qui est impossible.
- **Bijection** : l'inverse de $\Phi$ retire $x$ de sa classe, qui contient encore $m$ par emboîtement ; le résultat est une partition de $A$, non croisée (un croisement persisterait dans $A'$).

Donc $|NC(A)|=|NCE(A')|$, soit :

$$\boxed{C_n = D_{n+1}}$$

> [!METHODE]
> Pour montrer une égalité de cardinaux entre deux familles combinatoires, exhiber une bijection explicite et prouver qu'elle est bien définie, injective et surjective — ici « ajouter le nouvel élément maximal dans la classe du minimum ».

### Q8
> [!INDICATION]
> Compter le cardinal du domaine de $\Phi_n$ : réunion disjointe sur i, produit de cardinaux ; un ensemble de k éléments a $C_k$ partitions non croisées.

> [!INDICATION]
> Exprimer $D_i$ à l'aide de $C_{i-1}$ grâce à Q7, puis poser $k=i-1$ pour faire apparaître la somme demandée.

#### Solution
$\Phi_n$ est bijective de $\bigcup_{i=1}^{n+1} NCE(\llbracket i\rrbracket)\times NC(\llbracket i+1,n+1\rrbracket)$ sur $NC(\llbracket n+1\rrbracket)$. La réunion est disjointe car le plus grand entier couvert par la première partition est $i$. Le second ensemble à partitionner a $n+1-i$ éléments. Le domaine a pour cardinal :

$$\sum_{i=1}^{n+1} D_i \, C_{n+1-i}$$

puis, avec $D_i=C_{i-1}$ (Q7) et $k=i-1$ :

$$\boxed{C_{n+1} = \sum_{k=0}^{n} C_k \, C_{n-k}}$$

### Q9
> [!INDICATION]
> Utiliser la récurrence de Q8 avec la convention $C_0=1$, en mémorisant les valeurs déjà calculées dans une liste pour éviter les appels récursifs.

> [!PIEGE]
> Ne pas oublier l'initialisation $C_0=1$ ; la récurrence donne $C_m$ à partir des $C_k$ pour $k<m$ (penser à l'indice $m-1-k$).

#### Solution
```python
def calcul_C(n):
    C = [1]                        # C[0] = 1
    for m in range(1, n + 1):
        s = 0
        for k in range(m):
            s = s + C[k] * C[m - 1 - k]
        C.append(s)
    return C[n]
```

Complexité $O(n^2)$. Valeurs : $C_0=1$, $C_1=1$, $C_2=2$, $C_3=5$, $C_4=14$ — ce sont les **nombres de Catalan**.

## Partie II — Logique et étude du problème Horn-Sat

Cette partie construit la décidabilité du problème Horn-Sat. **Rappel de cours** : une clause disjonctive est une disjonction de littéraux (variable $x$ ou négation $\neg x$) ; la clause vide $()$ vaut $F$ dans toute interprétation, et la CNF vide $\varnothing$ vaut $V$. Une **clause de Horn** a au plus un littéral positif. L'évaluation $[P]_I$ est définie par récurrence (définition 11). La **propagation unitaire** sur une clause unitaire $(\ell)$ supprime les clauses contenant $\ell$ et, dans les autres, toutes les occurrences du littéral opposé $\bar\ell$. Si $\ell=\neg x$, on a donc $\bar\ell=x$.

### Q10
> [!INDICATION]
> Pour montrer la satisfiabilité, exhiber une interprétation et vérifier chaque clause ; commencer par les clauses les plus courtes (unitaires ou binaires). Pour P3, utiliser la convention $[()]_I=F$.

#### Solution
1. $P_1$ : $I(x)=V$, $I(y)=F$ convient → **satisfiable**.
2. $P_2$ : les clauses unitaires imposent $x=V$ et $z=V$, puis $\neg x\vee\neg y$ impose $y=F$ ; tout est satisfait → **satisfiable**.
3. $P_3=()$ : $[()]_I=F$ pour toute $I$ → **non satisfiable**.
4. $P_4$ : $I(x)=I(y)=I(z)=I(t)=V$ convient → **satisfiable**.

### Q11
> [!INDICATION]
> Compter les littéraux positifs de chaque clause des formules de Q10 et appliquer la définition de clause de Horn.

#### Solution
**Les formules de Horn sont $P_2$, $P_3$ et $P_4$.**

### Q12
> [!INDICATION]
> Partir de $(x_1)$ et repérer la nouvelle clause unitaire après chaque simplification. Poursuivre tant qu'il en reste une.

> [!PIEGE]
> Si la clause unitaire est négative, par exemple $(\neg x_2)$, supprimer les clauses contenant $\neg x_2$ et retirer $x_2$ des autres.

#### Solution
$(x_1)$ fixe $x_1=V$ : on obtient $(x_3\vee x_4)\wedge(\neg x_2)\wedge(\neg x_2\vee x_3)\wedge(x_3\vee\neg x_4\vee x_5)\wedge(x_2\vee x_5)$. Puis $(\neg x_2)$ fixe $x_2=F$ : il reste $(x_3\vee x_4)\wedge(x_3\vee\neg x_4\vee x_5)\wedge(x_5)$. Puis $(x_5)$ : il reste :

$$\boxed{\Pi(P) = (x_3 \vee x_4)}$$

### Q13
> [!INDICATION]
> Quand on retire des littéraux d'une clause, son nombre de littéraux positifs peut-il augmenter ?

#### Solution
Après propagation de $(\ell)$, toute clause de $P'$ provient d'une clause de $P$ par suppression des occurrences de $\bar\ell$. Si $P$ est de Horn, chaque clause de $P'$ a donc au plus un littéral positif. Le nombre total de littéraux diminue strictement à chaque étape, donc l'itération termine ; par récurrence, **$\Pi(P)$ est une formule de Horn**.

### Q14
> [!INDICATION]
> Dans le sens direct, quelle valeur prend le littéral unitaire sous toute interprétation qui satisfait $P$ ? En déduire la valeur de son opposé.

> [!INDICATION]
> Dans le sens réciproque, prolonger une interprétation qui satisfait $P'$ à toutes les variables de $P$. Quelle variable faut-il fixer pour satisfaire les clauses supprimées ?

#### Solution
Soit $P'$ obtenue en propageant une clause unitaire $(\ell)$ de $P$.

($\Rightarrow$) Si $I$ satisfait $P$, alors $\ell$ est vrai et $\bar\ell$ est faux sous $I$. Retirer toutes les occurrences de $\bar\ell$ des clauses conservées ne change donc pas leur valeur. La restriction de $I$ aux variables de $P'$ satisfait $P'$.

($\Leftarrow$) Si $J$ satisfait $P'$, prolongeons cette interprétation à toutes les variables de $P$. La variable de $\ell$ a disparu de $P'$. On la fixe de façon à rendre $\ell$ vrai et on donne une valeur arbitraire aux autres variables disparues. Les clauses supprimées sont vraies puisqu'elles contiennent $\ell$. Les autres le sont également, car chacune contient tous les littéraux d'une clause de $P'$ satisfaite par $J$.

En appliquant cette équivalence à chaque étape de propagation, on obtient

$$\boxed{P \text{ satisfiable} \iff \Pi(P) \text{ satisfiable}}$$

> [!METHODE]
> Pour remonter une propagation, il faut rendre vrai le **littéral** unitaire. La variable correspondante prend donc la valeur $F$ si le littéral est négatif.

### Q15
> [!INDICATION]
> Si () ∈ Π(P), que vaut [Π(P)]I pour toute I ? Conclure avec Q14.

#### Solution
$[\Pi(P)]_I=F$ pour toute $I$ (la clause vide vaut $F$). Si $P$ était satisfiable, $\Pi(P)$ le serait (Q14), contradiction. **P n'est pas satisfiable.**

### Q16
> [!INDICATION]
> Quel type de littéral doit apparaître dans une clause de Horn non vide qui n'est pas une clause unitaire positive ? Un seul littéral vrai suffit pour satisfaire la clause.

#### Solution
- Si $C=x\vee\neg y_1\vee\dots\vee\neg y_k$ avec $k\geq 1$, attribuer $F$ à toutes les variables rend $\neg y_1$ vrai, même si $y_1=x$.
- Si $C = \neg x_1 \vee \dots \vee \neg x_k$ avec $k\geq 1$ : l'interprétation « tout à $F$ » satisfait $C$.

**Dans les deux cas, C est satisfiable.**

### Q17
> [!INDICATION]
> Chercher une même interprétation qui rende vrai un littéral de chaque clause en reprenant l'argument de Q16.

#### Solution
Soit $I_0$ l'interprétation qui attribue $F$ à toutes les variables de $P$. Chaque clause $C_i$ est non vide. Si elle n'a pas de littéral positif, tous ses littéraux sont négatifs, vrais sous $I_0$ ; si elle a un seul littéral positif $x$, comme $C_i\neq(x)$ elle contient au moins un littéral négatif, vrai sous $I_0$. Donc $[C_i]_{I_0}=V$ pour tout $i$ : $[P]_{I_0}=V$, **P est satisfiable**.

> [!METHODE]
> Pour une formule de Horn sans clause unitaire positive ni clause vide, l'interprétation « tout à F » satisfait toujours la formule : c'est le témoin canonique de satisfiabilité.

### Q18
> [!INDICATION]
> Sens réciproque (() ∈ Π(P) ⇒ P non satisfiable) : Q15. Sens direct : raisonner par l'absurde — si () ∉ Π(P), appliquer Q13 (Horn), Q17 (satisfiable) et Q14 pour aboutir à une contradiction.

#### Solution
($\Leftarrow$) $()\in\Pi(P)$ ⇒ $P$ non satisfiable (Q15).

($\Rightarrow$) Si $P$ non satisfiable et $()\notin\Pi(P)$ : $\Pi(P)$ est unique, sans clause vide, de Horn (Q13), sans clause unitaire donc sans clause unitaire positive ; par Q17 elle est satisfiable, donc par Q14 $P$ serait satisfiable : contradiction. Donc $()\in\Pi(P)$.

$$\boxed{P \text{ non satisfiable} \iff () \in \Pi(P)}$$

## Partie III — Étude des classes sylvestres

Cette partie caractérise la **classe sylvestre** $Syl(T)$ d'un ABR $T$ (ensemble des mots qui redonnent $T$ par insertion dans l'arbre vide) : ce sont exactement les classes de la relation de S-équivalence, et on en donne une construction par produit de mélange. **Rappel de cours OCaml** : le type `type 'a arbre = Vide | Noeud of 'a arbre * 'a * 'a arbre` ; les mots sont des `char list` ; `::` est le cons, `@` la concaténation, `[]` le mot vide ; `match ... with` est la disjonction de cas. **Rappel ABR** : dans un ABR, tout le sous-arbre gauche est $<$ racine $r$ et tout le sous-arbre droit est $\geq r$ ; l'insertion de $a$ va à droite si $r\leq a$, à gauche si $r>a$ (les égalités vont à droite).

**III.1 — Algorithme d'insertion dans un arbre binaire (Q19–Q24).**

### Q19
> [!INDICATION]
> Insérer les lettres de « fantastique » une à une dans l'arbre vide, en appliquant la règle de la définition 16 à chaque nœud.

> [!PIEGE]
> Les égalités vont à droite (r ≤ a ⇒ droite) : le second « a » et le second « t » ne vont pas à gauche.

#### Solution
```text
f
├── gauche : a
│            └── droit : a
│                         └── droit : e
└── droit : n
             ├── gauche : i
             └── droit : t
                          ├── gauche : s
                          │            └── gauche : q
                          └── droit : t
                                       └── droit : u
```

### Q20
> [!INDICATION]
> Traduire la définition 16 en OCaml : deux cas pour t (Vide, Noeud), et dans le second cas la comparaison r <= a décide du sous-arbre modifié.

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
> [!INDICATION]
> Définition 16, cas du mot : w = ε ne change rien ; w = a::v insère a puis le reste v. Utiliser insertion_lettre.

#### Solution
```ocaml
let rec insertion_mot w t =
  match w with
  | [] -> t
  | a :: v -> insertion_mot v (insertion_lettre a t)
```

### Q22
> [!INDICATION]
> La lecture préfixe (définition 18) lit la racine, puis le sous-arbre gauche, puis le sous-arbre droit ; l'appliquer à la figure 4 en commençant par la racine s.

#### Solution
L'arbre de la figure 4 est :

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

Lecture préfixe : $s$, puis $y,l,v$, puis $e$, puis $s,t$, puis $r,e$ :

$$\boxed{w_T = \texttt{sylvestre}}$$

### Q23
> [!INDICATION]
> Traduire la définition 18 : Vide donne [], et Noeud(g, r, d) donne r suivi du préfixe de g puis du préfixe de d (penser à @).

#### Solution
```ocaml
let rec prefixe t =
  match t with
  | Vide -> []
  | Noeud (g, r, d) -> r :: (prefixe g) @ (prefixe d)
```

### Q24
> [!INDICATION]
> Prouver par récurrence structurelle sur T. Lemme auxiliaire utile : si toutes les lettres de w sont < r (resp. ≥ r), alors insérer w dans (Tg, r, Td) ne modifie que Tg (resp. Td).

> [!INDICATION]
> Appliquer le lemme à wT = r·wg·wd : les lettres de wg viennent de Tg (donc < r), celles de wd de Td (donc ≥ r), et conclure avec les hypothèses de récurrence sur Tg et Td.

#### Solution
Lemme : si toutes les lettres de $w$ sont $<r$, alors $(T_g,r,T_d)\leftarrow w = (T_g\leftarrow w, r, T_d)$ ; si elles sont toutes $\geq r$, alors $(T_g,r,T_d)\leftarrow w = (T_g, r, T_d\leftarrow w)$ (récurrence sur $w$ : chaque insertion compare à $r$ et descend dans le bon sous-arbre).

Récurrence sur $T$ : si $T=\circ$, $w_T=\varepsilon$ et $\circ\leftarrow\varepsilon=\circ$. Si $T=(T_g,r,T_d)$, $w_T = r\,w_g\,w_d$. On a $\circ\leftarrow r = (\circ,r,\circ)$ ; les lettres de $w_g$ sont $<r$, donc par le lemme $(\circ,r,\circ)\leftarrow w_g = (\circ\leftarrow w_g, r, \circ) = (T_g, r, \circ)$ (HR sur $T_g$) ; les lettres de $w_d$ sont $\geq r$, donc $(T_g,r,\circ)\leftarrow w_d = (T_g, r, \circ\leftarrow w_d) = (T_g, r, T_d) = T$ (HR sur $T_d$). **Conclusion : $T$ est l'ABR associé à $w_T$.**

> [!METHODE]
> Pour « reconstruire » un arbre à partir d'un mot, le réflexe est la récurrence structurelle sur l'arbre, avec un lemme de « passage à travers la racine » quand toutes les lettres vont du même côté.

**III.2 — Une relation d'équivalence sur les mots (Q25–Q30).**

### Q25
> [!INDICATION]
> Vérifier les trois propriétés d'une relation d'équivalence : réflexivité (chaîne de longueur 0), symétrie (la définition de la S-adjacence est symétrique), transitivité (concaténer deux chaînes).

#### Solution
- **Réflexivité** : $n=0$, $w_0=u=v$.
- **Symétrie** : si $u=w_0\sim\dots\sim w_n=v$, alors $v=w_n\sim\dots\sim w_0=u$ (la S-adjacence est symétrique).
- **Transitivité** : concaténation des chaînes de $u$ à $v$ et de $v$ à $w$.

**C'est une relation d'équivalence sur $\Sigma^*$.**

### Q26
> [!INDICATION]
> Récurrence sur le nombre de nœuds de T. Distinguer selon la position de b par rapport à la racine r : r = b, r > b (b dans le sous-arbre gauche) ou r < b (b dans le sous-arbre droit).

> [!INDICATION]
> Dans chaque cas, déterminer le chemin de a et de c (gauche/droite) grâce à a<b≤c : si a et c vont du même côté, appliquer l'hypothèse de récurrence à ce sous-arbre ; sinon ils se placent de part et d'autre de la racine et les deux arbres sont manifestement égaux.

#### Solution
*Initialisation* : $T=(\circ,b,\circ)$ ; $T\leftarrow ac = ((\circ,a,\circ),b,(\circ,c,\circ)) = T\leftarrow ca$ (a<b va à gauche, c≥b va à droite, dans les deux ordres).

*Hérédité* : $T=(T_g,r,T_d)$, $b\in T$.

- Si $r=b$ : $a$ à gauche, $c$ à droite dans les deux ordres → $T\leftarrow ac = (T_g\leftarrow a, b, T_d\leftarrow c) = T\leftarrow ca$.
- Si $r>b$ ($b\in T_g$) : si $c<r$, $a$ et $c$ vont tous deux à gauche, et l'HR sur $T_g$ conclut ; si $c\geq r$, $a$ à gauche et $c$ à droite dans les deux ordres.
- Si $r<b$ ($b\in T_d$) : si $a\geq r$, $a$ et $c$ vont tous deux à droite, et l'HR sur $T_d$ conclut ; si $a<r$, $a$ à gauche et $c$ à droite dans les deux ordres.

$$\boxed{T \leftarrow ac = T \leftarrow ca}$$

> [!PIEGE]
> Le cas délicat est r < b avec a ≥ r : a et c partent tous deux à droite, et il faut l'hypothèse de récurrence sur Td. Ne pas oublier que c ≥ b > r dans ce cas.

### Q27
> [!INDICATION]
> Montrer d'abord que la S-adjacence préserve l'ABR : poser T0 = ◦←(f1 b f2) (qui contient b) et appliquer Q26 à T0, puis insérer f3. Conclure par récurrence le long de la chaîne d'adjacences.

#### Solution
Si $u=f_1 b f_2\, a c\, f_3$ et $v=f_1 b f_2\, c a\, f_3$ avec $a<b\leq c$, alors $\circ\leftarrow u = (T_0\leftarrow ac)\leftarrow f_3$ et $\circ\leftarrow v = (T_0\leftarrow ca)\leftarrow f_3$ avec $T_0=\circ\leftarrow(f_1 b f_2)$ contenant $b$. Par Q26, $T_0\leftarrow ac = T_0\leftarrow ca$, donc $\circ\leftarrow u = \circ\leftarrow v$. Par récurrence le long de la chaîne, $u\sim_S v$ implique $\circ\leftarrow u = \circ\leftarrow v$.

### Q28
> [!INDICATION]
> (a) Que devient la longueur d'un mot lors d'un échange ? (b) Repérer la lettre $b$ de la définition 19 par rapport aux deux lettres échangées.

> [!INDICATION]
> (c) Choisir une paire de $N(a)$ dont le premier indice $i$ est maximal et examiner $a_{i+1}$. (d) Si $N(a)$ est vide, quelles lettres peuvent suivre une lettre $a_i\geq r$ d'indice $i\geq 1$ ? (e) Utiliser $r$ comme témoin pour échanger les lettres de la paire adjacente trouvée en (c). Comparer les nombres de paires avant et après l'échange.

> [!PIEGE]
> Les deux indices d'une paire de $N(a)$ sont dans $\llbracket 1,n-1\rrbracket$. La position $0$ est exclue. En (e), penser à toutes les paires qui font intervenir $k$ ou $k+1$.

#### Solution
**(a)** La S-adjacence échange deux lettres en conservant la longueur : $A\subseteq\Sigma^n$, fini car $\Sigma$ fini. **A est fini.**

**(b)** La première lettre de $f_1 b f_2\, a c\, f_3$ et de $f_1 b f_2\, c a\, f_3$ est la même : **tout mot de $A$ commence par $r$**.

**(c)** Supposons $N(a)\neq\varnothing$. Choisissons $(i_0,j)\in N(a)$ avec $i_0$ maximal. Si $j=i_0+1$, la paire convient déjà. Sinon, $a_{i_0+1}\geq r$ entraînerait $(i_0+1,j)\in N(a)$, ce qui contredirait la maximalité de $i_0$.

Dans les deux cas, $a_{i_0+1}<r\leq a_{i_0}$. Ainsi **$k=i_0$ convient**, avec $1\leq k\leq n-2$ puisque $i_0<j\leq n-1$.

**(d)** Si $N(a)=\varnothing$, aucun couple d'indices $1\leq i<j\leq n-1$ ne vérifie $a_j<r\leq a_i$ : dès que $a_i\geq r$ ($i\geq 1$), tous les $j>i$ vérifient $a_j\geq r$. Soit $p$ le premier indice $\geq 1$ avec $a_p\geq r$ (ou $p=n$) : $a=r\,u\,v$ avec $u=a_1\dots a_{p-1}$ (lettres $<r$) et $v=a_p\dots a_{n-1}$ (lettres $\geq r$).

**(e)** Choisissons $a\in A$ minimisant $|N(a)|$ (possible par (a)). Si $N(a)\neq\varnothing$, soit $k$ donné par (c) : $a_{k+1}<r\leq a_k$. Soit $a'$ le mot obtenu en échangeant $a_k$ et $a_{k+1}$.

Posons $\alpha=a_{k+1}$ et $c=a_k$. Comme $\alpha<r\leq c$, la lettre initiale $r$ joue le rôle de $b$ dans la définition 19. L'échange de $c\alpha$ en $\alpha c$ est donc une S-adjacence et $a'\in A$.

Les paires hors de $\{k,k+1\}$ ont même appartenance à $N(a)$ et $N(a')$ ; $(i,k)\in N(a') \iff (i,k+1)\in N(a)$ pour $i<k$ ; $(k+1,j)\in N(a') \iff (k,j)\in N(a)$ pour $j>k+1$ ; enfin $(k,k+1)\in N(a)$ mais pas dans $N(a')$. Donc $|N(a')|=|N(a)|-1$, contradiction. **Donc $N(a)=\varnothing$**, et par (d) $a=r\,u\,v$ avec $u$ à lettres $<r$ et $v$ à lettres $\geq r$ ; $a\in A$ est S-équivalent à $w$.

### Q29
> [!INDICATION]
> Récurrence sur la longueur de w. Au rang n≥1, utiliser Q28(e) pour remplacer w par un S-équivalent w' = r u v (u à lettres < r, v à lettres ≥ r), puis Q27 pour identifier ◦←w = ◦←w'.

> [!INDICATION]
> Identifier les deux sous-arbres à l'aide du lemme de Q24. Pour réunir les deux hypothèses de récurrence, examiner l'effet d'un préfixe et d'un suffixe communs sur la définition 19.

#### Solution
Raisonnons par récurrence forte sur la longueur $n$ de $w$. Si $n=0$, $w=\varepsilon$ et $w_T=\varepsilon$. Si $n\geq 1$, Q28(e) donne $w'=r\,u\,v\sim_S w$ avec lettres de $u$ $<r$ et de $v$ $\geq r$. Par Q27, $T=\circ\leftarrow w=\circ\leftarrow w'$. Par le lemme de Q24, $\circ\leftarrow(r\,u)=(\circ\leftarrow u, r, \circ)$, puis $v$ s'insère à droite : $T=(\circ\leftarrow u, r, \circ\leftarrow v)$, donc $T_g=\circ\leftarrow u$, $T_d=\circ\leftarrow v$ et $w_T=r\,w_{T_g}\,w_{T_d}$.

Comme $u$ et $v$ sont plus courts que $w$, l'hypothèse de récurrence donne $u\sim_S w_{T_g}$ et $v\sim_S w_{T_d}$. Ajouter à deux mots le même préfixe et le même suffixe préserve chaque S-adjacence, donc la S-équivalence. En effet, il suffit d'allonger $f_1$ et $f_3$ dans la définition 19. On peut ainsi remplacer d'abord $u$, puis $v$ dans le mot obtenu en Q28.

$$r\,u\,v \sim_S r\,w_{T_g}\,v \sim_S r\,w_{T_g}\,w_{T_d}=w_T.$$

Par symétrie et transitivité, on conclut

$$\boxed{w \sim_S w_T}$$

### Q30
> [!INDICATION]
> Double implication : (⇒) utiliser Q27 ; (⇐) si u et v ont le même ABR T, appliquer Q29 à u et à v (ils sont S-équivalents à wT) et conclure par symétrie/transitivité (Q25).

#### Solution
($\Rightarrow$) $u\sim_S v$ ⇒ $\circ\leftarrow u=\circ\leftarrow v=:T$ (Q27) ⇒ $u,v\in Syl(T)$.

($\Leftarrow$) Si $u,v\in Syl(T)$, alors par Q29 $u\sim_S w_T$ et $v\sim_S w_T$, donc $u\sim_S v$ (Q25).

**Deux mots sont S-équivalents si et seulement s'ils appartiennent à une même classe sylvestre.**

**III.3 — Construction de classes sylvestres (Q31–Q35).**

### Q31
> [!INDICATION]
> Le mélange $u \mathbin{\sqcup\!\sqcup} v$ est l'ensemble des entrelacements : choisir les positions des quatre lettres de `abba` dans le mot final (les autres positions reçoivent l'autre mot, dans l'ordre) ; éliminer les doublons.

#### Solution
$$\boxed{\texttt{abba} \mathbin{\sqcup\!\sqcup} \texttt{ba} = \{\texttt{ababba},\ \texttt{abbaba},\ \texttt{abbbaa},\ \texttt{bababa},\ \texttt{babbaa},\ \texttt{baabba}\}}$$

### Q32
> [!INDICATION]
> Raisonner sur la liste des mots. Comment construire le premier mot du résultat, puis traiter le reste de la liste ?

#### Solution
```ocaml
let rec ajout_lettre a liste =
  match liste with
  | [] -> []
  | w :: suite -> (a :: w) :: ajout_lettre a suite
```

### Q33
> [!INDICATION]
> Traiter les cas où l'un des mots est vide. Sinon, distinguer les deux origines possibles de la première lettre du mélange. Quelle liste faut-il raccourcir dans chaque appel récursif ?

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
> [!INDICATION]
> Utiliser $L \mathbin{\sqcup\!\sqcup} M = \bigcup_{u\in L,\,v\in M} (u \mathbin{\sqcup\!\sqcup} v)$. Si les deux listes sont non vides, isoler le couple de leurs premiers mots. Comment répartir les couples restants entre deux appels récursifs ?

> [!PIEGE]
> Distinguer le langage vide $\varnothing$ (`[]`) du langage $\{\varepsilon\}$ (`[[]]`). Le premier donne un mélange vide avec tout langage $M$, le second redonne $M$.

#### Solution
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
> [!INDICATION]
> Utiliser la formule admise $Syl(T)=r\cdot(Syl(T_g) \mathbin{\sqcup\!\sqcup} Syl(T_d))$ et le cas de base $Syl(\circ)=\{\varepsilon\}$. Quelles fonctions des questions précédentes réalisent les deux opérations ?

#### Solution
```ocaml
let rec sylvestre_T t =
  match t with
  | Vide -> [[]]
  | Noeud (g, r, d) ->
      ajout_lettre r (shuffle_l (sylvestre_T g) (sylvestre_T d))
```

## Bilan

**Méthodes à retenir**

- **Partie I** : chercher un quadruplet qui contredit la définition 3 (Q1–Q3, Q6) ; bijection « ajouter un élément maximal dans la classe du minimum » pour $C_n=D_{n+1}$ (Q7) ; décomposition d'une partition non croisée selon la classe de 1 pour la récurrence de Catalan (Q8) ; mémoïsation en Python (Q9).
- **Partie II** : exhiber une interprétation pour la satisfiabilité (Q10) ; compter les littéraux positifs pour reconnaître Horn (Q11) ; itérer la propagation unitaire (Q12). Pour le critère de Q18, Q15 prouve que la présence de $()$ dans $\Pi(P)$ entraîne l'insatisfiabilité de $P$. En l'absence de clause vide, Q13 et Q17 donnent la satisfiabilité de $\Pi(P)$, puis Q14 celle de $P$.
- **Partie III** : insertion dans un ABR (r ≤ a à droite) et traduction fidèle en OCaml (Q19–Q21) ; lecture préfixe (Q22–Q23) ; lemme de passage à travers la racine + récurrence structurelle pour $T = \circ\leftarrow w_T$ (Q24) ; S-équivalence = relation d'équivalence (Q25), conservation de l'ABR associé grâce à $T\leftarrow ac = T\leftarrow ca$ (Q26–Q27) ; argument de minimalité sur $N(a)$ (Q28) ; $w\sim_S w_T$ (Q29) et classes sylvestres = classes de S-équivalence (Q30) ; construction par mélange (Q31–Q35).

**Prérequis à revoir** : listes Python et boucles imbriquées ; calcul propositionnel (CNF, évaluation, satisfiabilité) ; récurrence et bijections en combinatoire ; OCaml (types récursifs, listes chaînées, `match`, récursion structurelle) ; arbres binaires de recherche.

**Questions classiques transposables** : Q3 (dénombrement de petites partitions non croisées), Q6 (test par quadruplets), Q7–Q9 (Catalan), Q12 (propagation unitaire sur un exemple), Q17 (interprétation tout-à-F), Q19/Q22 (construction d'ABR et préfixe), Q26 (commutation d'insertions adjacentes), Q31 (shuffle d'un exemple), Q33–Q35 (fonctions récursives sur listes/ ABR).
