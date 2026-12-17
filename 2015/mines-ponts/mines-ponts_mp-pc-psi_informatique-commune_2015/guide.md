# Mines-Ponts MP-PC-PSI — Informatique commune 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment passer d’une suite de caractères envoyée par une carte électronique à une décision sur le fonctionnement d’une imprimante ? Les 23 questions suivent les différentes utilisations des données de test :

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I. Réception | Q1–Q5 | Interpréter un code signé, lire une trame à champs fixes, contrôler et tracer les valeurs. |
| II. Analyse | Q6–Q7 | Passer d’une intégrale temporelle à un calcul sur une liste d’échantillons. |
| III. Base de données | Q8–Q10 | Traduire trois critères de sélection en SQL. |
| IV. Compression | Q11–Q21 | Lire le code Python fourni : types, récursivité, invariant, complexité et arbre obtenu. |
| V. Simulation | Q22–Q23 | Résoudre numériquement une équation différentielle en Scilab et proposer un critère de décision. |

**Gestion des 90 minutes, sans ordinateur ni calculatrice.** Une répartition possible est de consacrer 25 minutes aux deux premières parties, 10 au SQL, 35 à l’annexe de Huffman, 15 à la simulation et 5 à la relecture. Les requêtes et la simulation ne nécessitent pas d’avoir terminé la compression. La partie IV demande le plus d’attention : noter dès le début la différence entre une feuille et un nœud interne évite de relire l’annexe à chaque question.

## Partie I — Réception des données issues de la carte d’acquisition

Une mesure a trois représentations successives : un entier dans le CAN, du texte sur la liaison série, une grandeur physique pour le tracé. Il faut identifier celle sur laquelle on opère.

### Q1
> [!INDICATION]
> Écrire le poids de chacun des bits. Pour obtenir les deux extrêmes, quels bits faut-il activer ensemble, et quel bit faut-il activer seul ?

#### Solution

Notons $b_9$ le bit de poids fort. La valeur décodée est :

$$x=-2^9 b_9+\sum_{j=0}^{8}2^j b_j$$

Le mot `1000000000` réalise le minimum, car seul le terme négatif intervient. Le mot `0111111111` réalise le maximum. Les neuf bits de poids faible permettent de prendre toutes les valeurs intermédiaires dans chacune des deux moitiés de la plage.

$$\boxed{x\in\{-512,-511,\ldots,510,511\}}$$

> [!PIEGE]
> Le complément à deux n’est pas un codage « signe et valeur absolue ». Il n’a qu’un seul zéro, et la valeur minimale n’a pas d’opposée représentable sur le même nombre de bits.

### Q2
> [!INDICATION]
> Représenter la pleine échelle comme une bande découpée en cellules de quantification. Qu’est-ce qui fixe le nombre de cellules ?

#### Solution

Le passage à un code signé change les étiquettes des cellules, pas leur nombre. Pour une pleine échelle de largeur $V_{\max}-V_{\min}$, le quantum vaut :

$$q=\frac{V_{\max}-V_{\min}}{2^{10}}$$

Ici, la largeur est de $10\,\mathrm V$, répartie entre 1024 cellules. On obtient donc :

$$\boxed{q\simeq 0{,}00977\,\mathrm V}$$

Il faut distinguer ce calcul d’un autre étalonnage : **placer** 1024 points en imposant que le premier soit à $-5\,\mathrm V$ et le dernier à $+5\,\mathrm V$ laisse 1023 *intervalles entre points*. Cet étalonnage donnerait $10/1023$ volt par intervalle. Le quantum usuel d’un CAN se calcule, lui, en divisant la pleine échelle par le nombre de cellules.

### Q3
> [!INDICATION]
> Si la première lecture commence au milieu d’une trame, quel caractère autorise à commencer l’interprétation des champs ?

> [!INDICATION]
> Après la synchronisation, annoter chaque champ par sa largeur. Le signe et les chiffres d’une mesure peuvent-ils être convertis en un seul appel ?

#### Solution

Tant que le caractère lu n’est pas un en-tête reconnu, on le jette et on en lit un autre. Une fois l’en-tête consommé, il ne faut plus chercher de séparateur : la longueur de chaque champ est connue.

| Ce qui doit être lu | Largeur | Exemple dans la trame |
|---|---:|---|
| Nombre de mesures | 3 | `005` |
| Une mesure signée, à répéter autant de fois qu’annoncé | 4 | `+012`, puis `+004`, puis `-023`… |
| Checksum transmis | 4 | `0083` |

```python
def lect_mesures():
    entete = com.read(1)
    while entete not in ('U', 'I', 'P'):
        entete = com.read(1)

    n = int(com.read(3))
    valeurs = []
    for _ in range(n):
        valeurs.append(int(com.read(4)))
    checksum = int(com.read(4))
    return [entete, valeurs, checksum]
```

`int` interprète le signe et les zéros initiaux d’une chaîne décimale. Le dernier champ est le checksum **reçu**, pas un checksum recalculé. La fonction rend ainsi `['U', [12, 4, -23, -2, 42], 83]` dans l’exemple.

> [!METHODE]
> Pour vérifier un lecteur de trame sur papier, suivre la position du prochain caractère à lire. Après la détection du début de la trame, chaque caractère doit être consommé exactement une fois. On s’appuie ici sur le contrat du sujet : `com.read(p)` fournit une chaîne de longueur `p`.

### Q4
> [!INDICATION]
> Distinguer la somme des amplitudes de l’amplitude de la somme. Vérifier aussi quels champs sont couverts par le contrôle.

#### Solution

Sur les cinq mesures données, on additionne 12, 4, 23, 2 et 42 ; on n’ajoute ni 5, ni les codes ASCII des caractères. Le reste modulo 10000 vaut 83. Il reste à comparer ce résultat à l’entier décodé à la fin de la trame.

```python
def check(mesure, CheckSum):
    calcule = sum(abs(x) for x in mesure) % 10000
    return calcule == CheckSum
```

Un résultat `True` signifie que le contrôle **concorde**, non que toutes les données sont nécessairement intactes : par exemple, la somme ne dépend pas de l’ordre des mesures.

### Q5
> [!INDICATION]
> Pour chaque axe de la figure, partir de ce que contient réellement la liste et retrouver l’unité demandée sur l’axe.

#### Solution

L’indice $j$ n’est pas un instant en millisecondes : deux indices consécutifs correspondent à 2 ms d’écart. De même, un entier reçu n’est pas encore une intensité en ampères : un pas de code représente 4 mA. Les coordonnées à tracer sont donc :

$$\bigl(t_j\ [\mathrm{ms}],\ I_j\ [\mathrm A]\bigr)=\bigl(2j,\ 0{,}004\,\texttt{mesure}[j]\bigr)$$

```python
import matplotlib.pyplot as plt

def affichage(mesure):
    t_ms = [2 * j for j in range(len(mesure))]
    i_A = [0.004 * x for x in mesure]
    plt.plot(t_ms, i_A)
    plt.show()
```

Les deux listes ont la même longueur et le premier point est placé à l’instant zéro. Ni la forme de la courbe ni le nombre de points n’ont à être codés en dur : ils résultent des mesures passées à la fonction.

## Partie II — Analyse des mesures

Dans cette partie, la liste contient **déjà des ampères**. La moyenne demandée est celle d’un signal sur une durée, et non la moyenne d’une série de valeurs auxquelles on donnerait d’emblée le même poids.

### Q6
> [!INDICATION]
> Dessiner trois échantillons consécutifs et dénombrer les trapèzes qu’ils délimitent. Où s’arrête l’intégration ?

> [!INDICATION]
> Écrire l’aire d’un trapèze, puis diviser la somme des aires par la durée totale. Examiner ce que devient le pas temporel.

#### Solution

Soit $h$ le pas de 2 ms. Entre les instants $jh$ et $(j+1)h$, l’aire approchée sous le signal vaut :

$$A_j=h\,\frac{I_j+I_{j+1}}{2}$$

Avec $n$ mesures, le dernier instant est $(n-1)h$. Il y a autant de contributions $A_j$ que d’intervalles, soit $n-1$. Le facteur $h$ se simplifie entre l’aire et la durée. En regroupant les termes, on voit le poids particulier des extrémités :

$$\boxed{\widehat I_{\mathrm{moy}}=\frac{\tfrac12 I_0+\sum_{j=1}^{n-2}I_j+\tfrac12 I_{n-1}}{n-1}}$$

Le code peut directement sommer les demi-sommes sur chaque intervalle, sans traiter les extrémités à part.

```python
def moyenne(mesure):
    n = len(mesure)
    if n < 2:
        raise ValueError("Il faut au moins deux instants.")
    somme = 0.0
    for j in range(n - 1):
        somme += (mesure[j] + mesure[j + 1]) / 2.0
    return somme / (n - 1)
```

> [!METHODE]
> Vérifier sur un signal constant de valeur $c$ : chaque demi-somme vaut $c$, et le résultat final doit encore être $c$. Avec un seul instant, il n’y a pas de durée sur laquelle appliquer la définition du sujet.

### Q7
> [!INDICATION]
> Repérer dans la formule de l’écart type une opération déjà programmée en Q6. À quelles valeurs faut-il cette fois l’appliquer ?

#### Solution

Une fois la moyenne $m$ calculée, formons le signal échantillonné $d_j=(I_j-m)^2$. La quantité sous la racine carrée est la moyenne temporelle de ce **nouveau signal**, sur les mêmes instants. Il faut donc utiliser deux fois la fonction de Q6, avec deux listes différentes.

```python
from math import sqrt

def ecart_type(mesure):
    m = moyenne(mesure)
    carres = [(x - m)**2 for x in mesure]
    return sqrt(moyenne(carres))
```

Le résultat est en ampères. Si toutes les valeurs sont égales, tous les écarts sont nuls. Il ne s’agit pas d’estimer une variance statistique avec une correction d’effectif : la normalisation vient de la durée d’acquisition.

## Partie III — Base de données

`testfin` décrit les tests effectués, qu’ils aboutissent ou non à une validation. `production` ne contient que les imprimantes validées. Avant d’écrire la requête, déterminer s’il faut consulter une ligne, un agrégat sur toute une table ou une seconde table.

### Q8
> [!INDICATION]
> Les deux bornes elles-mêmes doivent-elles apparaître dans le résultat ? Choisir les opérateurs de comparaison en conséquence.

#### Solution

Le numéro à projeter et la valeur à filtrer se trouvent tous deux dans `testfin`. Les deux inégalités doivent être **simultanément** vérifiées. La notation `:nom` désigne une valeur numérique liée à la requête par l’appelant.

```sql
SELECT nSerie
FROM testfin
WHERE Imoy > :Imin AND Imoy < :Imax;
```

> [!PIEGE]
> `BETWEEN` inclut les deux bornes. Par ailleurs, une écriture mathématique en chaîne telle que `:Imin < Imoy < :Imax` ne traduit pas la conjonction souhaitée en SQL.

### Q9
> [!INDICATION]
> Le seuil est identique pour toutes les lignes, mais le résultat doit conserver les informations de chaque ligne retenue. Séparer ces deux calculs.

#### Solution

La requête intérieure `SELECT AVG(Iec) FROM testfin` produit un scalaire : la moyenne de toute la colonne. La requête extérieure compare l’écart type de la ligne courante à cette référence et garde les trois champs demandés.

```sql
SELECT nSerie, Iec, fichierMes
FROM testfin
WHERE Iec < (SELECT AVG(Iec) FROM testfin);
```

Grouper par numéro de série ne répondrait pas à la question : on fabriquerait alors des moyennes par imprimante, au lieu de comparer chacune à la même moyenne globale.

### Q10
> [!INDICATION]
> Pour une ligne de test donnée, quelle observation dans `production` suffit à prouver que cette ligne ne doit pas être retenue ?

#### Solution

La présence d’une ligne **de même numéro de série** dans `production` atteste la validation. Pour chaque ligne `t` de `testfin`, on recherche donc une telle ligne et on inverse le test d’existence.

```sql
SELECT t.nSerie, t.fichierMes
FROM testfin AS t
WHERE NOT EXISTS (
    SELECT 1
    FROM production AS p
    WHERE p.nSerie = t.nSerie
);
```

Le `SELECT 1` convient : seule l’existence d’une réponse à la sous-requête importe. Le numéro et le fichier renvoyés viennent de `testfin`, où l’on dispose des mesures même pour une imprimante non validée.

> [!PIEGE]
> Chercher une ligne de `production` de numéro **différent** ne prouverait rien. Une imprimante validée a elle aussi un numéro différent de celui de ses voisines.

## Partie IV — Préparation du fichier texte avant envoi : la compression

L’algorithme conserve une liste d’arbres classés par poids. Au départ chaque arbre se réduit à une feuille. Lire d’abord la représentation d’un arbre, puis suivre ce qui arrive à deux arbres lors d’une fusion.

### IV.1 — Présentation

### Q11
> [!INDICATION]
> Distinguer, dans l’annexe, la fonction qui reconnaît une forme de donnée et celles qui se contentent d’en lire une case.

#### Solution

| Fonction | Rôle | Type du résultat |
|---|---|---|
| `test(x)` | Vérifie que `x` est un tuple à deux éléments, le premier de type `str`, le second de type `int`. | `bool` |
| `get1(x)` | Lit `x[0]`, donc le symbole si `x` est une feuille. | `str` pour une feuille |
| `get2(x)` | Lit `x[1]`, donc le poids si `x` est une feuille. | `int` pour une feuille |

Dans `test`, les conditions reliées par `and` sont évaluées de gauche à droite et l’évaluation s’arrête dès que le résultat est faux. Par exemple, si le tuple n’a pas deux éléments, il n’y a pas à tester le type de ses deux cases. Le test reconnaît un **format** ; il ne vérifie pas que le poids est strictement positif ni que la chaîne contient un caractère unique.

### IV.2 — Analyse des fonctions `make_huffman_tree()` et `freq_table()`

### Q12
> [!INDICATION]
> Déplier les quatre champs du constructeur dans leur ordre d’écriture. Dans quel type de contenant `get5` place-t-elle le symbole d’une feuille ?

#### Solution

Une correction de lecture est nécessaire : dans le cas d’une feuille, `get6` contient `return get2q(huff_tree)`. Il n’existe pas de fonction `get2q` dans l’annexe ; au sens littéral, le calcul échoue avec `NameError`. Le champ attendu étant le poids, on lit `get2(huff_tree)` dans cette ligne pour la suite.

Une feuille telle que `('F', 1)` reste un tuple lorsqu’on la place comme fils. En revanche, `get5` en extrait **la liste** `['F']`, qui peut être concaténée à celle du second fils. Le dernier champ est une somme d’entiers.

```python
node1 = [('F', 1), ('E', 1), ['F', 'E'], 2]
node2 = [('D', 1), ('B', 1), ['D', 'B'], 2]
```

> [!METHODE]
> Pour lire tout nœud interne de cette annexe, garder le patron `[gauche, droite, symboles, poids]`. La liste des symboles est une information supplémentaire ; elle ne remplace pas les branches.

### Q13
> [!INDICATION]
> Réutiliser le même patron que pour deux feuilles. Que renvoient maintenant `get5` et `get6` sur chacun des deux fils ?

#### Solution

Sur un nœud interne, `get5` rend le champ d’indice 2 et `get6` celui d’indice 3. On juxtapose donc `['F', 'E']` et `['D', 'B']`, et l’on additionne deux poids égaux à 2. Les deux premiers champs du nouveau nœud sont les sous-arbres complets :

```python
node3 = [
    [('F', 1), ('E', 1), ['F', 'E'], 2],
    [('D', 1), ('B', 1), ['D', 'B'], 2],
    ['F', 'E', 'D', 'B'],
    4
]
```

Le poids 4 se vérifie aussi en remontant des quatre feuilles, de poids 1 chacune. Le constructeur ne trie pas ses arguments : le premier reste à gauche.

### Q14
> [!INDICATION]
> Suivre la valeur associée à une lettre qui réapparaît après l’apparition d’une autre lettre.

#### Solution

Dans `AABBCB`, les deux premiers caractères donnent à `A` le compteur 2. Les deux `B` suivants portent le compteur de `B` à 2 ; `C` ouvre une nouvelle entrée et le dernier `B` incrémente l’entrée existante. D’où :

```python
f = {'A': 2, 'B': 3, 'C': 1}
```

La somme des compteurs vaut 6, longueur du texte. Malgré le nom `freq_table`, il s’agit de nombres d’occurrences, pas de proportions normalisées.

### IV.3 — Analyse de la fonction `insert_item()`

### Q15
> [!INDICATION]
> Regarder à la fois comment la fonction atteint la position suivante et ce qu’un appelant récupère comme valeur de retour.

#### Solution

`insert_item` est **récursive** : dans la dernière branche, elle s’appelle sur la même liste avec un indice augmenté de un. L’appel est terminal : il n’y a pas de calcul à faire avec le résultat au retour. Les deux arrêts possibles consistent à insérer avant un élément de poids supérieur ou égal, ou à ajouter l’élément après tous les autres.

**L’effet recherché est une modification sur place.** `lst.insert` et `lst.append` agissent sur l’objet liste, puis `return` sans expression rend `None`. C’est pourquoi le constructeur appelle `insert_item(new_node, lst, 0)` sans affecter le résultat à `lst`.

### Q16
> [!INDICATION]
> Décrire le préfixe déjà examiné à l’entrée d’un appel, avant toute modification de la liste.

> [!INDICATION]
> Traduire le résultat du comparateur dans le seul cas où il y a un appel récursif. Que se passe-t-il en cas d’égalité des poids ?

#### Solution

Soit $P(p)$ l’assertion : « Tous les éléments d’indice strictement inférieur à $p$ ont un poids strictement inférieur à celui de `item`. » On prend pour $p$ la valeur de `pos`.

1. **À l’entrée initiale**, $p=0$ : il n’y a aucun indice à vérifier. C’est le **préfixe** qui est vide, pas nécessairement `lst`.
2. **Au passage de $p$ à $p+1$**, le test de fin a échoué, puis `freq_cmp(item, lst[p]) <= 0` a également échoué. Le poids en position $p$ est donc strictement plus petit que celui de `item`. Les éléments précédents vérifiaient déjà la propriété et aucun n’a été modifié. D’où $P(p+1)$.
3. **À l’arrêt**, ou bien tout a été dépassé et il faut ajouter `item` en fin de liste, ou bien la position courante a un poids supérieur ou égal au sien. Puisque la liste était triée, c’est bien un rang d’insertion valable.

> [!METHODE]
> L’invariant dit pourquoi le rang trouvé est correct. La terminaison s’établit séparément : `len(lst) - pos` est un entier naturel qui décroît de un à chaque appel récursif.

### IV.4 — Analyse de `build_huffman_tree()`

### Q17
> [!INDICATION]
> Suivre un tour depuis la liste triée de départ jusqu’à la liste triée suivante. Qu’est-ce qui a été remplacé, et combien reste-t-il d’arbres ?

#### Solution

Juste avant un tour, les racines sont classées par poids. Les deux éléments de tête correspondent donc au choix prescrit par Huffman. Voici les commentaires dans l’ordre demandé :

```python
## 5. Tant qu'il reste plus de deux arbres, effectuer une fusion.
## 6. Construire un parent avec les deux premiers arbres, les moins lourds.
## 7. Supprimer leurs deux entrées, désormais représentées par le parent.
## 8. Insérer le parent dans la liste restante en respectant le tri par poids.
```

Le double `del lst[0]` est intentionnel : le second fils glisse à l’indice 0 lorsque le premier est retiré. Deux arbres ont été enlevés, un seul a été réinséré ; il en reste un de moins.

À la sortie normale du `while`, son `else` exécute la fusion des deux dernières racines. Cela fonctionne même s’il y avait exactement deux feuilles au départ : aucune réinsertion n’est alors nécessaire. Les cas zéro et une feuille sont traités avant la boucle.

### Q18
> [!INDICATION]
> Énumérer les conditions effectivement évaluées dans un appel. Le test du `elif` est-il encore effectué si l’on arrive au bout de la liste ?

#### Solution

On part de `pos = 0`. Si l’insertion se fait devant l’élément d’indice $j<n$, on visite les indices 0 à $j$ inclus. À chacun, on teste la fin de liste puis le résultat du comparateur : cela fait $2(j+1)$ tests.

Si l’insertion a lieu après le dernier élément, on fait en plus un appel où `pos` vaut $n$. Dans ce dernier appel, **seule la première condition** est évaluée.

| Cas pour $n\geq 1$ | Tests `pos == len(lst)` | Tests `freq_cmp(...) <= 0` | Total |
|---|---:|---:|---:|
| Insertion devant le premier élément | 1 | 1 | **2** |
| Insertion après le dernier élément | $n+1$ | $n$ | **$2n+1$** |

Le premier cas est le meilleur, le second le pire. Si l’unité choisie est l’**appel au comparateur de poids**, les réponses sont plutôt 1 et $n$. On ne compte pas ici les tests internes de l’implémentation de `freq_cmp`. Pour $n=0$, `append` est atteint après un seul test de fin.

### Q19
> [!INDICATION]
> Distinguer la longueur du texte, le nombre initial de feuilles et la longueur de la liste au cours d’un tour. Sur combien d’éléments porte chaque recherche de rang ?

> [!INDICATION]
> Compter d’abord les comparaisons. Puis examiner une opération de l’annexe qui coûte du temps même quand le rang d’insertion est trouvé immédiatement.

#### Solution

Notons $N$ la longueur du texte et $n$ le nombre de symboles distincts. Après le comptage et le tri initial, la liste contient $n$ arbres. En partant de $m$ arbres, la boucle en retire deux, cherche une position dans une liste de longueur $m-2$, puis en remet un. Les longueurs soumises à `insert_item` sont donc $n-2,n-3,\ldots,1$. La dernière fusion se fait sans réinsertion.

**1. Coût en tests, dans le prolongement de Q18.**

- Au mieux, les $n-2$ recherches aboutissent en tête. Par exemple, avec les poids $1,2,4,8,\ldots$, le parent de poids 3 passe avant 4, puis le parent de poids 7 avant 8, et ainsi de suite. Le coût est **$\Theta(n)$**.
- Au pire, le nombre d’appels au comparateur est majoré par la somme des longueurs des listes explorées :

$$\sum_{j=1}^{n-2}j=\frac{(n-2)(n-1)}{2}$$

Pour justifier que l’ordre quadratique est possible, il n’est pas nécessaire d’exiger que *toutes* les insertions se fassent en fin de liste. Si toutes les feuilles pèsent 1, chacun des $\lfloor n/4\rfloor$ premiers parents pèse 2 et doit franchir au moins $n/2$ feuilles encore isolées. Il y a donc bien **$\Theta(n^2)$** comparaisons au pire.

Ces ordres, linéaire et quadratique, sont aussi ceux d’un modèle simplifié où seuls les parcours d’insertion sont facturés, la fusion et les mutations à un rang connu étant supposées élémentaires.

**2. Temps d’exécution avec les listes Python du programme.** Une liste Python est un tableau dynamique. À lui seul, le premier `del lst[0]` d’un tour décale les $m-1$ références suivantes. En sommant de $m=n$ à $m=3$, on obtient un coût quadratique **indépendant des poids**. Réciproquement, recherche de position, retraits et réinsertion coûtent ensemble $O(m)$ à ce tour. Le constructeur recopie aussi, par concaténation, au plus $n$ symboles par fusion ; il y a $n-1$ fusions. Le coût total de construction à partir des feuilles est donc **$\Theta(n^2)$ dans les deux cas**, même sans compter `lst.sort`.

Enfin, former le dictionnaire exige de lire les $N$ caractères. Sous l’hypothèse usuelle d’un coût constant en moyenne par opération de dictionnaire, le coût complet hors tri est :

$$\boxed{T_{\mathrm{Python}}=\Theta(N+n^2)}$$

> [!PIEGE]
> Le paramètre $n$ de la question est la taille de `lst`, pas la longueur de `txt`. Un texte aussi long qu’on le souhaite peut n’utiliser qu’un seul symbole ; sa lecture n’est donc pas bornée en fonction du seul nombre de feuilles.

### Q20
> [!INDICATION]
> Dresser la liste des feuilles et de leurs poids, puis suivre une seule fusion à la fois. Quand les poids sont égaux, de quel ordre initial dépend le tri ?

#### Solution

Le texte `ZBBCB` contient trois `B`, un `Z` et un `C`. Prenons d’abord l’ordre de première apparition pour parcourir le dictionnaire.

| Moment | Racines de la liste, dans l’ordre |
|---|---|
| Avant le tri | `Z:1`, `B:3`, `C:1` |
| Après le tri stable par poids | `Z:1`, `C:1`, `B:3` |
| Après fusion et réinsertion | parent de `Z,C` de poids 2, puis `B:3` |

Il reste deux arbres. Le parent de poids 2 devient fils gauche, `B` fils droit. On obtient exactement :

```python
htree = [
    [('Z', 1), ('C', 1), ['Z', 'C'], 2],
    ('B', 3),
    ['Z', 'C', 'B'],
    5
]
```

**Ambiguïté de la session 2015.** Le tri sur le seul poids conserve l’ordre fourni par `ftble.items()` pour les ex æquo ; il n’ajoute pas de critère alphabétique. En Python 3.7 et ultérieur, le dictionnaire conserve l’ordre d’insertion, ce qui donne le résultat ci-dessus. En 2015 cet ordre n’était pas garanti par le langage. Si `C` vient avant `Z`, le nœud gauche devient `[('C', 1), ('Z', 1), ['C', 'Z'], 2]` et la liste des symboles à la racine devient `['C', 'Z', 'B']`. Le fils droit et les poids ne changent pas.

### Q21
> [!INDICATION]
> Partir des deux premiers champs de la racine. Un tuple se dessine-t-il comme une feuille ou comme un embranchement ?

#### Solution

Chaque liste interne fournit un embranchement ; le tuple fournit une feuille. On indique sur les arêtes le bit choisi et entre parenthèses les poids :

```text
Racine (5)
├─ 0 : nœud (2)
│  ├─ 0 : Z (1)
│  └─ 1 : C (1)
└─ 1 : B (3)
```

De la racine à `Z`, on prend deux fois la branche 0 : son code est `00`. Les autres chemins donnent `01` pour `C` et `1` pour `B`. Échanger les deux feuilles de poids 1 fournit le dessin de la seconde possibilité de Q20.

> [!METHODE]
> Deux contrôles rapides du dessin : le poids de chaque parent est la somme des poids de ses fils, et le symbole le plus fréquent, `B`, est ici le seul codé sur un bit. Les cinq caractères occupent ainsi sept bits de données, sans compter la description de l’arbre.

## Partie V — Simulation physique

On simule un même essai pour plusieurs valeurs d’un paramètre. La première question fixe le modèle et les instants de sortie ; la seconde fixe la règle permettant de juger la concordance avec les mesures.

### Q22
> [!INDICATION]
> Mettre l’équation sous la forme « dérivée = fonction du temps et de l’état ». Distinguer le paramètre fixé pour un essai de la variable qui évolue.

> [!INDICATION]
> Avec un solveur d’équations différentielles, préciser séparément la valeur initiale, l’instant initial et le vecteur des instants où l’on souhaite obtenir le résultat.

#### Solution

Pour une entrée sinusoïdale, le second membre à transmettre au solveur est :

$$f(t,s;k)=\frac{k}{10}\bigl(\sin(t)-s\bigr)$$

Le signe se vérifie sur la physique du modèle : si la sortie dépasse l’entrée à un instant donné, sa dérivée doit être négative. On forme les 101 instants de restitution en divisant les entiers de 0 à 100 par 10.

```scilab
function ds = moteur(t, s, k)
    ds = (k / 10) * (sin(t) - s);
endfunction

function s = simule(k)
    t = (0:100) / 10;
    s = ode(0, 0, t, list(moteur, k));
endfunction
```

Dans `ode(0, 0, t, ...)`, les deux zéros désignent respectivement l’état initial et l’instant initial. `list(moteur, k)` transmet à `ode` la fonction de dérivée avec son paramètre supplémentaire. Pour cet état scalaire, le résultat a une valeur par colonne, de `s(1)` à l’instant 0 jusqu’à `s(101)` à l’instant 10.

> [!METHODE]
> La grille de **restitution** ne prescrit pas les pas internes du solveur. La distinction est utile ici puisque $k$ est quelconque : un schéma d’Euler explicite avec un pas interne bloqué à 0,1 n’est pas stable pour toute valeur positive de $k$.

### Q23
> [!INDICATION]
> Pour un paramètre donné, choisir une quantité qui mesure le désaccord entre deux courbes échantillonnées aux mêmes instants.

> [!INDICATION]
> Traduire « aucune de ces valeurs ne permet d’expliquer l’enregistrement ». Faut-il rejeter le moteur dès le premier essai défavorable ?

#### Solution

Notons $s_{\mathrm{mes},i}$ la mesure et $\widehat s_k(t_i)$ la valeur produite par Q22. Un critère possible consiste à imposer qu’une simulation reste dans une bande d’erreur tout au long de l’essai. Pour chaque $k$, on calcule :

$$E(k)=\max_{0\leq i\leq100}\left|\widehat s_k(t_i)-s_{\mathrm{mes},i}\right|$$

On fixe une tolérance $\varepsilon\geq0$ dans la même unité que la sortie. Elle doit tenir compte de la précision des mesures et de l’approximation numérique. Une valeur de $k$ est compatible si $E(k)\leq\varepsilon$. Pour l’ensemble $K$ des trois paramètres proposés, le critère de défaut est donc :

$$\boxed{\min_{k\in K}E(k)>\varepsilon}$$

```scilab
function [defaut, ecarts] = diagnostic(s_mes, tol)
    obs = matrix(s_mes, 1, -1);
    K = [0.5 1.1 2];
    ecarts = zeros(1, 3);
    for j = 1:3
        residu = simule(K(j)) - obs;
        ecarts(j) = max(abs(residu));
    end
    defaut = (min(ecarts) > tol);
endfunction
```

`matrix` place les 101 observations en ligne afin de soustraire des vecteurs de même forme. `ecarts` permet d’examiner les trois essais ; `defaut` en donne la synthèse. Si un seul modèle convient, même juste à la limite de tolérance, **le moteur n’est pas déclaré défectueux**. Le sujet ne donnant ni enregistrement chiffré ni précision instrumentale, la décision est fournie sous forme de fonction et non de verdict sur un moteur particulier.

## Bilan

Quatre vérifications se réutilisent dans d’autres sujets :

- **Suivre les unités et les types.** Une chaîne signée, un entier brut et une valeur en ampères ne se traitent pas au même stade.
- **Dessiner les intervalles ou les chemins.** On retrouve ainsi les demi-poids aux extrémités d’une quadrature, ou les bits successifs du code d’une feuille.
- **Annoncer ce que l’on compte.** Un appel au comparateur, une mutation d’une liste et la lecture d’un caractère du texte sont des opérations distinctes ; les confondre change la réponse à Q19.
- **Relire les quantificateurs.** En SQL, « non validée » signifie qu’il n’existe aucune ligne correspondante ; pour le moteur, « défectueux » signifie qu’il n’existe aucun paramètre acceptable. Dans les deux cas, un seul témoin suffit à invalider la conclusion négative.
