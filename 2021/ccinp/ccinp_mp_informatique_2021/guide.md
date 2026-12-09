# CCINP MP — Informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve d'informatique mutualisée CCINP / E3A-Polyttech, filière MP, session 2021 : **4 heures**, calculatrices interdites, sujet de 11 pages, **trois parties indépendantes** et **35 questions** au total. Deux langages sont imposés : **Python** en partie I, **OCaml** en partie III.

**Découpage et notions mobilisées**

- **Partie I — Partitions non croisées (Q1–Q9, Python)** : combinatoire élémentaire. Après des exemples (Q1–Q3) et des fonctions de test sur les représentations par listes (Q4–Q6), on compte les partitions non croisées : $C_n$ (Q7–Q8) vaut le nombre de Catalan, et on écrit `calcul_C` (Q9). Notions : listes Python, boucles imbriquées, bijections et dénombrement.
- **Partie II — Logique et Horn-Sat (Q10–Q18)** : calcul propositionnel (formules, CNF, interprétations, évaluation), clauses de Horn, propagation unitaire. La partie aboutit au critère de satisfiabilité (Q18) : le problème Horn-Sat est décidable. Notions : tables de vérité, satisfiabilité, preuve par récurrence.
- **Partie III — Classes sylvestres (Q19–Q35, OCaml)** : arbres binaires de recherche, insertion (Q19–Q21), lecture préfixe (Q22–Q24), relation de S-équivalence sur les mots (Q25–Q30), puis produit de mélange et construction des classes sylvestres (Q31–Q35). Notions : type récursif `arbre`, listes chaînées `char list`, fonctions récursives, récurrence structurelle.

**Difficulté et gestion du temps** : 4 h pour 35 questions, soit environ 7 minutes par question en moyenne. Les parties étant indépendantes, on peut commencer par celle que l'on préfère. La partie II est la plus rapide et la plus sûre (Q10–Q12 sont immédiates, Q13–Q18 sont des enchaînements de définitions) ; les questions de code (Q5–Q6, Q9, Q20–Q23, Q32–Q35) se rédigent directement au brouillon. Les preuves à soigner sont Q7–Q8 (bijections), Q14 (double implication), Q24, Q26 et surtout Q28 (cinq sous-questions en chaîne). **Questions abordables à ne pas manquer** : Q1–Q5, Q9–Q12, Q15–Q17, Q19–Q23, Q25, Q31–Q35.

**Limite de la source** : les figures 1 à 4 du sujet sont des images dans le PDF ; l'extraction texte n'en donne qu'un rendu ASCII partiel (figures 3 et 4 lisibles). La figure 4 (Q22) a été lue sur ce rendu ASCII ; aucune valeur non déductible du texte n'est inventée.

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
> Appliquer la définition 1 à chaque ensemble (disjonction des blocs, réunion égale à l'ensemble de départ) ; un élément présent dans deux blocs disqualifie P2, et une réunion incomplète disqualifie P3.

> [!INDICATION]
> Pour le caractère non croisé de P1 et P4, chercher un quadruplet a<b<c<d avec Cl(a)=Cl(c) et Cl(b)=Cl(d) dans deux classes distinctes.

#### Solution
1. $P_1$ est une **partition** de $\llbracket 5\rrbracket$, mais croisée : $(1,2,3,4)$ vérifie $\mathrm{Cl}(1)=\mathrm{Cl}(3)$ et $\mathrm{Cl}(2)=\mathrm{Cl}(4)$ avec des classes distinctes.
2. $P_2$ n'est **pas une partition** ($1$ dans deux blocs).
3. $P_3$ n'est **pas une partition** (écriture invalide ; réunion $\{1,2,3,4\}\neq\llbracket 5\rrbracket$).
4. $P_4$ est une **partition**, et elle est **non croisée** : si $\mathrm{Cl}(a)=\mathrm{Cl}(c)$ et $\mathrm{Cl}(b)=\mathrm{Cl}(d)$ avec $a<b<c<d$, la classe $\{2,3\}$ ne peut jouer que pour $(b,d)=(2,3)$, ce qui exige $a=1$, $c\in\{4,5\}$ puis $d>c$ avec $\mathrm{Cl}(d)=\{2,3\}$, impossible ; et deux éléments de $\{1,4,5\}$ ne peuvent être $a$ et $c$ sans $d$ convenable.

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
> Pour décider si une partition est non croisée, on teste la contraposée : deux classes distinctes telles que $a<c$ dans l'une et $b<d$ dans l'autre avec $a<b<c<d$. Sur un petit ensemble, on énumère les quadruplets possibles.

### Q4
> [!INDICATION]
> Lire le code de `mystere` ligne à ligne : que provoque chaque `return False`, et que teste le `return` final ?

#### Solution
`mystere(P)` renvoie `True` si et seulement si $P$ est une partition de $A$ : blocs non vides, éléments dans $A$, chaque élément apparaissant au plus une fois (tableau `L` rempli via `A.index`), et tous les éléments de $A$ couverts (`not (False in L)`).

1. `mystere([[1,3],[1,5],[2,4]])` = `False` (1 apparaît deux fois) ;
2. `mystere([[1,3,4],[2]])` = `False` (5 absent) ;
3. `mystere([[1,3,5],[2,4]])` = `True` ;
4. `mystere([[],[1,2,3,4,5]])` = `False` (bloc vide).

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
> Compléter le `...` par la contraposée de la définition 3, en appelant `classe` (Q5) sur les éléments A[i], A[j], A[k], A[l] ; A étant triée, a<b<c<d équivaut à i<j<k<l.

> [!INDICATION]
> La partition est croisée si Cl(a)=Cl(c) et Cl(b)=Cl(d) mais Cl(a)≠Cl(b) : renvoyer False dans ce cas, True sinon.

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
> Construire une bijection entre les partitions non croisées d'un ensemble A à n éléments et les partitions non croisées emboîtées d'un ensemble A' à n+1 éléments : poser A' = A ∪ {x} avec x supérieur à tous les éléments de A, et placer x dans une classe bien choisie de P.

> [!INDICATION]
> Pour que la partition image soit emboîtée, il faut que x soit dans la classe du minimum de A. Vérifier ensuite que le non-croisement est conservé (distinguer selon que le quadruplet contient x ou non) et que l'application est bijective (l'inverse retire x de sa classe).

#### Solution
Soit $A$ fini de cardinal $n$, $m=\min A$, et $A'=A\cup\{x\}$ avec $x>\max A$. Définissons $\Phi(P)$ en ajoutant $x$ à la classe de $m$.

- $\Phi(P)$ est une partition de $A'$, **emboîtée** car $\mathrm{Cl}'(m)=\mathrm{Cl}'(x)$.
- **Non croisement** : si $a<b<c<d$ dans $A'$ avec $\mathrm{Cl}'(a)=\mathrm{Cl}'(c)$, $\mathrm{Cl}'(b)=\mathrm{Cl}'(d)$ non toutes égales, alors $x$ ne peut être que $d$ (c'est le maximum). On a alors $b\in\mathrm{Cl}_P(m)$. Si $a=m$, tous les éléments sont dans $\mathrm{Cl}'(m)=\mathrm{Cl}'(x)$, contradiction. Si $a\neq m$, le quadruplet $(m,a,b,c)$ de $A$ vérifie $\mathrm{Cl}_P(m)=\mathrm{Cl}_P(b)$ et $\mathrm{Cl}_P(a)=\mathrm{Cl}_P(c)$ ; $P$ non croisée force l'égalité des quatre classes, contradiction.
- **Bijection** : l'inverse de $\Phi$ retire $x$ de sa classe ; le résultat est une partition de $A$, non croisée (un croisement persisterait dans $A'$).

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
$\Phi_n$ bijective de $\bigcup_{i=1}^{n+1} NCE(\llbracket i\rrbracket)\times NC(\llbracket i+1,n+1\rrbracket)$ sur $NC(\llbracket n+1\rrbracket)$. Le domaine a pour cardinal :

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

Cette partie construit la décidabilité du problème Horn-Sat. **Rappel de cours** : une clause disjonctive est une disjonction de littéraux (variable $x$ ou négation $\neg x$) ; la clause vide $()$ vaut $F$ dans toute interprétation, et la CNF vide $\varnothing$ vaut $V$. Une **clause de Horn** a au plus un littéral positif. L'évaluation $[P]_I$ est définie par récurrence (définition 11). La **propagation unitaire** sur une clause unitaire $(x)$ supprime les clauses contenant $x$ et les occurrences de $\neg x$.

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
$P_1$ contient $(x\vee y)$, à deux littéraux positifs → **pas de Horn**. $P_2$, $P_3=()$ (zéro positif) et $P_4$ (au plus un positif par clause) sont des formules de Horn. **Réponse : $P_2$, $P_3$, $P_4$.**

### Q12
> [!INDICATION]
> Appliquer la définition 13 itérativement : à chaque clause unitaire trouvée (x1), puis (¬x2), puis (x5), supprimer les clauses contenant le littéral et les occurrences du littéral opposé.

> [!PIEGE]
> Une clause unitaire négative (¬x2) supprime les clauses contenant ¬x2 et retire les occurrences de x2 (et non de ¬x2).

#### Solution
$(x_1)$ fixe $x_1=V$ : on obtient $(x_3\vee x_4)\wedge(\neg x_2)\wedge(\neg x_2\vee x_3)\wedge(x_3\vee\neg x_4\vee x_5)\wedge(x_2\vee x_5)$. Puis $(\neg x_2)$ fixe $x_2=F$ : il reste $(x_3\vee x_4)\wedge(x_3\vee\neg x_4\vee x_5)\wedge(x_5)$. Puis $(x_5)$ : il reste :

$$\boxed{\Pi(P) = (x_3 \vee x_4)}$$

### Q13
> [!INDICATION]
> Une étape de propagation ne fait que supprimer des clauses entières et des littéraux négatifs dans les autres : que devient le nombre de littéraux positifs d'une clause de Horn ?

#### Solution
Toute clause de $P'$ est une sous-clause d'une clause de $P$ (on n'a retiré que des $\neg x$) : si $P$ est de Horn, chaque clause de $P'$ a au plus un littéral positif. Le nombre total de littéraux diminue strictement à chaque étape, donc l'itération termine ; par récurrence, **$\Pi(P)$ est une formule de Horn**.

### Q14
> [!INDICATION]
> Sens direct : si I satisfait P et (x) est une clause unitaire de P, alors I(x)=V ; les clauses supprimées sont vraies sous I, et retirer un littéral faux (¬x) ne change pas la valeur des autres.

> [!INDICATION]
> Sens réciproque : si J satisfait P' (obtenue à partir de P par propagation sur (x)), définir I comme J avec I(x)=V et revérifier chaque clause de P.

#### Solution
($\Rightarrow$) Soit $[P]_I=V$ et $P'$ le résultat d'une étape sur $(x)$ : $I(x)=V$, les clauses contenant $x$ sont vraies, et dans les autres, $\neg x$ est faux donc sa suppression ne change pas la valeur : $[P']_I=V$. En itérant, $[\Pi(P)]_I=V$.

($\Leftarrow$) Si $[P']_J=V$ avec $P'$ obtenue à partir de $P$ par propagation sur $(x)$, posons $I=J$ sauf $I(x)=V$. Les clauses de $P$ contenant $x$ sont vraies sous $I$ ; pour $C=D\vee\neg x$, $[D]_I=[D]_J=V$ donc $[C]_I=V$. D'où $[P]_I=V$.

$$\boxed{P \text{ satisfiable} \iff \Pi(P) \text{ satisfiable}}$$

> [!METHODE]
> La propagation unitaire préserve la satisfiabilité : c'est le cœur de l'algorithme de décision de Horn-Sat. L'astuce du sens réciproque est de **relever** l'interprétation en fixant à V la variable de la clause unitaire.

### Q15
> [!INDICATION]
> Si () ∈ Π(P), que vaut [Π(P)]I pour toute I ? Conclure avec Q14.

#### Solution
$[\Pi(P)]_I=F$ pour toute $I$ (la clause vide vaut $F$). Si $P$ était satisfiable, $\Pi(P)$ le serait (Q14), contradiction. **P n'est pas satisfiable.**

### Q16
> [!INDICATION]
> Distinguer deux cas : C a exactement un littéral positif x (et alors au moins un négatif, car C ≠ (x)), ou C n'a que des littéraux négatifs (et alors au moins un, car C ≠ ()). Dans chaque cas, construire une interprétation qui rend tous les littéraux négatifs vrais, et x vrai si besoin.

#### Solution
- Si $C = x \vee \neg y_1 \vee \dots \vee \neg y_k$ avec $k\geq 1$ : $I(x)=V$, $I(y_i)=F$ satisfait $C$.
- Si $C = \neg x_1 \vee \dots \vee \neg x_k$ avec $k\geq 1$ : l'interprétation « tout à $F$ » satisfait $C$.

**Dans les deux cas, C est satisfiable.**

### Q17
> [!INDICATION]
> Essayer l'interprétation I0 « toutes les variables à F » : examiner chaque clause de P (Horn, non vide, non unitaire positive) et montrer qu'elle contient au moins un littéral négatif.

#### Solution
Pour chaque clause $C_i$ de $P$ : si elle n'a pas de littéral positif, tous ses littéraux sont négatifs, vrais sous $I_0$ ; si elle a un seul littéral positif $x$, comme $C_i\neq(x)$ elle contient au moins un littéral négatif, vrai sous $I_0$. Donc $[C_i]_{I_0}=V$ pour tout $i$ : $[P]_{I_0}=V$, **P est satisfiable**.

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
> (a) La S-adjacence échange deux lettres : longueur et multiset conservés ; A ⊂ Σ^n avec Σ fini. (b) Dans u = f1 b f2 a c f3 ↔ v = f1 b f2 c a f3, la première lettre ne change pas (l'échange porte sur a et c, après b).

> [!INDICATION]
> (c) Prendre l'indice i maximal tel que r ≤ a_i avec un j > i convenable ; examiner a_{i+1} pour trouver une paire adjacente. (d) N(a)=∅ signifie qu'aucun indice i avec a_i ≥ r n'est suivi d'un j avec a_j < r : les positions « ≥ r » forment un suffixe. (e) Choisir a minimisant |N(a)| ; si N(a)≠∅, la paire (k,k+1) de (c) donne une S-adjacence (car a_{k+1} < r ≤ a_k) vers un mot a' ; comparer |N(a')| et |N(a)| paire par paire.

> [!PIEGE]
> N(a) est indicé sur ⟦1, n−1⟧ : la position 0 (la lettre r) est exclue. Dans (e), le mot a' échange a_k et a_{k+1} ; les paires (i,k) de N(a') correspondent aux paires (i,k+1) de N(a), et (k,k+1) disparaît : |N(a')| = |N(a)| − 1.

#### Solution
**(a)** La S-adjacence échange $a$ et $c$ en conservant longueur et multiset : $A\subseteq\Sigma^n$, fini car $\Sigma$ fini. **A est fini.**

**(b)** La première lettre de $f_1 b f_2\, a c\, f_3$ et de $f_1 b f_2\, c a\, f_3$ est la même : **tout mot de $A$ commence par $r$**.

**(c)** Soit $i_0$ le plus grand $i$ tel qu'il existe $j>i$ avec $a_j<r\leq a_i$. Si $j>i_0+1$, alors $a_{i_0+1}<r$ (maximalité de $i_0$), donc $(i_0,i_0+1)\in N(a)$ ; et $i_0\leq n-2$ car $j\leq n-1$. **Il existe $k=i_0\in\llbracket 1,n-2\rrbracket$ avec $(k,k+1)\in N(a)$.**

**(d)** Si $N(a)=\varnothing$, aucun $i<j$ ne vérifie $a_j<r\leq a_i$ : dès que $a_i\geq r$ (i≥1), tous les $j>i$ vérifient $a_j\geq r$. Soit $p$ le premier indice $\geq 1$ avec $a_p\geq r$ (ou $p=n$) : $a=r\,u\,v$ avec $u=a_1\dots a_{p-1}$ (lettres $<r$) et $v=a_p\dots a_{n-1}$ (lettres $\geq r$).

**(e)** Choisissons $a\in A$ minimisant $|N(a)|$ (possible par (a)). Si $N(a)\neq\varnothing$, soit $k$ donné par (c) : $a_{k+1}<r\leq a_k$. Le mot $a'$ obtenu en échangeant $a_k$ et $a_{k+1}$ est S-adjacent à $a$ (forme $f_1 b f_2\, a c\, f_3$ avec $b=r=a_0$, $a=a_{k+1}$, $c=a_k$), donc $a'\in A$. Les paires hors de $\{k,k+1\}$ ont même appartenance à $N(a)$ et $N(a')$ ; $(i,k)\in N(a') \iff (i,k+1)\in N(a)$ pour $i<k$ ; $(k+1,j)\in N(a') \iff (k,j)\in N(a)$ pour $j>k+1$ ; enfin $(k,k+1)\in N(a)$ mais pas dans $N(a')$. Donc $|N(a')|=|N(a)|-1$, contradiction. **Donc $N(a)=\varnothing$**, et par (d) $a=r\,u\,v$ avec $u$ à lettres $<r$ et $v$ à lettres $\geq r$ ; $a\in A$ est S-équivalent à $w$.

### Q29
> [!INDICATION]
> Récurrence sur la longueur de w. Au rang n≥1, utiliser Q28(e) pour remplacer w par un S-équivalent w' = r u v (u à lettres < r, v à lettres ≥ r), puis Q27 pour identifier ◦←w = ◦←w'.

> [!INDICATION]
> Montrer que ◦←(r u v) = (◦←u, r, ◦←v) (lemme de Q24 : u part à gauche, v à droite), donc wT = r·w_{Tg}·w_{Td} ; conclure avec l'hypothèse de récurrence sur u et v et le fait que les S-adjacences se transportent par préfixe/suffixe communs.

#### Solution
Si $n=0$, $w=\varepsilon$ et $w_T=\varepsilon$. Si $n\geq 1$, Q28(e) donne $w'=r\,u\,v\sim_S w$ avec lettres de $u$ $<r$ et de $v$ $\geq r$. Par Q27, $T=\circ\leftarrow w=\circ\leftarrow w'$. Par le lemme de Q24, $\circ\leftarrow(r\,u)=(\circ\leftarrow u, r, \circ)$, puis $v$ s'insère à droite : $T=(\circ\leftarrow u, r, \circ\leftarrow v)$, donc $T_g=\circ\leftarrow u$, $T_d=\circ\leftarrow v$ et $w_T=r\,w_{T_g}\,w_{T_d}$. Par HR, $u\sim_S w_{T_g}$ et $v\sim_S w_{T_d}$ ; les S-adjacences se transportent par préfixe $r$ et suffixe communs, donc $r\,u\,v \sim_S r\,w_{T_g}\,w_{T_d}=w_T$. Par transitivité, $w\sim_S w_T$.

$$\boxed{w \sim_S w_T}$$

### Q30
> [!INDICATION]
> Double implication : (⇒) utiliser Q27 ; (⇐) si u et v ont le même ABR T, appliquer Q29 à u et à v (ils sont S-équivalents à wT) et conclure par symétrie/transitivité (Q25).

#### Solution
($\Rightarrow$) $u\sim_S v$ ⇒ $\circ\leftarrow u=\circ\leftarrow v=:T$ (Q27) ⇒ $u,v\in Syl(T)$.

($\Leftarrow$) Si $u,v\in Syl(T)$, alors par Q29 $u\sim_S w_T$ et $v\sim_S w_T$, donc $u\sim_S v$ (Q25).

**Deux mots sont S-équivalents si et seulement si ils appartiennent à une même classe sylvestre.**

**III.3 — Construction de classes sylvestres (Q31–Q35).**

### Q31
> [!INDICATION]
> Le mélange u ⊔ v est l'ensemble des entrelacements : choisir les positions des 4 lettres de l'un des deux mots dans le mot final (les autres positions reçoivent l'autre mot, dans l'ordre) ; éliminer les doublons.

#### Solution
Les 15 choix de positions de `abba` dans un mot de 6 lettres donnent 6 mots distincts :

$$\boxed{\texttt{abba} \mathbin{\Vert} \texttt{ba} = \{\texttt{ababba},\ \texttt{abbaba},\ \texttt{abbbaa},\ \texttt{bababa},\ \texttt{babbaa},\ \texttt{baabba}\}}$$

### Q32
> [!INDICATION]
> C'est un map récursif : sur [] renvoyer [], sur w::suite renvoyer (a::w) suivi du résultat sur suite.

#### Solution
```ocaml
let rec ajout_lettre a liste =
  match liste with
  | [] -> []
  | w :: suite -> (a :: w) :: ajout_lettre a suite
```

### Q33
> [!INDICATION]
> Traduire la définition 21 : cas v=ε → [u], cas u=ε → [v], cas général u=a::u', v=b::v' → les mots commençant par a (ajout_lettre a (shuffle u' v)) concaténés à ceux commençant par b (ajout_lettre b (shuffle u v')).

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
> L ⊔ M = ⋃_{u∈L, v∈M} (u ⊔ v) : cas l=[] ou m=[] → [] (langage vide), sinon décomposer sur la tête de l et la tête de m en appelant shuffle sur le couple (u,v) et en poursuivant la récursion.

> [!PIEGE]
> Ne pas confondre le langage vide ∅ (liste []) et {ε} (liste [[]]) : ∅ ⊔ M = ∅, mais {ε} ⊔ M = M.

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
> Utiliser la formule admise Syl(T) = r·(Syl(Tg) ⊔ Syl(Td)) pour T = Noeud(g, r, d), et Syl(◦) = {ε} : il suffit de préfixer par r (ajout_lettre) tous les mots du mélange des deux classes sylvestres des sous-arbres.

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

- **Partie I** : tester la définition 3 par contraposée sur les quadruplets (Q1–Q3, Q6) ; bijection « ajouter un élément maximal dans la classe du minimum » pour $C_n=D_{n+1}$ (Q7) ; décomposition d'une partition non croisée selon la classe de 1 pour la récurrence de Catalan (Q8) ; mémoïsation en Python (Q9).
- **Partie II** : exhiber une interprétation pour la satisfiabilité (Q10) ; compter les littéraux positifs pour reconnaître Horn (Q11) ; itérer la propagation unitaire (Q12) ; chaîne Q13→Q14→Q15→Q17→Q18 donnant le critère $() \in \Pi(P)$ (Horn-Sat décidable).
- **Partie III** : insertion dans un ABR (r ≤ a à droite) et traduction fidèle en OCaml (Q19–Q21) ; lecture préfixe (Q22–Q23) ; lemme de passage à travers la racine + récurrence structurelle pour $T = \circ\leftarrow w_T$ (Q24) ; S-équivalence = relation d'équivalence (Q25), commutation à l'ABR via $T\leftarrow ac = T\leftarrow ca$ (Q26–Q27) ; argument de minimalité sur $N(a)$ (Q28) ; $w\sim_S w_T$ (Q29) et classes sylvestres = classes de S-équivalence (Q30) ; construction par mélange (Q31–Q35).

**Prérequis à revoir** : listes Python et boucles imbriquées ; calcul propositionnel (CNF, évaluation, satisfiabilité) ; récurrence et bijections en combinatoire ; OCaml (types récursifs, listes chaînées, `match`, récursion structurelle) ; arbres binaires de recherche.

**Questions classiques transposables** : Q3 (dénombrement de petites partitions non croisées), Q6 (test par quadruplets), Q7–Q9 (Catalan), Q12 (propagation unitaire sur un exemple), Q17 (interprétation tout-à-F), Q19/Q22 (construction d'ABR et préfixe), Q26 (commutation d'insertions adjacentes), Q31 (shuffle d'un exemple), Q33–Q35 (fonctions récursives sur listes/ ABR).

**Limites** : les figures 1–4 du sujet sont des images dans le PDF ; seule la figure 4 (Q22) a été utilisée, lue sur le rendu ASCII de l'extraction texte (réponse `sylvestre`) ; aucune valeur non déductible du texte n'a été inventée.
