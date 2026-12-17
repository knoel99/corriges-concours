# CCINP TSI — Informatique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c915cf00dfabe0c37beb65cf1b2fa96e662b830b#diff-3e106e64444dcf0f8c5b19a43d8bc265834ed3f6c94ed79b6ee2de07c6387d80) |

## Présentation du sujet

Épreuve d'informatique de la filière TSI (durée 3 heures, calculatrices interdites) : deux parties indépendantes et 28 questions (Q1 à Q28). La partie I porte sur l'**optimisation du chargement d'un camion** de livraison — un problème de sac à dos 0/1 : un exemple chiffré traité à la main (I.1), une méthode gloutonne par ratios (I.2), une méthode récursive exacte (I.3) améliorée par mémoïsation (I.4). La partie II porte sur la **base de données des livraisons** de l'entreprise (clé primaire, requêtes SQL avec jointures, Q21–Q24) et sur le **codage binaire** des identifiants clients (Q25–Q28).

- **Partie I — Optimisation du chargement** (Q1–Q20) : énumération sur un petit exemple ; listes, tri par insertion et complexité ; méthode gloutonne ; récursivité et mémoïsation.
- **Partie II — Données liées aux livraisons conservées par l'entreprise** (Q21–Q28) : tables `livraison`, `client`, `local`, requêtes SQL (`SELECT`, `WHERE`, `JOIN`, `COUNT`) ; codage binaire sur 8 bits et conversion.

Notions mobilisées : listes et parcours en Python, tri par insertion et complexité, récursivité, mémoïsation, bases de données SQL (jointures, agrégat), arithmétique binaire (schéma de Horner).

## Partie I — Optimisation du chargement

Rappel de l'énoncé : chaque camion peut charger jusqu'à un poids maximal $P_{\max}$ ; l'entreprise dispose de $n$ clients, le client $i$ proposant un produit de poids $p_i$ et de valeur $v_i$.

On cherche $I \subseteq \{1, \dots, n\}$ tel que $\sum_{i \in I} p_i \le P_{\max}$ (contrainte (1)) et $\sum_{i \in I} v_i$ soit maximal (objectif (2)). Les poids sont donnés en centaines de kilogrammes et les valeurs en centaines d'euros.

## Sous-partie I.1 — Un exemple

Ici $n = 4$, $P_{\max} = 8$, $P = [3, 2, 1, 4]$, $V = [4, 3, 1, 9]$ (le produit 2 a par exemple un poids de 2 centaines de kilogrammes et une valeur de 3 centaines d'euros).

### Q1

#### Solution

- **Quatre produits** : la cargaison $\{1, 2, 3, 4\}$ a un poids total $3 + 2 + 1 + 4 = 10 > P_{\max} = 8$ : elle viole la contrainte (1), elle n'est pas admissible.
- **Un produit** : la meilleure cargaison d'un seul produit est $\{4\}$, de profit $v_4 = 9$. Or $\{3, 4\}$ est admissible ($p_3 + p_4 = 1 + 4 = 5 \le 8$) et rapporte $v_3 + v_4 = 10 > 9$ : aucune cargaison d'un seul produit ne maximise le profit.
- **Deux produits** : les paires admissibles et leurs profits sont $\{1,2\}$ : 7, $\{1,3\}$ : 5, $\{1,4\}$ : 13, $\{2,3\}$ : 4, $\{2,4\}$ : 12, $\{3,4\}$ : 10.

  Le maximum est 13, atteint par $\{1,4\}$. Or le triplet $\{1,3,4\}$ est admissible ($3 + 1 + 4 = 8 \le 8$) et rapporte $4 + 1 + 9 = 14 > 13$ : aucune paire ne maximise le profit.

### Q2

#### Solution

Les quatre triplets possibles, avec leur poids total :

| Cargaison | Poids total | Admissible ? | Profit |
|---|---|---|---|
| $\{1,2,3\}$ | $3+2+1 = 6$ | oui | $4+3+1 = 8$ |
| $\{1,2,4\}$ | $3+2+4 = 9$ | non ($9 > 8$) | — |
| $\{1,3,4\}$ | $3+1+4 = 8$ | oui | $4+1+9 = 14$ |
| $\{2,3,4\}$ | $2+1+4 = 7$ | oui | $3+1+9 = 13$ |

Les cargaisons de trois produits respectant le poids maximal sont donc $\{1,2,3\}$ (profit 8), $\{1,3,4\}$ (profit 14) et $\{2,3,4\}$ (profit 13).

### Q3

#### Solution

La cargaison vide rapporte 0. Le profit ne dépasse pas 9 pour un produit et 13 pour deux produits (Q1). Les quatre produits ensemble dépassent la capacité. Parmi les triplets admissibles (Q2), seul $I = \{1, 3, 4\}$ atteint 14, pour un poids égal à $P_{\max} = 8$. C'est donc la cargaison optimale.

$$\boxed{\text{profit maximal} = v_1 + v_3 + v_4 = 14 \text{ centaines d'euros, soit } 1\,400\ \text{euros}}$$

## Sous-partie I.2 — Une méthode intuitive pour la résolution du problème

On classe les produits par rentabilité $v_i / p_i$ décroissante, puis on les ajoute un à un dans la cargaison sans dépasser $P_{\max}$.

### Q4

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

#### Solution

`len(L) = 4`, donc la boucle `for i in range(1, len(L))` s'exécute pour $i = 1, 2, 3$ : il y a **3 itérations** de la boucle `for`.

| Itération $i$ | $x = L[i]$ | `L` à la fin de l'itération |
|---|---|---|
| 1 | 5 | `[3, 5, 2, 1]` (5 ≥ 3 : aucun décalage) |
| 2 | 2 | `[2, 3, 5, 1]` (2 remonte en tête) |
| 3 | 1 | `[1, 2, 3, 5]` (1 remonte en tête) |

### Q7

#### Solution

**Non.** Une chaîne est **immuable** en Python. Dès que sa longueur vaut au moins deux, l'affectation `L[j] = L[j-1]` (ligne 7) ou, même sans décalage, `L[j] = x` (ligne 9) provoque une `TypeError`. En revanche, la comparaison `x < L[j-1]` fonctionne entre chiffres, car leurs codes Unicode sont croissants de `'0'` à `'9'`. Sur une **liste de caractères** — `Tri(list(chaine))` — le tri fonctionnerait donc correctement.

### Q8

#### Solution

`Tri` est le **tri par insertion**. À l'itération $i$, l'élément $x = L[i]$ est inséré à sa place dans la partie $L[0..i-1]$, déjà triée, par décalages successifs vers la droite.

On compte les comparaisons entre éléments (`x < L[j-1]`). Le test `j > 0` porte sur un indice.

- **Pire cas** (liste strictement décroissante) : à l'itération $i$, $x$ est plus petit que tous ses prédécesseurs. On les compare donc tous à $x$, ce qui donne le maximum de $i$ comparaisons. On effectue au total $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ comparaisons, soit une complexité en $O(n^2)$.
- **Meilleur cas** (liste déjà triée par ordre croissant) : à chaque itération, le test $x < L[i-1]$ est faux dès la première comparaison, soit $n - 1$ comparaisons au total, d'où une complexité en $O(n)$.

### Q9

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

#### Solution

`Ratio(P, V)` calcule la liste des ratios, mais `Tri` ne trie **qu'une seule liste de nombres**, et en place : après `Tri(Ratio(P, V))`, les ratios sont triés mais `P` et `V` n'ont pas bougé, et la correspondance entre un ratio trié et le produit auquel il correspond — donc son poids et sa valeur — est perdue. `Inverse` ne fait que renverser une liste, sans réordonner `P` et `V` en parallèle. On ne peut donc pas reconstituer simplement les listes de poids et de valeurs classées par rentabilité avec ces trois seules fonctions : il faut réordonner `P` et `V` **simultanément** selon les ratios, par exemple en triant la liste des indices des produits (c'est l'objet de `Tri2`, Q11).

### Q11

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

On trie la liste des indices selon les ratios (même principe que `Tri`, appliqué à `I` en comparant les ratios dans `R`), on inverse le résultat pour obtenir l'ordre décroissant, puis on reconstruit `P` et `V` dans ce nouvel ordre. La fonction renvoie le couple `(P2, V2)`.

### Q12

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

### Q13

#### Solution

Les ratios sont $\left[\frac{4}{3} \approx 1{,}33,\ \frac{3}{2} = 1{,}5,\ \frac{1}{1} = 1,\ \frac{9}{4} = 2{,}25\right]$. Par ordre décroissant : produit 4 (2,25), produit 2 (1,5), produit 1 (1,33), produit 3 (1). Donc `Tri2(P, V)` renvoie $P_2 = [4, 2, 3, 1]$ et $V_2 = [9, 3, 4, 1]$.

Méthode gloutonne : on ajoute le produit 4 (poids cumulé 4, profit 9), puis le produit 2 (poids cumulé 6, profit 12) ; le produit 1, de poids 3, porterait le poids total à $6 + 3 = 9 > 8$ : la boucle du document réponse s'arrête donc avant d'examiner le produit 3.

$$\boxed{\text{profit obtenu par la méthode gloutonne} = 12 \text{ centaines d'euros}}$$

**Commentaire** : $12 < 14$, optimum trouvé en Q3 et atteint par $\{1, 3, 4\}$ : la méthode gloutonne par ratios **n'est pas exacte** pour le problème de sac à dos 0/1.

## Sous-partie I.3 — Une méthode récursive

Les poids des produits et $P_{\max}$ sont des entiers. Pour $i \in \{0, \dots, n\}$ et $\omega \in \{0, \dots, P_{\max}\}$, $S(i, \omega)$ est la valeur maximale cumulée des produits que l'on peut placer dans un camion de capacité $\omega$ avec les $i$ premiers produits, avec la relation de récursivité (3) :

$$
S(i, \omega) = \begin{cases}
0 & \text{si } i = 0 \\
S(i-1, \omega) & \text{si } i > 0 \text{ et } p_i > \omega \\
\max\bigl(S(i-1, \omega),\ v_i + S(i-1, \omega - p_i)\bigr) & \text{si } i > 0 \text{ et } p_i \le \omega
\end{cases}
$$

### Q14

#### Solution

- **Cas $i = 0$** : il n'y a aucun produit disponible, la valeur maximale cumulée est 0.
- **Cas $i > 0$ et $p_i > \omega$** : le produit $i$ ne tient pas dans la capacité restante $\omega$ (contrainte de poids) : il est forcément exclu.
  La meilleure valeur avec les $i$ premiers produits est celle obtenue avec les $i - 1$ premiers, soit $S(i-1, \omega)$.
- **Cas $i > 0$ et $p_i \le \omega$** : deux choix sont possibles, disjoints et exhaustifs.
  - Ne pas prendre le produit $i$, d'où la valeur $S(i-1, \omega)$.
  - Le prendre, ce qui rapporte $v_i$ et laisse une capacité $\omega - p_i$ pour les $i - 1$ premiers produits, d'où $v_i + S(i-1, \omega - p_i)$.

  Le meilleur des deux choix est $S(i, \omega)$.

### Q15

#### Solution

À chaque appel récursif, l'indice $i$ décroît de 1. La capacité reste inchangée ou devient $\omega - p_i \ge 0$ lorsque $p_i \le \omega$.

Sur chaque branche, après au plus $n$ appels récursifs, on atteint le cas de base $i = 0$, qui renvoie 0 sans nouvel appel. Chaque appel engendre au plus deux sous-appels. L'arbre des appels est donc fini et l'algorithme termine.

### Q16

#### Solution

```python
def Max(a, b):
    if a > b:
        return a
    return b
```

### Q17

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

Le produit $i$ au sens de la relation (3) (produits numérotés de 1 à $n$) est `P[i-1]`, `V[i-1]` en Python (listes numérotées de 0 à $n-1$).

### Q18

#### Solution

```python
P = [3, 2, 1, 4]
V = [4, 3, 1, 9]
Pmax = 8
print(recur(P, V, len(P), Pmax))    # affiche 14
```

Le premier appel se fait avec $i = n = 4$ et $\omega = P_{\max} = 8$ ; le résultat est le profit maximal de la sous-partie I.1, soit **14** (centaines d'euros), conforme à Q3.

## Sous-partie I.4 — Amélioration de la méthode récursive

On stocke les valeurs $S(i, \omega)$ déjà calculées dans un tableau `Memoire` de taille $(n+1) \times (P_{\max}+1)$, initialisé à $-1$ ; si `Memoire[i][w] != -1`, la valeur est renvoyée directement, sinon elle est calculée selon I.3 puis stockée. Les tableaux sont représentés comme des listes de listes.

### Q19

#### Solution

```python
Memoire = [[-1] * (Pmax + 1) for i in range(n + 1)]
```

Une seule instruction : la compréhension externe crée les $n+1$ lignes, et la liste `[-1] * (Pmax + 1)` est recréée à chaque ligne (les lignes sont bien des objets distincts).

### Q20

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

## Partie II — Données liées aux livraisons conservées par l'entreprise

Rappel du schéma de la base : table `livraison(date, heure, id_client, id_local)` avec `date` au format `"jj-mm-aaaa"` et `heure` au format `"hh-mm-ss"` (chaînes de caractères), `id_local` entier entre 1 et 20 ; table `client(id, zone)` avec `zone` entier entre 1 et 30 ; table `local(id, zone1, zone2, zone3)` avec `id` entier entre 1 et 20 (trois zones possibles de livraison par local).

### Q21

#### Solution

Aucun champ de `livraison` n'est à lui seul un identifiant unique : un même client peut recevoir plusieurs livraisons (à des dates/heures différentes), et une même date-heure peut correspondre à plusieurs livraisons. Une **clé primaire composée** convient :

$$\boxed{(\texttt{date},\ \texttt{heure},\ \texttt{id\_client})}$$

si un client reçoit au plus une livraison par seconde. Cette unicité n'est pas garantie par l'énoncé. Le triplet `(date, heure, id_local)` supposerait au plus une livraison par local et par seconde. Sans une telle contrainte, on peut ajouter un identifiant unique `id` à chaque livraison.

### Q22

#### Solution

Le format de date est `jj-mm-aaaa` : le 10 janvier 2021 s'écrit `'10-01-2021'`. `DISTINCT` évite de répéter l'identifiant d'un client livré plusieurs fois ce jour-là.

```sql
SELECT DISTINCT id_client
FROM livraison
WHERE date = '10-01-2021';
```

### Q23

#### Solution

La zone du client destinataire de la livraison est dans la table `client` : il faut joindre `livraison` et `client` sur `id_client`, puis filtrer sur la zone 5 et sur la date du 2 mars 2021 (`'02-03-2021'`) :

```sql
SELECT livraison.date, livraison.heure
FROM livraison
JOIN client ON livraison.id_client = client.id
WHERE client.zone = 5
  AND livraison.date = '02-03-2021';
```

### Q24

#### Solution

« Le local ne livre que dans des zones possibles inférieures ou égales à dix » signifie que ses trois zones vérifient `zone1 <= 10`, `zone2 <= 10` et `zone3 <= 10`. On compte les livraisons du 3 février 2021 (`'03-02-2021'`) effectuées par de tels locaux :

```sql
SELECT COUNT(*)
FROM livraison
JOIN local ON livraison.id_local = local.id
WHERE livraison.date = '03-02-2021'
  AND local.zone1 <= 10
  AND local.zone2 <= 10
  AND local.zone3 <= 10;
```

### Q25

#### Solution

$39 = 32 + 4 + 2 + 1 = 2^5 + 2^2 + 2^1 + 2^0$, donc sur 8 bits :

$$\boxed{\texttt{00100111}}$$

### Q26

#### Solution

Les deux erreurs de la fonction `Identifiant` :

1. **Type** : `Bin[i]` est un caractère (une chaîne d'un seul caractère), pas un entier ; `Bin[i] * 2**(...)` est une répétition de chaîne, et `S + Bin[i]*...` provoque une `TypeError`. Il faut convertir : `int(Bin[i])`.
2. **Exposant** : le bit d'indice $i$ (en partant de 0) a pour poids $2^{\,\text{len}(Bin) - 1 - i}$, et non $2^{\,\text{len}(Bin) - i}$ ; avec l'exposant de l'énoncé, le premier bit aurait le poids $2^8$ au lieu de $2^7$ (tout est décalé d'un rang).

Avec ces corrections, `Identifiant('00010111')` renvoie bien 23 ($16 + 4 + 2 + 1$).

### Q27

#### Solution

Schéma de Horner : on lit les bits de gauche à droite en accumulant `S = S * 2 + int(Bin[i])`, soit une seule multiplication par bit :

```python
def Identifiant2(Bin):
    S = 0
    for i in range(len(Bin)):
        S = S * 2 + int(Bin[i])
    return S
```

Au départ, `S` vaut 0 pour le préfixe vide. Ajouter un bit à droite double le poids de tous les bits précédents et ajoute la valeur du nouveau bit. Ainsi, après chaque tour, `S` est la valeur du préfixe lu.

Le nombre de multiplications est `len(Bin)`, linéaire en la longueur de `Bin` (contre une puissance de 2 recalculée entièrement à chaque itération dans `Identifiant`).

### Q28

#### Solution

Les zones vont de 1 à 30 : il faut pouvoir coder la valeur 30. Or 4 bits ne codent que les entiers de 0 à $2^4 - 1 = 15 < 30$, tandis que 5 bits codent les entiers de 0 à $2^5 - 1 = 31 \ge 30$ (30 s'écrit $11110_2$). Le nombre minimal de bits est :

$$\boxed{5 \text{ bits}}$$

## Bilan

- **Énumération sur un petit exemple** (Q1–Q3) : lister les cargaisons admissibles (contrainte de poids), calculer chaque profit, comparer. Sur l'exemple, l'optimum est $\{1,3,4\}$, profit 14 (centaines d'euros).
- **Tri par insertion** (Q6, Q8) : insertion de $x = L[i]$ dans la partie déjà triée ; $\frac{n(n-1)}{2}$ comparaisons au pire ($O(n^2)$), $n-1$ au mieux ($O(n)$). Attention à l'immuabilité des chaînes (Q7).
- **Méthode gloutonne** (Q4–Q13) : ratios $v_i/p_i$, tri décroissant (`Tri2` en triant les indices puis `Inverse`), remplissage glouton (`Vmax`). **Piège** : la méthode gloutonne n'est pas exacte pour le sac à dos 0/1 (12 au lieu de 14 en Q13).
- **Récursivité et mémoïsation** (Q14–Q20) : relation (3) sur $S(i, \omega)$ ; terminaison car $i$ décroît strictement vers 0 ; `recur2` mémoïse dans un tableau $(n+1) \times (P_{\max}+1)$ initialisé à $-1$, créé par compréhension de listes (éviter la multiplication d'une même liste, qui créerait des alias).
- **SQL** (Q21–Q24) : clé primaire composée `(date, heure, id_client)` si un client reçoit au plus une livraison par seconde ; jointures `JOIN ... ON` entre `livraison`, `client` et `local` ; filtre sur la date au format `jj-mm-aaaa` ; agrégat `COUNT(*)`.
- **Binaire** (Q25–Q28) : codage sur 8 bits (39 → `00100111`) ; conversion par schéma de Horner (`S = S*2 + bit`), une multiplication par bit, complexité linéaire ; 30 zones nécessitent 5 bits.
