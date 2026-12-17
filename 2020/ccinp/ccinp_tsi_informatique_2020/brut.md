# CCINP TSI — Informatique 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |

## Présentation du sujet

**Autour du séquençage du génome** est une épreuve de 3 h sans calculatrice. Les 24 questions se répartissent en trois parties indépendantes. On manipule des chaînes en Python (Q1 à Q4), on étudie plusieurs méthodes de recherche d’un motif et le calcul d’une empreinte (Q5 à Q20), puis on interroge deux tables en SQL (Q21 à Q24).

## Partie I — Génération d’une séquence d’ADN

### Q1

#### Solution

Dans `'ATCGTACGTACG'`, les indices commencent à zéro. **`seq[3]` renvoie `'G'`**. La borne de fin d’une tranche est exclue. On lit donc les indices 2 à 5 inclus et **`seq[2:6]` renvoie `'CGTA'`**.

### Q2

#### Solution

```python
from numpy.random import randint

def generation(n):
    seq = ""
    for _ in range(n):
        k = randint(1, 5)
        seq += "ACGT"[k - 1]
    return seq
```

La borne supérieure de `randint` est exclue dans l’annexe. Les tirages 1, 2, 3 et 4 donnent donc respectivement `A`, `C`, `G` et `T`. Chaque tour ajoute une lettre, d’où **une chaîne de longueur `n`**.

### Q3

#### Solution

La fonction parcourt `seq` de droite à gauche. Les compteurs `a`, `b` et `c` dénombrent respectivement les lettres `A`, `C` et `G`. Sur l’alphabet imposé, seule la lettre `T` déclenche le `else` qui incrémente `d`.

Pour une chaîne non vide de longueur $n$, chaque effectif est multiplié par $100/n$. La fonction renvoie **la liste des pourcentages de A, C, G et T, dans cet ordre**. Sur la chaîne vide, le calcul final provoque une division par zéro.

### Q4

#### Solution

La variable est **`i`**. Initialisée à $n-1$, elle diminue de 1 dans chacune des quatre branches. Le nombre de caractères restant à traiter, `i + 1`, est un entier naturel qui décroît strictement jusqu’à zéro. La boucle s’arrête alors avec `i == -1`.

Les $n$ tours ont chacun un coût borné par une constante. La complexité temporelle est **linéaire**, en $\Theta(n)$.

## Partie II — Recherche d’un motif

Le document réponse note `T` le texte $S$ de longueur $n$. Le motif `M` a pour longueur $m$.

## II.1 — Algorithme naïf

### Q5

#### Solution

```python
def recherche(M, T):
    m, n = len(M), len(T)
    for i in range(n - m + 1):
        j = 0
        while j < m and T[i + j] == M[j]:
            j += 1
        if j == m:
            return i
    return -1
```

Les départs possibles, de 0 à $n-m$ inclus, sont essayés dans l’ordre. Le compteur `j` atteint `m` exactement lorsque les $m$ lettres concordent. On renvoie ainsi **l’indice de la première occurrence**, ou **`-1`** si tous les essais échouent. Le motif vide est trouvé à l’indice 0.

### Q6

#### Solution

Il y a $n-m+1$ départs possibles et au plus $m$ comparaisons par départ. Ce maximum est atteint pour un texte composé de `A` et un motif de $m-1$ lettres `A` suivies d’un `C`. Le dernier caractère fait échouer chaque tentative. Le nombre maximal de comparaisons vaut donc

$$C_{\max}=m(n-m+1).$$

Pour $n=3\times10^9$ et $m=50$, le nombre exact de comparaisons dans ce cas est $149\,999\,997\,550$. En comptant une opération par comparaison, on retient

$$\boxed{C_{\max}\simeq 1{,}5\times10^{11}\ \text{opérations}}.$$

Pour un débit $D$ de $10^{12}$ opérations par seconde, la durée estimée est $t=C_{\max}/D$, soit

$$\boxed{t\simeq 0{,}15\ \mathrm{s}}.$$

### Q7

#### Solution

Le découpage sans recouvrement de la première chaîne fournit $n/m$ motifs, soit **60 millions de recherches**. En reprenant l’estimation de Q6 pour chacune, on obtient environ $9\times10^{18}$ opérations et une durée totale donnée par

$$t_{\mathrm{total}}=\frac{n}{m}\,t.$$

$$\boxed{t_{\mathrm{total}}\simeq 9\times10^6\ \mathrm{s}}$$

Cela représente environ **2 500 h**, soit **104 jours**. La méthode naïve est peu intéressante à cette échelle, car elle peut imposer un parcours presque complet de la seconde chaîne pour chaque morceau de la première.

## II.2 — Algorithme de Knuth-Morris-Pratt (1970)

On appelle *bord* d’un mot un préfixe propre qui en est aussi un suffixe. Le mot entier est exclu.

## II.2.a — Préfixe et suffixe

### Q8

#### Solution

En parcourant les longueurs de 1 à 5, on obtient pour `ACGTAC` les listes suivantes.

- **Préfixes** — `A`, `AC`, `ACG`, `ACGT`, `ACGTA`.
- **Suffixes** — `C`, `AC`, `TAC`, `GTAC`, `CGTAC`.

Si l’on admet le mot vide, `''` appartient également aux deux listes.

### Q9

#### Solution

- Pour `ACGTAC`, le seul mot non vide commun aux deux listes de Q8 est **`AC`**.
- Pour `ACAACA`, les trois premières et les trois dernières lettres forment **`ACA`**. Les longueurs 5 et 4 échouent respectivement avec `ACAAC` face à `CAACA` et `ACAA` face à `AACA`.

## II.2.b — Algorithme de Knuth-Morris-Pratt

### Q10

#### Solution

Pour un motif non vide, `fonctionannexe(M)` renvoie **une liste d’entiers** de longueur `len(M)`. En effet, `F` est de type `list` et les seuls éléments ajoutés sont `0` ou `j + 1`, de type `int`. L’entier `F[i]` est la longueur du plus long bord de `M[:i+1]`, avec 0 en l’absence de bord non vide.

### Q11

#### Solution

Le DR6 contient deux erreurs de syntaxe. À la **ligne 6**, la comparaison s’écrit `M[i] == M[j]`. À la **ligne 10**, il faut écrire `else:`. En outre, `m` n’est pas défini à la ligne 5, ce qui provoquerait une erreur à l’exécution. On y emploie directement `len(M)`.

```python
def fonctionannexe(M):
    F = [0]
    i = 1
    j = 0
    while i < len(M):
        if M[i] == M[j]:
            F.append(j + 1)
            i = i + 1
            j = j + 1
        else:
            if j > 0:
                j = F[j - 1]
            else:
                F.append(0)
                i = i + 1
    return F
```

### Q12

#### Solution

Pour `M = 'ACAACA'`, chaque ligne donne l’état **en fin de tour**.

| Tour | Comparaison effectuée | `i` | `j` | `F` |
|---|---|---:|---:|---|
| Initialisation | — | 1 | 0 | `[0]` |
| 1 | `C` et `A` | 2 | 0 | `[0, 0]` |
| 2 | `A` et `A` | 3 | 1 | `[0, 0, 1]` |
| 3 | `A` et `C` | 3 | 0 | `[0, 0, 1]` |
| 4 | `A` et `A` | 4 | 1 | `[0, 0, 1, 1]` |
| 5 | `C` et `C` | 5 | 2 | `[0, 0, 1, 1, 2]` |
| 6 | `A` et `A` | 6 | 3 | `[0, 0, 1, 1, 2, 3]` |

Au troisième tour, le repli sur `F[0]` change seulement `j`. Après le sixième tour, `i` atteint 6. La fonction renvoie **`[0, 0, 1, 1, 2, 3]`**.

### Q13

#### Solution

Pour un motif non vide, à l’entrée de la boucle du DR7, les `j` lettres du texte qui précèdent `i` coïncident avec `M[:j]`.

| Lignes | Rôle |
|---|---|
| 2 | Construire la table `F` des longueurs de bords du motif. |
| 3 et 4 | Initialiser à 0 l’indice `i` dans le texte et l’indice `j` dans le motif. |
| 5 | Poursuivre tant qu’il reste une lettre du texte à examiner. |
| 6 à 8 | Si les lettres sont égales et que `j` désigne la dernière lettre de `M`, le motif est trouvé. Renvoyer **`i - j`**, début de la première occurrence. |
| 6, puis 9 à 11 | Si les lettres sont égales et le motif encore incomplet, avancer les deux indices d’une unité. |
| 12 à 14 | Si les lettres diffèrent et que `j > 0`, garder le plus long bord de la partie reconnue en posant `j = F[j - 1]`. Reprendre sur le même `T[i]`. |
| 15 et 16 | Si les lettres diffèrent dès le début du motif, avancer `i` seul. |
| 17 | Le texte est épuisé sans succès. Renvoyer **`-1`**. |

Un décalage qui conserve une partie des lettres reconnues doit en faire coïncider un suffixe avec un préfixe du motif. Le choix du plus long bord donne donc le plus petit décalage encore possible.

## II.3 — Algorithme utilisant la structure de liste

### Q14

#### Solution

```python
def triinsertion(L):
    for i in range(1, len(L)):
        cle = L[i]
        j = i
        while j > 0 and L[j - 1] > cle:
            L[j] = L[j - 1]
            j -= 1
        L[j] = cle
    return L
```

Avant le tour d’indice `i`, `L[:i]` est triée. On décale d’un rang vers la droite les éléments strictement supérieurs à `cle` et on insère celle-ci à la place libérée. Le préfixe trié gagne ainsi un élément à chaque tour. **La liste est triée sur place par ordre croissant.**

### Q15

#### Solution

**Le code reste inchangé.** Sur des chaînes, Python applique l’ordre lexicographique. La première lettre différente départage les deux mots selon l’ordre A, C, G, T. Si l’un des mots est préfixe de l’autre, le plus court vient en premier. Ainsi `CA` précède `CAT`, qui précède `CG`.

### Q16

#### Solution

Pour une liste triée par ordre croissant, on renvoie un indice de `a` si l’élément est présent, et `-1` sinon.

```python
def recherchedichotomique(a, L):
    gauche, droite = 0, len(L) - 1
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        if L[milieu] == a:
            return milieu
        if L[milieu] < a:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return -1
```

En cas d’échec au milieu, l’ordre permet d’écarter ce milieu et tout un côté de l’intervalle. Il reste au plus la moitié des candidats. Pour $N$ nombres déjà triés, le coût dans le pire cas est **en $O(\log N)$**, contre $O(N)$ pour une recherche séquentielle.

## II.4 — Fonction de hachage et évaluation de polynôme

L’écriture en base 4 invite à considérer les chiffres du mot comme les coefficients d’un polynôme évalué en 4.

## II.4.a — Fonction de hachage, algorithme de Karp-Rabin

### Q17

#### Solution

Les chiffres de gauche à droite ont pour poids $4^2$, $4$ et $1$. Le hachage est le reste de la division par 13.

| Mot | Base 4 | Calcul en base 10 | Division euclidienne | Empreinte |
|---|---|---|---|---:|
| `CCC` | `111` | $1\times16+1\times4+1$ | $21=1\times13+8$ | **8** |
| `ACG` | `012` | $0\times16+1\times4+2$ | $6=0\times13+6$ | **6** |
| `GAG` | `202` | $2\times16+0\times4+2$ | $34=2\times13+8$ | **8** |

Les mots distincts `CCC` et `GAG` donnent la même empreinte. Il y a **collision**.

## II.4.b — Évaluation de polynôme, algorithme de Hörner

### Q18

#### Solution

La liste non vide `P` contient les coefficients par puissances décroissantes. Pour un polynôme de degré $n$, `P[i]` est donc le coefficient de $X^{n-i}$.

```python
def eval(P, b):
    n = len(P) - 1
    valeur = 0
    for i in range(n + 1):
        valeur += P[i] * b ** (n - i)
    return valeur
```

La somme obtenue vaut **$P(b)$**. Dans le modèle de l’énoncé, le seul calcul des puissances requiert $n(n-1)/2$ multiplications, d’où un coût quadratique.

### Q19

#### Solution

```python
def hornerit(P, b):
    valeur = P[0]
    for i in range(1, len(P)):
        valeur = valeur * b + P[i]
    return valeur
```

Après traitement de l’indice $i$, l’accumulateur vaut $\sum_{k=0}^{i}a_{n-k}b^{i-k}$. C’est vrai dès l’initialisation. Chaque tour multiplie les termes précédents par $b$ et ajoute le coefficient suivant. À l’indice $n$, on obtient donc **$P(b)$ en $n$ multiplications et $n$ additions**. Pour un polynôme constant, la valeur initiale suffit.

### Q20

#### Solution

En retirant le coefficient constant $a_0$, la liste restante représente un polynôme $Q$ tel que

$$P(b)=b\,Q(b)+a_0.$$

Le DR11 se complète ainsi.

```python
def hornerrec(P, b):
    if len(P) == 1:
        return P[0]
    else:
        s = P[len(P) - 1]
        s1 = P[0:len(P) - 1]
        return b * hornerrec(s1, b) + s
```

Chaque appel travaille sur un coefficient de moins. Le cas d’arrêt renvoie **le coefficient unique du polynôme constant**.

## Partie III — Collection Française de Bactéries Phytopathogènes

On conserve les dates sous la forme textuelle du tableau 2. Les guillemets doubles délimitent les identifiants SQL.

### Q21

#### Solution

```sql
SELECT COUNT(*)
FROM "Sequence"
WHERE "Date" = '01-03-2018';
```

La requête filtre les lignes de `Sequence` datées du 1er mars 2018, puis `COUNT(*)` les compte. Elle renvoie **une ligne contenant un entier**, le nombre de travaux de ce jour. Les codes `A` et `B` donnent **2 sur les lignes visibles**. Le total réel est au moins 2, sans être déterminable à partir de l’extrait.

### Q22

#### Solution

La sélection porte sur le gène `leuS`. La projection sur `ADN` élimine les doublons.

```sql
SELECT DISTINCT "ADN"
FROM "Sequence"
WHERE "Gène" = 'leuS';
```

### Q23

#### Solution

La jointure par `ADN` associe à chaque travail l’espèce de l’échantillon correspondant.

```sql
SELECT DISTINCT e."Espèce"
FROM "Sequence" AS s
JOIN "Echantillon" AS e ON e."ADN" = s."ADN"
WHERE s."Employé" = 'Martin'
  AND s."Date" = '10-03-2018';
```

### Q24

#### Solution

On compte, pour chaque employé, **les échantillons distincts sur lesquels il a travaillé**. Un même `ADN` peut intervenir dans plusieurs travaux, comme le montrent les codes `B` et `AGZ` pour Martin.

```sql
SELECT "Employé", COUNT(DISTINCT "ADN") AS nb_echantillons
FROM "Sequence"
GROUP BY "Employé";
```

`COUNT(*)` compterait les travaux par employé. Au sens strict, le schéma identifie le responsable de l’obtention de la séquence et ne précise pas qui a effectué le prélèvement physique.

## Bilan

La recherche naïve répétée conduit à environ **104 jours** de calcul dans l’estimation du pire cas. KMP réutilise les lettres déjà reconnues grâce aux bords du motif. La dichotomie suppose une liste triée. Le hachage peut produire des collisions, même pour des mots de trois lettres. L’algorithme de Hörner évalue le polynôme en un nombre linéaire d’opérations arithmétiques. En SQL, le choix du décompte dépend de l’objet à dénombrer, travail ou échantillon.

FIN
