# Mines-Ponts MP-PC-PSI — Informatique commune 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/725c10a0721f9155b69481b66a1076d9378d8e74#diff-197d01bca1910bd3007f0f75de69c69fdef0ab6d04279ecd3b042b63c74bd4cc) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/95c7556d715a2468829df97154afa6ed8e835bfb#diff-197d01bca1910bd3007f0f75de69c69fdef0ab6d04279ecd3b042b63c74bd4cc) |

## Présentation du sujet

Comment distinguer **une bonne sélection d’objets** de **la meilleure sélection possible** ? Les méthodes étudiées résolvent toutes le même sac à dos 0/1. Deux d’entre elles s’appuient même sur la même information, le rapport profit/poids : le glouton l’utilise pour classer les objets, tandis qu’une fourmi l’utilise pour pondérer un tirage au sort. Ni le classement ni le tirage ne constituent une preuve d’optimalité.

| Partie | Questions | Travail principal |
|---|---|---|
| 1 | Q1–Q2 | Filtrer, trier et compter en SQL. |
| 2 | Q3–Q4 | Évaluer un vecteur de décisions par des parcours de listes Python. |
| 3 | Q5–Q6 | Lire un arbre binaire et estimer le coût d’une exploration exhaustive. |
| 4 | Q7–Q11 | Compléter un tri par insertion et tester une règle gloutonne. |
| 5 | Q12–Q14 | Remplir une table de sous-problèmes, puis y relire les décisions. |
| 6 | Q15–Q17 | Décider si tout un sous-arbre peut être écarté. |
| 7 | Q18–Q23 | Programmer un tirage pondéré et une mise à jour des phéromones. |
| 8 | Q24 | Comparer temps, profits et garanties sur une instance. |

**Gestion des 2 heures, sans calculatrice.** Une répartition possible est de consacrer 40 minutes aux Q1–Q11, 35 minutes aux deux méthodes exactes des Q12–Q17, 30 minutes à l’ACO et 15 minutes à l’analyse et à la relecture. Les Q3–Q5 et Q21 sont abordables directement. Les points qui méritent un brouillon sont le déplacement des indices en Q8 et la reconstruction en Q14. Pour les six questions d’ACO, distinguer dès le départ *objet*, *fourmi* et *itération* évite de relire tout l’algorithme à chaque question.

## Partie 1 — Base de données - Exemple de fret maritime de conteneurs

Un conteneur possède son propre départ, sa destination et sa date de disponibilité. Le navire intervient dans une autre relation : il peut avoir reçu plusieurs conteneurs, ou n’en avoir reçu aucun.

### Q1
> [!INDICATION]
> Identifier l’entité sur laquelle portent les trois conditions. La date demandée est-elle celle d’un départ ou celle d’une disponibilité ?

> [!INDICATION]
> Vérifier le type du quotient : le tri sera-t-il utile si le moteur SQL effectue une division entière ?

#### Solution

```sql
SELECT idC, 1.0 * val / taille AS ratio
FROM CONTENEURS
WHERE portDepC = 'Marseille'
  AND portDestC = 'Barcelone'
  AND dateDisp < '2025-01-01'
ORDER BY ratio DESC;
```

Tous les attributs nécessaires figurent dans `CONTENEURS`. « Avant » exclut le 1er janvier lui-même. Le quotient exprime une tarification **par pied de longueur** ; `1.0` impose un calcul non entier avant la division. Le nom `ratio` permet de réutiliser ce calcul dans `ORDER BY`.

### Q2
> [!INDICATION]
> Tester la requête envisagée sur un navire qui n’a encore reçu aucun conteneur : doit-il disparaître ou être associé à un nombre ?

> [!INDICATION]
> Pour un identifiant de navire fixé, comment compter les lignes de `CONTENEURS` qui lui correspondent ? Imbriquer ce calcul dans une requête qui parcourt les navires.

#### Solution

```sql
SELECT n.idN,
       (SELECT COUNT(*)
        FROM CONTENEURS AS c
        WHERE c.idN = n.idN AND c.idN <> 0) AS nb_conteneurs
FROM NAVIRES AS n;
```

La requête extérieure fournit une ligne par navire. Pour chacun, la sous-requête compte les conteneurs dont l’identifiant de navire est égal à `n.idN`. Elle exclut la valeur `0`, réservée aux conteneurs en attente. Si aucune ligne ne satisfait ces conditions, `COUNT(*)` vaut **0**.

Si l’on ne retient que les navires ayant reçu au moins un conteneur, l’agrégation avec `GROUP BY`, au programme, suffit :

```sql
SELECT idN, COUNT(*) AS nb_conteneurs
FROM CONTENEURS
WHERE idN <> 0
GROUP BY idN;
```

Chaque groupe réunit les conteneurs attribués à un même navire, et `COUNT(*)` en donne l’effectif.

> [!PIEGE]
> Dans cette seconde requête, oublier `WHERE idN <> 0` ajouterait une ligne d’identifiant 0 : elle compterait les conteneurs en attente, qui ne sont attribués à aucun navire. Par ailleurs, un groupement sur la seule table `CONTENEURS` ne fait pas apparaître les navires sans attribution.

## Partie 2 — Structure de données pour l’espace des objets

Le couple `obj[i]` décrit l’objet ; le bit `S[i]` décrit la décision. Les listes ont la même longueur. Les deux calculs demandés sont des accumulations et doivent être écrits **sans `sum`**.

### Q3
> [!INDICATION]
> Pour un objet de profit donné, écrire ce qu’il doit apporter à l’accumulateur suivant que son bit vaut 0 ou 1.

#### Solution

```python
def profit(obj, S):
    total = 0
    for i in range(len(obj)):
        total += obj[i][1] * S[i]
    return total
```

Avant le tour d’indice `i`, `total` est le profit des objets retenus parmi les `i` premiers. Le produit par `S[i]` ajoute soit zéro, soit le profit de l’objet courant : l’interprétation de l’accumulateur est conservée. En fin de boucle, tous les objets ont été traités.

### Q4
> [!INDICATION]
> Quelle composante du couple s’exprime dans la même unité que la capacité ? Examiner aussi le cas d’un sac exactement plein.

#### Solution

```python
def contrainte(obj, S, b):
    charge = 0
    for i in range(len(obj)):
        charge += obj[i][0] * S[i]
    return charge <= b
```

Cette fois, c’est la somme des **poids sélectionnés** qui est comparée à la capacité. L’égalité est admise et l’expression `charge <= b` est déjà un booléen.

> [!PIEGE]
> Une charge partielle inférieure à `b` ne justifie pas encore `return True` dans la boucle : les objets suivants peuvent faire dépasser la capacité.

## Partie 3 — Structure de données pour l’espace des solutions

Le niveau d’un nœud indique **sur quel objet porte la prochaine décision**. C’est le choix d’une arête, et non la valeur inscrite dans le nœud, qui détermine un bit de la solution.

### Q5
> [!INDICATION]
> Lire les feuilles de gauche à droite. Les séparer d’abord selon la première décision, puis séparer à nouveau chaque groupe selon la décision suivante.

#### Solution

Les feuilles **a** et **b** ont les mêmes deux premières arêtes, gauche puis gauche. La feuille **b** est la fille de droite du dernier nœud de ce chemin. La feuille **c** appartient à la paire suivante, **c**, **d**, et en est la feuille de gauche.

| Feuille | Chemin depuis la racine | `S`, dans l’ordre des objets 0, 1, 2 |
|---|---|---|
| b | gauche, gauche, droite | `[1, 1, 0]` |
| c | gauche, droite, gauche | `[1, 0, 1]` |

### Q6
> [!INDICATION]
> Combien de nouveaux préfixes obtient-on en prolongeant d’un niveau tous les préfixes existants ?

> [!INDICATION]
> Pour passer du nombre de solutions au temps de calcul, préciser si la charge et le profit sont connus à l’arrivée en feuille ou doivent encore être calculés.

#### Solution

À la profondeur $k$, on a pris $k$ décisions binaires indépendantes : il y a $2^k$ préfixes. À la profondeur $n$, ce sont les **$2^n$ feuilles**. On ne retranche pas les sélections trop lourdes : l’arbre de cette question les contient aussi.

Avec un vecteur complet par feuille, `contrainte` effectue $n$ tours ; le calcul éventuel du profit en fait autant. Le temps de cette force brute est **$\Theta(n2^n)$**.

Pour calculer seulement le meilleur profit, on peut aussi descendre dans l’arbre sans construire les vecteurs : sur une arête gauche, on ajoute un poids et un profit aux cumuls ; sur une arête droite, on les conserve. Le travail par nœud est alors constant, et le nombre de nœuds visités est

$$\sum_{k=0}^{n}2^k=2^{n+1}-1.$$

Dans cette mise en œuvre, le temps est **$\Theta(2^n)$**. Le caractère exponentiel vient de l’exploration exhaustive, indépendamment de ce facteur supplémentaire $n$.

## Partie 4 — Résolution approchée par un algorithme glouton

Le critère local est la **densité de profit** $q_i=p_i/r_i$, avec $r_i>0$. La liste `obj` n’est pas réordonnée : après le tri, `Li[j]` doit permettre d’y retrouver l’objet de rang `j`.

### Q7
> [!INDICATION]
> Faire deux opérations distinctes sur le brouillon : classer les objets par densité, puis suivre la capacité restante dans cet ordre.

#### Solution

Les rapports dans l’ordre initial sont $3/2$, $4$ et $1$. Voici le parcours dans l’ordre décroissant :

| Objet examiné | Poids | Capacité avant examen | Décision | Capacité après examen |
|---:|---:|---:|---|---:|
| 1 | 1 | 5 | prendre | 4 |
| 0 | 2 | 4 | prendre | 2 |
| 2 | 4 | 2 | laisser | 2 |

Le vecteur demandé s’écrit dans l’ordre **initial** des indices, et non dans l’ordre d’examen : **`S = [1, 1, 0]`**. Le profit est de **7**. Les deux unités de capacité inutilisées ne suffisent pas à prendre l’objet restant.

### Q8
> [!INDICATION]
> Pendant l’insertion, considérer un rapport et l’indice de son objet comme une paire : que devient sa seconde composante quand on décale la première ?

> [!INDICATION]
> Au début du tour `i`, se demander si les insertions précédentes ont déjà pu modifier la case de position `i`.

#### Solution

```python
Lqi.append(obj[i][1] / obj[i][0])  # ligne 5
Li[j] = Li[j - 1]                  # ligne 12
Li[j] = i                          # ligne 15
```

À la ligne 5, le numérateur est le profit, pas le poids. À la ligne 12, le décalage de `Lqi[j-1]` vers `Lqi[j]` est accompagné du même décalage dans la liste des indices.

Pour la ligne 15, les tours précédents ont trié le seul préfixe des positions 0 à `i-1`. Ainsi, au moment où `x = Lqi[i]` est mémorisé, son objet porte encore l’indice **`i`**. C’est cet indice que l’on insère à la position finale `j`. À la sortie du tri, `Lqi[j]` est le rapport de l’objet `Li[j]`.

La condition de l’étape 2 doit donc se lire `Lqi[j] >= Lqi[j + 1]` après le tri. En Q7, on obtient `Lqi = [4.0, 1.5, 1.0]` et `Li = [1, 0, 2]`. Avec l’écriture `Lqi[Li[j]]` de l’énoncé, on lirait à tort 1,5 avant 4.

> [!PIEGE]
> Écrire `Li[j] = Li[i]` après la boucle intérieure est incorrect en général : le premier décalage a pu écraser `Li[i]`. L’entier `i`, lui, n’a pas changé.

### Q9
> [!INDICATION]
> Le test d’insertion est strict. Chercher d’abord un ordre pour lequel il échoue dès la première comparaison à chaque tour.

> [!INDICATION]
> Dans le cas opposé, compter combien de cases l’élément d’indice `i` doit franchir pour atteindre sa place.

#### Solution

On reconnaît un **tri par insertion** : le préfixe est déjà trié, et le rapport suivant y est inséré.

- Si les rapports sont initialement décroissants au sens large, l’élément est à sa place. Le `while` ne décale aucune case, mais les boucles extérieures parcourent toujours la liste : **meilleur cas en $\Theta(n)$**.
- S’ils sont strictement croissants, chaque nouvel élément doit passer en tête. Au tour `i`, on décale `i` couples rapport-indice. Le nombre total de décalages est $n(n-1)/2$ : **pire cas en $\Theta(n^2)$**.

La borne quasi linéaire évoquée ensuite par le sujet concerne le choix d’un **autre tri** performant dans le pire cas ; elle ne s’applique pas au tri par insertion fourni.

### Q10
> [!INDICATION]
> Distinguer le rang où en est le parcours et l’indice de l’objet à tester. Si un objet est refusé, que sait-on du poids de l’objet suivant ?

#### Solution

```python
while j < len(Li):                     # ligne 4
    if obj[Li[j]][0] <= b:             # ligne 5
        S[Li[j]] = 1                   # ligne 6
        b = b - obj[Li[j]][0]          # ligne 7
    j += 1                             # ligne 8 fournie
```

`j` est un rang ; **`Li[j]` est l’indice dans `obj` et dans `S`**. On décompte le poids seulement en cas de sélection. On avance en revanche dans tous les cas : l’ordre des densités n’est pas l’ordre des poids, donc l’échec d’un objet ne justifie pas l’arrêt du parcours.

### Q11
> [!INDICATION]
> Pour certifier un optimum sur trois objets, séparer les sélections en deux familles selon la présence ou l’absence de l’objet le plus lourd.

#### Solution

Sans l’objet 2, les deux autres tiennent ensemble et leur profit total vaut 7. C’est le meilleur profit de cette première famille. Avec l’objet 2, la capacité restante vaut 1 : seul l’objet 1 peut encore être ajouté. Les deux objets de profit 4 tiennent alors exactement dans le sac.

Le meilleur résultat des deux familles est donc **`S = [0, 1, 1]`, de profit 8**. Le glouton de Q7 avait engagé deux unités de poids dans l’objet 0 après avoir pris l’objet 1 ; il ne pouvait plus revenir sur cette décision pour prendre l’objet 2.

L’approche gloutonne ne garantit donc pas l’optimum : ici, 7 au lieu de 8. Elle reste pertinente pour obtenir rapidement une solution réalisable approchée, puisque son coût se réduit à un tri et à un parcours des objets.

> [!METHODE]
> Trouver mieux que le glouton suffit pour le réfuter comme méthode exacte. Pour affirmer que la nouvelle solution est *optimale*, il faut aussi exclure toute solution encore meilleure : c’est le rôle des deux familles ci-dessus.

## Partie 5 — Résolution exacte par un algorithme de programmation dynamique

**Sens d’une case :** `T[k][r]` est le meilleur profit avec les `k` premiers objets et une capacité **au plus** égale à `r`. On peut laisser l’objet d’indice `i`, ou le prendre s’il tient. Dans les deux cas, pour écrire la ligne `i+1`, on consulte la ligne `i` : l’objet courant ne peut donc pas être pris deux fois.

### Q12
> [!INDICATION]
> Compter la ligne « aucun objet » et la colonne « capacité nulle ». Pour remplir une ligne, repérer d’abord les colonnes où l’objet ne tient pas.

> [!INDICATION]
> Lorsque l’objet tient, comparer deux cases de la ligne précédente, en tenant compte du profit de l’objet dans l’option où il est pris.

#### Solution

Après l’initialisation des lignes 2 à 8 :

$$
T=\begin{pmatrix}
0&0&0&0&0&0\\
0&0&0&0&0&0\\
0&0&0&0&0&0\\
0&0&0&0&0&0
\end{pmatrix}.
$$

| Fin du tour `i` | Ligne écrite | Valeurs, pour les capacités de 0 à 5 |
|---:|---|---|
| 0 | `T[1]` | `[0, 0, 3, 3, 3, 3]` |
| 1 | `T[2]` | `[0, 4, 4, 7, 7, 7]` |
| 2 | `T[3]` | `[0, 4, 4, 7, 7, 8]` |

La valeur retournée est **8**. C’est le profit optimal avec tous les objets et une capacité de 5 ; ce premier programme ne retourne pas le vecteur des décisions.

> [!METHODE]
> Deux contrôles rapides d’une table remplie à la main : un gain de capacité ne peut pas diminuer l’optimum d’une ligne ; autoriser un nouvel objet ne peut pas diminuer l’optimum d’une colonne, puisqu’on peut toujours le laisser.

### Q13
> [!INDICATION]
> Compter séparément les écritures de l’initialisation et les calculs du remplissage. Le fait qu’un objet soit trop lourd évite-t-il de visiter la case ?

#### Solution

La phase d’initialisation parcourt `n+1` lignes de `b+1` cases. La seconde phase traite une ligne par objet et parcourt encore toutes les capacités, même quand le `else` se contente de recopier une valeur. Un accès à la table, une comparaison ou l’addition d’un profit ont ici un coût constant ; les ajouts en fin de liste ont un coût constant amorti.

Le coût total est **$\Theta((n+1)(b+1))$**, ou **$\Theta(nb)$** pour des paramètres strictement positifs. La table occupe elle-même $(n+1)(b+1)$ cases.

> [!METHODE]
> La complexité dépend de la **valeur** de `b`. Doubler cette valeur n’ajoute qu’un bit à son écriture binaire, mais double approximativement le nombre de colonnes. C’est pourquoi on parle de complexité *pseudo-polynomiale*.

### Q14
> [!INDICATION]
> À capacité fixée, comparer la dernière ligne utile et la précédente. Une égalité autorise à laisser l’objet ; que signifie une différence ?

> [!INDICATION]
> Pour estimer le coût des deux `while` imbriqués, suivre `k` pendant toute la reconstruction, et non pendant un seul tour extérieur.

#### Solution

L’état initial est `([0, 0, 0], 2, 5)` dans l’ordre `S, k, r`. À capacité 5, la dernière ligne donne 8, contre 7 à la précédente : il faut prendre l’objet 2 pour reconstituer cet optimum. À capacité 1, la ligne des deux premiers objets donne 4, contre 0 avec le seul objet 0 : on prend l’objet 1.

| Étape, après toutes les instructions du tour | `S` | `k` | `r` |
|---|---|---:|---:|
| Après le premier tour | `[0, 0, 1]` | 1 | 1 |
| Après le deuxième tour | `[0, 1, 1]` | 0 | 0 |

Il n’y a pas de troisième tour, puisque la capacité restante est nulle. La fonction renvoie **`([0, 1, 1], 8)`**.

En général, laisser un objet dans le `while` intérieur décrémente `k` ; prendre un objet à la fin du tour extérieur le décrémente aussi. Aucun indice n’est examiné à nouveau après avoir été dépassé. La remontée est donc en $O(n)$, et l’initialisation de `S` coûte $\Theta(n)$. **Le remplissage de la table fixe toujours la complexité totale.**

## Partie 6 — Résolution exacte par un algorithme PSE

Au lieu de visiter toutes les feuilles, on essaie de démontrer qu’un préfixe ne mérite pas d’être prolongé. Le profit `Pmin` est celui d’une solution **déjà réalisable** ; pour abandonner une branche, il suffit par exemple de prouver que même une estimation optimiste de son profit ne dépasse pas `Pmin`.

### Q15
> [!INDICATION]
> Distinguer deux structures : le dictionnaire représentant une feuille, et celui qui signale qu’il n’y a pas de fils à une certaine place.

#### Solution

```python
def estFeuille(a):
    return a != {} and a['g'] == {} and a['d'] == {}
```

Une feuille a bien les clés `'S'`, `'g'` et `'d'`, mais aucune des deux branches ne contient de nœud. Le test `a != {}` permet en outre de répondre `False` pour un dictionnaire vide, sans tenter d’y lire une clé inexistante.

### Q16
> [!INDICATION]
> Chercher deux motifs indépendants d’abandon : ce qui est **déjà** trop lourd et ce qui ne pourrait pas devenir assez profitable.

> [!INDICATION]
> Comment compléter le préfixe pour sous-estimer la charge de toute continuation ? Comment le compléter pour surestimer son profit, quitte à ignorer la capacité ?

#### Solution

```python
def possible(obj, Sk, b):
    m = len(obj) - len(Sk)
    if not contrainte(obj, Sk + [0] * m, b):
        return False
    return profit(obj, Sk + [1] * m) > Pmin
```

1. En mettant tous les bits libres à 0, on ne compte que la charge déjà engagée. Si elle dépasse `b`, les poids des objets supplémentaires ne peuvent pas la réduire.
2. En les mettant tous à 1, on compte tous les profits encore disponibles. Pour des profits non négatifs, c’est une **borne supérieure** du profit de chaque descendant. Si elle est égale à `Pmin`, cela ne suffit pas : on cherche une amélioration **stricte**.

Les concaténations créent des listes de longueur `len(obj)` sans modifier le préfixe du nœud. Il n’est pas nécessaire de déclarer `global Pmin` dans une fonction qui ne fait que le lire.

> [!PIEGE]
> Un retour `True` ne promet pas une meilleure solution. Le prolongement par des uns peut être trop lourd : il sert à majorer le profit, non à proposer un chargement.

### Q17
> [!INDICATION]
> Le cas d’une feuille est déjà traité. Où placer le test pour éviter un appel récursif inutile, tout en tenant compte d’une éventuelle amélioration trouvée par l’appel précédent ?

#### Solution

Seule la suite à partir de la ligne 9 est à écrire :

```python
    else:
        for cote in ('g', 'd'):
            fils = arbre[cote]
            if possible(obj, fils['S'], b):
                KPpse(fils, obj, b)
```

Le parcours teste le fils gauche, l’explore s’il y a lieu, puis teste le fils droit avec la valeur **courante** de `Pmin`. Les branches écartées par Q16 ne contiennent aucune **solution réalisable** de profit strictement supérieur au record au moment du test.

Il faut initialiser **les deux** variables globales avant le parcours : `Sol` avec la solution gloutonne, `Pmin` avec son profit. Si le glouton est déjà optimal, les lignes de mise à jour ne seront jamais exécutées ; c’est alors le vecteur initial qu’il faudra restituer.

Il faut aussi conserver la capacité initiale avant d’exécuter Q10. Sur l’exemple de Q7, le glouton laisse `b = 2`. Passer cette valeur à `KPpse` éliminerait la solution optimale de poids 5.

## Partie 7 — Résolution approchée par colonie de fourmis (ACO)

Il y a trois niveaux à distinguer : `S[k]` est la solution d’une fourmi, `S[kmax]` la meilleure du cycle courant, `SbestOfAll` la meilleure depuis le début. Les Q18–Q20 mettent à jour les traces **après** un cycle. Les Q21–Q23 construisent les solutions qui alimentent cette mise à jour.

### Q18
> [!INDICATION]
> L’évaporation décrit ce qui subsiste d’une trace entre deux cycles. Examiner si son application dépend de la sélection de l’objet par une fourmi.

#### Solution

```python
for i in range(len(T)):
    T[i] = rho * T[i]
```

`rho` est un coefficient de **persistance**, non la proportion perdue. Toutes les cases sont modifiées, même celles qui ne recevront aucun dépôt.

Une correction de la ligne 2 du squelette est indispensable : écrire **`global SbestOfAll, PbestOfAll`**. Avec `PbestOffAll`, le nom `PbestOfAll`, affecté ligne 11, est considéré comme local ; sa lecture ligne 10 déclenche alors une erreur avant la mise à jour du record.

### Q19
> [!INDICATION]
> Ce maximum doit ensuite servir à retrouver une solution, pas seulement une valeur. Quelles informations faut-il conserver ensemble pendant le parcours ?

#### Solution

```python
kmax = 0
Pmax = profit(obj, S[0])
for k in range(1, len(S)):
    p = profit(obj, S[k])
    if p > Pmax:
        Pmax = p
        kmax = k
```

La liste des fourmis n’est pas vide. On initialise donc le couple indice-profit par un résultat effectivement obtenu, puis on entretient le maximum du préfixe parcouru. Une égalité peut être départagée arbitrairement : ici, la première fourmi qui a obtenu le meilleur profit est retenue.

> [!PIEGE]
> Ne pas initialiser `Pmax` au record historique : un cycle peut être moins bon qu’un cycle antérieur, mais il a tout de même une meilleure fourmi, qui doit déposer de la phéromone.

### Q20
> [!INDICATION]
> Repérer si le record global utilisé dans la fraction doit inclure le cycle courant. Distinguer ensuite les objets concernés par le dépôt de ceux concernés par les deux bornes.

#### Solution

```python
depot = 1 / (1 + PbestOfAll - Pmax)
for i in range(len(T)):
    if S[kmax][i] == 1:
        T[i] += depot
    if T[i] < Tmin:
        T[i] = Tmin
    elif T[i] > Tmax:
        T[i] = Tmax
```

Le bloc 2)c)iii a déjà mis le record global à jour, donc `PbestOfAll >= Pmax`. Le dépôt vaut 1 si le meilleur profit du cycle atteint ce record, et il est compris strictement entre 0 et 1 si le cycle fait moins bien. On l’ajoute sur les objets retenus par `S[kmax]`, pas sur ceux d’un ancien record.

Les tests des bornes s’appliquent **même si l’objet ne reçoit aucun dépôt**. Sa trace peut être tombée sous `Tmin` par simple évaporation.

### Q21
> [!INDICATION]
> Vérifier la convention de `randint` pour sa borne supérieure. Quelle variable contient la capacité propre à la fourmi en cours de traitement ?

#### Solution

```python
o0 = randint(0, n - 1)  # choix uniforme
S[k][o0] = 1
b2 -= obj[o0][0]
```

Les indices possibles vont de 0 à `n-1` inclus. Le premier choix peut porter sur n’importe lequel des objets car chacun tient individuellement dans le sac vide. C’est **`b2`** qui diminue : la capacité initiale `b` doit rester disponible pour la fourmi suivante.

### Q22
> [!INDICATION]
> Si, par exemple, il ne reste que deux objets dont les indices ne sont pas 0 et 1, quelles doivent être les clés du dictionnaire ?

> [!INDICATION]
> Séparer le calcul d’un poids de tirage de sa normalisation. À quel moment le dénominateur commun est-il connu ?

#### Solution

```python
def construitProb(obj, candidats, b, T):
    m = len(candidats)
    prob = {}
    for i in range(m):
        oi = candidats[i]
        prob[oi] = T[oi]**alpha * (b * obj[oi][1] / obj[oi][0])**beta
    s = sum(prob.values())
    for i in range(m):
        oi = candidats[i]
        prob[oi] = prob[oi] / s
    return prob
```

Le premier parcours stocke, pour chaque **indice d’objet** `oi`, le produit du facteur phéromonal à la puissance `alpha` et du facteur heuristique à la puissance `beta`. Le paramètre `b` reçu par la fonction est la capacité **restante**. Le second parcours divise chaque poids par la même somme `s`.

Pour obtenir des probabilités, les poids de tirage doivent être définis et **non négatifs**, avec au moins un poids strictement positif. Alors `s > 0` et les probabilités ont pour somme 1, aux arrondis près. Si tous les poids sont nuls, la formule du sujet ne définit aucune loi de tirage.

> [!METHODE]
> À un tirage donné, le facteur $b^\beta$ est commun à tous les candidats et se simplifie dans le quotient. Cela ne rend pas la capacité inutile : elle détermine **quels objets** appartiennent encore à la liste des candidats.

### Q23
> [!INDICATION]
> Après le tirage, deux raisons différentes peuvent faire disparaître un candidat : il vient d’être pris, ou il ne tient plus. Vérifier que les deux cas sont couverts.

#### Solution

À chaque tour du `while` :

```python
prob = construitProb(obj, candidats, b2, T)
oi = choixCandidat(candidats, prob)
S[k][oi] = 1
b2 -= obj[oi][0]
candidats.remove(oi)
miseAjourCandidats(obj, candidats, b2)
```

Le tirage renvoie l’indice dans `obj`. `remove(oi)` retire cet indice **par sa valeur**, quelle que soit sa position dans `candidats`. Cette suppression est indispensable même si l’objet est encore assez léger pour tenir une deuxième fois. Le filtrage suivant agit en place avec la nouvelle capacité. Au prochain tour, on recalcule les probabilités sur la liste ainsi réduite.

> [!PIEGE]
> Ne pas écrire `candidats = miseAjourCandidats(...)` : le contrat annonce une modification de la liste, pas le retour d’une nouvelle liste. La mise à jour des phéromones, elle, doit attendre que toutes les fourmis du cycle aient fini.

## Partie 8 — Analyse des résultats

Les données concernent un seul sac de capacité 200 et 20 objets. Une méthode exacte donne un point de référence pour mesurer la qualité ; les temps sont des observations sur cette instance, non des complexités.

### Q24
> [!INDICATION]
> Comparer d’abord les méthodes qui garantissent l’optimum. Pour les autres, mesurer l’écart de profit par rapport à cet optimum et ramener tous les temps à la même unité.

> [!INDICATION]
> Pour l’ACO, séparer le budget de recherche, la règle de choix d’un objet et la mémoire des cycles passés. Une réussite observée constitue-t-elle une garantie ?

#### Solution

| Méthode | Temps approximatif (ms) | Profit | Écart à l’optimum |
|---|---:|---:|---:|
| Force brute | 1 275 | 567 | 0 |
| Glouton | 0,0230 | 548 | 19 |
| PSE | 26,75 | 567 | 0 |
| Programmation dynamique | 0,8504 | 567 | 0 |
| ACO, 5 fourmis, 1 itération | 0,2995 | 548 | 19 |
| ACO, 5 fourmis, 5 itérations | 1,273 | 567 | 0 |
| ACO, 5 fourmis, 50 itérations | 11,39 | 567 | 0 |

**Méthodes exactes.** La force brute certifie le profit **567**. Le PSE trouve le même vecteur, dans un temps affiché environ 48 fois plus court. La programmation dynamique est ici encore plus rapide. La taille des espaces parcourus éclaire ce résultat : la force brute envisage $2^{20}$ feuilles, alors que la table dynamique ne comporte que $21\times 201$, soit **4 221 cases**. Ce dernier avantage dépend de la capacité, pas seulement du nombre d’objets.

**Méthodes approchées.** Le glouton est le plus rapide, mais son écart relatif à l’optimum vaut $19/567$, soit environ **3,35 %**. Avec un seul cycle, l’ACO renvoie ici la même sélection que le glouton pour un temps plus long. Les essais à 5 et à 50 cycles atteignent l’optimum ; passer du temps de calcul du premier à celui du second n’apporte aucun gain de profit dans les résultats affichés. Même l’essai réussi à 5 cycles dure plus longtemps que la programmation dynamique sur ce cas.

**Lecture des traces.** Avec les valeurs illustrées, l’évaporation initiale laisse $0{,}8\times 6=4{,}8$ sur chaque objet. La meilleure fourmi du premier cycle établit le record, donc ajoute 1 sur ses objets : on retrouve les valeurs 4,8 et 5,8 affichées. Après 50 cycles, certaines traces valent 0,01, alors que celle de l’objet 4 reste bien plus élevée. Une trace reflète les dépôts passés atténués par l’évaporation : ce n’est ni un bit de solution, ni à elle seule une probabilité de sélection.

**Paramètres et conséquences.**

- `nbAnts` et `nbit` règlent le nombre de solutions construites, égal à leur produit. Plus de fourmis essaient davantage de sélections par cycle ; plus de cycles permettent aussi d’exploiter les traces mises à jour. Le temps augmente généralement, et les occasions de trouver mieux se multiplient, sans certitude de gain.
- Un `alpha` plus grand accentue la préférence pour les objets à forte trace ; un `beta` plus grand accentue la préférence pour les fortes densités de profit. Une préférence trop marquée peut faire répéter des choix sous-optimaux.
- Un `rho` proche de 1 conserve plus longtemps les traces ; un `rho` plus faible accélère l’oubli. Le plancher `Tmin` et le plafond `Tmax` limitent le contraste possible : les rapprocher réduit l’influence des différences de phéromone.

Le record global ne peut pas diminuer **au cours d’une même exécution**, puisqu’il est mémorisé. En revanche, deux exécutions indépendantes peuvent aboutir à des profits différents. Pour comparer des réglages, il faudrait répéter les essais et comparer, outre les temps, la distribution des profits ou la fréquence d’atteinte de l’optimum.

## Bilan

- **Séparer rang et indice.** Le rang dans un tri ou dans `candidats` ne désigne pas nécessairement la même case dans `obj`. Suivre un seul objet à travers les listes permet de contrôler le code.
- **Donner un sens précis à l’état mémorisé.** Le préfixe de l’arbre fixe des décisions ; une case dynamique mémorise un profit pour un nombre d’objets et une capacité ; une trace de phéromone mémorise des récompenses passées. Ces trois informations ne sont pas interchangeables.
- **Distinguer borne et solution.** Le glouton fournit un profit *atteint*, donc une borne inférieure sur l’optimum. Le prolongement optimiste du PSE fournit une borne *supérieure* sur une branche, sans avoir à être réalisable.
- **Comparer à garantie égale.** Pour certifier un optimum, compter les états d’une méthode exacte et le coût d’un état. Pour choisir une heuristique, comparer la qualité obtenue à budget de calcul fixé, en tenant compte de la variabilité si la méthode est aléatoire.
