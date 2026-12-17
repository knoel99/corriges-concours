# CCINP TSI — Informatique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c915cf00dfabe0c37beb65cf1b2fa96e662b830b#diff-cd237922e5a7926f3de34b648275974b32d5524080995c14048576cbe1f56bda) |

## Présentation du sujet

Épreuve d'informatique de la filière TSI, durée 3 heures, calculatrices interdites. Le sujet comporte **deux parties indépendantes** et **28 questions** (Q1 à Q28). Thème de la partie I : l'**optimisation du chargement d'un camion** d'une entreprise de livraison — un problème de sac à dos 0/1 : un exemple chiffré traité à la main (I.1), une méthode gloutonne par ratios (I.2), une méthode récursive exacte (I.3) puis sa mémoïsation (I.4). Thème de la partie II : la **base de données des livraisons** de l'entreprise (clé primaire, requêtes SQL avec jointures, Q21–Q24) et le **codage binaire** des identifiants clients sur 8 bits (Q25–Q28).

- **Partie I — Optimisation du chargement** (Q1–Q20) : énumération sur un petit exemple (Q1–Q3), listes et fonctions simples (Q4–Q5), tri par insertion et complexité (Q6–Q9), limites de la méthode intuitive (Q10) et tri parallèle (Q11–Q13), récursivité exacte (Q14–Q18), mémoïsation (Q19–Q20).
- **Partie II — Données liées aux livraisons** (Q21–Q28) : modèle relationnel et clé primaire (Q21), requêtes SQL avec jointures (Q22–Q24), codage binaire et conversion décimale (Q25–Q28).

Notions mobilisées : listes et parcours en Python, tri par insertion et calcul de complexité, récursivité et mémoïsation introduite par le sujet, bases de données SQL (`SELECT`, `WHERE`, `JOIN`, `COUNT`), arithmétique binaire (poids des bits, schéma de Horner).

Questions abordables à ne pas laisser passer : Q1–Q5, Q7, Q9, Q12, Q16, Q18–Q19, Q22, Q25, Q28. Questions plus délicates : Q6 (déroulement pas à pas), Q8 (complexités), Q10–Q11 (perte de correspondance puis tri d'indices), Q13 (commentaire sur le glouton), Q15 (terminaison), Q17 et Q20 (compléter du code récursif), Q24 (trois conditions sur les zones), Q26 (trouver deux erreurs), Q27 (Horner). Gestion du temps : environ 1 h 30 par partie, en commençant par I.1, I.2 et les questions SQL simples.

## Partie I — Optimisation du chargement

Rappel de cours : le problème posé est un **sac à dos 0/1** — chaque produit est pris entièrement ou pas du tout. On cherche $I \subseteq \{1, \dots, n\}$ tel que $\sum_{i \in I} p_i \le P_{\max}$ et $\sum_{i \in I} v_i$ soit maximal. En Python, les listes sont indexées à partir de **0** : le produit $i$ de l'énoncé (numérotation 1 à $n$) est `P[i-1]`, `V[i-1]` ; `range(1, n + 1)` parcourt les entiers de 1 à $n$ inclus.

## Sous-partie I.1 — Un exemple

Ici $n = 4$, $P_{\max} = 8$, $P = [3, 2, 1, 4]$, $V = [4, 3, 1, 9]$ ; les trois questions se font à la main, par énumération des cargaisons possibles.

### Q1

> [!INDICATION]
> Pour une cargaison de quatre produits : que vaut la somme des quatre poids, et la contrainte (1) est-elle respectée ?

> [!INDICATION]
> Pour une cargaison d'un produit, puis de deux produits : calculer le meilleur profit possible dans chaque cas, puis exhiber une cargaison admissible de deux, resp. trois, produits qui le dépasse.

#### Solution

- **Quatre produits** : la cargaison $\{1, 2, 3, 4\}$ a un poids total $3 + 2 + 1 + 4 = 10 > P_{\max} = 8$ : elle viole la contrainte (1), elle n'est pas admissible.
- **Un produit** : la meilleure cargaison d'un seul produit est $\{4\}$, de profit $v_4 = 9$. Or $\{3, 4\}$ est admissible ($p_3 + p_4 = 1 + 4 = 5 \le 8$) et rapporte $v_3 + v_4 = 10 > 9$ : aucune cargaison d'un seul produit ne maximise le profit.
- **Deux produits** : les paires admissibles et leurs profits sont $\{1,2\}$ : 7, $\{1,3\}$ : 5, $\{1,4\}$ : 13, $\{2,3\}$ : 4, $\{2,4\}$ : 12, $\{3,4\}$ : 10.

  Le maximum est 13, atteint par $\{1,4\}$. Or le triplet $\{1,3,4\}$ est admissible ($3 + 1 + 4 = 8 \le 8$) et rapporte $4 + 1 + 9 = 14 > 13$ : aucune paire ne maximise le profit.

> [!METHODE]
> Pour montrer qu'une famille de cargaisons ne contient pas l'optimum, il suffit d'exhiber une cargaison admissible (hors de cette famille) de profit strictement supérieur au meilleur profit de la famille.

### Q2

> [!INDICATION]
> Il n'y a que $\binom{4}{3} = 4$ triplets possibles : écrire les quatre sous-ensembles de cardinal 3 de $\{1,2,3,4\}$ et calculer chaque poids total.

> [!INDICATION]
> Ne retenir que les triplets de poids total inférieur ou égal à $P_{\max} = 8$, et calculer le profit de chacun.

#### Solution

| Cargaison | Poids total | Admissible ? | Profit |
|---|---|---|---|
| $\{1,2,3\}$ | $3+2+1 = 6$ | oui | $4+3+1 = 8$ |
| $\{1,2,4\}$ | $3+2+4 = 9$ | non ($9 > 8$) | — |
| $\{1,3,4\}$ | $3+1+4 = 8$ | oui | $4+1+9 = 14$ |
| $\{2,3,4\}$ | $2+1+4 = 7$ | oui | $3+1+9 = 13$ |

Les cargaisons de trois produits respectant le poids maximal sont donc $\{1,2,3\}$ (profit 8), $\{1,3,4\}$ (profit 14) et $\{2,3,4\}$ (profit 13).

### Q3

> [!INDICATION]
> Rassembler tous les profits des cargaisons admissibles recensées en Q1 (un et deux produits) et Q2 (trois produits) ; la cargaison de quatre produits est exclue (Q1).

> [!INDICATION]
> La cargaison optimale est celle de profit maximal parmi ces cargaisons admissibles ; donner son poids et son profit en unités de l'énoncé.

#### Solution

La cargaison vide rapporte 0. Le profit ne dépasse pas 9 pour un produit et 13 pour deux produits (Q1). Les quatre produits ensemble dépassent la capacité. Parmi les triplets admissibles (Q2), seul $I = \{1, 3, 4\}$ atteint 14, pour un poids égal à $P_{\max} = 8$. C'est donc la cargaison optimale.

$$\boxed{\text{profit maximal} = v_1 + v_3 + v_4 = 14 \text{ centaines d'euros, soit } 1\,400\ \text{euros}}$$

## Sous-partie I.2 — Une méthode intuitive pour la résolution du problème

On classe les produits par rentabilité $v_i / p_i$ décroissante, puis on les ajoute un à un dans la cargaison sans dépasser $P_{\max}$.

### Q4

> [!INDICATION]
> Construire une liste vide, puis y ajouter les entiers de 1 à n inclus avec une boucle `for` et `range`.

#### Solution

```python
def ListeProduits(n):
    L = []
    for i in range(1, n + 1):
        L.append(i)
    return L
```

`ListeProduits(4)` renvoie `[1, 2, 3, 4]`. La forme `return list(range(1, n + 1))` convient aussi.

### Q5

> [!INDICATION]
> Parcourir les indices des deux listes (de même longueur) et construire la liste des quotients élément par élément.

#### Solution

```python
def Ratio(P, V):
    R = []
    for i in range(len(P)):
        R.append(V[i] / P[i])
    return R
```

`Ratio(P, V)` renvoie la liste des $v_i / p_i$, dans le même ordre que les produits.

### Q6

> [!INDICATION]
> `range(1, len(L))` avec `len(L) = 4` : combien de valeurs de i, lesquelles ?

> [!INDICATION]
> Dérouler chaque itération à la main : quelle est la valeur de x, quels décalages ont lieu, quelle est la liste à la fin de l'itération ?

#### Solution

La boucle `for i in range(1, len(L))` s'exécute pour $i = 1, 2, 3$ : il y a **3 itérations**.

| Itération $i$ | $x = L[i]$ | `L` à la fin de l'itération |
|---|---|---|
| 1 | 5 | `[3, 5, 2, 1]` (5 ≥ 3 : aucun décalage) |
| 2 | 2 | `[2, 3, 5, 1]` (2 remonte en tête) |
| 3 | 1 | `[1, 2, 3, 5]` (1 remonte en tête) |

### Q7

> [!INDICATION]
> Quelle instruction du corps de `Tri` pose problème sur une chaîne de caractères ? Quelle propriété des chaînes en Python l'interdit ?

> [!INDICATION]
> Et si l'on convertissait la chaîne en liste de caractères : la comparaison `x < L[j-1]` aurait-elle un sens entre chiffres ?

#### Solution

**Non.** Une chaîne est **immuable** en Python. Dès que sa longueur vaut au moins deux, l'affectation `L[j] = L[j-1]` (ligne 7) ou, même sans décalage, `L[j] = x` (ligne 9) provoque une `TypeError`. En revanche, la comparaison `x < L[j-1]` fonctionne entre chiffres, car leurs codes Unicode sont croissants de `'0'` à `'9'`. Sur une **liste de caractères** — `Tri(list(chaine))` — le tri fonctionnerait donc correctement.

> [!PIEGE]
> En Python, chaîne et liste de caractères ne se comportent pas de la même manière pour les affectations par indice : `s[0] = 'a'` échoue, `l[0] = 'a'` fonctionne.

### Q8

> [!INDICATION]
> Reconnaître l'algorithme : à chaque itération, que fait-on de x = L[i] par rapport à la partie gauche de la liste ?

> [!INDICATION]
> Pire cas (liste strictement décroissante) : combien de comparaisons à l'itération i, au total ? Meilleur cas (liste déjà triée) : combien de comparaisons par itération ?

#### Solution

`Tri` est le **tri par insertion**. À l'itération $i$, l'élément $x = L[i]$ est inséré à sa place dans la partie $L[0..i-1]$, déjà triée, par décalages successifs vers la droite.

On compte les comparaisons entre éléments (`x < L[j-1]`). Le test `j > 0` porte sur un indice.

- **Pire cas** (liste strictement décroissante) : à l'itération $i$, $x$ est plus petit que tous ses prédécesseurs. On les compare donc tous à $x$, ce qui donne le maximum de $i$ comparaisons. On effectue au total $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ comparaisons, soit une complexité en $O(n^2)$.
- **Meilleur cas** (liste déjà triée par ordre croissant) : à chaque itération, le test $x < L[i-1]$ est faux dès la première comparaison, soit $n - 1$ comparaisons au total, d'où une complexité en $O(n)$.

> [!METHODE]
> À chaque insertion, compter les comparaisons entre éléments. Quand `j` atteint 0, Python s'arrête au premier test du `and` sans comparer de nouveau les valeurs.
> La notation $O(n)$ indique une borne supérieure proportionnelle à $n$ pour les grandes tailles. Pour $O(n^2)$, la borne est proportionnelle à $n^2$.

### Q9

> [!INDICATION]
> Construire une nouvelle liste en parcourant L de la fin vers le début (dernier indice : len(L) - 1).

#### Solution

```python
def Inverse(L):
    R = []
    for i in range(len(L)):
        R.append(L[len(L) - 1 - i])
    return R
```

`Inverse([1, 5, 3, 4])` renvoie bien `[4, 3, 5, 1]`.

### Q10

> [!INDICATION]
> Appliquer successivement Ratio, puis Tri, puis Inverse à P et V : après `Tri(Ratio(P, V))`, quelles listes ont été modifiées, lesquelles sont inchangées ?

> [!INDICATION]
> Que manque-t-il pour retrouver, à partir d'un ratio trié, le produit (poids et valeur) auquel il correspond ?

#### Solution

`Ratio(P, V)` calcule la liste des ratios, mais `Tri` ne trie **qu'une seule liste de nombres**, et en place : après `Tri(Ratio(P, V))`, les ratios sont triés mais `P` et `V` n'ont pas bougé, et la correspondance entre un ratio trié et le produit auquel il correspond — donc son poids et sa valeur — est perdue. `Inverse` ne fait que renverser une liste, sans réordonner `P` et `V` en parallèle. On ne peut donc pas reconstituer simplement les listes de poids et de valeurs classées par rentabilité avec ces trois seules fonctions : il faut réordonner `P` et `V` **simultanément** selon les ratios.

> [!METHODE]
> Quand plusieurs listes doivent être réordonnées « en parallèle », trier la liste des **indices**, puis reconstruire chaque liste dans ce nouvel ordre.

### Q11

> [!INDICATION]
> Construire la liste des indices I = [0, 1, ..., n-1], trier I par insertion selon les ratios R (comme Tri, mais en comparant R[x] et R[I[j-1]]).

> [!INDICATION]
> Pour obtenir l'ordre décroissant des ratios, utiliser Inverse sur la liste d'indices triés ; puis reconstruire P2 et V2 en parcourant ces indices.

#### Solution

```python
def Tri2(P, V):
    R = Ratio(P, V)
    n = len(P)
    I = []
    for i in range(n):
        I.append(i)
    for i in range(1, n):            # tri par insertion des indices, ratios croissants
        x = I[i]
        j = i
        while j > 0 and R[x] < R[I[j - 1]]:
            I[j] = I[j - 1]
            j = j - 1
        I[j] = x
    I = Inverse(I)                   # ordre décroissant des ratios
    P2 = []
    V2 = []
    for i in I:
        P2.append(P[i])
        V2.append(V[i])
    return P2, V2
```

La fonction renvoie le couple `(P2, V2)` : poids et valeurs triés par ordre décroissant des ratios $v_i / p_i$.

### Q12

> [!INDICATION]
> Avant de tester le poids qu'aurait la cargaison après l'ajout du prochain produit, comment vérifier que ce produit existe encore ?

> [!INDICATION]
> Que faut-il renvoyer à la fin : le poids cumulé ou le profit cumulé ?

#### Solution

```python
def Vmax(P, V, Pmax):
    P2, V2 = Tri2(P, V)
    SP = 0
    SV = 0
    i = 0
    while i < len(P2) and SP + P2[i] <= Pmax:
        SP = SP + P2[i]
        SV = SV + V2[i]
        i = i + 1
    return SV
```

Le test `i < len(P2)` empêche de lire `P2[i]` après le dernier produit. La boucle ajoute chaque produit, dans l'ordre décroissant des ratios, tant que le poids cumulé augmenté du poids du produit suivant ne dépasse pas `Pmax` ; c'est le profit cumulé `SV` qui est renvoyé.

> [!PIEGE]
> Avec `SP <= Pmax` seul, on risque d'ajouter un produit de trop. Avec le test du poids seul, si tous les produits tiennent, la boucle finit par lire `P2[len(P2)]` et provoque une `IndexError`.

### Q13

> [!INDICATION]
> Calculer les quatre ratios $v_i/p_i$, les classer par ordre décroissant, puis en déduire l'ordre des produits et les listes P2, V2 renvoyées par Tri2.

> [!INDICATION]
> Appliquer Vmax : quels produits sont ajoutés avant que le poids cumulé + poids du produit suivant dépasse 8 ? Quel profit obtient-on ? Le comparer à l'optimum de Q3.

#### Solution

Les ratios sont $\left[\frac{4}{3} \approx 1{,}33,\ \frac{3}{2} = 1{,}5,\ \frac{1}{1} = 1,\ \frac{9}{4} = 2{,}25\right]$. Par ordre décroissant : produit 4 (2,25), produit 2 (1,5), produit 1 (1,33), produit 3 (1). Donc `Tri2(P, V)` renvoie $P_2 = [4, 2, 3, 1]$ et $V_2 = [9, 3, 4, 1]$.

Méthode gloutonne : on ajoute le produit 4 (poids cumulé 4, profit 9), puis le produit 2 (poids cumulé 6, profit 12) ; le produit 1, de poids 3, porterait le poids total à $6 + 3 = 9 > 8$ : la boucle du document réponse s'arrête donc avant d'examiner le produit 3.

$$\boxed{\text{profit obtenu par la méthode gloutonne} = 12 \text{ centaines d'euros}}$$

**Commentaire** : $12 < 14$, optimum trouvé en Q3 et atteint par $\{1, 3, 4\}$ : la méthode gloutonne par ratios **n'est pas exacte** pour le problème de sac à dos 0/1.

> [!PIEGE]
> Le squelette de Q12 impose l'arrêt au premier refus. Si l'on sautait le produit 1 pour essayer le produit 3, le profit passerait à $12 + 1 = 13$. Cette variante resterait elle aussi en dessous de l'optimum.

## Sous-partie I.3 — Une méthode récursive

Rappel de cours : une fonction **récursive** s'appelle elle-même sur des arguments « plus petits » ; il faut toujours un **cas de base** qui termine la récursion. Ici $S(i, \omega)$ est la valeur maximale cumulée obtenable avec les $i$ premiers produits dans un camion de capacité $\omega$, avec la relation (3) :

$$
S(i, \omega) = \begin{cases}
0 & \text{si } i = 0 \\
S(i-1, \omega) & \text{si } i > 0 \text{ et } p_i > \omega \\
\max\bigl(S(i-1, \omega),\ v_i + S(i-1, \omega - p_i)\bigr) & \text{si } i > 0 \text{ et } p_i \le \omega
\end{cases}
$$

Attention à l'indexation : le produit $i$ de l'énoncé est `P[i-1]` en Python.

### Q14

> [!INDICATION]
> Cas i = 0 : combien de produits disponibles, quelle valeur maximale ?

> [!INDICATION]
> Si $p_i > \omega$, le produit $i$ peut-il être pris ? Quel sous-problème reste-t-il à résoudre ?

> [!INDICATION]
> Si $p_i \le \omega$, comparer les deux choix possibles. Quelle capacité reste-t-il si l'on prend le produit $i$ et quelle valeur rapporte-t-il ?

#### Solution

- **Cas $i = 0$** : il n'y a aucun produit disponible, la valeur maximale cumulée est 0.
- **Cas $i > 0$ et $p_i > \omega$** : le produit $i$ ne tient pas dans la capacité restante $\omega$ (contrainte de poids) : il est forcément exclu.
  La meilleure valeur avec les $i$ premiers produits est celle obtenue avec les $i - 1$ premiers, soit $S(i-1, \omega)$.
- **Cas $i > 0$ et $p_i \le \omega$** : deux choix sont possibles, disjoints et exhaustifs.
  - Ne pas prendre le produit $i$, d'où la valeur $S(i-1, \omega)$.
  - Le prendre, ce qui rapporte $v_i$ et laisse une capacité $\omega - p_i$ pour les $i - 1$ premiers produits, d'où $v_i + S(i-1, \omega - p_i)$.

  Le meilleur des deux choix est $S(i, \omega)$.

### Q15

> [!INDICATION]
> Dans chaque appel récursif, comment évolue i ? Peut-il augmenter ou stagner ?

> [!INDICATION]
> Combien d'appels peut-on emboîter sur une branche en partant de $i=n$ ? Pourquoi $\omega - p_i$ reste-t-il positif ou nul dans la branche où l'on prend le produit ?

#### Solution

À chaque appel récursif, l'indice $i$ décroît de 1. La capacité reste inchangée ou devient $\omega - p_i \ge 0$ lorsque $p_i \le \omega$.

Sur chaque branche, après au plus $n$ appels récursifs, on atteint le cas de base $i = 0$, qui renvoie 0 sans nouvel appel. Chaque appel engendre au plus deux sous-appels. L'arbre des appels est donc fini et l'algorithme termine.

> [!METHODE]
> Pour prouver la terminaison d'un algorithme récursif : exhiber un « variant » (ici i), entier positif ou nul, qui décroît strictement à chaque appel et bloque sur le cas de base.

### Q16

> [!INDICATION]
> Comment choisir la valeur à renvoyer à l'aide d'un seul test `if`, y compris en cas d'égalité ?

#### Solution

```python
def Max(a, b):
    if a > b:
        return a
    return b
```

### Q17

> [!INDICATION]
> Reprendre les trois cas de la relation (3). Dans le dernier, quelles capacités faut-il transmettre aux deux appels récursifs ?

> [!INDICATION]
> Attention : dans le squelette, le produit i de l'énoncé est P[i-1], V[i-1] (indexation Python à partir de 0).

#### Solution

```python
def recur(P, V, i, w):
    if i == 0:
        return 0
    if P[i - 1] > w:
        return recur(P, V, i - 1, w)
    else:
        return Max(recur(P, V, i - 1, w), V[i - 1] + recur(P, V, i - 1, w - P[i - 1]))
```

### Q18

> [!INDICATION]
> Réutiliser les listes de I.1. Quelles valeurs initiales de `i` et `w` permettent à `recur` de considérer tous les produits et toute la capacité du camion ?

#### Solution

```python
P = [3, 2, 1, 4]
V = [4, 3, 1, 9]
Pmax = 8
print(recur(P, V, len(P), Pmax))    # affiche 14
```

Le résultat est le profit maximal de la sous-partie I.1, soit **14** (centaines d'euros), conforme à Q3.

## Sous-partie I.4 — Amélioration de la méthode récursive

Rappel de cours : la **mémoïsation** consiste à stocker dans un tableau les résultats déjà calculés pour ne pas les recalculer. Un tableau 2D de taille $(n+1) \times (P_{\max}+1)$ se représente en Python par une **liste de listes**.

### Q19

> [!INDICATION]
> Comment créer une liste neuve à chaque itération d'une compréhension pour que les lignes de `Memoire` soient indépendantes ?

#### Solution

```python
Memoire = [[-1] * (Pmax + 1) for i in range(n + 1)]
```

La compréhension externe crée les $n+1$ lignes, et la liste `[-1] * (Pmax + 1)` est recréée à chaque ligne (les lignes sont bien des objets distincts).

> [!PIEGE]
> `Memoire = [[-1] * (Pmax + 1)] * (n + 1)` est faux : toutes les lignes sont le même objet, modifier Memoire[0][0] modifierait toutes les lignes.

### Q20

> [!INDICATION]
> Repérer les deux instructions `return` à compléter. Où trouver le résultat déjà connu ? Où se trouve le résultat une fois le maximum calculé ?

> [!INDICATION]
> Dans le `else`, il manque l'appel récursif pour le cas où l'on écarte le produit, puis le test qui vérifie si la case correspondant à la capacité réduite est encore vide.

#### Solution

Le texte demande une variable globale, tandis que le document réponse et l'appel fourni passent `Memoire` en argument. On suit cette signature. Le paramètre local désigne à chaque appel le même tableau, créé en Q19 et modifié sur place.

```python
def recur2(P, V, i, w, Memoire):
    if i == 0:
        return 0
    if Memoire[i][w] > -1:
        return Memoire[i][w]
    if P[i - 1] > w:
        Memoire[i][w] = recur2(P, V, i - 1, w, Memoire)
        return Memoire[i][w]
    else:
        if Memoire[i - 1][w] == -1:
            Memoire[i - 1][w] = recur2(P, V, i - 1, w, Memoire)
        if Memoire[i - 1][w - P[i - 1]] == -1:
            Memoire[i - 1][w - P[i - 1]] = recur2(P, V, i - 1, w - P[i - 1], Memoire)
    a = max(Memoire[i - 1][w], V[i - 1] + Memoire[i - 1][w - P[i - 1]])
    Memoire[i][w] = a
    return Memoire[i][w]
```

Avec `P = [5, 3, 3, 3]`, `V = [4, 3, 1, 1]`, `Pmax = 8` et `Memoire` de taille 5 × 9, l'appel `recur2(P, V, len(P), Pmax, Memoire)` renvoie bien **7** (par exemple les produits 1 et 2 : poids $5 + 3 = 8 \le 8$, valeur $4 + 3 = 7$).

> [!METHODE]
> Schéma de la mémoïsation : tester d'abord si la case est déjà remplie (valeur ≠ -1), sinon calculer récursivement, stocker dans la case, renvoyer la case.

## Partie II — Données liées aux livraisons conservées par l'entreprise

Rappel de cours — modèle relationnel : une **clé primaire** identifie de façon unique chaque ligne d'une table (aucun doublon possible sur la clé). Schéma de la base : `livraison(date, heure, id_client, id_local)`, `client(id, zone)`, `local(id, zone1, zone2, zone3)`. Syntaxe SQL : `SELECT colonnes FROM table WHERE condition` ; jointure `FROM A JOIN B ON A.cle = B.cle` ; agrégat `COUNT(*)`. Les dates sont des chaînes au format `"jj-mm-aaaa"`.

### Q21

> [!INDICATION]
> Un champ seul peut-il identifier une livraison ? Un même client peut recevoir plusieurs livraisons ; une même date-heure peut correspondre à plusieurs livraisons.

> [!INDICATION]
> Quelle combinaison de champs convient, sous l'hypothèse qu'un client ne reçoit qu'une livraison à un instant donné ?

#### Solution

Aucun champ de `livraison` n'est à lui seul un identifiant unique. Une **clé primaire composée** convient :

$$\boxed{(\texttt{date},\ \texttt{heure},\ \texttt{id\_client})}$$

si un client reçoit au plus une livraison par seconde. Cette unicité n'est pas garantie par l'énoncé. Le triplet `(date, heure, id_local)` supposerait au plus une livraison par local et par seconde. Sans une telle contrainte, on peut ajouter un identifiant unique `id` à chaque livraison.

### Q22

> [!INDICATION]
> Une seule table suffit ; traduire « le 10 janvier 2021 » au format jj-mm-aaaa et filtrer avec WHERE.

#### Solution

Un client peut recevoir plusieurs livraisons dans la journée. `DISTINCT` permet de ne retenir son identifiant qu'une fois.

```sql
SELECT DISTINCT id_client
FROM livraison
WHERE date = '10-01-2021';
```

### Q23

> [!INDICATION]
> Dans quelle table se trouve la zone du client destinataire ? Il faut donc joindre deux tables : sur quelle colonne (identifiant client) ?

> [!INDICATION]
> Ajouter les deux filtres : zone = 5 et date = '02-03-2021' (2 mars 2021 au format jj-mm-aaaa).

#### Solution

```sql
SELECT livraison.date, livraison.heure
FROM livraison
JOIN client ON livraison.id_client = client.id
WHERE client.zone = 5
  AND livraison.date = '02-03-2021';
```

### Q24

> [!INDICATION]
> « Le local ne livre que dans des zones ≤ 10 » se traduit par trois conditions sur zone1, zone2, zone3 de la table local ; il faut joindre livraison et local sur id_local.

> [!INDICATION]
> On veut un nombre de livraisons : quel agrégat, et quelle date (3 février 2021 au format jj-mm-aaaa) ?

#### Solution

```sql
SELECT COUNT(*)
FROM livraison
JOIN local ON livraison.id_local = local.id
WHERE livraison.date = '03-02-2021'
  AND local.zone1 <= 10
  AND local.zone2 <= 10
  AND local.zone3 <= 10;
```

> [!PIEGE]
> « Ne livrent que dans des zones ≤ 10 » exige que **les trois** zones soient ≤ 10 (trois `AND`), pas seulement l'une d'elles ; ne pas confondre avec la zone du client de Q23.

Rappel de cours — arithmétique binaire : un nombre binaire sur 8 bits $b_7 b_6 \dots b_0$ vaut $\sum_{i=0}^{7} b_i \, 2^i$ ; le bit de poids fort est $b_7$ (poids $2^7$), celui de poids faible $b_0$ (poids $2^0$).

### Q25

> [!INDICATION]
> Décomposer 39 en somme de puissances de 2 (méthode des soustractions successives ou division par 2), puis placer les bits sur 8 positions.

#### Solution

$39 = 32 + 4 + 2 + 1 = 2^5 + 2^2 + 2^1 + 2^0$, donc sur 8 bits :

$$\boxed{\texttt{00100111}}$$

(Vérification : l'exemple de l'énoncé, `00010111`, vaut bien $16 + 4 + 2 + 1 = 23$.)

### Q26

> [!INDICATION]
> Première erreur : quel est le type de Bin[i] ? Que fait `Bin[i] * 2**(...)` sur une chaîne, et que provoque le `S + ...` ?

> [!INDICATION]
> Quel exposant doit avoir le dernier bit, celui des unités ? Remplacer `i` par `len(Bin) - 1` à la ligne 6 pour contrôler cet exposant.

#### Solution

Les deux erreurs de la fonction `Identifiant` :

1. **Type** : `Bin[i]` est un caractère (une chaîne d'un seul caractère), pas un entier ; `Bin[i] * 2**(...)` est une répétition de chaîne, et `S + Bin[i]*...` provoque une `TypeError`. Il faut convertir : `int(Bin[i])`.
2. **Exposant** : le bit d'indice $i$ (en partant de 0) a pour poids $2^{\,\text{len}(Bin) - 1 - i}$, et non $2^{\,\text{len}(Bin) - i}$ ; avec l'exposant de l'énoncé, le premier bit aurait le poids $2^8$ au lieu de $2^7$ (tout est décalé d'un rang).

Avec ces corrections, `Identifiant('00010111')` renvoie bien 23 ($16 + 4 + 2 + 1$).

### Q27

> [!INDICATION]
> Lire les bits de gauche à droite. Quand on ajoute un bit à droite de l'écriture déjà lue, que deviennent les poids des bits précédents ?

> [!INDICATION]
> Combien de multiplications au total, en fonction de len(Bin) ?

#### Solution

```python
def Identifiant2(Bin):
    S = 0
    for i in range(len(Bin)):
        S = S * 2 + int(Bin[i])
    return S
```

Au départ, `S` vaut 0 pour le préfixe vide. Ajouter un bit à droite double le poids de tous les bits précédents et ajoute la valeur du nouveau bit. Ainsi, après chaque tour, `S` est la valeur du préfixe lu.

Le nombre de multiplications est `len(Bin)`, linéaire en la longueur de `Bin` (contre une puissance de 2 recalculée entièrement à chaque itération dans `Identifiant`).

> [!METHODE]
> Le schéma de Horner (`S = a*S + chiffre`) convertit une écriture en base a en décimal en une seule passe, une multiplication par chiffre.

### Q28

> [!INDICATION]
> Les zones vont de 1 à 30 : quelle est la plus grande valeur à coder ? Combien de valeurs distinctes codent k bits ?

> [!INDICATION]
> Comparer 30 à $2^4 - 1$ et $2^5 - 1$.

#### Solution

Les zones vont de 1 à 30 : il faut pouvoir coder la valeur 30. Or 4 bits ne codent que les entiers de 0 à $2^4 - 1 = 15 < 30$, tandis que 5 bits codent les entiers de 0 à $2^5 - 1 = 31 \ge 30$ (30 s'écrit $11110_2$). Le nombre minimal de bits est :

$$\boxed{5 \text{ bits}}$$

## Bilan

- **Énumération sur un petit exemple** (Q1–Q3) : lister les cargaisons admissibles (contrainte de poids), calculer chaque profit, comparer. Sur l'exemple, l'optimum est $\{1,3,4\}$, profit 14 (centaines d'euros). Méthode générale quand n est petit : on peut tout énumérer.
- **Tri par insertion** (Q6, Q8) : insertion de $x = L[i]$ dans la partie déjà triée ; $\frac{n(n-1)}{2}$ comparaisons au pire ($O(n^2)$), $n-1$ au mieux ($O(n)$). Chaînes immuables en Python (Q7) : le tri par insertion ne s'applique pas directement à une `str`.
- **Méthode gloutonne** (Q4–Q13) : ratios $v_i/p_i$, tri décroissant (`Tri2` = tri des indices selon les ratios puis `Inverse`), remplissage glouton (`Vmax`). Pour réordonner plusieurs listes en parallèle, on trie les indices (Q10–Q11). **Piège** : la méthode gloutonne n'est pas exacte pour le sac à dos 0/1 (12 au lieu de 14 en Q13).
- **Récursivité et mémoïsation** (Q14–Q20) : relation (3) sur $S(i, \omega)$ ; terminaison par décroissance stricte de $i$ vers le cas de base 0 (Q15) ; `recur2` mémoïse dans un tableau $(n+1) \times (P_{\max}+1)$ initialisé à $-1$, créé par compréhension de listes pour éviter les alias (Q19).
- **SQL** (Q21–Q24) : clé primaire composée `(date, heure, id_client)` si un client reçoit au plus une livraison par seconde ; jointures `JOIN ... ON` entre `livraison`, `client` et `local` ; filtre sur la date au format `jj-mm-aaaa` (`'10-01-2021'`, `'02-03-2021'`, `'03-02-2021'`) ; agrégat `COUNT(*)`. Attention à « toutes les zones ≤ 10 » = trois conditions en `AND` (Q24).
- **Binaire** (Q25–Q28) : codage sur 8 bits (39 → `00100111`) ; dans la conversion, `Bin[i]` est une chaîne (penser à `int`) et le poids du bit i est $2^{\,\text{len}(Bin)-1-i}$ (Q26) ; schéma de Horner `S = S*2 + bit` pour une complexité linéaire en len(Bin) (Q27) ; 30 zones nécessitent 5 bits car $2^4 - 1 < 30 \le 2^5 - 1$ (Q28).

Prérequis à revoir si besoin : indexation des listes Python (à partir de 0) ; tri par insertion et calcul de complexité ; récursivité (cas de base, variant) ; mémoïsation ; jointures SQL ; conversion binaire ↔ décimal et schéma de Horner.
