# Mines-Ponts MP-PC-PSI — Informatique commune 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve, d'une durée de 1 h 30, étudie un modèle de trafic routier. Les parties I à IV construisent en Python la simulation d'une file, puis de deux files qui se croisent avec priorité. La partie V étudie les configurations atteignables et le nombre minimal d'étapes pour les atteindre. La partie VI interroge en SQL un réseau de voies orientées.

## Partie I — Préliminaires

### Q1
#### Solution

On représente la file par une liste `L` de longueur $n$. **`L[i]` vaut `True` si la case d'indice `i` est occupée, `False` si elle est libre.** L'ordre des éléments est celui des cases dans le sens de circulation.

### Q2
#### Solution

La légende donne onze cases, occupées aux indices 0, 2, 3 et 10 :

```python
A = [False] * 11
for i in (0, 2, 3, 10):
    A[i] = True
```

### Q3
#### Solution

```python
def occupe(L, i):
    return L[i]
```

### Q4
#### Solution

Chacune des $n$ cases a deux états possibles, indépendamment des autres. Comme les voitures sont indifférenciées, la liste des occupations détermine entièrement la file. Le nombre de files est donc :

$$\boxed{2^n}$$

### Q5
#### Solution

```python
def egal(L1, L2):
    if len(L1) != len(L2):
        return False
    for i in range(len(L1)):
        if L1[i] != L2[i]:
            return False
    return True
```

Deux listes sont égales si et seulement si elles ont même longueur et si leurs éléments de même indice sont égaux.

### Q6
#### Solution

Pour deux listes de $n$ booléens, le **temps est en $\Theta(n)$ dans le pire cas** : des listes égales imposent de comparer les $n$ couples. Il est en $\Theta(1)$ si les longueurs diffèrent ou si le premier couple diffère. L'espace auxiliaire est constant.

### Q7
#### Solution

La fonction renvoie `True` ou `False` : son type de retour est **`bool`**.

## Partie II — Déplacement de voitures dans la file

### Q8
#### Solution

L'ordre de traitement, de droite à gauche, permet à chaque voiture d'avancer : celle qui pourrait la gêner a déjà avancé ou est sortie. Pour une file non vide, `avancer(L, b)` donne donc `[b] + L[:-1]`.

Après le premier appel, les indices occupés sont 1, 3 et 4. Après le second, ce sont **0, 2, 4 et 5**. La liste renvoyée est :

```python
[True, False, True, False, True, True, False, False, False, False, False]
```

### Q9
#### Solution

```python
def avancer_fin(L, m):
    return L[:m] + [False] + L[m:-1]
```

Le préfixe d'indices strictement inférieurs à `m` reste fixe. La case `m` est libérée et les anciennes valeurs de `m` à `len(L)-2` sont décalées d'une case. La concaténation construit une nouvelle liste.

### Q10
#### Solution

```python
def avancer_debut(L, b, m):
    return [b] + L[:m] + L[m+1:]
```

La case `m` étant libre, toutes les voitures situées avant elle peuvent avancer. Les anciennes valeurs du préfixe `L[:m]` occupent les indices 1 à `m`, l'entrée reçoit `b` et le suffixe strictement après `m` est inchangé. `L` n'est pas modifiée.

### Q11
#### Solution

```python
def avancer_debut_bloque(L, b, m):
    j = m - 1
    while j >= 0 and L[j]:
        j -= 1
    if j < 0:
        return L[:]
    return avancer_debut(L, b, j)
```

Les voitures consécutives immédiatement à gauche de la barrière restent immobiles. Si elles occupent tout le préfixe, aucune insertion n'est possible. Sinon, `j` est la dernière case libre avant `m` : le déplacement à sa gauche est exactement celui de Q10 avec `j` pour limite.

## Partie III — Une étape de simulation à deux files

### Q12
#### Solution

```python
def avancer_files(L1, b1, L2, b2):
    m = len(L1) // 2
    if m == 0:
        return [[b1], [b2 and not b1]]

    T1 = avancer_fin(L1, m)
    T2 = avancer_fin(L2, m)
    R1 = avancer_debut(T1, b1, m)
    if R1[m]:
        R2 = avancer_debut_bloque(T2, b2, m)
    else:
        R2 = avancer_debut(T2, b2, m)
    return [R1, R2]
```

La première phase libère le milieu dans les deux listes. On avance ensuite l'amont de la file prioritaire. **C'est l'occupation `R1[m]` après ce mouvement** qui détermine si l'amont de la seconde file est bloqué. Les fonctions utilisées renvoient des listes nouvelles. Dans le cas limite d'une file d'une seule case, l'occupant sort et la priorité départage directement les deux demandes d'entrée.

### Q13
#### Solution

Le milieu a l'indice 2. La voiture de `E` située en 2 avance en 3. La voiture de `D` située en 1 prend alors le croisement, tandis que celle de `E` située en 1 reste bloquée. La voiture de `D` initialement en 3 passe en 4. Le résultat est :

```python
[[False, False, True, False, True],
 [False, True, False, True, False]]
```

## Partie IV — Transitions

### Q14
#### Solution

Pour $m>0$, prenons `L1` entièrement occupée, `L2[m]` libre et une voiture de `L2` en `m-1`. Introduisons une voiture dans `L1` à chaque étape. La file prioritaire reste pleine après chaque décalage avec insertion. À chaque étape, une de ses voitures prend donc le croisement. **La voiture de `L2` en `m-1` ne peut jamais avancer.**

### Q15
#### Solution

Notons $A_4$ et $B_4$ les configurations de 4(a) et 4(b), et $T_{u,v}$ la transition de Q12 pour les entrées $u,v$. Partons de $E_0=\{A_4\}$ et formons :

$$E_{k+1}=E_k\cup\{T_{u,v}(x)\mid x\in E_k,\ (u,v)\in\{0,1\}^2\}$$

$E_k$ contient exactement les configurations atteignables en **au plus $k$ étapes** : toute transition ajoutée prolonge un trajet déjà obtenu, et tout trajet non vide possède une dernière transition. Le minimum demandé est donc le **premier $k$ pour lequel $B_4\in E_k$**. Les cases occupées en 4(a) et 4(b) ne sont pas lisibles dans l'extrait ; la valeur numérique ne peut pas en être déduite.

### Q16
#### Solution

La configuration $C_4$ de 4(c) est atteignable si et seulement si elle apparaît dans les ensembles de Q15. Si $E_{k+1}=E_k$ sans la contenir, elle est inaccessible.

Un critère direct est également disponible : à tout indice $j>m$, les deux occupations après un pas sont celles de l'indice $j-1$ avant ce pas. Comme les deux files ne sont jamais occupées simultanément en $m$, **l'absence de double occupation à un même indice en aval, si elle est vraie initialement, est conservée**. Une cible qui enfreint cet invariant est alors impossible. Les occupations de 4(a) et 4(c) manquent dans l'extrait ; on ne peut donner de verdict pour ces deux dessins précis.

## Partie V — Atteignabilité

### Q17
#### Solution

```python
def elim_double(L):
    R = []
    for x in L:
        if not R or x != R[-1]:
            R.append(x)
    return R
```

Les occurrences égales sont consécutives dans une liste triée. On conserve la première de chaque groupe. Pour $N$ éléments, le parcours effectue au plus $N-1$ comparaisons et $N$ ajouts en fin de liste : **temps linéaire** pour des comparaisons de coût constant et des ajouts de coût amorti constant.

### Q18
#### Solution

`del liste[1]` élimine une répétition en tête ; lorsque les deux premiers éléments diffèrent, la première valeur est conservée. L'appel renvoie **`[1, 2, 3, 5]`**.

### Q19
#### Solution

**Non, pas en général.** Par exemple, `doublons([1, 2, 1])` renvoie `[1, 2, 1]`. Les deux occurrences de 1 n'étant pas consécutives, la fonction ne les compare pas entre elles.

### Q20
#### Solution

- `recherche` en annexe renvoie un **booléen**.
- `but` est une **configuration** : une liste de deux files, chacune étant une liste de booléens.
- `espace` est une **liste de configurations**, initialisée à `[init]`.
- `successeurs` renvoie également une **liste de configurations**, avec quatre résultats par configuration fournie, éventuellement répétés.

### Q21
#### Solution

**On choisit `in2` pour son coût dans le pire cas.** Sur une liste triée non vide de $N$ éléments, `in1` peut parcourir les $N$ positions. `in2` opère par dichotomie : si la valeur cherchée est présente, une de ses occurrences reste dans l'intervalle `[a, b]`, dont la taille est approximativement divisée par deux à chaque tour. Le test d'égalité final décide de l'appartenance. Le nombre de comparaisons est en $O(\log N)$ pour `in2`, contre $O(N)$ pour `in1`.

`in2` accéderait à `liste[0]` sur une liste vide. Ce cas ne se produit pas ici : `espace` contient toujours au moins `init`.

### Q22
#### Solution

```python
def versEntier(L):
    valeur = 0
    for bit in L:
        valeur = 2 * valeur + int(bit)
    return valeur
```

L'adjonction d'un bit à droite double la valeur du préfixe puis ajoute ce bit. Ainsi `[True, False, False]` code bien **4**.

### Q23
#### Solution

Pour un entier $n\ge 0$, la condition est **$n<2^{\mathrm{taille}}$**. Pour $n>0$, la taille minimale est :

$$\boxed{\lfloor\log_2 n\rfloor+1}$$

Pour $n=0$, une case suffit si la file doit être non vide ; la taille zéro convient aussi au programme si la liste vide est admise. La ligne 4 est **`while n > 0:`** : on écrit les bits de droite à gauche jusqu'à épuisement du quotient. Les bits de tête non écrits restent à `False`.

### Q24
#### Solution

Pour une longueur $n$ fixée, il y a au plus $2^{2n}$ couples de files. À chaque tour, `espace` contient tous les anciens états et leurs successeurs. Après tri et élimination des doublons, deux listes successives sont égales si et seulement si elles représentent le même ensemble.

Ainsi, à chaque tour, soit le but est trouvé, soit l'ensemble est stationnaire et `stop` vaut `True`, soit **le nombre d'états mémorisés augmente strictement**. Ce nombre étant borné, l'appel se termine.

### Q25
#### Solution

On choisit de renvoyer le nombre minimal d'étapes en cas de succès et `None` en cas d'impossibilité.

```python
def recherche(but, init):
    espace = [init]
    k = 0
    while but not in espace:
        nouveau = espace + successeurs(espace)
        nouveau.sort()
        nouveau = elim_double(nouveau)
        if egal(espace, nouveau):
            return None
        espace = nouveau
        k += 1
    return k
```

Lors du test d'appartenance, `espace` représente exactement les états atteignables en au plus `k` étapes, par la récurrence de Q15. La première valeur de `k` pour laquelle le but est présent est donc **la distance minimale**, y compris 0 si `but == init`. Une stabilisation sans le but prouve son inaccessibilité.

## Partie VI — Base de données

### Q26
#### Solution

On note `:c` le paramètre contenant l'identifiant donné.

```sql
SELECT DISTINCT V.id_croisement_fin
FROM Voie AS V
WHERE V.id_croisement_debut = :c;
```

On sélectionne les voies issues de `c` et on projette leurs identifiants d'arrivée sans doublons.

### Q27
#### Solution

```sql
SELECT C.longitude, C.latitude
FROM Croisement AS C
WHERE C.id IN (
    SELECT V.id_croisement_fin
    FROM Voie AS V
    WHERE V.id_croisement_debut = :c
);
```

Un croisement est sélectionné dès que son identifiant est celui de l'arrivée d'une des voies issues de `c`.

### Q28
#### Solution

La jointure impose que l'arrivée de `V1` soit le départ de `V2`. La requête renvoie donc **les identifiants d'arrivée des parcours de deux voies successives partant de `c`**. Ce n'est pas nécessairement une distance minimale de deux voies. Sans `DISTINCT`, plusieurs parcours peuvent produire plusieurs fois le même identifiant.

## Bilan

Le déplacement de droite à gauche transforme tout tronçon à sortie libre en un décalage. Le croisement se traite en libérant d'abord l'aval, puis en attribuant le milieu selon la priorité. L'exploration cumulative des configurations donne un minimum au premier passage et une preuve d'impossibilité à la stabilisation. En SQL, la composition de voies se traduit par une jointure de l'arrivée de l'une au départ de la suivante.
