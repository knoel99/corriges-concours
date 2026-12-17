# Agro-Véto TB — Algorithmique et informatique 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

En 45 minutes, on construit en Python une méthode approchée pour visiter chaque ville une fois et revenir à la ville de départ. Le point de départ porte le numéro 0.

## 1. Le problème du voyageur de commerce

### Q1. Longueurs des deux tournées

Le circuit $(0,1,3,2,0)$ mesure $30+35+22+21=108$. Pour $(0,2,3,1,0)$, on trouve $21+22+35+30=108$. Les deux sens ont la même longueur car la matrice des distances est symétrique.

### Q2. Choix de la ville la plus proche

De 0, on choisit 2 (distance 21). De 2, la ville 1 est plus proche que la ville 3 ($17<22$). Il reste à aller de 1 à 3, puis de 3 à 0. La tournée $(0,2,1,3,0)$ mesure $21+17+35+25=98$. Elle dépasse la longueur 94 du circuit $(0,1,2,3,0)$ donné par le sujet. Elle ne peut donc pas être minimale.

## 2. Implémentation et représentation des données

### Q3. Lecture de la matrice

`D[1][2]` vaut **13**. L’avant-dernier coefficient de la dernière ligne est `D[20][19] = 10`. La distance entre 19 et 20 vaut donc **10**.

### Q4. Longueur d’une tournée

Les lignes 3 et 4 deviennent

```python
for k in range(N - 1):
    lgr = lgr + D[tournee[k]][tournee[k + 1]]
```

L’indice maximal est $k=N-2$, donc `k + 1` atteint la dernière case, d’indice $N-1$. L’aller depuis 0 et le retour à 0 sont déjà pris en compte par les lignes 2 et 5.

### Q5.1. Clé du dictionnaire

Une clé de dictionnaire Python doit être hachable. Une tournée est ici une `list`, type mutable et non hachable. L’employer comme clé déclencherait `TypeError`. Un `tuple` de numéros de villes serait hachable si l’on changeait de représentation.

### Q5.2. Copie ou alias

Avec `T1 = T0`, les deux noms désignent la même liste. Chaque `shuffle(T1)` modifie donc aussi la liste déjà enregistrée sous les clés précédentes. En fin de boucle, toutes les valeurs désignent la dernière permutation, y compris celles dont la clé a été calculée sur une permutation plus ancienne. `T0[:]` crée une nouvelle liste à chaque passage.

## 3. Implémentation de l’algorithme génétique

### Q6. Tri par insertion

La proposition **nº 1** contient la comparaison attendue `L[k-1] > elt` et le bon décalage `L[k] = L[k-1]`. Sur le sujet imprimé (page 4), son `while` et l’affectation finale `L[k] = elt` sont alignés avec le `for`. À la lettre, aucune des quatre fonctions ne réalise donc le tri croissant demandé. Dans la proposition nº 1, il faut imbriquer les deux instructions dans le `for` pour obtenir

```python
def triCroissant(L):
    for i in range(1, len(L)):
        elt = L[i]
        k = i
        while k > 0 and L[k - 1] > elt:
            L[k] = L[k - 1]
            k -= 1
        L[k] = elt
```

Sur `[3, 1, 2]`, le nº 1 imprimé ne tente d’insérer que le dernier élément et laisse la liste dans son ordre initial. La version indentée donne `[1, 2, 3]`.

### Q7. Sélection des tournées

Les lignes 6 et 7 recopient chaque entrée sélectionnée dans le nouveau dictionnaire.

```python
for cle in MoindresLongueurs:
    Dict[cle] = Population[cle]
```

La clé conserve sa longueur et la valeur associée reste la tournée correspondante.

### Q8. Recherche du minimum

Sous `for cle in Population`, les lignes 4 et 5 sont

```python
if cle < cle_min:
    cle_min = cle
```

L’initialisation à l’infini assure que la première clé est enregistrée. Après le parcours de cette population non vide, `Population[cle_min]` renvoie une tournée de longueur minimale dans la population.

### Q9. Croisement

Les lignes 6 à 8 sont

```python
for x in parent2:
    if x in genes_restants:
        enfant_fin.append(x)
```

Dans l’exemple avec $k=5$, les villes restantes sont 1, 9, 6, 5. On les rencontre dans le second parent dans l’ordre 6, 1, 5, 9. En les accolant au préfixe, on obtient `[3, 7, 2, 8, 4, 6, 1, 5, 9]`.

### Q10. Mutation

La ligne 4 échange simultanément les deux éléments.

```python
enfant[a], enfant[b] = enfant[b], enfant[a]
```

La liste est modifiée sur place. Si les deux indices sont égaux, elle conserve le même ordre.

### Q11. Import des fonctions

```python
from random import shuffle, randint, random
```

### Q12. Assemblage de l’algorithme

| Ligne | Expression | Instruction complète |
| --- | --- | --- |
| 14 | b | `enfant = croisement(parent1, parent2)` |
| 16 | c | `mutation(enfant)` |
| 20 | d | `PopulationParent = selection(PopulationParent, Ns)` |
| 21 | a | `return tourneeMinimale(PopulationParent)` |

Le croisement fabrique une liste. Une fois les enfants ajoutés aux parents, la sélection garde les clés les plus petites. Pour $N_s\ge1$, la meilleure longueur rencontrée est ainsi conservée, même si plusieurs tournées partagent cette clé. La tournée renvoyée minimise la longueur parmi les individus rencontrés. L’optimum sur toutes les permutations reste inconnu.
